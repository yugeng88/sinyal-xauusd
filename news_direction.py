"""ARAH NEWS TERKUNCI (v19.43, gabungan v19.41 + faktor Fed/geopolitik/indikator pendahulu dari news_macro): satu arah BUY/SELL untuk emas saat berita, dikunci sebelum rilis.

Masalah yang diperbaiki: arah pra-news lama memakai tren H1 dan harga sekarang, sehingga berubah-ubah mengikuti harga
(NFP 4 Des: SELL dari harga, padahal emas naik 66 poin). Sekarang:

  - Arah dihitung SEKALI pada T-30 menit (NEWS_LOCK_MIN) dari data makro yang dibekukan pada saat itu, lalu DIKUNCI.
    Harga bergerak sesudahnya tidak mengubah arah. Tanpa level entry/SL/TP.
  - Sumber (semua tanpa kunci API): imbal hasil 10 tahun, indeks dolar, minyak WTI, VIX, Nasdaq futures
    (Yahoo Finance, gerak 24 jam dan 3 hari dikali korelasi aktual dengan emas 30 hari terakhir),
    judul berita tentang berita itu sendiri, data USD pekan ini (Actual vs Forecast dari kalender), judul makro (minyak/Iran, dolar dan yield), ekspektasi Fed, geopolitik, indikator pendahulu per jenis berita
    (mis. klaim pengangguran, ISM, ADP untuk NFP),
    riwayat reaksi berita ini, dan Forecast vs Previous.
  - Tren harga H1 TIDAK dipakai. Data hanya yang berstempel waktu <= T-30, jadi hitung ulang di instance mana pun
    memberi hasil yang sama (dan hasilnya juga disimpan di Redis bila ada).

Batas jujur: ini kecenderungan dari data, bukan prediksi angka rilis. Belum ada backtest (data minyak/dolar historis
tidak ada di aplikasi). Akurasinya dicatat di Riwayat sinyal news (jenis BIAS) agar terukur.
"""
from __future__ import annotations

import json
import math
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

import news_context
import news_calendar
import news_macro
import news_outlook
import notify

OFF = ("0", "off", "false", "no")
KEY = "nwdir:"
TTL = 30 * 86400
CONF_CAP = 60
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1mo&interval=1h"
DRIVERS = {   # kunci: (simbol Yahoo, nama, bobot, korelasi awal dengan emas bila data kurang)
    "DXY": ("DX-Y.NYB", "Indeks dolar", 0.18, -0.4),
    "US10Y": ("^TNX", "Imbal hasil 10 tahun", 0.18, -0.3),
    "OIL": ("CL=F", "Minyak WTI", 0.10, -0.1),
    "VIX": ("^VIX", "VIX", 0.05, 0.0),
    "NQ": ("NQ=F", "Nasdaq futures", 0.05, 0.0),
}
GOLD_SYM = "GC=F"
MACRO_Q = ["oil prices Iran Hormuz", "dollar index Treasury yields"]   # Fed, geopolitik, indikator pendahulu: news_macro
_cache = {}      # kunci -> (waktu, nilai)
_mem = {}        # id berita -> catatan kunci (cadangan bila Redis tidak ada)


def enabled():
    return os.getenv("NEWS_DIRECTION", "1").strip().lower() not in OFF


def lock_min():
    try:
        v = float(os.getenv("NEWS_LOCK_MIN", "") or 30)
    except ValueError:
        v = 30.0
    return v if v >= 6 else 30.0


def reset():
    _cache.clear()
    _mem.clear()


def _clamp(x, lo=-1.0, hi=1.0):
    return max(lo, min(hi, x))


# ------------------------------------------------------------------ data pasar
def _http_json(url, timeout=4.0):
    r = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0 (sinyal-xauusd)"})
    r.raise_for_status()
    return r.json()


