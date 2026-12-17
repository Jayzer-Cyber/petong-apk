# PROJECT CONTEXT: PETONG AUTO-POST DISCORD (MULTI-TOKEN EDITION)
Terakhir diperbarui: 17-12-2026 16:46 WIB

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
- [17-12-2026 16:00 WIB] [RILIS v7.0.66] Pembaruan tampilan kategori dan stabilitas
- [17-12-2026 16:46 WIB] [RILIS v7.0.70] Menambahkan helper `garis_bawah()` di `api_ekstra.py` untuk memperbaiki error `NameError: name 'garis_bawah' is not defined` saat proses impor voucher CHID di APK/Web UI, serta menyinkronkan ke `~/nextupdate/`, `~/petong-apk/`, dan OTA `Petong-dc-releases`.
- [17-12-2026 16:37 WIB] [RILIS v7.0.69] Memisahkan penuh jalur rilis OTA APK (`ota` -> `~/lisensi_admin/rilis_ota.py` -> `Petong-dc-releases`), membersihkan `update_paket.sh` dari folder `backup/` & `ota_updates/`, serta menanamkan `_ota_repair_storage()` di `ui_web.py` untuk memulihkan otomatis 255 struktur file channel (`01_The_Lost_Nemo` & `02_iHemo`) langsung dari induk `ota_updates` ke `petong_data/pesan/`.