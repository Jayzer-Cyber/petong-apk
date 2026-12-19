def _pilih_file_internal(jenis="video"):
    import os
    ekst = (".mp3", ".m4a", ".wav", ".ogg") if jenis == "bgm" else ((".jpg", ".jpeg", ".png", ".webp") if jenis == "qris" else (".mp4", ".webm", ".jpg", ".jpeg", ".png", ".webp", ".gif"))
    folder_cari = [
        "/sdcard/Download", "/sdcard/Pictures", "/sdcard/Movies", "/sdcard/Music",
        "/sdcard/DCIM/Camera", "/sdcard/DCIM/Screenshots",
        os.path.expanduser("~/storage/downloads"), os.path.expanduser("~/storage/pictures"),
        os.path.expanduser("~/storage/movies"), os.path.expanduser("~/storage/music"),
    ]
    ditemukan, seen = [], set()
    for d in folder_cari:
        if os.path.isdir(d):
            try:
                for fn in os.listdir(d):
                    fp = os.path.join(d, fn)
                    rp = os.path.realpath(fp)
                    if os.path.isfile(fp) and fn.lower().endswith(ekst) and rp not in seen:
                        seen.add(rp)
                        ditemukan.append((os.path.getmtime(fp), fp))
            except Exception:
                pass
    ditemukan.sort(reverse=True)
    ditemukan = ditemukan[:20]
    if not ditemukan:
        print(" ⚠ Tidak ditemukan file media di memori internal (/sdcard/Download, Pictures, Movies, Music).")
        return ""
    print(chr(10) + f" === PILIH FILE DARI MEMORI INTERNAL ({jenis.upper()}) ===")
    for idx, (_, fp) in enumerate(ditemukan, 1):
        mb = os.path.getsize(fp) / (1024 * 1024)
        print(f" [{idx}] {os.path.basename(fp)} ({mb:.1f} MB) -> {os.path.dirname(fp)}")
    print(" [0] Batal")
    pilih = input(" ➤ Pilih nomor file [0-" + str(len(ditemukan)) + "]: ").strip()
    if pilih.isdigit() and 1 <= int(pilih) <= len(ditemukan):
        return ditemukan[int(pilih) - 1][1]
    return ""

def _upload_media_github(path_lokal, jenis="video"):
    import base64, os, time, requests
    path_lokal = os.path.expanduser(path_lokal.strip().strip(chr(34) + chr(39)))
    if not os.path.isfile(path_lokal):
        print(f" ✘ File tidak ditemukan: {path_lokal}")
        return None
    uk_mb = os.path.getsize(path_lokal) / (1024 * 1024)
    if uk_mb > 45:
        print(f" ✘ File terlalu besar ({uk_mb:.1f} MB). Maksimal 45 MB untuk GitHub API!")
        return ""
    tok_p = os.path.expanduser("~/lisensi_admin/github_token.txt")
    if not os.path.exists(tok_p):
        print(" ✘ github_token.txt tidak ditemukan!")
        return ""
    tok = open(tok_p, "r", encoding="utf-8").read().strip()
    ext = os.path.splitext(path_lokal)[1].lower() or (".mp4" if jenis == "video" else ".mp3")
    nama_target = f"media/donasi_qris{ext}" if jenis == "qris" else f"media/tema_{jenis}{ext}"
    repo = "Jayzer-Cyber/Auto-Post-Chanel-DC"
    host_api = "api." + "github.com"
    host_raw = "raw." + "githubusercontent.com"
    api_url = f"https://{host_api}/repos/{repo}/contents/{nama_target}"
    headers = {"Authorization": f"token {tok}", "Accept": "application/vnd.github+json"}
    print(f" ⏳ Mengunggah {os.path.basename(path_lokal)} ({uk_mb:.1f} MB) ke GitHub...", flush=True)
    try:
        r_dir = requests.get(f"https://{host_api}/repos/{repo}/contents/media", headers=headers, timeout=15)
        sha = None
        if r_dir.status_code == 200 and isinstance(r_dir.json(), list):
            for item in r_dir.json():
                if item.get("name", "").startswith("donasi_qris." if jenis == "qris" else f"tema_{jenis}."):
                    if item.get("path") == nama_target:
                        sha = item.get("sha")
                    else:
                        requests.delete(f"https://{host_api}/repos/{repo}/contents/{item['path']}", headers=headers, json={"message": f"Hapus media lama {item['name']}", "sha": item.get("sha"), "branch": "main"}, timeout=15)
        b64 = base64.b64encode(open(path_lokal, "rb").read()).decode("utf-8")
        body = {"message": f"Update {nama_target}", "content": b64, "branch": "main"}
        if sha:
            body["sha"] = sha
        r_put = requests.put(api_url, headers=headers, json=body, timeout=90)
        if r_put.status_code in (200, 201):
            raw_url = f"https://{host_raw}/{repo}/main/{nama_target}?v={int(time.time())}"
            print(" ✔ Berhasil diunggah! File lama otomatis diganti.")
            return raw_url
        print(f" ✘ Gagal upload ke GitHub (HTTP {r_put.status_code}): {r_put.text[:120]}")
    except Exception as e:
        print(f" ✘ Error upload media: {e}")
    return ""

def _baca_url_penuh(prompt):
    val = input(prompt).strip()
    if not val or val == "-":
        return val
    jenis = "qris" if "qris" in prompt.lower() else ("bgm" if ("backsound" in prompt.lower() or "mp3" in prompt.lower()) else "video")
    if val.lower() in ("1", "file", "hp", "upload", "memori", "internal"):
        dipilih = _pilih_file_internal(jenis=jenis)
        if not dipilih:
            return ""
        res_url = _upload_media_github(dipilih, jenis=jenis)
        return res_url if res_url else ""
    cek_path = os.path.expanduser(val.strip(chr(34) + chr(39)))
    if os.path.isfile(cek_path):
        if cek_path.lower().endswith((".mp3", ".wav", ".ogg", ".m4a")):
            jenis = "bgm"
        res_url = _upload_media_github(cek_path, jenis=jenis)
        return res_url if res_url is not None else val
    return val