def parse_yahoo(js):
    """Seri close per jam (UTC) dari respons Yahoo chart. Kembalikan pd.Series atau None."""
    try:
        res = js["chart"]["result"][0]
        ts = res["timestamp"]
        cl = res["indicators"]["quote"][0]["close"]
        s = pd.Series(cl, index=pd.to_datetime(ts, unit="s", utc=True), dtype="float64").dropna()
        return s if len(s) >= 30 else None
    except (KeyError, IndexError, TypeError, ValueError):
        return None


def fetch_series(fetch=None, now_ts=None):
    """Seri jam untuk semua pendorong + emas. Cache 10 menit. Mengembalikan (dict, galat)."""
    t = time.time() if now_ts is None else now_ts
    syms = {k: v[0] for k, v in DRIVERS.items()}
    syms["GOLD"] = GOLD_SYM

    def one(item):
        k, sym = item
        c = _cache.get("y:" + sym)
        if c and t - c[0] < 600:
            return k, c[1], None
        try:
            s = parse_yahoo((fetch or _http_json)(YAHOO.format(sym=sym)))
            if s is None:
                raise ValueError("data kosong")
            _cache["y:" + sym] = (t, s)
            return k, s, None
        except Exception as e:  # noqa: BLE001
            return k, (c[1] if c else None), f"{k}: {type(e).__name__}"

    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(one, syms.items()))
    return {k: s for k, s, _ in res if s is not None}, [e for _, _, e in res if e]


def driver_factor(key, series, gold, as_of):
    """Nilai -1..+1 untuk EMAS dari gerak pendorong sampai `as_of` dikali korelasi aktual 30 hari dengan emas."""
    sym, name, w, prior = DRIVERS[key]
    s = series.loc[:as_of]
    if len(s) < 30:
        return None
    last = float(s.iloc[-1])
    ref24 = float(s.loc[:as_of - pd.Timedelta(hours=24)].iloc[-1]) if len(s.loc[:as_of - pd.Timedelta(hours=24)]) else None
    ref72 = float(s.loc[:as_of - pd.Timedelta(hours=72)].iloc[-1]) if len(s.loc[:as_of - pd.Timedelta(hours=72)]) else None
    daily = s.resample("1D").last().dropna().pct_change().dropna()
    sd = float(daily.tail(30).std()) if len(daily) >= 8 else 0.0
    if not ref24 or not ref72 or sd <= 0:
        return None
    z24 = _clamp(((last / ref24 - 1) / sd), -2, 2) / 2
    z72 = _clamp(((last / ref72 - 1) / (sd * math.sqrt(3))), -2, 2) / 2
    z = 0.5 * z24 + 0.5 * z72
    corr, how = prior, "korelasi awal (data kurang)"
    if gold is not None:
        g = gold.loc[:as_of].resample("1D").last().dropna().pct_change().dropna()
        j = pd.concat([g, daily], axis=1, join="inner").dropna().tail(30)
        if len(j) >= 15:
            c = float(j.iloc[:, 0].corr(j.iloc[:, 1]))
            if c == c:
                corr, how = c, f"korelasi 30 hari dengan emas {c:+.2f}"
    v = _clamp(z * corr * 2)
    arah = "naik" if z > 0.05 else "turun" if z < -0.05 else "datar"
    return {"key": key, "name": name, "value": round(v, 2), "weight": w, "additive": False,
            "note": f"{name} {arah} (24 jam {(last / ref24 - 1) * 100:+.2f}%, 3 hari {(last / ref72 - 1) * 100:+.2f}%); {how}"}


# ------------------------------------------------------------------ judul berita
BULL = dict(news_context.BULL_GOLD)
BEAR = dict(news_context.BEAR_GOLD)
BULL.update({"payrolls miss": 0.8, "adp misses": 0.7, "private payrolls rose less": 0.7, "weak adp": 0.7, "softer jobs": 0.7,
             "jobless claims rise": 0.5, "hike bets fade": 0.8, "tempers rate hike": 0.8, "eases rate hike": 0.7,
             "rate hike bets cool": 0.7, "dollar slips": 0.6, "dollar retreats": 0.6, "dollar eases": 0.5, "oil falls": 0.5,
             "oil drops": 0.5, "oil slides": 0.5, "ceasefire": 0.3, "inflation cools": 0.7, "yields slip": 0.5})
