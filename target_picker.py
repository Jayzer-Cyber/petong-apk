import os, json
from vend_finder import (
    C_CYAN, C_YELLOW, C_WHITE, C_GREEN, C_RED, C_RESET,
    IW, PESAN_DIR, vw, pad, trunc, clean_name, load_cfg,
    get_kategori_list, bersihkan_layar, reset_frame_input, input_frame_vf
)

FILE_WL = "watchlist_vend.json"

def _muat_saved_rel():
    if not os.path.exists(FILE_WL):
        return []
    try:
        data = json.load(open(FILE_WL, "r", encoding="utf-8"))
        return data.get("saved_targets", [])
    except Exception:
        return []

def _simpan_saved_rel(rel_list):
    data = {}
    if os.path.exists(FILE_WL):
        try:
            data = json.load(open(FILE_WL, "r", encoding="utf-8"))
        except Exception:
            data = {}
    data["saved_targets"] = list(rel_list)
    with open(FILE_WL, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def _bangun_keranjang_dari_rel(rel_list, chs):
    ker = {}
    for rel in rel_list:
        fp = os.path.join(PESAN_DIR, rel)
        if not os.path.exists(fp):
            continue
        sub = [(next(iter(str(c).split(":"))), i) for c, i in chs.items() if i.get("file") == rel]
        if sub:
            ker[rel] = (clean_name(os.path.basename(rel)), sub)
    return ker

def _parse_pilihan(teks_in, batas):
    hasil = []
    for bag in teks_in.split(","):
        bag = bag.strip()
        if "-" in bag:
            p = bag.split("-")
            if len(p) == 2:
                s1, s2 = next(iter(p)).strip(), p[-1].strip()
                if s1.isdigit() and s2.isdigit():
                    a, b = int(s1), int(s2)
                    for x in range(min(a, b), max(a, b) + 1):
                        if 1 <= x <= batas and (x - 1) not in hasil:
                            hasil.append(x - 1)
        elif bag.isdigit():
            x = int(bag)
            if 1 <= x <= batas and (x - 1) not in hasil:
                hasil.append(x - 1)
    return hasil

def pilih_target_keranjang(mode="SELL"):
    kat = None
    z0 = chr(91) + "0" + chr(93)
    chs_awal = load_cfg().get("channels", {})
    keranjang = _bangun_keranjang_dari_rel(_muat_saved_rel(), chs_awal)

    while True:
        bersihkan_layar(); reset_frame_input()
        chs = load_cfg().get("channels", {})
        if kat is None:
            kats = get_kategori_list()
            print(f"{C_CYAN}╭{'─'*IW}╮\n│{C_YELLOW}{pad(f' ⚡ VEND FINDER [{mode}]', IW)}{C_RESET}{C_CYAN}│\n├{'─'*IW}┤{C_RESET}")
            for i, k in enumerate(kats, 1):
                st = f"{C_GREEN}[{k['ch']} ChID]{C_RESET} " if k["ch"] > 0 else f"{C_RED}[0 ChID]{C_RESET} "
                nm = trunc(k["nama"], IW - 7 - vw(st))
                print(f"{C_CYAN}│{C_RESET}{pad(f' {C_CYAN}[{i:02d}]{C_RESET} {C_WHITE}{nm}{C_RESET}', IW - vw(st))}{st}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*IW}┤{C_RESET}")
            if keranjang:
                semua_ch, seen = [], set()
                for _, ch_l in keranjang.values():
                    for cu, iu in ch_l:
                        if cu not in seen:
                            seen.add(cu); semua_ch.append((cu, iu))
                print(f"{C_CYAN}│{C_GREEN}{pad(f' 🛒 Tersimpan: {len(keranjang)} Sub-Kat ({len(semua_ch)} Ch)', IW)}{C_RESET}{C_CYAN}│{C_RESET}")
                print(f"{C_CYAN}│{pad(f' {C_GREEN}[S]{C_RESET} 🚀 {C_GREEN}Mulai Scan Pilihan Tersimpan{C_RESET}', IW)}{C_CYAN}│{C_RESET}")
                print(f"{C_CYAN}│{pad(f' {C_YELLOW}[R]{C_RESET} 🧹 {C_YELLOW}Reset / Kosongkan Keranjang{C_RESET}', IW)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}[A]{C_RESET} 🌐 {C_YELLOW}Cari Semua Kategori (Global Cepat){C_RESET}', IW)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_RED}{z0}{C_RESET} ❌ {C_WHITE}Keluar{C_RESET}', IW)}{C_CYAN}│\n╰{'─'*IW}╯{C_RESET}")
            prompt_k = f"\n{C_GREEN}➤ Pilih [1-{len(kats)}], [S] Mulai, [R] Reset, [A], {z0}: {C_RESET}" if keranjang else f"\n{C_GREEN}➤ Pilih kategori [1-{len(kats)}], [A], {z0}: {C_RESET}"
            p = input_frame_vf(prompt_k).strip().lower()
            if p == "0": return None, None
            if p == "r" and keranjang:
                keranjang.clear()
                _simpan_saved_rel([])
                continue
            if p == "s" and keranjang:
                semua_ch, seen, nms = [], set(), []
                for nm_s, ch_l in keranjang.values():
                    nms.append(nm_s)
                    for cu, iu in ch_l:
                        if cu not in seen:
                            seen.add(cu); semua_ch.append((cu, iu))
                lbl = next(iter(nms)) if len(nms) == 1 else f"{len(nms)} Sub-Kat ({len(semua_ch)} Ch)"
                return lbl, semua_ch
            if p == "a":
                seen, lst = set(), []
                for c, i in chs.items():
                    if i.get("file"):
                        cm = next(iter(str(c).split(":")))
                        if cm not in seen:
                            seen.add(cm); lst.append((cm, i))
                return "Semua Kategori (Global)", lst
            if p.isdigit() and 1 <= int(p) <= len(kats):
                kat = kats[int(p) - 1]["dir"]
        else:
            dp = os.path.join(PESAN_DIR, kat)
            txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")]) if os.path.exists(dp) else []
            print(f"{C_CYAN}╭{'─'*IW}╮\n│{C_WHITE}{pad(f' 📂 {clean_name(kat)}', IW)}{C_CYAN}│\n├{'─'*IW}┤{C_RESET}")
            for i, f in enumerate(txts, 1):
                rel = f"{kat}/{f}"
                jc = sum(1 for v in chs.values() if v.get("file") == rel)
                mk = f"{C_YELLOW}✓{C_RESET}" if rel in keranjang else " "
                st = f"{C_GREEN}[{jc} Ch]{C_RESET} " if jc > 0 else f"{C_RED}[0 Ch]{C_RESET} "
                nm = trunc(clean_name(f), IW - 8 - vw(st))
                print(f"{C_CYAN}│{mk}{C_CYAN}[{i:02d}]{C_RESET} {C_WHITE}{pad(nm, IW - 7 - vw(st))}{st}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}├{'─'*IW}┤\n│{pad(f' {C_CYAN}[A]{C_RESET} 🌐 {C_YELLOW}Tambah Semua Sub-Kategori Ini{C_RESET}', IW)}{C_CYAN}│{C_RESET}")
            print(f"{C_CYAN}│{pad(f' {C_CYAN}{z0}{C_RESET} 🔙 {C_WHITE}Kembali ke Daftar Kategori{C_RESET}', IW)}{C_CYAN}│\n╰{'─'*IW}╯{C_RESET}")
            p = input_frame_vf(f"\n{C_GREEN}➤ Pilih (1 / 1,3 / 1-4 / A / 0): {C_RESET}").strip().lower()
            if p == "0": kat = None
            elif p == "a":
                for f in txts:
                    rel = f"{kat}/{f}"
                    sub = [(next(iter(str(c).split(":"))), i) for c, i in chs.items() if i.get("file") == rel]
                    if sub: keranjang[rel] = (clean_name(f), sub)
                _simpan_saved_rel(keranjang.keys())
                kat = None
            else:
                idxs = _parse_pilihan(p, len(txts))
                if idxs:
                    for idx_s in idxs:
                        f = txts[idx_s]; rel = f"{kat}/{f}"
                        sub = [(next(iter(str(c).split(":"))), i) for c, i in chs.items() if i.get("file") == rel]
                        if rel in keranjang: del keranjang[rel]
                        elif sub: keranjang[rel] = (clean_name(f), sub)
                    _simpan_saved_rel(keranjang.keys())
                    kat = None
