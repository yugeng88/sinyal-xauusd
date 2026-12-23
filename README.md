# GEGER Trading Signal: Sinyal XAUUSD, NASDAQ & BTCUSD (v19.60; v19.56 PENILAIAN SINYAL NEWS: SEMPAT BENAR LALU BERBALIK; v19.55 TANPA KARTU DAMPAK LINTAS INSTRUMEN; v19.54 KALENDER NEWS 1 BULAN HIGH+MEDIUM + STATISTIK + IKON BARU; v19.53 NEWS PUNYA LAYAR SENDIRI; v19.52 LAYAR BERGANTI SEPERTI CRT; v19.51 NAV BAWAH GAYA CRT + PITA ATAS; v19.48 TEMA OTOMATIS GELAP/TERANG; v19.47 TAMPILAN GEGER; v19.46 TANPA FIBONACCI; v19.45 PAIR BTCUSD; v19.44 ARAH NEWS TERKUNCI + v19.39 NEWS TANPA GERBANG H1 + FILTER H1 + AI HANYA NEWS, dual-instrument)

## Yang baru di v19.56: riwayat sinyal news membedakan "SALAH" dari "sempat benar, lalu berbalik"
- **Masalah:** arah news terkunci hanya dinilai dari harga tutup menit ke-30 sejak rilis, dan sinyal entry dinilai SALAH begitu SL kena. Bila harga sempat turun jauh (SELL tepat) lalu rebound, riwayat tetap menulis SALAH, sehingga tidak sesuai dengan yang terlihat di chart.
- **Status baru BERBALIK** (tampil "SEMPAT BENAR, LALU BERBALIK"): harga sempat bergerak searah sinyal, tetapi hasil akhirnya tetap tidak menang. Syarat: arah news terkunci = gerak searah minimal `REVERSAL_MIN` (3 poin) dalam 30 menit; sinyal berlevel = sudah menempuh `REVERSAL_FRAC` (separuh) jarak ke TP1 sebelum SL kena. Konstanta ada di `news_log.py`.
- **Akurasi tidak dipermanis:** BERBALIK tidak dihitung benar, dan tetap masuk penyebut akurasi (akurasi sama seperti bila dihitung SALAH). Ringkasan menampilkan jumlahnya terpisah. Bila SL dan TP1 satu candle, tetap SALAH. Hanya candle SEBELUM candle SL yang dipakai mengukur gerak searah.
- Sinyal berlevel yang berstatus BERBALIK tetap dikirim sebagai notifikasi (SL benar-benar kena), dengan judul "BERBALIK". Catatan SALAH lama di Redis dinilai ulang SEKALI saat halaman/cron berikutnya memuat riwayat (selama candle M5-nya masih tersedia): hanya boleh berubah SALAH menjadi BERBALIK, BENAR/NETRAL/SALAH asli tidak pernah diubah, waktu penilaian asli dipertahankan, dan notifikasi tidak dikirim ulang. Bila candle sudah tidak tersedia, catatan tetap SALAH.
- Tidak berubah: mesin sinyal, level Entry/SL/TP, data, jadwal news.

## Yang baru di v19.55: kartu "Dampak NEWS lintas instrumen" dihapus dari layar Analisis tab NEWS (permintaan pengguna: tidak berguna). Hanya tampilan; mesin, data, notifikasi tidak berubah.

## Yang baru di v19.54 (tambahan): kartu "Statistik pada data yang dimuat" dan ikon baru
- Menu Riwayat memuat kartu Statistik seperti aplikasi CRT: Trade selesai, Win rate (TP3), Profit factor, Max drawdown (R), dan TP1 tercapai. Aturan hitung sama dengan CRT: tahan sampai SL (-1R) atau TP3 (+R3), tanpa spread; sinyal kedaluwarsa/berbalik/masih jalan tidak dihitung. Hanya laporan dari sinyal yang sudah diterbitkan mesin (signals.calc_stats), tidak mengubah penerbitan sinyal.
- Ikon GEGER baru (emas-hitam, mahkota): /apple-touch-icon.png, /icon-192.png, /favicon.ico dan manifest. Agar ikon layar utama iPhone berganti: hapus ikon lama lalu Tambah ke Layar Utama lagi.

## Yang baru di v19.54: kalender news 1 bulan, high + medium (layar Kalender di tab NEWS)
- Daftar kalender kini 31 hari ke depan (env NEWS_CAL_DAYS, 1-62) dan memuat berita high + medium (env NEWS_CAL_IMPACT, bawaan high,medium), digabung dengan jadwal resmi radar (FOMC, NFP, CPI, PPI, PCE, Retail Sales; tanda ≈ bila tanggal perkiraan). Ada filter Semua / High / Medium dan titik warna dampak.
- Batas jujur: feed gratis Forex Factory hanya memuat pekan ini dan pekan depan (sekitar 2 pekan). Setelah itu hanya jadwal resmi radar yang tampil; layar menyebut tanggal batas data. Tidak ada tanggal karangan.
- Notifikasi, peringatan "hindari entry", dan percepatan pembacaan feed tetap HANYA untuk berita high; medium hanya ditampilkan. Mesin sinyal, data MT5, cron tidak berubah.

## Yang baru di v19.53: tab NEWS punya empat layar sendiri (hanya tampilan/penataan)
- Menu bawah di tab NEWS berubah: Radar (pilihan acara, hitung mundur, arah news, sinyal, momentum, kolom angka Actual), Kalender (kalender high-impact + catatan sumber), Analisis (analisis lengkap, dampak lintas instrumen, riwayat reaksi, cara membaca angka), Log (riwayat sinyal news).
- Pindah ke/dari NEWS mengembalikan layar ke Beranda/Radar. Mesin, data, notifikasi, berita, cron tidak berubah.

## Yang baru di v19.52: menu bawah MENGGANTI layar seperti aplikasi CRT (bukan menggulir); hanya tampilan/navigasi
- Beranda: sinyal, grafik, level, momentum. Riwayat: riwayat sinyal (dan log news). Analitik: ringkasan teknikal, indikator (dan analisis/kalender news). Pengaturan: manajemen risiko, samakan broker, angka berita.
- Pilihan instrumen dan timeframe tetap di atas dan berlaku untuk semua layar. Mesin, data, notifikasi, berita, cron tidak berubah.

## Yang baru di v19.51: navigasi bawah gaya CRT dan pita atas diperbaiki (hanya tampilan; tema tetap Emas Klasik/krem-emas otomatis)
- Nav bawah: wadah melengkung opak (isi halaman tidak tembus), tombol aktif terisi penuh seperti aplikasi CRT.
- Pita atas: blur dibuang dari pita jam/baterai dan tab menempel; pita memudar halus agar jam tetap terbaca di mode terang.
- Mesin sinyal, data MT5, notifikasi, berita, cron TIDAK berubah.

## Yang baru di v19.48: tema otomatis gelap/terang mengikuti sistem (hanya tema)

- **Tema baru:** mode GELAP memakai palet "Emas Klasik" (espresso + emas), mode TERANG memakai krem-emas. Halaman memilih sendiri lewat `prefers-color-scheme`: iPhone mode gelap = tema gelap, mode terang = tema terang, dan berganti langsung saat pengaturan sistem diganti (tanpa tombol dan tanpa memuat ulang). Tombol, tata letak, dan isi kartu sama seperti v19.47; yang berubah hanya warna.
- **Cara kerja:** semua warna di `index.html` kini token CSS (`--k...`, `--ac-a`, `--ch-line`, dst.) yang punya dua set nilai (gelap di `:root`, terang di `@media (prefers-color-scheme:light)`). Ingin mengganti palet? Ubah hanya dua blok nilai itu, tidak perlu menyentuh aturan lain. Tag `theme-color` punya dua versi (gelap dan terang) dan `color-scheme` diset agar kolom input dan scrollbar ikut.
- **TIDAK diubah sama sekali (dibuktikan):** mesin strategi, perhitungan Entry/SL/TP dan lot, konfirmasi M1, NEWS, momentum, koneksi MT5 (EA), `notify.py`, VPS, semua endpoint `/api/*`, `signals.py`, `data.py`, semua modul `news_*.py`, kedua EA `.mq5`. File-file itu identik byte-per-byte dengan v19.47. `app.py` hanya berubah di baris `VERSION`. Di `index.html`, selain CSS hanya 22 baris JS yang berubah, semuanya warna literal (ikon pair, garis/label grafik, legenda) menjadi variabel tema; tidak ada logika yang disentuh. `icons.py`: hanya `background_color` dan `theme_color` manifest.
- **Catatan iPhone:** pada ikon layar utama (mode standalone) status bar iOS bergaya `black-translucent` (teks putih), jadi pita di atas jam/baterai sengaja dibuat tetap gelap di mode terang agar jam tetap terbaca. Di Safari biasa pita itu tidak terlihat.
- **Diuji:** 332 tes lolos (326 lama + 6 tes tema baru di `tests/test_tema.py`: dua palet punya token sama, tidak ada warna mentah di aturan CSS, `page.py` sama dengan `index.html`). Halaman juga dirender di Chromium dengan server asli yang diisi data uji lewat `/api/mt5` pada kedua mode, tanpa error JS. **Belum** dicoba langsung di iPhone Anda; data NASDAQ/BTCUSD pada uji visual hanyalah data emas yang diskalakan.
- Pasang: unggah semua file ke repo (timpa), terutama `index.html` + `page.py` + `app.py` + `icons.py`. Bila tampilan lama masih muncul di layar utama, tutup aplikasi lalu buka lagi (atau hapus lalu tambahkan ulang ikon).

## Yang baru di v19.47: tampilan dan ikon GEGER Trading Signal (hanya tampilan)

