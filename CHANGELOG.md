# 📋 UPDATE LOG PROYEK PETONG DC APK (v7.0.46)
**Tanggal:** 2 Desember 2026  
**Direktori Proyek:** `~/petong_apk/` (Tersinkronisasi dengan `~/post-dc/`)

## 1. Keamanan & Generator Voucher Channel ID (`~/chid/bsp.py` & `api_ekstra.py`)
- **Smart Burn-After-Use:** Memperbaiki mekanisme penghangusan Secret Gist dan file lokal agar hanya hangus jika proses pengambilan Channel ID sukses tanpa error, serta mendukung multi-server (Server 1 + Server 2) sekaligus.
- **Sinkronisasi `config.json` & Folder:** Memperbaiki fungsi impor voucher di `api_ekstra.py` agar seluruh folder hasil scraping dan pemetaan `channels` tersalin sempurna ke `~/post-dc/config.json`.
- **Penyelerasan Pembacaan di `main.py`:** Memperbarui `_ambil_status_web()`, `/api/baca_pesan`, dan `/api/status_semua_pesan` agar membaca pemetaan Channel ID dari `config.json` maupun file `.txt`.

## 2. Perombakan Tampilan Web/APK Persis Termux CLI (`ui_web.py`)
- **Panel Kontrol 15 Menu Utama ([1]–[15]) + Sub-Menu:** Mengubah tata letak menjadi alur Menu Utama 15 Opsi yang membuka halaman sub-menu khusus dengan tombol `[0] 🔙 Kembali ke Menu Utama` di bagian paling bawah setiap halaman.
- **Penanda Status Channel yang Jelas:** Mengganti label lama menjadi `🟢 Siap Post`, `🟡 Pesan Kosong`, dan `🔴 Belum Ada ChID` dalam satu baris ringkasan di bagian atas menu kelola pesan.
- **Dropdown 3 Tingkat Berjenjang (`Server ➔ Kategori ➔ Sub-Kategori`):** Memecah daftar 286+ file menjadi pilihan bertingkat (`The Lost Nemo` / `iHemo's Legacy` ➔ Kategori ➔ Sub-Kategori).
- **Tombol Saklar Dinamis (`🟢 ON` / `🔴 OFF`):** Memperbarui indikator status tombol untuk Auto-Post, Saklar Server Permanen (Nemo/iHemo), dan Live Radar Vend Sniper agar warna dan teks langsung berubah saat ditekan.

## 3. Manajemen Token & Proteksi Bentrok Bolak-Balik (`api_ekstra.py` & `ui_web.py`)
- **Perbaikan Error Rekursi & SSL:** Menghapus panggilan rekursif tak terbatas (`maximum recursion depth exceeded`) di `api_ekstra.py` serta menambahkan SSL context dan User-Agent khusus agar pengecekan token Discord berjalan lancar.
- **Daftar Token Aktif + Tombol Hapus per Baris:** Menampilkan daftar `[#01] MTMxMzk4...GdLU ✔ AKTIF (@username)` lengkap dengan tombol `🗑️` untuk menghapus token tertentu serta fungsi `🩺 Cek & Hapus 401`.
- **Pemetaan Token Selektif 3 Tingkat:** Menyediakan filter Server ➔ Kategori (`🌐 Semua Kategori` menampilkan daftar folder kategori; kategori tertentu menampilkan sub-channel) beserta tombol `☑️ Centang / Batal Semua Sub-Channel`.
- **Dropdown Pemilih Token Aktif & Kunci Bentrok Bolak-Balik:** Mengganti input nomor token manual dengan dropdown otomatis berisi token berstatus AKTIF, serta menerapkan validasi dua arah (token yang dipakai Auto-Post tidak bisa dipilih di Vend Sniper, dan begitu pula sebaliknya).

## 4. Integrasi Lengkap 43 Endpoint API & Modul `~/post-dc/`
- Menghubungkan seluruh fitur dari `menu.py`, `ui_pesan.py`, `vend_finder.py`, `vend_sniper.py`, `sniper_radar.py`, `catcher.py`, dan `dup_cleaner.py` (Fast Search Vend Finder, Live Radar Log, Watchlist/Blacklist, Salin Antar-Server 2 Mode, Bersihkan Duplikat, DM Catcher & Webhook, Auto-Reply DM, Remote Control DM, serta Backup/Restore ZIP).
