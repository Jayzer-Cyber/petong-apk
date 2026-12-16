from ui_input import input_menyatu
import json, os, re, shutil, unicodedata

C_RESET, C_BOLD, C_DIM = "\033[0m", "\033[1m", "\033[2m"
C_CYAN, C_BLUE, C_GREEN = "\033[96m", "\033[94m", "\033[92m"
C_YELLOW, C_RED, C_WHITE, C_GRAY = "\033[93m", "\033[91m", "\033[97m", "\033[90m"

def vw(t):
    c = re.sub(r'\033\[[0-9;]*m', '', t)
    w = 0
    for x in c:
        if unicodedata.combining(x) or x == '\ufe0f': continue
        w += 2 if unicodedata.east_asian_width(x) in ('W', 'F') else 1
    return w

def pad(t, w):
    return t + (" " * max(0, w - vw(t)))

def trunc(t, mw):
    if vw(t) <= mw: return t
    o, w = "", 0
    for x in t:
        if unicodedata.combining(x) or x == '\ufe0f': o += x; continue
        cw = 2 if unicodedata.east_asian_width(x) in ('W', 'F') else 1
        if w + cw > mw: return o
        o += x; w += cw
    return o

def clean_name(s):
    return re.sub(r'^\d+[_\-\s]*', '', os.path.splitext(s)[0]).strip()

def load_cfg():
    if os.path.exists("config.json"):
        try: return json.load(open("config.json", encoding="utf-8"))
        except Exception: pass
    return {"channels": {}}

def count_chid(cfg, rel_path):
    return sum(1 for v in cfg.get("channels", {}).values() if v.get("file") == rel_path)

SRV_NEMO = "01_🦖・The Lost Nemo"
SRV_IHEMO = "02_🦉・iHemo's Legacy"

