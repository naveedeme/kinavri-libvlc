#!/bin/bash
# usage: build.sh <arm64|arm|x86_64|x86>   Run inside the unpacked "libvlcjni" folder with ANDROID_NDK pointing to NDK r29.
set -e
[ -f buildsystem/compile-libvlc.sh ] || { echo "Run this inside the libvlcjni folder"; exit 1; }
export ANDROID_HOME="${ANDROID_HOME:-$HOME/no-sdk}"  # the script asks for it, but the native build does not use it
./buildsystem/compile-libvlc.sh -a "$1" --release --license l
echo "Libraries: libvlc/jni/libs"
