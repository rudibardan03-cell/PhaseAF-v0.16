#!/usr/bin/env python3
"""Apply the PhaseAF Dua Fase launcher icon to the generated Capacitor Android project."""
from pathlib import Path
import shutil
import sys

src = Path("ci/icon-res")
dst = Path("android/app/src/main/res")
if not src.is_dir():
    sys.exit("Folder ci/icon-res tidak ditemukan.")
if not (Path("android/app/src/main/AndroidManifest.xml")).is_file():
    sys.exit("Proyek Android belum dibuat. Jalankan npx cap add android terlebih dahulu.")

for item in src.rglob("*"):
    if item.is_file():
        rel = item.relative_to(src)
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)
        print("icon:", target)

print("Ikon PhaseAF Dua Fase berhasil dipasang ke resource Android.")
