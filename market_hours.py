"""Peringatan pasar akan tutup (akhir pekan, dan jeda harian bila diaktifkan).

Jadwal umum emas dan indeks CFD: tutup Jumat 17.00 waktu New York, buka lagi Minggu 17.00 waktu New York.
Zona waktu New York dihitung sendiri (aturan jam musim panas AS), jadi jam WIB-nya menyesuaikan otomatis.
Jam tiap broker bisa berbeda; sesuaikan lewat variabel lingkungan di bawah.

Variabel lingkungan (semua opsional):
  MARKET_WARN=0              matikan fitur ini
  MARKET_WARN_MIN=60,15      peringatan berapa menit sebelum tutup
  MARKET_WEEKLY_CLOSE=FRI 17:00   tutup akhir pekan, waktu New York
  MARKET_WEEKLY_OPEN=SUN 17:00    buka lagi, waktu New York
  MARKET_DAILY_BREAK=17:00-18:00  jeda harian Senin-Kamis (kosong = tidak ada peringatan jeda harian)
  MARKET_CLOSE_SHIFT_MIN=0        geser jam tutup, menit (negatif = broker tutup lebih awal)
  MARKET_LABEL=XAUUSD dan NASDAQ 100
"""
import os
from datetime import datetime, timedelta, timezone

UTC = timezone.utc
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
_DAY = {"MON": 0, "TUE": 1, "WED": 2, "THU": 3, "FRI": 4, "SAT": 5, "SUN": 6}


def _nth_sunday(year, month, n):
    d = datetime(year, month, 1)
    first = d + timedelta(days=(6 - d.weekday()) % 7)
    return first + timedelta(weeks=n - 1)


def _is_dst_utc(u):
    """True bila waktu UTC `u` (naive) jatuh dalam jam musim panas AS (EDT)."""
    start = _nth_sunday(u.year, 3, 2).replace(hour=7)      # Minggu ke-2 Maret 02.00 EST = 07.00 UTC
    end = _nth_sunday(u.year, 11, 1).replace(hour=6)       # Minggu ke-1 November 02.00 EDT = 06.00 UTC
    return start <= u < end


def ny_offset_hours(u):
    return -4 if _is_dst_utc(u.replace(tzinfo=None)) else -5


def ny_to_utc(local):
    """Waktu lokal New York (naive) -> UTC (aware)."""
    cand = local + timedelta(hours=4)
    u = cand if _is_dst_utc(cand) else local + timedelta(hours=5)
    return u.replace(tzinfo=UTC)


def utc_to_ny(u):
    return u.astimezone(UTC).replace(tzinfo=None) + timedelta(hours=ny_offset_hours(u.astimezone(UTC)))


def _hm(s, default):
    try:
        h, m = (s or default).strip().split(":")
        return int(h), int(m)
    except (ValueError, AttributeError):
        h, m = default.split(":")
        return int(h), int(m)


def _dayhm(s, default):
    try:
        d, t = (s or default).strip().upper().split()
        return _DAY[d[:3]], *_hm(t, "17:00")
    except (ValueError, KeyError, AttributeError):
        d, t = default.split()
        return _DAY[d], *_hm(t, "17:00")


def config():
    try:
        shift = int(float(os.getenv("MARKET_CLOSE_SHIFT_MIN", "0") or 0))
    except ValueError:
        shift = 0
    warn = []
    for p in (os.getenv("MARKET_WARN_MIN", "60,15") or "").split(","):
        try:
            if int(p) > 0:
                warn.append(int(p))
        except ValueError:
            pass
    brk = (os.getenv("MARKET_DAILY_BREAK") or "").strip()
    return {
        "on": os.getenv("MARKET_WARN", "1").strip() != "0" and bool(warn),
        "warn": sorted(set(warn)),
        "close": _dayhm(os.getenv("MARKET_WEEKLY_CLOSE"), "FRI 17:00"),
        "open": _dayhm(os.getenv("MARKET_WEEKLY_OPEN"), "SUN 17:00"),
        "brk": tuple(_hm(x, "17:00") for x in brk.split("-")) if "-" in brk else None,
        "shift": shift,
        "label": (os.getenv("MARKET_LABEL") or "XAUUSD dan NASDAQ 100").strip(),
    }