_STRUKTUR_NEMO = {
    '00_⭐・Custom': [],
    '01_📺・Advertising Section': ['01_🌟・vip-lounge-1.txt', '02_👥・find-suppliers.txt', '03_💎・bfg-promoting.txt', '04_⛽・bbm-promoting.txt', '05_🌐・worlds-promoting.txt', '06_🌱・ssp-shop-promoting.txt', '07_🥜・rsp-shop-promoting.txt', '08_🏷️・auction-promoting.txt'],
    '02_💎・High-Class Section': ['🌟・vip-lounge-2.txt', '🍏・buy-sell-growtokens.txt', '👑・buy-sell-rare-items.txt', '💄・buy-sell-subscriptions.txt', '🔮・buy-sell-iots.txt', '🦉・buy-sell-legendary.txt', '🧊・buy-sell-unobtainable.txt', '🧞・buy-sell-marvelous.txt'],
    '03_🏰・Guilds Section': ['🌟・vip-lounge-3.txt', '🏆・buy-sell-clash-items.txt', '💽・buy-sell-guilds.txt', '🔑・guild-advertising.txt', '🤼・buy-sell-daily-challenge.txt', '🪓・buy-sell-anomalizing.txt'],
    '04_🎉・Annual Events Section': ['⛄・buy-sell-winterfest.txt', '🌑・buy-sell-harvest-festival.txt', '🌞・buy-sell-summerfest.txt', '🌟・vip-lounge-4.txt', '🌮・buy-sell-cinco-de-mayo.txt', '🍀・buy-sell-st-patricks.txt', '🍃・buy-sell-equinox.txt', '🍍・buy-sell-pineapple.txt', '🍡・buy-sell-lunar-new-year.txt', '🎂・buy-sell-anniversary.txt', '🎃・buy-sell-halloween.txt', '🎈・buy-sell-balloonwarz.txt', '🏹・buy-sell-assassins.txt', '🐚・buy-sell-beachparty.txt', '🐣・buy-sell-easter.txt', '👽・buy-sell-aliens.txt', '💝・buy-sell-valentines.txt', '🖤・buy-sell-blackfriday.txt', '😇・buy-sell-grow4good.txt', '🛕・buy-sell-ubiweek.txt', '🦃・buy-sell-thanksgiving.txt', '🦅・buy-sell-garuda.txt', '🦓・buy-sell-wildlife.txt', '🧚・buy-sell-wonderweek.txt'],
    '05_📅・Monthly Events Section': ['❓・buy-sell-locke.txt', '🌟・vip-lounge-5.txt', '🎯・buy-sell-voucher-dayz.txt', '🐉・buy-sell-tournament.txt', '🐺・buy-sell-wolf.txt', '👻・buy-sell-ghost.txt', '💫・buy-sell-comet.txt', '📱・buy-sell-geiger.txt', '🤡・buy-sell-carnival-items.txt', '🦠・buy-sell-mutant-kitchen.txt', '🦴・buy-sell-fossils.txt', '🧟・buy-sell-zombie.txt', '🧭・buy-sell-quests.txt'],
    '06_🛍️・General Section': ['⚒️・buy-sell-role-drops.txt', '✨・buy-sell-ancestral.txt', '🌈・buy-sell-machine.txt', '🌎・buy-sell-worlds.txt', '🌟・vip-lounge-6.txt', '🍅・buy-sell-consumables.txt', '🎨・buy-sell-paints.txt', '🎹・buy-sell-music.txt', '🏥・buy-sell-packs.txt', '🐉・buy-sell-adventure.txt', '💎・buy-sell-gems.txt', '💣・buy-sell-mines.txt', '💥・buy-sell-blast.txt', '💨・buy-sell-steam.txt', '💼・buy-sell-services.txt', '🔐・buy-sell-locks.txt', '🔮・buy-sell-crystals.txt', '🗻・buy-sell-treasure-map.txt', '🙂・buy-sell-growmoji.txt', '🚔・buy-sell-crime.txt', '🚨・buy-sell-jammers.txt', '🦄・buy-sell-unicorn.txt', '🧙・buy-sell-dungeons.txt', '🧪・buy-sell-science.txt', '🧰・buy-sell-providers.txt', '🧶・buy-sell-silk.txt'],
    '07_👕・Clothing Section': ['🌟・vip-lounge-7.txt', '🎩・buy-sell-hats.txt', '🎯・buy-sell-petbattle.txt', '🐴・buy-sell-rides.txt', '🐼・buy-sell-face.txt', '👕・buy-sell-shirts.txt', '👖・buy-sell-pants.txt', '👠・buy-sell-shoes.txt', '💈・buy-sell-hair.txt', '🔫・buy-sell-hands.txt', '🦋・buy-sell-back.txt', '🧣・buy-sell-neck.txt', '🧸・buy-sell-pets.txt', '🧿・buy-sell-artifacts.txt'],
    '08_🎣・Fishing Section': ['🌟・vip-lounge-8.txt', '🎣・buy-sell-rods.txt', '🐟・buy-sell-fish.txt', '📦・buy-sell-fish-items.txt', '🦐・buy-sell-baits.txt', '🦞・buy-sell-lobsters.txt'],
    '09_🧱・Building Section': ['🌟・vip-lounge-9.txt', '🎢・buy-sell-platform.txt', '🚧・buy-sell-signs.txt', '🚪・buy-sell-doors.txt', '🟪・buy-sell-backgrounds.txt', '🧱・buy-sell-blocks.txt'],
    '10_🌾・Farming Section': ['🌟・vip-lounge-10.txt', '🌳・buy-sell-farms.txt', '🌾・buy-sell-farmables.txt', '🌿・buy-sell-bountiful.txt', '🔧・buy-sell-farm-tools.txt', '🛒・buy-sell-seeds.txt'],
    '11_🍳・Cooking Section': ['🌟・vip-lounge-11.txt', '🍯・buy-sell-ingredient.txt', '🥩・buy-sell-food.txt', '🥫・buy-sell-cook-tools.txt'],
    '12_🏥・Surgery Section': ['🌟・vip-lounge-12.txt', '💉・buy-sell-malady.txt', '💊・buy-sell-surg-tools.txt', '🩺・buy-sell-surg-items.txt'],
    '13_🪐・Startopia Section': ['🌌・buy-sell-startrek.txt', '🌟・vip-lounge-13.txt', '👾・buy-sell-star-items.txt', '🔋・buy-sell-star-tools.txt', '🚀・buy-sell-starships-blasts.txt', '🛸・buy-sell-sector-ships.txt']
}

