#!/usr/bin/env python3
"""Build the public-only site with Python 3, without network access or dependencies."""
from pathlib import Path
from html import escape
import json
import re
import search_copy
import site_copy

ROOT = Path(__file__).resolve().parent
# The only place the public domain is set. build() writes it to CNAME for GitHub Pages.
DOMAIN = 'tidyhamster.haolit.net'
SITE = f'https://{DOMAIN}'
BASE = ''  # path prefix; the custom domain serves the site from its root
DATE = '2026-12-21'  # policy version
SITE_UPDATED = '2026-12-25'  # last change to the home and support pages, used in sitemap.xml
LANGS = {
 'zh-hant': dict(lang='zh-Hant', name='繁體中文', app='糰糰整理', home='首頁', support='客服支援', terms='使用條款', privacy='隱私權政策', refund='退費政策', accessibility='無障礙聲明', skip='跳至主要內容', nav='主要導覽', languages='選擇語言', date='版本 1.0 · 生效日', archive='政策版本紀錄', intro='與糰糰一起，為重要回憶留下空間。', desc='照片在裝置上分析，透過滑動與 AI 建議整理相簿。您決定保留與刪除的照片，無需建立 App 帳號。', notice=''),
 'zh-hans': dict(lang='zh-Hans', name='简体中文', app='团团整理', home='首页', support='客服支持', terms='使用条款', privacy='隐私政策', refund='退款政策', accessibility='无障碍声明', skip='跳至主要内容', nav='主导航', languages='选择语言', date='版本 1.0 · 生效日期', archive='政策版本记录', intro='和团团一起，为重要回忆腾出空间。', desc='照片在设备上分析，通过滑动和 AI 建议整理相册。由您决定保留或删除哪些照片，无需注册 App 账号。', notice='本文件为翻译版本，如有歧义以繁体中文版本为准。'),
 'en': dict(lang='en', name='English', app='Tidy Hamster', home='Home', support='Support', terms='Terms of Service', privacy='Privacy Policy', refund='Refund Policy', accessibility='Accessibility Statement', skip='Skip to main content', nav='Main navigation', languages='Choose language', date='Version 1.0 · Effective date', archive='Policy version history', intro='Make room for the memories that matter, with Tidy Hamster.', desc='Organize your library with swipes and on-device AI suggestions. You choose what stays and what goes. No App account required.', notice='This document is a translation. In case of ambiguity, the Traditional Chinese version prevails.'),
 'ja': dict(lang='ja', name='日本語', app='Tidy Hamster', home='ホーム', support='サポート', terms='利用規約', privacy='プライバシーポリシー', refund='返金ポリシー', accessibility='アクセシビリティ声明', skip='本文へ移動', nav='メインナビゲーション', languages='言語を選択', date='バージョン 1.0 · 発効日', archive='ポリシーの履歴', intro='ダンダンと一緒に、大切な思い出のためのスペースを。', desc='スワイプ操作とデバイス内の AI 提案で写真を整理します。残す写真と削除する写真はご自身で選べます。アプリのアカウント登録は不要です。', notice='本書は翻訳版です。解釈に相違がある場合は、繁体字中国語版が優先されます。'),
 'ko': dict(lang='ko', name='한국어', app='Tidy Hamster', home='홈', support='고객 지원', terms='이용약관', privacy='개인정보 처리방침', refund='환불 정책', accessibility='접근성 안내', skip='본문으로 이동', nav='주요 탐색', languages='언어 선택', date='버전 1.0 · 시행일', archive='정책 버전 기록', intro='단단과 함께 소중한 추억을 위한 공간을 만드세요.', desc='스와이프와 기기 내 AI 제안으로 사진을 정리합니다. 보관하거나 삭제할 사진은 직접 선택합니다. 앱 계정을 만들 필요가 없습니다.', notice='이 문서는 번역본입니다. 해석에 차이가 있는 경우 중국어 번체 버전이 우선합니다.'),
}
OG_LOCALES = {'zh-hant':'zh_TW','zh-hans':'zh_CN','en':'en_US','ja':'ja_JP','ko':'ko_KR'}
PAGES = {'index':'index.html', 'support':'support.html', **{k:f'legal/{k}.html' for k in ['terms','privacy','refund','accessibility']}}
POLICIES = ['terms','privacy','refund','accessibility']
MD_LINKS = {'terms-of-service.md':'terms.html','privacy-policy.md':'privacy.html','refund-policy.md':'refund.html','accessibility-statement.md':'accessibility.html'}

