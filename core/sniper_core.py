import time
import os, json, re, shutil, subprocess, requests
_SESS = requests.Session()
from vend_finder import API_V9, ekstrak_world, ekstrak_harga_wl, format_harga_wl

FILE_WATCHLIST = "watchlist_vend.json"
MAX_WATCHLIST_USER = 5

def muat_watchlist():
    default_data = {"webhook_url": "", "auto_copy": True, "interval_detik": 8, "token_idx": 0, "items": []}
    if not os.path.exists(FILE_WATCHLIST):
        return default_data
    try:
        with open(FILE_WATCHLIST, "r", encoding="utf-8") as f:
            data = json.load(f)
            for k, v in default_data.items():
                data.setdefault(k, v)
            return data
    except Exception:
        return default_data

def simpan_watchlist(data):
    with open(FILE_WATCHLIST, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def salin_ke_clipboard(teks):
    if not teks or teks in ("-", "DM", "List World"):
        return False
    try:
        if shutil.which("termux-clipboard-set"):
            subprocess.run(["termux-clipboard-set", teks], timeout=3, check=True)
            return True
        elif os.name == "nt":
            subprocess.run(["clip"], input=teks.strip().encode("utf-8"), check=True)
            return True
        elif shutil.which("xclip"):
            subprocess.run(["xclip", "-selection", "clipboard"], input=teks.encode("utf-8"), check=True)
            return True
        elif shutil.which("pbcopy"):
            subprocess.run(["pbcopy"], input=teks.encode("utf-8"), check=True)
            return True
    except Exception:
        pass
    return False

def kirim_webhook_alert(webhook_url, item_nama, harga_teks, world, isi_pesan, channel_id):
    if not webhook_url or not webhook_url.startswith("http"):
        return
    try:
        payload = {
            "username": "Petong Vend Sniper",
            "embeds": [{
                "title": f"🎯 TARGET DITEMUKAN: {item_nama.upper()}",
                "color": 3066993,
                "fields": [
                    {"name": "Harga", "value": f"**{harga_teks}**", "inline": True},
                    {"name": "World", "value": f"`{world}`", "inline": True},
                    {"name": "Channel", "value": f"<#{channel_id}>", "inline": True},
                    {"name": "Pesan", "value": f"```{isi_pesan[:900]}```", "inline": False}
                ]
            }]
        }
        _SESS.post(webhook_url, json=payload, timeout=5)
    except Exception:
        pass

FILE_BLACKLIST = "blacklist_vend.json"

def muat_blacklist():
    if not os.path.exists(FILE_BLACKLIST):
        return {"users": [], "worlds": []}
    try:
        with open(FILE_BLACKLIST, "r", encoding="utf-8") as f:
            d = json.load(f)
            return {"users": [u.lower() for u in d.get("users", [])], "worlds": [w.upper() for w in d.get("worlds", [])]}
    except Exception:
        return {"users": [], "worlds": []}

def tambah_blacklist(username="", world=""):
    data = muat_blacklist()
    if username and username != "?" and username.lower() not in data["users"]:
        data["users"].append(username.lower())
    if world and world not in ("-", "DM", "List World") and world.upper() not in data["worlds"]:
        data["worlds"].append(world.upper())
    with open(FILE_BLACKLIST, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def evaluasi_pesan_sniper(teks_bersih, daftar_watchlist, author_name=""):
    bl = muat_blacklist()
    if author_name and author_name.lower() in bl["users"]:
        return None
    kl = teks_bersih.lower()
    pola_beli = r"\b(?:wtb|buy|buying|beli|lf|looking\s+for)\b"
    pola_jual = r"\b(?:wts|sell|selling|jual)\b"

    if re.search(pola_beli, kl) and not re.search(pola_jual, kl):
        return None

    baris_list = [b.strip() for b in teks_bersih.splitlines() if b.strip()] or [teks_bersih]

    for item in daftar_watchlist:
        if not item.get("aktif", True):
            continue
        keyword = item["keyword"].lower().strip()
        if not keyword or keyword not in kl:
            continue

        excludes = [x.strip().lower() for x in item.get("exclude", []) if x.strip()]
        if any(ex in kl for ex in excludes):
            continue

        kw_words = keyword.split()
        baris_cocok = [b for b in baris_list if all(w in b.lower() for w in kw_words)]
        baris_item = next(iter(baris_cocok), "")
        if not baris_item:
            baris_item = next((b for b in baris_list if keyword in b.lower()), teks_bersih)

        kw_pertama = next(iter(kw_words), "")
        if baris_item and kw_pertama:
            pos_kw = baris_item.lower().find(kw_pertama)
            if pos_kw > 0:
                baris_item = baris_item[pos_kw:].strip()

        wl, is_polos, _ = ekstrak_harga_wl(teks_bersih, baris_item, kw_words)
        if wl is None:
            continue

        polos_dl = bool(is_polos and float(wl) < 100)
        harga_akhir = float(wl * 100 if polos_dl else wl)
        if 0 < harga_akhir <= float(item["max_wl"]):
            world = ekstrak_world(teks_bersih, baris_item, kw_words) or "-"
            if world.upper() in bl["worlds"]:
                continue
            harga_teks = format_harga_wl(wl, polos_dl)
            return (item, harga_akhir, harga_teks, world)

    return None

def ambil_pesan_channel(channel_id, token, after_id=None, limit=20, halaman=1):
    from core.safety_guard import request_aman, is_token_terkunci, is_token_cooldown
    if is_token_terkunci(token)[0]:
        return [], -403
    cd, sisa_cd = is_token_cooldown(token)
    if cd:
        return [], float(max(1, sisa_cd))
    semua_pesan = []
    before_id = None
    ref = f"https://discord.com{channel_id}"
    for _ in range(max(1, halaman)):
        url = f"{API_V9}/channels/{channel_id}/messages?limit={limit}"
        if after_id:
            url += f"&after={after_id}"
        elif before_id:
            url += f"&before={before_id}"
        resp = None
        try:
            resp = request_aman("GET", url, token, referer=ref, timeout=8)
            if resp is None:
                if is_token_terkunci(token)[0]:
                    return semua_pesan, -403
                return semua_pesan, 5
            if resp.status_code == 200:
                batch = resp.json()
                if not batch or not isinstance(batch, list):
                    break
                semua_pesan.extend(batch)
                if after_id or len(batch) < limit:
                    break
                before_id = batch[-1].get("id")
                time.sleep(0.15)
            elif resp.status_code == 401:
                return semua_pesan, -401
            elif resp.status_code == 403:
                return semua_pesan, -403
            elif resp.status_code == 429:
                ra = float(resp.json().get("retry_after", 5))
                return semua_pesan, ra
            else:
                break
        except Exception:
            break
        finally:
            if resp is not None:
                try:
                    resp.close()
                except Exception:
                    pass
    return semua_pesan, 0
