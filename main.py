# --- OTA_PERSIST_LOCK ---
import os as _os, sys as _sys, shutil as _shutil
def _kunci_prioritas_ota():
    try:
        base = _os.path.dirname(_os.path.abspath(__file__))
        kandidat = [
            _os.path.join(base, "ota_updates"),
            _os.path.join(_os.path.dirname(base), "ota_updates"),
            _os.path.expanduser("~/post-dc"),
        ]
        for kd in kandidat:
            if _os.path.isdir(kd) and any(_os.path.exists(_os.path.join(kd, m)) for m in ("api_ekstra.py", "ui_web.py", "lisensi.py")):
                if kd not in _sys.path:
                    _sys.path.insert(0, kd)
                if _os.path.abspath(kd) != _os.path.abspath(base):
                    for fn in ("api_ekstra.py", "ui_web.py", "lisensi.py", "engine_autopost.py", "safety_guard.py", "version.txt", ".ota_version"):
                        src_f = _os.path.join(kd, fn)
                        dst_f = _os.path.join(base, fn)
                        if _os.path.isfile(src_f) and (not _os.path.exists(dst_f) or _os.path.getmtime(src_f) > _os.path.getmtime(dst_f)):
                            try: _shutil.copy2(src_f, dst_f)
                            except Exception: pass
    except Exception:
        pass
_kunci_prioritas_ota()
# --- END_OTA_PERSIST_LOCK ---

from engine_autopost import mulai_background_autopost
import engine_autopost
from engine_autopost import *

if __name__ == "__main__":
    engine_autopost.jalankan()