def inline(text):
    text=escape(text)
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{escape(MD_LINKS.get(m[2],m[2]),quote=True)}">{m[1]}</a>',text)
    text=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',text)
    text=re.sub(r'`(https://[^`]+)`',r'<a href="\1">\1</a>',text)
    text=re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
    return text

def markdown(source):
    output=[]; lines=source.strip().splitlines(); i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line.startswith('#'):
            level=max(2,len(line)-len(line.lstrip('#'))-1)
            output.append(f'<h{level}>{inline(line.lstrip("# "))}</h{level}>');i+=1
        elif line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=lines[i].strip();i+=1
                if re.fullmatch(r'[| :\-]+',row):continue
                rows.append([inline(c.strip()) for c in row.strip('|').split('|')])
            output.append('<div class="table-scroll" role="region" tabindex="0" aria-label="'+escape(' / '.join(re.sub('<[^>]+>','',c) for c in rows[0]))+'"><table><thead><tr>'+''.join(f'<th scope="col">{c}</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in row)+'</tr>' for row in rows[1:])+'</tbody></table></div>')
        elif line.startswith('- '):
            items=[]
            while i<len(lines) and lines[i].strip().startswith('- '):
                items.append('<li>'+inline(lines[i].strip()[2:])+'</li>');i+=1
            output.append('<ul>'+''.join(items)+'</ul>')
        else:
            paragraph=[line];i+=1
            while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','- ')):
                paragraph.append(lines[i].strip());i+=1
            output.append('<p>'+inline(' '.join(paragraph))+'</p>')
    return '\n'.join(output)

def url(locale,page,prefix=''):
    return f'{BASE}{prefix}/{locale}/{PAGES[page]}'

def icon(name):
    paths = {
        'similar': '<rect x="4" y="7" width="13" height="13" rx="3"/><path d="M8 4h9a3 3 0 0 1 3 3v9"/>',
        'blurry': '<path d="M12 3.5c3 4 5.5 7 5.5 10a5.5 5.5 0 0 1-11 0c0-3 2.5-6 5.5-10Z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>',
        'shots': '<rect x="6.5" y="3" width="11" height="18" rx="2.5"/><path d="M10.5 18h3"/>',
        'temp': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
        'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    }
    return f'<svg class="icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'

def badge(locale, size='large'):
    c=site_copy.COPY[locale]; b=site_copy.BADGES[locale]
    img=f'<img class="badge badge-{size}" src="{BASE}/assets/badges/{b}.svg" width="{150 if size=="large" else 120}" height="{50 if size=="large" else 40}" alt="{escape(c["badge_alt"],quote=True)}">'
    if site_copy.APP_STORE_URL:
        return f'<a class="badge-link" href="{escape(site_copy.APP_STORE_URL,quote=True)}">{img}</a>'
    return f'<div class="badge-soon">{img}<p class="soon"><strong>{c["soon"]}</strong><br>{c["android"]}</p></div>'

def phone(locale, shot, alt, eager=False):
    s=locale if (ROOT/f'assets/shots/{locale}-{shot}.webp').exists() else site_copy.SHOTS[locale]
    loading='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<div class="phone"><img src="{BASE}/assets/shots/{s}-{shot}.webp" width="600" height="1305" alt="{escape(alt,quote=True)}" {loading}></div>'

def mascot(pose, cls, eager=False):
    loading='' if eager else ' loading="lazy" decoding="async"'
    return f'<img class="mascot {cls}" src="{BASE}/assets/mascot/{pose}.webp" width="480" height="480" alt="" data-mascot="{pose}"{loading}>'

def hero(locale):
    # The still picture is the first thing shown; assets/hero/hero.js may replace it with the moving one.
    h=search_copy.HERO[locale]; a=f'{BASE}/assets/hero'; sizes='(max-width: 52rem) calc(100vw - 2.5rem), 40rem'
    srcset=lambda k,kind: ', '.join(f'{a}/still-{k}-{w}.{kind} {w}w' for w in (656,1200))
    source=lambda kind,media,files,size=sizes: f'<source type="image/{kind}" media="{media}" srcset="{files}" sizes="{size}">'
    # Phones always use the small file: the moving picture is drawn at a similar size there. Do not inline it; that made the largest paint later.
    dark,phone_width='(prefers-color-scheme: dark)','(max-width: 52rem)'
    sources=source('avif',f'{phone_width} and {dark}',f'{a}/still-dark-656.avif 656w')+source('avif',phone_width,f'{a}/still-light-656.avif 656w')+source('avif',dark,srcset('dark','avif'))+source('avif','all',srcset('light','avif'))+source('webp',dark,srcset('dark','webp'))
    words=''.join(f' data-{k}="{escape(h[k],quote=True)}"' for k in ('pause','play','replay'))
    return f'''<div class="hero-visual" data-hero data-scene="{a}/scene.js" data-search="{BASE}/assets/mascot/search.webp" data-cheer="{BASE}/assets/mascot/cheer.webp">
<div class="hero-stage"><picture>{sources}<img src="{a}/still-light-1200.webp" srcset="{srcset('light','webp')}" sizes="{sizes}" width="1200" height="1032" alt="{escape(h['alt'],quote=True)}" fetchpriority="high"></picture></div>
<button class="hero-toggle" type="button" hidden data-state="pause"{words}><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path class="i-pause" d="M8.5 6v12M15.5 6v12"/><path class="i-play" d="M8 5.5v13l10.5-6.5z"/><path class="i-replay" d="M5 12a7 7 0 1 0 2.2-5.1L5 9M5 4.5V9h4.5"/></svg><span>{h['pause']}</span></button></div>'''

def questions(locale):
    return ''.join(f'<div class="qa"><h3>{escape(q)}</h3><div><p class="answer">{escape(a)}</p>'+(f'<p>{escape(more)}</p>' if more else '')+'</div></div>' for q,a,more in search_copy.FAQ[locale])

def phrases(locale, text):
    # Keep CJK headings from breaking inside a phrase; break after punctuation instead.
    if locale not in ('zh-hant','zh-hans','ja'):
        return text
    parts=re.findall(r'[^，。]+[，。]?',text)
    return ''.join(f'<span class="phrase">{p}</span>' for p in parts)

def landing(locale):
    d=LANGS[locale]; c=site_copy.COPY[locale]; p=site_copy.PRICES[locale]
    directions=''.join(f'<li class="dir dir-{k}"><span class="dir-arrow" aria-hidden="true"></span><span class="dir-text"><span class="dir-way">{c["dir_"+k]}</span><strong>{c["dir_"+k+"_do"]}</strong></span></li>' for k in ['up','left','right','down'])
    cats=''.join(f'<li><span class="cat-icon cat-{k}">{icon(k)}</span><span><strong>{c["cat_"+k]}</strong><br>{c["cat_"+k+"_d"]}</span></li>' for k in ['similar','blurry','shots','temp'])
    points=''.join(f'<li>{icon("check")}<span>{t}</span></li>' for t in c['privacy_points'])
    rows=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{x}</td></tr>' for a,b,x in c['rows'])
    plans=''.join(f'<li><span class="plan-name">{c["plan_"+k]}</span><span class="price">{p[k]}<span class="per">{c.get("per_"+per,"")}</span></span><span class="plan-desc">{c["plan_"+k+"_d"]}</span></li>' for k,per in [('monthly','month'),('yearly','year'),('lifetime','')])
    return f'''<section class="hero" aria-labelledby="hero-title">
<h1 id="hero-title">{phrases(locale,c['hero_title'])}</h1>
{hero(locale)}
<div class="hero-copy"><p class="lead">{c['hero_body']}</p>{badge(locale)}</div>
</section>
<section class="feature feature-swipe" id="features" aria-labelledby="swipe-title">
<div class="feature-visual">{phone(locale,'swipe',c['shot_swipe'])}</div>
<div class="feature-copy"><h2 id="swipe-title">{phrases(locale,c['swipe_title'])}</h2><p>{c['swipe_body']}</p><ul class="directions">{directions}</ul><p class="note">{c['swipe_note']}</p></div>
</section>
<section class="feature feature-smart" aria-labelledby="smart-title">
<div class="feature-copy"><h2 id="smart-title">{phrases(locale,c['smart_title'])}</h2><p>{c['smart_body']}</p><ul class="categories">{cats}</ul></div>
<div class="feature-visual">{phone(locale,'smart',c['shot_smart'])}{mascot('search','mascot-smart')}</div>
</section>
<section class="privacy" aria-labelledby="privacy-title"><div class="privacy-inner">
<div class="privacy-copy"><h2 id="privacy-title">{phrases(locale,c['privacy_title'])}</h2><p class="lead">{c['privacy_body']}</p><ul class="points">{points}</ul><a class="text-link" href="{url(locale,'privacy')}">{c['privacy_link']}</a></div>
<div class="privacy-visual">{phone(locale,'privacy',c['shot_privacy'])}</div>
</div></section>
<section class="calm" aria-labelledby="calm-title"><div class="calm-visual">{phone(locale,'home',c['shot_home'])}{mascot('cozy','mascot-calm')}</div><div><h2 id="calm-title">{phrases(locale,c['calm_title'])}</h2><p>{c['calm_body']}</p></div></section>
<section class="pricing" id="pricing" aria-labelledby="pricing-title">
<h2 id="pricing-title">{phrases(locale,c['pricing_title'])}</h2><p class="section-lead">{c['pricing_body']}</p>
<div class="table-scroll compare" role="region" tabindex="0" aria-labelledby="pricing-title"><table><thead><tr><th scope="col">{c['col_feature']}</th><th scope="col">{c['col_free']}</th><th scope="col">{c['col_pro']}</th></tr></thead><tbody>{rows}</tbody></table></div>
<ul class="plans" aria-label="{c['col_pro']}">{plans}</ul>
<p class="note">{c['price_note']} <a href="{url(locale,'refund')}">{c['price_link']}</a></p>
</section>
<section class="faq" id="faq" aria-labelledby="faq-title"><h2 id="faq-title">{c['faq_title']}</h2>{questions(locale)}<p><a class="text-link" href="{url(locale,'support')}">{c['faq_more']}</a></p></section>
<section class="closing" id="download" aria-labelledby="closing-title">{mascot('cheer','mascot-closing')}<div><h2 id="closing-title">{phrases(locale,c['final_title'])}</h2>{badge(locale)}<p>{c['final_body']} <a href="mailto:s8710606@gmail.com">s8710606@gmail.com</a></p></div></section>'''

NAMES=['糰糰整理','团团整理']
def organization():
    return {'@type':'Organization','@id':f'{SITE}/#organization','name':'Tidy Hamster','alternateName':NAMES,'url':f'{SITE}/','logo':f'{SITE}{BASE}/assets/icon.png'}
def website():
    return {'@type':'WebSite','@id':f'{SITE}/#website','name':'Tidy Hamster','alternateName':NAMES,'url':f'{SITE}/','inLanguage':[v['lang'] for v in LANGS.values()],'publisher':{'@id':f'{SITE}/#organization'}}

def structured(locale,page):
    """JSON-LD that repeats only what the visible page says. No ratings, no download link before launch."""
    d=LANGS[locale]; c=site_copy.COPY[locale]; home=SITE+url(locale,'index'); here=SITE+url(locale,page); title,description=search_copy.META[locale][page]
    org,site=organization(),website()
    web={'@type':'WebPage','@id':here+'#page','url':here,'name':title,'description':description,'inLanguage':d['lang'],'isPartOf':{'@id':site['@id']},'dateModified':DATE if page in POLICIES else SITE_UPDATED}
    graph=[org,site,web]
    if page=='index':
        currency='TWD' if locale=='zh-hant' else 'USD'
        offer=lambda name,price: {'@type':'Offer','name':name,'price':re.sub(r'[^0-9.]','',price),'priceCurrency':currency}
        app={'@type':'MobileApplication','@id':home+'#app','name':d['app'],'url':home,'description':search_copy.FAQ[locale][0][1],'operatingSystem':'iOS 15.5 or later','applicationCategory':'UtilitiesApplication','creativeWorkStatus':c['soon'],
             'inLanguage':[v['lang'] for v in LANGS.values()],'image':f'{SITE}{BASE}/assets/og/{locale}.jpg','screenshot':[f'{SITE}{BASE}/assets/shots/{site_copy.SHOTS[locale]}-{k}.webp' for k in ('home','swipe','smart')],
             'featureList':[c['cat_'+k] for k in ('similar','blurry','shots','temp')],'publisher':{'@id':org['@id']},
             'offers':[{**offer(c['col_free'],'0'),'description':search_copy.FAQ[locale][4][1]}]+[offer('Pro, '+c['plan_'+k],site_copy.PRICES[locale][k]) for k in ('monthly','yearly','lifetime')]}
        web['about']={'@id':app['@id']}; web['mainEntity']={'@id':home+'#questions'}
        graph+=[app,{'@type':'FAQPage','@id':home+'#questions','inLanguage':d['lang'],'isPartOf':{'@id':web['@id']},'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':' '.join(filter(None,(a,more)))}} for q,a,more in search_copy.FAQ[locale]]}]
    else:
        crumbs=here+'#breadcrumb'; web['breadcrumb']={'@id':crumbs}
        graph.append({'@type':'BreadcrumbList','@id':crumbs,'itemListElement':[{'@type':'ListItem','position':1,'name':d['app'],'item':{'@type':'WebPage','@id':home}},{'@type':'ListItem','position':2,'name':d[page],'item':{'@type':'WebPage','@id':here}}]})
    return ld(graph)

