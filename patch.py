import os, subprocess

apk_dir = os.path.expanduser("~/petong-apk")
for fn in ["main.py", "buildozer.spec", "ota_version.json"]:
    fp = os.path.join(apk_dir, fn)
    if os.path.exists(fp):
        txt = open(fp, encoding="utf-8").read().replace("7.1.92", "7.1.93")
        if fn == "main.py":
            compile(txt, fp, "exec")
        open(fp, "w", encoding="utf-8").write(txt)
        print(f"[OK] {fn} -> 7.1.93")

subprocess.run(["git", "-C", apk_dir, "add", "-A"], check=True)
subprocess.run(["git", "-C", apk_dir, "commit", "-m", "Update APK v7.1.93"], check=True)
subprocess.run(["git", "-C", apk_dir, "push"], check=True)
print("\n[SUKSES] Update APK v7.1.93 berhasil di-push ke GitHub Actions!")