_STRUKTUR_IHEMO = {
    '00_⭐・Custom': [],
    '01_📺・Advertising Section': ['👥・find-suppliers.txt', '💎・bfg-promoting.txt', '⛽・bbm-promoting.txt', '🌐・worlds-promoting.txt', '🌱・ssp-shop-promoting.txt', '🥜・rsp-shop-promoting.txt'],
    '02_💎・High-Class Section': ['👑・buy-sell-rare-items.txt', '🧞・buy-sell-marvelous.txt', '🧊・buy-sell-unobtainable.txt', '🦉・buy-sell-legendary.txt', '🔮・buy-sell-iotm.txt'],
    '03_🏰・Guilds Section': ['🔑・guild-advertising.txt', '💽・buy-sell-guilds.txt', '🏆・buy-sell-clash-items.txt', '🪓・buy-sell-anomalizing.txt'],
    '04_🎉・Annual Events Section': ['🎂・buy-sell-anniversary.txt', '🍡・buy-sell-lunar-new-year.txt', '💝・buy-sell-valentines.txt', '🛕・buy-sell-ubiweek.txt', '🦓・buy-sell-wildlife.txt', '🐣・buy-sell-easter.txt', '😇・buy-sell-grow4good.txt', '🍀・buy-sell-st-patricks.txt', '🌮・buy-sell-cinco-de-mayo.txt', '🍍・buy-sell-pineapple.txt', '🐚・buy-sell-beachparty.txt', '🌞・buy-sell-summerfest.txt', '🍃・buy-sell-equinox.txt', '🦅・buy-sell-garuda.txt', '🌑・buy-sell-harvest-festival.txt', '🧚・buy-sell-wonderweek.txt', '🎃・buy-sell-halloween.txt', '🦃・buy-sell-thanksgiving.txt', '🖤・buy-sell-blackfriday.txt', '⛄・buy-sell-winterfest.txt', '🎈・buy-sell-balloonwarz.txt', '👽・buy-sell-aliens.txt'],
    '05_📅・Monthly Events Section': ['🌟・vip-lounge-5.txt', '🎯・buy-sell-voucher-dayz.txt', '🤡・buy-sell-carnival.txt', '🧭・buy-sell-quests.txt', '❓・buy-sell-locke.txt', '💫・buy-sell-comet.txt', '🦠・buy-sell-mutant-kitchen.txt', '🧟・buy-sell-zombie.txt', '🦴・buy-sell-fossils.txt', '🐺・buy-sell-wolf.txt', '📱・buy-sell-geigers.txt', '🤼・buy-sell-daily-challenge.txt', '👻・buy-sell-ghost.txt', '🐉・buy-sell-tournament.txt'],
    '06_🛍️・General Section': ['🌟・vip-lounge-6.txt', '📞・buy-sell-dailyquest.txt', '🍅・buy-sell-consumables.txt', '💼・buy-sell-services.txt', '🌎・buy-sell-worlds.txt', '🚔・buy-sell-crime.txt', '💎・buy-sell-gems.txt', '🙂・buy-sell-growmoji.txt', '🧪・buy-sell-science.txt', '🏥・buy-sell-packs.txt', '🎨・buy-sell-paints.txt', '💥・buy-sell-blast.txt', '🧶・buy-sell-silk.txt', '🔮・buy-sell-crystals.txt', '💣・buy-sell-mines.txt', '✨・buy-sell-ancestral.txt', '🌈・buy-sell-machine.txt', '🔐・buy-sell-locks.txt', '🎹・buy-sell-music.txt', '🦄・buy-sell-unicorn.txt', '💨・buy-sell-steam.txt', '🧰・buy-sell-providers.txt', '🐉・buy-sell-adventure.txt', '🚨・buy-sell-jammers.txt', '🗻・buy-sell-treasure-map.txt', '🤖・buy-sell-bot-test.txt'],
    '07_👕・Clothing Section': ['🌟・vip-lounge-7.txt', '🎩・buy-sell-hats.txt', '💈・buy-sell-hair.txt', '🐼・buy-sell-face.txt', '🧣・buy-sell-neck.txt', '👕・buy-sell-shirts.txt', '👖・buy-sell-pants.txt', '👠・buy-sell-shoes.txt', '🦋・buy-sell-back.txt', '🔫・buy-sell-hands.txt', '🧸・buy-sell-pets.txt', '🎯・buy-sell-petbattle.txt', '🐴・buy-sell-rides.txt', '💄・buy-sell-subscriptions.txt'],
    '08_🎣・Fishing Section': ['🌟・vip-lounge-8.txt', '🦐・buy-sell-baits.txt', '🐟・buy-sell-fish.txt', '📦・buy-sell-fish-items.txt', '🎣・buy-sell-rods.txt', '🦞・buy-sell-lobsters.txt'],
    '09_🧱・Building Section': ['🌟・vip-lounge-9.txt', '🧱・buy-sell-blocks.txt', '🟪・buy-sell-backgrounds.txt', '🚪・buy-sell-doors.txt', '🚧・buy-sell-signs.txt', '🎢・buy-sell-platform.txt'],
    '10_🌾・Farming Section': ['🌟・vip-lounge-10.txt', '🛒・buy-sell-seeds.txt', '🔧・buy-sell-farm-tools.txt', '⚒️・buy-sell-role-drops.txt', '🌳・buy-sell-farms.txt', '🌾・buy-sell-farmables.txt', '🌿・buy-sell-bountiful.txt'],
    '11_🍳・Cooking Section': ['🌟・vip-lounge-11.txt', '🥩・buy-sell-food.txt', '🍯・buy-sell-ingredient.txt', '🥫・buy-sell-cook-tools.txt'],
    '12_🏥・Surgery Section': ['🌟・vip-lounge-12.txt', '💊・buy-sell-surg-tools.txt', '🩺・buy-sell-surg-items.txt', '💉・buy-sell-vials.txt'],
    '13_🪐・Startopia Section': ['🌟・vip-lounge-13.txt', '🔋・buy-sell-star-tools.txt', '🌌・buy-sell-startrek.txt', '👾・buy-sell-star-items.txt', '🚀・buy-sell-starships-blasts.txt', '🛸・buy-sell-sector-ships.txt']
}

