[app]

title = Конвертер валют
package.name = currencyconverter
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

# Используем только Kivy и Python.
# HTTP-запросы выполняются стандартной библиотекой urllib.
requirements = python3,kivy

orientation = portrait
android.permissions = INTERNET

android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a

# Android SDK устанавливается шагом Setup Android SDK в GitHub Actions.
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True

# Ветка python-for-android, выбранная для текущей конфигурации сборки.
p4a.branch = develop