# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 13-12-2026 19:45 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif Termux (v7.0.49, Mode Owner Unlimited).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru (sinkron v7.0.49).
- `~/petong-apk/`      : Repositori proyek APK Android (Buildozer + Web UI Modern v7.0.49 + Foreground Service).
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Ringkasan Perbaikan Terbaru (12–13 Desember 2026)
- **Upload Media Lokal & Auto-Hapus Cache HP User (`buat_lisensi.py`, `main.py`, `ui_web.py` — commit `f16f3de`)**:
  - Perbaikan endpoint upload media GitHub & pemilih file internal (`_pilih_file_internal()`) di Menu `[11]` admin, disertai auto-hapus media versi lama di GitHub dan file cache lama (`tema_video_cache.*`, `tema_bgm_cache.*`) di perangkat user.
  - Dukungan tampilan `<img>` dan `<video>` bersuara pada `applyVideoTema()` dengan auto-pause BGM saat suara video aktif.
- **Tombol Mulai Auto-Post 1x Klik (`engine_autopost.py`, `api_ekstra.py`, `main.py`, `ui_web.py` — commit `c476ea1`, `5da2da5`, `e9b4203`)**:
  - Memperbaiki pembacaan `tokens.txt` / `token.txt`, path direktori pesan langsung (`01_...` / `02_...`), pembersihan baris metadata header (`CHANNEL_ID=`, `JEDA=`, `TOKEN=`), serta menambahkan `import sys` di `/api/toggle_autopost`.
  - Menyelaraskan status tombol UI dan `/api/toggle_autopost` langsung ke `BG_STATE["aktif"]` di memori agar proses langsung berjalan pada **1x klik** tanpa bentrok dengan sisa status di `config.json`.
- **Live Log Real-Time, Hitung Mundur Jeda & Auto-Scroll (`engine_autopost.py`, `main.py`, `ui_web.py` — commit `b0163a1`)**:
  - Menampilkan progres pengiriman dan hitung mundur jeda per detik (`BG_STATE["jeda_selesai"]` & `jeda_label`) di kotak terminal `#logBox`.
  - Auto-scroll pintar: gulir otomatis ke baris channel yang sedang mengirim (`🚀 Mengirim...`) saat proses kirim aktif, dan otomatis gulir ke paling bawah saat menunggu jeda.
- **Profil Setingan Default Aman & Konfirmasi Modern (`api_ekstra.py`, `menu.py`, `ui_web.py` — commit `34a0a24`, `4b0e41e`)**:
  - Memperbarui tombol **Reset ke Setingan Default Aman** untuk keamanan 1 akun tunggal: `waktu_jeda` 45 detik, jeda ekstra server Nemo (`01_`) sebesar `4500` detik (+75 menit, total ~90 menit setara iHemo 2 jam), `human_break` setiap 8–12 pesan selama 3–5 menit, serta mengaktifkan `auto_jitter`, `auto_variasi_pesan`, `smart_clean`, dan `auto_fix_format`.
  - Memasang pop-up konfirmasi modern (`tanyaPopupModern` / `tampilPopupModern`) pada tombol **Mulai/Hentikan Auto-Post**, **Reset Jadwal**, **Reset Default Aman**, **Hapus ChID**, dan **Salin Antar-Server**.
- **Fix Vend Finder, Filter Dropdown Token & Panduan Webhook (`api_ekstra.py`, `ui_web.py`, `PANDUAN_PENGGUNA_PETONG_DC.txt` — commit `094cd18`)**:
  - Mengganti impor usang `from main import _ambil_dir_kerja` agar fitur **Vend Finder** berjalan normal.
  - Menyembunyikan token yang sedang dipakai secara otomatis di dropdown **Auto-Post** dan **Vend Sniper** dua arah, serta menampilkan keterangan `[-] Tidak ada token tersedia (Semua token terpakai)` saat semua token dipakai Auto-Post.
  - Menambahkan panduan langkah demi langkah cara mendapatkan **URL Webhook Discord** ke `PANDUAN_PENGGUNA_PETONG_DC.txt`.
- **Splash Loading 0%–100% & Proteksi Kompilasi Cython ARM64 `.so` (`ui_web.py`, `compile_so.py`, `buildozer.spec`, `.github/workflows/build_apk.yml` — commit `7b6d777`, `4ccd0d9`)**:
  - Menambahkan layar *splash loading* awal dengan progress bar `0%–100%` dan keterangan status jika koneksi tertahan sehingga tidak lagi memunculkan layar aktivasi `undefined`.
  - Mengaktifkan kompilasi otomatis **Cython ARM64 (`.so`)** di GitHub Actions (`compile_so.py`) yang mengunci 18 modul `.py` inti menjadi pustaka biner `.so` dan menghapus kode sumber `.py` aslinya dari arsip `.apk`.
