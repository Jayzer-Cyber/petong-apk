from ui_input import input_menyatu, reset_frame_input
exp_ts = None
import subprocess
import threading
import time
from utils import format_waktu
import json
import os
import sys
from colorama import Fore
from utils import bersihkan_layar, tampilkan_banner


def _hitung_lebar_visual(t):
    import re, unicodedata
    c = re.sub(r'\033\[[0-9;]*m', '', t)
    w = 0
    for x in c:
        if unicodedata.combining(x) or x == '\ufe0f':
            continue
        w += 2 if unicodedata.east_asian_width(x) in ('W', 'F') else 1
    return w


def garis_atas(judul):
    sisa = max(0, 48 - _hitung_lebar_visual(judul))
    print(Fore.CYAN + "╔══════════════════════════════════════════════════╗")
    print(Fore.CYAN + "║ " + Fore.YELLOW + judul + (" " * sisa) + Fore.CYAN + " ║")
    print(Fore.CYAN + "╠══════════════════════════════════════════════════╣")


def garis_tengah():
    print(Fore.CYAN + "╟──────────────────────────────────────────────────╢")


def garis_bawah():
    print(Fore.CYAN + "╚══════════════════════════════════════════════════╝")


def cetak_baris(teks, panjang_asli=0):
    sisa = max(0, 48 - _hitung_lebar_visual(teks))
    print(Fore.CYAN + "║ " + teks + (" " * sisa) + Fore.CYAN + " ║")


def terapkan_default_aman(cfg):
    defaults = {
        "waktu_jeda": 30,
        "auto_jitter": True,
        "auto_variasi_pesan": True,
        "hapus_pesan_lama": False,
        "smart_clean": True,
        "human_break_aktif": True,
        "human_break_min_pesan": 10,
        "human_break_max_pesan": 15,
        "human_break_min_detik": 120,
        "human_break_max_detik": 240,
        "autoreply_dm_aktif": False,
        "auto_fix_format": True,
        "autofix_max_baris": 9,
        "autofix_pemisah": "|",
        "autofix_simpan_file": False,
        "autofix_max_retry": 1
    }
    diubah = False
    for k, v in defaults.items():
        if k not in cfg:
            cfg[k] = v
            diubah = True
    return diubah

def pastikan_file():
    os.makedirs("pesan", exist_ok=True)
    if not os.path.exists("token.txt"):
        open("token.txt", "w", encoding="utf-8").close()
    if not os.path.exists("config.json"):
        json.dump({"waktu_jeda": 15, "channels": {}}, open("config.json", "w", encoding="utf-8"), indent=2)


def input_multibaris():
    import sys, termios
    print(Fore.CYAN + "\n┌─ Ketik isi pesan Anda di bawah ini ──────────────┐")
    print(Fore.GREEN + "│ Ketik 's' di baris baru + Enter untuk SIMPAN     │")
    print(Fore.RED + "│ Ketik 'd' di baris baru + Enter untuk BATAL      │")
    print(Fore.CYAN + "└──────────────────────────────────────────────────┘\n")
    sys.stdout.flush()

    fd = None
    old_attr = None
    try:
        fd = sys.stdin.fileno()
        old_attr = termios.tcgetattr(fd)
        new_attr = termios.tcgetattr(fd)
        new_attr[3] |= (termios.ECHO | termios.ICANON)
        termios.tcsetattr(fd, termios.TCSADRAIN, new_attr)
    except Exception:
        pass

    baris = []
    try:
        while True:
            try:
                x = input()
                perintah = x.strip().lower()
                if perintah == "s":
                    return "\n".join(baris).strip()
                if perintah == "d":
                    return None
                baris.append(x)
            except EOFError:
                return None
    finally:
        if fd is not None and old_attr is not None:
            try:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_attr)
            except Exception:
                pass


_CACHE_STATUS_TOKEN = {}

def _cek_validitas_token_discord(tok_str, paksa=False):
    import requests
    from safety_guard import buat_headers_aman, get_session, is_token_terkunci, is_token_cooldown
    skrg = time.time()
    terkunci, alasan_kunci = is_token_terkunci(tok_str)
    if terkunci:
        lbl = f"⚠ {alasan_kunci}"
        return (f"{Fore.YELLOW}{lbl}", lbl)
    cd, sisa_cd = is_token_cooldown(tok_str)
    if cd:
        lbl = f"⏳ COOLDOWN ({sisa_cd}d)"
        return (f"{Fore.YELLOW}{lbl}", lbl)
    if not paksa and tok_str in _CACHE_STATUS_TOKEN:
        ts_c, hasil_c = _CACHE_STATUS_TOKEN[tok_str]
        if skrg - ts_c < 300 and "⚠" not in hasil_c[1]:
            return hasil_c
    hdr = buat_headers_aman(tok_str)
    res = None
    for _ in range(2):
        try:
            r = get_session(tok_str).get("https://discord.com" + "/api/v9/users/@me", headers=hdr, timeout=2.5)
            if r.status_code == 200:
                data = r.json()
                uname = data.get("username", "OK")[:12]
                verified = data.get("verified", True)
                flags = int(data.get("flags", 0))
                if flags & (1 << 20):
                    res = (f"{Fore.RED}✘ FLAGGED SPAM (@{uname})", f"✘ FLAGGED SPAM (@{uname})")
                elif not verified:
                    res = (f"{Fore.YELLOW}⚠ UNVERIFIED (@{uname})", f"⚠ UNVERIFIED (@{uname})")
                else:
                    res = (f"{Fore.GREEN}✔ AKTIF (@{uname})", f"✔ AKTIF (@{uname})")
            elif r.status_code == 401:
                res = (f"{Fore.RED}✘ EXPIRED / BANNED (401)", "✘ EXPIRED / BANNED (401)")
            elif r.status_code == 403:
                try:
                    err_j = r.json()
                    kode = err_j.get("code", 403)
                    if kode == 40002:
                        res = (f"{Fore.YELLOW}⚠ VERIF EMAIL/HP (40002)", "⚠ VERIF EMAIL/HP (40002)")
                    elif "captcha_key" in err_j or kode in (40003, 20026):
                        res = (f"{Fore.YELLOW}⚠ LOCKED / CAPTCHA", "⚠ LOCKED / CAPTCHA")
                    else:
                        res = (f"{Fore.YELLOW}⚠ LOCKED (403:{kode})", f"⚠ LOCKED (403:{kode})")
                except Exception:
                    res = (f"{Fore.YELLOW}⚠ LOCKED (403)", "⚠ LOCKED (403)")
            else:
                res = (f"{Fore.YELLOW}⚠ HTTP {r.status_code}", f"⚠ HTTP {r.status_code}")
            break
        except requests.exceptions.Timeout:
            res = (f"{Fore.YELLOW}⚠ TIMEOUT", "⚠ TIMEOUT")
        except Exception as _e:
            _nm = type(_e).__name__[:10]
            res = (f"{Fore.YELLOW}⚠ ERR:{_nm}", f"⚠ ERR:{_nm}")
        time.sleep(0.5)
    if len(_CACHE_STATUS_TOKEN) > 30:
        _CACHE_STATUS_TOKEN.clear()
    _CACHE_STATUS_TOKEN[tok_str] = (skrg, res)
    return res