- **Tampilan baru:** tema gelap biru-ungu bergaya neon, header GEGER, tab instrumen berikon (XAUUSD, NASDAQ, BTCUSD, NEWS), chip timeframe, kartu kaca dengan sudut membulat, grafik berlatar gradien, dan **navigasi bawah** (Beranda, Riwayat, Analitik, Pengaturan). Navigasi bawah hanya menggulir ke kartu yang sudah ada (Riwayat sinyal, Ringkasan teknikal/Indikator, Manajemen risiko/Samakan dengan broker); tidak ada fitur atau data baru.
- **Ikon:** `icons.py` menyimpan ikon GEGER (180x180 asli dari pengguna untuk layar utama iPhone, 192 px, dan favicon). Rute baru di `app.py`: `/apple-touch-icon.png`, `/icon-192.png`, `/favicon.ico`, `/manifest.webmanifest`. Judul halaman: GEGER Trading Signal.
- **Tidak diubah sama sekali:** mesin strategi, perhitungan Entry/SL/TP dan lot, konfirmasi M1, NEWS, momentum, koneksi MT5 (EA), `notify.py`, VPS, dan semua endpoint `/api/*`. Yang berubah hanya `index.html` (CSS dan kerangka tampilan; JS data tidak disentuh selain gaya grafik dan ikon judul), `page.py` (hasil build), `app.py` (rute ikon + nomor versi), `icons.py` (baru).
- **Pasang ikon di iPhone:** buka situs di Safari, Bagikan, Tambah ke Layar Utama. Bila ikon lama masih muncul, hapus ikon lama dari layar utama lalu tambahkan lagi (iOS menyimpan ikon lama).
- Tes: 326 lolos (nomor versi di dua tes diperbarui ke 19.47).

## Yang baru di v19.46: strategi Fibonacci dihapus

- Seluruh fitur Fib Retracement dibuang: modul `fib_setup.py`, kartu Fib di dasbor, tabel Fib tiap timeframe, tab **M1** (isinya hanya Fib), notifikasi FIB BUY/SELL LIMIT, DI ZONA ENTRY dan BATAL, serta alasan/peringatan Fib di sinyal utama.
- Sinyal utama (mesin strategi 3 keluarga), konfirmasi M1, NEWS, momentum, dan BTCUSD tidak diubah. Konfirmasi M1 tetap berjalan dari data M1 EA; hanya tab M1 yang dihapus.
- Env `FIB_*` tidak dipakai lagi dan boleh dihapus dari Vercel/VPS. Bagian "Fib" di catatan versi lama di bawah hanya riwayat.

Aplikasi web (Flask, jalan di Vercel) yang menampilkan sinyal BUY/SELL untuk XAUUSD dan NASDAQ,
radar berita ekonomi AS (CPI, PPI, NFP, FOMC, PCE), dan notifikasi lewat ntfy/Telegram.
Data harga bisa datang langsung dari MT5 lewat EA `SinyalMT5.mq5` (lihat `PANDUAN_MT5.txt`).

> Bukan saran investasi. Sinyal adalah kecenderungan dari data, bukan prediksi atau jaminan. Uji di akun demo dulu.


## Yang baru di v19.45: pair BTCUSD

- **Tab BTCUSD** di dasbor dengan M1/M5/M15/M30/H1, sinyal, notifikasi ntfy, dan penilaian sinyal sama seperti XAUUSD dan NASDAQ (mesin 3 strategi yang sama). Instrumen baru terdaftar di `data.py` (Twelve Data `BTC/USD`, lalu Yahoo `BTC-USD`) dan `signals.py` (profil risiko).
- **EA `SinyalMT5.mq5` dan `SinyalMT5-spread.mq5` versi 1.10:** input baru `SimbolBTC` (bawaan `BTCUSD`; salin nama persis dari Market Watch, mis. `BTCUSDm`; kosongkan bila tidak dipakai). EA mengirim tiga instrumen dengan kunci `XAUUSD`, `NASDAQ`, `BTCUSD`. Pasang ulang EA, isi `SimbolBTC`, dan pastikan simbol ada di Market Watch.
- **Profil risiko BTCUSD (asumsi awal, BELUM diuji backtest):** SL = 2,0 x ATR (batas 1,3 sampai 3,2 x ATR), TP 1R / 1,5R / 2R, risiko 0,3% per trade, nilai poin 1,0 USD per poin per lot. Ubah lewat env `ATR_MULT_BTCUSD`, `RR_BTCUSD`, `POINT_VALUE_BTCUSD`, dst. **Cek ukuran 1 lot dan nilai poin di broker Anda** (di banyak broker 1 lot = 1 BTC, di sebagian lain 0,01 atau 0,1 BTC).
- **NEWS tidak dipakai untuk BTCUSD:** lapisan NEWS dan momentum berita tetap hanya XAUUSD dan NASDAQ (BTC tidak bergerak oleh rilis USD seperti emas dan indeks). BTCUSD murni teknikal. Konstanta `NEWS_SYMS` di `app.py`.
- **Bitcoin buka 24 jam:** tidak ada jeda pasar, sehingga sinyal bisa muncul di akhir pekan saat emas dan Nasdaq tutup. EA kini tetap mengirim data akhir pekan karena BTC terus menghasilkan candle M1.
- **Kuota data:** bila memakai Twelve Data tanpa EA, BTCUSD menambah permintaan. Dengan EA hidup, tidak ada tambahan. Atur `NOTIFY_TARGETS` (mis. `XAUUSD:M15,NASDAQ:M15,BTCUSD:M15`) agar BTCUSD ikut notifikasi.
- Tes baru: `tests/test_btcusd.py`. Total 361 tes lolos.

## Yang baru di v19.44: teks versi di footer

- Footer halaman masih bertuliskan "Versi 19.36" karena teksnya tetap di `index.html`. Sekarang diambil dari server (`/healthz`), jadi selalu sama dengan `VERSION` di `app.py`. Tidak ada perubahan perilaku lain.

## v19.43: data USD pekan ini + notifikasi angka searah/berlawanan

- Faktor baru "Data USD pekan ini (Actual vs Forecast)" dari kalender (ADP, klaim pengangguran, JOLTS, ISM, dst.), hanya rilis yang terbit sebelum T-30; data yang relevan dengan jenis berita berbobot dua kali (`news_outlook.py`, bobot faktor 30%).
- Setelah angka keluar, aplikasi mengabarkan sekali apakah angka SESUAI atau BERLAWANAN dengan arah yang dikunci (notifikasi dan kartu tab NEWS). Arah terkunci tidak berubah.
- Belum diuji dengan feed kalender sungguhan (hanya data tiruan); bobot dan skala masih perkiraan sampai ada hasil beberapa rilis. Tes: 357.

## v19.42: gabungan arah terkunci T-30 + faktor Fed, geopolitik, indikator pendahulu

- Mekanisme kunci tetap dari v19.41 (`news_direction.py`, T-30, tanpa tren H1/harga, hasil sama di instance mana pun). Ditambah tiga faktor judul dari `news_macro.py`: ekspektasi Fed, geopolitik (bobot kecil 6%, arah eskalasi = emas naik belum terbukti di rezim sekarang), dan indikator pendahulu per jenis berita (NFP: klaim pengangguran, ISM, ADP; CPI: bensin; dst.), semuanya hanya judul berstempel <= T-30.
- Tes: 355 lolos. Tetap belum ada backtest dan pengambilan data internet belum diuji sungguhan.

## v19.41: ARAH NEWS TERKUNCI (tanpa level, tidak berubah-ubah)

- **Masalah:** arah pra-news lama dihitung dari tren H1 dan harga sekarang, jadi berubah mengikuti harga dan sering salah (NFP 4 Des: SELL dari harga, emas naik 66 poin).
- **Sekarang (`news_direction.py`):** satu arah BUY/SELL untuk emas dihitung SEKALI pada T-30 menit (`NEWS_LOCK_MIN`, bawaan 30) lalu DIKUNCI (Redis bila ada; tanpa Redis tetap sama karena hanya memakai data berstempel waktu <= T-30). Tanpa Entry/SL/TP. Sebelum T-30 tidak ada arah ditampilkan.
- **Sumber (tanpa kunci API):** imbal hasil 10 tahun, indeks dolar, minyak WTI, VIX, Nasdaq futures (Yahoo Finance; gerak 24 jam dan 3 hari dikali korelasi aktual 30 hari dengan emas), judul berita tentang berita itu, judul makro (minyak/Iran, peluang kenaikan Fed, dolar dan yield), riwayat reaksi, dan Forecast vs Previous. Tren H1 tidak dipakai.
- **Notifikasi:** pertama kali terkirim setelah arah terkunci, lalu pengingat di T-10 dan T-5 dengan arah yang sama.
- **Riwayat:** arah terkunci dicatat sebagai "Arah news (terkunci)" dan dinilai: benar bila 30 menit sejak rilis harga searah.
- `NEWS_DIRECTION=0` mengembalikan perilaku v19.40. Sinyal setelah rilis tidak diubah.
- **Belum teruji:** tidak ada backtest (data minyak/dolar historis tidak ada di aplikasi) dan pengambilan data Yahoo/RSS tidak bisa diuji dari lingkungan pengembangan tanpa internet; hanya diuji dengan data tiruan. Pantau akurasi di riwayat sebelum mempercayainya. Arah sebelum angka rilis tetap tebakan berdasar data, bukan prediksi.

## Yang baru di v19.36: seed riwayat harga dari MT5 untuk tab NEWS

- Studi reaksi berita kini memakai candle M5 dari MT5 Anda (`mt5_seed_xauusd_m5.csv.gz`, 100.000 candle, 27 Jun 2025 sampai 24 Nov 2026, sudah dalam UTC) untuk setiap tanggal rilis yang jendelanya tercakup penuh. Tidak butuh kuota Twelve Data dan tidak lagi macet di "31 dari 60" untuk tanggal dalam cakupan.
- Aturan aman: tidak menimpa hasil ukur yang sudah tersimpan; tanggal di luar cakupan (lebih lama dari Juni 2025) tetap diminta ke penyedia data; tanggal yang datanya tipis dilewati, bukan ditandai gagal. Bila file tidak ada atau rusak, perilaku sama seperti v19.35.
- Pengujian pada data Anda: 12 kejadian PCE terukur dari MT5; 33 dari 36 arah (5m, 15m, 60m) sama dengan angka Twelve Data, selisih rata-rata 1,6 poin.
- Memperbarui seed: ekspor M5 baru dari MT5, lalu `python mt5_seed.py build XAUUSD-STDc_M5.csv --utc-offset ny`. Untuk cakupan lebih panjang, ekspor M5 dengan tanggal awal lebih lama.
- `NEWS_SEED=0` mematikan; `NEWS_SEED_FILE` mengganti jalur file. Tab XAUUSD, NASDAQ, mesin sinyal, dan notifikasi tidak berubah.

