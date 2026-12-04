"""Faktor makro lintas sumber untuk ARAH NEWS emas (v19.40).

Dikumpulkan SEBELUM rilis dan tidak bergantung pada harga XAUUSD saat ini (supaya arah tidak ikut bergerak
bersama harga). Semua faktor dinyatakan sebagai suara -1..+1 dari sudut pandang EMAS (+ = condong BUY emas).

Sumber (semua gratis, tanpa kunci):
  - Pasar (Yahoo Finance chart API): indeks dolar DXY, imbal hasil US10Y, minyak Brent, emas (untuk korelasi minyak).
  - Judul berita (RSS Google News): ekspektasi Fed, geopolitik/perang/sanksi, indikator pendahulu rilis
    (mis. klaim pengangguran dan ISM untuk NFP).
Kegagalan satu sumber hanya membuat faktornya kosong (suara None); modul ini tidak pernah melempar error.
Ini aturan transparan, BUKAN prediksi dan bukan jaminan.
"""
from __future__ import annotations

import math
import re
import time
from concurrent.futures import ThreadPoolExecutor

import requests

import news_context as nc

YF_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1mo&interval=1d"
MARKETS = {"dxy": "DX-Y.NYB", "us10y": "^TNX", "brent": "BZ=F", "gold": "GC=F"}
MKT_TTL, MKT_RETRY, MKT_TIMEOUT = 900, 60, 3.0
_mkt = {}                      # kunci -> (waktu, closes, galat)

# Bobot faktor makro (bergabung dengan bobot di news_context.W)
W_MACRO = {"usd": 0.15, "yld": 0.12, "oil": 0.08, "fed": 0.15, "geo": 0.06, "lead": 0.15}

# Pertanyaan RSS per kelompok. {t} diganti kueri indikator pendahulu menurut jenis berita.
Q_FED = "Fed rate hike expectations CME FedWatch"
Q_GEO = "Strait of Hormuz Iran sanctions war tariffs"
Q_LEAD = {
    "NFP": "jobless claims ISM employment ADP private payrolls",
    "CPI": "gasoline prices inflation expectations import prices",
    "PPI": "producer prices oil prices input costs",
    "PCE": "consumer spending inflation expectations CPI report",
    "RETAIL": "consumer spending card data consumer confidence",
    "FOMC": "Fed officials Warsh hike inflation remarks",
    "FOMC_PC": "Fed officials Warsh hike inflation remarks",
}

# Kamus judul. Sudut pandang EMAS. Tanpa penanganan negasi: dipakai hanya sebagai satu aspek.
HOT = {  # data/nada panas atau hawkish -> menekan emas
    "stronger than expected": 1.0, "hotter than expected": 1.0, "beats expectations": 0.8, "better than expected": 0.8,
    "rate hike": 0.7, "hike odds": 0.6, "hawkish": 0.9, "hike bets": 0.7, "tightening": 0.6,
    "jobless claims fall": 0.7, "claims fell": 0.7, "strong jobs": 0.7, "ism services": 0.3, "wage growth": 0.4,
    "inflation accelerat": 0.8, "sticky inflation": 0.6, "price pressures": 0.4,
}
COLD = {  # data/nada dingin atau dovish -> menopang emas
    "weaker than expected": 1.0, "cooler than expected": 1.0, "misses expectations": 0.8, "worse than expected": 0.8,
    "rate cut": 0.7, "cut bets": 0.7, "dovish": 0.9, "hike pause": 0.7, "pause": 0.3,
    "jobless claims rise": 0.7, "claims rose": 0.7, "layoffs": 0.6, "weak jobs": 0.7, "hiring slows": 0.6,
    "inflation eases": 0.8, "cooling inflation": 0.8, "recession": 0.5,
}
GEO_UP = {  # eskalasi: permintaan safe haven -> menopang emas
    "attack": 0.6, "escalat": 0.8, "missile": 0.7, "strike on": 0.5, "war": 0.5, "invasion": 0.8, "sanctions": 0.3,
    "tension": 0.4, "closure": 0.5,
}
GEO_DOWN = {  # de-eskalasi: safe haven berkurang -> menekan emas
    "ceasefire": 0.8, "peace deal": 0.8, "de-escalat": 0.8, "talks resume": 0.5, "truce": 0.7, "reopen": 0.5,
}


def reset():
    _mkt.clear()


