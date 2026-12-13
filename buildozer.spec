
[app]

title = Space Defender
package.name = spacedefender
package.domain = org.studentgames

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy

orientation = landscape

fullscreen = 1

[buildozer]

log_level = 2
warn_on_root = 1

[app:android]

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
