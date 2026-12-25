#!/usr/bin/env python3
"""Validate every shipped HTML document and its local links."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import build

class Page(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.lang=None;self.h1=0;self.images=[];self.text=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.lang=a.get('lang')
        if tag=='h1':self.h1+=1
        if tag in ('a','link') and a.get('href'):self.links.append(a['href'])
        if tag in ('img','script') and a.get('src'):self.links.append(a['src'])
        if tag=='img':self.images.append(a)
    def handle_data(self,text):self.text.append(text)

root=Path(__file__).resolve().parent
errors=[];files=list(root.glob('**/*.html'))
files=[p for p in files if not any(part.startswith('.') for part in p.relative_to(root).parts)]
for p in files:
    text=p.read_text(); page=Page();page.feed(text)
    assert page.h1==1,(p,'one h1 required')
    assert page.lang,(p,'lang required')
    assert not re.search(r'\{\{|\}\}|in-app-checklist|README\.md|老闆|發布前編輯|未來上歐盟|Draft —|Internal release gate',text),(p,'unpublished content')
    for a in page.images:assert all(k in a for k in ['width','height','alt']),(p,'image dimensions/alternative required')
    for link in page.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=unquote(u.path)
        if not target:continue
        if target.startswith(build.BASE+'/'): dest=root/target[len(build.BASE)+1:]
        elif target.startswith('/'):errors.append((str(p),link,'wrong base'));continue
        else:dest=p.parent/target
        if dest.is_dir():dest=dest/'index.html'
        if not dest.exists():errors.append((str(p),link,'missing target'))
for locale,d in build.LANGS.items():
    for page,path in build.PAGES.items():
        p=root/locale/path;assert p.exists(),p
        text=p.read_text();assert f'lang="{d["lang"]}"' in text,p
        for other in build.LANGS:assert build.url(other,page) in text,(p,'language switch missing')
        if page in build.POLICIES:
            assert f'datetime="{build.DATE}"' in text,p
            if locale!='zh-hant':assert d['notice'] in text and build.url('zh-hant',page) in text,p
assert (root/'CNAME').read_text().strip()==build.DOMAIN,'CNAME must match build.DOMAIN'
for p in files:
    # Snapshots keep the address printed in the policy text when it was published.
    text=p.read_text(); head=text.split('</head>')[0]
    assert 'github.io' not in (head if p.relative_to(root).parts[0]=='versions' else text),(p,'old address')
    assert f'hreflang="x-default" href="{build.SITE}{build.BASE}/"' in head,(p,'x-default address')
assert not errors,errors
print(f'PASS: {len(files)} HTML pages; all local links, language switches, headings, images and publication filters.')
