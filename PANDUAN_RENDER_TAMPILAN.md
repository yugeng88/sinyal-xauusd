# Render sebagai server TAMPILAN (untuk hari Minggu)

Pembagian tugas sekarang:
- EA di VPS -> antrean Upstash -> worker GitHub Actions: menghitung sinyal dan mengirim notifikasi ntfy. TIDAK diubah.
- Render: hanya menampilkan halaman web, membaca data dari Upstash yang sama.

## 1. Kartu
Render > Account/Workspace Settings > Billing > Add Card. Tetap pakai paket **Free**. Jangan transfer ke penjual VCC sebelum pertanyaan refund dan billing address dijawab jelas.

## 2. Buat layanan
Cara manual: New > Web Service > repo `yugeng88/sinyal-xauusd`
- Language: Python 3, Branch: main, Region: Singapore, Instance: Free
- Build Command: `pip install -r requirements-vps.txt`
- Start Command: `gunicorn wsgi:app --workers 1 --threads 8 --bind 0.0.0.0:$PORT --timeout 120`

## 3. Environment: HANYA tiga ini
- `KV_REST_API_URL`
- `KV_REST_API_TOKEN`
- `TWELVEDATA_API_KEY`
**Jangan isi** `NTFY_TOPIC`, `INTERNAL_CRON`, `CRON_SECRET`, atau `NOTIFY_TARGETS`. Kalau terisi, Render ikut menghitung sinyal dan notifikasi bisa dobel.

## 4. Cek
- `ALAMAT.onrender.com/healthz` menampilkan versi 19.65
- `ALAMAT.onrender.com/` membuka dasbor sinyal
Server gratis tidur setelah 15 menit sepi; membuka halaman pertama kali bisa lambat sekitar satu menit.

## 5. Hubungkan CRT Sniper (paket crt-sniper-v39)
- Buka halaman CRT sekali dengan `?mt5=https://ALAMAT.onrender.com` di belakang alamatnya (tanpa / di akhir). v39 mengingat alamat itu di HP.
- Repo CRT: Settings > Secrets and variables > Actions > Variables > `MT5_URL` = alamat Render. Notifikasi CRT lalu memakai harga broker, bukan data cadangan Yahoo. Harga di notifikasi CRT bisa bergeser sedikit dari sebelumnya.

## 6. Vercel
Setelah Render berjalan, matikan job di cron-job.org yang memanggil Vercel. Vercel boleh dibiarkan atau dihapus.

## Belum diuji
Server tampilan ini belum diuji di Render sungguhan. Alasan kodenya masuk akal: data candle, sinyal, dan konfirmasi disimpan di Upstash (kunci mt5c, mt5sig, mt5cfm, TTL 6 jam).
