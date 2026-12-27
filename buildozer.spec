[app]
title = CapturaApp
package.name = capturaapp
package.domain = org.captura
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,CAMERA,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.ndk = 25b 
android.archs = arm64-v8a ,armeabi-v7a
android.build_tools_version = 33.0.2
p4a.branch = v2024.01.21
[buildozer]
log_level = 2
warn_on_root = 1
