# LibVLC source for Kinavri

This is the complete source code of the LibVLC library that the Kinavri Android app uses, with the changes made to it and
the scripts that build it. It does not contain the app's own code, which is separate.

LibVLC is copyright VideoLAN and the VLC authors. This project is not run or endorsed by VideoLAN. The library is
offered under the **GNU Lesser General Public License, version 3 or later** ([COPYING.LESSER](COPYING.LESSER), which
builds on [COPYING](COPYING)). The licences of the libraries inside it are in [NOTICES.txt](NOTICES.txt).

## Download

The full source is attached to each [release](../../releases). Every release is one version of the library.

| Release | LibVLC | libvlcjni commit | VLC commit |
|---|---|---|---|
| `3.7.5-lgpl1` | 3.7.5 | `81bb02ba48dcad32550e0626139a387b3c30af04` | `ac6c2a405d652b5576128ceb9fec2c342f0e83ec` |

The archive has VideoLAN's source with the patches in [`patches`](patches) already applied, and the source of every
library that is built into LibVLC.

## Changes

The changes leave out code that is under the GPL instead of the LGPL: libdvdcss, libdvdread, libdvdnav, x264, libpostproc,
zvbi, the Lua and RealRTSP modules, the Yadif deinterlacer, some small VLC modules, and three AArch64 files in FFmpeg.
The LAME and TwoLAME encoders are left out too. The 32-bit versions are built for Android 7 (API 24) and later.

## Build

You need Linux (Ubuntu 24.04 was used) and Android NDK r29.

```sh
sudo apt install autoconf automake autopoint bison build-essential cmake curl flex gettext git gperf help2man \
  libltdl-dev libtool-bin libxml2-utils meson nasm ninja-build patch pkg-config protobuf-compiler python3 \
  python3-setuptools ragel subversion texinfo unzip wget xz-utils bzip2 yasm zip rsync
tar xzf libvlc-3.7.5-lgpl1-source.tar.gz && cd libvlcjni
export ANDROID_NDK=/path/to/android-ndk-r29
bash /path/to/scripts/build.sh arm64
```

`scripts/audit_sources.py` lists every source file that produced code in a finished library and reports any whose header
is GPL only. `scripts/package_aar.py` puts the libraries into an Android package.