_STRUKTUR_SERVERS = {SRV_NEMO: _STRUKTUR_NEMO, SRV_IHEMO: _STRUKTUR_IHEMO}

def _bangun_struktur(base_dir, struktur_dict):
    os.makedirs(base_dir, exist_ok=True)
    for kat, files in struktur_dict.items():
        kp = os.path.join(base_dir, kat)
        os.makedirs(kp, exist_ok=True)
        for fn in files:
            fp = os.path.join(kp, fn)
            if not os.path.exists(fp):
                open(fp, "w", encoding="utf-8").close()

def pastikan_struktur_pesan(folder="pesan"):
    os.makedirs(folder, exist_ok=True)
    if folder == "pesan":
        entries = os.listdir(folder)
        legacy_dirs = [d for d in entries if os.path.isdir(os.path.join(folder, d)) and not d.startswith("01_🦖") and not d.startswith("02_🦉") and "lost nemo" not in d.lower() and "ihemo" not in d.lower()]
        nemo_path = os.path.join(folder, SRV_NEMO)
        if legacy_dirs:
            os.makedirs(nemo_path, exist_ok=True)
            for d in legacy_dirs:
                src, dst = os.path.join(folder, d), os.path.join(nemo_path, d)
                if not os.path.exists(dst): shutil.move(src, dst)
            if os.path.exists("config.json"):
                try:
                    cfg = json.load(open("config.json", encoding="utf-8"))
                    changed = False
                    for v in cfg.get("channels", {}).values():
                        f_rel = v.get("file", "")
                        if f_rel and not f_rel.startswith(SRV_NEMO + "/") and not f_rel.startswith(SRV_IHEMO + "/"):
                            v["file"] = f"{SRV_NEMO}/{f_rel}"
                            changed = True
                    if changed:
                        with open("config.json", "w", encoding="utf-8") as fw:
                            json.dump(cfg, fw, indent=2, ensure_ascii=False)
                except Exception: pass
        for srv_dir, struktur in _STRUKTUR_SERVERS.items():
            srv_full = os.path.join(folder, srv_dir)
            if not os.path.exists(srv_full) or not any(os.path.isdir(os.path.join(srv_full, x)) for x in os.listdir(srv_full)):
                _bangun_struktur(srv_full, struktur)
    else:
        if not any(os.path.isdir(os.path.join(folder, d)) for d in os.listdir(folder)):
            _bangun_struktur(folder, _STRUKTUR_NEMO)