def menu_token():
    while True:
        bersihkan_layar()
        tampilkan_banner()
        tokens = [l.strip() for l in open("token.txt", encoding="utf-8") if l.strip()] if os.path.exists("token.txt") else []

        garis_atas(f"🔑 KELOLA TOKEN DISCORD ({len(tokens)} Tersimpan)")
        if tokens:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=min(3, len(tokens))) as _ex:
                hasil_cek_list = list(_ex.map(_cek_validitas_token_discord, tokens))
            for i, (t, (st_warna, st_plain)) in enumerate(zip(tokens, hasil_cek_list), 1):
                sensor = f"{t[:8]}...{t[-4:]}" if len(t) > 12 else "***"
                txt = f"{Fore.GREEN}[#{i:02d}]{Fore.WHITE} {sensor} {st_warna}"
                cetak_baris(txt, 7 + len(sensor) + _hitung_lebar_visual(st_plain))
        else:
            cetak_baris(Fore.RED + "Belum ada token tersimpan di token.txt", 38)

        garis_tengah()
        cetak_baris(f"{Fore.YELLOW}[1]{Fore.WHITE} Tambah Token Baru", 21)
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} Hapus Token Tertentu", 24)
        cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} Reset / Hapus Semua Token", 29)
        cetak_baris(f"{Fore.GREEN}[4]{Fore.WHITE} Atur Token Digunakan di Channel Mana", 40)
        cetak_baris(f"{Fore.CYAN}[5]{Fore.WHITE} Refresh Cek Status Token", 28)
        cetak_baris(f"{Fore.GREEN}[0]{Fore.WHITE} \u2b05\ufe0f  Kembali ke Menu Utama", 29)
        garis_bawah()

        stop_timer = threading.Event()
        if globals().get("exp_ts") or locals().get("exp_ts"):
            def _update_countdown():
                while not stop_timer.wait(1.0):
                    _cek_kunci_sewa_habis(exp_ts)
                    sisa_txt = format_sisa_sewa(exp_ts, time.time())
                    plain_baris = f"⏳ Sisa Sewa: {sisa_txt}"
                    spasi_kanan = max(0, 48 - len(plain_baris))
                    baris_baru = f"{Fore.CYAN}║ {Fore.WHITE}⏳ Sisa Sewa: {Fore.CYAN}{sisa_txt}{' ' * spasi_kanan}{Fore.CYAN} ║"
                    # Simpan posisi kursor, naik 9 baris ke baris Sisa Sewa, cetak ulang, lalu kembalikan kursor
                    sys.stdout.write(f"\033[s\033[9A\r{baris_baru}\033[u")
                    sys.stdout.flush()
            threading.Thread(target=_update_countdown, daemon=True).start()

        try:
            p = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-5]: ", lanjut_frame=False).strip()
        finally:
            stop_timer.set()
        _cek_kunci_sewa_habis(exp_ts)
        if p == "1":
            t = input_menyatu(Fore.CYAN + "➤ Masukkan Token Discord: " + Fore.WHITE).strip()
            if t:
                open("token.txt", "a", encoding="utf-8").write(t + "\n")
                print(Fore.GREEN + " ✔ Token berhasil ditambahkan!")
            else:
                print(Fore.RED + " ✘ Token kosong, dibatalkan.")
            input(Fore.YELLOW + " Tekan Enter untuk lanjut...")
        elif p == "2" and tokens:
            n = input(Fore.CYAN + f"\n ➤ Nomor token yang dihapus [1-{len(tokens)}]: " + Fore.WHITE).strip()
            if n.isdigit() and 1 <= int(n) <= len(tokens):
                idx_hps = int(n)
                tokens.pop(idx_hps - 1)
                open("token.txt", "w", encoding="utf-8").write("\n".join(tokens) + ("\n" if tokens else ""))
                if os.path.exists("config.json"):
                    try:
                        cfg_tk = json.load(open("config.json", encoding="utf-8"))
                        diubah = 0
                        def _geser_tk(t_val):
                            t_int = int(t_val)
                            if t_int > idx_hps:
                                return t_int - 1
                            elif t_int == idx_hps:
                                return 0
                            return t_int
                        for inf_c in cfg_tk.get("channels", {}).values():
                            if not isinstance(inf_c, dict):
                                continue
                            raw_t = inf_c.get("token_ke", 1)
                            if isinstance(raw_t, list):
                                baru_t = sorted(list({_geser_tk(x) for x in raw_t}))
                                baru_t = [x for x in baru_t if x > 0] or [0]
                                baru_val = baru_t[0] if len(baru_t) == 1 else baru_t
                            elif isinstance(raw_t, str):
                                parts = [x.strip() for x in raw_t.split(",") if x.strip().isdigit()]
                                baru_t = sorted(list({_geser_tk(x) for x in parts}))
                                baru_t = [x for x in baru_t if x > 0] or [0]
                                baru_val = baru_t[0] if len(baru_t) == 1 else baru_t
                            else:
                                baru_val = _geser_tk(raw_t)
                            if baru_val != raw_t:
                                inf_c["token_ke"] = baru_val
                                diubah += 1
                        with open("config.json", "w", encoding="utf-8") as _fc:
                            json.dump(cfg_tk, _fc, indent=2)
                    except Exception:
                        diubah = 0
                else:
                    diubah = 0
                print(Fore.GREEN + f" ✔ Token #{idx_hps:02d} berhasil dihapus!")
                if diubah > 0:
                    print(Fore.YELLOW + f" ↻ {diubah} pemetaan channel otomatis disesuaikan ke nomor token baru!")
            else:
                print(Fore.RED + " ✘ Nomor token tidak valid.")
            input(Fore.YELLOW + " Tekan Enter untuk lanjut...")
        elif p == "3":
            if input(Fore.RED + "\n ➤ Yakin hapus SEMUA token? (y/n): " + Fore.WHITE).lower() == "y":
                open("token.txt", "w", encoding="utf-8").close()
                if os.path.exists("config.json"):
                    try:
                        cfg_rst = json.load(open("config.json", encoding="utf-8"))
                        for inf_c in cfg_rst.get("channels", {}).values():
                            if isinstance(inf_c, dict):
                                inf_c["token_ke"] = 0
                        with open("config.json", "w", encoding="utf-8") as _fr:
                            json.dump(cfg_rst, _fr, indent=2)
                    except Exception:
                        pass
                print(Fore.GREEN + " ✔ Semua token & pemetaan channel telah dikosongkan!")
                input(Fore.YELLOW + " Tekan Enter untuk lanjut...")
        elif p == "4" and tokens:
            from ui_pesan import SRV_NEMO, SRV_IHEMO
            print()
            garis_atas("🌐 PILIH SERVER UNTUK PEMETAAN TOKEN")
            cetak_baris(f"{Fore.CYAN}[1]{Fore.WHITE} 🦖 The Lost Nemo Saja", 27)
            cetak_baris(f"{Fore.CYAN}[2]{Fore.WHITE} 🦉 iHemo's Legacy Saja", 27)
            cetak_baris(f"{Fore.CYAN}[3]{Fore.WHITE} 🌐 Semua Server (Nemo + iHemo)", 36)
            cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} ❌ Batal", 12)
            garis_bawah()
            _p_tk_srv = input_menyatu(Fore.GREEN + "➤ Pilih server [0-3] (Default 3): " + Fore.WHITE, lanjut_frame=False).strip()
            if _p_tk_srv == "0":
                continue
            cfg = json.load(open("config.json", encoding="utf-8"))
            _all_chs = sorted(cfg.get("channels", {}).items(), key=lambda x: x[1].get("file", ""))
            if _p_tk_srv == "1":
                chs = [(k, v) for k, v in _all_chs if v.get("file", "").startswith(("01_", SRV_NEMO))]
            elif _p_tk_srv == "2":
                chs = [(k, v) for k, v in _all_chs if v.get("file", "").startswith(("02_", SRV_IHEMO))]
            else:
                chs = _all_chs
            bersihkan_layar()
            tampilkan_banner()
            garis_atas("🎯 PEMETAAN TOKEN KE CHANNEL")
            import unicodedata, re
            def _vlen(s):
                s = re.sub(r"\x1b\[[0-9;]*m", "", s)
                w = 0
                for ch in s:
                    if unicodedata.category(ch) in ("Mn", "Me", "Cf") or ord(ch) in (0xFE0E, 0xFE0F, 0x200D):
                        continue
                    w += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
                return w
            def _vpad(s, target):
                out, w = [], 0
                for ch in s:
                    if unicodedata.category(ch) in ("Mn", "Me", "Cf") or ord(ch) in (0xFE0E, 0xFE0F, 0x200D):
                        out.append(ch)
                        continue
                    cw = 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
                    if w + cw > target:
                        break
                    out.append(ch)
                    w += cw
                return "".join(out) + (" " * (target - w))
            # Kelompokkan channel berdasarkan ID aslinya agar duplikat tampil menyatu sebagai T#02,01
            grup_ch = {}
            for k_raw, inf_raw in chs:
                cid_murni = next(iter(str(k_raw).split(":")))
                raw_t = inf_raw.get("token_ke", 1)
                t_list = [int(x) for x in raw_t] if isinstance(raw_t, list) else [int(raw_t)]
                if cid_murni not in grup_ch:
                    grup_ch[cid_murni] = {"inf": inf_raw, "tokens": list(t_list), "keys": [str(k_raw)]}
                else:
                    for t_item in t_list:
                        if t_item not in grup_ch[cid_murni]["tokens"]:
                            grup_ch[cid_murni]["tokens"].append(t_item)
                    grup_ch[cid_murni]["keys"].append(str(k_raw))
            chs_grup = list(grup_ch.items())

            def _fmt_item(idx, data_g):
                inf = data_g["inf"]
                raw = inf["file"].split("/")[-1].replace(".txt", "").replace("buy-sell-", "")
                _tks_all = [int(x) for x in data_g["tokens"]]
                if any(x > 0 for x in _tks_all):
                    if len(_tks_all) <= 2:
                        _lbl = ",".join(f"{x:02d}" for x in _tks_all)
                    else:
                        _lbl = f"{_tks_all[0]:02d}+({len(_tks_all)-1})"
                    _tk_str = f"T#{_lbl}"
                    _warna_tk = Fore.YELLOW if 0 in _tks_all else Fore.GREEN
                else:
                    _tk_str = "T#00"
                    _warna_tk = Fore.RED
                _lebar_nama = max(5, 14 - len(_tk_str))
                nama = _vpad(raw, _lebar_nama)
                return f"{Fore.CYAN}[{idx:03d}]{Fore.WHITE}{nama} {_warna_tk}{_tk_str}"

            half = (len(chs_grup) + 1) // 2
            for row in range(half):
                _, g1 = chs_grup[row]
                k1 = _fmt_item(row + 1, g1)
                if row + half < len(chs_grup):
                    _, g2 = chs_grup[row + half]
                    k2 = _fmt_item(row + half + 1, g2)
                    line = f"{k1} {Fore.CYAN}│{Fore.WHITE} {k2}"
                    cetak_baris(line, _vlen(line))
                else:
                    cetak_baris(k1, _vlen(k1))
            garis_tengah()
            nt = input_menyatu(Fore.GREEN + f"➤ Pilih Token (1 atau 1,2) [1-{len(tokens)}]: " + Fore.WHITE, lanjut_frame=True).strip()
            tk_pilih = sorted(list({int(x.strip()) for x in nt.split(",") if x.strip().isdigit() and 1 <= int(x.strip()) <= len(tokens)}))
            _sn_blk = set(_ambil_token_terdaftar_sniper())
            _kena_sn = sorted(set(tk_pilih).intersection(_sn_blk))
            if _kena_sn:
                print()
                garis_atas("⚠️  TOKEN SUDAH DIPAKAI VEND SNIPER")
                cetak_baris(f"{Fore.RED}✘ Token #{','.join(str(x) for x in _kena_sn)} sedang digunakan Vend Sniper!")
                cetak_baris(f"{Fore.YELLOW}ℹ Kosongkan di Vend Sniper dulu atau pakai token lain.")
                garis_bawah()
                time.sleep(2.2)
                continue
            pc = input_menyatu(Fore.CYAN + f"➤ Nomor Channel (1-{len(chs_grup)} / a = semua): " + Fore.WHITE, lanjut_frame=True).strip().upper()
            if tk_pilih:
                idxs = list(range(len(chs_grup))) if pc in ("A", "SEMUA") else [int(x) - 1 for x in pc.split(",") if x.strip().isdigit() and 0 < int(x) <= len(chs_grup)]
                if idxs:
                    jml_dup_baru = 0
                    jml_aktif = 0
                    for i in idxs:
                        cid_murni, data_g = chs_grup[i]
                        inf_utama = data_g["inf"]
                        file_utama = inf_utama.get("file", "")
                        base_no_ext = file_utama[:-4] if file_utama.endswith(".txt") else file_utama

                        k_kosong = None
                        for k_cek in data_g["keys"]:
                            val_cek = cfg["channels"].get(k_cek, {}).get("token_ke", 1)
                            if val_cek == 0 or val_cek == [0]:
                                k_kosong = k_cek
                                break

                        if len(tk_pilih) == 1:
                            tk_tunggal = tk_pilih[0]
                            k_utama = data_g['keys'][0]
                            cfg['channels'][k_utama]['token_ke'] = tk_tunggal
                            for k_extra in data_g['keys'][1:]:
                                cfg['channels'].pop(k_extra, None)
                            jml_aktif += 1
                            continue
                        for tk_n in tk_pilih:
                            if tk_n in data_g["tokens"]:
                                jml_aktif += 1
                                continue
                            if k_kosong is not None:
                                cfg["channels"][k_kosong]["token_ke"] = tk_n
                                data_g["tokens"] = [tk_n if x == 0 else x for x in data_g["tokens"]]
                                k_kosong = None
                                jml_aktif += 1
                                continue
                            # Auto-duplikasi file utama untuk token baru ini
                            file_dup = f"{base_no_ext}_tk{tk_n}.txt"
                            fp_utama = os.path.join("pesan", file_utama)
                            fp_dup = os.path.join("pesan", file_dup)
                            os.makedirs(os.path.dirname(fp_dup), exist_ok=True)
                            if not os.path.exists(fp_dup):
                                isi_asal = open(fp_utama, encoding="utf-8").read() if os.path.exists(fp_utama) else ""
                                open(fp_dup, "w", encoding="utf-8").write(isi_asal)
                            k_baru = f"{cid_murni}:{file_dup}"
                            cfg["channels"][k_baru] = {
                                "file": file_dup,
                                "token_ke": tk_n,
                                "jeda": inf_utama.get("jeda", 300)
                            }
                            jml_dup_baru += 1

                    with open("config.json", "w", encoding="utf-8") as _f:
                        json.dump(cfg, _f, indent=2)
                    lbl_simpan = ",".join(f"{x:02d}" for x in tk_pilih)
                    print()
                    garis_atas("✅ PEMETAAN & AUTO-DUPLIKASI BERHASIL")
                    cetak_baris(f"{Fore.GREEN}✔ Token #{lbl_simpan} diterapkan ke {len(idxs)} channel")
                    if jml_dup_baru > 0:
                        cetak_baris(f"{Fore.YELLOW}📑 Auto-duplikasi dibuat: {jml_dup_baru} file baru")
                        cetak_baris(f"{Fore.WHITE}ℹ Edit pesan file *_tkX.txt di Menu [3].")
                    garis_bawah()
                else:
                    print()
                    garis_atas("⚠️  INPUT TIDAK VALID")
                    cetak_baris(f"{Fore.RED}✘ Nomor channel tidak valid.")
                    garis_bawah()
            else:
                print()
                garis_atas("⚠️  INPUT TIDAK VALID")
                cetak_baris(f"{Fore.RED}✘ Nomor token tidak valid.")
                garis_bawah()
            input_menyatu(Fore.YELLOW + "➤ Tekan Enter untuk lanjut...", lanjut_frame=False)
        elif p == "11":
            from catcher import menu_catcher
            menu_catcher()
        elif p == "0":
            break


def _parse_jeda_input(raw):
    import re
    raw = raw.strip().lower()
    if not raw:
        return None
    if raw == "d":
        return 300
    if raw.isdigit():
        return int(raw)
    cocok = re.findall(r'(\d+)\s*([jmd])', raw)
    if not cocok or "".join(a + b for a, b in cocok) != re.sub(r'\s+', '', raw):
        return None
    total = 0
    for angka, satuan in cocok:
        n = int(angka)
        if satuan == "j":
            total += n * 3600
        elif satuan == "m":
            total += n * 60
        elif satuan == "d":
            total += n
    return total if total >= 0 else None


def _format_durasi_teks(detik):
    j, sisa = divmod(detik, 3600)
    m, d = divmod(sisa, 60)
    bagian = []
    if j: bagian.append(f"{j}j")
    if m: bagian.append(f"{m}m")
    if d or not bagian: bagian.append(f"{d}d")
    return " ".join(bagian)


def _kotak_konfirmasi(teks, warna=Fore.RED):
    import ui_input
    print()
    print(Fore.CYAN + "╔══════════════════════════════════════════════════╗")
    cetak_baris(f"{warna}{teks}")
    garis_bawah()
    ui_input._SESI_AKTIF = True
    input_menyatu(f"{Fore.YELLOW}➤ Tekan Enter untuk lanjut...", lanjut_frame=True)
    reset_frame_input()


def _input_batal_2x(prompt):
    import re, sys
    kosong = 0
    p_bersih = re.sub(r'[\r\n]+\s*', '', prompt).replace(" ➤ ", "➤ ")
    while True:
        if kosong == 0:
            val = input_menyatu(p_bersih, lanjut_frame=False).strip()
        else:
            sys.stdout.write("\033[3A\r\033[J")
            sys.stdout.flush()
            val = input_menyatu(f"{Fore.YELLOW}⚠ Enter 1x lagi=BATAL | {Fore.GREEN}➤ Isi: ", lanjut_frame=False).strip()

        if val == "":
            kosong += 1
            if kosong >= 2:
                sys.stdout.write("\033[3A\r\033[J")
                sys.stdout.flush()
                return None
        else:
            return val


