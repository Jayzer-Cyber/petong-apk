# CHAT CONTEXT TERAKHIR (17-12-2026 16:46 WIB — v7.0.70)
- **Perbaikan Terbaru (`v7.0.70`)**: Menambahkan `garis_bawah()` di `api_ekstra.py` untuk mengatasi `NameError` saat impor voucher CHID di APK.
- **3 Jalur Rilis Terstandarisasi**:
  1. **Termux (`Auto-Post-Chanel-DC`)**: `bash ~/post-dc/update_paket.sh` (ZIP bersih tanpa `backup/` & `ota_updates/` + `updater.py` auto-backup/restore).
  2. **OTA APK (`Petong-dc-releases`)**: Perintah cepat `ota` (`~/lisensi_admin/rilis_ota.py`) dengan validasi `py_compile`.
  3. **Build APK (`petong-apk`)**: `git push origin main` (membawa `_get_rd()` migrasi data, `ui_web.py` 255 channel, & `api_ekstra.py`).