def get_server_list(folder="pesan"):
    pastikan_struktur_pesan(folder)
    srvs = sorted([d for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d))])
    cfg = load_cfg()
    res = []
    for s in srvs:
        sp = os.path.join(folder, s)
        total, siap, isi_cnt, ch_cnt = 0, 0, 0, 0
        for kat in os.listdir(sp):
            kp = os.path.join(sp, kat)
            if not os.path.isdir(kp): continue
            for f in os.listdir(kp):
                if not f.endswith(".txt"): continue
                total += 1
                fp, rel = os.path.join(kp, f), f"{s}/{kat}/{f}"
                ada_isi = os.path.exists(fp) and os.path.getsize(fp) > 0
                ada_ch = count_chid(cfg, rel) > 0
                if ada_isi: isi_cnt += 1
                if ada_ch: ch_cnt += 1
                if ada_isi and ada_ch: siap += 1
        res.append({"dir": s, "nama": clean_name(s), "total": total, "siap": siap, "isi": isi_cnt, "ch": ch_cnt})
    return res

def get_kategori_list(folder="pesan", rel_prefix=""):
    pastikan_struktur_pesan("pesan")
    dirs = sorted([d for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d))])
    cfg = load_cfg()
    res = []
    for d in dirs:
        dp = os.path.join(folder, d)
        txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")])
        siap, isi_cnt, ch_cnt = 0, 0, 0
        for f in txts:
            fp = os.path.join(dp, f)
            rel = f"{rel_prefix}/{d}/{f}" if rel_prefix else f"{d}/{f}"
            ada_isi = os.path.exists(fp) and os.path.getsize(fp) > 0
            ada_ch = count_chid(cfg, rel) > 0
            if ada_isi: isi_cnt += 1
            if ada_ch: ch_cnt += 1
            if ada_isi and ada_ch: siap += 1
        res.append({"dir": d, "rel_dir": f"{rel_prefix}/{d}" if rel_prefix else d, "nama": clean_name(d), "total": len(txts), "siap": siap, "isi": isi_cnt, "ch": ch_cnt})
    return res


def salin_pesan_antar_server(arah="nemo_to_ihemo", timpa=False):
    if arah == "ihemo_to_nemo":
        src_dir, dst_dir = os.path.join("pesan", SRV_IHEMO), os.path.join("pesan", SRV_NEMO)
    else:
        src_dir, dst_dir = os.path.join("pesan", SRV_NEMO), os.path.join("pesan", SRV_IHEMO)
    if not (os.path.exists(src_dir) and os.path.exists(dst_dir)):
        return 0
    alias = {"iots": "iotm", "iotm": "iots", "malady": "vials", "vials": "malady", "carnivalitems": "carnival", "carnival": "carnivalitems"}
    def _norm_k(fn):
        k = re.sub(r'[^a-z0-9]', '', fn.replace(".txt", "").split("・")[-1].lower().replace("buy-sell-", ""))
        return k
    sumber_map = {}
    for root, _, files in os.walk(src_dir):
        for fn in files:
            if not fn.endswith(".txt") or "_tk" in fn: continue
            fp = os.path.join(root, fn)
            if os.path.getsize(fp) > 0:
                sumber_map[_norm_k(fn)] = open(fp, encoding="utf-8").read()
    tersalin = 0
    for root, _, files in os.walk(dst_dir):
        for fn in files:
            if not fn.endswith(".txt") or "_tk" in fn: continue
            fp_dst = os.path.join(root, fn)
            if not timpa and os.path.exists(fp_dst) and os.path.getsize(fp_dst) > 0:
                continue
            kunci = _norm_k(fn)
            isi_src = sumber_map.get(kunci) or sumber_map.get(alias.get(kunci, ""))
            if not isi_src:
                for k_s, v_s in sumber_map.items():
                    if k_s.rstrip("s") == kunci.rstrip("s"):
                        isi_src = v_s; break
            if isi_src:
                open(fp_dst, "w", encoding="utf-8").write(isi_src)
                tersalin += 1
    return tersalin

def _kotak_ui(judul, baris_list, iw=50):
    print()
    print(f"{C_CYAN}╭{'─'*iw}╮{C_RESET}")
    print(f"{C_CYAN}│{C_WHITE}{pad(' ' + judul, iw)}{C_CYAN}│{C_RESET}")
    print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
    for b in baris_list:
        print(f"{C_CYAN}│{C_RESET}{pad(' ' + b, iw)}{C_CYAN}│{C_RESET}")
    print(f"{C_CYAN}╰{'─'*iw}╯{C_RESET}")
    print()

