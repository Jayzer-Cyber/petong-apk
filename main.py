import os
import sys
import json
import time
import threading
import flet as ft

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

def get_data_dir():
    d = os.environ.get("FLET_APP_STORAGE_DATA") or os.path.join(BASE_DIR, "app_data")
    os.makedirs(os.path.join(d, "pesan"), exist_ok=True)
    return d

DATA_DIR = get_data_dir()
CFG_PATH = os.path.join(DATA_DIR, "config.json")
LOG_PATH = os.path.join(DATA_DIR, "log_gagal.txt")

def load_cfg():
    if os.path.exists(CFG_PATH):
        try:
            return json.load(open(CFG_PATH, encoding="utf-8"))
        except Exception:
            pass
    return {
        "waktu_jeda": 30, "auto_jitter": True, "auto_variasi_pesan": True,
        "hapus_pesan_lama": False, "smart_clean": False, "human_break_aktif": True,
        "auto_fix_format": True, "autofix_max_baris": 9, "autofix_pemisah": "|",
        "autofix_simpan_file": False, "autofix_max_retry": 1,
        "server_aktif_nemo": True, "server_aktif_ihemo": True, "channels": {}
    }

def save_cfg(cfg):
    json.dump(cfg, open(CFG_PATH, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

def main(page: ft.Page):
    page.title = "Petong Auto-Post DC"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0D1520"
    page.padding = ft.padding.only(left=14, right=14, top=12, bottom=10)

    state = {"aktif": False, "server": "Nemo", "tab": 0}
    cfg = load_cfg()

    badge_lisensi = ft.Container(
        bgcolor="#15382E", border_radius=12, padding=ft.padding.symmetric(horizontal=10, vertical=4),
        content=ft.Row([
            ft.Icon(ft.Icons.CHECK_CIRCLE, color="#2EE59D", size=14),
            ft.Text("Lisensi: Aktif", color="#2EE59D", size=12, weight=ft.FontWeight.W_600)
        ], spacing=4, tight=True)
    )

    header_bar = ft.Row([
        ft.Text("Petong Auto-Post DC", size=19, weight=ft.FontWeight.BOLD, color="#E2E8F0"),
        badge_lisensi
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    srv_buttons = {}
    def pilih_server(nama):
        def _handler(e):
            state["server"] = nama
            for k, btn in srv_buttons.items():
                btn.bgcolor = "#00D4FF" if k == nama else "transparent"
                btn.content.color = "#08121E" if k == nama else "#CBD5E1"
            page.update()
        return _handler

    for s_nama in ["Nemo", "iHemo", "Keduanya"]:
        is_sel = (s_nama == state["server"])
        srv_buttons[s_nama] = ft.Container(
            expand=True, alignment=ft.alignment.center, border_radius=18,
            padding=ft.padding.symmetric(vertical=8),
            bgcolor="#00D4FF" if is_sel else "transparent",
            on_click=pilih_server(s_nama),
            content=ft.Text(s_nama, color="#08121E" if is_sel else "#CBD5E1", weight=ft.FontWeight.BOLD, size=13)
        )

    server_selector = ft.Container(
        bgcolor="#162232", border=ft.border.all(1, "#00D4FF"), border_radius=22, padding=3,
        content=ft.Row(list(srv_buttons.values()), spacing=2)
    )

    prog_bar = ft.ProgressBar(value=0.0, color="#00D4FF", bgcolor="#1E293B", height=6, border_radius=4)
    prog_label = ft.Text("Siap menjalankan Auto-Post...", size=12, color="#94A3B8", text_align=ft.TextAlign.CENTER)
    antrean_list = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)

    def buat_kartu_channel(nama_file, token_no, status_teks, warna_bg, warna_txt):
        return ft.Container(
            bgcolor="#15202E", border=ft.border.all(1, "#233347"), border_radius=12,
            padding=ft.padding.symmetric(horizontal=12, vertical=10),
            content=ft.Row([
                ft.Text(f"{nama_file} • T#{int(token_no):02d}", color="#F1F5F9", size=13, weight=ft.FontWeight.W_500, expand=True),
                ft.Container(
                    bgcolor=warna_bg, border_radius=10, padding=ft.padding.symmetric(horizontal=9, vertical=3),
                    content=ft.Text(status_teks, color=warna_txt, size=11, weight=ft.FontWeight.BOLD)
                )
            ])
        )

    def refresh_antrean_awal():
        antrean_list.controls.clear()
        chs = cfg.get("channels", {})
        if not chs:
            antrean_list.controls.append(
                ft.Container(
                    padding=16, alignment=ft.alignment.center,
                    content=ft.Text("Belum ada channel terpetakan.\nAtur Token & Pesan di Tab 'Pesan & Token'.", color="#64748B", size=12, text_align=ft.TextAlign.CENTER)
                )
            )
        else:
            for cid, inf in list(chs.items())[:15]:
                nm = os.path.basename(inf.get("file", str(cid)))
                rtk = inf.get("token_ke", 1)
                tk = rtk[0] if (isinstance(rtk, list) and rtk) else (rtk if not isinstance(rtk, list) else 1)
                antrean_list.controls.append(buat_kartu_channel(nm, tk, "Siap Kirim", "#15382E", "#2EE59D"))

    refresh_antrean_awal()

    lbl_btn = ft.Text("MULAI AUTO-POST", color="#06140E", size=15, weight=ft.FontWeight.BOLD)
    ico_btn = ft.Icon(ft.Icons.PLAY_ARROW, color="#06140E", size=20)
    btn_start = ft.Container(
        bgcolor="#00C47D", border_radius=24, padding=ft.padding.symmetric(vertical=13),
        alignment=ft.alignment.center,
        content=ft.Row([lbl_btn, ico_btn], alignment=ft.MainAxisAlignment.CENTER, spacing=6)
    )

    def update_progress_ui(val, teks):
        prog_bar.value = val
        prog_label.value = teks
        if not state["aktif"]:
            btn_start.bgcolor = "#00C47D"
            lbl_btn.value = "MULAI AUTO-POST"
            lbl_btn.color = "#06140E"
            ico_btn.name = ft.Icons.PLAY_ARROW
            ico_btn.color = "#06140E"
        page.update()

    def update_card_ui(nama_file, tk_no, status_teks, warna_bg, warna_txt):
        prefix = f"{nama_file} • T#{int(tk_no):02d}"
        for idx_c, ctrl in enumerate(antrean_list.controls):
            if isinstance(ctrl, ft.Container) and isinstance(ctrl.content, ft.Row):
                if ctrl.content.controls[0].value == prefix:
                    antrean_list.controls[idx_c] = buat_kartu_channel(nama_file, tk_no, status_teks, warna_bg, warna_txt)
                    page.update()
                    return
        antrean_list.controls.insert(0, buat_kartu_channel(nama_file, tk_no, status_teks, warna_bg, warna_txt))
        page.update()

    def toggle_autopost(e):
        state["aktif"] = not state["aktif"]
        if state["aktif"]:
            btn_start.bgcolor = "#EF4444"
            lbl_btn.value = "HENTIKAN AUTO-POST"
            lbl_btn.color = "#FFFFFF"
            ico_btn.name = ft.Icons.STOP
            ico_btn.color = "#FFFFFF"
            prog_bar.value = 0.2
            prog_label.value = f"Memulai Auto-Post ({state['server']})..."
            from core.engine_apk import jalankan_worker_autopost
            threading.Thread(target=jalankan_worker_autopost, args=(DATA_DIR, cfg, state, update_progress_ui, update_card_ui), daemon=True).start()
        else:
            btn_start.bgcolor = "#00C47D"
            lbl_btn.value = "MULAI AUTO-POST"
            lbl_btn.color = "#06140E"
            ico_btn.name = ft.Icons.PLAY_ARROW
            ico_btn.color = "#06140E"
            prog_bar.value = 0.0
            prog_label.value = "Auto-Post dihentikan."
        page.update()

    btn_start.on_click = toggle_autopost

    def buka_log_gagal(e):
        isi_log = [x.strip() for x in open(LOG_PATH, encoding="utf-8") if x.strip()][-15:] if os.path.exists(LOG_PATH) else []
        kolom_log = ft.Column([ft.Text(f"• {b}", size=12, color="#E2E8F0") for b in isi_log] if isi_log else [ft.Text("✔ Tidak ada catatan kegagalan.", color="#2EE59D", size=13)], scroll=ft.ScrollMode.AUTO, height=240)
        dlg = ft.AlertDialog(
            bgcolor="#15202E",
            title=ft.Text("📜 Riwayat Log Kegagalan", color="#FBBF24", size=16, weight=ft.FontWeight.BOLD),
            content=kolom_log,
            actions=[
                ft.TextButton("Bersihkan", on_click=lambda ev: (open(LOG_PATH, "w").close(), setattr(dlg, "open", False), page.update())),
                ft.TextButton("Tutup", on_click=lambda ev: (setattr(dlg, "open", False), page.update()))
            ]
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    tab_dashboard = ft.Column([
        server_selector, btn_start,
        ft.Column([prog_bar, prog_label], spacing=4, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        ft.Divider(color="#1E293B", height=6),
        ft.Row([
            ft.Text("Antrean Channel Real-Time", size=15, weight=ft.FontWeight.BOLD, color="#38BDF8"),
            ft.ElevatedButton("Log Gagal [L]", bgcolor="#D97706", color="#FFFFFF", height=32, on_click=buka_log_gagal)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        antrean_list
    ], spacing=12, expand=True)

    from core.tab_pesan_ui import build_tab_pesan
    tab_pesan = build_tab_pesan(page, DATA_DIR, cfg, save_cfg, refresh_antrean_awal)
    tab_radar = ft.Column([ft.Text("🎯 Vend Sniper, Catcher & Vend Finder", size=16, weight=ft.FontWeight.BOLD, color="#38BDF8")], expand=True)
    tab_pengaturan = ft.Column([
        ft.Text("⚙️ Pengaturan & Auto-Fix Format", size=16, weight=ft.FontWeight.BOLD, color="#38BDF8"),
        ft.Switch(label="🩹 Auto-Fix Format (Anti-Mod)", value=cfg.get("auto_fix_format", True)),
        ft.Switch(label="🎲 Auto-Jitter Acak (+1..5d)", value=cfg.get("auto_jitter", True)),
        ft.Switch(label="🔄 Auto Variasi Spintax", value=cfg.get("auto_variasi_pesan", True)),
        ft.Switch(label="☕ Human Break (Istirahat Alami)", value=cfg.get("human_break_aktif", True)),
    ], scroll=ft.ScrollMode.AUTO, expand=True)

    konten_utama = ft.Container(content=tab_dashboard, expand=True)
    page.navigation_bar = ft.NavigationBar(
        bgcolor="#0B121C", indicator_color="#16324A", selected_index=0,
        on_change=lambda e: (setattr(konten_utama, "content", [tab_dashboard, tab_pesan, tab_radar, tab_pengaturan][e.control.selected_index]), page.update()),
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.DASHBOARD, label="Dashboard"),
            ft.NavigationBarDestination(icon=ft.Icons.MESSAGE, label="Pesan & Token"),
            ft.NavigationBarDestination(icon=ft.Icons.RADAR, label="Radar & Vend"),
            ft.NavigationBarDestination(icon=ft.Icons.SETTINGS, label="Pengaturan"),
        ]
    )
    page.add(ft.Column([header_bar, konten_utama], spacing=12, expand=True))

ft.app(target=main)
