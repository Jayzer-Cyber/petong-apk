
## Update Log (13 Desember 2026) — Build APK Sukses & Peningkatan UI/CHID Modern
- **Buildozer & CI/CD**: Mengunci `build-tools;34.0.0` (`patch_buildozer.py`), mengaktifkan `android.accept_sdk_license = True`, menambahkan `libltdl-dev`, dan mengunci `hostpython3==3.11.6` + `python3==3.11.6` untuk kompatibilitas Kivy 2.3.0.
- **Sintaks Python 3.11**: Membersihkan seluruh nested f-string & backslash pada `vend_finder.py` hingga kompilasi APK berhasil (`20.9 MB`).
- **Android WebView (`main.py`)**: Menggunakan `addContentView` overlay + `Clock.schedule_once` serta memisahkan deteksi `TERMUX_VERSION` dari mode APK Android.
- **UI Modern (`ui_web.py`)**: Sinkronisasi lencana `bdRun` (ON/OFF), kartu input `＋ Tambah Token` modern, override global `window.alert` & konfirmasi ke Popup Modal Modern, indikator kelengkapan ChID per Kategori & Sub-Kategori, serta label `Salin & Duplikasi Isi Pesan`.
- **Backend & Tools (`api_ekstra.py`, `bsp.py`, `chid.py`)**: Endpoint `/api/hapus_chid_duplikat` pada `cfg["channels"]`, input Device ID manual di `bsp.py`, serta peningkatan pencocokan nama channel & sinonim `dailyquest` di `chid.py`.