## Yang baru di v19.35: panel mesin strategi ringkas (tampilan saja)

- Panel "V19 Advanced Strategy Engine" di tab XAUUSD dan NASDAQ kini satu baris: status (SINYAL/TUNGGU), jumlah keluarga yang searah, dan alasan belum ada sinyal (butuh 2 keluarga searah, ADX di bawah batas, volatilitas belum melebar). Tujuh kotak setup dilipat di balik "Detail 7 setup".
- Mesin sinyal TIDAK berubah. `ADX_MIN = 10` hanya dijadikan konstanta bernama dan dikirim ke halaman. Backtest 1-3 keluarga: satu keluarga saja lebih buruk daripada aturan 2 dari 3 (lihat bagian v19.33).

## Yang baru di v19.34: mode SNIPER (sinyal segera, tanpa menunggu konfirmasi M1)

- Pasang `REQUIRE_M1=0` (di environment Vercel atau `.env` VPS) untuk mode SNIPER. Notifikasi sinyal dikirim begitu candle TF tutup (sekali per sinyal) dengan Entry (limit di harga itu, atau market bila harga masih dekat), SL, TP, dan **batas waktu entry** (2 candle TF). Judulnya memuat "SNIPER"; teks lama "Tunggu konfirmasi M1" tidak muncul.
- Konfirmasi M1 tetap berjalan, tetapi hanya sebagai informasi ("M1 terkonfirmasi (info)", dengan pesan jangan entri dua kali).
- Bawaan tidak berubah (`REQUIRE_M1=1`): entry baru diumumkan setelah M1 terkonfirmasi. `SETUP_ALERT=1` tetap memberi peringatan setup sebelum M1.
- Batasan jujur: ini membuat sinyal lebih CEPAT, bukan lebih untung. Backtest (entry di penutupan candle, tanpa M1) menunjukkan SL sekitar 35% dan R rata-rata sekitar nol, jadi mempercepat entry tidak diharapkan mengubah hasil. Efek konfirmasi M1 belum teruji karena belum ada data M1.

## Yang baru di v19.39: sinyal NEWS tidak lagi wajib searah tren H1

- **Perubahan (`news_intelligence.py`):** sebelumnya BUY/SELL di panel "Analisis dampak makro" hanya terbit bila tren H1 searah bias makro. Sekarang arah ditentukan oleh data rilis (Actual vs Forecast). Tren H1 menjadi konteks: bila berlawanan, hasil tetap terbit tetapi ditandai **kontra-tren** (`counter_trend`, `h1_status`) dengan catatan risiko lebih tinggi. Tanpa Actual hasilnya tetap WAIT; NFP/RETAIL untuk NASDAQ tetap MIXED/WAIT.
- **Mengembalikan gerbang lama untuk jenis tertentu:** env `NEWS_H1_GATE`, mis. `NEWS_H1_GATE=CPI,PCE` (bawaan kosong).
- Modul momentum NEWS dan bias gabungan tidak berubah (keduanya sudah memperlakukan H1 sebagai bukti tambahan, bukan syarat).
- **Belum diuji:** perubahan ini memperbanyak sinyal NEWS, dan tidak ada backtest yang menunjukkan entri kontra-tren setelah rilis lebih baik atau lebih buruk. Pantau akurasinya lewat log NEWS sebelum mempercayainya.

## Yang baru di v19.38 (gabungan v19.36 + v19.37 + filter H1)

- **Filter tren H1 untuk XAUUSD M15** (`signals.py`): sinyal hanya diterbitkan searah tren H1 (EMA20 > EMA50 pada candle H1 yang sudah tertutup). Itu "Ide C" di `backtest.py --ideas`. Hasil uji data MT5 XAUUSD M15 (63.968 bar): sinyal 1.982 -> 1.111, R rata-rata setelah biaya +0,005 -> +0,047, p 0,010 (ambang 0,0167); paruh akhir +0,101R, paruh awal -0,008R. **Belum terbukti:** rentang 95% kasar sekitar -0,01 s.d. +0,11R, dan hasil per tahun mesin bawaan tidak konsisten. Wajib uji maju di demo 2-3 bulan sebelum uang nyata.
  - Cakupan: `H1_FILTER_SYMBOLS` (bawaan `XAUUSD`) dan `H1_FILTER_TFS` (bawaan `M15`). `H1_FILTER=0` mengembalikan perilaku sebelumnya. M5, M30, H1, dan NASDAQ tidak berubah.
  - Bila setup ada tetapi melawan tren H1, kartu menampilkan WAIT dengan alasan "melawan tren H1". Pelacakan dan notifikasi memakai aturan yang sama.
  - Kurang dari 50 candle H1 tersedia (JumlahBar EA kecil): filter dilewati agar sinyal tidak terblokir total.
  - Jangan masukkan `XAUUSD:M5` ke `NOTIFY_TARGETS` (uji M5 negatif di semua skenario).
- **Kunci API hanya untuk NEWS** (`app.py`): ringkasan narasi sinyal lewat Claude kini mati bawaan (`CLAUDE_NARRATIVE=1` untuk menyalakan). `ANTHROPIC_API_KEY` hanya dipakai Analisis AI tab NEWS (sekitar US$0,005 per panggilan, cache 15 menit).
- Tes baru: `tests/test_h1_filter.py`, `tests/test_narrative_off.py`. Total 341 tes lolos.
- Bukan saran investasi. Mesin ini belum terbukti menguntungkan.

## Yang baru di v19.33: hasil uji mesin sinyal pada data asli, tanpa perubahan perilaku

Perilaku aplikasi sama dengan v19.32 (mesin sinyal, level, notifikasi, tab NEWS tidak diubah). Yang bertambah: alat uji `backtest.py`
yang sudah divalidasi, dan hasil uji pada candle MT5 XAUUSD-STDc (M15: 12 Mar 2024 - 24 Nov 2026, 63.968 bar; M5: 27 Jun 2025 - 24 Nov 2026, 100.000 bar).

- Mesin bawaan XAUUSD M15 (1.982 sinyal): SL 35%, TP1 atau lebih 12%, tanpa hasil 52%. R rata-rata +0,005 setelah biaya 0,25 poin (+0,033 sebelum biaya); sinyal acak dengan proporsi BUY/SELL dan jarak SL sama: -0,034. M5 (2.908 sinyal): -0,030.
- RR rendah, satu keluarga strategi, filter ADX, sesi, EMA200, kedaluwarsa 24 candle: tidak ada yang lolos ambang p terkoreksi (0,005) sekaligus positif di paruh awal dan akhir.
- Tiga ide yang ditetapkan sebelum melihat hasil (`python backtest.py ... --ideas`): A tanpa lonjakan volatilitas, B entry limit pullback 0,5 ATR, C searah tren H1. Tidak ada yang lolos di M15 dan M5. C (searah tren H1) paling menjanjikan: +0,047 R di M15 (p 0,010) dan -0,003 di M5 (p 0,086), tetapi paruh awal negatif di keduanya. Belum cukup untuk mengubah mesin.
- Walk-forward (`--walkforward`: pilih skenario terbaik dari data sebelumnya, nilai pada blok berikutnya yang belum terlihat): M15 +0,032 R per sinyal (t=0,9), M5 -0,042 R (t=-1,7). Tidak ada cara memilih strategi yang untung secara meyakinkan di data baru. Ide C terpilih di 3 blok terakhir M15 dan positif di ketiganya, tetapi tidak di M5.
- Patch audit konfirmasi M1 (`signals.py`, `confirm_m1`): setup berstatus INVALID bila high/low candle M1 tertutup SEJAK sinyal terbit pernah menyentuh SL (sebelumnya hanya close terakhir), dan INVALID kini diprioritaskan di atas CONFIRMED. Selaras dengan aturan riwayat/backtest (menyentuh SL = kena SL). Tes tambahan: wick BUY dan SELL, tepat di SL, wick sebelum sinyal diabaikan. Perlu diketahui: high M1 adalah harga Bid, jadi untuk SELL sentuhan SL oleh Ask (Bid + spread) belum tertangkap.
- Langkah berikut yang jujur: uji maju. Ekspor ulang data setelah 2-3 bulan dan jalankan ide C pada data yang BELUM pernah dilihat.
- Opsi `--utc-offset ny` untuk server broker berjam tutup New York (GMT+2 musim dingin, GMT+3 musim panas AS), dan pembanding acak kini menjaga proporsi BUY/SELL agar tren pasar tidak dianggap keahlian.

## Alat uji `backtest.py` (tidak mengubah perilaku aplikasi)

Menjalankan mesin sinyal aplikasi pada candle MT5 sungguhan dan membandingkannya dengan sinyal ACAK yang berjumlah dan berjarak SL sama.
`python backtest.py XAUUSD_M15.csv --tf M15 --utc-offset ny --spread 0.25` (tambahkan `--ideas` untuk 3 ide perbaikan). Ekspor data: MT5 > View > Symbols (Ctrl+U) > tab Bars > pilih simbol, timeframe, rentang tanggal > Request > Export Bars.

- 10 skenario: bawaan, 3 dari 3 keluarga, satu keluarga saja (reversal / continuation / breakout), filter tren EMA200, ADX 20, sesi, RR 1/1.5/2, kedaluwarsa 24 candle.
- Hasil dibagi dua menurut waktu (awal dan akhir) dan diberi p-value terhadap sinyal acak. Layak dipertimbangkan hanya bila R positif di kedua bagian dan p di bawah ambang terkoreksi.
- Diuji: format ekspor MT5, kesetiaan terhadap `signals.track`, laju positif palsu pada random walk (3% pada p<0,05), dan edge yang sengaja ditanam terdeteksi.

## Yang baru di v19.32: BUY NOW / SELL NOW 10 dan 5 menit sebelum berita terjadwal (hanya tab NEWS dan notifikasi news)

