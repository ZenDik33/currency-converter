[app]

title = Конвертер валют
package.name = currencyconverter
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0.0

requirements = python3==3.11.9,hostpython3==3.11.9,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.archs = arm64-v8a,armeabi-v7a
android.build_tools_version = 33.0.2
android.accept_sdk_license = True