def atur_jeda_kategori_atau_semua(cfg, kats):
    sys.stdout.write("\033[4A\033[J")
    sys.stdout.flush()
    garis_atas("⏱️  PENGATURAN WAKTU JEDA (COOLDOWN)")
    cetak_baris(f"{Fore.CYAN}[a]{Fore.WHITE} Terapkan ke {Fore.GREEN}SEMUA File{Fore.WHITE} (Semua Kategori)")
    cetak_baris(f"{Fore.CYAN}[s]{Fore.WHITE} Terapkan ke {Fore.YELLOW}SUB-KATEGORI{Fore.WHITE} Tertentu")
    garis_tengah()
    cetak_baris(f"{Fore.YELLOW}💡 Tekan Enter 2x berturut-turut untuk BATAL")
    garis_bawah()

    mode = _input_batal_2x(Fore.GREEN + "\n ➤ Pilih mode [a/s]: " + Fore.WHITE)
    if mode is None:
        _kotak_konfirmasi("✘ Pengaturan jeda dibatalkan.", Fore.RED)
        return
    mode = mode.lower()
    if mode not in ("a", "s"):
        _kotak_konfirmasi("✘ Pilihan tidak valid (gunakan 'a' atau 's').", Fore.RED)
        return

    target_prefix = None
    target_file = None

    if mode == "s":
        sys.stdout.write("\033[4A\033[J")
        sys.stdout.flush()
        no_kat = _input_batal_2x(Fore.CYAN + f"➤ Pilih nomor kategori [1-{len(kats)}]: " + Fore.WHITE)
        if no_kat is None:
            _kotak_konfirmasi("✘ Dibatalkan.", Fore.RED)
            return
        if not (no_kat.isdigit() and 1 <= int(no_kat) <= len(kats)):
            _kotak_konfirmasi("✘ Nomor kategori tidak valid.", Fore.RED)
            return

        kat_dir = kats[int(no_kat) - 1]["dir"]
        dp = os.path.join("pesan", kat_dir)
        txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")]) if os.path.exists(dp) else []
        if not txts:
            _kotak_konfirmasi("✘ Tidak ada file di kategori ini.", Fore.RED)
            return

        bersihkan_layar()
        tampilkan_banner()
        garis_atas(f"📂 SUB-KATEGORI: {kat_dir[:31]}")
        cetak_baris(f"{Fore.GREEN} SEMUA file dalam kategori ini")
        _chs_map = cfg.get("channels", {})
        for idx, fn in enumerate(txts, 1):
            nama_sub = fn.replace(".txt", "")
            _rel_sub = f"{kat_dir}/{fn}"
            _ch_list = [v for v in _chs_map.values() if v.get("file") == _rel_sub]
            _jml_ch = len(_ch_list)
            if _jml_ch > 0:
                _jd_sub = _format_durasi_teks(int(_ch_list[0].get("jeda", 0)))
                _badge_col = f"{Fore.GREEN}[{_jml_ch} CH | {_jd_sub}]"
                _badge_plain = f"[{_jml_ch} CH | {_jd_sub}]"
            else:
                _badge_col = f"{Fore.RED}[0 CH]"
                _badge_plain = "[0 CH]"
            from ui_pesan import vw as _vw_sub, trunc as _trunc_sub
            _sisa_nm = max(10, 48 - 5 - len(_badge_plain) - 1)
            _nm_potong = _trunc_sub(nama_sub, _sisa_nm)
            _sp_kanan = " " * max(1, 48 - (5 + _vw_sub(_nm_potong) + len(_badge_plain)))
            cetak_baris(f"{Fore.CYAN}[{idx:02d}]{Fore.WHITE} {_nm_potong}{_sp_kanan}{_badge_col}")
        garis_bawah()

        no_sub = _input_batal_2x(Fore.CYAN + f"\n ➤ Pilih nomor sub-kategori [0-{len(txts)}]: " + Fore.WHITE)
        if no_sub is None:
            _kotak_konfirmasi("✘ Dibatalkan.", Fore.RED)
            return
        if not (no_sub.isdigit() and 0 <= int(no_sub) <= len(txts)):
            _kotak_konfirmasi("✘ Nomor sub-kategori tidak valid.", Fore.RED)
            return

        if int(no_sub) == 0:
            target_prefix = kat_dir + "/"
        else:
            target_file = f"{kat_dir}/{txts[int(no_sub) - 1]}"

    _jeda_list = []
    for _inf in cfg.get("channels", {}).values():
        _fr = _inf.get("file", "")
        if mode == "a" or (target_prefix and _fr.startswith(target_prefix)) or (target_file and _fr == target_file):
            _jeda_list.append(int(_inf.get("jeda", 0)))
    if not _jeda_list:
        _info_jeda_skrg = f"{Fore.RED}Belum ada CH terhubung"
    else:
        _j_min, _j_max = min(_jeda_list), max(_jeda_list)
        if _j_min == _j_max:
            _info_jeda_skrg = f"{Fore.GREEN}{_format_durasi_teks(_j_min)}"
        else:
            _info_jeda_skrg = f"{Fore.YELLOW}{_format_durasi_teks(_j_min)} - {_format_durasi_teks(_j_max)} (Beragam)"

    bersihkan_layar()
    tampilkan_banner()
    garis_atas("⌨️  JEDA TAMBAHAN (+ SLOWMODE DISCORD)")
    cetak_baris(f"{Fore.WHITE}Jeda aktif saat ini: {_info_jeda_skrg}")
    cetak_baris(f"{Fore.CYAN}────────────────────────────────────────────────")
    cetak_baris(f"{Fore.WHITE}Format: {Fore.CYAN}2j{Fore.WHITE} (jam), {Fore.CYAN}5m{Fore.WHITE} (mnt), {Fore.CYAN}20d{Fore.WHITE} (dtk), {Fore.YELLOW}0{Fore.WHITE} (Nol)")
    cetak_baris(f"{Fore.CYAN}────────────────────────────────────────────────")
    cetak_baris(f"{Fore.LIGHTYELLOW_EX}💡 Saran Ideal Jeda File:")
    cetak_baris(f"{Fore.WHITE}• Ch. Slowmode DC 2 Jam : cukup {Fore.GREEN}15d - 30d")
    cetak_baris(f"{Fore.WHITE}• Ch. Tanpa Slowmode DC : pasang {Fore.YELLOW}3m - 5m")
    cetak_baris(f"{Fore.CYAN}────────────────────────────────────────────────")
    cetak_baris(f"{Fore.YELLOW}↩ Tekan Enter 2x berturut-turut untuk BATAL")
    garis_bawah()

    jd_raw = _input_batal_2x(Fore.GREEN + "\n ➤ Masukkan waktu jeda baru: " + Fore.WHITE)
    if jd_raw is None:
        _kotak_konfirmasi("✘ Pengaturan jeda dibatalkan.", Fore.RED)
        return

    jd_val = _parse_jeda_input(jd_raw)
    if jd_val is None or jd_val < 0:
        _kotak_konfirmasi("✘ Format waktu jeda tidak valid.", Fore.RED)
        return

    ubah = 0
    for inf in cfg.get("channels", {}).values():
        f_rel = inf.get("file", "")
        if mode == "a":
            inf["jeda"] = jd_val
            ubah += 1
        elif target_prefix and f_rel.startswith(target_prefix):
            inf["jeda"] = jd_val
            ubah += 1
        elif target_file and f_rel == target_file:
            inf["jeda"] = jd_val
            ubah += 1

    json.dump(cfg, open("config.json", "w", encoding="utf-8"), indent=2)
    durasi_rapi = _format_durasi_teks(jd_val)
    _kotak_konfirmasi(f"✔ Jeda diperbarui: +{durasi_rapi} + Slowmode DC ({ubah} CH)", Fore.GREEN)


def _parse_pilihan_nomor(raw, maksimal):
    import re
    raw = raw.strip()
    if not raw:
        return None
    hasil = set()
    # Satukan rentang berspasi seperti "2 - 5" menjadi "2-5"
    norm = re.sub(r'\s*-\s*', '-', raw)
    # Pisahkan berdasarkan koma atau spasi
    potongan = [x.strip() for x in re.split(r'[,\s]+', norm) if x.strip()]
    if not potongan:
        return None
    for item in potongan:
        if '-' in item:
            bag = item.split('-')
            if len(bag) != 2 or not bag.isdigit() or not bag.isdigit():
                return None
            awal, akhir = int(bag), int(bag)
            if awal > akhir or awal < 1 or akhir > maksimal:
                return None
            hasil.update(range(awal, akhir + 1))
        elif item.isdigit():
            n = int(item)
            if n < 1 or n > maksimal:
                return None
            hasil.add(n)
        else:
            return None
    return sorted(hasil) if hasil else None


def atur_jeda_dalam_subkategori(cfg, kat_dir):
    import re
    dp = os.path.join("pesan", kat_dir)
    txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")]) if os.path.exists(dp) else []
    if not txts:
        print(Fore.RED + " ✘ Tidak ada file di kategori ini.")
        input(Fore.YELLOW + " Tekan Enter...")
        return

    nama_kat_bersih = re.sub(r'^\d+[_\-\s]*', '', kat_dir).strip()

    while True:
        cfg = json.load(open("config.json", encoding="utf-8"))
        bersihkan_layar()
        tampilkan_banner()

        garis_atas(f"⏱️  ATUR JEDA: {nama_kat_bersih[:34]}")
        for idx, fn in enumerate(txts, 1):
            rel_f = f"{kat_dir}/{fn}"
            jeda_list = [inf.get("jeda", 300) for inf in cfg.get("channels", {}).values() if inf.get("file") == rel_f]
            if jeda_list:
                jd_unik = sorted(set(jeda_list))
                teks_jd = "/".join(_format_durasi_teks(x) for x in jd_unik)
                badge = f"{Fore.GREEN}[Jeda: {teks_jd}]{Fore.WHITE}"
            else:
                badge = f"{Fore.RED}[No ChID]{Fore.WHITE}"

            nama_sub = re.sub(r'^\d+[_\-\s]*', '', os.path.splitext(fn)[0]).strip()
            sisa_nama = max(10, 42 - _hitung_lebar_visual(badge))
            nama_potong = nama_sub[:sisa_nama]
            kiri = f"{Fore.CYAN}[{idx:02d}]{Fore.WHITE} {nama_potong}"
            spasi_tengah = " " * max(1, 48 - _hitung_lebar_visual(kiri) - _hitung_lebar_visual(badge))
            cetak_baris(f"{kiri}{spasi_tengah}{badge}")

        garis_tengah()
        cetak_baris(f"{Fore.CYAN}[1-{len(txts)}]{Fore.WHITE} Pilih satu / banyak (cth: {Fore.GREEN}1 3 6{Fore.WHITE}, {Fore.GREEN}2-5{Fore.WHITE})")
        cetak_baris(f"{Fore.GREEN}[a]{Fore.WHITE}   Terapkan ke {Fore.GREEN}SEMUA{Fore.WHITE} file di kategori ini")
        cetak_baris(f"{Fore.YELLOW}💡 Tekan Enter 2x berturut-turut untuk KEMBALI")
        garis_bawah()

        pil = _input_batal_2x(Fore.GREEN + f"\n ➤ Pilih nomor [1-{len(txts)}] atau [a]: " + Fore.WHITE)
        if pil is None:
            return

        target_files = set()
        if pil.lower() == "a":
            for fn in txts:
                target_files.add(f"{kat_dir}/{fn}")
        else:
            indeks_terpilih = _parse_pilihan_nomor(pil, len(txts))
            if not indeks_terpilih:
                _kotak_konfirmasi(f"✘ Pilihan tidak valid! Gunakan 1-{len(txts)}, 2-5, atau [a].", Fore.RED)
                continue
            for idx in indeks_terpilih:
                target_files.add(f"{kat_dir}/{txts[idx - 1]}")

        print()
        garis_atas("⌨️  JEDA TAMBAHAN (+ SLOWMODE DISCORD)")
        cetak_baris(f"{Fore.WHITE}Format: {Fore.CYAN}2j{Fore.WHITE} (jam), {Fore.CYAN}5m{Fore.WHITE} (mnt), {Fore.CYAN}20d{Fore.WHITE} (dtk), {Fore.YELLOW}0{Fore.WHITE} (Nol)")
        cetak_baris(f"{Fore.CYAN}────────────────────────────────────────────────")
        cetak_baris(f"{Fore.LIGHTYELLOW_EX}💡 Saran Ideal Jeda File:")
        cetak_baris(f"{Fore.WHITE}• Ch. Slowmode DC 2 Jam : cukup {Fore.GREEN}15d - 30d")
        cetak_baris(f"{Fore.WHITE}• Ch. Tanpa Slowmode DC : pasang {Fore.YELLOW}3m - 5m")
        cetak_baris(f"{Fore.CYAN}────────────────────────────────────────────────")
        cetak_baris(f"{Fore.YELLOW}↩ Tekan Enter 2x berturut-turut untuk KEMBALI")
        garis_bawah()

        jd_raw = _input_batal_2x(Fore.GREEN + "\n ➤ Masukkan waktu jeda baru: " + Fore.WHITE)
        if jd_raw is None:
            continue

        jd_val = _parse_jeda_input(jd_raw)
        if jd_val is None or jd_val < 0:
            _kotak_konfirmasi("✘ Format waktu jeda tidak valid.", Fore.RED)
            continue

        ubah = 0
        for inf in cfg.get("channels", {}).values():
            if inf.get("file", "") in target_files:
                inf["jeda"] = jd_val
                ubah += 1

        json.dump(cfg, open("config.json", "w", encoding="utf-8"), indent=2)
        print(Fore.GREEN + f" ✔ Berhasil! Jeda tambahan diatur ke +{_format_durasi_teks(jd_val)} + Slowmode DC ({ubah} channel).")
        time.sleep(1.2)