def ld(graph):
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'

def alternates(page,prefix=''):
    return ''.join(f'<link rel="alternate" hreflang="{v["lang"]}" href="{SITE}{url(k,page,prefix)}">' for k,v in LANGS.items())+f'<link rel="alternate" hreflang="x-default" href="{SITE}{BASE}/">'

def sharing(title,description,here,locale,others=True):
    q=lambda t: escape(t,quote=True); image=f'{SITE}{BASE}/assets/og/{locale}.jpg'; share=search_copy.SHARE[locale]; alt=q(share[0]+': '+share[1].replace('\n',' '))
    other=''.join(f'<meta property="og:locale:alternate" content="{OG_LOCALES[k]}">' for k in LANGS if k!=locale) if others else ''
    return (f'<link rel="canonical" href="{here}"><meta property="og:type" content="website"><meta property="og:site_name" content="{LANGS[locale]["app"]}"><meta property="og:title" content="{q(title)}"><meta property="og:description" content="{q(description)}"><meta property="og:url" content="{here}">'
            f'<meta property="og:locale" content="{OG_LOCALES[locale]}">{other}<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{alt}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{q(title)}"><meta name="twitter:description" content="{q(description)}"><meta name="twitter:image" content="{image}"><meta name="twitter:image:alt" content="{alt}">')

