[app]

title = Brawl Stats Tracker

package.name = brawlstatstracker
package.domain = com.leandro

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .venv,.git,tests,backend
source.exclude_patterns = services/brawl_api.py

version = 1.2.0
android.numeric_version = 2

icon.filename = assets/icon.png

requirements = python3,kivy==2.3.2,certifi

orientation = portrait
fullscreen = 0

android.permissions = android.permission.INTERNET
android.ndk = 28c
p4a.branch = develop
android.api = 36
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
