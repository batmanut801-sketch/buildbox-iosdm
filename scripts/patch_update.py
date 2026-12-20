import os

# Run from the repo root. Points the in-app update check at Frank's repo.
p = "iosdm/iosdm/Engine/UpdateChecker.swift"
s = open(p, encoding="utf-8").read()

s = s.replace("amiamii1983/iosdm", "batmanut801-sketch/buildbox-iosdm")
s = s.replace('let ipaName = isPad ? "iosdm.ipa" : "iosdm-iPhone.ipa"', 'let ipaName = "iosdm-unsigned.ipa"')
s = s.replace('universalIPAURL: "https://github.com/batmanut801-sketch/buildbox-iosdm/releases/download/\\(tagVersion)/iosdm.ipa"',
              'universalIPAURL: "https://github.com/batmanut801-sketch/buildbox-iosdm/releases/download/\\(tagVersion)/iosdm-unsigned.ipa"')
s = s.replace('iPhoneIPAURL: "https://github.com/batmanut801-sketch/buildbox-iosdm/releases/download/\\(tagVersion)/iosdm-iPhone.ipa"',
              'iPhoneIPAURL: "https://github.com/batmanut801-sketch/buildbox-iosdm/releases/download/\\(tagVersion)/iosdm-unsigned.ipa"')
s = s.replace('version: normalizeVersion(tagVersion),',
              'version: normalizeVersion(tagVersion.hasPrefix("ipa-") ? "1.0." + String(tagVersion.dropFirst(4)) : tagVersion),')

open(p, "w", encoding="utf-8").write(s)
print("patch_update.py: update repo:", "batmanut801-sketch/buildbox-iosdm" in s)
print("patch_update.py: ipa asset:", s.count("iosdm-unsigned.ipa"))
print("patch_update.py: old repo left:", s.count("amiamii"))
