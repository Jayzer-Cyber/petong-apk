
HISTORY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_history.json")
def muat_riwayat_vf():
    try:
        if os.path.exists(HISTORY_PATH):
            d = json.load(open(HISTORY_PATH, "r", encoding="utf-8"))
            if isinstance(d, list): return [str(x) for x in d if str(x).strip()][:12]
    except Exception: pass
    return []

def simpan_riwayat_vf(kw):
    kw = str(kw or "").strip()
    if not kw: return
    riw = [x for x in muat_riwayat_vf() if x.lower() != kw.lower()]
    riw.insert(0, kw)
    try: json.dump(riw[:12], open(HISTORY_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    except Exception: pass
