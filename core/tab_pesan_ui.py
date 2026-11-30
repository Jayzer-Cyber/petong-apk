import os
import json
import zipfile
import flet as ft

def build_tab_pesan(page, data_dir, cfg, save_cfg_fn, on_data_changed):
    tok_path = os.path.join(data_dir, "token.txt")
    pesan_dir = os.path.join(data_dir, "pesan")
    os.makedirs(pesan_dir, exist_ok=True)

    def read_tokens():
        if not os.path.exists(tok_path):
            return []
        return [x.strip() for x in open(tok_path, encoding="utf-8") if x.strip()]

    def write_tokens(lst):
        with open(tok_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lst) + ("\n" if lst else ""))

    tok_list_col = ft.Column(spacing=6)
    inp_token = ft.TextField(label="Tempel Token Discord Baru", password=True, can_reveal_password=True, border_color="#38BDF8", text_size=13)

    def refresh_tokens():
        tok_list_col.controls.clear()
        tks = read_tokens()
        if not tks:
            tok_list_col.controls.append(ft.Text("Belum ada token tersimpan.", color="#64748B", size=12))
        else:
            for idx, tk in enumerate(tks, 1):
                mask = f"{tk[:8]}...{tk[-6:]}" if len(tk) > 16 else "***"
                def _hapus_tk(i=idx-1):
                    def _h(e):
                        cur = read_tokens()
                        if 0 <= i < len(cur):
                            cur.pop(i)
                            write_tokens(cur)
                            refresh_tokens()
                            page.update()
                    return _h
                tok_list_col.controls.append(
                    ft.Container(
                        bgcolor="#15202E", border_radius=10, padding=ft.padding.symmetric(horizontal=10, vertical=6),
                        content=ft.Row([
                            ft.Text(f"T#{idx:02d} • {mask}", color="#E2E8F0", size=12, expand=True),
                            ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color="#EF4444", icon_size=18, on_click=_hapus_tk())
                        ])
                    )
                )

    def tambah_token_klik(e):
        val = (inp_token.value or "").strip().strip('"').strip("'")
        if len(val) < 20:
            return
        cur = read_tokens()
        if val not in cur:
            cur.append(val)
            write_tokens(cur)
        inp_token.value = ""
        refresh_tokens()
        page.update()

    def on_zip_picked(e: ft.FilePickerResultEvent):
        if not e.files:
            return
        zpath = e.files[0].path
        try:
            with zipfile.ZipFile(zpath, "r") as zf:
                for member in zf.namelist():
                    if ".." in member or member.startswith("/"):
                        continue
                    if member in ("config.json", "token.txt") or member.startswith("pesan/"):
                        zf.extract(member, data_dir)
            new_cfg = json.load(open(os.path.join(data_dir, "config.json"), encoding="utf-8"))
            cfg.clear()
            cfg.update(new_cfg)
            refresh_tokens()
            on_data_changed()
            page.snack_bar = ft.SnackBar(ft.Text("✔ Backup .zip berhasil dipulihkan!"), bgcolor="#059669")
            page.snack_bar.open = True
            page.update()
        except Exception as err:
            page.snack_bar = ft.SnackBar(ft.Text(f"✘ Gagal restore: {err}"), bgcolor="#DC2626")
            page.snack_bar.open = True
            page.update()

    picker = ft.FilePicker(on_result=on_zip_picked)
    page.overlay.append(picker)
    refresh_tokens()

    dd_server = ft.Dropdown(
        label="Server Target", value="The_Lost_Nemo", border_color="#38BDF8",
        options=[
            ft.dropdown.Option("The_Lost_Nemo", "🦖 The Lost Nemo"),
            ft.dropdown.Option("iHemos_Legacy", "🦉 iHemo's Legacy"),
        ]
    )
    inp_nama_file = ft.TextField(label="Nama File Pesan (misal: crystal_tgede.txt)", border_color="#38BDF8", text_size=13)
    inp_cid = ft.TextField(label="Channel ID Discord", keyboard_type=ft.KeyboardType.NUMBER, border_color="#38BDF8", text_size=13)
    inp_tk_no = ft.TextField(label="Nomor Token (misal: 1)", value="1", keyboard_type=ft.KeyboardType.NUMBER, border_color="#38BDF8", text_size=13)
    inp_isi_pesan = ft.TextField(label="Isi Pesan Jualan (Mendukung Spintax {a|b})", multiline=True, min_lines=4, max_lines=8, border_color="#38BDF8", text_size=13)

    def simpan_pesan_channel(e):
        fn = (inp_nama_file.value or "").strip()
        cid = (inp_cid.value or "").strip()
        isi = (inp_isi_pesan.value or "").strip()
        tk_str = (inp_tk_no.value or "1").strip()
        if not fn or not cid or not isi:
            page.snack_bar = ft.SnackBar(ft.Text("⚠️ Nama file, Channel ID, dan isi pesan wajib diisi!"), bgcolor="#D97706")
            page.snack_bar.open = True
            page.update()
            return
        if not fn.endswith(".txt"):
            fn += ".txt"
        srv_folder = dd_server.value or "The_Lost_Nemo"
        target_dir = os.path.join(pesan_dir, srv_folder, "Umum")
        os.makedirs(target_dir, exist_ok=True)
        full_txt = os.path.join(target_dir, fn)
        with open(full_txt, "w", encoding="utf-8") as fw:
            fw.write(isi + "\n")

        rel_path = f"{srv_folder}/Umum/{fn}"
        tk_num = int(tk_str) if tk_str.isdigit() else 1
        key_cfg = f"{cid}:{tk_num}"
        cfg.setdefault("channels", {})[key_cfg] = {
            "file": rel_path,
            "token_ke": tk_num,
            "jeda": 60
        }
        save_cfg_fn(cfg)
        on_data_changed()
        page.snack_bar = ft.SnackBar(ft.Text(f"✔ Tersimpan: {fn} -> Channel {cid}"), bgcolor="#059669")
        page.snack_bar.open = True
        page.update()

    return ft.Column([
        ft.Row([
            ft.Text("🔑 Kelola Token & Backup", size=15, weight=ft.FontWeight.BOLD, color="#38BDF8"),
            ft.ElevatedButton("Impor .ZIP", icon=ft.Icons.UPLOAD_FILE, bgcolor="#0284C7", color="#FFFFFF", height=32,
                              on_click=lambda _: picker.pick_files(allowed_extensions=["zip"]))
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([
            ft.Container(content=inp_token, expand=True),
            ft.ElevatedButton("Tambah", bgcolor="#00C47D", color="#06140E", on_click=tambah_token_klik)
        ]),
        tok_list_col,
        ft.Divider(color="#1E293B"),
        ft.Text("📝 Buat / Edit Pesan & Channel ID", size=15, weight=ft.FontWeight.BOLD, color="#38BDF8"),
        dd_server,
        inp_nama_file,
        ft.Row([
            ft.Container(content=inp_cid, expand=2),
            ft.Container(content=inp_tk_no, expand=1),
        ], spacing=8),
        inp_isi_pesan,
        ft.ElevatedButton("💾 SIMPAN PESAN & CHANNEL", icon=ft.Icons.SAVE, bgcolor="#00C47D", color="#06140E", width=400, on_click=simpan_pesan_channel)
    ], spacing=10, scroll=ft.ScrollMode.AUTO, expand=True)