def menu_edit_format_variasi(cfg):
    default_fmt = {
        "head_world": "⚡ **{TAG} {PROMO} AT {WORLD} !!** ⚡",
        "foot_world": "🚪 **{LOC} {WORLD}**",
        "head_dm": "⚡ **{TAG} {PROMO} !!** ⚡",
        "foot_dm": "📩 **{DM} @{USER}**",
        "tag_sell": "WTS|SELL|JUAL",
        "promo_sell": "FAST|CHEAP|MURAH",
        "loc_sell": "SELL AT|WTS IN|VEND AT",
        "dm_list": "PM|DM|MSG",
    }
    while True:
        fmt = {**default_fmt, **cfg.get("format_variasi", {})}
        bersihkan_layar()
        tampilkan_banner()
        garis_atas("✨ EDITOR FORMAT AUTO VARIASI PESAN")
        cetak_baris(f"{Fore.YELLOW}Kode Otomatis (Placeholder):")
        cetak_baris(f"{Fore.CYAN}{{TAG}}  {{PROMO}}  {{LOC}}  {{DM}}  {{WORLD}}  {{USER}}")
        garis_tengah()
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Header World : {Fore.CYAN}{fmt['head_world'][:28]}")
        cetak_baris(f"{Fore.GREEN}[2]{Fore.WHITE} Footer World : {Fore.CYAN}{fmt['foot_world'][:28]}")
        cetak_baris(f"{Fore.GREEN}[3]{Fore.WHITE} Header DM    : {Fore.CYAN}{fmt['head_dm'][:28]}")
        cetak_baris(f"{Fore.GREEN}[4]{Fore.WHITE} Footer DM    : {Fore.CYAN}{fmt['foot_dm'][:28]}")
        cetak_baris(f"{Fore.GREEN}[5]{Fore.WHITE} Kata Tag     : {Fore.YELLOW}{fmt['tag_sell'][:28]}")
        cetak_baris(f"{Fore.GREEN}[6]{Fore.WHITE} Kata Promo   : {Fore.YELLOW}{fmt['promo_sell'][:28]}")
        cetak_baris(f"{Fore.GREEN}[7]{Fore.WHITE} Kata Loc     : {Fore.YELLOW}{fmt['loc_sell'][:28]}")
        cetak_baris(f"{Fore.GREEN}[8]{Fore.WHITE} Kata DM      : {Fore.YELLOW}{fmt['dm_list'][:28]}")
        garis_tengah()
        cetak_baris(f"{Fore.LIGHTRED_EX}[9]{Fore.WHITE} 🔄 Reset ke Format Bawaan")
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} 🔙 Kembali")
        garis_bawah()

        pil = input_menyatu(Fore.GREEN + "➤ Pilih bagian yang ingin diedit [0-9]: ", lanjut_frame=False).strip()
        if pil == "0" or not pil:
            break
        elif pil == "9":
            cfg["format_variasi"] = dict(default_fmt)
            json.dump(cfg, open("config.json", "w", encoding="utf-8"), indent=2)
            print(Fore.GREEN + " ✔ Format variasi dikembalikan ke bawaan!")
            time.sleep(1.2)
        elif pil in ("1", "2", "3", "4", "5", "6", "7", "8"):
            map_key = {
                "1": ("head_world", "Header Saat Ada World"),
                "2": ("foot_world", "Footer Saat Ada World"),
                "3": ("head_dm", "Header Saat Tanpa World (DM)"),
                "4": ("foot_dm", "Footer Saat Tanpa World (DM)"),
                "5": ("tag_sell", "Daftar Kata Tag (pisahkan dengan |)"),
                "6": ("promo_sell", "Daftar Kata Promo (pisahkan dengan |)"),
                "7": ("loc_sell", "Daftar Kata Loc (pisahkan dengan |)"),
                "8": ("dm_list", "Daftar Kata DM (pisahkan dengan |)"),
            }
            k_target, lbl_target = map_key[pil]
            print(Fore.CYAN + f"\n Format saat ini: {Fore.WHITE}{fmt[k_target]}")
            baru_val = input(Fore.GREEN + f" ➤ Masukkan {lbl_target} baru (kosong = batal): " + Fore.WHITE).strip()
            if baru_val:
                fmt[k_target] = baru_val
                cfg["format_variasi"] = fmt
                json.dump(cfg, open("config.json", "w", encoding="utf-8"), indent=2)
                print(Fore.GREEN + f" ✔ {lbl_target} berhasil disimpan!")
                time.sleep(1.2)

def menu_pesan():
    from ui_pesan import tampilkan_menu_kelola_pesan
    while True:
        cfg = json.load(open("config.json", encoding="utf-8"))
        p, target = tampilkan_menu_kelola_pesan(banner_func=tampilkan_banner, folder_pesan="pesan")
        if p == "0":
            break
        elif p == "j_global":
            atur_jeda_kategori_atau_semua(cfg, target)
        elif p == "5_kat" and target:
            atur_jeda_dalam_subkategori(cfg, target)
        elif p == "d_global":
            from dup_cleaner import bersihkan_duplikat_global
            bersihkan_duplikat_global(cfg)
        elif p == "6_dup" and target:
            from dup_cleaner import hapus_duplikat_kategori
            hapus_duplikat_kategori(cfg, target)
        elif p == "7_var":
            menu_edit_format_variasi(cfg)
        elif p == "1" and target:
            fn = input(Fore.CYAN + f"\n ➤ Nama file baru di {target}: " + Fore.WHITE).strip()
            if not fn: continue
            if not fn.endswith(".txt"): fn += ".txt"
            isi = input_multibaris()
            if isi is None: continue
            fp = os.path.join("pesan", target, fn)
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, "w", encoding="utf-8").write(isi + "\n" if isi else "")
            print(Fore.GREEN + f" ✔ '{fn}' disimpan!")
            input(Fore.YELLOW + " Tekan Enter...")
        elif p in ("2", "3", "4", "5", "6") and target:
            ft = os.path.join("pesan", target)
            if p == "2":
                if os.path.exists(ft):
                    print(Fore.YELLOW + "\n--- Isi Saat Ini ---")
                    print(Fore.WHITE + open(ft, encoding="utf-8").read().strip())
                isi = input_multibaris()
                if isi is not None:
                    os.makedirs(os.path.dirname(ft), exist_ok=True)
                    open(ft, "w", encoding="utf-8").write(isi + "\n" if isi else "")
                    print(Fore.GREEN + " ✔ Isi pesan diperbarui!")
                input(Fore.YELLOW + " Tekan Enter...")
            elif p == "3":
                os.makedirs(os.path.dirname(ft), exist_ok=True)
                open(ft, "w", encoding="utf-8").close()
                print(Fore.GREEN + " ✔ Isi file dikosongkan!")
                input(Fore.YELLOW + " Tekan Enter...")
            elif p == "4":
                menu_kelola_channel_id(cfg)
            elif p == "6":
                nm_hps = os.path.basename(target)
                if len(nm_hps) > 30:
                    nm_hps = nm_hps[:27] + "..."
                print()
                garis_atas("🗑️  KONFIRMASI HAPUS FILE")
                cetak_baris(f"{Fore.WHITE}Target : {Fore.YELLOW}{nm_hps}")
                cetak_baris(f"{Fore.RED}Channel ID terkait juga akan dibersihkan.")
                garis_bawah()
                yakin = input_menyatu(Fore.RED + "➤ Yakin hapus file ini? (y/n): " + Fore.WHITE, lanjut_frame=False).strip().lower()
                if yakin == "y":
                    if os.path.exists(ft):
                        os.remove(ft)
                    cfg["channels"] = {k: v for k, v in cfg.get("channels", {}).items() if v.get("file") != target}
                    with open("config.json", "w", encoding="utf-8") as _f:
                        json.dump(cfg, _f, indent=2)
                    print()
                    garis_atas("✅ FILE BERHASIL DIHAPUS")
                    cetak_baris(f"{Fore.GREEN}✔ '{nm_hps}' & pemetaan ID dihapus.")
                    garis_bawah()
                    time.sleep(1.4)
        elif p == "8":
            cfg["smart_clean"] = not bool(cfg.get("smart_clean", False))
            open("config.json", "w", encoding="utf-8").write(json.dumps(cfg, indent=2, ensure_ascii=False))
            print(Fore.GREEN + f"\n[✓] Anti-Double Post (Smart Clean): {'ON' if cfg['smart_clean'] else 'OFF'}")
            time.sleep(1.2)
        elif p == "9":
                def _info_box_dup(judul, baris1, baris2=None):
                    print()
                    garis_atas(judul)
                    cetak_baris(baris1)
                    if baris2:
                        cetak_baris(baris2)
                    garis_bawah()
                    time.sleep(1.8)

                tokens_list = [l.strip() for l in open("token.txt", encoding="utf-8") if l.strip()] if os.path.exists("token.txt") else []
                if len(tokens_list) < 2:
                    _info_box_dup("⚠️  DUPLIKAT TOKEN GAGAL", f"{Fore.RED}✘ Minimal harus ada 2 token di token.txt!")
                    continue
                ch_asal = [(k, v) for k, v in cfg.get("channels", {}).items() if v.get("file") == target]
                if not ch_asal:
                    _info_box_dup("⚠️  DUPLIKAT TOKEN GAGAL", f"{Fore.RED}✘ File ini belum memiliki Channel ID!")
                    continue

                cid_set = {next(iter(k.split(":"))) for k, _ in ch_asal}
                tk_terpakai = set()
                for k_all, v_all in cfg.get("channels", {}).items():
                    if next(iter(k_all.split(":"))) in cid_set:
                        raw_t = v_all.get("token_ke", 1)
                        if isinstance(raw_t, list):
                            tk_terpakai.update(int(x) for x in raw_t)
                        else:
                            tk_terpakai.add(int(raw_t))

                if len(tk_terpakai) >= len(tokens_list):
                    _info_box_dup("⚠️  TOKEN SUDAH PENUH", f"{Fore.RED}✘ Semua token sudah terpakai pada", f"{Fore.RED}  channel di file ini!")
                    continue

                bersihkan_layar()
                tampilkan_banner()
                reset_frame_input()
                garis_atas("📑 PILIH TOKEN UNTUK DUPLIKAT PESAN")
                cetak_baris(f"{Fore.WHITE}File Asal: {Fore.CYAN}{os.path.basename(target)}")
                garis_tengah()
                for idx_t, tk_val in enumerate(tokens_list, 1):
                    pot = tk_val[:8] + "..." + tk_val[-5:] if len(tk_val) > 15 else "***"
                    if idx_t in tk_terpakai:
                        cetak_baris(f"{Fore.CYAN}[{idx_t}]{Fore.WHITE} Token #{idx_t} ({Fore.YELLOW}{pot}{Fore.WHITE}) {Fore.RED}[SUDAH DIPAKAI]")
                    else:
                        cetak_baris(f"{Fore.CYAN}[{idx_t}]{Fore.WHITE} Token #{idx_t} ({Fore.YELLOW}{pot}{Fore.WHITE}) {Fore.GREEN}[TERSEDIA]")
                garis_bawah()

                tk_str = input_menyatu(Fore.GREEN + f"➤ Pilih Token Tersedia [1-{len(tokens_list)}] (0 batal): " + Fore.WHITE, lanjut_frame=False).strip()
                if tk_str == "0" or not tk_str:
                    continue
                if not (tk_str.isdigit() and 1 <= int(tk_str) <= len(tokens_list)):
                    print(Fore.RED + " ✘ Nomor token tidak valid!")
                    time.sleep(1.2)
                    continue
                tk_baru = int(tk_str)
                if tk_baru in tk_terpakai:
                    print(Fore.RED + f" ✘ Token #{tk_baru} sudah digunakan pada channel ini! Pilih token lain.")
                    time.sleep(1.8)
                    continue

                base_no_ext = target[:-4] if target.endswith(".txt") else target
                target_baru = f"{base_no_ext}_tk{tk_baru}.txt"
                ft_asal = os.path.join("pesan", target)
                ft_baru = os.path.join("pesan", target_baru)
                os.makedirs(os.path.dirname(ft_baru), exist_ok=True)
                if not os.path.exists(ft_baru):
                    isi_awal = open(ft_asal, encoding="utf-8").read() if os.path.exists(ft_asal) else ""
                    open(ft_baru, "w", encoding="utf-8").close()

                jml_dup = 0
                for k_lama, v_lama in ch_asal:
                    cid_asli = next(iter(k_lama.split(":")))
                    k_baru = f"{cid_asli}:{target_baru}"
                    cfg["channels"][k_baru] = {
                        "file": target_baru,
                        "token_ke": tk_baru,
                        "jeda": v_lama.get("jeda", 300)
                    }
                    jml_dup += 1
                with open("config.json", "w", encoding="utf-8") as _f:
                    json.dump(cfg, _f, indent=2)
                nm_baru_pendek = os.path.basename(target_baru)
                if len(nm_baru_pendek) > 26:
                    nm_baru_pendek = nm_baru_pendek[:23] + "..."
                print()
                garis_atas("✅ DUPLIKAT TOKEN BERHASIL")
                cetak_baris(f"{Fore.GREEN}✔ {jml_dup} Channel ID disalin ke Token #{tk_baru}")
                cetak_baris(f"{Fore.WHITE}File Baru : {Fore.CYAN}{nm_baru_pendek}")
                garis_tengah()
                cetak_baris(f"{Fore.YELLOW}ℹ Gunakan menu [" + "2" + f"] Edit Isi Pesan untuk")
                cetak_baris(f"{Fore.YELLOW}  mengisi pesan khusus Token #{tk_baru}.")
                garis_bawah()
                input_menyatu(Fore.YELLOW + "➤ Tekan Enter untuk lanjut...", lanjut_frame=False)