# ------------------------------------------------------------------ pasar (Yahoo Finance)
def _yf_closes(sym, timeout=MKT_TIMEOUT):
    r = requests.get(YF_URL.format(sym=requests.utils.quote(sym, safe="")), timeout=timeout,
                     headers={"User-Agent": "Mozilla/5.0 (sinyal-xauusd)"})
    r.raise_for_status()
    res = r.json()["chart"]["result"][0]
    closes = res["indicators"]["quote"][0]["close"]
    return [float(c) for c in closes if c is not None]


def fetch_markets(now_ts=None, fetch=None):
    """Penutupan harian (sampai ~1 bulan) per pasar. Di-cache 15 menit. Kembalikan ({kunci: [close...]}, [galat])."""
    t = time.time() if now_ts is None else now_ts

    def one(item):
        key, sym = item
        c = _mkt.get(key)
        if c and t - c[0] < MKT_TTL:
            return key, c[1], c[2]
        try:
            closes = (fetch or _yf_closes)(sym)
            if len(closes) < 6:
                raise ValueError("data terlalu sedikit")
            _mkt[key] = (t, closes, None)
            return key, closes, None
        except Exception as e:  # noqa: BLE001
            err = f"{key}: {type(e).__name__}: {str(e)[:60]}"
            old = c[1] if c else []
            _mkt[key] = (t - MKT_TTL + MKT_RETRY, old, err)
            return key, old, err

    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, MARKETS.items()))
    return {k: v for k, v, _ in res if v}, [e for _, _, e in res if e]


def _chg(closes, n):
    """Perubahan persen n sesi terakhir."""
    if len(closes) <= n or closes[-n - 1] == 0:
        return None
    return (closes[-1] / closes[-n - 1] - 1.0) * 100.0


def _rets(closes):
    return [closes[i] / closes[i - 1] - 1.0 for i in range(1, len(closes)) if closes[i - 1]]


def _corr(a, b):
    n = min(len(a), len(b))
    if n < 8:
        return None
    a, b = a[-n:], b[-n:]
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    if va <= 0 or vb <= 0:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)


def _squash(x, scale):
    return max(-1.0, min(1.0, x / scale))


def market_aspects(mk):
    """Suara dari dolar, imbal hasil, dan minyak (5 sesi terakhir, dibanding 1 sesi agar bukan sekadar satu hari)."""
    out = []

    def mom(key):
        c = mk.get(key) or []
        c5, c1 = _chg(c, 5), _chg(c, 1)
        return c5, c1

    # Dolar menguat -> emas turun. 5 sesi bobot utama, 1 sesi penguat.
    c5, c1 = mom("dxy")
    if c5 is not None:
        v = -_squash(0.7 * c5 + 0.3 * (c1 or 0), 1.5)
        out.append({"key": "usd", "label": "Dolar (DXY)", "vote": v, "weight": W_MACRO["usd"],
                    "note": f"DXY {c5:+.2f}% dalam 5 sesi" + (f", {c1:+.2f}% kemarin" if c1 is not None else "") +
                            (": dolar menguat menekan emas." if v < -0.15 else ": dolar melemah menopang emas." if v > 0.15 else ": netral.")})
    else:
        out.append({"key": "usd", "label": "Dolar (DXY)", "vote": None, "weight": W_MACRO["usd"], "note": "data DXY belum terbaca"})

    # Imbal hasil naik -> emas turun (biaya peluang). Skala dalam persen perubahan level yield.
    c5, c1 = mom("us10y")
    if c5 is not None:
        v = -_squash(0.7 * c5 + 0.3 * (c1 or 0), 4.0)
        out.append({"key": "yld", "label": "Imbal hasil US10Y", "vote": v, "weight": W_MACRO["yld"],
                    "note": f"US10Y {c5:+.2f}% dalam 5 sesi" + (": yield naik menekan emas." if v < -0.15 else ": yield turun menopang emas." if v > 0.15 else ": netral.")})
    else:
        out.append({"key": "yld", "label": "Imbal hasil US10Y", "vote": None, "weight": W_MACRO["yld"], "note": "data US10Y belum terbaca"})

    # Minyak: arah pengaruhnya ke emas dipelajari dari korelasi 1 bulan terakhir (rezim inflasi/Fed vs safe haven).
    oil, gold = mk.get("brent") or [], mk.get("gold") or []
    c5 = _chg(oil, 5)
    corr = _corr(_rets(oil), _rets(gold)) if oil and gold else None
    if c5 is not None and corr is not None and abs(corr) >= 0.2:
        v = _squash(c5, 6.0) * (1 if corr > 0 else -1)
        out.append({"key": "oil", "label": "Minyak Brent", "vote": v, "weight": W_MACRO["oil"],
                    "note": f"Brent {c5:+.1f}% dalam 5 sesi; korelasi 1 bulan dengan emas {corr:+.2f} "
                            f"({'minyak naik = emas naik (safe haven)' if corr > 0 else 'minyak naik = emas turun (jalur inflasi/Fed)'})."})
    else:
        why = "data Brent belum terbaca" if c5 is None else "korelasi minyak-emas lemah, tidak dipakai"
        out.append({"key": "oil", "label": "Minyak Brent", "vote": None, "weight": W_MACRO["oil"], "note": why})
    return out


