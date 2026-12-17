# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 17-12-2026 15:56 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif Termux & Web UI (v7.0.65, Mode Owner Unlimited).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru (sinkron).
- `~/petong-apk/`      : Repositori proyek APK Android (Buildozer + Web UI Modern + Foreground Service + Native Java `PetongWebChromeClient`).
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, `upload_github.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`, `chid_ui.py`) & generator link 1x pakai (`bsp.py`, `bsp_apk.py`).
- `$PREFIX/bin/`       : Shortcut & alias aktif: `web` (Web UI port `18999` + symlink `config.json`), `chidapk`, `potongvid`, `lsvideo`, `dlvid`.

## 2. Arsitektur Rilis OTA Ganda
- **Repositori Termux (`Jayzer-Cyber/Auto-Post-Chanel-DC`)**: Menggunakan `version.json` & paket terkompilasi `post-dc.zip` (`.pyc`), dikemas via `~/post-dc/update_paket.sh` (mengecualikan cache media `.mp4`/`.mp3`, `tokens.txt`, dan file pribadi).
- **Repositori APK (`Jayzer-Cyber/Petong-dc-releases`)**: Menggunakan `ota_version.json` & *hot-reload* file satuan (`ui_web.py`, `lisensi.py`, `engine_autopost.py`, `api_ekstra.py`, `safety_guard.py`) ke folder `ota_updates/`.

## 3. Riwayat Log Update
- [17-12-2026 15:56 WIB] [RILIS v7.0.66] Memperbaiki reset data user saat update: menambahkan auto-backup & restore data user di `updater.py` (`token.txt`, `tokens.txt`, `config.json`, `pesan/`), serta menambahkan auto-migrasi folder data APK lama & penyalinan template `01_The_Lost_Nemo` / `02_iHemo` langsung ke `petong_data/pesan/` (255 channel) dan sinkronisasi dua arah `token.txt` <-> `tokens.txt` + `.petong_vault` di `~/petong-apk/main.py`.
- [17-12-2026 08:10 WIB] [RILIS v7.0.65] Menambahkan sistem rotasi giliran antrean channel berbasis **`last_sent_at`** (*Least-Recently-Sent / FIFO*) di `engine_autopost.py` (tersimpan persisten di `config.json`) agar channel yang belum terkirim atau paling lama tidak terkirim selalu diprioritaskan pada siklus berikutnya.
- [17-12-2026 07:54 WIB] [RILIS v7.0.64] Memperketat pengaman rate-limit di `safety_guard.py` dari 3x menjadi **1x kena HTTP 429 langsung cooldown 2 jam (7200 detik)** persisten di `token_cooldown.json`, serta mengubah batas percobaan gagal umum di `engine_autopost.py` dari 3x menjadi **1x**.
- [17-12-2026 07:16 WIB] [RILIS v7.0.63] Mengembalikan default jeda impor CHID (`chid_ui.py`, `chid.py`, `api_ekstra.py`) & 131 channel aktif dari `4500` menjadi **`300` detik (5 menit)** sehingga total jeda normal menjadi `slowmode_dc (2 jam) + 300d + jitter` (2 jam 5 menit).
- [17-12-2026 02:11 WIB] [RILIS v7.0.62] Menambahkan 4 tema musiman baru (`tahun_baru`, `imlek`, `ramadan`/`lebaran`, `cyberpunk`) di `ui_web.py` & Menu [11] `buat_lisensi.py`, menyinkronkan `lisensi.py` (`cek_status_lisensi_ui()` untuk Mode Promo Tanpa Voucher), serta memasang symlink `~/petong-apk/config.json` -> `~/post-dc/config.json`.
- [16-12-2026 15:34 WIB] [RILIS v7.0.51] Native Android File Picker (`PetongWebChromeClient.java`), popup konfirmasi restore `.zip`, isolasi status folder `pesan/`, menu `[V] Impor Voucher CHID`, & telemetry `[📱 APK]` vs `[💻 TERMUX]`.

## 4. Catatan Pengembangan Selanjutnya
- Pantau giliran rotasi `last_sent_at` pada 100+ channel dan verifikasi hasil build APK & update OTA `v7.0.66` (migrasi data user & 255 channel pesan).