def render(locale,page,body,prefix='',special=None):
    d=LANGS[locale]; c=site_copy.COPY[locale]; title=d['home' if page=='index' else page]
    home=url(locale,'index')
    switch=''.join(f'<a href="{url(k,page,prefix)}" lang="{v["lang"]}" hreflang="{v["lang"]}"'+(' aria-current="true"' if k==locale else '')+f'>{v["name"]}</a>' for k,v in LANGS.items())
    notice=(f'<aside class="notice">{d["notice"]} <a href="{url("zh-hant",page,prefix)}" lang="zh-Hant">繁體中文</a></aside>' if page in POLICIES and locale!='zh-hant' else '')
    links=[(f'{home}#features',c['nav_features'],False),(f'{home}#pricing',c['nav_pricing'],False),(f'{home}#faq',c['nav_faq'],False),(url(locale,'support'),d['support'],page=='support' and not prefix)]
    nav=''.join(f'<a href="{h}"'+(' aria-current="page"' if cur else '')+f'>{t}</a>' for h,t,cur in links)
    download=(f'<a class="nav-download" href="{escape(site_copy.APP_STORE_URL,quote=True)}">App Store</a>' if site_copy.APP_STORE_URL else f'<a class="nav-download" href="{home}#download">{c["soon"]}</a>')
    date=f'<p class="meta">{d["date"].replace(" · "," / ")} <time datetime="{DATE}">{DATE}</time></p>' if page in POLICIES else ''
    if page=='index':
        content=body
    else:
        content=f'<article><h1>{title}</h1>{date}{notice}{body}</article>'
    policy_links=''.join(f'<li><a href="{url(locale,k)}">{d[k]}</a></li>' for k in POLICIES)
    lang_links=''.join(f'<li><a href="{url(k,page,prefix)}" lang="{v["lang"]}" hreflang="{v["lang"]}"'+(' aria-current="true"' if k==locale else '')+f'>{v["name"]}</a></li>' for k,v in LANGS.items())
    if special: # a page outside the language set: (heading, title, description, path)
        title,page_title,description,path=special; content=f'<article><h1>{title}</h1>{body}</article>'
        search=f'<link rel="alternate" hreflang="x-default" href="{SITE}{BASE}/">'+sharing(page_title,description,SITE+BASE+path,locale,False)
    elif prefix: # dated policy snapshots keep the plain head they were published with
        page_title,description,search=f'{title} | {d["app"]}',d['desc'],alternates(page,prefix)
    else:
        page_title,description=search_copy.META[locale][page]
        search=alternates(page)+sharing(page_title,description,SITE+url(locale,page),locale)+structured(locale,page)
    # These two languages show Huninn's small Latin file above the fold, so fetch it before the text is drawn.
    font=f'<link rel="preload" href="{BASE}/assets/fonts/huninn-latin.woff2" as="font" type="font/woff2" crossorigin>' if not prefix and locale in ('en','ko') else ''
    starter=f'<script type="module" src="{BASE}/assets/hero/hero.js"></script>' if page=='index' else ''
    return f'''<!doctype html>
<html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="color-scheme" content="light dark"><meta name="theme-color" content="#FFF8F1" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#221A17" media="(prefers-color-scheme: dark)"><meta name="description" content="{escape(description,quote=True)}"><title>{escape(page_title)}</title><link rel="icon" href="{BASE}/assets/icon.png"><link rel="apple-touch-icon" href="{BASE}/assets/icon.png">{font}<link rel="stylesheet" href="{BASE}/assets/style.css">{search}{starter}</head>
<body class="{'home-page' if page=='index' else 'reading-page'}"><a class="skip" href="#main">{d['skip']}</a>
<header class="site-header"><div class="header-inner"><a class="brand" href="{home}"><img src="{BASE}/assets/icon.png" width="40" height="40" alt=""><span>{d['app']}</span></a>
<nav class="main-nav" aria-label="{d['nav']}">{nav}</nav>
<div class="header-tools"><details class="menu language-menu"><summary><span class="visually-hidden">{d['languages']}: </span>{d['name']}</summary><nav aria-label="{d['languages']}" class="menu-panel languages">{switch}</nav></details>
<details class="menu site-menu"><summary>{c['menu']}</summary><nav aria-label="{d['nav']}" class="menu-panel">{nav}</nav></details>{download}</div></div></header>
<main id="main" tabindex="-1">{content}</main>
<footer class="site-footer"><div class="footer-inner">
<div class="footer-brand"><a class="brand" href="{home}"><img src="{BASE}/assets/icon.png" width="40" height="40" alt=""><span>{d['app']}</span></a><p>{c['footer_by']} CHUNGHAO CHANG<br><a href="mailto:s8710606@gmail.com">s8710606@gmail.com</a></p></div>
<nav aria-label="{c['footer_policies']}"><h2>{c['footer_policies']}</h2><ul>{policy_links}</ul></nav>
<nav aria-label="{c['footer_help']}"><h2>{c['footer_help']}</h2><ul><li><a href="{url(locale,'support')}">{d['support']}</a></li><li><a href="{BASE}/versions/">{d['archive']}</a></li></ul></nav>
<nav aria-label="{c['footer_lang']}"><h2>{c['footer_lang']}</h2><ul>{lang_links}</ul></nav>
</div><p class="legal-line">Apple, the Apple logo, iPhone and App Store are trademarks of Apple Inc., registered in the U.S. and other countries and regions.</p></footer></body></html>'''