# ------------------------------------------------------------------ judul (RSS)
def _score(items, pos, neg):
    """Skor -1..+1 dari judul: pos menambah, neg mengurangi. usable bila minimal 3 judul bermakna."""
    scores = []
    for r in items:
        low = r["title"].lower()
        p = sum(w for k, w in pos.items() if k in low)
        n = sum(w for k, w in neg.items() if k in low)
        if p or n:
            scores.append(max(-1.0, min(1.0, p - n)))
    return (round(sum(scores) / len(scores), 2) if scores else 0.0), len(scores), len(items)


def headline_aspects(typ, now_ts=None, fetch_rss=None):
    t = time.time() if now_ts is None else now_ts
    qs = {"fed": Q_FED, "geo": Q_GEO, "lead": Q_LEAD.get(typ, Q_LEAD["CPI"])}

    def one(item):
        k, q = item
        c = nc._hl.get(q)
        if c and t - c[0] < nc.HL_TTL:
            return k, c[1], c[2]
        try:
            rows = nc.parse_rss((fetch_rss or nc._http_text)(nc._rss_url(q)))
            nc._hl[q] = (t, rows, None)
            return k, rows, None
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {str(e)[:60]}"
            old = c[1] if c else []
            nc._hl[q] = (t - nc.HL_TTL + nc.HL_RETRY, old, err)
            return k, old, err

    with ThreadPoolExecutor(max_workers=3) as ex:
        res = {k: (rows, err) for k, rows, err in ex.map(one, qs.items())}
    out, heads = [], {}
    fresh = lambda rows: [r for r in rows if r["ts"] is None or t - r["ts"] <= 48 * 3600]  # noqa: E731
    # Fed: nada hawkish (HOT) menekan emas -> suara negatif. Indikator pendahulu sama: data kuat = HOT = SELL emas.
    for key, label, pos, neg, sign, what in (
            ("fed", "Ekspektasi Fed", HOT, COLD, -1, "nada hawkish/ekspektasi kenaikan bunga"),
            ("lead", "Indikator pendahulu", HOT, COLD, -1, "indikator menjelang rilis lebih panas dari perkiraan"),
            ("geo", "Geopolitik & dunia", GEO_UP, GEO_DOWN, +1, "eskalasi (safe haven)")):
        rows, err = res[key]
        rows = fresh(rows)
        heads[key] = [{"title": r["title"], "source": r["source"], "ts": r["ts"], "link": r["link"]} for r in rows[:3]]
        sc, hits, n = _score(rows, pos, neg)
        usable = hits >= 3
        v = sign * sc if usable else None
        if usable:
            note = f"skor {sc:+.2f} dari {hits} judul: {what} " + ("dominan" if abs(sc) >= 0.15 else "tidak dominan") + "."
        else:
            note = "judul bermakna terlalu sedikit" + (f" ({err})" if err and not rows else "")
        out.append({"key": key, "label": label, "vote": v, "weight": W_MACRO[key], "note": note})
    return out, heads


def collect(typ, now_ts=None, fetch_json=None, fetch_rss=None):
    """Semua aspek makro untuk jenis berita `typ`. Tidak pernah melempar error."""
    t = time.time() if now_ts is None else now_ts
    try:
        mk, merr = fetch_markets(t, fetch_json)
        aspects = market_aspects(mk)
    except Exception as e:  # noqa: BLE001
        aspects, merr = [], [f"pasar: {type(e).__name__}"]
    try:
        h_aspects, heads = headline_aspects(typ, t, fetch_rss)
        aspects += h_aspects
    except Exception as e:  # noqa: BLE001
        heads = {}
        merr.append(f"judul: {type(e).__name__}")
    return {"aspects": aspects, "headlines": heads, "errors": merr}