- Notifikasi pra-news sekarang ada tiga tahap: jendela awal (60 menit), **10 menit**, dan **5 menit** sebelum rilis. Pada tahap 10 dan 5 menit, bila arah BUY/SELL ada, judulnya memuat **BUY NOW** atau **SELL NOW**; kartu sinyal di tab NEWS juga bertuliskan sama.
- Arah hanya muncul bila sudah lolos gerbang analisis lengkap yang sudah ada (`NEWS_REQUIRE_ANALYSIS`, `NEWS_MIN_ASPECTS`). Bila tidak ada arah, notifikasi tetap hanya memuat zona breakout dan tidak ada tulisan NOW.
- Pesan NOW menambahkan peringatan bahwa arah ini taruhan pada angka rilis, bukan konfirmasi harga. Spread melebar saat rilis. Cek tabel hasil benar/salah di tab NEWS sebelum mengandalkannya.
- `NEWS_PRE_NOW=0` mematikan tahap 10 menit dan tulisan NOW (kembali seperti v19.30). Sinyal dan arah pra-news tidak diubah.
- Kartu News momentum (v19.31) dipindah ke tab NEWS saja; tab XAUUSD, NASDAQ, dan M1 kembali persis seperti v19.30.

## Yang baru di v19.31: NEWS MOMENTUM (sinyal saat pasar bergerak mendadak karena berita tak terjadwal)

Untuk gerakan seperti emas dan Nasdaq naik 2-3% setelah aksi jual besar (relief rally). Modul: `news_momentum.py`.

- **Pemicu = gerakan harga**, bukan judul berita: impuls M5 minimal `MOM_ATR` (2,5) x ATR yang selesai dalam 60 menit.
- **Entry = BUY/SELL LIMIT di pullback** 38,2-61,8% dari impuls (limit di 50%). SL di luar awal impuls, TP memakai RR profil instrumen.
- **Syarat konfirmasi berita**: instrumen lain bergerak searah, atau skor judul (RSS Google News, 6 jam terakhir) searah. Judul yang jelas berlawanan menahan sinyal. Searah tren H1 tidak wajib (rebound memang melawan tren) tetapi jadi peringatan.
- **Bukti 0-3** (lintas aset, judul, tren H1) menggantikan persen keyakinan. Itu bukan probabilitas profit.
- Batal bila harga kembali ke awal impuls atau pullback lebih dalam dari 78,6%; kedaluwarsa 90 menit setelah puncak. Notifikasi: rencana baru, harga masuk zona, dan batal (hanya bila rencana pernah dikirim).
- Kartu "News momentum" muncul **hanya di tab NEWS** (XAUUSD dan NASDAQ), hanya saat ada impuls; tab lain tidak berubah. API: `/api/momentum?symbol=XAUUSD`.
- Mengikuti penahan kalender (`NEWS_GUARD_BLOCK`). Bekerja dari candle M5 MT5 (lewat `/api/mt5`) atau dari cron.
- Pengaturan: `NEWS_MOMENTUM=0` mematikan seluruhnya, `MOM_NOTIFY=0` hanya mematikan notifikasi. Lainnya ada di `.env.example`.
- **Batasan jujur**: berita tidak bisa di-backtest (RSS hanya menyimpan judul beberapa hari), kamus judul tidak menangani negasi, dan pada berita besar spread melebar sehingga limit bisa tidak terisi. Pakai di akun demo 2-4 minggu sebelum percaya. Bukan saran investasi.

## Perbaikan v19.26: sinyal Fib keluar saat harga sudah 30% menuju entry

- Aturan lama memakai posisi di skala Fib >= 0.3 (kira-kira 45% menuju zona). Aturan baru: **progres = (posisi Fib - 0.03) / (0.63 - 0.03)**. Sinyal rencana BUY/SELL LIMIT keluar saat progres >= **30%** dari titik balik (0.03) menuju tepi dekat zona entry (0.63), dan candle tertutup terakhir masih bergerak ke zona.
- Env baru `FIB_NOTIFY_PROGRESS` (bawaan 0.30; 0 = langsung saat setup muncul). `FIB_NOTIFY_AFTER` tidak dipakai lagi. Notifikasi menulis persen progres.
- Notifikasi Fib kini juga untuk **M5** (bawaan `FIB_NOTIFY_TFS=M5,M15,M30,H1`). Jika di Vercel/VPS Anda sudah menyetel `FIB_NOTIFY_TFS` sendiri, ubah nilainya agar memuat M5.
- **Kaki Fib v19.28:** bawaan sekarang `FIB_LEG_MODE=origin`: BUY ditarik dari **dasar ayunan** ke high (SELL dari puncak ke low), sama seperti tarikan manual. Mode lama (`last`) menarik dari higher low / lower high terakhir sehingga kaki lebih pendek, SL lebih dekat, dan zona entry bergeser. Mundur mencari dasar dibatasi `FIB_LEG_LOOKBACK` (bawaan 500 candle) dan berhenti di pivot yang menembus ujung kaki.
- **v19.29:** garis tengah **0.705** (OTE, garis cyan di TradingView Anda / "- E" di MT5) ikut ditampilkan di daftar level. Zona entry tetap 0.63 sampai 0.78. Cocok dengan gambar TradingView: low 3719.76 -> high 3758.43.
- Level harga Fib tidak berubah; sudah dicocokkan dengan gambar MT5 Anda (low 3719.49 -> high 3733.22): 3724.57 / 3722.51 / 3719.63 / 3732.81 / 3737.75 / 3742.28 / 3746.81.

## Yang baru di v19.25: kolom M1 (hanya Fib, tanpa notifikasi)

- Tombol **M1** di baris timeframe (paling kiri). M1 hanya menampilkan **Fib** (garis, zona, OB, SL, TP, struktur, RSI) dari candle M1; tidak ada sinyal BUY/SELL, tidak ada pelacakan sinyal, dan **tidak ada notifikasi**. M1 tidak masuk `SIGNAL_TFS`, jadi cron tidak menyentuhnya.
- Data M1 diambil dari kiriman EA (dihitung tiap kiriman, disimpan di kv `mt5m1fib:<simbol>`) atau, bila MT5 mati, dari sumber data biasa (cache 60 detik). Dasbor menyegarkan M1 tiap 20 detik.
- Karena candle M1 berisik: pivot `FIB_M1_PIVOT` (6) dan kaki minimum `FIB_M1_MIN_ATR` (6 x ATR M1), maksimum umur kaki 120 candle. Level Fib (zona 0.63-0.78, SL 0.99, TP -0.33/-0.66/-0.99) sama dengan TF lain.
- EA (`SinyalMT5.mq5`, `SinyalMT5-spread.mq5`) tidak diubah. Bukan saran investasi; belum ada backtest.

## Yang baru di v19.24: spread broker dibaca otomatis dari MT5

- EA versi baru **`SinyalMT5-spread.mq5`** mengirim selisih ask-bid tiap simbol. `SinyalMT5.mq5` yang lama **tidak diubah** dan tetap berfungsi; tanpa EA baru, spread tetap bisa diketik manual di kolom "Spread broker".
- Aplikasi memakai spread dari MT5 bila kolom manual kosong (tertulis "dibaca dari MT5"); ketikan manual selalu menang.
- Panel Manajemen risiko kini memasukkan spread ke jarak risiko (rugi bila SL = jarak SL + spread), sehingga lot yang disarankan sedikit lebih kecil.
- Peringatan sudah ada: bila spread lebih dari 20% jarak SL, kartu menyarankan tidak masuk.
- Cara pasang: salin `SinyalMT5-spread.mq5` ke MQL5/Experts, kompilasi (F7), ganti EA yang lama di chart dengan yang baru (input sama). **File EA ini belum dikompilasi di MetaEditor**; bila ada galat, laporkan apa adanya.
- Spread yang tampil adalah spread saat EA terakhir mengirim data. Saat berita besar spread bisa melebar tiba-tiba.

## Yang baru di v19.23: notifikasi setelah harga berbalik dari titik balik

- Rencana BUY/SELL LIMIT sekarang dikirim **setelah harga berbalik dari titik balik (0.03) dan menuju zona entry**: posisi harga di Fib sudah >= `FIB_NOTIFY_AFTER` (bawaan 0.3) dan candle tertutup terakhir bergerak ke arah zona. Sebelumnya dikirim begitu setup muncul.
- `FIB_NOTIFY_AFTER=0` mengembalikan perilaku lama (langsung saat setup muncul); naikkan (mis. 0.4) agar lebih lambat tapi lebih dekat ke zona. Notifikasi masuk zona dan BATAL tidak berubah.
- Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.22: kartu Fib hijau saat terbentuk + perbaikan Order Block

- **Latar hijau:** kartu Fib berwarna hijau saat setup aktif (MENUNGGU PULLBACK atau DI ZONA ENTRY); saat DI ZONA ENTRY borderan lebih tebal. Setup BATAL/SUDAH LEWAT tetap dilipat dan netral; LEWAT ENTRY tetap kuning.
- **Perbaikan OB:** candle yang hanya menyentuh tepi zona (irisan < 30% dari yang lebih kecil antara tinggi candle dan zona) tidak lagi dianggap OB, begitu juga candle lebih tinggi dari `FIB_OB_MAX_ATR` (2.0) x ATR (itu impuls, bukan OB). SL OB minimal `FIB_OB_MIN_RISK_ATR` (0.3) x ATR dari entry, tetapi tidak lebih lebar dari SL Fib 0.99. Sebelumnya bisa muncul SL 1.5 poin dengan RR 1:30+.
- Level Fib (zona 0.63-0.78, SL 0.99, TP -0.33/-0.66/-0.99) tidak berubah. Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.21: pelajaran dari tiga video Fibonacci

- **Struktur (BOS):** kaki Fib yang baik lahir dari break of structure. BUY valid bila high kaki = **HH** (menembus high sebelumnya); SELL valid bila low kaki = **LL**. Selain itu kartu menandai "struktur lemah". Hanya penanda, tidak memblokir order.
- **Divergensi RSI** sebagai konfirmasi tambahan (bukan syarat entry): hidden bullish (harga higher low, RSI lower low) atau regular bullish untuk BUY; kebalikannya untuk SELL. Dihitung dari dua swing terakhir, swing kedua harus sesudah ujung kaki. Matikan dengan `FIB_DIV=0`.
- **Tampilan:** setup Fib yang BATAL atau SUDAH LEWAT dilipat jadi satu baris (ketuk untuk detail) dan diurutkan di bawah setup yang masih aktif. Notifikasi memuat satu baris "Kualitas".
- Tidak berubah: zona entry 0.63-0.78, SL, dan TP -0.33 / -0.66 / -0.99 (sudah sejalan dengan video: tarik wick ke wick, SL di luar 1.0, TP dari ekstensi). Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.20: Order Block + BUY/SELL LIMIT siap pasang (Fib tanpa menunggu konfirmasi)

