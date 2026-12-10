[app]

title = Конвертер валют
package.name = currencyconverter
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

requirements = python3==3.12.10,hostpython3==3.12.10,kivy

orientation = portrait
android.permissions = INTERNET

android.api = 33
android.minapi = 26
android.archs = arm64-v8a, armeabi-v7a
android.ndk = 25b

android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True

# Используем стабильную ветку python-for-android
p4a.branch = master
