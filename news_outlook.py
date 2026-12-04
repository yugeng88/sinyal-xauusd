"""ARAH NEWS: kemana emas cenderung bergerak SAAT berita rilis, ditentukan SEBELUM rilis dan DIKUNCI.

Masalah versi lama: arah dan level entry dihitung ulang dari harga terakhir, jadi bergeser tiap harga bergerak
(plin-plan). Modul ini sengaja TIDAK memakai harga M5 terakhir sama sekali, dan tidak memberi level entry.

Sumber (semua tanpa kunci API, semua opsional; yang gagal dilewati dan ditampilkan apa adanya):
  1. Data USD pekan ini dari kalender (ADP, klaim pengangguran, JOLTS, ISM, PPI, dst): Actual vs Forecast.
     Data pemimpin yang searah dengan jenis berita diberi bobot terbesar (tenaga kerja untuk NFP, inflasi untuk CPI/PCE).
  2. Pasar terkait (Yahoo Finance, perubahan harian): indeks dolar, imbal hasil 10 tahun, minyak WTI, VIX, S&P 500, emas.
  3. Judul berita dari banyak topik (RSS): Fed/suku bunga, dolar, imbal hasil, minyak, geopolitik/perang, tarif, emas.
  4. Riwayat reaksi emas pada jenis berita yang sama (bobot kecil, ditahan bila sampel sedikit).

Penguncian:
  - Arah dihitung dari data harian yang bergerak lambat, bukan dari tick harga.
  - Setelah arah pertama terbit, arah hanya boleh berbalik bila skor baru melewati batas lawan (histeresis).
  - Mulai 10 menit sebelum rilis, arah DIBEKUKAN total. Notifikasi 10 dan 5 menit pasti sama dengan yang tampil.
Ini kecenderungan dari data, bukan prediksi dan bukan jaminan. Akurasinya dicatat di news_log (jenis BIAS).
"""
from __future__ import annotations

import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import requests

import news
import news_calendar
import news_context

UA = {"User-Agent": "Mozilla/5.0 (sinyal-xauusd)"}
FLOOR = 0.06                 # |skor| di bawah ini = tidak ada arah yang unggul
FLIP = 0.22                  # sebelum pembekuan: arah hanya berbalik bila skor lawan melewati batas ini
FREEZE_MIN = 10              # menit sebelum rilis: arah dibekukan
CONF_CAP = 70
MIN_SOURCES = 3              # minimal sumber (dari 4 kelompok) agar arah dikeluarkan
MKT_TTL, MKT_FAIL_TTL = 600, 90
KV_PREFIX = "nwoutlook:"
KV_TTL = 3 * 86400

# kelompok data kalender yang paling relevan per jenis berita (kata dalam judul feed, huruf kecil)
LEADING = {
    "NFP": ("adp", "jobless", "claims", "jolts", "job openings", "employment", "unemployment", "challenger", "payroll"),
    "CPI": ("ppi", "import prices", "cpi", "pce", "prices", "inflation", "ism"),
    "PPI": ("cpi", "import prices", "prices", "ism", "pce"),
    "PCE": ("cpi", "ppi", "prices", "ism", "import prices"),
    "RETAIL": ("retail", "sentiment", "confidence", "claims", "adp", "spending"),
    "FOMC": ("cpi", "pce", "adp", "claims", "payroll", "ppi", "employment", "inflation"),
}
# pasar: kunci -> (simbol Yahoo, label, arah untuk emas bila naik: -1 menekan emas, +1 menopang emas)
MARKETS = {
    "dxy": ("DX-Y.NYB", "Indeks dolar (DXY)", -1),
    "us10y": ("^TNX", "Imbal hasil US 10 tahun", -1),
    "oil": ("CL=F", "Minyak WTI", -1),
    "vix": ("^VIX", "VIX (rasa takut pasar)", +1),
    "spx": ("^GSPC", "S&P 500", -1),
    "gold": ("GC=F", "Emas (futures)", +1),
}
MKT_W = {"dxy": 0.55, "us10y": 0.55, "oil": 0.30, "vix": 0.20, "spx": 0.15, "gold": 0.0}
# normalisasi: perubahan 5 hari (persen) yang dianggap "besar" (skor penuh)
MKT_BIG = {"dxy": 1.2, "us10y": 5.0, "oil": 8.0, "vix": 25.0, "spx": 3.0, "gold": 3.0}

