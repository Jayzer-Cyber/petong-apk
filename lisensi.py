import base64, hashlib, hmac, json, os, subprocess, sys, time
from datetime import datetime, timezone
import requests, threading

WEBHOOK_MONITOR = "https://discord.com/api/webhooks/1576501313246593075/rW3FO4ai7PlZDxMlMg7-LZeWGeSCa_gHuzFpgjfBauB67daY8Qbh1KIMncmk5yU0kDP6"
_HB_STARTED = False
RAHASIA_ADMIN = b"POSTDC_KUNCI_RAHASIA_2026_99812"
KONTAK_ADMIN = "0818-0844-2098"
FILE_LISENSI = ".lisensi.dat"
FILE_AKTIVASI = ".aktivasi.dat"
URL_STATUS_ONLINE = "https://api.github.com/repos/Jayzer-Cyber/Auto-Post-Chanel-DC/contents/lisensi_status.json"

def _info_perangkat():
    try:
        from jnius import autoclass
        Build = autoclass("android.os.Build")
        return f"{Build.MANUFACTURER} {Build.MODEL}".strip()
    except Exception:
        pass
    try:
        out = subprocess.check_output(["getprop", "ro.product.model"], stderr=subprocess.DEVNULL).decode().strip()
        if out: return out
    except Exception:
        pass
    return "Android-APK"

def kirim_heartbeat_sekali(dev_id, mode_akses="VOUCHER"):
    if not WEBHOOK_MONITOR.startswith("https://"): return
    try:
        requests.post(WEBHOOK_MONITOR, json={"username": "Petong Telemetry", "content": f"HB|{dev_id}|{_info_perangkat()}|{mode_akses}|{int(time.time())}"}, timeout=6)
    except Exception:
        pass

def mulai_heartbeat_background(dev_id, mode_akses="VOUCHER"):
    global _HB_STARTED
    if _HB_STARTED: return
    _HB_STARTED = True
    def _loop():
        while True:
            kirim_heartbeat_sekali(dev_id, mode_akses)
            if mode_akses == "FREE_PROMO":
                ok_bg, msg_bg, _ = cek_server_dan_exp(dev_id, 0)
                if not ok_bg and msg_bg in ("PROMO_HABIS", "MAINTENANCE_AKTIF"):
                    from bg_state import BG_STATE
                    BG_STATE["stop_event"].set()
                    BG_STATE["aktif"] = False
            time.sleep(240)
    threading.Thread(target=_loop, name="LicenseHeartbeat", daemon=True).start()

def dapatkan_device_id():
    sumber = []
    try:
        from jnius import autoclass
        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        SettingsSecure = autoclass("android.provider.Settings$Secure")
        Build = autoclass("android.os.Build")
        aid = SettingsSecure.getString(PythonActivity.mActivity.getContentResolver(), SettingsSecure.ANDROID_ID)
        if aid and str(aid).lower() not in ("unknown", "9774d56d682e549c"):
            sumber.append(str(aid))
        if Build.MODEL:
            sumber.append(str(Build.MODEL))
    except Exception:
        pass
    if not sumber:
        for cmd in [["getprop", "ro.serialno"], ["getprop", "ro.product.model"], ["getprop", "ro.build.id"]]:
            try:
                out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode().strip()
                if out and out.lower() != "unknown": sumber.append(out)
            except Exception:
                pass
    if not sumber: sumber.append(os.path.expanduser("~"))
    h = hashlib.sha256("|".join(sumber).encode()).hexdigest().upper()
    return f"DC-{h[:4]}-{h[4:8]}-{h[8:12]}"

def ambil_waktu_online():
    for url in ["https://discord.com", "https://google.com"]:
        try:
            r = requests.head(url, timeout=8)
            tgl = r.headers.get("Date")
            if tgl:
                return int(datetime.strptime(tgl, "%a, %d %b %Y %H:%M:%S %Z").replace(tzinfo=timezone.utc).timestamp())
        except Exception:
            continue
    return None

def cek_server_dan_exp(dev_id, exp_lokal):
    exp_final = exp_lokal
    try:
        r = None
        for _u in (URL_STATUS_ONLINE, "https://githubusercontent.com"):
            try:
                _rt = requests.get(_u, headers={"Accept": "application/vnd.github.raw+json"}, timeout=8)
                if _rt.status_code == 200:
                    r = _rt
                    break
            except Exception:
                pass
        if r is None: return True, "Offline fallback", exp_final
        data = r.json()
        if not data.get("mode_online", True): return True, "Mode Offline Aktif", exp_final
        if data.get("maintenance", False) and dev_id not in data.get("maintenance_whitelist", []):
            return False, "MAINTENANCE_AKTIF", exp_final
        if not data.get("voucher_wajib", True):
            if dev_id in data.get("promo_blocked", []): return False, "PROMO_HABIS", exp_final
            return True, "FREE_PROMO", exp_final
        users_map = data.get("users", {})
        if dev_id in users_map:
            info = users_map[dev_id]
            if isinstance(info, dict):
                if not info.get("aktif", True): return False, "Akses perangkat ini dinonaktifkan (OFF) oleh Admin!", exp_final
                if int(info.get("exp_ts", 0)) > 0: exp_final = int(info["exp_ts"])
            elif not bool(info): return False, "Akses perangkat ini dinonaktifkan (OFF) oleh Admin!", exp_final
    except Exception:
        pass
    return True, "OK", exp_final

