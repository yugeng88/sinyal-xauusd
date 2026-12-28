"""v19.71: analisis AI (arah XAUUSD) untuk berita HIGH di Kalender yang tidak masuk Radar.

Hemat: satu panggilan per jam rilis per tahap (2 jam sebelum, lalu sesudah rilis), maks CAL_AI_MAX per hari.
"""
import json
import os
import time
from datetime import datetime, timedelta, timezone

import news_context
import notify

PRA_S, PASCA_S, TUNDA_S = 2 * 3600, 3 * 3600, 300
news_context.QUERIES.setdefault("CAL", "Federal Reserve US dollar gold price")


def _ts(iso):
    return datetime.fromisoformat(str(iso).replace("Z", "+00:00")).timestamp()


def jalankan(events, harga, skor_h1, get, now=None, post=None, fetch_rss=None):
    """Tempelkan e["ai"] ke berita high. get = pembaca Redis. Tidak pernah melempar error."""
    now = time.time() if now is None else now
    groups = {}
    for e in events:
        if e.get("impact") == "high":
            groups.setdefault((e["t0"], e.get("currency")), []).append(e)
    for (t0, cur), evs in groups.items():
        try:
            d = _ts(t0) - now
            stage = "pra" if 0 < d <= PRA_S else "pasca" if -PASCA_S <= d <= -TUNDA_S else None
            res = None
            if stage and news_context.ai_enabled():
                res = _analisis(t0, cur, evs, stage, harga, skor_h1, get, now, post, fetch_rss)
            for e in evs:
                key = f"calai:{e['id']}"
                if res:
                    notify.kv_set(key, json.dumps(res), ttl=2 * 86400)
                saved = json.dumps(res) if res else get(key)
                if saved:
                    e["ai"] = json.loads(saved)
        except Exception as x:  # noqa: BLE001 - satu berita gagal tidak menghentikan yang lain
            print("cal_ai:", type(x).__name__, str(x)[:100], flush=True)


def _analisis(t0, cur, evs, stage, harga, skor_h1, get, now, post, fetch_rss):
    ada_actual = any(e.get("actual") for e in evs)
    key = f"cal:{t0}:{cur}:{stage}:{int(ada_actual)}"
    day = f"calai_n:{datetime.fromtimestamp(now, timezone.utc):%Y%m%d}"
    used = int(get(day) or 0)
    if not get(f"ai:{key}") and used >= int(os.getenv("CAL_AI_MAX") or 10):
        return None
    hl = news_context.collect_headlines("CAL", now, fetch_rss)
    sent = news_context.sentiment(hl["items"])
    payload = {
        "berita": {"jenis": [e["title"] for e in evs][:8], "mata_uang": cur, "waktu_rilis_utc": t0,
                   "fase": "PRA" if stage == "pra" else "PASCA"},
        "angka": [{"judul": e["title"], "forecast": e.get("forecast"), "previous": e.get("previous"),
                   "actual": e.get("actual"), "bacaan": ((e.get("reading") or {}).get("text") or "")[:160]}
                  for e in evs][:8],
        "judul_berita": [r["title"][:140] for r in hl["items"][:8]],
        "sentimen_kamus": {"skor": sent.get("score"), "judul_terbaca": sent.get("n_hits")},
        "harga": {"emas_sekarang": harga, "skor_tren_h1": skor_h1},
    }
    baru = not get(f"ai:{key}")
    res = news_context.ai_analyze(payload, key, now, timeout=float(os.getenv("NEWS_AI_TIMEOUT") or 20), post=post)
    if not res.get("ok"):
        return None
    if baru:
        notify.kv_set(day, used + 1, ttl=2 * 86400)
    out = {k: res.get(k) for k in ("bias", "confidence", "summary", "risks")}
    out["tahap"] = "sebelum rilis" if stage == "pra" else "sesudah rilis"
    if out["bias"] in ("BUY", "SELL"):
        wib = datetime.fromisoformat(t0.replace("Z", "+00:00")).astimezone(timezone(timedelta(hours=7)))
        notify.deliver(f"calai:{key}", f"XAUUSD · AI NEWS {out['bias']} ({out['confidence']}%)",
                       f"{cur} {evs[0]['title']} {wib:%H:%M} WIB, {out['tahap']}.\n{out['summary']}\n"
                       "Arah dari AI, tanpa level entry. Bukan saran investasi.",
                       priority=4, click=os.getenv("APP_URL"))
    return out