def _cek_kunci_sewa_habis(exp_ts):
    if exp_ts and time.time() >= exp_ts:
        bersihkan_layar()
        tampilkan_banner()
        garis_atas("⛔ MASA SEWA LISENSI HABIS")
        cetak_baris(f"{Fore.LIGHTRED_EX}Waktu sewa voucher Anda telah berakhir!")
        cetak_baris(f"{Fore.WHITE}Silakan hubungi Admin untuk perpanjangan.")
        garis_bawah()
        os._exit(0)


_LAST_MENU_SRV_CHECK = 0

def _cek_status_server_menu():
    global _LAST_MENU_SRV_CHECK
    if time.time() - _LAST_MENU_SRV_CHECK < 60:
        return
    _LAST_MENU_SRV_CHECK = time.time()
    try:
        from lisensi import dapatkan_device_id, cek_server_dan_exp, tampilkan_layar_maintenance, KONTAK_ADMIN
        ok_srv, msg_srv, _ = cek_server_dan_exp(dapatkan_device_id(), 0)
        if not ok_srv:
            from bg_state import BG_STATE, pulihkan_mode_terminal
            BG_STATE["stop_event"].set()
            BG_STATE["aktif"] = False
            BG_STATE["layar_auto"] = False
            pulihkan_mode_terminal()
            if msg_srv == "MAINTENANCE_AKTIF":
                tampilkan_layar_maintenance()
            else:
                os.system("clear")
                garis_atas("⛔ AKSES DINONAKTIFKAN OLEH ADMIN")
                cetak_baris(f"{Fore.WHITE}Status lisensi Anda sedang OFF sementara.")
                cetak_baris(f"{Fore.WHITE}Voucher lama Anda tetap tersimpan aman.")
                cetak_baris(f"{Fore.YELLOW}Hubungi Admin: {KONTAK_ADMIN[:31]}")
                garis_bawah()
                os._exit(0)
    except Exception:
        pass

def menu_backup_restore():
    import zipfile
    from datetime import datetime
    from ui_pesan import vw as _vw_br, trunc as _trunc_br

    dir_lokal = os.path.join(os.getcwd(), "backup")
    dir_sd = "/sdcard/Download"
    os.makedirs(dir_lokal, exist_ok=True)

    while True:
        bersihkan_layar()
        tampilkan_banner()
        garis_atas("💾 BACKUP & RESTORE DATA KONFIGURASI")
        cetak_baris(f"{Fore.WHITE}Data: {Fore.CYAN}config.json{Fore.WHITE}, {Fore.CYAN}token.txt{Fore.WHITE}, & folder {Fore.CYAN}pesan/")
        garis_tengah()
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} 📦 Buat Backup Sekarang (.zip)")
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} ♻️  Pulihkan Data dari File Backup (.zip)")
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} 🔙 Kembali ke Menu Utama")
        garis_bawah()

        pil = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-2]: ", lanjut_frame=False).strip()
        if pil == "0" or not pil:
            break
        elif pil == "1":
            ts = datetime.now().strftime("%d%m%Y_%H%M%S")
            nama_zip = f"Backup_PetongDC_{ts}.zip"
            path_lokal = os.path.join(dir_lokal, nama_zip)
            jml_file = 0
            try:
                with zipfile.ZipFile(path_lokal, "w", zipfile.ZIP_DEFLATED) as zf:
                    for fn in ("config.json", "token.txt"):
                        if os.path.exists(fn):
                            zf.write(fn, arcname=fn)
                            jml_file += 1
                    if os.path.exists("pesan"):
                        for root, _, files in os.walk("pesan"):
                            for f_item in files:
                                full_p = os.path.join(root, f_item)
                                rel_p = os.path.relpath(full_p, ".")
                                zf.write(full_p, arcname=rel_p)
                                jml_file += 1
                tersalin_sd = False
                if os.path.isdir(dir_sd) and os.access(dir_sd, os.W_OK):
                    try:
                        shutil.copy2(path_lokal, os.path.join(dir_sd, nama_zip))
                        tersalin_sd = True
                    except Exception:
                        pass

                print()
                garis_atas("✅ BACKUP BERHASIL DIBUAT")
                cetak_baris(f"{Fore.WHITE}File : {Fore.GREEN}{nama_zip}")
                cetak_baris(f"{Fore.WHITE}Total: {Fore.CYAN}{jml_file} file{Fore.WHITE} diarsipkan")
                if tersalin_sd:
                    cetak_baris(f"{Fore.WHITE}Lokasi: {Fore.YELLOW}/sdcard/Download/{nama_zip[:22]}...")
                else:
                    cetak_baris(f"{Fore.WHITE}Lokasi: {Fore.YELLOW}~/post-dc/backup/{nama_zip[:20]}...")
                garis_bawah()
            except Exception as e:
                print(Fore.RED + f" ✘ Gagal membuat backup: {e}")
            input(Fore.YELLOW + "\n Tekan Enter untuk kembali...")

        elif pil == "2":
            kandidat = {}
            for folder_cek, label_lok in ((dir_sd, "Download"), (dir_lokal, "Lokal")):
                if os.path.isdir(folder_cek):
                    try:
                        for fn in os.listdir(folder_cek):
                            if fn.startswith("Backup_PetongDC_") and fn.endswith(".zip"):
                                full_z = os.path.join(folder_cek, fn)
                                if fn not in kandidat:
                                    kandidat[fn] = (full_z, label_lok, os.path.getmtime(full_z))
                    except Exception:
                        pass

            daftar_zip = sorted(kandidat.items(), key=lambda x: x[1][2], reverse=True)
            bersihkan_layar()
            tampilkan_banner()
            garis_atas("♻️  PILIH FILE BACKUP UNTUK DIPULIHKAN")
            if not daftar_zip:
                cetak_baris(f"{Fore.RED}Tidak ditemukan file Backup_PetongDC_*.zip!")
                cetak_baris(f"{Fore.WHITE}Taruh file backup di {Fore.CYAN}/sdcard/Download/{Fore.WHITE} atau {Fore.CYAN}backup/")
                garis_bawah()
                input(Fore.YELLOW + "\n Tekan Enter untuk kembali...")
                continue

            for idx_z, (fn_z, (_, lbl_z, _)) in enumerate(daftar_zip, 1):
                tag_z = f"[{lbl_z}]"
                sisa_z = max(12, 48 - 5 - len(tag_z) - 1)
                nm_z = _trunc_br(fn_z, sisa_z)
                sp_z = " " * max(1, 48 - (5 + _vw_br(nm_z) + len(tag_z)))
                cetak_baris(f"{Fore.CYAN}[{idx_z:02d}]{Fore.WHITE} {nm_z}{sp_z}{Fore.YELLOW}{tag_z}")
            garis_tengah()
            cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} Batal")
            garis_bawah()

            p_zip = input_menyatu(Fore.GREEN + f"➤ Pilih nomor backup [0-{len(daftar_zip)}]: ", lanjut_frame=False).strip()
            if p_zip.isdigit() and 1 <= int(p_zip) <= len(daftar_zip):
                fn_pilih, (path_pilih, _, _) = daftar_zip[int(p_zip) - 1]
                konf = input(Fore.YELLOW + f" ⚠️  Timpa config & pesan saat ini dengan {fn_pilih}? [y/n]: " + Fore.WHITE).strip().lower()
                if konf == "y":
                    try:
                        with zipfile.ZipFile(path_pilih, "r") as zf:
                            for member in zf.namelist():
                                if member in ("config.json", "token.txt") or member.startswith("pesan/"):
                                    if ".." not in member and not member.startswith("/"):
                                        zf.extract(member, ".")
                        print(Fore.GREEN + f" ✔ Data berhasil dipulihkan dari {fn_pilih}!")
                    except Exception as e:
                        print(Fore.RED + f" ✘ Gagal memulihkan data: {e}")
                else:
                    print(Fore.YELLOW + " ✘ Pemulihan dibatalkan.")
                time.sleep(1.5)

