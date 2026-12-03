#!/usr/bin/env python3
"""Remove the live market ticker (markup, CSS animation, JS) from Finmet pages.
Usage: python3 remove_ticker.py [folder]   (default: current folder). Makes .bak copies."""
import re, sys, glob, os, shutil
folder = sys.argv[1] if len(sys.argv) > 1 else '.'
R = re.S
rules = [
 # ticker bar markup (+ its small <style> with the scroll animation)
 (r'[ \t]*<!--\s*Live Market Ticker\s*-->\s*<div[^>]*>\s*<div id="home-ticker"[^>]*></div>\s*</div>\s*(<style>[^<]*home-ticker[^<]*</style>\s*)?'),
 (r'[ \t]*<div class="tick"[^>]*>\s*<div id="home-ticker"[^>]*></div>\s*</div>[ \t]*\n'),
 # stand-alone ticker <script>
 (r'[ \t]*<script>\s*//\s*---\s*Site-wide Live Market Ticker.*?</script>\s*'),
 # leftover ticker CSS lines (index.html / login.html)
 (r'^[ \t]*(\.tick\{|#home-ticker\{|@keyframes tk\{|\.tchip[ .{]|\.tc[ .{]|\.up\{|\.down\{)[^\n]*\n'),
 # ticker code embedded in a bigger script (index.html)
 (r'/\*\s*-+\s*live ticker\s*-+\s*\*/.*?setInterval\(loadHomeTicker[^\n]*\n'),
]
changed = 0
for f in sorted(glob.glob(os.path.join(folder, '*.html'))):
    s = open(f, encoding='utf-8').read()
    if 'home-ticker' not in s: continue
    o = s
    for r in rules: s = re.sub(r, '', s, flags=R|re.M)
    left = s.count('home-ticker') + s.count('HomeTicker')
    if s != o:
        shutil.copy(f, f + '.bak')
        open(f, 'w', encoding='utf-8').write(s)
        changed += 1
    print(f"{os.path.basename(f):28} {'cleaned' if left == 0 else 'PARTIAL (%d refs left)' % left}")
print(f"\n{changed} file(s) changed; originals saved as *.bak")
