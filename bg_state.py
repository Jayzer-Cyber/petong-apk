import io
import os
import sys
import threading

try:
    import fcntl
    import select
    import termios
    import tty
    _HAS_TTY = True
except ImportError:
    _HAS_TTY = False

BG_STATE = {
    "aktif": False,
    "layar_auto": True,
    "stop_event": threading.Event(),
    "thread": None,
    "input_buf": "",
    "apk_logs": [],
}

_ORIG_TERMIOS = None


class _SmartStdout(io.TextIOBase):
    def __init__(self, orig):
        self._orig = orig

    def write(self, s):
        if s and s.strip():
            import re
            clean = re.sub(r'\033\[[0-9;]*[A-Za-z]', '', s).strip()
            if clean:
                BG_STATE["apk_logs"].append(clean)
                if len(BG_STATE["apk_logs"]) > 150:
                    BG_STATE["apk_logs"] = BG_STATE["apk_logs"][-150:]
        if threading.current_thread().name == "AutoPostWorker" and not BG_STATE["layar_auto"]:
            return len(s)
        try:
            return self._orig.write(s)
        except Exception:
            return len(s)

    def flush(self):
        if threading.current_thread().name == "AutoPostWorker" and not BG_STATE["layar_auto"]:
            return
        try:
            self._orig.flush()
        except Exception:
            pass

    def isatty(self):
        try:
            return self._orig.isatty()
        except Exception:
            return False


def pasang_smart_stdout():
    if not isinstance(sys.stdout, _SmartStdout):
        sys.stdout = _SmartStdout(sys.stdout)


def aktifkan_mode_ketik_langsung():
    global _ORIG_TERMIOS
    if not _HAS_TTY:
        return
    try:
        fd = sys.stdin.fileno()
        if _ORIG_TERMIOS is None:
            _ORIG_TERMIOS = termios.tcgetattr(fd)
        tty.setcbreak(fd)
    except Exception:
        pass


def pulihkan_mode_terminal():
    global _ORIG_TERMIOS
    if not _HAS_TTY:
        return
    try:
        if _ORIG_TERMIOS is not None:
            fd = sys.stdin.fileno()
            termios.tcsetattr(fd, termios.TCSADRAIN, _ORIG_TERMIOS)
            _ORIG_TERMIOS = None
    except Exception:
        pass


def bersihkan_buffer_stdin():
    BG_STATE["input_buf"] = ""
    if not _HAS_TTY:
        return
    try:
        fd = sys.stdin.fileno()
        fl = fcntl.fcntl(fd, fcntl.F_GETFL)
        fcntl.fcntl(fd, fcntl.F_SETFL, fl | os.O_NONBLOCK)
        try:
            os.read(fd, 1024)
        except Exception:
            pass
        fcntl.fcntl(fd, fcntl.F_SETFL, fl)
    except Exception:
        pass


def baca_tombol_nonblock():
    if not _HAS_TTY or not BG_STATE.get("layar_auto", True):
        return None
    aktifkan_mode_ketik_langsung()
    try:
        fd = sys.stdin.fileno()
        rlist, _, _ = select.select([fd], [], [], 0)
        if not rlist:
            return None
        ch = os.read(fd, 1).decode("utf-8", errors="ignore")
        return ch if ch else None
    except Exception:
        return None
