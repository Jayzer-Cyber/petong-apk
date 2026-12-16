import os, re, json, time
from colorama import Fore
from utils import bersihkan_layar, tampilkan_banner
from ui_input import input_menyatu, reset_frame_input
from menu import garis_atas, garis_tengah, garis_bawah, cetak_baris

def _eksekusi_hapus(cfg, rel_list):
    rel_set = set(rel_list)
    for rel in rel_set:
        fp = os.path.join("pesan", rel)
        if os.path.exists(fp):
            os.remove(fp)
    cfg["channels"] = {k: v for k, v in cfg.get("channels", {}).items() if v.get("file") not in rel_set}
    with open("config.json", "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
    print()
    garis_atas("✅ FILE DUPLIKAT DIHAPUS")
    cetak_baris(f"{Fore.GREEN}✔ {len(rel_set)} file duplikat & pemetaannya dihapus.")
    cetak_baris(f"{Fore.WHITE}ℹ Seluruh file utama tetap aman.")
    garis_bawah()
    time.sleep(1.5)

def bersihkan_duplikat_global(cfg):
    semua_dup, tk_ada = [], set()
    for root_d, _, files_d in os.walk("pesan"):
        for fn in files_d:
            m = re.search(r"_tk(\d+)\.txt$", fn)
            if m:
                rel = os.path.relpath(os.path.join(root_d, fn), "pesan").replace("\\", "/")
                semua_dup.append((rel, int(m.group(1))))
                tk_ada.add(int(m.group(1)))
    bersihkan_layar(); tampilkan_banner(); reset_frame_input()
    garis_atas("🧹 BERSIHKAN DUPLIKAT (SEMUA KATEGORI)")
    if not semua_dup:
        cetak_baris(f"{Fore.YELLOW}ℹ Tidak ada file duplikat (*_tk1, *_tk2).")
        garis_bawah()
        input_menyatu(Fore.YELLOW + "➤ Tekan Enter untuk kembali...", lanjut_frame=False)
        return
    cetak_baris(f"{Fore.WHITE}Total Ditemukan: {Fore.CYAN}{len(semua_dup)} file duplikat")
    garis_tengah()
    cetak_baris(f"{Fore.RED}[A]{Fore.WHITE} Hapus SEMUA Duplikat (*_tk1, *_tk2...)")
    for tn in sorted(tk_ada):
        jml = sum(1 for _, t in semua_dup if t == tn)
        cetak_baris(f"{Fore.YELLOW}[{tn}]{Fore.WHITE} Hapus Semua Duplikat Token #{tn} ({jml} file)")
    cetak_baris(f"{Fore.GREEN}{Fore.WHITE} [0] Batal / Kembali")
    garis_bawah()
    pil = input_menyatu(Fore.GREEN + "➤ Pilih opsi [A / nomor token / 0]: " + Fore.WHITE, lanjut_frame=False).strip().upper()
    if pil == "A":
        t_list = [r for r, _ in semua_dup]
    elif pil.isdigit() and int(pil) in tk_ada:
        t_list = [r for r, t in semua_dup if t == int(pil)]
    else:
        return
    if input_menyatu(Fore.RED + f"➤ Yakin hapus {len(t_list)} file duplikat? (y/n): " + Fore.WHITE, lanjut_frame=False).strip().lower() == "y":
        _eksekusi_hapus(cfg, t_list)

def hapus_duplikat_kategori(cfg, target):
    dp = os.path.join("pesan", target)
    txts = sorted([f for f in os.listdir(dp) if f.endswith(".txt")]) if os.path.exists(dp) else []
    dups = [f for f in txts if re.search(r"_tk\d+\.txt$", f)]
    tks = sorted({int(re.search(r"_tk(\d+)\.txt$", f).group(1)) for f in dups})
    print()
    garis_atas("🗑️  HAPUS FILE DUPLIKAT (KATEGORI INI)")
    if not dups:
        cetak_baris(f"{Fore.YELLOW}ℹ Tidak ada file duplikat di kategori ini.")
        cetak_baris(f"{Fore.WHITE}ℹ File utama tidak dapat dihapus.")
        garis_bawah(); time.sleep(1.5); return
    cetak_baris(f"{Fore.GREEN}{Fore.WHITE} Hapus 1 File Duplikat Tertentu")
    cetak_baris(f"{Fore.RED}{Fore.WHITE} Hapus SEMUA Duplikat Kategori Ini ({len(dups)})")
    for tn in tks:
        cetak_baris(f"{Fore.YELLOW}[T{tn}]{Fore.WHITE} Hapus Semua Duplikat Token #{tn}")
    cetak_baris(f"{Fore.CYAN}{Fore.WHITE} [0] Batal")
    garis_bawah()
    aksi = input_menyatu(Fore.GREEN + "➤ Pilih mode [1 / 2 / T1.. / 0]: " + Fore.WHITE, lanjut_frame=False).strip().upper()
    if aksi == "1":
        nf = input_menyatu(Fore.CYAN + f"➤ Nomor file duplikat [1-{len(txts)}]: " + Fore.WHITE, lanjut_frame=False).strip()
        if not (nf.isdigit() and 1 <= int(nf) <= len(txts)): return
        fn = txts[int(nf) - 1]
        if not re.search(r"_tk\d+\.txt$", fn):
            print(); garis_atas("🛡️  FILE UTAMA DILINDUNGI")
            cetak_baris(f"{Fore.RED}✘ File utama tidak dapat dihapus!")
            cetak_baris(f"{Fore.WHITE}ℹ Gunakan Kosongkan Isi jika perlu.")
            garis_bawah(); time.sleep(1.6); return
        if input_menyatu(Fore.RED + f"➤ Yakin hapus '{fn}'? (y/n): " + Fore.WHITE, lanjut_frame=False).strip().lower() == "y":
            _eksekusi_hapus(cfg, [f"{target}/{fn}"])
    elif aksi == "2" or (aksi.startswith("T") and aksi[1:].isdigit()):
        lst = dups if aksi == "2" else [f for f in dups if f.endswith(f"_tk{int(aksi[1:])}.txt")]
        if lst and input_menyatu(Fore.RED + f"➤ Yakin hapus {len(lst)} file duplikat? (y/n): " + Fore.WHITE, lanjut_frame=False).strip().lower() == "y":
            _eksekusi_hapus(cfg, [f"{target}/{f}" for f in lst])
