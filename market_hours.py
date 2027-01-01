"""Peringatan pasar akan tutup (akhir pekan, dan jeda harian bila diaktifkan).

Jadwal umum emas dan indeks CFD: tutup Jumat 17.00 waktu New York, buka lagi Minggu 17.00 waktu New York.
Zona waktu New York dihitung sendiri (aturan jam musim panas AS), jadi jam WIB-nya menyesuaikan otomatis.
Jam tiap broker bisa berbeda; sesuaikan lewat variabel lingkungan di bawah.

Variabel lingkungan (semua opsional):
  MARKET_WARN=0              matikan fitur ini
  MARKET_WARN_MIN=60,15      peringatan berapa menit sebelum tutup
  MARKET_WEEKLY_CLOSE=FRI 17:00   tutup akhir pekan, waktu New York
  MARKET_WEEKLY_OPEN=SUN 18:00    buka lagi, waktu New York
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
        "open": _dayhm(os.getenv("MARKET_WEEKLY_OPEN"), "SUN 18:00"),
        "brk": tuple(_hm(x, "17:00") for x in brk.split("-")) if "-" in brk else None,
        "shift": shift,
        "label": (os.getenv("MARKET_LABEL") or "XAUUSD dan NASDAQ 100").strip(),
    }


# v19.77: libur emas COMEX 2027 (jam New York). None = tutup seharian. Sumber: tabel jadwal CME 2027; broker bisa berbeda.
HOLIDAYS = {
    "2027-01-01": ("Tahun Baru", None),
    "2027-01-18": ("Martin Luther King Day", (14, 30)),
    "2027-02-15": ("Presidents' Day", (14, 30)),
    "2027-03-26": ("Good Friday", None),
    "2027-05-31": ("Memorial Day", (14, 30)),
    "2027-06-18": ("Juneteenth", (13, 0)),
    "2027-07-05": ("Hari Kemerdekaan AS", (14, 30)),
    "2027-09-06": ("Labor Day", (14, 30)),
    "2027-11-25": ("Thanksgiving", (14, 30)),
    "2027-11-26": ("Sehari setelah Thanksgiving", (14, 45)),
    "2027-12-24": ("Natal", None),
}


def closures(now, cfg=None, back=5, days=9):
    """Rentang pasar tutup (UTC) di sekitar `now`: {kind, at, reopen, name}. Rentang bertumpuk digabung."""
    cfg = cfg or config()
    base = utc_to_ny(now.astimezone(UTC)).replace(hour=0, minute=0, second=0, microsecond=0)
    cd, ch, cm = cfg["close"]
    od, oh, om = cfg["open"]
    shift = timedelta(minutes=cfg["shift"])
    libur = HOLIDAYS if os.getenv("MARKET_HOLIDAYS", "1").strip() != "0" else {}
    raw = []

    def add(kind, at, reopen, name=""):
        raw.append({"kind": kind, "at": ny_to_utc(at) + shift, "reopen": ny_to_utc(reopen), "name": name})

    def sunday(day):
        return (day + timedelta(days=(od - day.weekday()) % 7 or 7)).replace(hour=oh, minute=om)

    for i in range(-back, days + 3):
        day = base + timedelta(days=i)
        wd = day.weekday()
        hol = libur.get(day.strftime("%Y-%m-%d"))
        if wd == cd:
            add("weekly", day.replace(hour=ch, minute=cm), sunday(day))
        if hol:
            name, early = hol
            after = sunday(day) if wd == 4 else day.replace(hour=18)
            if early is None:
                add("holiday", (day - timedelta(days=1)).replace(hour=17), after, name)
            else:
                add("early", day.replace(hour=early[0], minute=early[1]), after, name)
        elif cfg["brk"] and wd < 5 and wd != cd:
            (bh, bm), (eh, em) = cfg["brk"]
            end = day.replace(hour=eh, minute=em)
            if (eh, em) <= (bh, bm):
                end += timedelta(days=1)
            add("daily", day.replace(hour=bh, minute=bm), end)
    out = []
    for e in sorted(raw, key=lambda e: (e["at"], not e["name"])):
        last = out[-1] if out else None
        if last and e["at"] < last["reopen"]:
            last["reopen"] = max(last["reopen"], e["reopen"])
            if e["name"] and not last["name"]:
                last.update(name=e["name"], kind=e["kind"])
        else:
            out.append(dict(e))
    return out


def events(now, cfg=None, days=9):
    """Daftar kejadian tutup yang akan datang, terurut."""
    return [e for e in closures(now, cfg, days=days) if e["at"] > now.astimezone(UTC)]


def status(now, cfg=None):
    """Kabar "sudah tutup" (sampai 6 jam sesudahnya) dan "sudah buka" (sampai 3 jam sesudahnya)."""
    cfg = cfg or config()
    if not cfg["on"]:
        return []
    now = now.astimezone(UTC)
    out = []
    for e in closures(now, cfg):
        if e["kind"] == "daily":
            continue
        stamp = e["at"].strftime("%Y%m%d%H%M")
        why = f" ({e['name']})" if e["name"] else ""
        if e["at"] <= now < min(e["at"] + timedelta(hours=6), e["reopen"]):
            out.append({"key": f"mkt:closed:{stamp}", "title": f"🔒 Pasar sudah tutup{why}",
                        "message": f"{cfg['label']} tutup. Buka lagi {_wib(e['reopen'])}.\nPerkiraan umum; cek jadwal broker Anda."})
        elif e["reopen"] <= now < e["reopen"] + timedelta(hours=3):
            out.append({"key": f"mkt:open:{stamp}", "title": "🔓 Pasar sudah buka lagi",
                        "message": f"{cfg['label']} buka sejak {_wib(e['reopen'])}.\nAwas celah harga dan spread lebar. Cek platform broker Anda."})
    return out


def summary(now, cfg=None):
    cfg = cfg or config()
    now = now.astimezone(UTC)
    for e in closures(now, cfg):
        why = f" ({e['name']})" if e["name"] else ""
        if e["at"] <= now < e["reopen"]:
            return f"Saat ini pasar TUTUP{why}. Buka lagi {_wib(e['reopen'])}."
        if e["at"] > now and e["kind"] != "daily":
            return f"Tutup berikutnya{why}: {_wib(e['at'])}. Buka lagi {_wib(e['reopen'])}."
    return ""


def _wib(u):
    t = u.astimezone(UTC).replace(tzinfo=None) + timedelta(hours=7)
    return f"{HARI[t.weekday()]} {t.day} {BULAN[t.month - 1]} {t:%H.%M} WIB"


def _ny(u):
    t = utc_to_ny(u)
    return f"{HARI[t.weekday()]} {t:%H.%M} New York"


def build(ev, minutes, label):
    t = ev["at"].astimezone(UTC).replace(tzinfo=None) + timedelta(hours=7)
    kapan = f"hari {HARI[t.weekday()]} jam {t:%H.%M} WIB"
    if ev["kind"] != "daily":
        title = f"⏰ Tutup {kapan} ({minutes} menit lagi)"
        extra = ("Tutup posisi atau perketat SL sebelum celah akhir pekan. BTCUSD tidak terpengaruh (pasar kripto buka terus).")
    else:
        title = f"⏰ Jeda {kapan} ({minutes} menit lagi)"
        extra = "Spread bisa melebar dan harga bisa meloncat saat jeda."
    if ev.get("name"):
        title = f"⏰ Libur {ev['name']}: tutup {kapan} ({minutes} menit lagi)"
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