HEADLINE_QUERIES = {
    "fed": "Fed rate hike expectations dollar Treasury yields",
    "oil": "oil prices Strait of Hormuz Iran",
    "geo": "geopolitical risk war safe haven gold",
    "gold": "gold price outlook analysts",
    "macro": "US economy labor market jobs outlook",
}
W = {"data": 0.34, "market": 0.28, "headlines": 0.20, "hist": 0.10, "gold_flow": 0.08}

_mkt = {"at": 0.0, "ok": False, "rows": None}
_mem = {}                    # id berita -> kunci arah (cadangan bila Redis tidak ada)
_hl = {"at": 0.0, "items": None}


def reset():
    _mkt.update(at=0.0, ok=False, rows=None)
    _mem.clear()
    _hl.update(at=0.0, items=None)


def enabled():
    return os.getenv("NEWS_OUTLOOK", "").strip().lower() not in ("off", "0", "no")


def _clamp(x, lo=-1.0, hi=1.0):
    return max(lo, min(hi, x))


# ------------------------------------------------------------------ pasar terkait (Yahoo, tanpa kunci)
def _fetch_one(sym):
    r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                     params={"interval": "1d", "range": "1mo"}, timeout=4, headers=UA)
    r.raise_for_status()
    res = r.json()["chart"]["result"][0]
    closes = [c for c in res["indicators"]["quote"][0]["close"] if c is not None]
    return closes


def market_snapshot(now_ts=None, fetch=None):
    """-> {kunci: {label, last, chg1, chg5, vote, note}}. Gagal per simbol = dilewati. Cache 10 menit."""
    t = time.time() if now_ts is None else now_ts
    ttl = MKT_TTL if _mkt["ok"] else MKT_FAIL_TTL
    if _mkt["at"] and t - _mkt["at"] < ttl and _mkt["rows"] is not None:
        return _mkt["rows"]
    fn = fetch or _fetch_one
    out = {}

    def one(item):
        key, (sym, label, sign) = item
        try:
            c = fn(sym)
        except Exception:  # noqa: BLE001
            return key, None
        if not c or len(c) < 6:
            return key, None
        last = float(c[-1])
        chg1 = (last / float(c[-2]) - 1) * 100
        chg5 = (last / float(c[-6]) - 1) * 100
        return key, {"label": label, "last": round(last, 2), "chg1": round(chg1, 2), "chg5": round(chg5, 2), "sign": sign}

    with ThreadPoolExecutor(max_workers=6) as ex:
        for key, row in ex.map(one, MARKETS.items()):
            if row:
                out[key] = row
    for key, row in out.items():
        big = MKT_BIG[key]
        # gabungan 5 hari (lambat, stabil) dan 1 hari (kecil): tren pasar menjelang berita
        raw = 0.75 * (row["chg5"] / big) + 0.25 * (row["chg1"] / (big / 3))
        row["vote"] = round(_clamp(raw * row["sign"]), 2)
        arah = "naik" if row["chg5"] > 0 else "turun"
        row["note"] = f"{row['label']} {arah} {abs(row['chg5']):.2f}% dalam 5 hari ({row['chg1']:+.2f}% hari ini)"
    _mkt.update(at=t, ok=bool(out), rows=out)
    return out


def market_vote(rows):
    """Satu suara dari pasar: dolar, imbal hasil, minyak, VIX, saham (emas sendiri dipisah)."""
    use = [(k, r) for k, r in (rows or {}).items() if MKT_W.get(k)]
    if len(use) < 2:
        return None, "pasar terkait belum terbaca cukup (minimal 2 dari 5)"
    ws = sum(MKT_W[k] for k, _ in use)
    v = sum(MKT_W[k] * r["vote"] for k, r in use) / ws
    return round(_clamp(v * 1.6), 2), "; ".join(r["note"] for _, r in use)


