# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 18-12-2026 21:13 WIB

## 1. Struktur Direktori Utama
- `~/post-dc/`          : Direktori aplikasi aktif (Mode Owner Unlimited saat dijalankan lokal via `.py`).
- `~/nextupdate/`      : Cadangan kode sumber `.py` versi pengembangan terbaru.
- `~/switch/switch.py` : Alat pengelola versi bolak-balik (`~/post-dc` <==> `~/nextupdate`).
- `~/lisensi_admin/`   : Penyimpanan token GitHub, modul `lisensi.py`, `updater.py`, & rilis OTA (`ota` / `rilis_ota.py`).
- `~/chid/`            : Alat sinkronisasi Channel ID (`chid.py`), generator voucher CLI (`bsp.py`), & generator voucher APK (`bsp_apk.py`).
- `~/petong-apk/`      : Repositori build APK Android (basis stabil `d97a7a3` + hot-reload OTA).

## 2. Daftar Modul & Fungsi Aktif (`~/post-dc`)
- `api_ekstra.py`: garis_atas, garis_tengah, garis_bawah, cetak_baris, proses_api_submenu, proses_api_ekstra_v2, old_urlopen, read
- `bg_state.py`: pasang_smart_stdout, aktifkan_mode_ketik_langsung, pulihkan_mode_terminal, bersihkan_buffer_stdin, baca_tombol_nonblock, write, flush, isatty
- `buat_lisensi.py`: garis_atas, garis_tengah, garis_bawah, cetak_baris, load_db, sync_github_status, save_db, parse_durasi_sewa, buat_kode_token, format_sisa, pilih_user_paginasi, menu_admin_lisensi
- `catcher.py`: mulai_background_catcher, hentikan_background_catcher, menu_catcher
- `chid_ui.py`: Script utama
- `discord_api.py`: hapus_pesan_lama, cek_slowmode_channel, verifikasi_pesan_terkirim, cek_pesan_terakhir_sendiri, cek_waktu_mute_realtime
- `dup_cleaner.py`: bersihkan_duplikat_global, hapus_duplikat_kategori
- `engine_autopost.py`: is_auto_jitter_aktif, hitung_jitter_proporsional, dapatkan_username_token, is_auto_variasi_aktif, terapkan_variasi_otomatis, proses_spintax, cetak_ringkasan_kesehatan_token, simpan_jadwal_config, muat_konfigurasi, mulai_background_autopost, jalankan
- `lisensi.py`: kirim_heartbeat_sekali, mulai_heartbeat_background, dapatkan_device_id, ambil_waktu_online, tampilkan_layar_maintenance, cek_server_dan_exp, muat_atau_buat_exp_lokal, verifikasi_token_lisensi, format_sisa_sewa, ambil_exp_timestamp, ambil_info_sisa_sewa, cek_akses_lisensi, cek_status_lisensi_ui, aktivasi_token_ui
- `main.py`: Script utama
- `main_web.py`: log_message, do_GET, do_POST
- `menu.py`: garis_atas, garis_tengah, garis_bawah, cetak_baris, terapkan_default_aman, pastikan_file, input_multibaris, menu_token, atur_jeda_kategori_atau_semua, atur_jeda_dalam_subkategori, menu_edit_format_variasi, menu_pesan, menu_backup_restore, tampilkan_menu_awal, menu_auto_fix_format, menu_human_break, parse_waktu_jeda, menu_kelola_jeda_file, menu_kelola_channel_id, menu_kelola_token_id
- `safety_guard.py`: get_session, bersihkan_memori_ringan, tandai_token_terkunci, is_token_terkunci, buat_headers_aman, is_token_cooldown, catat_respons_api, request_aman, simulasi_mengetik
- `sniper_core.py`: muat_watchlist, simpan_watchlist, salin_ke_clipboard, kirim_webhook_alert, muat_blacklist, tambah_blacklist, evaluasi_pesan_sniper, ambil_pesan_channel
- `sniper_radar.py`: mulai_background_sniper, hentikan_background_sniper, tampilkan_layar_radar
- `target_picker.py`: pilih_target_keranjang
- `ui_input.py`: reset_frame_input, input_menyatu
- `ui_pesan.py`: vw, pad, trunc, clean_name, load_cfg, count_chid, pastikan_struktur_pesan, get_server_list, get_kategori_list, salin_pesan_antar_server, tampilkan_menu_kelola_pesan
- `ui_web.py`: ambil_html_ui
- `updater.py`: baca_versi_lokal, parse_versi, unduh_dengan_progres, cek_dan_jalankan_update
- `utils.py`: bersihkan_layar, bersihkan_konten, hentikan_animasi_banner, tampilkan_banner, format_waktu, format_jam_menit_detik, cetak_daftar_status, cetak_kotak_target, jeda_antar_channel_animasi, tampilkan_antrean_dan_tunggu, tampilkan_progress_kirim, cetak_kotak_ringkasan_akhir
- `vend_finder.py`: bersihkan_layar, vw, pad, trunc, clean_name, bersihkan_teks_dc, load_cfg, load_tokens, get_headers, get_kategori_list, buat_min_snowflake, deteksi_guild_ids, stream_search_guild, ekstrak_world, format_harga_wl, ekstrak_harga_wl, format_waktu_relatif, bungkus_teks_kotak, salin_ke_clipboard, muat_riwayat_vf, simpan_riwayat_vf, umur_pesan_detik, analisis_jam_ramai, hitung_ringkasan_spread, pilih_mode_transaksi, pilih_target, inferensi_satuan_otomatis, menu_vend_finder
- `vend_sniper.py`: menu_vend_sniper

