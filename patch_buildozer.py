import re
import buildozer.targets.android as a

p = a.__file__
txt = open(p, "r", encoding="utf-8").read()

# Ganti semua format build-tools;{...} atau 'build-tools;' + ... menjadi build-tools;34.0.0
txt = re.sub(r"build-tools;\{[^}]+\}", "build-tools;34.0.0", txt)
txt = re.sub(r"(['\"]build-tools;['\"]\s*\+\s*[^,\)\n]+)", '"build-tools;34.0.0"', txt)

txt = txt.replace("accept_sdk_license = False", "accept_sdk_license = True")
open(p, "w", encoding="utf-8").write(txt)
print("Patched:", p)
for line in txt.splitlines():
    if "build-tools" in line:
        print("  ->", line.strip())
