"""Exact licence audit: reads from the unstripped libvlc.so the full path of every source and header that produced code
in it, then reads each file's licence header. usage (inside Ubuntu): python3 audit_sources.py <abi>   exit 1 if GPL-only files are found."""
import os,re,subprocess,sys,collections
abi=sys.argv[1]; H=os.path.expanduser('~'); V=f'{H}/libvlcjni/vlc'
so=next(p for p in (f'{H}/libvlcjni/libvlc/jni/obj/local/{abi}/libvlc.so',f'{H}/libvlcjni/libvlc/obj/local/{abi}/libvlc.so') if os.path.exists(p))
tool=f'{H}/android-ndk-r29/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-dwarfdump'
raw=subprocess.run([tool,'--show-sources',so],capture_output=True,text=True).stdout.split('\n')
files={os.path.normpath(l) for l in raw if l.startswith('/')}; rel=[l for l in raw if l and not l.startswith('/')]
gpl=[]; missing=[]; pk=collections.Counter()
def group(p):
    m=re.search(r'/contrib/contrib-android-[^/]+/([^/]+)|/contrib/[^/]+/(include)/',p)
    return (m[1] or 'contrib-include') if m else 'vlc' if p.startswith(V) else 'ndk' if 'android-ndk' in p else 'other'
for p in sorted(files):
    if not os.path.isfile(p): missing.append(p); continue
    g=group(p); pk[g]+=1
    if g=='ndk': continue
    t=open(p,errors='replace').read(7000); h=re.sub(r'[\s*#/;%!"]+',' ',t); h2=re.sub(r'(GNU )?(Lesser|Library) General Public|LGPL\S*','',h)
    if re.search(r'General Public Licen[sc]e|GPL-?[ v]?[23]|under (the )?GPL',h2):
        alt=re.search(r'Lesser General|Library General|LGPL|Apache-2\.0|MIT|Permission is hereby|BSD|Redistribution and use|special exception|Bison',h)
        # A mention is not a grant: the header must actually offer the code under the other licence.
        grant=re.search(r'(under|terms of|either|licensed)[^.]{0,120}?((Lesser|Library) General Public|LGPL)|Apache-2\.0 OR GPL|SPDX-License-Identifier: (Apache|LGPL|MIT|BSD)|Permission is hereby|Redistribution and use|special exception',h,re.I)
        if not grant or re.search(r'reserves? the right to (redistribute|re-?licen[sc]e)',h): alt=None
        gpl.append((p.replace(V+'/',''),alt[0] if alt else None))
only=[p for p,a in gpl if not a]
print(f'{abi}: {len(files)} source files recorded, {len(missing)} not on disk, {len(rel)} relative'); print('  by package:',dict(pk))
print(f'  GPL-only files: {len(only)}'); [print('   GPL ',p) for p in only]
print(f'  mention both GPL and another licence: {len(gpl)-len(only)}'); [print('   both',n,k) for k,n in collections.Counter((group(V+'/'+p),a) for p,a in gpl if a).most_common()]
print('  not on disk:',missing[:12]); print('  relative:',rel[:8])
gone=[p for p in missing if '<' not in p]
print('  really missing:',len(gone),collections.Counter(group(p) for p in gone).most_common(12))
if len(gone)>80: print('  INCOMPLETE: too many sources missing to trust this audit')
sys.exit(bool(only) or len(gone)>80)