import base64, hashlib, hmac, json, math, os, re, time
from datetime import datetime, timezone, timedelta
import requests
from colorama import Fore, init

init(autoreset=True)
RAHASIA_ADMIN = b"POSTDC_KUNCI_RAHASIA_2026_99812"
REPO_GITHUB = "Jayzer-Cyber/Auto-Post-Chanel-DC"
TOKEN_GH_FILE = os.path.expanduser("~/lisensi_admin/github_token.txt")
DB_PATHS = [
    os.path.expanduser("~/post-dc/data_user_lisensi.json"),
    os.path.expanduser("~/nextupdate/data_user_lisensi.json"),
]
ESC = chr(27)
PER_HALAMAN = 10

def garis_atas(judul):
    print(Fore.CYAN + "╔══════════════════════════════════════════════════╗")
    print(Fore.CYAN + "║ " + Fore.YELLOW + judul + f"{ESC}[52G" + Fore.CYAN + "║")
    print(Fore.CYAN + "╠══════════════════════════════════════════════════╣")

def garis_tengah():
    print(Fore.CYAN + "╟──────────────────────────────────────────────────╢")

def garis_bawah():
    print(Fore.CYAN + "╚══════════════════════════════════════════════════╝")

def cetak_baris(teks):
    print(Fore.CYAN + "║ " + teks + f"{ESC}[52G" + Fore.CYAN + "║")

def load_db():
    p = DB_PATHS[0]
    if os.path.exists(p):
        try:
            d = json.load(open(p, "r", encoding="utf-8"))
            if isinstance(d, dict):
                if isinstance(d.get("users"), list):
                    d["users"] = {it["dev_id"].strip().upper(): it for it in d["users"] if it.get("dev_id")}
            d.setdefault("mode_online", True)
            d.setdefault("maintenance", False)
            d.setdefault("voucher_wajib", True)
            d.setdefault("promo_blocked", [])
            d.setdefault("maintenance_whitelist", [])
            d.setdefault("donasi_world", "PETONGDONATE")
            d.setdefault("donasi_ewallet", "081808442098")
            d.setdefault("donasi_qr_url", "")
            d.setdefault("tema_app", "default")
            d.setdefault("tema_bg_url", "")
            d.setdefault("tema_video_url", "")
            d.setdefault("tema_bgm_url", "")
            d.setdefault("maint_bgm_url", "")
            d.setdefault("users", {})
            return d
        except Exception:
            pass
    return {"mode_online": True, "maintenance": False, "voucher_wajib": True, "promo_blocked": [], "maintenance_whitelist": [], "users": {}}

def sync_github_status(db):
    if not os.path.exists(TOKEN_GH_FILE): return
    tok = open(TOKEN_GH_FILE, "r", encoding="utf-8").read().strip()
    if not tok: return
    print(Fore.CYAN + " ⏳ Menyinkronkan status ke GitHub...", end="", flush=True)
    payload_online = {
        "mode_online": db.get("mode_online", True),
        "maintenance": bool(db.get("maintenance", False)),
        "voucher_wajib": bool(db.get("voucher_wajib", True)),
        "donasi_world": str(db.get("donasi_world", "PETONGDONATE")).strip(),
        "donasi_ewallet": str(db.get("donasi_ewallet", "081808442098")).strip(),
        "donasi_qr_url": str(db.get("donasi_qr_url", "")).strip(),
        "tema_app": str(db.get("tema_app", "default")).strip(),
        "tema_bg_url": str(db.get("tema_bg_url", "")).strip(),
        "tema_video_url": str(db.get("tema_video_url", "")).strip(),
        "tema_bgm_url": str(db.get("tema_bgm_url", "")).strip(),
        "maint_bgm_url": str(db.get("maint_bgm_url", "")).strip(),
        "promo_blocked": db.get("promo_blocked", []),
        "maintenance_whitelist": db.get("maintenance_whitelist", []),
        "updated_at": int(time.time()),
        "users": {
            did: {"nama": inf.get("nama", "User"), "aktif": bool(inf.get("aktif", True)), "exp_ts": int(inf.get("exp_ts", 0))}
            for did, inf in db.get("users", {}).items()
        },
    }
    b64_content = base64.b64encode(json.dumps(payload_online, indent=2).encode("utf-8")).decode("utf-8")
    host = ".".join(["api", "github", "com"])
    url = f"https://{host}/repos/{REPO_GITHUB}/contents/lisensi_status.json"
    headers = {"Authorization": f"token {tok}", "Accept": "application/vnd.github+json"}
    try:
        r_get = requests.get(url, headers=headers, timeout=15)
        sha = r_get.json().get("sha") if r_get.status_code == 200 else None
        body = {"message": "Update lisensi_status.json", "content": b64_content, "branch": "main"}
        if sha: body["sha"] = sha
        r_put = requests.put(url, headers=headers, json=body, timeout=20)
        if r_put.status_code in (200, 201):
            print(f"\r\033[2K{Fore.GREEN} ✔ Sinkronisasi API GitHub BERHASIL!")
            print(f"\r\033[2K{Fore.LIGHTGREEN_EX} 🚀 Status GitHub SUDAH LIVE (0 Detik)! Aman untuk lanjut.")
        else:
            print(f"\r\033[2K{Fore.RED} ✘ Gagal sinkron GitHub (HTTP {r_put.status_code}).")
    except Exception as e:
        print(f"\r\033[2K{Fore.RED} ✘ Error koneksi GitHub: {e}")