- **Order Block (OB) di dalam zona 0.63-0.78.** BUY = demand OB: candle turun terakhir sebelum harga naik menembus high-nya. SELL = supply OB: candle naik terakhir sebelum harga turun menembus low-nya. Syarat: menyentuh zona, ada displacement (close menembus ekstrem candle dalam 3 candle), belum ditutup menembus sisi jauhnya, dan bukan candle kecil (>= 0.15 ATR). Dipilih yang terbaru.
- **Rencana order limit:** entry di tepi OB (dijepit ke dalam zona), SL di luar OB + buffer `FIB_OB_BUFFER_ATR` (0.1 ATR), dipakai yang lebih dekat antara itu dan SL Fib 0.99. TP tetap -0.33 / -0.66 / -0.99. Bila tidak ada OB: entry di level 0.78 dan SL 0.99. Bila harga sudah di dalam OB, entry dipindah ke titik tengah OB; bila tetap tidak bisa, kartu memberi peringatan.
- **Notifikasi langsung:** rencana BUY/SELL LIMIT + SL + TP + OB dikirim begitu setup searah kaki terakhir muncul dan harga belum di zona (sekali per pasangan titik dan arah), lalu saat harga masuk zona, lalu kabar BATAL bila sebelumnya sudah diberitahukan. Matikan yang awal dengan `FIB_NOTIFY_EARLY=0`; matikan OB dengan `FIB_OB=0`. Gambar sebaliknya (alt) hanya diberitahukan saat masuk zona.
- Tidak ada konfirmasi M1 untuk Fib. Limit tidak terisi bila harga tidak kembali; limit terisi bisa langsung kena SL. Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.19: titik jangkar diberi label struktur (LL / LH / HL / HH)

- Kaki Fib kini ditampilkan seperti cara Anda menarik: **LL → LH** (BUY) atau **LH → LL** (SELL), di judul kartu, tabel per timeframe, dan notifikasi.
- Label dihitung dari pivot: high yang lebih rendah dari high sebelumnya = LH, low yang lebih rendah dari low sebelumnya = LL (dan sebaliknya HH/HL). Bila belum ada pembanding, tampil Low/High.
- Dua gambar dari pasangan titik yang sama tetap muncul (`fib` dan `fib.alt`). Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.18: Fib timeframe besar (M15-H4)

- Fib juga dihitung di **H4** (digabung dari candle H1/M30/M15, batas jam UTC, candle H4 yang belum lengkap dibuang). Pivot H4 lebih rapat (3 candle kiri/kanan) karena candle-nya besar.
- Kartu Fib punya lipatan **Fib tiap timeframe (M15-H4)**: arah, status, kaki (awal -> ujung), area entry, dan SL per timeframe, untuk dibandingkan dengan garis yang Anda tarik di TradingView.
- API `/api/signal` menambah `fib_tfs`; tiap sinyal M15/M30/H1 memuat `fib_h4`.
- Aplikasi tidak bisa membaca gambar di TradingView; kaki dipilih otomatis dari pivot terbaru. Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.17: peran level Fib dikoreksi

- **0.03 = titik balik** (ujung kaki, area pullback/balik arah), bukan TP.
- **TP1/TP2/TP3 = -0.33 / -0.66 / -0.99** (sebelumnya 0.03 / -0.33 / -0.66).
- **Entry berupa area 0.63-0.78** (bukan satu level). Kartu dan notifikasi menampilkan area itu, dan RR berupa rentang (tepi 0.63 - tepi 0.78).
- Status SUDAH LEWAT kini dipicu saat harga melewati 0.03 tanpa pullback. Env baru `FIB_TURN` (0.03); `FIB_TP` bawaan kini -0.33,-0.66,-0.99.
- Bukan saran investasi; belum ada backtest.

## Sebelumnya di v19.16: panel yang jarang dipakai diperkecil

Tiga panel di tab XAUUSD/NASDAQ kini berupa lipatan yang tertutup bawaan, tinggal ketuk judulnya untuk membuka: **Samakan dengan broker / TradingView**, **Hitung dari harga masuk Anda**, dan **Manajemen risiko**. Isi dan perhitungannya tidak berubah, hanya tampilannya.

## Yang baru di v19.14-19.15: setup Fib Retracement (sesuai pengaturan TradingView Anda)

Blok `fib` baru di setiap hasil analisis (`fib_setup.py`) dan kartu **Setup Fib Retracement** di tab XAUUSD/NASDAQ. Level persis seperti layar pengaturan Anda: **-0.99, -0.66, -0.33, 0.03, 0.63, 0.78, 0.99** (0.786 dan 2.618 tidak dicentang, jadi tidak dipakai).

- **Cara menggambar** sama dengan TradingView: level 0 di ujung kaki ayunan, level 1 di awal kaki, level negatif = perpanjangan. Diperiksa terhadap angka di screenshot Anda (0.63 = 3878.96, 0.78 = 3868.48, -0.99 = 3992.14).
- **Dua gambar dari pasangan titik yang sama (LL/LH), seperti cara Anda menarik garis:** low -> high = setup BUY, high -> low = setup SELL (`fib` dan `fib.alt`, keduanya tampil di dasbor). Area entry 0.63-0.78, SL di 0.99, TP1/TP2/TP3 di -0.33 / -0.66 / -0.99 (0.03 = titik balik; lihat v19.17).
- **Status:** MENUNGGU PULLBACK, DI ZONA ENTRY, LEWAT ENTRY (dekat SL), SETUP BATAL (lewat 0.99), SUDAH LEWAT (jangan kejar), BELUM ADA KAKI FIB.
- **Tidak mengubah sinyal utama.** Bila arah Fib berlawanan dengan sinyal 3-keluarga strategi, muncul peringatan; bila searah dan harga di zona, ditambah satu alasan di daftar alasan.
- **Env (semua opsional):** `FIB_ENABLED`, `FIB_ZONE` (0.63,0.78), `FIB_ENTRY` (0.78), `FIB_SL` (0.99), `FIB_SL_BUFFER_ATR` (0), `FIB_TP` (-0.33,-0.66,-0.99), `FIB_TURN` (0.03), `FIB_PIVOT` (10 candle kiri/kanan, supaya yang dipilih struktur besar seperti LL/LH, bukan riak kecil), `FIB_MIN_ATR` (kaki minimal 3x ATR), `FIB_MAX_AGE_BARS` (80).
- **Asumsi yang perlu Anda cek:** pemetaan level sudah dikonfirmasi Anda (v19.17); kaki ayunan dipilih otomatis lewat pivot, jadi bisa berbeda dari kaki yang Anda gambar manual. Belum ada backtest bahwa setup ini menguntungkan. Uji: `tests/test_fib.py`.

### Notifikasi Fib (EA MT5 tidak diubah)

- **Notifikasi:** pesan "FIB BUY/SELL DI ZONA ENTRY" (zona, entry limit, SL, TP, RR) sekali per pasangan titik jangkar dan arah, dan "FIB ... BATAL" bila harga melewati 0.99 setelah zona sempat diberitahukan. Hanya dari data segar dan pasar buka. Env: `FIB_NOTIFY` (1/off), `FIB_NOTIFY_TFS` (M5,M15,M30,H1).

## Yang baru di v19.13: Retail Sales jadi berita penuh (dengan sinyal Entry/SL/TP)

Retail Sales AS (Advance Monthly Retail Trade, U.S. Census Bureau, 08:30 ET) kini berdiri sejajar dengan CPI, PPI, NFP, PCE, dan FOMC di radar NEWS: jadwal resmi, riwayat reaksi emas, pembacaan kejutan angka (Core Retail Sales dulu, lalu Retail Sales), analisis lengkap, sinyal pra-rilis (1 jam sebelum) dan pasca-rilis dengan Entry/SL/TP, Riwayat sinyal news, dan notifikasi.

- **Jadwal 2026 dari rilis resmi Census.** Jadwal sempat bergeser akibat penutupan pemerintah akhir 2025, jadi tanggal yang dipakai adalah tanggal rilis SEBENARNYA: 14 Jan, 10 Feb, 6 Mar, 1 Apr, 21 Apr, 14 Mei, 17 Jun, 16 Jul, 14 Ags, 16 Sep, 15 Okt. Mendatang: 17 Nov, 16 Des 2026; 15 Jan, 17 Feb, 16 Mar, 16 Apr, 14 Mei, 16 Jun, 16 Jul 2027. Census baru menerbitkan sampai Jul 2027: Agu-Des 2027 tambahkan di `news.py` (`SCHEDULE["RETAIL"]`) atau lewat `EXTRA_EVENTS` setelah terbit.
- **Riwayat reaksi:** 11 rilis 2026 yang sudah lewat dipelajari (di atas minimum 6). Sampel kecil: bukti statistik tetap lemah, dan hanya 2026 yang ada di jadwal (FRED tidak dipakai untuk Retail Sales).
- **Kejutan angka:** unit 0,3 poin persen (aturan praktis, bisa diubah di `SURPRISE_CFG`). Angka di atas perkiraan = dolar kuat = emas cenderung turun. NASDAQ diperlakukan ambigu (MIXED), seperti NFP.
- **Kalender high-impact:** baris Retail Sales dan Core Retail Sales dari Forex Factory tidak lagi diulang di kartu kalender karena sudah ada di radar.
- Uji: `tests/test_retail.py`. Sama seperti berita lain, sinyal ini kecenderungan dari data, bukan prediksi atau jaminan; belum ada bukti dari data pasar nyata bahwa sinyal Retail Sales menguntungkan.

## Yang baru di v19.12: kalender hanya berita high-impact USD (berdampak ke XAUUSD)

