"""Worker tanpa server untuk GitHub Actions (pengganti /api/mt5 + cron di Vercel).

Alur:
  EA di MT5  --LPUSH-->  antrean Redis (Upstash)  --RPOP-->  worker.py (GitHub Actions)
                                                              |-- app.mt5_ingest(kiriman)   (hitung sinyal, konfirmasi M1, notifikasi)
                                                              `-- app.cron_run()            (putaran cron tiap menit, seperti INTERNAL_CRON=1)

Dijalankan oleh .github/workflows/sinyal-worker.yml. Satu run hidup LOOP_MIN menit (bawaan 50) lalu run baru
menyambung. Kiriman EA yang datang saat jeda disimpan di antrean, jadi tidak hilang.

Variabel lingkungan (semua opsional kecuali tiga pertama):
  CRON_SECRET, NTFY_TOPIC, KV_REST_API_URL + KV_REST_API_TOKEN (atau UPSTASH_REDIS_REST_URL/TOKEN)
  LOOP_MIN   lama hidup dalam menit, 0 = satu kali periksa lalu selesai      (50)
  POLL_S     jeda cek antrean, detik, minimal 5 (makin kecil makin boros kuota Upstash) (60)
  CRON_S     jeda putaran cron, detik, minimal 30                            (60)
  MAX_AGE_S  kiriman lebih tua dari ini dibuang                              (1200)
  QUEUE_KEY  nama antrean di Redis, harus sama dengan di EA                  (sinyal:mt5q)
"""
import hmac
import json
import os
import sys
import time

# Actions mengirim Variables/Secrets yang tidak diisi sebagai teks kosong. Hapus agar kode memakai nilai bawaan.
for _k in [k for k, v in os.environ.items() if not v.strip()]:
    del os.environ[_k]

import app as A
import notify
import publish

QKEY = os.getenv("QUEUE_KEY", "sinyal:mt5q").strip() or "sinyal:mt5q"


def _num(name, default, lo=0.0):
    try:
        return max(float(os.getenv(name, "") or default), lo)
    except ValueError:
        return max(float(default), lo)


LOOP_MIN = _num("LOOP_MIN", 50)
POLL_S = _num("POLL_S", 60, 5)
CRON_S = _num("CRON_S", 60, 30)
MAX_AGE_S = _num("MAX_AGE_S", 1200, 60)
BATCH = int(_num("BATCH", 30, 1))


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def pop_batch():
    """Ambil sampai BATCH kiriman, yang paling lama lebih dulu (EA memakai LPUSH, kita RPOP)."""
    r = notify._rcall(["RPOP", QKEY, BATCH])
    if r is None:
        return []
    return list(r) if isinstance(r, list) else [r]


def ringkas(j):
    """Simbol dan timeframe yang benar-benar ada isinya dalam satu kiriman (tanpa harga atau kunci)."""
    syms = j.get("symbols") if isinstance(j.get("symbols"), dict) else {}
    out = []
    for s in A.SYMS:
        blk = syms.get(s)
        if not isinstance(blk, dict):
            out.append(f"{s}=TIDAK DIKIRIM")
            continue
        tf = blk.get("tf") or {}
        out.append(f"{s}=" + (",".join(f"{k}:{len(v)}" for k, v in tf.items()) or "kosong"))
    return " | ".join(out)


ALERT_S = _num("ALERT_S", 900, 300)          # tanpa data EA selama ini -> notifikasi ke HP
ALERT_ULANG_S = 3 * 3600                     # selama masih putus, ingatkan lagi tiap 3 jam


def jaga_ea(diterima):
    """Beri tahu HP bila data EA berhenti, dan saat masuk lagi. Waktunya disimpan di Redis agar awet antar run."""
    try:
        now = time.time()
        if diterima:
            if notify.kv_get("sinyal:ea_alert"):
                if not _kabari("Data MT5 sudah masuk lagi", "EA kembali mengirim data.", 3):
                    return
                notify.forget("sinyal:ea_alert")
            notify.kv_set("sinyal:ea_last", now, ttl=7 * 86400)
            return
        last = notify.kv_get("sinyal:ea_last")
        if not last:
            notify.kv_set("sinyal:ea_last", now, ttl=7 * 86400)
            return
        diam = now - float(last)
        if diam < ALERT_S or notify.kv_get("sinyal:ea_alert"):
            return
        if _kabari("Data MT5 BERHENTI",
                   f"Tidak ada data dari EA selama {int(diam // 60)} menit. Harga dan sinyal memakai data "
                   "cadangan atau kosong. Jangan andalkan level entry sampai ada kabar masuk lagi.", 5):
            notify.kv_set("sinyal:ea_alert", 1, ttl=ALERT_ULANG_S)
    except Exception as e:  # noqa: BLE001 - peringatan tidak boleh mematikan worker
        log(f"penjaga EA galat: {type(e).__name__}: {str(e)[:120]}")


def _kabari(judul, isi, prioritas):
    hasil = notify.send(judul, isi, priority=prioritas)
    ok = any(r.get("ok") for r in hasil or [])
    log(f"peringatan '{judul}': " + ("terkirim" if ok else "GAGAL terkirim"))
    return ok


