#!/usr/bin/env python3
"""Validate every shipped HTML document and its local links."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from html import unescape
import json
import re
import xml.etree.ElementTree as ET
import build
import search_copy
import site_copy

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
files=[p for p in files if not any(part.startswith('.') or part=='node_modules' for part in p.relative_to(root).parts)]
APP_STORE='https://apps.apple.com/app/id6852084271'
UNRELEASED=r'即將|即将|coming\s+soon|not released yet|once it launches|近日公開|準備中|准备中|公開されたら|출시 예정|출시되면|출시를 준비'
assert site_copy.APP_STORE_URL==APP_STORE,'universal App Store URL'
for p in files:
    text=p.read_text(); page=Page();page.feed(text)
    assert page.h1==1,(p,'one h1 required')
    assert page.lang,(p,'lang required')
    assert not re.search(UNRELEASED,text,re.I),(p,'unreleased status')
    assert not re.search(r'href\s*=\s*[\"\']\s*[\"\']',text,re.I),(p,'empty link')
    if p!=root/'index.html':assert APP_STORE in page.links,(p,'App Store download navigation')
    assert not re.search(r'\{\{|\}\}|in-app-checklist|README\.md|老闆|發布前編輯|未來上歐盟|Draft —|Internal release gate',re.sub(r'<script type="application/ld\+json">.*?</script>','',text,flags=re.S)),(p,'unpublished content')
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
# Search and answer engines
heads=set()
OLD_QUOTA=r'50 張|50 张|50 swipes|50 a day|50 枚|50장|20 張|20 张|20 photo|20 a day|those 20|20 枚|20장'
# Names and paths that no longer match the App
OLD_NAMES=r'暫時性照片|临时照片|ブレた写真|似た写真|흐린 사진|「設定 → 恢復購買|“设置 → 恢复购买|choose Settings → Restore'
CLAIMS=r'aggregateRating|"review"|downloadUrl|installUrl|ratingValue|apps\.apple\.com/[a-z]{2}/app'
for locale in build.LANGS:
    for page in build.PAGES:
        p=root/locale/build.PAGES[page]; text=p.read_text(); head=text.split('</head>')[0]; here=build.SITE+build.url(locale,page)
        assert f'<link rel="canonical" href="{here}">' in head,(p,'canonical')
        assert head.count('rel="alternate" hreflang=')==6,(p,'hreflang')
        for k,v in build.LANGS.items():assert f'hreflang="{v["lang"]}" href="{build.SITE}{build.url(k,page)}"' in head,(p,'hreflang',k)
        title,description=search_copy.META[locale][page]
        for value in (title,description):assert value not in heads,(p,'repeated title or description');heads.add(value)
        wide=lambda t:sum(2 if ord(c)>0x1100 else 1 for c in t)
        assert wide(title)<=72 and 50<=wide(description)<=190,(p,wide(title),wide(description))
        assert (root/f'assets/og/{locale}.jpg').exists() and f'/assets/og/{locale}.jpg' in head,(p,'share picture')
        graph=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',text,re.S)[1])['@graph']
        ids={n['@id'] for n in graph}
        def refs(n):
            if isinstance(n,dict):
                if set(n)=={'@id'}:assert n['@id'] in ids,(p,'dangling id',n)
                for v in n.values():refs(v)
            elif isinstance(n,list):
                for v in n:refs(v)
        refs(graph)
        assert not re.search(OLD_QUOTA,text),(p,'old free allowance')
        if page in ('index','support'): assert not re.search(OLD_NAMES,text),(p,'name or path that the App no longer uses')
        if page=='index':
            assert not re.search(CLAIMS,text) or site_copy.APP_STORE_URL,(p,'claim that is not true before launch')
            assert len(re.findall(r'<a class="badge-link" href="'+re.escape(APP_STORE)+'">',text))==2,(p,'two clickable App Store badges')
            app=next(n for n in graph if n['@type']=='MobileApplication')
            assert app['downloadUrl']==APP_STORE and app['softwareVersion']=='1.0' and app['creativeWorkStatus']==site_copy.COPY[locale]['status'],(p,'release metadata')
            assert not re.search(r'Android|Google Play',text),(p,'iPhone landing page')
            body=unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',text.split('<body')[1],flags=re.S))); flat=re.sub(r'\s+','',body)
            questions=next(n for n in graph if n['@type']=='FAQPage')['mainEntity']; assert len(questions)>=6
            for q in questions:
                for t in (q['name'],q['acceptedAnswer']['text']):assert re.sub(r'\s+','',t) in flat,(p,'structured answer is not visible',t)
            for o in next(n for n in graph if n['@type']=='MobileApplication')['offers']:assert o['price']=='0' or o['price'] in body,(p,'price differs',o)
            free=questions[4]['acceptedAnswer']['text']; assert '3 ' in free.replace('3묶음','3 ') and '30' in free and '30' in str([r[1] for r in site_copy.COPY[locale]['rows']]),(p,'free allowance: 3 groups and 30 deletions a day')
            assert 'data-hero' in text and 'hero.js' in head,p
        else:assert 'hero.js' not in text,(p,'animation belongs on the home page only')
        levels=[int(x) for x in re.findall(r'<h([1-6])',text.split('<footer')[0])]
        assert levels[0]==1 and all(b-a<=1 for a,b in zip(levels,levels[1:])),(p,'heading order',levels)
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
locs=[e.text for e in ET.parse(root/'sitemap.xml').findall('.//s:loc',ns)]
assert len(locs)==len(set(locs))==32,len(locs)
for loc in locs:
    path=loc.removeprefix(build.SITE+build.BASE); dest=root/path.lstrip('/')
    assert (dest/'index.html' if path.endswith('/') else dest).exists(),loc
robots=(root/'robots.txt').read_text(); assert 'Disallow' not in robots and f'Sitemap: {build.SITE}{build.BASE}/sitemap.xml' in robots
assert not re.search(UNRELEASED,(root/'llms.txt').read_text(),re.I),'llms.txt release status'
for copy in search_copy.SHARE.values():assert not re.search(UNRELEASED,' '.join(copy),re.I),'share picture release status'
for link in re.findall(r'\]\((https://[^)]+)\)',(root/'llms.txt').read_text()):assert link in locs,link
gate=(root/'index.html').read_text(); assert 'noindex' not in gate and all(build.url(k,'index') in gate for k in build.LANGS)
assert (root/'assets/hero/LICENSE-three.txt').exists() and 'http' not in (root/'assets/hero/hero.js').read_text(),'three.js license; no outside requests'
assert not errors,errors
print(f'PASS: {len(files)} HTML pages; all local links, language switches, headings, images, publication filters, search data, sitemap and robots.txt.')