def save_db(db, auto_sync=True):
    for p in DB_PATHS:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(db, f, indent=2, ensure_ascii=False)
    if auto_sync: sync_github_status(db)

def parse_durasi_sewa(raw):
    raw = raw.strip().lower()
    if not raw: return None
    if raw.isdigit(): return int(raw) * 86400
    cocok = re.findall(r'(\d+)\s*([hjmd])', raw)
    if not cocok or "".join(a + b for a, b in cocok) != re.sub(r'\s+', '', raw): return None
    total = 0
    for angka, sat in cocok:
        n = int(angka)
        if sat == "h": total += n * 86400
        elif sat == "j": total += n * 3600
        elif sat == "m": total += n * 60
        elif sat == "d": total += n
    return total if total > 0 else None

def buat_kode_token(dev_id, exp_ts):
    salt = os.urandom(4).hex()
    sig = hmac.new(RAHASIA_ADMIN, f"{dev_id}|{exp_ts}|{salt}".encode(), hashlib.sha256).hexdigest()[:24]
    return base64.urlsafe_b64encode(f"{dev_id}|{exp_ts}|{salt}|{sig}".encode()).decode()

def format_sisa(exp_ts):
    sisa = int(exp_ts - time.time())
    if sisa <= 0: return "EXPIRED"
    h, r = divmod(sisa, 86400)
    j, r = divmod(r, 3600)
    m, _ = divmod(r, 60)
    if h > 0: return f"{h}h {j}j"
    if j > 0: return f"{j}j {m}m"
    return f"{m}m"

def pilih_user_paginasi(user_list, judul_submenu):
    if not user_list:
        print(Fore.YELLOW + "\n ⚠ Belum ada user terdaftar di database.")
        input(Fore.YELLOW + " Tekan Enter...")
        return None, None
    daftar_tampil = list(user_list)
    kata_cari, hal = "", 1
    while True:
        total_item = len(daftar_tampil)
        total_hal = max(1, math.ceil(total_item / PER_HALAMAN))
        hal = max(1, min(hal, total_hal))
        awal = (hal - 1) * PER_HALAMAN
        akhir = min(awal + PER_HALAMAN, total_item)
        os.system("clear")
        garis_atas(judul_submenu)
        info_hal = f"Hal {hal}/{total_hal} ({total_item} User)" + (f" | Cari: '{kata_cari[:8]}'" if kata_cari else "")
        cetak_baris(f"{Fore.CYAN}{info_hal}")
        garis_tengah()
        if total_item == 0:
            cetak_baris(f"{Fore.YELLOW}Tidak ada user yang cocok.")
        else:
            cetak_baris(f"{Fore.WHITE}NO   NAMA / DEVICE ID{ESC}[33GSTATUS{ESC}[43GSISA")
            garis_tengah()
            for idx in range(awal, akhir):
                did, inf = daftar_tampil[idx]
                nama = inf.get("nama", "User")[:13]
                exp_ts, aktif = int(inf.get("exp_ts", 0)), inf.get("aktif", True)
                if not aktif: st_col, sisa_txt = f"{Fore.RED}[OFF ]", f"{Fore.RED}Blokir"
                elif exp_ts <= time.time(): st_col, sisa_txt = f"{Fore.YELLOW}[EXP ]", f"{Fore.YELLOW}Habis"
                else: st_col, sisa_txt = f"{Fore.GREEN}[ON  ]", f"{Fore.CYAN}{format_sisa(exp_ts)}"
                cetak_baris(f"{Fore.CYAN}[{idx+1:02d}] {Fore.WHITE}{nama} ({did[3:7]}){ESC}[33G{st_col}{ESC}[43G{sisa_txt}")
        garis_tengah()
        nav = ([f"{Fore.YELLOW}[P]{Fore.WHITE} Prev"] if hal > 1 else []) + ([f"{Fore.YELLOW}[N]{Fore.WHITE} Next"] if hal < total_hal else []) + [f"{Fore.CYAN}[C]{Fore.WHITE} Cari"] + ([f"{Fore.MAGENTA}[R]{Fore.WHITE} Reset"] if kata_cari else []) + [f"{Fore.LIGHTBLACK_EX}[0]{Fore.WHITE} Kembali"]
        cetak_baris("  ".join(nav))
        garis_bawah()
        pilih = input(Fore.GREEN + f"\n ➤ Nomor [1-{total_item}] atau Navigasi: " + Fore.WHITE).strip()
        low = pilih.lower()
        if low in ("0", ""): return None, None
        elif low == "n" and hal < total_hal: hal += 1
        elif low == "p" and hal > 1: hal -= 1
        elif low == "c":
            q = input(Fore.CYAN + " ➤ Cari Nama / Device ID: " + Fore.WHITE).strip().lower()
            kata_cari, hal = q, 1
            daftar_tampil = [(d, i) for d, i in user_list if q in i.get("nama", "").lower() or q in d.lower()]
        elif low == "r" and kata_cari:
            kata_cari, daftar_tampil, hal = "", list(user_list), 1
        elif pilih.isdigit() and 1 <= int(pilih) <= total_item:
            return daftar_tampil[int(pilih) - 1]