BEAR.update({"payrolls beat": 0.8, "adp beats": 0.7, "private payrolls rose more": 0.7, "stronger-than-expected jobs": 0.8,
             "stronger than expected": 0.6, "jobless claims fall": 0.5, "hike bets rise": 0.8, "50-basis-point hike": 0.6,
             "dollar climbs": 0.7, "dollar firms": 0.5, "dollar strengthens": 0.7, "oil surges": 0.5, "oil jumps": 0.5,
             "oil climbs": 0.4, "yields climb": 0.6, "yields hit": 0.4, "inflation heats": 0.7, "hot jobs": 0.7})


def score_titles(items):
    sc = []
    for r in items:
        low = (r.get("title") or "").lower()
        b = sum(w for p, w in BULL.items() if p in low)
        s = sum(w for p, w in BEAR.items() if p in low)
        if b or s:
            sc.append(_clamp(b - s))
    return (round(sum(sc) / len(sc), 2) if sc else 0.0), len(sc)


def headlines(queries, as_of, fetch=None, now_ts=None):
    """Judul <= as_of dan maksimal 36 jam sebelumnya. Cache 10 menit; tidak pernah melempar error."""
    t = time.time() if now_ts is None else now_ts
    cut = as_of.timestamp()

    def one(q):
        c = _cache.get("h:" + q)
        if c and t - c[0] < 600:
            return c[1]
        try:
            rows = news_context.parse_rss((fetch or news_context._http_text)(news_context._rss_url(q)), limit=40)
            _cache["h:" + q] = (t, rows)
            return rows
        except Exception:  # noqa: BLE001
            return c[1] if c else []

    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, queries))
    seen, out = set(), []
    for rows in res:
        for r in rows:
            k = re.sub(r"\W+", " ", (r.get("title") or "").lower()).strip()
            ts = r.get("ts")
            if k in seen or (ts is not None and (ts > cut or cut - ts > 36 * 3600)):
                continue
            seen.add(k)
            out.append(r)
    return out


# ------------------------------------------------------------------ gabungan
def _label(s):
    a = abs(s)
    return "SEDANG" if a >= 0.30 else "LEMAH" if a >= 0.12 else "TIPIS"


