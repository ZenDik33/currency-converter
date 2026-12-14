[app]

# Название приложения
title = Конвертер валют

# Имя пакета (только латиница, без пробелов и заглавных)
package.name = currencyconverter
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0.0

# Самое важное — requirements
# Лучше не указывать точную версию Python, Buildozer сам подберёт совместимую
requirements = python3,kivy

orientation = portrait
fullscreen = 0

# Разрешения
android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.archs = arm64-v8a,armeabi-v7a
android.build_tools_version = 34.0.0
android.ndk = 25b
android.accept_sdk_license = True
android.skip_update = True

# Эти строки лучше оставить закомментированными, если ты строишь через GitHub Actions
# android.ndk = 25b
# android.sdk_path = /usr/local/lib/android/sdk
# android.skip_update = True

# Ветка python-for-android (master иногда нестабилен)
# p4a.branch = master