# ------------------------------------------------------------------ data USD pekan ini (kalender)
def week_data(typ, rows, now_ts=None, until_ts=None):
    """Baca data USD yang SUDAH rilis (Actual ada) dalam 8 hari terakhir. Hanya yang punya aturan arah.
    -> (vote, daftar item). Bobot x2 untuk data yang relevan dengan jenis berita."""
    t = time.time() if now_ts is None else now_ts
    keys = LEADING.get(typ, ())
    items = []
    for ev in news_calendar.from_rows(rows or [], allowed={"high", "medium"}):
        if ev["currency"] != "USD" or not ev.get("actual") or ev.get("sign") is None:
            continue
        et = datetime.fromisoformat(ev["t0"]).timestamp()
        if until_ts is not None and et >= until_ts - 60:                 # rilis yang sama atau sesudahnya bukan bahan SEBELUM berita
            continue
        age_h = (t - et) / 3600.0
        if age_h < 0 or age_h > 8 * 24:
            continue
        rd = news_calendar.reading(ev)
        f, a = news.parse_num(ev.get("forecast")), news.parse_num(ev.get("actual"))
        if f is None or a is None or not ev.get("unit"):
            continue
        z = _clamp(((a - f) / ev["unit"]) * ev["sign"] / 2.0)          # kuat untuk USD = +, berarti emas turun
        low = ev["title"].lower()
        rel = any(k in low for k in keys)
        w = (2.0 if rel else 1.0) * (1.0 if age_h <= 48 else 0.6)
        items.append({"title": ev["title"], "actual": ev["actual"], "forecast": ev["forecast"], "relevant": rel,
                      "gold_vote": round(-z, 2), "weight": w, "text": rd.get("text")})
    if not items:
        return None, items
    ws = sum(i["weight"] for i in items)
    v = sum(i["weight"] * i["gold_vote"] for i in items) / ws
    return round(_clamp(v * 1.4), 2), items


# ------------------------------------------------------------------ judul berita banyak topik
def broad_headlines(typ, now_ts=None, fetch=None):
    t = time.time() if now_ts is None else now_ts
    if _hl["items"] is not None and t - _hl["at"] < 600:
        return _hl["items"]
    qs = [news_context.QUERIES.get(typ, typ)] + list(HEADLINE_QUERIES.values())
    items, seen = [], set()

    def one(q):
        try:
            txt = fetch(q) if fetch else news_context._http_text(news_context._rss_url(q))
            return news_context.parse_rss(txt, limit=10)
        except Exception:  # noqa: BLE001
            return []

    with ThreadPoolExecutor(max_workers=6) as ex:
        for rows in ex.map(one, qs):
            for r in rows:
                if r["title"] not in seen and (not r.get("ts") or t - r["ts"] <= news_context.MAX_AGE_H * 3600):
                    seen.add(r["title"])
                    items.append(r)
    _hl.update(at=t, items=items)
    return items


# ------------------------------------------------------------------ penggabungan
def _hist_vote(summ):
    n = (summ or {}).get("n", 0)
    if n < 3:
        return None, "riwayat belum cukup"
    u = summ["up60"]
    shrink = n / (n + 6.0)
    v = _clamp((u["rate"] - 0.5) * 2 * shrink)
    return round(v, 2), f"{u['k']} dari {n} kejadian lalu emas naik di menit ke-60 (ditahan, sampel kecil)"


def _label(v):
    return "BUY" if v > 0.15 else "SELL" if v < -0.15 else "netral"