def gateway():
    """The root address: language.js sends people to their language; everything else reads this page as it is."""
    title='Tidy Hamster 糰糰整理: iPhone photo cleaner'; description='Tidy Hamster (糰糰整理) finds similar photos, blurry photos and screenshots on your iPhone. Read in English, 繁體中文, 简体中文, 日本語 or 한국어.'
    items=''.join(f'<li lang="{d["lang"]}"><h2><a href="{url(k,"index")}" hreflang="{d["lang"]}">{d["name"]}</a></h2><p>{escape(search_copy.FAQ[k][0][1])}</p></li>' for k,d in LANGS.items())
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><script src="{BASE}/assets/language.js"></script><meta name="color-scheme" content="light dark"><meta name="theme-color" content="#FFF8F1" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#221A17" media="(prefers-color-scheme: dark)"><meta name="description" content="{description}"><title>{title}</title><link rel="icon" href="{BASE}/assets/icon.png"><link rel="apple-touch-icon" href="{BASE}/assets/icon.png"><link rel="stylesheet" href="{BASE}/assets/style.css">{alternates('index')}{sharing(title,description,f'{SITE}{BASE}/','en')}{ld([organization(),website()])}</head>
<body class="gateway"><main id="main"><img src="{BASE}/assets/icon.png" width="72" height="72" alt=""><h1>Tidy Hamster 糰糰整理</h1><ul>{items}</ul></main></body></html>'''

def sitemap():
    entry=lambda loc,page,date: f'<url><loc>{loc}</loc><lastmod>{date}</lastmod>'+(alternates(page).replace('<link ','<xhtml:link ').replace('">','"/>') if page else '')+'</url>'
    rows=[entry(f'{SITE}{BASE}/','index',SITE_UPDATED)]+[entry(SITE+url(k,page),page,DATE if page in POLICIES else SITE_UPDATED) for page in PAGES for k in LANGS]+[entry(f'{SITE}{BASE}/versions/','',DATE)]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+'\n'.join(rows)+'\n</urlset>\n'

CRAWLERS=['Googlebot','Google-Extended','Bingbot','Applebot','Applebot-Extended','DuckDuckBot','Yeti','Baiduspider','GPTBot','OAI-SearchBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','Claude-User','PerplexityBot','Perplexity-User','Meta-ExternalAgent','Amazonbot','CCBot']
def robots():
    return '# Search engines and AI assistants are welcome to read and quote this site.\n'+'\n'.join(f'User-agent: {b}' for b in CRAWLERS)+f'\nAllow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}{BASE}/sitemap.xml\n'

def llms():
    faq=lambda k: '\n\n'.join(f'### {q}\n\n{" ".join(filter(None,(a,more)))}' for q,a,more in search_copy.FAQ[k])
    links='\n'.join(f'- [{d["name"]}: {d["app"]}]({SITE}{url(k,"index")}): {search_copy.META[k]["index"][1]}' for k,d in LANGS.items())
    docs='\n'.join(f'- [{LANGS["en"][p]}]({SITE}{url("en",p)}): {search_copy.META["en"][p][1]}' for p in PAGES if p!='index')
    return f'''# Tidy Hamster (糰糰整理, 团团整理)