Sama dengan v19.11, ditambah filter mata uang: bawaan hanya USD (`NEWS_CAL_CURRENCIES`), hanya label High, dan label versi dinaikkan ke 19.12 agar mudah dibedakan.

### Rincian kalender high-impact (`news_calendar.py`, sejak v19.11)

Radar bawaan (FOMC, NFP, CPI AS, PPI, PCE) tidak diubah. Di tab NEWS ada kartu baru **"Kalender high-impact"** untuk berita berdampak tinggi (label High) yang berdampak ke XAUUSD: Retail Sales, ISM, GDP, klaim pengangguran, pidato/notulen Fed, dan seterusnya. **Bawaan: hanya mata uang USD**, karena emas dihargai dalam dolar AS; berita mata uang lain (mis. CPI Kanada) berdampak tidak langsung. Tambahkan lewat `NEWS_CAL_CURRENCIES` (mis. `USD,EUR,CNY` atau `ALL`).

- **Sumber:** kalender Forex Factory (feed publik yang sudah dipakai radar), pekan ini + pekan depan, jam WIB. Tidak ada tanggal karangan; bila feed gagal, yang tampil radar bawaan + catatan manual + `CAL_EXTRA`.
- **Malam ini (Senin 16 Nov 2026, 20:30 WIB = 13:30 UTC):** dengan bawaan USD saja, hanya NY Empire State yang tampil. CPI Kanada (CAD) tampil bila `NEWS_CAL_CURRENCIES=USD,CAD`. Catatan dari kalender HP Anda: 6 data CPI Kanada dan NY Empire State Manufacturing dari kalender HP Anda ada di `MANUAL_EVENTS` (dipakai hanya bila feed tidak punya berita untuk mata uang dan jam yang sama). Jadwal CPI Kanada dikonfirmasi Statistics Canada.
- **Per berita:** hitung mundur, Perkiraan / Sebelumnya / Actual. Bila Actual belum terbaca dari feed (feed gratis sering belum memuatnya), **ketik di kolom Actual lalu Enter** untuk pembacaan kejutan.
- **Pembacaan kejutan:** untuk berita USD, arah emas (angka lebih kuat dari perkiraan = dolar kuat = emas cenderung turun; pengangguran/klaim kebalikannya). Untuk mata uang lain hanya ditulis arah mata uang itu sendiri; dampak ke XAUUSD/NASDAQ tidak langsung, jadi tidak ada arah untuk emas. Ukuran kejutan memakai aturan praktis per jenis berita (bukan hasil riset).
- **Tidak ada sinyal Entry/SL/TP dari lapisan ini.** Sinyal arah di radar bawaan bergantung pada riwayat reaksi harga per jenis berita; untuk berita baru ini riwayat itu tidak ada, jadi tidak dikarang.
- **Peringatan "hindari entry baru"** (banner di tab XAUUSD/NASDAQ dan baris ⚠ di notifikasi ENTRY SIAP) mulai 30 menit sebelum sampai 15 menit sesudah berita high-impact USD (radar bawaan ikut dihitung). `NEWS_GUARD_BLOCK=1` menahan notifikasi ENTRY SIAP di jendela itu (bawaan: hanya peringatan).
- **Notifikasi:** satu pesan per jam rilis (bukan satu per berita). USD: 60 dan 5 menit sebelum rilis; mata uang lain: 60 menit sebelum; pesan "angka keluar" hanya bila feed memuat Actual.
- **Env baru:** `NEWS_CAL_CURRENCIES` (bawaan `USD`), `NEWS_CAL_IMPACT` (bawaan `high`; `high,medium` untuk menyertakan yang sedang), `NEWS_GUARD` (off), `NEWS_GUARD_BEFORE` (30), `NEWS_GUARD_AFTER` (15), `NEWS_GUARD_CURRENCIES` (bawaan `USD`; `ALL` atau daftar), `NEWS_GUARD_BLOCK`, `NEWS_CAL_NOTIFY` (bawaan `ALL`; `off` atau daftar mata uang), `NEWS_CAL_NEXTWEEK=off`, `CAL_EXTRA` (JSON berita tambahan). Uji: `tests/test_news_calendar.py`.

Batasan jujur: lapisan ini hanya selengkap kalender Forex Factory (bukan seluruh dunia); pekan depan baru tersedia bila feed-nya terbit; judul berita tampil bahasa Inggris dari feed; aturan arah dicocokkan lewat kata kunci judul, jadi judul yang tidak dikenal hanya diberi angka tanpa arah. Belum diuji dengan feed asli dari server saya (jaringan terbatas): uji memakai baris sintetis bergaya Forex Factory, jadi pantau hari pertama.

## Yang baru di v19.10: sinyal arah pra-news menyala, 1 jam sebelum rilis

- **Sinyal arah (BUY/SELL dengan Entry, SL, TP) keluar mulai 1 jam sebelum rilis.** Sebelum itu kartu hanya TUNGGU. Ini membalik keputusan v19.5 (arah pra-news dimatikan) atas permintaan pengguna. Atur dengan `NEWS_PRE_SIGNAL_HOURS` (bawaan 1); matikan dengan `NEWS_PRE_DIRECTION=off`.
- **Gerbang analisis lengkap berlaku juga untuk sinyal pra-news:** ditahan bila kurang dari 3 aspek terkumpul atau analisis berlawanan arah dengan keyakinan >=55%; bila searah keyakinan +10. Lewati dengan `NEWS_REQUIRE_ANALYSIS=off`.
- **Notifikasi pra-news** dikirim 60 menit sebelum rilis (`NEWS_PRE_MIN`, bawaan 60; dulu 30) dan masih ada pengingat 5 menit sebelum rilis. Riwayat harga yang belum lengkap tidak lagi menunda notifikasi bila sudah ada minimal 3 kejadian.
- **Penilaian sinyal pra-news:** dinilai dari saat terbit sampai 60 menit SETELAH rilis (benar bila TP1 tersentuh lebih dulu, salah bila SL lebih dulu), tampil terpisah di kartu "Riwayat sinyal news".
- Cron memakai `history_sync` yang sama dengan halaman NEWS, jadi kuota data tidak terpakai dua kali dan hasil ukur tersimpan permanen.
- Peringatan: arah sebelum angka keluar sering berbalik oleh angka berita; riwayat benar/salah di aplikasi adalah ukuran yang jujur untuk menilai apakah fitur ini layak dipercaya.

## Yang baru di v19.9: riwayat news panjang (opsional, sejak 2007)

- `news_dates.py`: tanggal rilis resmi CPI, PPI, NFP, PCE sejak tahun yang Anda pilih, dari FRED (St. Louis Fed). Isi env `FRED_API_KEY` (gratis: fred.stlouisfed.org -> My Account -> API Keys) dan `NEWS_HISTORY_FROM=2007`. FOMC tidak tersedia dari FRED, jadi FOMC tetap memakai jadwal bawaan.
- `news_store.py`: hasil ukur reaksi harga tiap kejadian disimpan permanen di Redis, jadi tiap kejadian hanya diambil SEKALI dari OANDA/Twelve Data (sebelumnya diambil ulang tiap instance baru menyala). Tanggal yang tidak ada datanya di penyedia ditandai dan dilewati 14 hari, tidak lagi menghalangi tanggal lain.
- Jumlah kejadian yang dipelajari diatur `NEWS_HISTORY_N` (bawaan 12, maksimal 300). Untuk riwayat sejak 2007 set mis. `NEWS_HISTORY_N=300`. Pengambilan data berjalan bertahap (sesuai `NEWS_CALLS_PER_MIN`), jadi butuh waktu dan kuota; progres tampil di kartu riwayat.
- Tanpa env di atas, perilaku sama seperti sebelumnya (hanya jadwal 2026-2027).
- Batasan: data candle M5 emas sejak 2007 belum tentu tersedia di penyedia Anda (tanggal tanpa data dilewati); semua kejadian dihitung sama bobotnya, padahal pasar 2007-2015 berbeda dari sekarang. Karena itu `NEWS_HISTORY_N` bawaan tetap 12 (kejadian terbaru).

## Yang baru di v19.8: analisis lengkap sebelum sinyal news (`news_context.py`)

Sebelum sinyal entry news keluar, aplikasi mengumpulkan enam aspek lalu menggabungkannya:
1. **Riwayat reaksi emas** pada kejadian lalu (bawaan 12 kejadian, env `NEWS_HISTORY_N`, maksimal 40; makin banyak makin banyak kuota Twelve Data/OANDA).
2. **Harga dan tren H1** saat ini.
3. **Angka rilis** (Forecast, Previous, Actual) dari kalender Forex Factory.
4. **Berita terkini**: judul 3 hari terakhir dari RSS Google News (tanpa kunci), tentang jenis berita dan harga emas.
5. **Sentimen judul**: kamus frasa sederhana dari sudut pandang emas (tanpa penanganan negasi, jadi hanya satu aspek).
6. **Analisis AI** (opsional): isi env `ANTHROPIC_API_KEY` (dan `NEWS_AI_MODEL`, bawaan `claude-sonnet-5-5`; `NEWS_AI_TIMEOUT` detik, bawaan 6). Judul berita dikirim sebagai data, bukan instruksi, keyakinan AI dibatasi 70%, hasil di-cache 15 menit. Tanpa kunci, aspek ini dilewati. **v19.37:** kunci ini HANYA dipakai Analisis AI di tab NEWS (sekitar US$0,005 per panggilan, di-cache 15 menit). Ringkasan narasi sinyal lewat Claude kini mati bawaan; nyalakan dengan `CLAUDE_NARRATIVE=1` (boros: satu panggilan per candle baru per instrumen/timeframe).

Aturan penggabungan:
- Bias gabungan baru ada bila minimal **3 aspek** terkumpul dan **2 searah**; keyakinan dikali kelengkapan data dan dibatasi 65%.
- **Gerbang sinyal entry setelah rilis:** ditahan (TUNGGU) bila analisis lengkap baru <3 aspek (`NEWS_MIN_ASPECTS`) atau berlawanan arah dengan keyakinan >=55%; bila searah, keyakinan +10 (maksimal 80). Matikan gerbang dengan `NEWS_REQUIRE_ANALYSIS=off`.
- Analisis dihitung untuk berita yang tinggal <=24 jam (`NEWS_ANALYSIS_HOURS`) atau sudah rilis. Matikan semua dengan `NEWS_CONTEXT=off`.
- **Bias pra-news dicatat dan dinilai**: benar bila 30 menit sejak rilis harga searah bias. Hasilnya tampil terpisah dari sinyal entry di kartu "Riwayat sinyal news". Tidak ada notifikasi SALAH untuk bias, hanya untuk sinyal entry.
- Sinyal pra-news tetap tanpa arah entry (lihat v19.5).

