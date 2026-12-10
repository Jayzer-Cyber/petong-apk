# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 10-12-2026 20:03 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif Termux (v7.0.49, Mode Owner Unlimited).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru (sinkron v7.0.49).
- `~/petong-apk/`      : Repositori proyek APK Android (Buildozer + Web UI Modern v7.0.49 + Foreground Service).
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Ringkasan Perbaikan Terbaru (v7.0.48 - v7.0.49)
- **Lisensi & Mode Promo (`lisensi.py`)**: Dekode otomatis Base64 dari GitHub API `lisensi_status.json`, mencegah pemblokiran sisa sewa lama saat `FREE_PROMO` aktif, serta penambahan `cek_status_lisensi_ui()` dan `aktivasi_token_ui()` untuk APK.
- **Pemetaan Token Murni (`menu.py`)**: Input 1 token (misal `2`) langsung mengganti murni `token_ke` tanpa membuat file duplikat `_tkX.txt`; input >1 token (`1,2`) tetap menjalankan rotasi multi-token. Pembersihan otomatis `token_ke` saat hapus token.
- **Filter Server & Slowmode Real-Time (`main.py`, `discord_api.py`)**: Penghormatan saklar permanen `server_aktif_nemo` & `server_aktif_ihemo` saat muat konfigurasi, penyeragaman `BASE_API` (`/api/v9`) agar pembacaan `rate_limit_per_user` & verifikasi pesan 100% akurat, serta penyimpanan stempel waktu jeda di `config.json` (anti-reset saat restart).
- **Vend Finder (`vend_finder.py`)**: Menu pilih target server (`The Lost Nemo`, `iHemo's Legacy`, `Keduanya`) sebelum pencarian agar tidak terhambat guild yang tidak diikuti.
- **Proyek APK (`~/petong-apk`)**: Perbaikan indentasi `ServicePetongservice` (*Foreground Service* + *WakeLock*), helper `_get_rd()` untuk data mandiri Android, tampilan Web UI Modern Grid 2 Kolom + Floating Glass Dock, handler tombol Back HP (1x kembali ke menu utama, 2x keluar), serta pembaruan `PANDUAN_PENGGUNA_PETONG_DC.txt` (termasuk cara ambil Token Discord & Channel ID).

## 3. Catatan Pengembangan Selanjutnya (APK Live Log)
- Menghubungkan progres pengiriman & hitung mundur jeda dari `engine_autopost.py` (`BG_STATE["channel_configs"]`) agar tampil *real-time* di kotak terminal `#logBox` pada menu `[1] PANEL PROSES AUTO-POST` di APK.
