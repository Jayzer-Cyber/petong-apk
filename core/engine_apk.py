import os
import re
import json
import time
import random
import threading
from datetime import datetime, timezone, timedelta

from core.safety_guard import buat_headers_aman, simulasi_mengetik, is_token_cooldown, request_aman
from core.discord_api import cek_slowmode_channel, verifikasi_pesan_terkirim, hapus_pesan_lama

BASE_API = "https://discord.com"

def proses_spintax(teks):
    pola = re.compile(r"\{([^{}]+)\}")
    while pola.search(teks):
        teks = pola.sub(lambda m: random.choice(m.group(1).split("|")), teks)
    return teks

def catat_log(log_path, teks):
    try:
        wib = datetime.now(timezone(timedelta(hours=7))).strftime("%d-%m %H:%M:%S")
        lama = open(log_path, encoding="utf-8").readlines() if os.path.exists(log_path) else []
        lama.append(f"[{wib}] {teks}\n")
        open(log_path, "w", encoding="utf-8").writelines(lama[-150:])
    except Exception:
        pass

def auto_fix_pesan(cid, token, teks_asli, cfg, pesan_dir, rel_file):
    try:
        mb = int(cfg.get("autofix_max_baris", 9))
        sep = str(cfg.get("autofix_pemisah", "|"))
        sf = bool(cfg.get("autofix_simpan_file", False))
        r_ref = request_aman("GET", f"{BASE_API}/channels/{cid}/messages?limit=15", token, referer=f"https://discord.com{cid}", timeout=10)
        if r_ref is not None and r_ref.status_code == 200 and isinstance(r_ref.json(), list):
            brs = [len((m.get("content") or "").strip().splitlines()) for m in r_ref.json() if not m.get("author", {}).get("bot") and (m.get("content") or "").strip()]
            if brs:
                mb = min(mb, max(5, sorted(brs)[len(brs) // 2]))
        isi = [b.strip() for b in teks_asli.splitlines() if b.strip()]
        if not isi:
            return False, teks_asli
        if len(isi) > mb and len(isi) >= 4:
            tgh, pad, i = isi[1:-1], [], 0
            while i < len(tgh):
                if i + 1 < len(tgh) and len(tgh[i]) + len(tgh[i + 1]) <= 72:
                    pad.append(f"{tgh[i]} {sep} {tgh[i + 1]}")
                    i += 2
                else:
                    pad.append(tgh[i])
                    i += 1
            hasil = [isi[0]] + pad + [isi[-1]]
        else:
            hasil = isi
        baru = "\n".join(hasil).strip()
        if not baru or baru == teks_asli.strip():
            return False, teks_asli
        if sf and rel_file:
            pf = os.path.join(pesan_dir, rel_file)
            if os.path.exists(pf):
                open(pf, "w", encoding="utf-8").write(baru + "\n")
        return True, baru
    except Exception:
        return False, teks_asli

def jalankan_worker_autopost(data_dir, cfg, state, on_progress, on_card_update):
    tok_path = os.path.join(data_dir, "token.txt")
    pesan_dir = os.path.join(data_dir, "pesan")
    log_path = os.path.join(data_dir, "log_gagal.txt")

    tokens = [x.strip() for x in open(tok_path, encoding="utf-8") if x.strip()] if os.path.exists(tok_path) else []
    if not tokens:
        on_progress(0.0, "⚠️ Token kosong! Tambahkan token di Tab Pesan & Token.")
        state["aktif"] = False
        return

    antrean = []
    for k_cid, inf in cfg.get("channels", {}).items():
        rel = inf.get("file", "")
        srv = state.get("server", "Keduanya")
        if srv == "Nemo" and "ihemo" in rel.lower():
            continue
        if srv == "iHemo" and "nemo" in rel.lower():
            continue
        pf = os.path.join(pesan_dir, rel)
        if not os.path.exists(pf):
            continue
        isi = open(pf, encoding="utf-8").read().strip()
        if not isi:
            continue
        rtk = inf.get("token_ke", 1)
        tk_no = int(rtk[0]) if isinstance(rtk, list) and rtk else int(rtk or 1)
        if tk_no < 1 or tk_no > len(tokens):
            continue
        cid_murni = str(k_cid).partition(":")[0][0]
        antrean.append({
            "key": k_cid, "cid": cid_murni, "nm": os.path.basename(rel), "rel": rel,
            "tk_no": tk_no, "token": tokens[tk_no - 1], "teks": isi,
            "jeda": max(15, int(inf.get("jeda", cfg.get("waktu_jeda", 30)))),
            "next_ts": 0, "stop": False, "af_cnt": 0, "last_id": None
        })

    if not antrean:
        on_progress(0.0, "⚠️ Tidak ada channel aktif untuk server terpilih.")
        state["aktif"] = False
        return

    while state.get("aktif"):
        skrg = time.time()
        siap = [a for a in antrean if not a["stop"] and skrg >= a["next_ts"]]
        if not siap:
            aktif_sisa = [a["next_ts"] - skrg for a in antrean if not a["stop"]]
            if not aktif_sisa:
                on_progress(0.0, "⛔ Semua channel berhenti (Stop: Bot Mod / Limit).")
                state["aktif"] = False
                break
            tunggu = max(1, int(min(aktif_sisa)))
            on_progress(0.15, f"⏳ Menunggu jadwal kirim berikutnya ({tunggu}d)...")
            time.sleep(1)
            continue

        item = siap[0]
        on_progress(0.45, f"⌨️ Mengetik di {item['nm']} (T#{item['tk_no']:02d})...")
        ref_url = f"https://discord.com{item['cid']}"
        headers = buat_headers_aman(item["token"], referer=ref_url)
        if cfg.get("hapus_pesan_lama"):
            hapus_pesan_lama(item["cid"], {"last_message_id": item["last_id"]}, headers)

        simulasi_mengetik(item["cid"], item["token"])
        on_progress(0.75, f"📤 Mengirim {item['nm']}...")
        kirim_txt = proses_spintax(item["teks"]) if cfg.get("auto_variasi_pesan", True) else item["teks"]
        r = request_aman("POST", f"{BASE_API}/channels/{item['cid']}/messages", item["token"], referer=ref_url, json={"content": kirim_txt}, timeout=15)

        if r is not None and r.status_code in (200, 201):
            mid = r.json().get("id")
            ok_v, ket_v = verifikasi_pesan_terkirim(item["cid"], mid, headers)
            sm = cek_slowmode_channel(item["cid"], headers)
            if ok_v:
                item["last_id"] = mid
                jit = random.randint(1, 5) if cfg.get("auto_jitter", True) else 0
                tot_j = max(sm, item["jeda"]) + jit
                item["next_ts"] = time.time() + tot_j
                on_card_update(item["nm"], item["tk_no"], f"Terkirim • Jeda {tot_j}d", "#15382E", "#2EE59D")
                on_progress(1.0, f"✔ Terkirim: {item['nm']} (Jeda {tot_j}d)")
            else:
                mr = int(cfg.get("autofix_max_retry", 1))
                ok_af = False
                if cfg.get("auto_fix_format", True) and item["af_cnt"] < mr:
                    item["af_cnt"] += 1
                    ok_af, baru_txt = auto_fix_pesan(item["cid"], item["token"], kirim_txt, cfg, pesan_dir, item["rel"])
                    if ok_af:
                        item["teks"] = baru_txt
                if ok_af:
                    j_ul = sm if sm > 0 else 2
                    item["next_ts"] = time.time() + j_ul
                    on_card_update(item["nm"], item["tk_no"], f"Auto-Fix • Tunggu {j_ul}d", "#45270A", "#FBBF24")
                    catat_log(log_path, f"🩹 AUTO-FIX {item['nm']} -> Kirim ulang dalam {j_ul}d")
                else:
                    item["stop"] = True
                    on_card_update(item["nm"], item["tk_no"], "Stop: Bot Mod", "#3F151B", "#F87171")
                    catat_log(log_path, f"⛔ TERHAPUS BOT ({ket_v}) di {item['nm']}")
        else:
            code = r.status_code if r is not None else 0
            item["next_ts"] = time.time() + 30
            on_card_update(item["nm"], item["tk_no"], f"Limit/Err ({code})", "#45270A", "#FBBF24")
            catat_log(log_path, f"⚠️ Gagal kirim {item['nm']} (HTTP {code})")
        time.sleep(2)
