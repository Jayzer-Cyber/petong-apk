import time
from jnius import autoclass

def jalankan_service():
    try:
        PythonService = autoclass("org.kivy.android.PythonService")
        service = PythonService.mService
        service.setAutoRestartService(True)
        Context = autoclass("android.content.Context")
        PowerManager = autoclass("android.os.PowerManager")
        pm = service.getSystemService(Context.POWER_SERVICE)
        wl = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "PetongDC::BgLock")
        wl.acquire()
    except Exception:
        pass
    while True:
        time.sleep(15)

if __name__ == "__main__":
    jalankan_service()