def compute(ev, summ, sur, as_of, fetch_json=None, fetch_rss=None, now_ts=None, fetch_rows=None):
    """Hitung arah dari data berstempel <= as_of. Deterministik untuk as_of yang sama."""
    as_of = pd.Timestamp(as_of)
    fx, notes = [], []
    series, errs = fetch_series(fetch_json, now_ts)
    gold = series.get("GOLD")
    for k in DRIVERS:
        f = driver_factor(k, series[k], gold, as_of) if k in series else None
        if f:
            fx.append(f)
    typ = ev.get("type", "CPI")
    ev_q = news_context.QUERIES.get(typ, news_context.QUERIES["CPI"])
    ev_items = headlines([ev_q], as_of, fetch_rss, now_ts)
    mk_items = headlines([news_context.COMMON_Q] + MACRO_Q, as_of, fetch_rss, now_ts)
    for key, name, items, w in (("EVT", "Judul tentang berita ini", ev_items, 0.15), ("MKT", "Judul makro (minyak, Fed, dolar)", mk_items, 0.15)):
        sc, n = score_titles(items)
        if n >= 3:
            fx.append({"key": key, "name": name, "value": round(sc, 2), "weight": w, "additive": False,
                       "note": f"{n} dari {len(items)} judul beraroma; skor {sc:+.2f} untuk emas"})
    # v19.43: data USD pekan ini yang SUDAH rilis sebelum as_of (ADP, klaim, JOLTS, ISM, dst): Actual vs Forecast (news_outlook)
    try:
        rows = (fetch_rows or news_calendar._feed_all)()
    except Exception:  # noqa: BLE001
        rows = None
    try:
        dv, ditems = news_outlook.week_data(typ, rows, as_of.timestamp(), until_ts=pd.Timestamp(ev["t0"]).timestamp())
    except Exception:  # noqa: BLE001
        dv, ditems = None, []
    if dv is not None and ditems:
        top = sorted(ditems, key=lambda x: -x["weight"])[:4]
        fx.append({"key": "DATA", "name": "Data USD pekan ini (Actual vs Forecast)", "value": round(dv, 2), "weight": 0.30, "additive": False,
                   "note": f"{len(ditems)} rilis terbaca; " + ", ".join(f"{i['title']} {i['actual']} vs {i['forecast']}" for i in top)})
    # v19.42: Fed, geopolitik, dan indikator pendahulu per jenis berita (kamus dan kueri dari news_macro)
    qs = {"FED": news_macro.Q_FED, "GEO": news_macro.Q_GEO, "LEAD": news_macro.Q_LEAD.get(typ, news_macro.Q_LEAD["CPI"])}
    for key, name, q, pos, neg, sign, w, what in (
            ("FED", "Ekspektasi Fed", qs["FED"], news_macro.HOT, news_macro.COLD, -1, 0.15, "nada hawkish/ekspektasi kenaikan bunga"),
            ("LEAD", "Indikator pendahulu", qs["LEAD"], news_macro.HOT, news_macro.COLD, -1, 0.15, "indikator menjelang rilis lebih panas dari perkiraan"),
            ("GEO", "Geopolitik & dunia", qs["GEO"], news_macro.GEO_UP, news_macro.GEO_DOWN, +1, 0.06, "eskalasi (safe haven)")):
        sc, hits, tot = news_macro._score(headlines([q], as_of, fetch_rss, now_ts), pos, neg)
        if hits >= 3:
            fx.append({"key": key, "name": name, "value": round(sign * sc, 2), "weight": w, "additive": False,
                       "note": f"skor {sc:+.2f} dari {hits} judul: {what} " + ("dominan" if abs(sc) >= 0.15 else "tidak dominan")})
    n = (summ or {}).get("n", 0)
    if n >= 3:
        u = summ["up60"]
        v = (u["rate"] - 0.5) * 2 * (n / (n + 4.0))
        fx.append({"key": "HIST", "name": "Riwayat reaksi berita ini", "value": round(v, 2), "weight": 0.12, "additive": False,
                   "note": f"{u['k']} dari {n} kejadian emas naik di menit ke-60 (sampel kecil ditahan)"})
    if sur and sur.get("stage") == "forecast" and abs(sur.get("v", 0)) > 0:
        fx.append({"key": "FCST", "name": "Forecast vs Previous", "value": round(sur["v"], 2), "weight": 0.10, "additive": True,
                   "note": sur.get("text", "")})
    main = [f for f in fx if not f["additive"]]
    wsum = sum(f["weight"] for f in main)
    total_w = sum(v[2] for v in DRIVERS.values()) + 0.15 + 0.15 + 0.12 + 0.15 + 0.15 + 0.06 + 0.30
    out = {"as_of": as_of.isoformat(), "errors": errs, "factors": fx, "n_main": len(main)}
    if len(main) < 3 or wsum == 0:
        out.update(direction="WAIT", strength=None, confidence=0, score=None)
        out["why"] = f"Data belum cukup ({len(main)} dari minimal 3 faktor utama terbaca)." + (f" Galat: {', '.join(errs[:3])}." if errs else "")
        return out
    base = sum(f["weight"] * f["value"] for f in main) / wsum
    s = _clamp(base + sum(f["weight"] * f["value"] for f in fx if f["additive"]))
    cover = min(1.0, wsum / total_w)
    out["score"] = round(s, 3)
    if abs(s) < 0.02:
        out.update(direction="WAIT", strength=None, confidence=0, why="Faktor saling meniadakan; tidak ada arah yang unggul.")
        return out
    d = "BUY" if s > 0 else "SELL"
    agree = sum(1 for f in main if f["value"] * s > 0.02)
    out.update(direction=d, strength=_label(s), confidence=min(CONF_CAP, round(abs(s) * 100 * cover * 1.5)),
               agree=agree, of=len(main), coverage=round(cover, 2))
    return out


