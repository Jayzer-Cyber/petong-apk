# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 14-12-2026 02:24 WIB

## 1. Struktur Direktori & Repositori Utama
- `~/post-dc/`                          : Direktori aplikasi aktif Termux (v7.0.50, Mode Owner Unlimited).
- `~/nextupdate/`                      : Cadangan kode sumber `.py` versi pengembangan terbaru.
- `~/petong-apk/`                      : Repositori kode sumber APK Android (`Jayzer-Cyber/petong-apk`, Private).
- `Jayzer-Cyber/Petong-dc-releases`    : Repositori publik khusus unduhan APK (Releases) & manifes pembaruan OTA (`ota_version.json`).
- `~/switch/switch.py`                 : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`                   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`                            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Ringkasan Pembaruan Terbaru (14-12-2026)
- **Sistem OTA Hot-Reload dengan Pop-up Konfirmasi (`main.py`, `ui_web.py`, `ota_version.json`)**:
  - Menambahkan endpoint `/api/ota_cek`, `/api/ota_install`, dan `/api/keluar` di `main.py` yang membaca `ota_version.json` dari repositori publik `Jayzer-Cyber/Petong-dc-releases`.
  - Menampilkan dialog pop-up konfirmasi wajib saat versi baru terdeteksi dengan tombol **🔄 Update Sekarang** (validasi sintaks Python via `compile()` + *hot-reload* modul ke folder `ota_updates/`) dan **🚪 Keluar Aplikasi**.
- **Otomatisasi Rilis APK & File OTA (`.github/workflows/build_apk.yml`)**:
  - Menghubungkan workflow GitHub Actions di `petong-apk` menggunakan `GH_PAT` agar otomatis mengunggah file `.apk` ke halaman **Releases** dan menyinkronkan file OTA ke `Jayzer-Cyber/Petong-dc-releases`.
- **Penyempurnaan Tampilan Web UI & APK (`ui_web.py`)**:
  - Memperbaiki lapisan gradasi background tema musiman (`body.theme-natal::before`) agar menyambung penuh dari atas hingga bawah di seluruh tab (termasuk tab Donasi dan saat *scroll*).
  - Menambahkan atribut `controls` pada pemutar video tema (`#vidTema`) agar tombol *play/pause*, *seekbar*, dan *volume* muncul normal, serta menengahkan posisi kotak video secara simetris di tab Auto.
  - Mengunci scrollbar pada tab pendek (**Auto**, **Pesan**, **Sniper**, **Alat**, **Donasi**) sambil mempertahankan fitur tarik-layar untuk refresh (*pull-to-refresh*) dan *scroll* normal pada tab **Guard** serta sub-menu panjang.
- **Live Log Real-Time (`#logBox`)**:
  - Sudah terintegrasi penuh menampilkan status token, hitung mundur jeda per channel, status *Slowmode/Limit*, dan progres pengiriman secara *real-time*.