def compute(typ, summ, rows=None, mkt=None, headlines=None, now_ts=None, until_ts=None):
    """Skor mentah (belum dikunci). rows = baris feed kalender; mkt/headlines bisa disuntik (tes)."""
    t = time.time() if now_ts is None else now_ts
    mkt = market_snapshot(t) if mkt is None else mkt
    headlines = broad_headlines(typ, t) if headlines is None else headlines
    parts = []

    dv, ditems = week_data(typ, rows, t, until_ts)
    parts.append({"key": "data", "label": "Data USD pekan ini", "vote": dv, "weight": W["data"],
                  "note": (f"{len(ditems)} rilis terbaca; "
                           + ", ".join(f"{i['title']} {i['actual']} vs {i['forecast']}" for i in sorted(ditems, key=lambda x: -x['weight'])[:4]))
                  if ditems else "belum ada data USD pekan ini yang terbaca (Actual kosong)"})
    mv, mnote = market_vote(mkt)
    parts.append({"key": "market", "label": "Dolar, imbal hasil, minyak, VIX", "vote": mv, "weight": W["market"], "note": mnote})
    sent = news_context.sentiment(headlines)
    parts.append({"key": "headlines", "label": "Berita dunia (Fed, perang, minyak, tarif)",
                  "vote": round(sent["score"], 2) if sent["usable"] else None, "weight": W["headlines"],
                  "note": f"{len(headlines)} judul dari {len(HEADLINE_QUERIES) + 1} topik; skor kamus {sent['score']:+.2f} dari {sent['n_hits']} judul bermakna"})
    hv, hnote = _hist_vote(summ)
    parts.append({"key": "hist", "label": "Riwayat reaksi emas", "vote": hv, "weight": W["hist"], "note": hnote})
    g = (mkt or {}).get("gold")
    gv = None
    if g:
        # emas yang sudah jatuh/naik tajam sebelum berita cenderung memantul balik pada kejutan berlawanan: bobot kecil, KONTRA
        gv = round(_clamp(-g["chg5"] / MKT_BIG["gold"]) * 0.5, 2)
    parts.append({"key": "gold_flow", "label": "Posisi emas sebelum berita", "vote": gv, "weight": W["gold_flow"],
                  "note": g["note"] + " (ruang pantul, bobot kecil)" if g else "harga emas harian belum terbaca"})

    have = [p for p in parts if p["vote"] is not None]
    out = {"parts": parts, "available": len(have), "score": None, "raw_direction": "WAIT", "confidence": 0,
           "market": mkt, "week_items": ditems, "headlines": headlines[:8], "reasons": []}
    if len(have) < MIN_SOURCES:
        out["reasons"].append(f"Sumber data terbaca {len(have)} dari {len(parts)}; minimal {MIN_SOURCES} agar arah dikeluarkan.")
        return out
    wsum = sum(p["weight"] for p in have)
    s = sum(p["weight"] * p["vote"] for p in have) / wsum
    cov = wsum / sum(p["weight"] for p in parts)
    out["score"] = round(s, 3)
    out["coverage"] = round(cov, 2)
    agree = sum(1 for p in have if p["vote"] * s > 0 and abs(p["vote"]) >= 0.15)
    out["agree"] = agree
    if abs(s) < FLOOR:
        out["reasons"].append(f"Sumber saling meniadakan (skor {s:+.2f}). Tidak ada arah yang unggul: lebih baik tidak entry sebelum berita.")
        return out
    out["raw_direction"] = "BUY" if s > 0 else "SELL"
    out["confidence"] = min(CONF_CAP, round(min(1.0, abs(s) / 0.5) * 100 * (0.5 + 0.5 * cov) * (1.0 if agree >= 3 else 0.8)))
    out["strength"] = "KUAT" if abs(s) >= 0.4 else "SEDANG" if abs(s) >= 0.2 else "LEMAH"
    return out


# ------------------------------------------------------------------ penguncian
def _kv_get(eid):
    try:
        import notify
        raw = notify.kv_get(KV_PREFIX + eid)
        if raw:
            v = json.loads(raw)
            if isinstance(v, dict) and v.get("dir") in ("BUY", "SELL", "WAIT"):
                return v
    except Exception:  # noqa: BLE001
        pass
    return _mem.get(eid)


def _kv_set(eid, rec):
    _mem[eid] = rec
    try:
        import notify
        notify.kv_set(KV_PREFIX + eid, json.dumps(rec), ttl=KV_TTL)
    except Exception:  # noqa: BLE001
        pass


def lock(eid, raw, minutes_left, now_ts=None):
    """Terapkan penguncian. minutes_left = menit sampai rilis (negatif/0 = sudah rilis).
    Kembalikan {dir, frozen, flipped, locked_at, note}."""
    t = time.time() if now_ts is None else now_ts
    cur = _kv_get(eid)
    frozen_now = minutes_left <= FREEZE_MIN
    s = raw.get("score")
    nd = raw.get("raw_direction", "WAIT")
    if cur and cur.get("dir") in ("BUY", "SELL"):
        if cur.get("frozen"):
            return {**cur, "note": "Arah dibekukan sejak %d menit sebelum rilis; tidak berubah lagi." % FREEZE_MIN}
        flipped = False
        d = cur["dir"]
        if s is not None and nd in ("BUY", "SELL") and nd != d and abs(s) >= FLIP:
            d, flipped = nd, True
        rec = {"dir": d, "frozen": frozen_now, "locked_at": cur.get("locked_at", t), "score": s,
               "flipped": bool(cur.get("flipped")) or flipped}
        if frozen_now or flipped or rec["score"] != cur.get("score"):
            _kv_set(eid, rec)
        note = ("Arah berbalik karena data baru menembus batas (skor %+.2f)." % s) if flipped else \
               ("Arah dipertahankan: skor baru belum melewati batas balik %.2f." % FLIP if nd not in (d, "WAIT") else "")
        return {**rec, "note": note}
    if nd in ("BUY", "SELL"):
        rec = {"dir": nd, "frozen": frozen_now, "locked_at": t, "score": s, "flipped": False}
        _kv_set(eid, rec)
        return {**rec, "note": "Arah pertama dikunci."}
    if frozen_now and cur is None:
        rec = {"dir": "WAIT", "frozen": True, "locked_at": t, "score": s, "flipped": False}
        _kv_set(eid, rec)
        return {**rec, "note": "Tidak ada arah yang unggul; dibekukan sebagai TUNGGU."}
    return {"dir": "WAIT", "frozen": False, "locked_at": None, "score": s, "flipped": False, "note": ""}