> {search_copy.FAQ['en'][0][1]} Analysis runs on the phone and photos are never uploaded. Not released yet: it is coming soon to the App Store.

Last updated {SITE_UPDATED}. The mascot is a hamster called Tuan Tuan (糰糰, 团团, ダンダン, 단단).

## Home pages

{links}

## Policies and support

{docs}

The Traditional Chinese version of each policy prevails over translations.

## Questions and answers

{faq('en')}

## 常見問題（繁體中文）

{faq('zh-hant')}
'''

def write(path,text):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)

def build():
    for locale,d in LANGS.items():
        for page,path in PAGES.items():
            body=landing(locale) if page=='index' else markdown((ROOT/'content'/locale/(page+'.md')).read_text().replace('{{SITE}}',SITE+BASE))
            write(f'{locale}/{path}',render(locale,page,body))
            if page in POLICIES:
                snapshot=ROOT/f'versions/{DATE}/{locale}/{path}'
                if not snapshot.exists():write(str(snapshot.relative_to(ROOT)),render(locale,page,body,f'/versions/{DATE}'))
    write('index.html',gateway())
    write('sitemap.xml',sitemap()); write('robots.txt',robots()); write('llms.txt',llms())
    version_body=''
    for version in sorted((ROOT/'versions').iterdir(),reverse=True):
        if not version.is_dir():continue
        version_body+=f'<h2>{version.name}</h2>'+''.join('<h3 lang="'+d['lang']+'">'+d['name']+'</h3><ul>'+''.join(f'<li><a href="{url(locale,page,"/versions/"+version.name)}" lang="{d["lang"]}">{d[page]}</a></li>' for page in POLICIES)+'</ul>' for locale,d in LANGS.items())
    write('versions/index.html',render('en','support',version_body,special=('Policy version history','Policy version history | Tidy Hamster','Every published version of the Tidy Hamster terms, privacy, refund and accessibility documents, in five languages.','/versions/')).replace(' aria-current="page"',''))
    write('.nojekyll','')
    write('CNAME',DOMAIN+'\n')
    print('Built 30 localized pages, language gateway, policy archive, sitemap, robots.txt and llms.txt.')

if __name__=='__main__':build()