def tampilkan_menu_kelola_pesan(banner_func=None, folder_pesan="pesan"):
    srv_aktif, kat_aktif, iw = None, None, 50
    while True:
        from utils import bersihkan_layar; bersihkan_layar()
        if banner_func: banner_func()
        cfg = load_cfg()
        if srv_aktif is None:
            srvs = get_server_list(folder_pesan)
            print(f"{C_CYAN}╭{'─'*iw}╮{C_RESET}")
            print(f"{C_CYAN}│{C_WHITE}{pad(' 🌐 PILIH SERVER DISCORD MARKETPLACE', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            leg = f" {C_GREEN}Hijau=Siap{C_RESET} {C_RED}Merah=No ChID{C_RESET} {C_YELLOW}Kuning=Msg Empty{C_RESET}"
            print(f"{C_CYAN}│{pad(leg, iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            for i, s in enumerate(srvs, 1):
                if s["total"] == 0: st = f"{C_GRAY}[0/0]{C_RESET} "
                elif s["siap"] > 0: st = f"{C_GREEN}[{s['siap']}/{s['total']} Siap]{C_RESET} "
                elif s["ch"] == 0: st = f"{C_RED}[{s['isi']}/{s['total']} Isi]{C_RESET} "
                else: st = f"{C_YELLOW}[{s['isi']}/{s['total']} Isi]{C_RESET} "
                kiri = f" {C_CYAN}[{i:02d}]{C_RESET} {C_WHITE}{trunc(s['nama'], iw - 7 - vw(st))}{C_RESET}"
                print(f"{C_CYAN}│{C_RESET}{pad(kiri, iw - vw(st))}{st}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            _n_on = cfg.get("server_aktif_nemo", True)
            _i_on = cfg.get("server_aktif_ihemo", True)
            _lbl_n = f"{C_GREEN}ON{C_RESET}" if _n_on else f"{C_RED}OFF{C_RESET}"
            _lbl_i = f"{C_GREEN}ON{C_RESET}" if _i_on else f"{C_RED}OFF{C_RESET}"
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[T]{C_RESET} 🔀 {C_WHITE}Saklar Auto-Post (Nemo:{_lbl_n} | iHemo:{_lbl_i}){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[S]{C_RESET} 📋 {C_GREEN}Salin Isi Pesan (Nemo ⇄ iHemo){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[J]{C_RESET} ⏱️ {C_YELLOW}Atur Waktu Jeda (Semua / Sub-Kategori){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[D]{C_RESET} 🧹 {C_RED}Bersihkan File Duplikat (*_tk1, *_tk2){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[0]{C_RESET} 🔙 {C_WHITE}Kembali ke Menu Utama{C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}╰{'─'*iw}╯{C_RESET}\n")
            p = input_menyatu(f"{C_GREEN}➤ Pilih server [0-{len(srvs)}], [J], atau [D]: {C_RESET}", lanjut_frame=False).strip().lower()
            if p == "0": return "0", None
            if p == "j": return "j_global", srvs
            if p == "d": return "d_global", srvs
            if p == "t":
                _kotak_ui("🔀 SAKLAR SERVER AUTO-POST", [
                    f"{C_CYAN}[1]{C_RESET} Toggle The Lost Nemo (Saat ini: {_lbl_n})",
                    f"{C_CYAN}[2]{C_RESET} Toggle iHemo's Legacy (Saat ini: {_lbl_i})",
                    f"{C_CYAN}[3]{C_RESET} Aktifkan KEDUANYA (Nemo ON + iHemo ON)",
                    f"{C_RED}[0]{C_RESET} Batal / Kembali"
                ], iw)
                _pt = input_menyatu(f"{C_GREEN}➤ Pilih [0-3]: {C_RESET}", lanjut_frame=False).strip()
                if _pt == "1": cfg["server_aktif_nemo"] = not _n_on
                elif _pt == "2": cfg["server_aktif_ihemo"] = not _i_on
                elif _pt == "3": cfg["server_aktif_nemo"] = True; cfg["server_aktif_ihemo"] = True
                if _pt in ("1", "2", "3"):
                    if not cfg.get("server_aktif_nemo", True) and not cfg.get("server_aktif_ihemo", True):
                        cfg["server_aktif_nemo"] = True
                    with open("config.json", "w", encoding="utf-8") as fw:
                        json.dump(cfg, fw, indent=2, ensure_ascii=False)
                continue
            if p == "s":
                _kotak_ui("📋 PILIH ARAH SALIN ISI PESAN", [
                    f"{C_CYAN}[1]{C_RESET} 🦖 The Lost Nemo  ➔  🦉 iHemo's Legacy",
                    f"{C_CYAN}[2]{C_RESET} 🦉 iHemo's Legacy ➔  🦖 The Lost Nemo",
                    f"{C_RED}[0]{C_RESET} Batal / Kembali"
                ], iw)
                _pa = input_menyatu(f"{C_GREEN}➤ Pilih arah [0-2]: {C_RESET}", lanjut_frame=False).strip()
                if _pa not in ("1", "2"): continue
                arah_p = "nemo_to_ihemo" if _pa == "1" else "ihemo_to_nemo"
                lbl_arah = "Nemo ➔ iHemo's Legacy" if _pa == "1" else "iHemo's Legacy ➔ Nemo"
                _kotak_ui(f"⚙️ MODE SALIN ({lbl_arah})", [
                    f"{C_CYAN}[1]{C_RESET} Isi yang masih kosong saja (Aman)",
                    f"{C_CYAN}[2]{C_RESET} Timpa semua file yang cocok di tujuan",
                    f"{C_RED}[0]{C_RESET} Batal / Kembali"
                ], iw)
                _ps = input_menyatu(f"{C_GREEN}➤ Pilih mode [0-2]: {C_RESET}", lanjut_frame=False).strip()
                if _ps in ("1", "2"):
                    jml = salin_pesan_antar_server(arah=arah_p, timpa=(_ps == "2"))
                    _kotak_ui("✅ SALIN PESAN SELESAI", [
                        f"{C_GREEN}✔ Berhasil menyalin {jml} file pesan!",
                        f"{C_WHITE}Arah: {C_CYAN}{lbl_arah}"
                    ], iw)
                    import time; time.sleep(1.8)
                continue
            if p.isdigit() and 1 <= int(p) <= len(srvs): srv_aktif = srvs[int(p)-1]["dir"]
        elif kat_aktif is None:
            kats = get_kategori_list(os.path.join(folder_pesan, srv_aktif), rel_prefix=srv_aktif)
            print(f"{C_CYAN}╭{'─'*iw}╮{C_RESET}")
            print(f"{C_CYAN}│{C_WHITE}{pad(f' 📝 {clean_name(srv_aktif)}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            leg = f" {C_GREEN}Hijau=Siap{C_RESET} {C_RED}Merah=No ChID{C_RESET} {C_YELLOW}Kuning=Msg Empty{C_RESET}"
            print(f"{C_CYAN}│{pad(leg, iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            for i, k in enumerate(kats, 1):
                if k["total"] == 0: st = f"{C_GRAY}[0/0]{C_RESET} "
                elif k["siap"] > 0: st = f"{C_GREEN}[{k['siap']}/{k['total']} Siap]{C_RESET} "
                elif k["ch"] == 0: st = f"{C_RED}[{k['isi']}/{k['total']} Isi]{C_RESET} "
                else: st = f"{C_YELLOW}[{k['isi']}/{k['total']} Isi]{C_RESET} "
                kiri = f" {C_CYAN}[{i:02d}]{C_RESET} {C_WHITE}{trunc(k['nama'], iw - 7 - vw(st))}{C_RESET}"
                print(f"{C_CYAN}│{C_RESET}{pad(kiri, iw - vw(st))}{st}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[J]{C_RESET} ⏱️ {C_YELLOW}Atur Waktu Jeda (Server Ini){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[D]{C_RESET} 🧹 {C_RED}Bersihkan File Duplikat (*_tk1, *_tk2){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[0]{C_RESET} 🔙 {C_WHITE}Kembali ke Pilihan Server{C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}╰{'─'*iw}╯{C_RESET}\n")
            p = input_menyatu(f"{C_GREEN}➤ Pilih kategori [0-{len(kats)}], [J], atau [D]: {C_RESET}", lanjut_frame=False).strip().lower()
            if p == "0": srv_aktif = None
            if p == "j": return "j_global", kats
            if p == "d": return "d_global", kats
            if p.isdigit() and 1 <= int(p) <= len(kats): kat_aktif = kats[int(p)-1]["dir"]
        else:
            rel_kat = f"{srv_aktif}/{kat_aktif}"
            dp = os.path.join(folder_pesan, srv_aktif, kat_aktif)
            txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")]) if os.path.exists(dp) else []
            print(f"{C_CYAN}╭{'─'*iw}╮{C_RESET}")
            print(f"{C_CYAN}│{C_WHITE}{pad(f' 📂 {clean_name(kat_aktif)}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            if not txts:
                print(f"{C_CYAN}│{pad(f' {C_GRAY}(Belum ada file di kategori ini){C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            for i, f in enumerate(txts, 1):
                fp, rel = os.path.join(dp, f), f"{rel_kat}/{f}"
                ada_isi = os.path.exists(fp) and os.path.getsize(fp) > 0
                jml_ch = count_chid(cfg, rel)
                t_msg = f"{C_GREEN}[Msg:Ready]{C_RESET}" if ada_isi else f"{C_YELLOW}[Msg:Empty]{C_RESET}"
                t_ch = f"{C_GREEN}[ChID:{jml_ch}]{C_RESET}" if jml_ch > 0 else f"{C_RED}[No ChID]{C_RESET}"
                kanan = f"{t_msg}{t_ch} "
                _m_dup = re.search(r"_tk(\d+)\.txt$", f)
                _nama_dasar = clean_name(re.sub(r"_tk\d+\.txt$", ".txt", f))
                _tag_dup = ""
                if _m_dup:
                    _tks_f = sorted({int(v.get("token_ke", 0)) for v in load_cfg().get("channels", {}).values() if v.get("file") == rel and int(v.get("token_ke", 0)) > 0})
                    _tag_dup = f" {C_GREEN}[DUP:Tk#{','.join(str(x) for x in _tks_f)}]{C_RESET}" if _tks_f else f" {C_RED}[DUP:Kosong]{C_RESET}"
                _sisa_w = max(8, iw - 6 - vw(kanan) - vw(_tag_dup))
                kiri = f" {C_CYAN}[{i:02d}]{C_RESET} {C_WHITE}{trunc(_nama_dasar, _sisa_w)}{C_RESET}{_tag_dup}"
                print(f"{C_CYAN}│{C_RESET}{pad(kiri, iw - vw(kanan))}{kanan}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*iw}┤{C_RESET}")
            hw = 25
            m_baris = [
                (f" {C_CYAN}[1]{C_RESET} 📄 {C_GREEN}Buat File Baru{C_RESET}", f"{C_CYAN}[2]{C_RESET} 📝 {C_WHITE}Edit Isi Pesan{C_RESET}"),
                (f" {C_CYAN}[3]{C_RESET} 🧹 {C_YELLOW}Kosongkan Isi{C_RESET}", f"{C_CYAN}[4]{C_RESET} 📢 {C_WHITE}Atur Channel ID{C_RESET}"),
                (f" {C_CYAN}[5]{C_RESET} ⏳ {C_WHITE}Atur Waktu Jeda{C_RESET}", f"{C_CYAN}[6]{C_RESET} ❌ {C_RED}Hapus File{C_RESET}"),
                (f" {C_CYAN}[7]{C_RESET} ✨ {C_YELLOW}Format Variasi{C_RESET}", f"{C_CYAN}[8]{C_RESET} 📑 {C_GREEN}Duplikat Token{C_RESET}"),
            ]
            for l_col, r_col in m_baris:
                print(f"{C_CYAN}│{C_RESET}{pad(l_col, hw)}{pad(r_col, iw - hw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{C_RESET}{pad(f' {C_CYAN}[0]{C_RESET} 🔙 {C_WHITE}Kembali ke Daftar Kategori{C_RESET}', iw)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}╰{'─'*iw}╯{C_RESET}\n")
            p = input_menyatu(f"{C_GREEN}➤ Pilih menu [0-8]: {C_RESET}", lanjut_frame=False).strip()
            if p == "0": kat_aktif = None
            elif p == "1": return "1", rel_kat
            elif p == "5" and txts: return "5_kat", rel_kat
            elif p == "7": return "7_var", rel_kat
            elif p == "6" and txts: return "6_dup", rel_kat
            elif p in ("2", "3", "4", "8") and txts:
                ns = input_menyatu(f"{C_CYAN}➤ Pilih nomor file [1-{len(txts)}]: {C_RESET}", lanjut_frame=False).strip()
                if ns.isdigit() and 1 <= int(ns) <= len(txts): return p, f"{rel_kat}/{txts[int(ns)-1]}"
