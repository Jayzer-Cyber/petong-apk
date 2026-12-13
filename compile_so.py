import glob, os, shutil, subprocess, sys

MODUL_TARGET = [
    "api_ekstra.py", "bg_state.py", "catcher.py", "discord_api.py",
    "dup_cleaner.py", "engine_autopost.py", "lisensi.py", "menu.py",
    "safety_guard.py", "sniper_core.py", "sniper_radar.py", "target_picker.py",
    "ui_input.py", "ui_pesan.py", "ui_web.py", "utils.py",
    "vend_finder.py", "vend_sniper.py"
]

def cari_ndk_dan_python():
    clangs = sorted(glob.glob(os.path.expanduser("~/.buildozer/android/platform/android-ndk-*/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android*-clang")))
    if not clangs:
        clangs = sorted(glob.glob(".buildozer/android/platform/android-ndk-*/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android*-clang"))
    py_incs = sorted(glob.glob(".buildozer/android/platform/build-*/build/other_builds/python3/*/python3/Include"))
    py_confs = sorted(glob.glob(".buildozer/android/platform/build-*/build/other_builds/python3/*/python3/android-build"))
    lib_dirs = sorted(glob.glob(".buildozer/android/platform/build-*/build/libs_collections/*/arm64-v8a"))
    if not (clangs and py_incs and py_confs and lib_dirs):
        return None
    return clangs[-1], py_incs[-1], py_confs[-1], lib_dirs[-1]

def main():
    info = cari_ndk_dan_python()
    if not info:
        print("❌ Header Python3 / Android NDK belum ditemukan di .buildozer!")
        sys.exit(1)
    clang, py_inc, py_conf, lib_dir = info
    py_libs = glob.glob(os.path.join(lib_dir, "libpython3*.so"))
    if not py_libs:
        print("❌ libpython3*.so tidak ditemukan di:", lib_dir)
        sys.exit(1)
    py_lib_name = os.path.basename(py_libs[0])[3:-3]  # contoh: python3.11
    print(f"🔒 Mengompilasi modul ke ARM64 .so memakai {os.path.basename(clang)} & -l{py_lib_name}...")

    sukses = 0
    for mod in MODUL_TARGET:
        if not os.path.exists(mod):
            continue
        nama_base = mod[:-3]
        file_c = nama_base + ".c"
        file_so = nama_base + ".so"
        subprocess.check_call([sys.executable, "-m", "cython", "-3", "--force", mod, "-o", file_c])
        cmd_cc = [
            clang, "-shared", "-fPIC", "-O2",
            f"-I{py_inc}", f"-I{py_conf}",
            file_c, f"-L{lib_dir}", f"-l{py_lib_name}",
            "-o", file_so
        ]
        subprocess.check_call(cmd_cc)
        os.remove(file_c)
        os.remove(mod)
        sukses += 1
        print(f"   ✅ {mod} -> {file_so}")

    if os.path.exists("patch_buildozer.py"):
        os.remove("patch_buildozer.py")
    print(f"🎉 Total {sukses} modul berhasil dikunci menjadi binary .so!")


    for d_old in glob.glob(".buildozer/android/platform/build-*/dists"):
        shutil.rmtree(d_old, ignore_errors=True)

if __name__ == "__main__":
    main()
