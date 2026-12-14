# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 14-12-2026 12:31 WIB
Versi Aktif Terbaru: **v7.0.51** (APK & OTA)

## 1. Struktur Direktori & Repositori Utama
- `~/post-dc/`                          : Direktori aplikasi aktif Termux (Mode Owner Unlimited).
- `~/nextupdate/`                      : Cadangan kode sumber `.py` versi pengembangan terbaru.
- `~/petong-apk/`                      : Repositori kode sumber APK Android (`Jayzer-Cyber/petong-apk`, Private).
- `Jayzer-Cyber/Petong-dc-releases`    : Repositori publik khusus unduhan APK (Releases) & manifes pembaruan OTA (`ota_version.json`).
- `~/switch/switch.py`                 : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`                   : Penyimpanan token GitHub, modul `lisensi.py`, `buat_lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`                            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Ringkasan Pembaruan Terbaru (14-12-2026 — v7.0.51)
- **Pemetaan Token Lengkap & Ikon Kategori/Sub-Kategori (`api_ekstra.py`, `ui_web.py`)**:
  - Memperbarui `/api/daftar_pemetaan` dan `/api/petakan_terpilih` agar memindai seluruh file `.txt` di folder server (`01_The_Lost_Nemo` & `02_iHemo`), sehingga daftar **Pemetaan Token Selektif** langsung terisi lengkap meskipun `Channel ID` belum diisi.
  - Menambahkan pemetaan ikon emoji otomatis di fungsi `bersihNama()` pada `ui_web.py` untuk seluruh **Kategori** (`📢 Advertising`, `💎 High-Class`, `🏰 Guilds`, `🌱 Farming`, dll.) maupun **Sub-Kategori** (`👑 VIP`, `⛏️ BFG`, `🌱 SSP`, `📦 RSP`, `🪽 Wings`, `🐾 Pets`, dll.).
- **Proteksi Bentrok Token Dua Arah (`api_ekstra.py`, `ui_web.py`)**:
  - Menyelaraskan penguncian token bolak-balik antara **Auto-Post** dan **Vend Sniper** agar 1 token tidak berjalan bersamaan di kedua fitur, namun tetap bebas dipakai mengedit pesan & memetakan banyak channel pada Auto-Post.
- **Sistem OTA Hot-Reload & Sinkronisasi Versi Otomatis (`main.py`, `ui_web.py`, `ota_version.json`)**:
  - Teks versi di layar *loading* dan *header* aplikasi otomatis mengikuti `_get_ota_local_ver()` sehingga selalu sinkron setiap kali ada pembaruan OTA.
  - Dialog pop-up konfirmasi wajib (**🔄 Update Sekarang** / **🚪 Keluar Aplikasi**) saat versi baru terdeteksi di `Jayzer-Cyber/Petong-dc-releases`.
- **Penyempurnaan UI & Stabilitas Android (`main.py`, `ui_web.py`, `.github/workflows/build_apk.yml`)**:
  - Menambahkan `_safe_copy_tree()` untuk menyalin template pesan dengan sanitasi nama file emoji agar bebas `Errno 13 Permission denied` di Android, serta merapikan log crash ke `/sdcard/Download/PetongDC_Logs/`.
  - Memperbaiki warna indikator progres pengiriman (**Hijau** = Sukses/Terkirim, **Kuning** = Jeda/Proses, **Merah** = Gagal/Limit), posisi video simetris lengkap dengan `controls`, background tema penuh layar, serta penguncian scroll khusus tab pendek dengan *pull-to-refresh* aktif.
