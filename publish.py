"""Dasbor tanpa server (v19.66): worker menulis hasil API ke cabang `data` di repo, halaman GitHub Pages membacanya.

Tidak menambah pemakaian Upstash yang berarti: nilai yang ditulis worker diingat di memori.
"""
import base64
import json
import os
import subprocess
import tempfile
import time
from datetime import datetime

import app as A
import cal_ai
import news_context
import notify

_kv = {}                      # salinan nilai Redis (hanya worker yang menulis kunci-kunci ini)
_prev = {"api": {}, "slow": 0.0, "push": 0.0}
SLOW_S = 600                  # berita diperbarui tiap 10 menit
IDLE_S = 1800                 # saat MT5 diam (pasar tutup) sumber cadangan cukup tiap 30 menit
_set, _get = notify.kv_set, notify.kv_get


def _set_cached(key, value, ttl=172800):
    _kv[key] = str(value)
    _set(key, value, ttl)


def _get_cached(key):
    if key not in _kv:
        _kv[key] = _get(key)
    return _kv[key]


notify.kv_set = _set_cached

# v19.69: AI hanya di sekitar jam berita, dan satu kali per berita per tahap (hasil disimpan di Redis)
AI_BEFORE_H, AI_AFTER_H = 24, 3
_ai_real = news_context.ai_analyze


def _ai_hemat(payload, cache_key, now_ts=None, **kw):
    t = time.time() if now_ts is None else now_ts
    try:
        t0 = datetime.fromisoformat(payload["berita"]["waktu_rilis_utc"]).timestamp()
    except (KeyError, TypeError, ValueError):
        t0 = 0.0
    if not t0 - AI_BEFORE_H * 3600 <= t <= t0 + AI_AFTER_H * 3600:
        return {"available": False, "ok": False, "reason": "Analisis AI hanya aktif di sekitar jam berita"}
    key = f"ai:{cache_key}"
    saved = _get_cached(key)
    if saved:
        return json.loads(saved)
    res = _ai_real(payload, cache_key, now_ts=now_ts, **kw)
    if res.get("ok"):
        notify.kv_set(key, json.dumps(res), ttl=2 * 86400)
    return res



def pasang_hemat_ai():
    """Dipasang worker saat mulai (tidak saat modul diimpor)."""
    news_context.ai_analyze = _ai_hemat


def enabled():
    return bool(os.getenv("GH_TOKEN") and os.getenv("GITHUB_REPOSITORY"))


def snapshot():
    """Kumpulkan jawaban API yang dibutuhkan halaman. Kembalikan (data, candles)."""
    client, api, t = A.app.test_client(), dict(_prev["api"]), time.time()
    old_get, old_off = notify.kv_get, notify.offset_record
    notify.kv_get, notify.offset_record = _get_cached, lambda sym: None

    def grab(path):
        try:
            r = client.get(path)
            j = r.get_json(silent=True)
            if r.status_code == 200 and j is not None:
                api[path] = j
            return j
        except Exception as e:  # noqa: BLE001 - satu bagian gagal tidak boleh menghentikan yang lain
            print("publish:", path, type(e).__name__, flush=True)

    try:
        alive = A.mt5_alive_map()
        idle_due = t - _prev.get("idle", 0) >= IDLE_S
        for s in A.SYMS:
            if s in alive or idle_due:
                for tf in A.TFS:
                    grab(f"/api/signal?symbol={s}&tf={tf}")
                    grab(f"/api/confirm?symbol={s}&tf={tf}")
        if idle_due:
            _prev["idle"] = t
        if t - _prev["slow"] >= SLOW_S:
            _prev["slow"] = t
            news = grab("/api/news") or {}
            for ev in (news.get("events") or [])[:5]:
                if ev.get("id"):
                    grab(f"/api/news?id={ev['id']}")
        cal = ((api.get("/api/news") or {}).get("calendar") or {}).get("events")
        if cal:
            h1 = api.get("/api/signal?symbol=XAUUSD&tf=H1") or {}
            sg = h1.get("signal") or {}
            cal_ai.jalankan(cal, sg.get("price") if h1.get("mt5") else None, sg.get("score"), _get_cached)
            hasil = {e["id"]: e["ai"] for e in cal if e.get("ai")}
            for k, v in api.items():                      # tampilan berita lain memakai kalender yang sama
                if k.startswith("/api/news"):
                    for e in (v.get("calendar") or {}).get("events") or []:
                        if e["id"] in hasil:
                            e["ai"] = hasil[e["id"]]
        grab("/healthz")
        candles = {}
        for s in A.SYMS:
            for tf in A.TFS:
                rec = A._mt5_candles.get((s, tf))
                if not rec:
                    raw = _get_cached(f"mt5c:{s}:{tf}")
                    rec = json.loads(raw) if raw else None
                    if rec:
                        A._mt5_candles[(s, tf)] = rec
                if rec:
                    candles[f"{s}:{tf}"] = rec
    finally:
        notify.kv_get, notify.offset_record = old_get, old_off
    _prev["api"] = api
    return {"at": time.time(), "version": A.VERSION, "api": api}, candles


def _scrub(text):
    """Cabang data bersifat publik: buang nilai rahasia apa pun sebelum ditulis."""
    for k, v in os.environ.items():
        if len(v) >= 6 and any(w in k for w in ("SECRET", "TOKEN", "KEY", "TOPIC", "REDIS", "KV_")):
            text = text.replace(v, "***")
    return text


def push(files):
    repo, tok = os.environ["GITHUB_REPOSITORY"], os.environ["GH_TOKEN"]
    auth = base64.b64encode(f"x-access-token:{tok}".encode()).decode()
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(body)
        git = ["git", "-C", d, "-c", "user.name=worker", "-c", "user.email=worker@users.noreply.github.com"]
        for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "data"],
                     ["-c", f"http.extraheader=AUTHORIZATION: basic {auth}", "push", "-qf",
                      f"https://github.com/{repo}.git", "HEAD:refs/heads/data"]):
            r = subprocess.run(git + args, capture_output=True, text=True, timeout=90)
            if r.returncode:
                raise RuntimeError(f"git gagal: {r.stderr.strip()[:200]}")


def publish():
    """Satu kali terbit. Tidak pernah melempar error."""
    if not enabled() or time.time() - _prev["push"] < float(os.getenv("PUBLISH_S") or 55):
        return False
    try:
        data, candles = snapshot()
        push({"data.json": _scrub(json.dumps(data, separators=(",", ":"), default=str)),
              "candles.json": _scrub(json.dumps({"at": data["at"], "rows": candles}, separators=(",", ":")))})
        _prev["push"] = time.time()
        print(f"dasbor diterbitkan: {len(data['api'])} data, {len(candles)} candle", flush=True)
        return True
    except Exception as e:  # noqa: BLE001
        print("publish gagal:", _scrub(str(e))[:240], flush=True)
        return False
