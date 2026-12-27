"""Packs the LGPL-only LibVLC libraries into the AAR the app uses.

usage: python package_aar.py <official libvlc-all-3.7.5.aar> <folder with one sub-folder per ABI> <output.aar>
The Java classes and resources come unchanged from VideoLAN's 3.7.5 package. Its native libraries (which contain GPL
code) and its Lua scripts (GPL) are left out.
"""
import hashlib, sys, zipfile
from pathlib import Path

official, libs, output = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
ABIS = ("arm64-v8a", "armeabi-v7a", "x86", "x86_64")
NAMES = ("libc++_shared.so", "libvlc.so", "libvlcjni.so")


def entry(name):
    info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))  # fixed date, so the same input gives the same file
    info.compress_type = zipfile.ZIP_DEFLATED
    return info


with zipfile.ZipFile(official) as source, zipfile.ZipFile(output, "w") as target:
    for item in sorted(source.namelist()):
        if item.endswith("/") or item.startswith(("jni/", "assets/lua/")):
            continue
        target.writestr(entry(item), source.read(item))
    for abi in ABIS:
        for name in NAMES:
            target.writestr(entry(f"jni/{abi}/{name}"), (libs / abi / name).read_bytes())
print(hashlib.sha256(output.read_bytes()).hexdigest(), output.stat().st_size)