Batasan jujur: judul RSS bukan isi artikel, kamus sentimen kasar, AI bisa keliru dan menambah biaya/latensi, dan Forecast/Actual masa lalu tidak tersedia dari kalender, jadi "tahun lampau" hanya berupa reaksi harga emas pada kejadian lalu. Tanggal berita sebelum 2026 belum ada di jadwal.

## Yang baru di v19.7: kartu risiko mendukung akun cent

- Kartu "Manajemen risiko" punya kotak **Akun cent**: saldo dan hasil dalam USC (nilai per poin per lot tetap diisi dalam USD).
- Kartu selalu menampilkan **rugi bila SL di lot minimum 0,01** (nilai dan persen saldo). Bila angka itu melebihi batas risiko Anda, muncul peringatan merah "Setup ini tidak muat di saldo Anda" dan lot tidak dibulatkan ke atas.
- Contoh NASDAQ (nilai 1 USD per poin per lot, jarak SL 142,7 poin): lot 0,01 merugi 142,7 USC; pada saldo 1000 USC itu 14,3%.
- Jarak SL bisa dipersempit lewat env (`SL_MIN_ATR_NASDAQ`, `SL_MAX_ATR_NASDAQ`, `ATR_MULT_NASDAQ`), tetapi SL yang lebih dekat dari kebisingan normal harga lebih sering kena.

## Yang baru di v19.6: jadwal news 2027

- Jadwal NFP, CPI, PPI (BLS), keputusan FOMC (Federal Reserve), dan sebagian PCE (BEA) untuk 2027 sudah ditambahkan dan diperiksa terhadap kalender resmi pada 14 Nov 2026.
- Rapat FOMC 26-27 Okt 2027 khusus diskusi strategi tanpa voting suku bunga, jadi tidak dimasukkan.
- PCE 2027: BEA baru menerbitkan sebagian tanggal (Mar, Mei, Agu, Sep, Okt, Nov, Des). Januari, Februari, April, Juni, dan Juli belum ada; tambahkan di `news.py` (`SCHEDULE["PCE"]`) setelah BEA menerbitkannya.
- PCE 25 Nov dan 23 Des 2026 sekarang berstatus terkonfirmasi (tanpa tanda ≈).

## Yang baru di v19.5: sinyal NEWS lebih jujur, ada riwayat benar/salah

- **Tidak ada prediksi arah sebelum rilis.** Kartu dan notifikasi pra-news hanya memuat zona breakout (rencana bersyarat). Bisa dinyalakan lagi dengan `NEWS_PRE_DIRECTION=on` (tidak disarankan).
- **Sinyal sesudah rilis lebih ketat:** tanpa angka Actual, arah dari harga saja baru dikeluarkan setelah menit ke-10 dan kekuatan buktinya maksimal 50%; bila angka dan harga bertentangan hasilnya TUNGGU; kekuatan bukti tidak pernah 100% (maksimal 80%).
- **Riwayat sinyal news** (kartu di tab NEWS, file `news_log.py`): setiap sinyal BUY/SELL news yang diterbitkan dicatat, lalu dinilai dari candle M5. BENAR = TP1 lebih dulu, SALAH = SL lebih dulu (SL dan TP1 satu candle dihitung SALAH), NETRAL = 60 menit tanpa keduanya, BERBALIK (v19.56) = SL kena tetapi harga sempat menempuh separuh jalan ke TP1. Sinyal yang SALAH atau BERBALIK juga dikirim sebagai notifikasi. Disimpan di Redis bila tersedia.
- **Pembacaan kalender lebih andal:** sekitar jam rilis (3 menit sebelum sampai 45 menit sesudah) kalender dibaca tiap 90 detik agar Actual cepat terbaca; saat server membatasi (429) atau gagal, data terakhir yang berhasil tetap dipakai dan permintaan ditunda.

## Yang baru di v19.4: kembali ke RSI 14 + Divergence, perapian kecil

- Mesin sinyal sama dengan v19.2: detector **RSI Divergence** (RSI periode 14) di keluarga Reversal. Percobaan v19.3 (RSI 8 Close) tidak dipakai: dalam uji sintetis detector itu tidak pernah ikut menghasilkan sinyal akhir karena bertabrakan dengan filter VWAP, dan perubahan periode RSI global ikut mengubah Trend Pullback, peringatan 75/25, dan konfirmasi M1.
- Dokumentasi: RR default NASDAQ di tabel v18 disamakan dengan kode dan `.env.example` (1 / 1,5 / 2).
- Tes baru (`tests/test_v194.py`): periode RSI bawaan 14, detector divergence menyala pada kasus buatan dan tidak melihat masa depan, serta RR NASDAQ konsisten dengan `.env.example`.
- Catatan jujur: perbandingan v19.2 vs v19.3 memakai data sintetis, bukan data pasar nyata, sehingga tidak membuktikan profitabilitas. Lakukan backtest data MT5 asli dan forward-test di akun demo.

## Yang baru di v19.0: Advanced Strategy Engine (mesin utama)

v19 menggantikan konsensus tiga strategi v18 sebagai mesin sinyal teknikal utama untuk XAUUSD dan NASDAQ. Tujuh detector dikelompokkan menjadi tiga keluarga agar setup yang berkorelasi tidak dihitung sebagai suara terpisah:

- **Reversal:** Liquidity Sweep, S/R Rejection, RSI Divergence.
- **Continuation:** Trend Pullback, Fair Value Gap (FVG), Order Block.
- **Breakout:** Momentum Breakout.

Maksimal satu suara per keluarga; sinyal BUY/SELL memerlukan sedikitnya dua dari tiga keluarga searah. VWAP, ADX, dan ekspansi ATR menjadi filter konteks, bukan suara tambahan. Confidence 70/90 adalah skor keselarasan keluarga, bukan probabilitas menang. Hasil strategi ini dipakai oleh analisis sinyal dan pelacakan riwayat, bukan endpoint Shadow. Konfirmasi M1 wajib, proteksi entry terlambat, SL/TP dinamis, profil risiko, NEWS, notifikasi, API, serta EA MT5 v18 dipertahankan. EA hanya mengirim candle ke aplikasi; aplikasi tidak mengirim order otomatis.

**Batas implementasi yang perlu diketahui:** penyelarasan multi-timeframe (MTF) lintas candle HTF belum diaktifkan pada paket ini karena alur feed MT5 saat ini memproses timeframe secara terpisah dan belum mengikat candle HTF tertutup ke sinyal timeframe aktif. Jangan menganggap filter MTF sudah berjalan. Filter VWAP memakai rolling 24 candle (proxy VWAP bila volume tidak tersedia), sehingga bukan VWAP sesi bursa resmi. Aturan ini perlu backtest dan forward-test demo; tidak ada klaim profitabilitas.

## Yang baru di v18: dua instrumen, konfirmasi M1 wajib, anti entry terlambat

Tampilan dasbor, tab NEWS, alur data, notifikasi KELUAR/MELEMAH, dan EA MT5 tetap sama dengan v17. Yang berubah:

| Fitur | v17 | v18 |
|---|---|---|
| Consensus 3 strategi | XAUUSD saja (patch: NASDAQ) | XAUUSD **dan** NASDAQ |
| Konfirmasi M1 | tampil sebagai info, notifikasi "sinyal baru" terkirim sebelum M1 | **wajib**: notifikasi entry hanya setelah M1 `ENTRY SIAP`; dasbor menulis jelas kapan jangan entry |
| Entry terlambat | hanya cek zona di M1 | status `TERLAMBAT` bila harga sudah mengejar lebih dari `ZONE_R` x jarak SL, atau batas waktu `ENTRY_MAX_BARS` candle TF lewat; `SETUP BATAL` bila SL tersentuh |
| SL/TP | ATR x 1,5, RR tetap | **dinamis**: SL = ekstrem struktur 8 candle + buffer, dibatasi `SL_MIN_ATR`..`SL_MAX_ATR` x ATR; TP = RR instrumen x jarak SL nyata; saat `ENTRY SIAP`, Entry/TP dihitung ulang dari harga M1 sekarang dengan SL sinyal yang sama |
| Risiko | satu set angka | **profil terpisah** XAUUSD dan NASDAQ (env `NAMA_XAUUSD` / `NAMA_NASDAQ`), kartu "Manajemen risiko" + kalkulator lot di dasbor, endpoint `/api/risk` |

Status konfirmasi di dasbor: `ENTRY SIAP` (semua syarat M1 terpenuhi), `MENUNGGU KONFIRMASI M1`, `TERLAMBAT` (mengejar atau batas waktu), `SETUP BATAL` (SL tersentuh).

Default bawaan (semuanya bisa diubah lewat env, lihat `.env.example`):

| Pengaturan | XAUUSD | NASDAQ |
|---|---|---|
| SL cadangan (ATR x) | 1,5 | 1,8 |
| Batas SL dinamis (ATR x) | 1,0 sampai 2,5 | 1,2 sampai 3,0 |
| RR TP1/TP2/TP3 | 2 / 3 / 4 | 1 / 1,5 / 2 |
| Batas mengejar (x jarak SL) | 0,5 | 0,4 |
| Batas waktu entry | 2 candle TF | 2 candle TF |
| Risiko awal kalkulator lot | 1,0% | 0,5% |
| Nilai per 1,00 poin per 1 lot | 100 USD | 1 USD (cek broker Anda) |

**Penting:** angka di tabel adalah titik awal yang masuk akal, bukan hasil optimasi atau backtest. Perbedaan NASDAQ (SL lebih lebar, batas mengejar lebih ketat) adalah asumsi bahwa indeks lebih berisik dan sering gap. Amati di akun demo lalu sesuaikan. Nilai per poin per lot berbeda antar broker; selalu cek spesifikasi kontrak simbol Anda. Statistik "Riwayat sinyal" dihitung dari candle TF dan belum menyaring dengan konfirmasi M1 (data M1 historis tidak disimpan), jadi hasil nyata dengan gerbang M1 bisa berbeda.