def menu_admin_lisensi():
    while True:
        db = load_db()
        user_list = list(db.get("users", {}).items())
        skrg = time.time()
        j_on = sum(1 for _, u in user_list if u.get("aktif", True) and int(u.get("exp_ts", 0)) > skrg)
        j_off = sum(1 for _, u in user_list if not u.get("aktif", True))
        j_exp = sum(1 for _, u in user_list if u.get("aktif", True) and int(u.get("exp_ts", 0)) <= skrg)
        os.system("clear")
        garis_atas("🔐 PANEL ADMIN LISENSI (KHUSUS OWNER)")
        is_mt = bool(db.get("maintenance", False))
        st_mt_teks = f"{Fore.LIGHTRED_EX}AKTIF (ON)" if is_mt else f"{Fore.GREEN}NORMAL (OFF)"
        cetak_baris(f"{Fore.WHITE}Total: {Fore.CYAN}{len(user_list)}  {Fore.GREEN}ON:{j_on}  {Fore.RED}OFF:{j_off}  {Fore.YELLOW}EXP:{j_exp}")
        is_vc = bool(db.get("voucher_wajib", True))
        st_vc_teks = f"{Fore.GREEN}WAJIB VOUCHER (ON)" if is_vc else f"{Fore.LIGHTYELLOW_EX}FREE PROMO (OFF)"
        cetak_baris(f"{Fore.WHITE}Mode Maintenance : {st_mt_teks}")
        cetak_baris(f"{Fore.WHITE}Sistem Voucher   : {st_vc_teks}")
        garis_tengah()
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Buat Lisensi Baru (Generate Token)")
        cetak_baris(f"{Fore.CYAN}[2]{Fore.WHITE} Edit Masa Aktif User (Tambah / Kurang)")
        cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} Aktifkan / Nonaktifkan User (ON/OFF)")
        cetak_baris(f"{Fore.BLUE}[4]{Fore.WHITE} Lihat Detail & Salin Token User")
        cetak_baris(f"{Fore.RED}[5]{Fore.WHITE} Hapus User dari Database (Cabut Akses)")
        cetak_baris(f"{Fore.MAGENTA}[6]{Fore.WHITE} Saklar Maintenance Global (ON/OFF)")
        cetak_baris(f"{Fore.LIGHTCYAN_EX}[7]{Fore.WHITE} Pengecualian Maintenance (Whitelist User)")
        cetak_baris(f"{Fore.LIGHTGREEN_EX}[8]{Fore.WHITE} Saklar Voucher Global (ON / OFF Free Promo)")
        cetak_baris(f"{Fore.LIGHTYELLOW_EX}[9]{Fore.WHITE} Monitor User Aktif (Online vs Offline)")
        cetak_baris(f"{Fore.LIGHTMAGENTA_EX}[10]{Fore.WHITE} Atur World Donasi & Kontak E-Wallet")
        cetak_baris(f"{Fore.LIGHTCYAN_EX}[11]{Fore.WHITE} Atur Tema & Background Musiman (Natal/dll)")
        cetak_baris(f"{Fore.LIGHTYELLOW_EX}[12]{Fore.WHITE} Atur Backsound Khusus Maintenance (MP3)")
        cetak_baris(f"{Fore.LIGHTBLACK_EX}[0]{Fore.WHITE} Keluar")
        garis_bawah()
        pil = input(Fore.GREEN + "\n ➤ Pilih menu [0-12]: " + Fore.WHITE).strip()
        if pil == "0": break
        elif pil == "1":
            nama_u = input(Fore.CYAN + "\n ➤ Nama User: " + Fore.WHITE).strip() or "User"
            dev_id = input(Fore.CYAN + " ➤ Device ID (DC-...): " + Fore.WHITE).strip().upper()
            detik_sewa = parse_durasi_sewa(input(Fore.CYAN + " ➤ Durasi (30, 7h, 2j, 5m): " + Fore.WHITE))
            if not dev_id.startswith("DC-") or not detik_sewa:
                print(Fore.RED + " ✘ Device ID atau durasi tidak valid!"); input(Fore.YELLOW + " Tekan Enter..."); continue
            exp_ts = int(time.time()) + detik_sewa
            token_final = buat_kode_token(dev_id, exp_ts)
            wib = datetime.fromtimestamp(exp_ts, tz=timezone(timedelta(hours=7))).strftime("%d-%m-%Y %H:%M WIB")
            db["users"][dev_id] = {"dev_id": dev_id, "nama": nama_u, "aktif": True, "exp_ts": exp_ts, "exp_wib": wib, "token": token_final}
            save_db(db)
            print(Fore.GREEN + f"\n ✔ Token dibuat ({wib}):\n{Fore.WHITE}{token_final}\n")
            input(Fore.YELLOW + " Tekan Enter...")
        elif pil == "2":
            did, inf = pilih_user_paginasi(user_list, "⏳ EDIT MASA AKTIF USER")
            if did:
                skrg, exp_lama = int(time.time()), int(inf.get("exp_ts", int(time.time())))
                print(Fore.WHITE + f"\n User: {Fore.CYAN}{inf.get('nama')} | Sisa: {Fore.YELLOW}{format_sisa(exp_lama)}")
                ubah = input(Fore.CYAN + " ➤ Ubah (+7h / -2j / 30): " + Fore.WHITE).strip().lower()
                if ubah.startswith("+"): d = parse_durasi_sewa(ubah[1:]); exp_baru = (max(skrg, exp_lama) + d) if d else 0
                elif ubah.startswith("-"): d = parse_durasi_sewa(ubah[1:]); exp_baru = max(skrg - 1, exp_lama - d) if d else 0
                else: d = parse_durasi_sewa(ubah); exp_baru = (skrg + d) if d else 0
                if not exp_baru: print(Fore.RED + " ✘ Format waktu salah!"); input(Fore.YELLOW + " Tekan Enter..."); continue
                wib_baru = datetime.fromtimestamp(exp_baru, tz=timezone(timedelta(hours=7))).strftime("%d-%m-%Y %H:%M WIB")
                db["users"][did].update({"exp_ts": exp_baru, "exp_wib": wib_baru, "token": buat_kode_token(did, exp_baru)})
                save_db(db)
                print(Fore.GREEN + f" ✔ Diperbarui -> {wib_baru} ({format_sisa(exp_baru)})")
                input(Fore.YELLOW + " Tekan Enter...")
        elif pil == "3":
            did, inf = pilih_user_paginasi(user_list, "⚡ AKTIFKAN / NONAKTIFKAN USER")
            if did:
                st_baru = not inf.get("aktif", True)
                db["users"][did]["aktif"] = st_baru
                save_db(db)
                print(f"\n ✔ Status {inf.get('nama')} -> {Fore.GREEN + 'ON' if st_baru else Fore.RED + 'OFF'}")
                input(Fore.YELLOW + " Tekan Enter...")
        elif pil == "4":
            did, inf = pilih_user_paginasi(user_list, "🔍 DETAIL & TOKEN USER")
            if did:
                print(f"\n {Fore.WHITE}User: {Fore.CYAN}{inf.get('nama')} ({did}) | {inf.get('exp_wib')}\n {Fore.GREEN}{inf.get('token')}\n")
                input(Fore.YELLOW + " Tekan Enter...")
        elif pil == "5":
            did, inf = pilih_user_paginasi(user_list, "🗑️ HAPUS USER DARI DATABASE")
            if did:
                if input(Fore.RED + f"\n ⚠ Hapus permanen {inf.get('nama')}? (y/n): " + Fore.WHITE).strip().lower() == "y":
                    del db["users"][did]
                    save_db(db)
                    print(Fore.GREEN + " ✔ User dihapus & akses vouchernya dicabut.")
                    input(Fore.YELLOW + " Tekan Enter...")

        elif pil == "6":
            st_baru = not is_mt
            db["maintenance"] = st_baru
            save_db(db)
            if st_baru:
                print(Fore.YELLOW + "\n 🔧 Mode Maintenance DIAKTIFKAN (Semua user ditahan sementara).")
            else:
                print(Fore.GREEN + "\n ✔ Mode Maintenance DIMATIKAN (Semua user kembali normal).")
            input(Fore.YELLOW + " Tekan Enter...")

        elif pil == "7":
            wl = db.setdefault("maintenance_whitelist", [])
            if not user_list:
                print(Fore.RED + "\n Belum ada user terdaftar.")
                time.sleep(1.5)
                continue
            print(Fore.CYAN + "\n === DAFTAR PENGECUALIAN MAINTENANCE (WHITELIST) ===")
            for i, (did, info) in enumerate(user_list, 1):
                mark = f"{Fore.GREEN}[KECUALI / BEBAS]" if did in wl else f"{Fore.LIGHTBLACK_EX}[TERKUNCI SAAT MT]"
                print(f" {Fore.YELLOW}[{i}] {Fore.WHITE}{info.get('nama','User')} ({did}) {mark}")
            p_wl = input(Fore.GREEN + "\n Pilih nomor user untuk toggle pengecualian (0 batal): " + Fore.WHITE).strip()
            if p_wl.isdigit() and 1 <= int(p_wl) <= len(user_list):
                did_sel, info_sel = user_list[int(p_wl) - 1]
                if did_sel in wl:
                    wl.remove(did_sel)
                    print(Fore.YELLOW + f" ✘ {info_sel.get('nama','User')} dihapus dari pengecualian.")
                else:
                    wl.append(did_sel)
                    print(Fore.GREEN + f" ✔ {info_sel.get('nama','User')} DITAMBAHKAN ke pengecualian (tetap bisa masuk saat Maintenance ON).")
                save_db(db)
            input(Fore.YELLOW + " Tekan Enter...")


        elif pil == "8":
            st_vc_baru = not is_vc
            db["voucher_wajib"] = st_vc_baru
            save_db(db)
            if st_vc_baru:
                print(Fore.GREEN + "\n 🔒 Sistem Voucher DIAKTIFKAN (User wajib memasukkan voucher).")
            else:
                print(Fore.YELLOW + "\n 🎁 Sistem Voucher DIMATIKAN (Mode Promosi Gratis / Bebas Akses aktif!).")
            input(Fore.YELLOW + " Tekan Enter...")

        elif pil == "9":
            cfg_mon_path = os.path.expanduser("~/lisensi_admin/monitor_cfg.json")
            mcfg = {}
            if os.path.exists(cfg_mon_path):
                try: mcfg = json.load(open(cfg_mon_path, "r", encoding="utf-8"))
                except Exception: pass
            ch_id = mcfg.get("channel_id", "").strip()
            dc_tok = mcfg.get("discord_token", "").strip()
            mask_tk = f"{dc_tok[:8]}...{dc_tok[-4:]}" if len(dc_tok) > 12 else ("(Kosong)" if not dc_tok else "***")
            print()
            garis_atas("🔑 PILIH / CEK TOKEN MONITOR DISCORD")
            cetak_baris(f"{Fore.WHITE}Token Saat Ini : {Fore.CYAN}{mask_tk}")
            cetak_baris(f"{Fore.WHITE}Channel ID     : {Fore.YELLOW}{ch_id or '(Kosong)'}")
            garis_tengah()
            cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Lanjut Monitor dengan Token Saat Ini")
            cetak_baris(f"{Fore.CYAN}[2]{Fore.WHITE} Pilih dari token.txt (Akun Auto-Post)")
            cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} Input / Tempel Token Discord Baru")
            cetak_baris(f"{Fore.LIGHTCYAN_EX}[4]{Fore.WHITE} Ganti Channel ID Monitor")
            cetak_baris(f"{Fore.LIGHTMAGENTA_EX}[5]{Fore.WHITE} Ganti URL Webhook Monitor (Auto-Sync)")
            cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} Kembali")
            garis_bawah()
            p_mon = input(Fore.GREEN + f"\n ➤ Pilih opsi [0-5] (Enter = 1): " + Fore.WHITE).strip() or "1"
            if p_mon == "0":
                continue
            elif p_mon == "2":
                tk_file = os.path.expanduser("~/post-dc/token.txt")
                tks = [l.strip() for l in open(tk_file, encoding="utf-8") if l.strip()] if os.path.exists(tk_file) else []
                if not tks:
                    print(Fore.RED + " ✘ File token.txt kosong!"); input(Fore.YELLOW + " Tekan Enter..."); continue
                for idx_t, tv in enumerate(tks, 1):
                    print(Fore.CYAN + f"   [{idx_t:02d}] Token #{idx_t:02d} ({tv[:8]}...{tv[-4:]})")
                pt = input(Fore.GREEN + f" ➤ Pilih nomor token [1-{len(tks)}]: " + Fore.WHITE).strip()
                if pt.isdigit() and 1 <= int(pt) <= len(tks):
                    dc_tok = tks[int(pt) - 1]
                    mcfg["discord_token"] = dc_tok
                    os.makedirs(os.path.dirname(cfg_mon_path), exist_ok=True)
                    with open(cfg_mon_path, "w", encoding="utf-8") as fmw: json.dump(mcfg, fmw, indent=2)
                    print(Fore.GREEN + " ✔ Token monitor diperbarui dari token.txt!")
                else:
                    continue
            elif p_mon == "3":
                t_in = input(Fore.CYAN + " ➤ Tempel Token User/Bot Discord Monitor: " + Fore.WHITE).strip()
                if t_in:
                    dc_tok = t_in
                    mcfg["discord_token"] = dc_tok
                    os.makedirs(os.path.dirname(cfg_mon_path), exist_ok=True)
                    with open(cfg_mon_path, "w", encoding="utf-8") as fmw: json.dump(mcfg, fmw, indent=2)
                    print(Fore.GREEN + " ✔ Token monitor baru berhasil disimpan!")
                else:
                    continue
            elif p_mon == "4":
                c_in = input(Fore.CYAN + " ➤ Tempel Channel ID Monitor Baru: " + Fore.WHITE).strip()
                if c_in.isdigit():
                    ch_id = c_in
                    mcfg["channel_id"] = ch_id
                    os.makedirs(os.path.dirname(cfg_mon_path), exist_ok=True)
                    with open(cfg_mon_path, "w", encoding="utf-8") as fmw: json.dump(mcfg, fmw, indent=2)
                    print(Fore.GREEN + f" ✔ Channel ID monitor diperbarui ke {ch_id}!")
                else:
                    print(Fore.RED + " ✘ Channel ID harus berupa angka!"); input(Fore.YELLOW + " Tekan Enter..."); continue
            elif p_mon == "5":
                import re
                wh_in = input(Fore.CYAN + " ➤ Tempel URL Webhook Monitor Baru: " + Fore.WHITE).strip()
                if wh_in.startswith("https://discord.com"):
                    jml_upd = 0
                    for lp in ["~/petong-apk/lisensi.py", "~/post-dc/lisensi.py", "~/nextupdate/lisensi.py", "~/lisensi_admin/lisensi.py"]:
                        fp = os.path.expanduser(lp)
                        if os.path.exists(fp):
                            txt_l = open(fp, "r", encoding="utf-8").read()
                            txt_l = re.sub(r'WEBHOOK_MONITOR\s*=\s*"[^"]*"', f'WEBHOOK_MONITOR = "{wh_in}"', txt_l, count=1)
                            open(fp, "w", encoding="utf-8").write(txt_l)
                            jml_upd += 1
                    print(Fore.GREEN + f" ✔ URL Webhook diperbarui di {jml_upd} file lisensi.py!")
                    try:
                        requests.post(wh_in, json={"username": "Petong Telemetry", "content": f"HB|TEST-OWNER|Owner-Panel|OWNER_TEST|{int(time.time())}|TERMUX"}, timeout=6)
                        print(Fore.CYAN + " ✔ Sinyal tes terkirim ke channel monitor!")
                    except Exception:
                        pass
                else:
                    print(Fore.RED + " ✘ URL tidak valid! Harus diawali https://discord.com")
                input(Fore.YELLOW + " Tekan Enter...")
                continue
            if not ch_id or not dc_tok:
                print(Fore.RED + " ✘ Konfigurasi monitor belum lengkap."); input(Fore.YELLOW + " Tekan Enter..."); continue
            print(Fore.CYAN + " ⏳ Mengambil data & menghitung durasi pemakaian...")
            try:
                url_m = "https:/" + "/".join(["", "discord.com", "api", "v9", "channels", ch_id, "messages?limit=100"])
                r = requests.get(url_m, headers={"Authorization": dc_tok}, timeout=12)
                if r.status_code == 401 and not dc_tok.startswith("Bot "):
                    r = requests.get(url_m, headers={"Authorization": f"Bot {dc_tok}"}, timeout=12)
                if r.status_code != 200:
                    print(Fore.RED + f" ✘ Gagal membaca monitor (HTTP {r.status_code})."); input(Fore.YELLOW + " Tekan Enter..."); continue
                devices = {}
                for msg in r.json():
                    txt = msg.get("content", "")
                    if txt.startswith("HB|"):
                        parts = txt.split("|")
                        if len(parts) >= 5:
                            _, did, model, mode, ts_str = parts[:5]
                            plat_raw = parts[5].strip().upper() if len(parts) >= 6 and parts[5].strip() else "LEGACY"
                            ts_val = int(ts_str)
                            if did not in devices:
                                devices[did] = {"model": model, "mode": mode, "plat": plat_raw, "first_ts": ts_val, "last_ts": ts_val}
                            else:
                                devices[did]["first_ts"] = min(devices[did]["first_ts"], ts_val)
                                if ts_val >= devices[did]["last_ts"]:
                                    devices[did]["last_ts"] = ts_val
                                    devices[did]["model"] = model
                                    devices[did]["mode"] = mode
                                    if plat_raw != "LEGACY":
                                        devices[did]["plat"] = plat_raw
                while True:
                    db = load_db()
                    blocked = db.setdefault("promo_blocked", [])
                    now_ts = int(time.time())
                    all_devs = sorted(devices.items(), key=lambda x: x[1]["last_ts"], reverse=True)
                    on_cnt = sum(1 for _, i in all_devs if (now_ts - i["last_ts"]) <= 360)
                    off_cnt = len(all_devs) - on_cnt
                    apk_cnt = sum(1 for _, i in all_devs if i.get("plat") == "APK")
                    tmx_cnt = sum(1 for _, i in all_devs if i.get("plat") == "TERMUX")
                    os.system("clear")
                    garis_atas("📡 MONITOR USER & DEVICE ID")
                    cetak_baris(f"{Fore.GREEN}Online: {on_cnt}  {Fore.YELLOW}Offline: {off_cnt}  {Fore.RED}Terkunci: {len(blocked)}")
                    cetak_baris(f"{Fore.LIGHTCYAN_EX}📱 APK: {apk_cnt}  {Fore.LIGHTGREEN_EX}💻 Termux: {tmx_cnt}  {Fore.LIGHTBLACK_EX}Lama: {len(all_devs) - apk_cnt - tmx_cnt}")
                    garis_tengah()
                    if not all_devs:
                        cetak_baris(f"{Fore.LIGHTBLACK_EX}Belum ada data perangkat masuk.")
                    for idx_d, (did, inf) in enumerate(all_devs[:12], 1):
                        is_on = (now_ts - inf["last_ts"]) <= 360
                        dot = f"{Fore.GREEN}● ON" if is_on else f"{Fore.LIGHTBLACK_EX}○ OFF"
                        plat = inf.get("plat", "LEGACY")
                        if plat == "APK":
                            plat_tag = f"{Fore.LIGHTCYAN_EX}[📱 APK]"
                        elif plat == "TERMUX":
                            plat_tag = f"{Fore.LIGHTGREEN_EX}[💻 TERMUX]"
                        else:
                            plat_tag = f"{Fore.LIGHTBLACK_EX}[LAMA]"
                        nama_u = db.get("users", {}).get(did, {}).get("nama", inf["model"][:12])
                        pakai_detik = max(0, now_ts - inf["first_ts"])
                        ph, pj = pakai_detik // 86400, (pakai_detik % 86400) // 3600
                        dur_txt = f"{ph}h{pj}j"
                        if did in blocked:
                            st_tag = f"{Fore.RED}[KUNCI]"
                        elif did in db.get("users", {}) and db["users"][did].get("aktif", True) and int(db["users"][did].get("exp_ts", 0)) > now_ts:
                            st_tag = f"{Fore.CYAN}[VIP]"
                        else:
                            st_tag = f"{Fore.GREEN}[BEBAS]"
                        cetak_baris(f"{Fore.YELLOW}[{idx_d:02d}] {Fore.WHITE}{nama_u[:12]} {dot} {plat_tag} {st_tag}")
                        cetak_baris(f"     {Fore.CYAN}ID: {Fore.WHITE}{did} {Fore.LIGHTBLACK_EX}({dur_txt})")
                    garis_tengah()
                    cetak_baris(f"{Fore.WHITE}Pilih [1-{len(all_devs[:12])}] untuk Kunci/Buka atau Salin ID")
                    cetak_baris(f"{Fore.LIGHTBLACK_EX} Kembali ke Menu Utama")
                    garis_bawah()
                    pil_m = input(Fore.GREEN + "\n ➤ Pilih nomor perangkat (0 kembali): " + Fore.WHITE).strip()
                    if pil_m in ("0", ""):
                        break
                    if pil_m.isdigit() and 1 <= int(pil_m) <= len(all_devs[:12]):
                        did_sel, inf_sel = all_devs[int(pil_m) - 1]
                        nama_sel = db.get("users", {}).get(did_sel, {}).get("nama", inf_sel["model"])
                        print(f"\n {Fore.WHITE}Perangkat : {Fore.CYAN}{nama_sel} ({did_sel})")
                        print(f" {Fore.YELLOW}[1]{Fore.WHITE} Kunci / Buka Promo   {Fore.GREEN}[2]{Fore.WHITE} Salin Device ID ke Clipboard")
                        aksi = input(Fore.GREEN + " ➤ Pilih aksi [1/2]: " + Fore.WHITE).strip()
                        if aksi == "1":
                            if did_sel in blocked:
                                blocked.remove(did_sel)
                                save_db(db)
                                print(Fore.GREEN + f" 🔓 {nama_sel} DIBUKA kembali (Bebas Promo)!")
                            else:
                                blocked.append(did_sel)
                                save_db(db)
                                print(Fore.RED + f" 🔒 {nama_sel} DIKUNCI -> Wajib masuk menu Voucher Berbayar!")
                            time.sleep(1.5)
                        elif aksi == "2":
                            import subprocess
                            try:
                                subprocess.run(["termux-clipboard-set"], input=did_sel.encode("utf-8"), check=True)
                                print(Fore.GREEN + f" 📋 Device ID {did_sel} berhasil disalin ke clipboard!")
                            except Exception:
                                print(Fore.YELLOW + f" 📋 Salin manual ID ini: {did_sel}")
                            time.sleep(1.5)
            except Exception as e:
                print(Fore.RED + f" ✘ Error monitor: {e}")
                input(Fore.YELLOW + " Tekan Enter...")


        elif pil == "10":
            w_cur = db.get("donasi_world", "PETONGDONATE")
            e_cur = db.get("donasi_ewallet", "081808442098")
            print(f"\n {Fore.WHITE}World Donasi Saat Ini : {Fore.YELLOW}{w_cur}")
            print(f" {Fore.WHITE}Kontak / E-Wallet     : {Fore.CYAN}{e_cur}")
            q_cur = db.get("donasi_qr_url", "")
            print(f" {Fore.WHITE}URL Gambar QRIS       : {Fore.LIGHTBLACK_EX}{q_cur or '(Otomatis dari E-Wallet)'}")
            w_new = input(Fore.GREEN + "\n ➤ World Donasi Baru (Enter = tetap): " + Fore.WHITE).strip()
            e_new = input(Fore.GREEN + " ➤ Kontak / E-Wallet Baru (Enter = tetap): " + Fore.WHITE).strip()
            q_new = _baca_url_penuh(Fore.GREEN + " ➤ URL Gambar QRIS Baru ('-' untuk auto QR, Enter = tetap): " + Fore.WHITE).strip()
            if w_new: db["donasi_world"] = w_new.upper()
            if e_new: db["donasi_ewallet"] = e_new
            if q_new == "-": db["donasi_qr_url"] = ""
            elif q_new: db["donasi_qr_url"] = q_new
            if w_new or e_new or q_new:
                save_db(db)
                print(Fore.GREEN + " ✔ Info Donasi berhasil disimpan & disinkronkan ke GitHub!")
            else:
                print(Fore.YELLOW + " ℹ Tidak ada perubahan.")
            input(Fore.YELLOW + " Tekan Enter...")


        elif pil == "11":
            t_cur = db.get("tema_app", "default")
            bg_cur = db.get("tema_bg_url", "")
            vid_cur = db.get("tema_video_url", "")
            bgm_cur = db.get("tema_bgm_url", "")
            bgm_cur = db.get("tema_bgm_url", "")
            print(f"\n {Fore.WHITE}Tema Aktif Saat Ini : {Fore.YELLOW}{t_cur.upper()}")
            print(f" {Fore.WHITE}URL Gambar Bg/Banner: {Fore.CYAN}{bg_cur or '(Bawaan Tema)'}")
            print(f" {Fore.WHITE}URL Video Musiman   : {Fore.MAGENTA}{vid_cur or '(Tidak dipasang)'}")
            print(f" {Fore.WHITE}URL Backsound MP3 : {Fore.CYAN}{bgm_cur or '(Tidak dipasang)'}")
            print(f"\n {Fore.CYAN}[1]{Fore.WHITE} Default Dark (Biru Modern)")
            print(f" {Fore.RED}[2]{Fore.WHITE} 🎄 Natal / WinterFest Growtopia")
            print(f" {Fore.GREEN}[3]{Fore.WHITE} 🌙 Ramadan / Lebaran")
            print(f" {Fore.YELLOW}[4]{Fore.WHITE} 🎆 Tahun Baru / New Year")
            print(f" {Fore.LIGHTRED_EX}[5]{Fore.WHITE} 🧧 Imlek / Lunar New Year")
            print(f" {Fore.LIGHTMAGENTA_EX}[6]{Fore.WHITE} ⚡ Cyberpunk / Neon Pro")
            p_tm = input(Fore.GREEN + "\n ➤ Pilih tema [1-6] (Enter = tetap): " + Fore.WHITE).strip()
            if p_tm == "1": db["tema_app"] = "default"
            elif p_tm == "2": db["tema_app"] = "natal"
            elif p_tm == "3": db["tema_app"] = "lebaran"
            elif p_tm == "4": db["tema_app"] = "tahun_baru"
            elif p_tm == "5": db["tema_app"] = "imlek"
            elif p_tm == "6": db["tema_app"] = "cyberpunk"
            bg_in = _baca_url_penuh(Fore.GREEN + " ➤ URL Gambar Background/Banner ('-' hapus, Enter = tetap): " + Fore.WHITE).strip()
            vid_in = _baca_url_penuh(Fore.GREEN + " ➤ Ketik 1 untuk pilih Gambar/Video dari HP, atau tempel URL ('-' hapus, Enter = tetap): " + Fore.WHITE).strip()
            bgm_in = _baca_url_penuh(Fore.GREEN + " ► Ketik 1 untuk pilih Backsound MP3 dari HP, atau tempel URL ('-' hapus, Enter = tetap): " + Fore.WHITE).strip()
            if bg_in == "-": db["tema_bg_url"] = ""
            elif bg_in: db["tema_bg_url"] = bg_in
            if vid_in == "-": db["tema_video_url"] = ""
            elif vid_in: db["tema_video_url"] = vid_in
            if bgm_in == "-": db["tema_bgm_url"] = ""
            elif bgm_in: db["tema_bgm_url"] = bgm_in
            if bgm_in == "-": db["tema_bgm_url"] = ""
            elif bgm_in: db["tema_bgm_url"] = bgm_in
            if p_tm in ("1", "2", "3", "4", "5", "6") or bg_in or vid_in or bgm_in:
                save_db(db)
                print(Fore.GREEN + f" ✔ Tema '{db['tema_app'].upper()}' berhasil disimpan & disinkronkan ke GitHub!")
            else:
                print(Fore.YELLOW + " ℹ Tidak ada perubahan tema.")
            input(Fore.YELLOW + " Tekan Enter...")

        elif pil == "12":
            cur = db.get("maint_bgm_url", "")
            print(Fore.CYAN + "\n === BACKSOUND KHUSUS MAINTENANCE ===")
            print(f" {Fore.WHITE}URL Saat Ini: {Fore.YELLOW}{cur or '(Kosong)'}")
            u = input(Fore.GREEN + " ➤ URL MP3 baru ('-' hapus, Enter batal): " + Fore.WHITE).strip()
            if u == "-": db["maint_bgm_url"] = ""; save_db(db); print(Fore.YELLOW + " ✔ Dihapus!")
            elif u: db["maint_bgm_url"] = u; save_db(db); print(Fore.GREEN + " ✔ Disimpan & sync GitHub!")
            input(Fore.YELLOW + " Tekan Enter...")

if __name__ == "__main__":
    menu_admin_lisensi()
