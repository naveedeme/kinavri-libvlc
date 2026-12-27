#!/bin/bash
# usage: audit_asm.sh <libvlc.map of an x86 or x86_64 build> <ffmpeg source folder>
# NASM objects leave no debug information, so audit_sources.py cannot see them. FFmpeg is the only library here that keeps
# GPL-only assembly beside its LGPL files (GMP and Nettle offer LGPL 3 as a choice), so this checks the linker map for it.
bad=0; count=0
while read -r file; do
  count=$((count + 1))
  grep -q 'GNU General Public' "$file" && ! grep -q 'Lesser General' "$file" || continue
  object=$(basename "${file%.*}").o
  if grep -qE "lib(avcodec|avutil|avformat|swscale)\.a\($object\)" "$1"; then echo "LINKED GPL: $file"; bad=1; else echo "GPL, not linked: $file"; fi
done < <(find "$2" -path '*/x86/*' -name '*.asm')
echo "$count x86 assembly files checked"
[ $count -gt 0 ] || bad=1
exit $bad