Variabel baru: `REQUIRE_M1` (default 1; 0 mengembalikan notifikasi "sinyal baru" v17), `SETUP_ALERT` (1 = tetap kirim peringatan setup sebelum M1), `INTERNAL_CRON` (khusus VPS), serta pengaturan risiko per instrumen. Panduan VPS: `DEPLOY.md`. Uji v18: `python -m unittest tests.test_v18 -v`.

## Yang baru di v17: 3-strategy consensus untuk sinyal teknikal

Mesin sinyal teknikal XAUUSD di `signals.py` kini memakai tiga setup tambahan dan menerbitkan BUY/SELL hanya jika minimal dua strategi memberi arah yang sama:

1. **Liquidity Sweep Reversal** — candle menembus swing 12 candle sebelumnya lalu ditutup kembali di dalam range dengan rejection wick.
2. **Trend Pullback** — tren EMA20/EMA50, pullback di sekitar EMA20 (toleransi 0,35 ATR), candle konfirmasi, dan RSI di sisi 50.
3. **Momentum Breakout** — close menembus high/low 20 candle sebelumnya dengan body minimal 0,5 ATR.

Dashboard menampilkan hasil tiap strategi, jumlah suara, dan status konsensus. Sinyal historis yang dipakai fitur tracking juga menggunakan aturan konsensus baru. Strategi lama EMA/RSI/perubahan 24 jam tetap dihitung dan ditampilkan sebagai pembanding (`legacy_direction`), bukan dihapus. Mesin konsensus ini berlaku untuk XAUUSD dan NASDAQ (sejak v17.1/v18).

**Penting:** aturan ini adalah versi awal berbasis OHLC dan belum terbukti menghasilkan profit. Angka confidence 70/90 adalah skor jumlah strategi yang setuju, bukan probabilitas menang. Target drawdown di bawah 10% belum dapat diklaim tanpa backtest tick data, spread, komisi, slippage, dan validasi out-of-sample. Gunakan akun demo terlebih dahulu.

Uji mesin strategi: `python -m unittest tests.test_strategies -v`.

## Yang baru di v16: tab NEWS selalu memberi arah

**Masalah di v15.1:** tab NEWS menulis "TUNGGU" terus. Penyebabnya dua:
1. Riwayat harga dimuat bertahap karena kuota per menit penyedia data (misalnya "4 dari 6"), dan sinyal diblokir selama riwayat kurang dari 6 kejadian.
2. Meski riwayat sudah 6 kejadian, uji statistik lama (interval Wilson 95%) hanya lolos bila **semua 6 kejadian** bergerak ke arah yang sama. Hampir tidak pernah terjadi, jadi hasilnya selalu TUNGGU.

**Perbaikan:** sinyal kini berupa skor dari beberapa faktor. Arah selalu keluar bila ada data, dan **kekuatan bukti** ditampilkan jujur (sampel kecil = lemah).

| Saat | Faktor yang dipakai |
|---|---|
| Sebelum rilis | tren H1 (bobot 40%), kecenderungan riwayat reaksi (35%, ditahan bila sampel kecil), Forecast vs Previous (penyesuaian kecil) |
| 0 sampai 5 menit setelah rilis | tetap TUNGGU (spread lebar), tetapi menampilkan "arah awal" dari angka bila Actual diisi |
| Setelah 5 menit | reaksi harga (50%), kejutan angka Actual vs Forecast (40%), pola lanjutan riwayat (penyesuaian kecil) |

**Cara membaca angka berita** (dari video referensi dan praktik umum, ada juga di aplikasi pada kartu "Cara membaca"):
- Bandingkan **Actual dengan Forecast**, bukan dengan Previous.
- Actual di atas Forecast (inflasi, pekerjaan, atau suku bunga lebih tinggi) → dolar menguat → emas cenderung turun → **SELL**.
- Actual di bawah Forecast → dolar melemah → emas cenderung naik → **BUY**.
- Sama persis → ikuti reaksi harga. Bila angka dan harga bertentangan, **harga diutamakan**.
- Besar kejutan memakai satuan praktis di `news.py` (`SURPRISE_CFG`): CPI/PPI/PCE 0,1 poin persen, NFP 50 ribu, suku bunga 0,25. Ubah sesuai pengalamanmu.

**Sumber angka:** Forecast dan Previous dibaca otomatis dari feed kalender Forex Factory
(`https://nfs.faireconomy.media/ff_calendar_thisweek.json`, hanya memuat pekan berjalan). Feed gratis ini **tidak memuat Actual**,
jadi Actual diketik manual tepat setelah rilis di kartu "Angka berita". Bila feed gagal terbaca, isi semuanya manual. Aplikasi tetap jalan.

## Yang baru di v19.2 NEWS: dampak berita lintas instrumen (NEWS-only)

Pembaruan ini hanya menambah konteks analisis pada tab NEWS. Mesin sinyal teknikal di `signals.py`, profil risiko, konfirmasi M1, notifikasi sinyal teknikal, dan alur EA MT5 tidak diubah.

- Modul baru `news_intelligence.py` menggabungkan kejutan Actual (bila tersedia) dengan tren H1 NASDAQ dan XAUUSD.
- Panel NEWS menampilkan bias makro, tren H1, dan hasil konfirmasi untuk kedua instrumen.
- Untuk CPI/PPI/PCE/FOMC, bias makro hanya ditampilkan sebagai kecenderungan; BUY/SELL lintas instrumen hanya muncul jika Actual tersedia dan tren H1 searah. Selain itu hasilnya WAIT.
- NFP untuk NASDAQ ditandai MIXED/WAIT karena dampaknya dapat mendukung pertumbuhan tetapi juga menaikkan yield.
- Panel ini adalah mesin aturan transparan, bukan AI/LLM dan bukan probabilitas menang. Tidak ada order MT5 yang dikirim.
- Sinyal NEWS XAUUSD yang lama dipertahankan. Studi reaksi historis yang lama tetap XAUUSD; pembaruan ini belum mengklaim historical backtest NASDAQ atau sentiment artikel berita.

Uji logika tambahan: `python -m unittest discover -s tests -p 'test_news_intelligence.py' -v`.

## Struktur file

| File | Fungsi |
|---|---|
| `app.py` | server Flask, rute API, cron notifikasi |
| `news.py` | jadwal berita, studi reaksi harga XAUUSD, pembaca angka berita, sinyal news lama |
| `news_intelligence.py` | analisis bias makro NEWS untuk NASDAQ dan XAUUSD |
| `signals.py` | sinyal teknikal, profil risiko per instrumen, SL/TP dinamis, konfirmasi M1 + anti entry terlambat |
| `data.py` | pengambilan harga (MT5/OANDA/Twelve Data/Yahoo) |
| `notify.py` | notifikasi ntfy/Telegram |
| `index.html` | tampilan dasbor (sumber) |
| `page.py` | **dibuat otomatis dari `index.html`** (`python build_page.py`), wajib ikut di-upload |
| `build_page.py` | pembuat `page.py` |
| `wsgi.py`, `requirements-vps.txt`, `deploy/`, `DEPLOY.md` | deploy VPS (gunicorn, systemd, nginx) |
| `.env.example` | daftar semua variabel lingkungan |
| `SinyalMT5.mq5` | EA MT5 pengirim harga broker |
| `tests/` | uji otomatis (data uji sintetis) |

## Deploy di Vercel

1. Upload semua file ke repositori GitHub (lihat bawah), Vercel otomatis membangun ulang.
2. Variabel lingkungan yang sudah ada tetap dipakai. Yang baru dan **opsional**:
   - `NEWS_FEED=off` untuk mematikan pembacaan kalender Forex Factory (angka diisi manual saja).
   - `NEWS_FEED_URL` untuk mengganti alamat feed.
   - `NEWS_PRE_SIGNAL_HOURS` (bawaan 24): sinyal arah sebelum news baru terbit sejak sekian jam sebelum rilis; lebih jauh dari itu kartu hanya menampilkan TUNGGU dan riwayat reaksi.
   - Lainnya seperti sebelumnya: `TWELVEDATA_API_KEY`, `CRON_SECRET`, `NTFY_TOPIC`, `NEWS_CALLS_PER_MIN`, `NEWS_PRE_MIN`, `EXTRA_EVENTS`, dst.
3. Tunggu status **Ready**. Di bawah dasbor tertulis "Versi 18". Cek juga `/healthz` (harus memuat `"version": "18"`).

## Upload ke GitHub dari iPhone (tanpa PC)

1. Buka zip di aplikasi **Files** (ketuk file zip, otomatis terekstrak jadi folder).
2. Buka repositori `sinyal-xauusd` di Safari (github.com) → **Add file** → **Upload files**.
3. Pilih file dari folder hasil ekstrak. Untuk pembaruan dari v17 ke v18 upload: **signals.py, app.py, notify.py, index.html, page.py, README.md, tests/test_strategies.py, tests/test_v18.py**. Paket ini lengkap, jadi menimpa semua file juga aman. File untuk VPS (`wsgi.py`, `deploy/`, dst.) tidak dipakai Vercel dan boleh dilewati.
4. Tulis pesan commit, tekan **Commit changes**. Vercel membangun ulang otomatis.

## Menjalankan uji

```
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Uji memakai **harga dan riwayat sintetis buatan** untuk memeriksa logika kode. Itu bukan data pasar nyata dan bukan hasil backtest strategi.

## Batasan yang perlu diketahui

- Riwayat reaksi per jenis berita hanya 4 sampai 8 kejadian (jadwal resmi 2025 akhir sampai 2026). Sampel sekecil itu membuat bukti statistik lemah, dan aplikasi menampilkannya apa adanya.
- Aturan "Actual di atas Forecast = emas turun" adalah kecenderungan umum, bukan hukum. Pasar bisa bereaksi pada angka inti, revisi, atau nada pidato.
- Feed Forex Factory adalah feed publik tidak resmi. Bisa berubah atau dibatasi sewaktu-waktu.
