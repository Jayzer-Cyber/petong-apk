# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 18-12-2026 01:15 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif (Mode Owner Unlimited saat dijalankan lokal via `.py`).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru.
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `updater.py`, & kontrol admin.
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`) & generator link 1x pakai (`bsp.py`).

## 2. Daftar Modul & Fungsi Aktif (`~/post-dc`)
- `api_ekstra.py`: Script utama
- `bg_state.py`: pasang_smart_stdout, aktifkan_mode_ketik_langsung, pulihkan_mode_terminal, bersihkan_buffer_stdin, baca_tombol_nonblock, write, flush, isatty
- `buat_lisensi.py`: garis_atas, garis_tengah, garis_bawah, cetak_baris, load_db, sync_github_status, save_db, parse_durasi_sewa, buat_kode_token, format_sisa, pilih_user_paginasi, menu_admin_lisensi
- `catcher.py`: mulai_background_catcher, hentikan_background_catcher, menu_catcher
- `chid_ui.py`: Script utama
- `discord_api.py`: hapus_pesan_lama, cek_slowmode_channel, verifikasi_pesan_terkirim, cek_pesan_terakhir_sendiri, cek_waktu_mute_realtime
- `dup_cleaner.py`: bersihkan_duplikat_global, hapus_duplikat_kategori
- `engine_autopost.py`: is_auto_jitter_aktif, hitung_jitter_proporsional, dapatkan_username_token, is_auto_variasi_aktif, terapkan_variasi_otomatis, proses_spintax, cetak_ringkasan_kesehatan_token, simpan_jadwal_config, muat_konfigurasi, mulai_background_autopost, jalankan
- `lisensi.py`: kirim_heartbeat_sekali, mulai_heartbeat_background, dapatkan_device_id, ambil_waktu_online, tampilkan_layar_maintenance, cek_server_dan_exp, muat_atau_buat_exp_lokal, verifikasi_token_lisensi, format_sisa_sewa, ambil_exp_timestamp, ambil_info_sisa_sewa, cek_akses_lisensi, cek_status_lisensi_ui, aktivasi_token_ui
- `main.py`: Script utama
- `main_web.py`: Script utama
- `menu.py`: garis_atas, garis_tengah, garis_bawah, cetak_baris, terapkan_default_aman, pastikan_file, input_multibaris, menu_token, atur_jeda_kategori_atau_semua, atur_jeda_dalam_subkategori, menu_edit_format_variasi, menu_pesan, menu_backup_restore, tampilkan_menu_awal, menu_auto_fix_format, menu_human_break, parse_waktu_jeda, menu_kelola_jeda_file, menu_kelola_channel_id, menu_kelola_token_id
- `safety_guard.py`: get_session, bersihkan_memori_ringan, tandai_token_terkunci, is_token_terkunci, buat_headers_aman, is_token_cooldown, catat_respons_api, request_aman, simulasi_mengetik
- `sniper_core.py`: muat_watchlist, simpan_watchlist, salin_ke_clipboard, kirim_webhook_alert, muat_blacklist, tambah_blacklist, evaluasi_pesan_sniper, ambil_pesan_channel
- `sniper_radar.py`: mulai_background_sniper, hentikan_background_sniper, tampilkan_layar_radar
- `target_picker.py`: pilih_target_keranjang
- `ui_input.py`: reset_frame_input, input_menyatu
- `ui_pesan.py`: vw, pad, trunc, clean_name, load_cfg, count_chid, pastikan_struktur_pesan, get_server_list, get_kategori_list, salin_pesan_antar_server, tampilkan_menu_kelola_pesan
- `ui_web.py`: Script utama
- `updater.py`: baca_versi_lokal, parse_versi, unduh_dengan_progres, cek_dan_jalankan_update
- `utils.py`: bersihkan_layar, bersihkan_konten, hentikan_animasi_banner, tampilkan_banner, format_waktu, format_jam_menit_detik, cetak_daftar_status, cetak_kotak_target, jeda_antar_channel_animasi, tampilkan_antrean_dan_tunggu, tampilkan_progress_kirim, cetak_kotak_ringkasan_akhir
- `vend_finder.py`: bersihkan_layar, vw, pad, trunc, clean_name, bersihkan_teks_dc, load_cfg, load_tokens, get_headers, get_kategori_list, buat_min_snowflake, deteksi_guild_ids, stream_search_guild, ekstrak_world, format_harga_wl, ekstrak_harga_wl, format_waktu_relatif, bungkus_teks_kotak, salin_ke_clipboard, muat_riwayat_vf, simpan_riwayat_vf, umur_pesan_detik, analisis_jam_ramai, hitung_ringkasan_spread, pilih_mode_transaksi, pilih_target, inferensi_satuan_otomatis, menu_vend_finder
- `vend_sniper.py`: menu_vend_sniper

## 3. Data Pribadi yang Dijaga Otomatis Saat Switch Versi
- `token.txt`, `config.json`, `pesan/` (13 kategori), `data_user_lisensi.json`, `.lisensi.dat`, `.lisensi.json`, `.aktivasi.dat`, `PROJECT_CONTEXT.md`.

## 4. Perintah Harian Cepat
- Jalankan Aplikasi   : `cd ~/post-dc && python main.py`
- Catat Log Update    : `bash ~/post-dc/log_update.sh`
- Kelola Lisensi User : `python ~/post-dc/buat_lisensi.py`
- Sinkron Channel ID  : `python ~/chid/chid.py`
- Buat Link 1x Pakai  : `python ~/chid/bsp.py`
- Rilis ke GitHub     : `bash ~/post-dc/update_paket.sh`

## 5. Riwayat Log Update
- [18-12-2026 01:15 WIB] [OTA v7.1.16] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 01:06 WIB] [OTA v7.1.15] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 01:01 WIB] [OTA v7.1.14] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 00:56 WIB] [OTA v7.1.13] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 00:50 WIB] [OTA v7.1.12] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 00:41 WIB] [OTA v7.1.11] Pembaruan modul & peningkatan stabilitas APK
- [18-12-2026 00:31 WIB] [OTA v7.1.10] Sinkron hasil voucher CHID ke subfolder pesan/ agar terbaca di tab Pesan & Auto
- [18-12-2026 00:23 WIB] [OTA v7.1.09] update koneksi sudah tidak terputus
- [18-12-2026 00:18 WIB] [OTA v7.1.08] Rollback stabil ke basis v7.0.76 untuk OTA & impor voucher CHID
- [18-12-2026 00:07 WIB] [OTA v7.1.07] Anti Errno 13 Permission denied saat eksekusi voucher CHID
- [18-12-2026 00:01 WIB] [OTA v7.1.06] Tambah fungsi publik ambil_html_ui & perbaiki pemuatan OTA serta impor voucher CHID
- [17-12-2026 23:46 WIB] [OTA v7.1.05] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 23:16 WIB] [OTA v7.1.04] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 23:00 WIB] [OTA v7.1.03] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 22:53 WIB] [OTA v7.1.02] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 22:42 WIB] [OTA v7.1.01] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 22:33 WIB] [OTA v7.0.100] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 22:26 WIB] [OTA v7.0.99] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 22:13 WIB] [OTA v7.0.98] Auto-reload JS OTA, sinkronisasi otomatis config.json ke pesan/, dan penggantian shutil.copytree dengan _salin_dir_tanpa_stat
- [17-12-2026 22:07 WIB] [OTA v7.0.97] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:58 WIB] [OTA v7.0.96] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:49 WIB] [OTA v7.0.95] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:46 WIB] [OTA v7.0.94] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:35 WIB] [OTA v7.0.93] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:27 WIB] [OTA v7.0.92] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:14 WIB] [OTA v7.0.91] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 21:06 WIB] [OTA v7.0.90] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 20:56 WIB] [OTA v7.0.89] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 20:45 WIB] [OTA v7.0.88] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 20:28 WIB] [OTA v7.0.87] Unduh ulang modul lengkap v7.0.87 setelah koneksi terputus
- [17-12-2026 20:07 WIB] [OTA v7.0.86] Pulihkan helper garis_bawah/atas/tengah di api_ekstra.py & bsp_apk.py anti NameError
- [17-12-2026 20:00 WIB] [OTA v7.0.85] Sinkronisasi otomatis CHID bersih (split key) dari config.json ke folder pesan/
- [17-12-2026 19:23 WIB] [OTA v7.0.84] Bersihkan baris JS statCh agar tidak SyntaxError saat loading
- [17-12-2026 19:14 WIB] [OTA v7.0.83] Perbaiki sintaks JS loading 0
- [17-12-2026 19:12 WIB] [OTA v7.0.82] Sinkronisasi indikator Ch Siap di tab Auto (32) dengan tab Pesan
- [17-12-2026 19:05 WIB] [OTA v7.0.81] Salin hasil impor voucher CHID langsung ke folder pesan/ agar terbaca di UI APK
- [17-12-2026 18:57 WIB] [OTA v7.0.80] Sinkronisasi patch ui_web.py & api_ekstra.py anti Errno 13 ke rilis OTA
- [17-12-2026 18:53 WIB] [OTA v7.0.79] Timpa langsung referensi proses_api_submenu di __main__ APK saat OTA load
- [17-12-2026 18:38 WIB] [OTA v7.0.78] Paksa reload api_ekstra dari ota_updates + global safe copytree via ui_web.py
- [17-12-2026 18:31 WIB] [OTA v7.0.77] Perbaikan penyalinan sandbox voucher CHID (v7.0.77)
- [17-12-2026 18:29 WIB] [OTA v7.0.75] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 18:10 WIB] [OTA v7.0.74] Pembaruan modul & peningkatan stabilitas APK
- [17-12-2026 17:52 WIB] [OTA v7.0.76] Perbaikan penyalinan hasil sandbox voucher CHID (anti Errno 13 Permission denied)
- [17-12-2026 17:17 WIB] [OTA v7.0.73] Perbaikan path direktori kerja impor voucher CHID saat dimuat dari ota_updates
- [17-12-2026 17:12 WIB] [OTA v7.0.72] Perbaikan namespace exec voucher CHID (garis_bawah/atas/tengah) di APK
- [17-12-2026 17:00 WIB] [OTA v7.0.71] Pulihkan api_ekstra.py lengkap untuk Web UI/APK + helper garis_bawah
- [17-12-2026 16:00 WIB] [RILIS v7.0.66] Pembaruan tampilan kategori dan stabilitas
- [17-12-2026 16:46 WIB] [RILIS v7.0.70] Menambahkan helper `garis_bawah()` di `api_ekstra.py` untuk memperbaiki error `NameError: name 'garis_bawah' is not defined` saat proses impor voucher CHID di APK/Web UI, serta menyinkronkan ke `~/nextupdate/`, `~/petong-apk/`, dan OTA `Petong-dc-releases`.
- [17-12-2026 16:37 WIB] [RILIS v7.0.69] Memisahkan penuh jalur rilis OTA APK (`ota` -> `~/lisensi_admin/rilis_ota.py` -> `Petong-dc-releases`), membersihkan `update_paket.sh` dari folder `backup/` & `ota_updates/`, serta menanamkan `_ota_repair_storage()` di `ui_web.py` untuk memulihkan otomatis 255 struktur file channel (`01_The_Lost_Nemo` & `02_iHemo`) langsung dari induk `ota_updates` ke `petong_data/pesan/`.

## 6. Catatan Teknis & Standar Wajib (Anti-Regresi)
- **Namespace Eksekusi Voucher CHID (`api_ekstra.py`)**: Skrip voucher Gist (`isi_py`) dijalankan via `exec(isi_py, _vcr_ns, _vcr_ns)` dalam namespace terisolasi. Wajib selalu menyertakan helper UI (`garis_atas`, `garis_tengah`, `garis_bawah`, `cetak_baris`) di dalam `_vcr_ns` dan `builtins` agar tidak memicu `NameError` saat impor voucher di APK/Web UI.
- **Integritas `api_ekstra.py` Web UI vs CLI**: Jangan menimpa `~/petong-apk/api_ekstra.py` dengan versi CLI lama karena `main.py` APK/Web UI membutuhkan fungsi `proses_api_submenu` dan `proses_api_ekstra_v2`.
- **Struktur Penyimpanan APK (`petong_data/pesan/`)**: Endpoint `/api/status_semua_pesan` memindai khusus subfolder `pesan/` di dalam direktori kerja (`rd/pesan`), sementara modul OTA berada di `rd/ota_updates/`.
- **Deteksi Path Kerja di Modul OTA (`_ambil_dir_kerja`)**: Modul di dalam `petong_data/ota_updates/` wajib memanggil `main._get_rd()` atau naik ke folder induk (`os.path.dirname`) jika `basename == 'ota_updates'`, serta mengecualikan `ota_updates` dan `vcr_sandbox*` saat `shutil.copytree` agar tidak terjadi penyalinan rekursif (`Errno 13 Permission denied`).
- **Sinkronisasi Folder Rilis OTA (`~/post-dc` vs `~/petong-apk`)**: `~/lisensi_admin/rilis_ota.py` mengunggah file dari `~/post-dc/`. Wajib selalu menyalin perubahan `ui_web.py` dan `api_ekstra.py` dari `~/petong-apk/` ke `~/post-dc/` dan `~/nextupdate/` sebelum rilis OTA.
- **Hot-Reload Hook di `ui_web.py`**: Jangan menghapus blok `_copytree_android_safe` dan penimpaan `setattr(_m_obj, "proses_api_submenu", ...)` di bagian atas `ui_web.py`, karena `main.py` bawaan APK memuat `api_ekstra.py` lama sebelum folder `ota_updates/` aktif.
- **Target Penyalinan Hasil Impor CHID (`api_ekstra.py`)**: Hasil eksekusi sandbox voucher wajib disalin dengan menyertakan nama folder server (`os.path.join(rd_asli, "pesan", it)`) ke dalam subfolder `pesan/` karena endpoint `/api/status_semua_pesan` membaca status ChID khusus dari `rd_asli/pesan/`.
- **Auto-Reload Update OTA (`ui_web.py`)**: Saat proses `/api/ota_update` selesai mengunduh modul, server lokal Python melakukan restart diri sehingga memutus koneksi HTTP WebView. Blok `catch(e)` di JS update wajib tetap menampilkan status sukses dan memanggil `location.reload(true)` (jangan diubah menjadi pesan error koneksi terputus).
- **Injeksi Langsung Helper UI ke String Voucher (`api_ekstra.py`)**: Sebelum menjalankan `exec(isi_py, _vcr_ns, _vcr_ns)`, wajib menyisipkan definisi `garis_atas`, `garis_tengah`, `garis_bawah`, dan `cetak_baris` langsung di bagian atas `isi_py` serta menyuntikkannya ke `builtins`, `sys.modules["__main__"]`, dan `sys.modules["utils"]`.
- **Larangan `shutil.copytree` di Android (`api_ekstra.py`)**: Jangan pernah memakai `shutil.copytree` saat menyalin hasil sandbox voucher karena memicu `copystat` (`[Errno 13] Permission denied` di Android). Wajib menggunakan `_salin_dir_tanpa_stat` dan menyalin ke `os.path.join(rd_asli, "pesan", it)`.
- **Jangan Menimpa `ui_web.py` Tanpa Mempertahankan `_sync_chid_cfg_ke_pesan` & Auto-Reload JS**: Setiap kali menarik versi lama `ui_web.py`, wajib tetap menyertakan pemanggilan `_sync_chid_cfg_ke_pesan` setelah `_ota_repair_storage()` serta blok `catch(e)` auto-reload `location.reload()` pada tombol update OTA.
- **Fungsi Publik Wajib di `ui_web.py` (`ambil_html_ui`)**: `main.py` bawaan APK memanggil `getattr(ui_web, [k for k in dir(ui_web) if not k.startswith("_")][0])`. Wajib selalu mempertahankan `def ambil_html_ui(*args, **kwargs): return _HTML_APP` di akhir `ui_web.py` agar reload OTA tidak terkena `IndexError` dan kembali ke versi bawaan APK.
- **Isolasi Perbaikan Voucher CHID (`api_ekstra.py` vs `ui_web.py`)**: Jangan pernah mengubah `ui_web.py` jika hanya memperbaiki logika impor voucher CHID, agar mekanisme auto-reload OTA tidak terganggu dan memicu error koneksi terputus.
- **Monkey-Patch Global `shutil` di Bagian Atas `api_ekstra.py`**: Wajib mempertahankan `_android_safe_copytree` dan penimpaan `shutil.copystat = lambda *a, **k: None` di baris paling atas `api_ekstra.py` agar penyalinan awal ke `vcr_sandbox_*` maupun eksekusi skrip voucher Gist tidak pernah memicu `[Errno 13] Permission denied` di Android.
- **Sinkronisasi Ganda Hasil Voucher (`rd_asli` & `rd_asli/pesan/`)**: Setelah voucher CHID selesai dijalankan, wajib menyalin seluruh folder `01_*` dan `02_*` dari `sbx` ke `os.path.join(rd_asli, "pesan", folder_server)`, menghapus awalan `"pesan/"` pada key `file` di `config.json`, serta menulis `config.json` ke `rd_asli/config.json` dan `rd_asli/pesan/config.json` agar indikator tab **Auto** dan tab **Pesan** langsung sinkron.
- **Isolasi JS OTA saat Menambal Voucher CHID**: Jangan mengubah bagian HTML/JS auto-reload OTA di `ui_web.py` saat memperbaiki logika impor voucher di `api_ekstra.py`, agar proses update OTA tetap mulus tanpa putus koneksi.
- **Monkey-Patch Global `shutil` di Baris Paling Atas `api_ekstra.py`**: Wajib mempertahankan `_android_safe_copytree` dan `shutil.copystat = lambda *a, **k: None` di awal `api_ekstra.py` agar penyalinan sandbox `vcr_sandbox_*` dan eksekusi voucher Gist bebas dari `[Errno 13] Permission denied` di Android.
- **Urutan Eksekusi `_sync_chid_ke_txt_pesan()` di `ui_web.py`**: Wajib memanggil `_sync_chid_ke_txt_pesan()` di **baris paling bawah `ui_web.py`** (setelah `_ota_repair_storage()`) agar file `.txt` mendapat `CHANNEL_ID=<cid>` dari semua lokasi `config.json` sekaligus menghapus file & folder duplikat kosong bawaan APK (`No ChID: 0`).
