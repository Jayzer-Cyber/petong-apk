# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 14-12-2026 00:25 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif Termux (v7.0.49, Mode Owner Unlimited).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru (sinkron v7.0.49).
- `~/petong-apk/`      : Repositori proyek APK Android (Buildozer + Web UI Modern v7.0.49 + Foreground Service).
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Ringkasan Perbaikan & Fitur Terbaru (14-12-2026 — Build #123 / Commit `5d630d5`)
- **Perbaikan Tampilan Video & Background (`~/petong-apk/ui_web.py`)**:
  - Mengunci dimensi kontainer video di WebView APK (`height: 205px; aspect-ratio: 16/9; object-fit: cover;`) dan menghapus atribut `controls` bawaan Android agar ukuran video tidak mengecil atau tertutup *overlay* sistem.
  - Menambahkan `min-height: 100vh` serta `background-attachment: fixed` pada `html, body` sehingga latar belakang tema tampil penuh hingga ke bawah pada tab menu yang pendek (`Pesan`, `Guard`, `Sniper`, `Alat`).
- **Cache Status Promo & Lisensi Anti-`UNLICENSED` (`~/petong-apk/main.py`)**:
  - Menyimpan hasil verifikasi status `"OK"` (termasuk **Mode Promo Aktif (Gratis)**) ke file lokal `lisensi_promo_cache.json` (berlaku 6 jam).
  - Mencegah layar terkunci menjadi `"UNLICENSED"` dan meminta aktivasi voucher ketika pengguna menekan tombol Home lalu kembali membuka APK.
- **APK Live Log Real-Time & Progress Bar 100% 3 Warna (`~/petong-apk/engine_autopost.py`, `main.py`, `ui_web.py`)**:
  - **Tata Letak Responsif & Pembeda Server**: Setiap baris antrean di `#logBox` menggunakan *flexbox* yang pas di layar HP, dilengkapi legenda warna serta pewarnaan nama channel per server (**Hijau `🦖 Nemo`** vs **Ungu `🦉 iHemo`**).
  - **Indikator Status Permanen (`last_st`)**: Menyimpan status hasil pengiriman terakhir setiap channel (`✔ Sukses`, `⚠️ Limit`, `✖ Gagal`) di samping hitung mundur jeda sehingga tetap terbaca selama menunggu siklus berikutnya.
  - **Progress Bar 100% Posisi Tetap & 3 Warna**: Mengunci posisi *progress bar* pada slot tetap (`min-height: 34px`), menahan tampilan `100%` selama `1.4` detik agar tertangkap Web UI, dan membedakan warna hasil akhir (**Hijau** = Sukses, **Kuning** = Limit DC / Slowmode / Cooldown, **Merah** = Gagal / Terhapus Bot), disertai keterangan alasan jeda aktif (**Human Break**, **Slowmode DC**, atau **Jeda Channel**) serta ringkasan hasil terakhir (`#logLastInfo`) yang diam stabil tanpa berkedip.
- **Pipeline Build GitHub Actions (`~/petong-apk/.github/workflows/build_apk.yml`)**:
  - Menggunakan alur *single-pass Buildozer* yang stabil dan terbukti hijau (`Build #123`, commit `5d630d5`).

## 3. Catatan Pengembangan Selanjutnya
- Menguji instalasi APK hasil **Build #123** secara langsung di perangkat Android (cek pemutaran video, perpindahan tombol Home, serta *live log* saat Auto-Post berjalan).
- Opsional: Sinkronisasi fitur atau penyesuaian minor antara `~/petong-apk/` dengan `~/post-dc/` dan `~/nextupdate/` melalui `~/switch/switch.py` jika diperlukan.