def muat_atau_buat_exp_lokal(token_str, nilai_angka, waktu_sekarang):
    if nilai_angka > 36500: return nilai_angka
    h_tok = hashlib.sha256(token_str.strip().encode()).hexdigest()[:16]
    if os.path.exists(FILE_AKTIVASI):
        try:
            d = json.load(open(FILE_AKTIVASI, "r", encoding="utf-8"))
            if d.get("hash") == h_tok and int(d.get("exp_ts", 0)) > 0: return int(d["exp_ts"])
        except Exception: pass
    exp_baru = int(waktu_sekarang) + (nilai_angka * 86400)
    try: json.dump({"hash": h_tok, "activated_at": int(waktu_sekarang), "exp_ts": exp_baru}, open(FILE_AKTIVASI, "w", encoding="utf-8"))
    except Exception: pass
    return exp_baru

def verifikasi_token_lisensi(token_str, dev_id, waktu_sekarang):
    try:
        bagian = base64.urlsafe_b64decode(token_str.strip().encode()).decode().split("|")
        if len(bagian) != 4: return False, "Format token tidak valid.", 0
        t_dev, t_val_str, t_salt, t_sig = bagian
        if t_dev != dev_id: return False, "Token ini terdaftar untuk perangkat (HP) lain!", 0
        sig_benar = hmac.new(RAHASIA_ADMIN, f"{t_dev}|{t_val_str}|{t_salt}".encode(), hashlib.sha256).hexdigest()[:24]
        if not hmac.compare_digest(t_sig, sig_benar): return False, "Tanda tangan lisensi palsu atau rusak!", 0
        exp_ts = muat_atau_buat_exp_lokal(token_str, int(t_val_str), waktu_sekarang)
        ok_srv, msg_srv, exp_ts = cek_server_dan_exp(dev_id, exp_ts)
        if not ok_srv: return False, msg_srv, exp_ts
        try:
            h_tok = hashlib.sha256(token_str.strip().encode()).hexdigest()[:16]
            json.dump({"hash": h_tok, "activated_at": int(waktu_sekarang), "exp_ts": exp_ts}, open(FILE_AKTIVASI, "w", encoding="utf-8"))
        except Exception: pass
        if waktu_sekarang >= exp_ts: return False, "Masa sewa lisensi Anda telah HABIS!", exp_ts
        return True, "Lisensi Aktif", exp_ts
    except Exception:
        return False, "Kode token rusak atau salah ketik.", 0

def format_sisa_sewa(exp_ts, waktu_sekarang):
    s = max(0, int(exp_ts - waktu_sekarang))
    return f"{s // 86400} Hari {(s % 86400) // 3600} Jam {(s % 3600) // 60} Menit {s % 60} Detik"

def ambil_exp_timestamp():
    if os.path.exists(FILE_AKTIVASI):
        try: return int(json.load(open(FILE_AKTIVASI, "r", encoding="utf-8")).get("exp_ts", 0)) or None
        except Exception: pass
    return None

def ambil_info_sisa_sewa():
    exp_ts = ambil_exp_timestamp()
    return format_sisa_sewa(exp_ts, time.time()) if exp_ts else None

def tampilkan_layar_maintenance(): pass

_CACHE_LIS_UI = {"ts": 0, "res": None}
def cek_status_lisensi_ui():
    if _CACHE_LIS_UI["res"] and (time.time() - _CACHE_LIS_UI["ts"]) < 60:
        return _CACHE_LIS_UI["res"]
    res = _cek_status_lisensi_ui_inti()
    if res[0] in ("OK", "MAINTENANCE"):
        _CACHE_LIS_UI["ts"] = time.time()
        _CACHE_LIS_UI["res"] = res
    return res

def _cek_status_lisensi_ui_inti():
    dev_id = dapatkan_device_id()
    ok_init, msg_init, _ = cek_server_dan_exp(dev_id, 0)
    if not ok_init and msg_init == "MAINTENANCE_AKTIF":
        return "MAINTENANCE", "Sistem sedang pemeliharaan oleh Admin.", dev_id
    if ok_init and msg_init == "FREE_PROMO":
        mulai_heartbeat_background(dev_id, "FREE_PROMO")
        return "OK", "MODE PROMOSI GRATIS AKTIF", dev_id
    mulai_heartbeat_background(dev_id, "VOUCHER")
    waktu_now = ambil_waktu_online()
    if waktu_now is None:
        return "OFFLINE", "Gagal terhubung ke server waktu. Cek koneksi internet!", dev_id
    if os.path.exists(FILE_LISENSI):
        try:
            saved_token = open(FILE_LISENSI, "r", encoding="utf-8").read().strip()
            ok, msg, exp_ts = verifikasi_token_lisensi(saved_token, dev_id, waktu_now)
            if ok: return "OK", format_sisa_sewa(exp_ts, waktu_now), dev_id
            if msg == "MAINTENANCE_AKTIF": return "MAINTENANCE", "Sistem sedang pemeliharaan oleh Admin.", dev_id
            return "BUTUH_TOKEN", msg, dev_id
        except Exception: pass
    return "BUTUH_TOKEN", "Masukkan token lisensi dari Admin untuk mulai.", dev_id

def aktivasi_token_ui(tkn):
    dev_id = dapatkan_device_id()
    waktu_now = ambil_waktu_online()
    if waktu_now is None: return False, "Koneksi internet bermasalah."
    ok, msg, exp_ts = verifikasi_token_lisensi(tkn, dev_id, waktu_now)
    if ok:
        open(FILE_LISENSI, "w", encoding="utf-8").write(tkn.strip())
        return True, format_sisa_sewa(exp_ts, waktu_now)
    return False, msg

def cek_akses_lisensi():
    st, msg, _ = cek_status_lisensi_ui()
    if st == "OK": return msg
    sys.exit(0)
