#!/usr/bin/env python3
"""Swap the 'Blog of the Week' card in News_Blog.html to the LTCG Harvesting blog.
Usage (from your public folder):  python3 swap_blog.py
Keeps News_Blog.html.bak. Stops without changing anything if the old card is not found."""
import re, sys, shutil, os
F = 'News_Blog.html'
META  = 'WEEK 1 · DECEMBER 2026'
TITLE = 'LTCG ₹1.25L Harvesting: Free Tax Savings Before 31 March'
DESC  = 'An interactive Zero-to-Hero guide: what tax-gain harvesting is, how it resets your cost, and why smart investors do it before March every year.'
LINK  = 'LTCG_Harvesting.html'
s = open(F, encoding='utf-8').read()
m = re.search(r'Why Deploy Lumpsum Capital[^<]*', s)
if not m: sys.exit('Could not find the old card title in %s. Nothing changed.' % F)
a, b = max(0, m.start() - 700), min(len(s), m.end() + 1400)
w = s[a:b]
w2, n1 = re.subn(r'WEEK\s*\d+\s*[·•\-–]\s*[A-Za-z]+\s*\d{4}', META, w, count=1, flags=re.I)
w2, n2 = re.subn(r'Why Deploy Lumpsum Capital[^<]*', TITLE.replace('&', '&amp;'), w2, count=1)
w2, n3 = re.subn(r'An institutional brief[^<]*', DESC, w2, count=1)
w2, n4 = re.subn(r'(<a\b[^>]*?href=")[^"]*("[^>]*>\s*(?:<[^>]+>\s*)*Read Full Blog)', r'\g<1>' + LINK + r'\g<2>', w2, count=1, flags=re.S)
print('meta:%d title:%d description:%d link:%d' % (n1, n2, n3, n4))
if not (n1 and n2 and n3 and n4): sys.exit('Some parts of the card were not found. Nothing changed. Paste the card HTML to me.')
shutil.copy(F, F + '.bak')
open(F, 'w', encoding='utf-8').write(s[:a] + w2 + s[b:])
print('Done. Backup saved as', F + '.bak')
print('Also make sure', LINK, 'is in this folder.' if os.path.exists(LINK) else 'is MISSING from this folder: copy it in.')
