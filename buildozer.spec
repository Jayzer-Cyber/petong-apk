[app]
android.add_src = java_src
android.manifest.application_arguments = android:usesCleartextTraffic="true"
android.accept_sdk_license = True
title = Petong DC
package.name = petongdc
package.domain = com.petong.dc
source.dir = .
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/presplash.png
presplash.color = #081434
source.include_exts = py,so,png,jpg,kv,atlas,txt,json,mp3
version = 7.2.1
requirements = hostpython3==3.11.6,python3==3.11.6,kivy==2.3.0,requests,urllib3,certifi,idna,charset-normalizer,pyjnius,colorama
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WAKE_LOCK,FOREGROUND_SERVICE
android.api = 33
android.allow_cleartext_traffic = True
android.build_tools = 34.0.0
android.ndk = 25b
android.minapi = 24
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
services = petongservice:service.py:foreground