def tampilkan_menu_awal():
    pastikan_file()
    from bg_state import BG_STATE
    while True:
        bersihkan_layar()
        tampilkan_banner()
        jml_t = len([l for l in open("token.txt", encoding="utf-8") if l.strip()])
        cfg = json.load(open("config.json", encoding="utf-8"))
        jml_c = len(cfg.get("channels", {}))
        delay = cfg.get("waktu_jeda", 15)

        garis_atas("⚡ PANEL KONTROL AUTO-POST DISCORD")
        status_str = f"Token: {jml_t} Akun  |  Channel: {jml_c}  |  Delay: {delay}d"
        status_col = f"{Fore.WHITE}Token: {Fore.GREEN}{jml_t} Akun{Fore.WHITE}  |  Channel: {Fore.GREEN}{jml_c}{Fore.WHITE}  |  Delay: {Fore.YELLOW}{delay}d"
        cetak_baris(status_col, len(status_str))
        try:
            from lisensi import ambil_exp_timestamp, format_sisa_sewa
            exp_ts = ambil_exp_timestamp()
        except Exception:
            exp_ts = None

        if globals().get("exp_ts") or locals().get("exp_ts"):
            _cek_kunci_sewa_habis(exp_ts)
            teks_sewa_awal = format_sisa_sewa(exp_ts, time.time())
            sewa_plain = f"⏳ Sisa Sewa: {teks_sewa_awal}"
            sewa_col = f"{Fore.WHITE}⏳ Sisa Sewa: {Fore.CYAN}{teks_sewa_awal}"
        else:
            sewa_plain = "⏳ Lisensi: Mode Owner (Unlimited)"
            sewa_col = f"{Fore.WHITE}⏳ Lisensi: {Fore.GREEN}Mode Owner (Unlimited)"
        cetak_baris(sewa_col, len(sewa_plain))
        garis_tengah()
        if BG_STATE["aktif"]:
            cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} 🖥️  Kembali ke Layar Proses Auto-Post", 42)
            cetak_baris(f"{Fore.LIGHTRED_EX}[X]{Fore.WHITE} 🛑 Hentikan Proses Auto-Post", 33)
        else:
            cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} 🚀 Mulai Jalankan Auto-Post", 31)
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} 🔑 Kelola Token & Pemetaan Channel", 38)
        cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} 📝 Kelola File & Isi Pesan (.txt)", 37)
        _d_val = int(delay)
        _w_dly = Fore.RED if _d_val < 15 else (Fore.YELLOW if _d_val <= 24 else Fore.GREEN)
        cetak_baris(f"{Fore.YELLOW}[4]{Fore.WHITE} ⏱️  Atur Waktu Delay Antar Pesan {_w_dly}({delay}d){Fore.WHITE}", 40)
        st_hps = f"{Fore.GREEN}ON" if cfg.get("hapus_pesan_lama", False) else f"{Fore.RED}OFF"
        st_hps_plain = "ON" if cfg.get("hapus_pesan_lama", False) else "OFF"
        st_jit = f"{Fore.GREEN}ON" if cfg.get("auto_jitter", True) else f"{Fore.RED}OFF"
        st_jit_plain = "ON" if cfg.get("auto_jitter", True) else "OFF"
        cetak_baris(f"{Fore.YELLOW}[5]{Fore.WHITE} 🎲 Auto-Jitter Acak (+1..5d) : {st_jit}", 35 + len(st_jit_plain))
        st_var = f"{Fore.GREEN}ON" if cfg.get("auto_variasi_pesan", True) else f"{Fore.RED}OFF"
        st_var_plain = "ON" if cfg.get("auto_variasi_pesan", True) else "OFF"
        cetak_baris(f"{Fore.YELLOW}[6]{Fore.WHITE} 🔄 Auto Variasi Pesan (Spintax) : {st_var}", 36 + len(st_var_plain))
        cetak_baris(f"{Fore.YELLOW}[7]{Fore.WHITE} \U0001f5d1\ufe0f  Auto Hapus Pesan Lama : {st_hps}", 31 + len(st_hps_plain))
        _sc_on = bool(cfg.get("smart_clean", False))
        _sc_lbl = f"{Fore.GREEN}ON" if _sc_on else f"{Fore.RED}OFF"
        _sc_pln = "ON" if _sc_on else "OFF"
        cetak_baris(f"{Fore.YELLOW}[8]{Fore.WHITE} 🛡️  Anti-Double Post : {_sc_lbl}", 31 + len(_sc_pln))
        cetak_baris(f"{Fore.CYAN}[9]{Fore.WHITE} 🔍 Vend Finder (Cari Harga & World)", 40)
        cetak_baris(f"{Fore.YELLOW}[10]{Fore.WHITE} 💾 Backup & Restore Data (.zip)", 36)
        try:
            from catcher import CATCHER_STATE as _CS
            _c_on = bool(_CS.get("aktif"))
        except Exception:
            _c_on = False
        try:
            from sniper_radar import SNIPER_STATE as _SS
            _s_on = bool(_SS.get("aktif") and not _SS["stop_event"].is_set())
        except Exception:
            _s_on = False
        _c_lbl = f"{Fore.GREEN}ON" if _c_on else f"{Fore.RED}OFF"
        _c_pln = "ON" if _c_on else "OFF"
        _s_lbl = f"{Fore.GREEN}ON" if _s_on else f"{Fore.RED}OFF"
        _s_pln = "ON" if _s_on else "OFF"
        cetak_baris(f"{Fore.MAGENTA}[11]{Fore.WHITE} 🎣 Auto Catcher (Role/GA) : {_c_lbl}", 34 + len(_c_pln))
        cetak_baris(f"{Fore.GREEN}[12]{Fore.WHITE} 🎯 Vend Sniper Alert : {_s_lbl}", 30 + len(_s_pln))
        _hb_on = bool(cfg.get("human_break_aktif", True))
        _hb_lbl = f"{Fore.GREEN}ON" if _hb_on else f"{Fore.RED}OFF"
        _hb_pln = "ON" if _hb_on else "OFF"
        cetak_baris(f"{Fore.YELLOW}[13]{Fore.WHITE} ☕ Human Break (Istirahat) : {_hb_lbl}", 35 + len(_hb_pln))
        _af_on = bool(cfg.get("auto_fix_format", True))
        _af_lbl = f"{Fore.GREEN}ON" if _af_on else f"{Fore.RED}OFF"
        _af_pln = "ON" if _af_on else "OFF"
        cetak_baris(f"{Fore.YELLOW}[14]{Fore.WHITE} 🩹 Auto-Fix Format (Anti-Mod) : {_af_lbl}", 38 + len(_af_pln))
        cetak_baris(f"{Fore.CYAN}[15]{Fore.WHITE} 🔄 Reset ke Setingan Default Aman", 37)
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} ❌ Keluar dari Program", 26)
        garis_bawah()

        p = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-15]: ", lanjut_frame=False).strip()
        _cek_kunci_sewa_habis(exp_ts)
        _cek_status_server_menu()
        if p == "1":
            try:
                if not BG_STATE["aktif"]:
                    from ui_pesan import pastikan_struktur_pesan, SRV_NEMO, SRV_IHEMO
                    pastikan_struktur_pesan("pesan")
                    print()
                    garis_atas("🌐 PILIH TARGET SERVER AUTO-POST")
                    cetak_baris(f"{Fore.CYAN}[1]{Fore.WHITE} 🦖 The Lost Nemo Saja")
                    cetak_baris(f"{Fore.CYAN}[2]{Fore.WHITE} 🦉 iHemo's Legacy Saja")
                    cetak_baris(f"{Fore.CYAN}[3]{Fore.WHITE} 🌐 Keduanya Sekaligus (Nemo + iHemo)")
                    cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} ❌ Batal")
                    garis_bawah()
                    _cfg_s = json.load(open("config.json", encoding="utf-8")) if os.path.exists("config.json") else {}
                    _def_n = _cfg_s.get("server_aktif_nemo", True)
                    _def_i = _cfg_s.get("server_aktif_ihemo", True)
                    _def_opt = "3" if (_def_n and _def_i) else ("1" if _def_n else "2")
                    _p_srv = input_menyatu(Fore.GREEN + f"➤ Pilih server [0-3] (Enter = Sesuai Saklar [{_def_opt}]): " + Fore.WHITE, lanjut_frame=False).strip() or _def_opt
                    if _p_srv == "0": continue
                    elif _p_srv == "1": BG_STATE["filter_server_autopost"] = [SRV_NEMO]
                    elif _p_srv == "2": BG_STATE["filter_server_autopost"] = [SRV_IHEMO]
                    else: BG_STATE["filter_server_autopost"] = None
                    try:
                        _tk_s = set(_ambil_token_terdaftar_sniper())
                        if _tk_s:
                            _cfg_c = json.load(open("config.json", encoding="utf-8")) if os.path.exists("config.json") else {}
                            _tk_ap_calon = set()
                            for _inf in _cfg_c.get("channels", {}).values():
                                if BG_STATE.get("filter_server_autopost") and not any(_inf.get("file", "").startswith(s) for s in BG_STATE["filter_server_autopost"]): continue
                                _rt = _inf.get("token_ke", 1)
                                if isinstance(_rt, list): _tk_ap_calon.update(int(x) for x in _rt)
                                else: _tk_ap_calon.add(int(_rt))
                            _bentrok = sorted(_tk_s.intersection(_tk_ap_calon))
                            if _bentrok:
                                print()
                                garis_atas("⚠️  BENTROK TOKEN DENGAN VEND SNIPER")
                                cetak_baris(f"{Fore.RED}✘ Token #{','.join(str(x) for x in _bentrok)} sedang dipakai Sniper!")
                                cetak_baris(f"{Fore.WHITE}ℹ Stop Sniper dulu atau ganti token.")
                                garis_bawah()
                                time.sleep(2.2)
                                continue
                    except Exception:
                        pass
                    subprocess.run(["termux-wake-lock"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    print(Fore.GREEN + " ✔ Termux Wake-Lock aktif...")
                    time.sleep(0.8)
                from bg_state import bersihkan_buffer_stdin
                bersihkan_buffer_stdin()
                sudah_jalan = BG_STATE["aktif"]
                from main import mulai_background_autopost
                mulai_background_autopost()
                if sudah_jalan:
                    from utils import cetak_daftar_status
                    bersihkan_layar()
                    tampilkan_banner()
                    if BG_STATE.get("channel_configs"):
                        cetak_daftar_status(BG_STATE["channel_configs"])
                    print(Fore.CYAN + "╔══════════════════════════════════════════════════╗")
                    print(Fore.CYAN + "║ " + Fore.YELLOW + "🎯 LAYAR PEMANTAUAN AUTO-POST AKTIF              " + Fore.CYAN + "║")
                    print(Fore.CYAN + "╟──────────────────────────────────────────────────╢")
                    print(Fore.CYAN + "║ " + Fore.CYAN + "Menyinkronkan status pengiriman...               " + Fore.CYAN + "║")
                    print(Fore.CYAN + "╟──────────────────────────────────────────────────╢")
                    print(Fore.CYAN + "║ " + Fore.YELLOW + "[M]" + Fore.WHITE + " Menu  " + Fore.CYAN + "[L]" + Fore.WHITE + " Log Gagal  " + Fore.RED + "[0]" + Fore.WHITE + " Keluar Program\033[52G" + Fore.CYAN + "║")
                    sys.stdout.write(Fore.CYAN + "╚══════════════════════════════════════════════════╝")
                    sys.stdout.flush()
                while BG_STATE["layar_auto"] and not BG_STATE["stop_event"].is_set():
                    time.sleep(0.2)
                sys.stdout.write("\033[?2026l")
                sys.stdout.flush()
                if BG_STATE["stop_event"].is_set():
                    print(Fore.YELLOW + "\n[!] Program dihentikan.")
                    sys.exit(0)
            except KeyboardInterrupt:
                BG_STATE["layar_auto"] = False
                sys.stdout.write("\033[?2026l")
                sys.stdout.flush()
                time.sleep(0.3)
        elif p.lower() == "x" and BG_STATE["aktif"]:
            BG_STATE["stop_event"].set()
            BG_STATE["aktif"] = False
            print(Fore.YELLOW + " 🛑 Proses Auto-Post dihentikan.")
            time.sleep(1.0)
        elif p == "2":
            menu_token()
        elif p == "3":
            menu_pesan()
        elif p == "4":
            bersihkan_layar()
            tampilkan_banner()
            garis_atas("⏱️  PENGATURAN WAKTU DELAY ANTAR PESAN")
            cetak_baris(f"{Fore.WHITE}Delay saat ini: {Fore.GREEN}{delay} detik", 23 + len(str(delay)))
            garis_bawah()
            d = input(Fore.GREEN + " ➤ Masukkan delay baru dalam detik (0 batal): " + Fore.WHITE).strip()
            if d.isdigit() and int(d) > 0:
                cfg["waktu_jeda"] = int(d)
                with open("config.json", "w", encoding="utf-8") as _f: json.dump(cfg, _f, indent=2)
                print(Fore.GREEN + f" ✔ Waktu delay diubah menjadi {d} detik!")
                input(Fore.YELLOW + " Tekan Enter untuk kembali...")
        elif p == "5":
            cfg["auto_jitter"] = not cfg.get("auto_jitter", True)
            with open("config.json", "w", encoding="utf-8") as _f:
                json.dump(cfg, _f, indent=2)
            ket_jit = "ON (Aktif)" if cfg["auto_jitter"] else "OFF (Nonaktif)"
            print(Fore.GREEN + f" ✔ Auto-Jitter Acak: {ket_jit}")
            time.sleep(1.2)
        elif p == "6":
            cfg["auto_variasi_pesan"] = not cfg.get("auto_variasi_pesan", True)
            with open("config.json", "w", encoding="utf-8") as _f:
                json.dump(cfg, _f, indent=2)
            ket_var = "ON (Aktif)" if cfg["auto_variasi_pesan"] else "OFF (Nonaktif)"
            print(Fore.GREEN + f" ✔ Auto Variasi Pesan (Spintax): {ket_var}")
            time.sleep(1.2)
        elif p == "7":
            cfg["hapus_pesan_lama"] = not cfg.get("hapus_pesan_lama", False)
            with open("config.json", "w", encoding="utf-8") as _f:
                json.dump(cfg, _f, indent=2)
            ket_baru = "ON (Aktif)" if cfg["hapus_pesan_lama"] else "OFF (Nonaktif)"
            print(Fore.GREEN + f" ✔ Auto Hapus Pesan Lama: {ket_baru}")
            time.sleep(1.2)
        elif p == "8":
            cfg["smart_clean"] = not bool(cfg.get("smart_clean", False))
            open("config.json", "w", encoding="utf-8").write(json.dumps(cfg, indent=2, ensure_ascii=False))
            print(Fore.GREEN + f"\n[✓] Anti-Double Post (Smart Clean): {'ON' if cfg['smart_clean'] else 'OFF'}")
            time.sleep(1.2)
        elif p == "9":
            from vend_finder import menu_vend_finder
            menu_vend_finder()
        elif p == "10":
            menu_backup_restore()
        elif p == "11":
            from catcher import menu_catcher
            menu_catcher()
        elif p == "12":
            from vend_sniper import menu_vend_sniper
            menu_vend_sniper()
        elif p == "13":
            menu_human_break()
        elif p == "14":
            menu_auto_fix_format()
        elif p == "15":
            cfg["auto_fix_format"] = not bool(cfg.get("auto_fix_format", True))
            with open("config.json", "w", encoding="utf-8") as _f:
                json.dump(cfg, _f, indent=2, ensure_ascii=False)
            print(Fore.GREEN + f" ✔ Auto-Fix Format (Anti-Mod): {'ON' if cfg['auto_fix_format'] else 'OFF'}")
            time.sleep(1.2)
        elif p == "15":
            print()
            garis_atas("🔄 RESET KE SETINGAN DEFAULT AMAN")
            cetak_baris(f"{Fore.WHITE}• Delay: {Fore.GREEN}30d{Fore.WHITE} | Jitter: {Fore.GREEN}ON{Fore.WHITE} | Variasi: {Fore.GREEN}ON", 43)
            cetak_baris(f"{Fore.WHITE}• Hapus Lama: {Fore.RED}OFF{Fore.WHITE} | Auto-Fix: {Fore.GREEN}ON{Fore.WHITE} | Break: {Fore.GREEN}ON", 50)
            cetak_baris(f"{Fore.YELLOW}• Token, Channel ID & File Pesan tetap aman!", 48)
            garis_bawah()
            konf_rst = input_menyatu(Fore.CYAN + "➤ Terapkan Setingan Default Aman sekarang? (y/n): ", lanjut_frame=False).strip().lower()
            if konf_rst == "y":
                cfg["waktu_jeda"] = 30
                cfg["auto_jitter"] = True
                cfg["auto_variasi_pesan"] = True
                cfg["hapus_pesan_lama"] = False
                cfg["smart_clean"] = False
                cfg["human_break_aktif"] = True
                cfg["human_break_min_pesan"] = 10
                cfg["human_break_max_pesan"] = 15
                cfg["human_break_min_detik"] = 120
                cfg["human_break_max_detik"] = 240
                cfg["autoreply_dm_aktif"] = False
                cfg["auto_fix_format"] = True
                cfg["autofix_max_baris"] = 9
                cfg["autofix_pemisah"] = "|"
                cfg["autofix_simpan_file"] = False
                cfg["autofix_max_retry"] = 1
                for _c_inf in cfg.get("channels", {}).values():
                    if int(_c_inf.get("jeda", 0)) < 60:
                        _c_inf["jeda"] = 60
                with open("config.json", "w", encoding="utf-8") as _f:
                    json.dump(cfg, _f, indent=2, ensure_ascii=False)
                print(Fore.GREEN + "\n[✓] Setingan berhasil dikembalikan ke Default Aman!")
                time.sleep(1.5)
        elif p == "0":
            print(Fore.YELLOW + "\n Sampai jumpa!\n")
            sys.exit()



def menu_auto_fix_format():
    while True:
        bersihkan_layar()
        tampilkan_banner()
        cfg = json.load(open("config.json", encoding="utf-8")) if os.path.exists("config.json") else {}
        aktif = bool(cfg.get("auto_fix_format", True))
        maks_b = int(cfg.get("autofix_max_baris", 9))
        sep = str(cfg.get("autofix_pemisah", "|"))
        simpan_f = bool(cfg.get("autofix_simpan_file", False))
        maks_r = int(cfg.get("autofix_max_retry", 1))

        garis_atas("🩹 PENGATURAN AUTO-FIX FORMAT (ANTI-MOD)")
        cetak_baris(f"{Fore.WHITE}Status Fitur     : {Fore.GREEN + 'ON (AKTIF)' if aktif else Fore.RED + 'OFF (NONAKTIF)'}")
        cetak_baris(f"{Fore.WHITE}Batas Maks Baris : {Fore.CYAN}{maks_b} baris")
        cetak_baris(f"{Fore.WHITE}Simbol Pemisah   : {Fore.YELLOW}' {sep} '")
        cetak_baris(f"{Fore.WHITE}Mode Simpan      : {Fore.MAGENTA}{'Timpa File (.txt)' if simpan_f else 'Sementara (Channel Ini)'}")
        cetak_baris(f"{Fore.WHITE}Maks Kirim Ulang : {Fore.GREEN}{maks_r}x percobaan")
        garis_tengah()
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Nyalakan / Matikan Auto-Fix (ON/OFF)")
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} Ubah Batas Maksimal Baris (saat ini {maks_b})")
        cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} Ubah Simbol Pemisah Item (|, •, -, ,)")
        cetak_baris(f"{Fore.YELLOW}[4]{Fore.WHITE} Ganti Mode Simpan (Sementara / Timpa)")
        cetak_baris(f"{Fore.YELLOW}[5]{Fore.WHITE} Ubah Jumlah Maksimal Percobaan Ulang ({maks_r}x)")
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} Kembali ke Menu Utama")
        garis_bawah()

        pil = input_menyatu(Fore.GREEN + "➤ Pilih opsi [0-5]: ", lanjut_frame=False).strip()
        if pil == "1":
            cfg["auto_fix_format"] = not aktif
        elif pil == "2":
            v = input_menyatu(Fore.CYAN + "➤ Masukkan batas baris (5 - 20): ", lanjut_frame=False).strip()
            if v.isdigit() and 5 <= int(v) <= 20:
                cfg["autofix_max_baris"] = int(v)
        elif pil == "3":
            v = input_menyatu(Fore.CYAN + "➤ Ketik simbol pemisah baru (misal | atau • atau -): ", lanjut_frame=False).strip()
            if v and len(v) <= 3:
                cfg["autofix_pemisah"] = v
        elif pil == "4":
            cfg["autofix_simpan_file"] = not simpan_f
        elif pil == "5":
            v = input_menyatu(Fore.CYAN + "➤ Maksimal percobaan ulang (1 - 3): ", lanjut_frame=False).strip()
            if v.isdigit() and 1 <= int(v) <= 3:
                cfg["autofix_max_retry"] = int(v)
        elif pil == "0":
            break
        else:
            continue
        json.dump(cfg, open("config.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        print(Fore.GREEN + " ✔ Pengaturan Auto-Fix disimpan!")
        time.sleep(0.8)


def menu_human_break():
    while True:
        bersihkan_layar()
        tampilkan_banner()
        try:
            with open("config.json", "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            cfg = {}

        aktif = bool(cfg.get("human_break_aktif", True))
        min_p = int(cfg.get("human_break_min_pesan", 12))
        max_p = int(cfg.get("human_break_max_pesan", 18))
        min_d = int(cfg.get("human_break_min_detik", 60))
        max_d = int(cfg.get("human_break_max_detik", 150))

        garis_atas("☕ PENGATURAN HUMAN BREAK (ISTIRAHAT ALAMI)")
        st_txt = f"{Fore.GREEN}ON (AKTIF)" if aktif else f"{Fore.RED}OFF (NONAKTIF)"
        st_pln = "ON (AKTIF)" if aktif else "OFF (NONAKTIF)"
        cetak_baris(f"{Fore.WHITE}Status Saat Ini : {st_txt}", 18 + len(st_pln))
        p_str = f"Target Pesan    : Setiap {min_p} - {max_p} pesan terkirim"
        cetak_baris(f"{Fore.WHITE}Target Pesan    : {Fore.CYAN}Setiap {min_p} - {max_p} pesan terkirim", len(p_str))
        d_str = f"Durasi Istirahat: {min_d} - {max_d} detik"
        cetak_baris(f"{Fore.WHITE}Durasi Istirahat: {Fore.YELLOW}{min_d} - {max_d} detik", len(d_str))
        garis_tengah()
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Nyalakan / Matikan Human Break (ON/OFF)", 44)
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} Atur Jumlah Pesan Sebelum Istirahat", 41)
        cetak_baris(f"{Fore.YELLOW}[3]{Fore.WHITE} Atur Durasi Waktu Istirahat (Detik/Menit)", 47)
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} Kembali ke Menu Utama", 26)
        garis_bawah()

        pil = input_menyatu(Fore.GREEN + "➤ Pilih opsi [0-3]: ", lanjut_frame=False).strip()
        if pil == "1":
            cfg["human_break_aktif"] = not aktif
            with open("config.json", "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=2)
            print(Fore.GREEN + f" ✔ Human Break: {'ON' if cfg['human_break_aktif'] else 'OFF'}")
            time.sleep(1.0)
        elif pil == "2":
            v1 = input_menyatu(Fore.CYAN + f"➤ Minimal pesan (saat ini {min_p}): ", lanjut_frame=False).strip()
            v2 = input_menyatu(Fore.CYAN + f"➤ Maksimal pesan (saat ini {max_p}): ", lanjut_frame=False).strip()
            if v1.isdigit() and v2.isdigit() and int(v1) >= 1:
                cfg["human_break_min_pesan"] = int(v1)
                cfg["human_break_max_pesan"] = max(int(v1), int(v2))
                with open("config.json", "w", encoding="utf-8") as f:
                    json.dump(cfg, f, indent=2)
                print(Fore.GREEN + f" ✔ Target pesan diatur: {cfg['human_break_min_pesan']} - {cfg['human_break_max_pesan']} pesan")
            else:
                print(Fore.RED + " ✘ Input tidak valid! Masukkan angka minimal 1.")
            time.sleep(1.2)
        elif pil == "3":
            print(Fore.LIGHTBLACK_EX + "   (Contoh input: 60 untuk 60 detik, atau 2m untuk 2 menit)")
            t1 = input_menyatu(Fore.CYAN + f"➤ Durasi minimal (saat ini {min_d}d): ", lanjut_frame=False).strip()
            t2 = input_menyatu(Fore.CYAN + f"➤ Durasi maksimal (saat ini {max_d}d): ", lanjut_frame=False).strip()
            d1 = parse_waktu_jeda(t1)
            d2 = parse_waktu_jeda(t2)
            if d1 is not None and d2 is not None and d1 >= 5:
                cfg["human_break_min_detik"] = int(d1)
                cfg["human_break_max_detik"] = max(int(d1), int(d2))
                with open("config.json", "w", encoding="utf-8") as f:
                    json.dump(cfg, f, indent=2)
                print(Fore.GREEN + f" ✔ Durasi istirahat diatur: {cfg['human_break_min_detik']}d - {cfg['human_break_max_detik']}d")
            else:
                print(Fore.RED + " ✘ Input tidak valid! Minimal 5 detik.")
            time.sleep(1.2)
        elif pil == "0":
            break


def parse_waktu_jeda(teks):
    teks = teks.strip().lower()
    if teks == "d":
        return 300
    elif teks.endswith("j") and teks[:-1].isdigit():
        return int(teks[:-1]) * 3600
    elif teks.endswith("m") and teks[:-1].isdigit():
        return int(teks[:-1]) * 60
    elif teks.endswith("d") and teks[:-1].isdigit():
        return int(teks[:-1])
    elif teks.isdigit():
        return int(teks)
    return None

def menu_kelola_jeda_file(cfg):
    while True:
        bersihkan_layar()
        tampilkan_banner()
        channels = cfg.get("channels", {})
        folder_pesan = "pesan"
        daftar_file = sorted([f for f in os.listdir(folder_pesan) if f.endswith(".txt")]) if os.path.exists(folder_pesan) else []

        print(Fore.CYAN + "╔════════════════════════════════════════════════════════╗")
        print(Fore.CYAN + "║" + Fore.WHITE + "          KELOLA WAKTU JEDA PESAN (.txt)                " + Fore.CYAN + "║")
        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")

        if not daftar_file:
            cetak_baris(f"{Fore.RED}Tidak ada file .txt di folder pesan/!", 37)
        else:
            for idx, nama_file in enumerate(daftar_file, 1):
                jeda_saat_ini = None
                for ch_id, info in channels.items():
                    if os.path.basename(info.get("file", "")) == nama_file:
                        jeda_saat_ini = info.get("jeda", 0)
                        break

                ket_jeda = f"[Jeda: {format_waktu(jeda_saat_ini)}]" if jeda_saat_ini is not None else "[Belum terhubung]"
                baris_teks = f"{Fore.CYAN}[{idx:02d}] {Fore.WHITE}{nama_file:<20} {Fore.GREEN}{ket_jeda}"
                cetak_baris(baris_teks, len(f"[{idx:02d}] {nama_file:<20} {ket_jeda}"))

        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} Ubah Jeda Per File (Pilih Nomor File)", 43)
        cetak_baris(f"{Fore.GREEN}[2]{Fore.WHITE} Ubah Jeda Keseluruhan File (Semua Sekaligus)", 50)
        cetak_baris(f"{Fore.RED}[0]{Fore.WHITE} Kembali", 11)
        garis_bawah()

        sub = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-2]: ", lanjut_frame=False).strip()

        if sub == "1":
            if not daftar_file:
                continue
            no_str = input_menyatu(Fore.CYAN + f"➤ Pilih nomor file [1-{len(daftar_file)}]: " + Fore.WHITE).strip()
            if no_str.isdigit() and 1 <= int(no_str) <= len(daftar_file):
                target_file = daftar_file[int(no_str) - 1]
                print(Fore.YELLOW + "   ┌─ Pengaturan Cooldown ─────────────────────────────────┐")
                print(Fore.GREEN + "   │ Ketik 'd' = Default +5 Menit (300d) | '0' = Tanpa Extra│")
                print(Fore.CYAN + "   │ Manual    = Contoh: 1j (1 jam), 30m (30 mnt), 120 (dtk)│")
                print(Fore.YELLOW + "   └────────────────────────────────────────────────────────┘")
                jd_in = input_menyatu(Fore.CYAN + f"➤ Cooldown baru untuk {target_file}: " + Fore.WHITE)
                jd_val = parse_waktu_jeda(jd_in)

                if jd_val is not None and jd_val >= 0:
                    ditemukan = False
                    for ch_id, info in channels.items():
                        if os.path.basename(info.get("file", "")) == target_file:
                            info["jeda"] = jd_val
                            ditemukan = True
                    if ditemukan:
                        with open("config.json", "w", encoding="utf-8") as f:
                            json.dump(cfg, f, indent=4)
                        print(Fore.GREEN + f" ✔ Jeda {target_file} berhasil diubah ke {format_waktu(jd_val)}!")
                    else:
                        print(Fore.YELLOW + f" ! {target_file} belum terhubung ke Channel ID di config.json.")
                else:
                    print(Fore.RED + " ✘ Format waktu tidak valid!")
            else:
                print(Fore.RED + " ✘ Nomor file tidak valid!")
            time.sleep(1.5)

        elif sub == "2":
            print(Fore.YELLOW + "   ┌─ Pengaturan Cooldown Keseluruhan ─────────────────────┐")
            print(Fore.GREEN + "   │ Ketik 'd' = Default +5 Menit (300d) | '0' = Tanpa Extra│")
            print(Fore.CYAN + "   │ Manual    = Contoh: 1j (1 jam), 30m (30 mnt), 120 (dtk)│")
            print(Fore.YELLOW + "   └────────────────────────────────────────────────────────┘")
            jd_in = input_menyatu(Fore.CYAN + "➤ Cooldown baru untuk SEMUA file/channel: " + Fore.WHITE)
            jd_val = parse_waktu_jeda(jd_in)

            if jd_val is not None and jd_val >= 0:
                for ch_id, info in channels.items():
                    info["jeda"] = jd_val
                with open("config.json", "w", encoding="utf-8") as f:
                    json.dump(cfg, f, indent=4)
                print(Fore.GREEN + f" ✔ Semua file/channel berhasil diatur ke {format_waktu(jd_val)}!")
            else:
                print(Fore.RED + " ✘ Format waktu tidak valid!")
            time.sleep(1.5)

            with open("config.json", "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=4)
            time.sleep(1.2)

        elif sub == "0":
            break

def menu_kelola_channel_id(cfg):
    while True:
        bersihkan_layar()
        tampilkan_banner()
        channels = cfg.setdefault("channels", {})
        daftar_file = sorted([f for f in os.listdir("pesan") if f.endswith(".txt")]) if os.path.exists("pesan") else []

        print(Fore.CYAN + "╔════════════════════════════════════════════════════════╗")
        print(Fore.CYAN + "║" + Fore.WHITE + "           KELOLA CHANNEL ID PESAN (.txt)               " + Fore.CYAN + "║")
        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")

        for idx, nama_file in enumerate(daftar_file, 1):
            cid_ada = next((cid for cid, inf in channels.items() if os.path.basename(inf.get("file", "")) == nama_file), None)
            _cid_murni = cid_ada.split(":")[0] if cid_ada else ""
            ket = f"[ID: ...{_cid_murni[-8:]}]" if _cid_murni else "[Belum diatur]"
            wrn = Fore.GREEN if cid_ada else Fore.YELLOW
            plain = f"[{idx:02d}] {nama_file:<20} {ket}"
            cetak_baris(f"{Fore.CYAN}[{idx:02d}] {Fore.WHITE}{nama_file:<20} {wrn}{ket}", len(plain))

        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} \U0001f4e2  Atur / Ganti Channel ID File Tertentu", 45)
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} \U0001f5d1\ufe0f  Hapus Channel ID dari File Tertentu", 42)
        cetak_baris(f"{Fore.GREEN}[0]{Fore.WHITE} Kembali", 11)
        garis_bawah()

        sub = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-2]: ", lanjut_frame=False).strip()
        if sub == "1" and daftar_file:
            no = input_menyatu(Fore.CYAN + f"➤ Nomor file [1-{len(daftar_file)}]: " + Fore.WHITE).strip()
            if no.isdigit() and 1 <= int(no) <= len(daftar_file):
                tf = daftar_file[int(no) - 1]
                cid_baru = input_menyatu(Fore.CYAN + f"➤ Channel ID baru ({tf}): " + Fore.WHITE).strip()
                if cid_baru.isdigit():
                    lama = next((channels.pop(c) for c, inf in list(channels.items()) if os.path.basename(inf.get("file", "").strip()) == tf.strip()), None)
                    channels[cid_baru] = lama if lama else {"file": tf, "token_ke": 1, "jeda": 300}
                    with open("config.json", "w", encoding="utf-8") as _f: json.dump(cfg, _f, indent=2)
                    print(Fore.GREEN + f" ✔ Channel ID '{tf}' disimpan!")
                else:
                    print(Fore.RED + " ✘ Channel ID harus berupa angka!")
            else:
                print(Fore.RED + " ✘ Nomor file tidak valid!")
            time.sleep(1.2)
        elif sub == "2" and daftar_file:
            no = input_menyatu(Fore.CYAN + f"➤ Nomor file [1-{len(daftar_file)}]: " + Fore.WHITE).strip()
            if no.isdigit() and 1 <= int(no) <= len(daftar_file):
                tf = daftar_file[int(no) - 1]
                terhapus = False
                for c, inf in list(channels.items()):
                    if os.path.basename(inf.get("file", "").strip()) == tf.strip():
                        channels.pop(c)
                        terhapus = True
                if terhapus:
                    with open("config.json", "w", encoding="utf-8") as _f: json.dump(cfg, _f, indent=2)
                    print(Fore.GREEN + f" ✔ Channel ID '{tf}' berhasil dihapus!")
                else:
                    print(Fore.YELLOW + f" ! '{tf}' belum memiliki Channel ID.")
            else:
                print(Fore.RED + " ✘ Nomor file tidak valid!")
            time.sleep(1.2)
        elif sub == "0":
            break


