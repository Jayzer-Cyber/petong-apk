# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 14-12-2026 22:15 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif Termux (v7.0.51, Mode Owner Unlimited).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru.
- `~/petong-apk/`      : Repositori proyek APK Android (Buildozer + Web UI Modern + Foreground Service, repo `Jayzer-Cyber/petong-apk`).
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).
- `$PREFIX/bin/web`    : Shortcut perintah Termux (`web`) untuk menjalankan Web UI lokal port `18999`, membuka Chrome otomatis, dan memulihkan `stty sane` saat keluar.

## 2. Ringkasan Perbaikan Terbaru (14-12-2026)
- **Fix Impor Voucher CHID Anti-Errno 13 (`~/petong-apk/api_ekstra.py`)**:
  - Memindahkan sandbox impor voucher dari `tempfile.gettempdir()` (`cache/`) ke direktori kerja internal aplikasi (`petong_data/.vcr_sandbox_<timestamp>`) dengan nama folder unik setiap eksekusi.
  - Mengganti `shutil.copy2` menjadi `shutil.copyfile` dan izin `0o777` agar tidak menyalin atribut *read-only* dari aset APK Android (commit `8c6c91e`).
- **Perbaikan Tombol & Popup Modern WebView (`~/petong-apk/ui_web.py`)**:
  - Mengganti seluruh `window.confirm()` dan `window.alert()` bawaan browser (yang terblokir diam-diam di WebView Android) menjadi `tanyaPopupModern()` dan `tampilPopupModern()` di seluruh menu (termasuk tombol Hapus Token, Terapkan Pemetaan, Set Massal, Simpan Pesan, Sniper, Guard, Backup, & Lisensi).
  - Menambahkan pemanggilan otomatis `isiDropdownTokenAktif()` setiap kali token ditambah, dihapus, atau dicek 401 agar pilihan `[#01] (@username)` langsung terbarui tanpa pindah menu.
- **Upgrade Live Log, Progress Shimmer & Countdown Real-Time (`~/petong-apk/ui_web.py` & `main.py`)**:
  - Menambahkan animasi progress bar *shimmer* 0%–100% pada panel `#logBox`, mempercepat polling sinkronisasi dari `3000ms` ke `800ms`, serta mengaktifkan hitung mundur per 1 detik untuk setiap channel.
  - Menyinkronkan pengurutan target `Berikutnya:` di `main.py` dengan urutan eksekusi asli `engine_autopost.py`.
- **Pengamanan Anti-Spam HTTP 429 & Rotasi Adil Round-Robin (`~/petong-apk/engine_autopost.py` & `main.py`)**:
  - Menerapkan logika 1x kena limit jangka panjang (`HTTP 429` dengan `retry_after > 300` detik) langsung menjeda seluruh sisa channel pada server dan token yang sama tanpa mengirim ulang ke channel lain (commit `98c7c04`).
  - Menambahkan penyimpanan status terakhir (`last_st`) & waktu sukses terakhir (`last_ok_ts`) ke `config.json`, serta mengubah prioritas antrean agar channel yang tertahan `limit`/`gagal` dan paling lama belum teriklan selalu mendapat giliran pertama pada siklus berikutnya secara Round-Robin adil (commit `b004b1f`).

## 3. Catatan Pengembangan Selanjutnya
- Mengunduh & menginstal APK hasil build terbaru (`b004b1f`) dari GitHub Actions untuk menguji seluruh pembaruan di perangkat Android, serta menyinkronkan kode `~/petong-apk/` ke `~/post-dc/` dan `~/nextupdate/` jika diperlukan.