def events(now, cfg=None, days=9):
    """Daftar kejadian tutup yang akan datang: {kind, at, reopen} (UTC, aware), terurut."""
    cfg = cfg or config()
    now = now.astimezone(UTC)
    base = utc_to_ny(now).replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
    out = []
    cd, ch, cm = cfg["close"]
    od, oh, om = cfg["open"]
    for i in range(days + 2):
        day = base + timedelta(days=i)
        wd = day.weekday()
        if wd == cd:
            at = ny_to_utc(day.replace(hour=ch, minute=cm)) + timedelta(minutes=cfg["shift"])
            ahead = (od - cd) % 7 or 7
            reopen = ny_to_utc((day + timedelta(days=ahead)).replace(hour=oh, minute=om))
            out.append({"kind": "weekly", "at": at, "reopen": reopen})
        elif cfg["brk"] and wd < 5:
            (bh, bm), (eh, em) = cfg["brk"]
            at = ny_to_utc(day.replace(hour=bh, minute=bm)) + timedelta(minutes=cfg["shift"])
            end = day.replace(hour=eh, minute=em)
            if (eh, em) <= (bh, bm):
                end += timedelta(days=1)
            out.append({"kind": "daily", "at": at, "reopen": ny_to_utc(end)})
    return sorted((e for e in out if e["at"] > now), key=lambda e: e["at"])


def _wib(u):
    t = u.astimezone(UTC).replace(tzinfo=None) + timedelta(hours=7)
    return f"{HARI[t.weekday()]} {t.day} {BULAN[t.month - 1]} {t:%H.%M} WIB"


def _ny(u):
    t = utc_to_ny(u)
    return f"{HARI[t.weekday()]} {t:%H.%M} New York"


def build(ev, minutes, label):
    t = ev["at"].astimezone(UTC).replace(tzinfo=None) + timedelta(hours=7)
    kapan = f"hari {HARI[t.weekday()]} jam {t:%H.%M} WIB"
    if ev["kind"] == "weekly":
        title = f"⏰ Tutup {kapan} ({minutes} menit lagi)"
        extra = ("Tutup posisi atau perketat SL sebelum celah akhir pekan. BTCUSD tidak terpengaruh (pasar kripto buka terus).")
    else:
        title = f"⏰ Jeda {kapan} ({minutes} menit lagi)"
        extra = "Spread bisa melebar dan harga bisa meloncat saat jeda."
    msg = (f"{label} tutup {_wib(ev['at'])} ({_ny(ev['at'])}).\n"
           f"Buka lagi {_wib(ev['reopen'])}.\n{extra}\n"
           "Jam ini perkiraan umum; cek jadwal broker Anda. Bukan saran investasi.")
    return title, msg


def due(now, cfg=None):
    """Peringatan yang perlu dikirim sekarang. Satu per kejadian: yang paling mendesak.
    also_mark = kunci peringatan yang lebih jauh, supaya tidak ikut terkirim belakangan."""
    cfg = cfg or config()
    if not cfg["on"]:
        return []
    out = []
    for ev in events(now, cfg, days=2):
        left = (ev["at"] - now.astimezone(UTC)).total_seconds() / 60
        hit = [m for m in cfg["warn"] if left <= m]
        if not hit:
            continue
        m = min(hit)
        stamp = ev["at"].strftime("%Y%m%d%H%M")
        title, msg = build(ev, m, cfg["label"])
        out.append({"kind": ev["kind"], "minutes": m, "key": f"mkt:{ev['kind']}:{stamp}:{m}",
                    "also_mark": [f"mkt:{ev['kind']}:{stamp}:{x}" for x in cfg["warn"] if x > m],
                    "title": title, "message": msg, "at": ev["at"]})
    return out
