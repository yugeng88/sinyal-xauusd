# Jalur 2: sinyal tanpa server (GitHub Actions + Upstash)

## Cara kerja
EA di MT5 -> antrean Redis (Upstash) -> `worker.py` di GitHub Actions -> notifikasi ntfy.
Tidak ada web server, tidak ada Vercel, tidak ada kartu. Hitungan sinyal memakai kode lama (`app.py`) tanpa diubah.

## Yang berfungsi dan yang tidak
- Berfungsi: perhitungan sinyal dari harga broker, konfirmasi M1, notifikasi ntfy.
- Tidak berfungsi: halaman web aplikasi sinyal (butuh server). CRT Sniper tetap jalan lewat data cadangan (Twelve Data/Yahoo) sampai kita sesuaikan (tahap 2).

## Syarat
1. Repo `yugeng88/sinyal-xauusd` harus **Publik** (Settings > General > paling bawah "Danger Zone" > Change visibility). Repo privat hanya dapat 2.000 menit Actions per bulan, tidak cukup. Catatan: kode strategi jadi terbuka. Rahasia (kunci, token) aman karena disimpan di Secrets.
2. Database Upstash yang sudah ada (`upstash-kv-charcoal-school`).

## Langkah
### A. Ambil kunci Upstash
Vercel > Storage > Open in Upstash > database > bagian REST API. Salin **URL** dan **token yang bisa menulis** (bukan read-only). Jangan dikirim ke siapa pun.

### B. Isi Secrets di GitHub
Repo > Settings > Secrets and variables > Actions > tab **Secrets** > New repository secret. Buat satu per satu:
- `CRON_SECRET` (kata sandi buatan Anda; harus sama dengan input Kunci di EA)
- `NTFY_TOPIC`
- `KV_REST_API_URL` (URL REST Upstash)
- `KV_REST_API_TOKEN` (token REST Upstash)
- `TWELVEDATA_API_KEY`
- `FRED_API_KEY` (boleh dilewati)
- `ANTHROPIC_API_KEY` (hanya bila memakai Analisis AI)

Tab **Variables** (semua opsional; bila kosong dipakai nilai bawaan kode):
- `NOTIFY_TARGETS` (bawaan `XAUUSD:M15,NASDAQ:M15`)
- `NASDAQ_SOURCE`, `NEWS_CALLS_PER_MIN`, `NEWS_HISTORY_N`, `NEWS_HISTORY_FROM`
- `EXTRA_ENV`: pengaturan lain, satu per baris `KUNCI=NILAI`
- `POLL_S` (bawaan 60) dan `CRON_S` (bawaan 60): jeda cek antrean dan cron, detik

### C. Tambah file ke repo
Repo > Add file > Create new file. Ketik nama file, tempel isinya, Commit.
1. `worker.py` (isi dari file `worker.py`)
2. `.github/workflows/sinyal-worker.yml` (ketik nama dengan garis miring; folder dibuat otomatis. Isi dari file `sinyal-worker.yml`)

Setelah commit, buka tab **Actions** > **Sinyal Worker**. Bila belum jalan, ketuk **Run workflow**.

### D. Pasang EA baru di MT5
1. Di MT5 tekan **F4** (MetaEditor) > File > New > Expert Advisor (template) > nama `SinyalMT5Upstash` > Finish.
2. Hapus semua isinya, tempel seluruh isi `SinyalMT5-upstash.mq5` (pakai tombol clipboard di viewer remote), tekan **F7**. Harus 0 error.
3. Kembali ke MT5, Navigator > klik kanan Expert Advisors > Refresh. Lepas EA lama dari chart, lalu seret `SinyalMT5Upstash` ke chart.
4. Tab Inputs: `UpstashUrl` (URL REST), `UpstashToken` (token tulis), `Kunci` (= CRON_SECRET), nama simbol seperti sebelumnya.
5. Tools > Options > Expert Advisors > Allow WebRequest > tambahkan URL REST Upstash.

### E. Cek
- Chart MT5: Status berisi `OK ... kiriman`.
- GitHub Actions > run berjalan > log berisi `ingest ok`.
- Notifikasi ntfy masuk saat ada sinyal.

## Pantau pemakaian Upstash (penting)
Paket gratis Upstash: 500 ribu perintah per bulan. Hasil ukur offline: sekitar 16-17 ribu perintah per hari pada pengaturan bawaan, yaitu mendekati batas (sekitar 500 ribu per bulan). Cek dashboard Upstash > Usage setelah 1 hari. Bila proyeksinya lewat dari 450 ribu: naikkan `CRON_S` ke 120 dan `POLL_S` ke 90 di Variables.

## Batasan jujur
- Belum diuji di GitHub, Upstash, dan MT5 sungguhan. Yang diuji: worker dengan Redis palsu (5 uji lulus). EA belum dikompilasi.
- `JumlahBar` EA baru bawaannya 800 (bukan 1000) agar muat batas ukuran kiriman Upstash.
- Token Upstash yang bisa menulis tersimpan di input EA di komputer MT5.
- Kiriman EA yang datang saat run berganti disimpan di antrean; kiriman lebih tua dari 20 menit dibuang.