def _ambil_token_terdaftar_sniper():
    hasil = set()
    try:
        from sniper_radar import SNIPER_STATE
        if SNIPER_STATE.get("aktif") and not SNIPER_STATE["stop_event"].is_set():
            hasil.update(int(x) for x in SNIPER_STATE.get("token_dipakai", []) if int(x) > 0)
        if os.path.exists("watchlist_vend.json"):
            wl = json.load(open("watchlist_vend.json", encoding="utf-8"))
            ti = int(wl.get("token_idx", 0) or 0)
            if ti > 0:
                hasil.add(ti)
    except Exception:
        pass
    return sorted(hasil)

def menu_kelola_token_id(cfg):
    while True:
        bersihkan_layar()
        tampilkan_banner()
        channels = cfg.setdefault("channels", {})
        daftar_file = sorted([f for f in os.listdir("pesan") if f.endswith(".txt")]) if os.path.exists("pesan") else []
        tokens = [l.strip() for l in open("token.txt", encoding="utf-8") if l.strip()] if os.path.exists("token.txt") else []

        print(Fore.CYAN + "╔════════════════════════════════════════════════════════╗")
        print(Fore.CYAN + "║" + Fore.WHITE + "            KELOLA TOKEN ID PESAN (.txt)                " + Fore.CYAN + "║")
        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")
        info_t = f"Total Token Tersedia: {len(tokens)} Akun"
        cetak_baris(f"{Fore.YELLOW}{info_t}", len(info_t))
        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")

        for idx, nama_file in enumerate(daftar_file, 1):
            tkn = next((inf.get("token_ke", 1) for inf in channels.values() if os.path.basename(inf.get("file", "").strip()) == nama_file), None)
            _t_lst = tkn if isinstance(tkn, list) else ([tkn] if tkn is not None else [])
            ket = f"[Token #{','.join(f'{int(x):02d}' for x in _t_lst)}]" if _t_lst else "[Belum ada Channel]"
            wrn = Fore.MAGENTA if tkn is not None else Fore.YELLOW
            plain = f"[{idx:02d}] {nama_file:<20} {ket}"
            cetak_baris(f"{Fore.CYAN}[{idx:02d}] {Fore.WHITE}{nama_file:<20} {wrn}{ket}", len(plain))

        print(Fore.CYAN + "╠════════════════════════════════════════════════════════╣")
        cetak_baris(f"{Fore.GREEN}[1]{Fore.WHITE} \U0001f511  Pilih Token Ada / Input Token Baru (Per File)", 52)
        cetak_baris(f"{Fore.YELLOW}[2]{Fore.WHITE} \U0001f504  Atur Semua File ke Satu Token", 36)
        cetak_baris(f"{Fore.CYAN}[3]{Fore.WHITE} \u2795  Tambah Token Baru ke token.txt", 37)
        cetak_baris(f"{Fore.GREEN}[0]{Fore.WHITE} Kembali", 11)
        garis_bawah()

        sub = input_menyatu(Fore.GREEN + "➤ Pilih menu [0-3]: ", lanjut_frame=False).strip()
        if sub == "1" and daftar_file:
            no = input_menyatu(Fore.CYAN + f"➤ Nomor file [1-{len(daftar_file)}]: " + Fore.WHITE).strip()
            if no.isdigit() and 1 <= int(no) <= len(daftar_file):
                tf = daftar_file[int(no) - 1]
                print(Fore.YELLOW + "\n Daftar Token Tersedia:")
                for i_t, t_val in enumerate(tokens, 1):
                    mask = f"{t_val[:8]}...{t_val[-5:]}" if len(t_val) > 14 else "***"
                    print(Fore.CYAN + f"   [{i_t:02d}] Token #{i_t:02d} ({mask})")
                print(Fore.GREEN + "   [ 0] + Masukkan Token Baru")

                pilih_tk = input(Fore.CYAN + f"\n ➤ Pilih nomor Token [0-{len(tokens)}]: " + Fore.WHITE).strip()
                tk_final = None

                if pilih_tk == "0":
                    t_baru = input_menyatu(Fore.CYAN + "➤ Tempel Token Discord Baru: " + Fore.WHITE).strip()
                    if t_baru:
                        if t_baru in tokens:
                            tk_final = tokens.index(t_baru) + 1
                            print(Fore.YELLOW + f" ! Token sudah ada di urutan #{tk_final:02d}, otomatis dipilih.")
                        else:
                            tokens.append(t_baru)
                            with open("token.txt", "w", encoding="utf-8") as _ft:
                                _ft.write("\n".join(tokens) + "\n")
                            tk_final = len(tokens)
                            print(Fore.GREEN + f" ✔ Token baru disimpan sebagai Token #{tk_final:02d}!")
                elif pilih_tk.isdigit() and 1 <= int(pilih_tk) <= len(tokens):
                    tk_final = int(pilih_tk)

                if tk_final is not None:
                    ada = False
                    for inf in channels.values():
                        if os.path.basename(inf.get("file", "").strip()) == tf:
                            inf["token_ke"] = tk_final
                            ada = True
                    if not ada:
                        print(Fore.YELLOW + f" ! '{tf}' belum punya Channel ID.")
                        cid_baru = input_menyatu(Fore.CYAN + f"➤ Masukkan Channel ID untuk '{tf}': " + Fore.WHITE).strip()
                        if cid_baru.isdigit():
                            channels[cid_baru] = {"file": tf, "token_ke": tk_final, "jeda": 300}
                            ada = True
                    if ada:
                        with open("config.json", "w", encoding="utf-8") as _f:
                            json.dump(cfg, _f, indent=2)
                        print(Fore.GREEN + f" ✔ '{tf}' berhasil diatur ke Token #{tk_final:02d}!")
            time.sleep(1.5)

        elif sub == "2" and tokens:
            print(Fore.YELLOW + "\n Daftar Token Tersedia:")
            for i_t, t_val in enumerate(tokens, 1):
                mask = f"{t_val[:8]}...{t_val[-5:]}" if len(t_val) > 14 else "***"
                print(Fore.CYAN + f"   [{i_t:02d}] Token #{i_t:02d} ({mask})")
            tk = input(Fore.CYAN + f"\n ➤ Pilih Token [1-{len(tokens)}] untuk SEMUA: " + Fore.WHITE).strip()
            if tk.isdigit() and 1 <= int(tk) <= len(tokens):
                for inf in channels.values():
                    inf["token_ke"] = int(tk)
                with open("config.json", "w", encoding="utf-8") as _f:
                    json.dump(cfg, _f, indent=2)
                print(Fore.GREEN + f" ✔ Semua file diatur ke Token #{int(tk):02d}!")
            time.sleep(1.5)

        elif sub == "3":
            t_baru = input_menyatu(Fore.CYAN + "➤ Tempel Token Discord Baru: " + Fore.WHITE).strip()
            if t_baru:
                if t_baru in tokens:
                    print(Fore.YELLOW + f" ! Token sudah terdaftar di urutan #{tokens.index(t_baru) + 1:02d}.")
                else:
                    tokens.append(t_baru)
                    with open("token.txt", "w", encoding="utf-8") as _ft:
                        _ft.write("\n".join(tokens) + "\n")
                    print(Fore.GREEN + f" ✔ Token baru berhasil ditambahkan sebagai Token #{len(tokens):02d}!")
            time.sleep(1.5)

        elif sub == "0":
            break
