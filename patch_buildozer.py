import re
import buildozer.targets.android as a

p = a.__file__
txt = open(p, "r", encoding="utf-8").read()

txt = re.sub(r"build-tools;\{[^\}]+\}", "build-tools;34.0.0", txt)
txt = re.sub(r"(['\"])build-tools;['\"]\s*\+\s*[^,\)\n]+", '"build-tools;34.0.0"', txt)
txt = txt.replace("accept_sdk_license = False", "accept_sdk_license = True")

hook_code = '''
        import glob as _glob
        for _pat in ("/**/AndroidManifest.tmpl.xml", "/**/AndroidManifest.xml"):
            for _mf in _glob.glob(self.buildozer.build_dir + _pat, recursive=True):
                try:
                    _mtxt = open(_mf, "r", encoding="utf-8").read()
                    if "usesCleartextTraffic" not in _mtxt and "<application" in _mtxt:
                        _mtxt = _mtxt.replace("<application", '<application android:usesCleartextTraffic="true"', 1)
                        open(_mf, "w", encoding="utf-8").write(_mtxt)
                        print("Patched cleartext:", _mf)
                except Exception:
                    pass
'''

if "Patched cleartext:" not in txt:
    target = "self.execute_build_package(build_cmd)"
    if target in txt:
        txt = txt.replace(target, hook_code.strip() + "\n        " + target, 1)
    else:
        txt = txt.replace("def build_package(self):", "def build_package(self):" + hook_code, 1)

open(p, "w", encoding="utf-8").write(txt)
print("Patched:", p)
for line in txt.splitlines():
    if "build-tools" in line or "Patched cleartext:" in line or "execute_build_package" in line:
        print(" ->", line.strip())
