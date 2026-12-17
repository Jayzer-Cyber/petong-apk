# CHAT CONTEXT TERAKHIR (17-12-2026 15:56 WIB — v7.0.66)
- **Perbaikan Reset Data Saat Update (`updater.py` & `~/petong-apk/main.py`)**:
  1. `~/lisensi_admin/updater.py` (sinkron ke `~/post-dc/` & `~/nextupdate/`): Backup & restore otomatis `token.txt`, `tokens.txt`, `config.json`, lisensi, dan folder `pesan/` sebelum & sesudah ekstraksi ZIP.
  2. `~/petong-apk/main.py`: `_get_rd()` & `_sinkron_vault()` memigrasikan data APK lama ke `petong_data/`, menyalin template `01_The_Lost_Nemo` & `02_iHemo` ke dalam `petong_data/pesan/` (255 channel), serta menyinkronkan `token.txt` <-> `tokens.txt` dan `/sdcard/Download/.petong_vault`.
- **Status Git**: Perbaikan `main.py` sudah siap/didorong ke `origin main` untuk build APK terbaru.