def _load(eid):
    raw = notify.kv_get(KEY + eid)
    if raw:
        try:
            v = json.loads(raw)
            if isinstance(v, dict):
                return v
        except (TypeError, ValueError):
            pass
    return _mem.get(eid)


def _save(eid, rec):
    _mem[eid] = rec
    notify.kv_set(KEY + eid, json.dumps(rec), ttl=TTL)


def lock_at(ev):
    return pd.Timestamp(ev["t0"]) - pd.Timedelta(minutes=lock_min())


def get_locked(ev, summ=None, sur=None, now=None, compute_fn=None):
    """Catatan terkunci untuk berita. Sebelum T-30: None. Sesudahnya dihitung sekali lalu disimpan; selalu sama."""
    now = pd.Timestamp(now) if now is not None else pd.Timestamp.now(tz="UTC")
    la = lock_at(ev)
    if now < la:
        return None
    rec = _load(ev["id"])
    if rec:
        return rec
    t0 = pd.Timestamp(ev["t0"])
    res = (compute_fn or compute)(ev, summ, sur, la)
    rec = {k: res.get(k) for k in ("direction", "strength", "confidence", "score", "agree", "of", "coverage", "why", "as_of", "errors")}
    rec["factors"] = res.get("factors", [])
    rec["locked_at"] = now.isoformat()
    ok = rec["direction"] in ("BUY", "SELL") or res.get("n_main", 0) >= 3
    if ok or (t0 - now) <= pd.Timedelta(minutes=5):      # data gagal: coba lagi sampai T-5, lalu kunci apa adanya
        _save(ev["id"], rec)
    return rec


def peek(ev):
    """Baca catatan terkunci tanpa menghitung (dipakai setelah rilis)."""
    return _load(ev["id"])


def signal(ev, summ=None, sur=None, now=None, compute_fn=None):
    """Bentuk sinyal untuk tab NEWS dan notifikasi: tanpa level, tanpa straddle."""
    now = pd.Timestamp(now) if now is not None else pd.Timestamp.now(tz="UTC")
    out = {"kind": "PRA", "direction": "WAIT", "strength": None, "confidence": 0, "levels": None, "straddle": None,
           "score": None, "factors": [], "reasons": [], "locked": False}
    la = lock_at(ev)
    if now < la:
        out["lock_at"] = la.isoformat()
        out["reasons"] = [f"Arah news dikunci {lock_min():g} menit sebelum rilis, dari data makro pada saat itu.",
                           "Sebelum itu tidak ada arah yang ditampilkan, supaya tidak berubah-ubah mengikuti harga."]
        return out
    rec = get_locked(ev, summ, sur, now, compute_fn)
    out.update(lock_at=la.isoformat(), locked_at=rec.get("locked_at"), as_of=rec.get("as_of"))
    if rec.get("direction") not in ("BUY", "SELL"):
        out["reasons"] = [rec.get("why") or "Tidak ada arah yang unggul.", "Tidak dipaksakan: tanpa arah yang jelas, tunggu reaksi setelah rilis."]
        out["locked"] = True
        return out
    fx = sorted(rec["factors"], key=lambda f: -abs(f["value"] * f["weight"]))
    out.update(direction=rec["direction"], strength=rec["strength"], confidence=rec["confidence"], score=rec["score"],
               factors=rec["factors"], locked=True, agree=rec.get("agree"), of=rec.get("of"))
    out["reasons"] = [
        f"ARAH {rec['direction']} dikunci dan tidak berubah walau harga bergerak. Dasarnya data makro sampai {lock_min():g} menit sebelum rilis, bukan harga sekarang.",
        f"{rec.get('agree')} dari {rec.get('of')} faktor utama searah. Faktor terkuat: " + "; ".join(f["name"] for f in fx[:3]) + ".",
        "Tanpa level entry. Masuk 1-5 menit sebelum rilis dengan ukuran kecil: arah ini taruhan pada angka rilis, bukan jaminan, dan spread melebar saat rilis."]
    return out