# ------------------------------------------------------------------ keluaran untuk tab NEWS
def build(ev, summ, rows, minutes_left, now_ts=None, mkt=None, headlines=None):
    """Satu fungsi untuk app.py. minutes_left: menit sampai rilis (positif = belum rilis)."""
    t = time.time() if now_ts is None else now_ts
    if minutes_left <= 0 and not _kv_get(ev["id"]):
        # sudah rilis dan tidak pernah ada arah terkunci: jangan menghitung baru memakai data sesudah rilis
        return {"kind": "ARAH", "direction": "WAIT", "strength": None, "confidence": 0, "score": None, "levels": None,
                "straddle": None, "factors": [], "frozen": True, "flipped": False, "locked_at": None, "available": 0,
                "parts": [], "market": None, "week_items": [], "headlines": [],
                "reasons": ["Tidak ada arah terkunci sebelum rilis ini, dan arah baru tidak dihitung sesudah angka keluar "
                            "(itu akan memakai data yang sudah mengandung hasil)."]}
    raw = compute(ev["type"], summ, rows, mkt=mkt, headlines=headlines, now_ts=t,
                  until_ts=datetime.fromisoformat(ev["t0"]).timestamp())
    lk = lock(ev["id"], raw, minutes_left, t)
    d = lk["dir"]
    conf = raw["confidence"] if d == raw["raw_direction"] else min(raw["confidence"], 45)
    reasons = []
    if d in ("BUY", "SELL"):
        top = sorted([p for p in raw["parts"] if p["vote"] is not None and p["vote"] * (1 if d == "BUY" else -1) > 0.1],
                     key=lambda p: -abs(p["vote"]) * p["weight"])[:3]
        against = [p for p in raw["parts"] if p["vote"] is not None and p["vote"] * (1 if d == "BUY" else -1) < -0.1]
        reasons.append(f"Arah news {d}: pendorong utama {', '.join(p['label'] for p in top) or 'skor gabungan'}.")
        if against:
            reasons.append("Faktor yang berlawanan: " + ", ".join(p["label"] for p in against) + ". Itu sebabnya ini bukan kepastian.")
    reasons += raw["reasons"]
    if lk.get("note"):
        reasons.append(lk["note"])
    reasons.append("Arah ini DIKUNCI dan tidak dihitung ulang dari harga. Tidak ada level entry: Anda yang menentukan entry "
                   "1-5 menit sebelum rilis. Kejutan angka bisa membalik arah; pakai ukuran kecil dan SL ketat.")
    return {"kind": "ARAH", "direction": d, "strength": raw.get("strength") if d == raw["raw_direction"] else "TERKUNCI",
            "confidence": conf, "score": raw["score"], "levels": None, "straddle": None, "factors": [],
            "frozen": bool(lk.get("frozen")), "flipped": bool(lk.get("flipped")), "locked_at": lk.get("locked_at"),
            "available": raw["available"], "parts": [{**p, "vote_name": None if p["vote"] is None else _label(p["vote"])}
                                                     for p in raw["parts"]],
            "market": raw["market"], "week_items": raw["week_items"], "headlines": raw["headlines"],
            "reasons": reasons}


def verdict(outlook, sur):
    """Setelah rilis: bandingkan arah terkunci dengan angka (Actual vs Forecast). Tanpa harga, tanpa level."""
    if not outlook or outlook.get("direction") not in ("BUY", "SELL"):
        return None
    if not sur or sur.get("stage") != "actual" or not sur.get("bias"):
        return {"state": "MENUNGGU_ANGKA", "text": "Angka Actual belum terbaca. Arah terkunci tetap " + outlook["direction"] + "."}
    ok = sur["bias"] == outlook["direction"]
    return {"state": "SESUAI" if ok else "BERLAWANAN", "actual_bias": sur["bias"],
            "text": (f"Angka rilis searah dengan arah terkunci ({outlook['direction']})." if ok else
                     f"Angka rilis berlawanan: angka condong {sur['bias']}, arah terkunci {outlook['direction']}. "
                     "Jangan menambah posisi searah arah terkunci.")}