## 3. Data Pribadi yang Dijaga Otomatis Saat Switch Versi
- `token.txt`, `config.json`, `pesan/` (13 kategori / 255 channel), `data_user_lisensi.json`, `.lisensi.dat`, `.lisensi.json`, `.aktivasi.dat`, `PROJECT_CONTEXT.md`.

## 4. Aturan Anti-Regresi Penting
1. **Basis APK Android (`~/petong-apk`)**: Jangan menimpa `main.py` atau `buildozer.spec` APK dengan file CLI dari `~/post-dc` (pertahankan basis stabil `d97a7a3` agar tidak *force close*).
2. **Path Direktori Data Android (`_ambil_dir_kerja`)**: Selalu cek modul `"ui_web"` terlebih dahulu (`ui_web._get_rd()` -> `petong_data`) sebelum `"main"` atau `"__main__"`.
3. **Hot-Reload Modul OTA (`ui_web.py`)**: Muat `api_ekstra.py` secara eksplisit menggunakan `importlib.util.spec_from_file_location` dari direktori yang sama dengan `ui_web.py` agar Android tidak memakai `api_ekstra.py` lama dari *cache* instalasi APK.
4. **Sandbox Voucher CHID (`api_ekstra.py` & `~/chid/bsp_apk.py`)**:
   - Wajib menyalin `token.txt`, `config.json`, dan struktur `pesan/` dari `rd_asli` ke `sbx_pd` sebelum menjalankan `exec(isi_py)`.
   - Wajib mengirim `os.environ["PETONG_DEV_ID"]` dari `lisensi.dapatkan_device_id()` agar lolos verifikasi perangkat.
   - Nonaktifkan verifikasi SSL ketat (`verify=False`) saat voucher berjalan di Android.
   - Isolasi impor berdasarkan server aktif (`01_` untuk Server 1 Nemo, `02_` untuk Server 2 iHemo) agar tidak saling menimpa dan tidak menyalin folder baru tanpa emoji.
   - Di `~/chid/bsp_apk.py`, dukung kedua server (`pil_srv == "1"` Nemo & `pil_srv == "2"` iHemo) tanpa memotong kode `chid.py` dan aktifkan *auto-burn* selama tidak ada error fatal (`❌` / `gagal`).

## 5. Perintah Harian Cepat
- Jalankan Aplikasi CLI : `cd ~/post-dc && python main.py`
- Jalankan Versi Web    : `web`
- Rilis OTA APK         : `ota` (menjalankan `python ~/lisensi_admin/rilis_ota.py`)
- Buat Voucher APK      : `python ~/chid/bsp_apk.py`
- Kelola Lisensi User   : `python ~/post-dc/buat_lisensi.py`
- Catat Log Update      : `bash ~/post-dc/log_update.sh`

## 6. Riwayat Log Update Terbaru
- [18-12-2026 21:13 WIB] [OTA v7.1.89] Bersihkan folder duplikat tanpa emoji (`01_The_Lost_Nemo`, `02_iHemo`) otomatis saat impor voucher dan sembunyikan log mentah `Mirip:` di modal agar total channel tepat 255/255.
- [18-12-2026 21:02 WIB] [OTA v7.1.54] Buat modal `#petongModal` scrollable di `ui_web.py` (tombol OK selalu terlihat), ringkas log voucher, & auto-bersihkan folder yatim di `api_ekstra.py` agar 255/255 channel terisi penuh tanpa sisa.
- [18-12-2026 20:51 WIB] [APK & OTA v7.1.53] Perbaiki pencocokan kategori + normalisasi angka pangkat (¹²³->123) + filter ketat Nemo vs iHemo di `chid.py` & `api_ekstra.py`, serta sinkronisasi build APK `v7.1.53`.
- [18-12-2026 20:16 WIB] [OTA v7.1.51] Isolasi pemetaan impor CHID per server (`01_` Nemo vs `02_` iHemo) di `api_ekstra.py` agar tidak saling menimpa saat impor bergantian.
- [18-12-2026 20:00 WIB] [bsp_apk.py] Perbaiki pemotongan kode voucher, dukung Server 2 (iHemo), dan aktifkan modal hijau + auto-burn saat channel berhasil terisi.
- [18-12-2026 19:57 WIB] [OTA v7.1.50] Salin struktur folder `pesan/` ke sandbox `sbx_pd` sebelum eksekusi voucher agar `chid.py` mengenali daftar channel target.
- [18-12-2026 19:51 WIB] [OTA v7.1.49] Kirim `PETONG_DEV_ID` asli dari `lisensi.dapatkan_device_id()` ke environment voucher agar lolos verifikasi perangkat di Android.
- [18-12-2026 19:45 WIB] [OTA v7.1.46-v7.1.48] Matikan verifikasi SSL ketat `requests` di Android saat eksekusi voucher & tambah diagnosa log bersih tanpa ANSI.
- [18-12-2026 19:35 WIB] [OTA v7.1.45] Otomatis salin `token.txt` & `config.json` dari `rd_asli` ke sandbox `sbx_pd` sebelum menjalankan voucher CHID.
- [18-12-2026 19:20 WIB] [OTA v7.1.43-v7.1.44] Perbaiki `_ambil_dir_kerja()` agar memprioritaskan `ui_web._get_rd()` (`petong_data`) di Android dan hapus sisa kode mati L320-369.
- [18-12-2026 19:05 WIB] [OTA v7.1.41-v7.1.42] Paksa `ui_web.py` memuat `api_ekstra.py` versi OTA melalui `importlib.util.spec_from_file_location`.
- [18-12-2026 18:45 WIB] [APK & OTA v7.1.38-v7.1.40] Pulihkan basis build APK Android ke commit stabil `d97a7a3` (fix force close) & perbaiki `NameError: _salin_dir_tanpa_stat`.