def process(raw):
    """Proses satu kiriman EA. Kembalikan ringkasan teks, atau None bila dilewati."""
    try:
        j = json.loads(raw)
    except (TypeError, ValueError) as e:
        # Log repo publik: JANGAN cetak isi kiriman (ada kunci di dalamnya), cukup bentuknya.
        t = str(raw).strip()
        log(f"kiriman rusak (bukan JSON), dilewati: panjang={len(t)}, awal_kurung={t.startswith('{')}, "
            f"akhir_kurung={t.endswith('}')}, galat_di_posisi={getattr(e, 'pos', '-')}")
        return None
    secret = os.getenv("CRON_SECRET", "").strip()
    if not secret or not hmac.compare_digest(str(j.get("key") or "").encode(), secret.encode()):
        log("kunci kiriman tidak cocok dengan CRON_SECRET, dilewati")
        return None
    try:
        sent = float(j.get("sent") or 0)
    except (TypeError, ValueError):
        sent = 0.0
    if sent and time.time() - sent > MAX_AGE_S:
        log(f"kiriman terlalu lama ({int(time.time() - sent)} detik), dilewati")
        return None
    log("diterima:", ringkas(j))
    out = A.mt5_ingest(j)
    terkirim = out.get("sent") or []
    return (f"ingest ok: hitung {len(out.get('computed') or [])} sinyal, "
            f"notifikasi {len(terkirim)}, catatan {len(out.get('notes') or [])}"
            + (" | " + "; ".join(out["notes"][:3]) if out.get("notes") else ""))


def run_cron():
    try:
        res = A.cron_run(click=A.app_url())
    except Exception as e:  # noqa: BLE001 - worker tidak boleh mati
        log(f"cron_run galat: {type(e).__name__}: {str(e)[:120]}")
        return
    if isinstance(res, dict) and res.get("error"):
        log("cron:", res["error"])
    else:
        n = len((res or {}).get("sent") or []) if isinstance(res, dict) else 0
        log(f"cron ok, notifikasi {n}")


def set_dashboard_url():
    """Klik notifikasi membuka dasbor GitHub Pages (alamat lain: isi Variable DASHBOARD_URL)."""
    owner, _, repo = os.getenv("GITHUB_REPOSITORY", "").partition("/")
    url = os.getenv("DASHBOARD_URL") or (f"https://{owner.lower()}.github.io/{repo}/" if repo else "")
    if url:
        os.environ["APP_URL"] = url


def main():
    set_dashboard_url()
    publish.pasang_hemat_ai()
    os.environ["NEWS_MOMENTUM"] = os.environ["MOM_NOTIFY"] = "0"   # v19.70: news momentum dimatikan
    os.environ.setdefault("NOTIFY_SINYAL", "0")          # v19.68: hanya notifikasi berita
    if not notify._redis():
        log("ERROR: KV_REST_API_URL/KV_REST_API_TOKEN belum diisi. Worker butuh Redis untuk membaca antrean EA.")
        return 2
    if not os.getenv("CRON_SECRET", "").strip():
        log("ERROR: CRON_SECRET belum diisi.")
        return 2
    if not notify.channels():
        log("PERINGATAN: belum ada kanal notifikasi (isi NTFY_TOPIC). Sinyal tetap dihitung tapi tidak dikirim.")

    try:                                              # sekali per versi: bukti notifikasi pasar sampai ke HP
        import market_hours
        if notify.channels():
            notify.deliver(f"mkt:aktif:{A.VERSION}", f"Notifikasi pasar aktif (v{A.VERSION})",
                           market_hours.summary(A.pd.Timestamp.now(tz="UTC").to_pydatetime()), 4, ["white_check_mark"])
    except Exception as e:  # noqa: BLE001
        log(f"kabar aktif galat: {type(e).__name__}: {str(e)[:120]}")

    end = time.time() + LOOP_MIN * 60
    next_cron = 0.0
    total = fails = 0
    last_item = last_warn = time.time()
    log(f"worker mulai: antrean={QKEY}, loop={LOOP_MIN:g} menit, cek tiap {POLL_S:g} detik")
    while True:
        try:
            items = pop_batch()
            fails = 0
        except Exception as e:  # noqa: BLE001
            items = []
            fails += 1
            log(f"gagal baca antrean ({fails}): {type(e).__name__}: {str(e)[:120]}")
        if items:
            last_item = time.time()
        elif not fails and time.time() - max(last_item, last_warn) >= 300:
            last_warn = time.time()
            log(f"PERINGATAN: tidak ada kiriman EA selama {int((last_warn - last_item) / 60)} menit. "
                "Cek MT5 dan tulisan Status di chart.")
        diterima = 0
        for raw in items:
            try:
                s = process(raw)
            except Exception as e:  # noqa: BLE001
                log(f"ingest galat: {type(e).__name__}: {str(e)[:160]}")
                continue
            if s:
                total += 1
                diterima += 1
                log(s)
        if not fails:
            jaga_ea(diterima)
        if time.time() >= next_cron:
            run_cron()
            next_cron = time.time() + CRON_S
        publish.publish()
        if LOOP_MIN <= 0 or time.time() >= end:
            break
        time.sleep(min(POLL_S * (1 + min(fails, 5)), max(end - time.time(), 0)))
    log(f"worker selesai: {total} kiriman diproses")
    return 0


if __name__ == "__main__":
    sys.exit(main())
