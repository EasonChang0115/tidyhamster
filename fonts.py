#!/usr/bin/env python3
"""Subset the App's bundled fonts to the characters the generated pages use.

Run after build.py whenever page text changes:
  python3 fonts.py /path/to/photo-cleaner/assets/fonts
Requires fontTools with brotli (pip install fonttools brotli). Characters
missing from the subset fall back to system fonts, so pages stay readable.
"""
import sys
from pathlib import Path
from html.parser import HTMLParser
from fontTools import subset

root = Path(__file__).resolve().parent
source = Path(sys.argv[1])

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.chars = set()
    def handle_data(self, data): self.chars.update(data)
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('alt', 'aria-label', 'title') and v: self.chars.update(v)

parser = Text()
for page in root.glob('**/*.html'):
    if any(part.startswith('.') or part=='node_modules' for part in page.relative_to(root).parts): continue
    parser.feed(page.read_text())
import search_copy  # the share pictures use this text too
for words in search_copy.SHARE.values(): parser.chars.update(''.join(words))
for words in search_copy.HERO.values(): parser.chars.update(words['pause'] + words['play'] + words['replay'])
chars = ''.join(sorted(c for c in parser.chars if c.isprintable())) + '0123456789'

def make(font, out, text):
    options = subset.Options(); options.flavor = 'woff2'; options.layout_features = ['*']
    loaded = subset.load_font(str(source / font), options)
    s = subset.Subsetter(options); s.populate(text=text); s.subset(loaded)
    subset.save_font(loaded, str(root / 'assets/fonts' / out), options)
    print(out, (root / 'assets/fonts' / out).stat().st_size, 'bytes')

latin = ''.join(c for c in chars if ord(c) < 0x2000)
make('Huninn-Regular.ttf', 'huninn-latin.woff2', latin)
make('Huninn-Regular.ttf', 'huninn-cjk.woff2', ''.join(c for c in chars if ord(c) >= 0x2000))
make('Nunito-ExtraBold.ttf', 'nunito-extrabold.woff2', 'NTUS$0123456789.,/ ProFreemonthyarlifiedubwkjgcvxzq')
