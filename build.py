#!/usr/bin/env python3
"""Build the public-only site with Python 3, without network access or dependencies."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent
BASE = '/tidyhamster'
DATE = '2026-12-21'
HEADLINES = {'zh-hant':'為重要回憶，留一點空間。','zh-hans':'为重要回忆，腾一点空间。','en':'Room for your favorite memories.','ja':'大切な思い出に、ゆとりを。','ko':'소중한 추억을 위한 여유.'}
GUIDES = {
 'zh-hant': ['遇到問題，讓我們陪您一起處理。','恢復購買、取消訂閱與照片整理常見問題。','您的使用與購買權利','照片與資料如何處理','取消訂閱與申請退款','目前狀態與取得協助'],
 'zh-hans': ['遇到问题，我们陪您一起解决。','恢复购买、取消订阅和照片整理常见问题。','您的使用与购买权利','照片与数据如何处理','取消订阅与申请退款','当前状态与获取帮助'],
 'en': ['A little help, whenever you need it.','Restore purchases, manage subscriptions and find photo answers.','Your rights when using and purchasing','How photos and data are handled','Cancel subscriptions and request refunds','Current status and ways to get help'],
 'ja': ['お困りのときも、一緒に。','購入の復元、解約、写真整理のよくある質問。','利用と購入に関する権利','写真とデータの取扱い','解約と返金の手続き','現在の状態と支援の窓口'],
 'ko': ['도움이 필요할 때도 함께합니다.','구매 복원, 구독 취소, 사진 정리 질문을 확인하세요.','이용 및 구매에 관한 권리','사진과 데이터 처리 방법','구독 취소 및 환불 요청','현재 상태 및 도움받는 방법'],
}
LANGS = {
 'zh-hant': dict(lang='zh-Hant', name='繁體中文', app='糰糰整理', home='首頁', support='客服支援', terms='使用條款', privacy='隱私權政策', refund='退費政策', accessibility='無障礙聲明', skip='跳至主要內容', nav='主要導覽', languages='選擇語言', date='版本 1.0 · 生效日', archive='政策版本紀錄', intro='與糰糰一起，為重要回憶留下空間。', desc='照片在裝置上分析，透過滑動與 AI 建議整理相簿。您決定保留與刪除的照片，無需建立 App 帳號。', notice=''),
 'zh-hans': dict(lang='zh-Hans', name='简体中文', app='团团整理', home='首页', support='客服支持', terms='使用条款', privacy='隐私政策', refund='退款政策', accessibility='无障碍声明', skip='跳至主要内容', nav='主导航', languages='选择语言', date='版本 1.0 · 生效日期', archive='政策版本记录', intro='和团团一起，为重要回忆腾出空间。', desc='照片在设备上分析，通过滑动和 AI 建议整理相册。由您决定保留或删除哪些照片，无需注册 App 账号。', notice='本文件为翻译版本，如有歧义以繁体中文版本为准。'),
 'en': dict(lang='en', name='English', app='Tidy Hamster', home='Home', support='Support', terms='Terms of Service', privacy='Privacy Policy', refund='Refund Policy', accessibility='Accessibility Statement', skip='Skip to main content', nav='Main navigation', languages='Choose language', date='Version 1.0 · Effective date', archive='Policy version history', intro='Make room for the memories that matter, with Tidy Hamster.', desc='Organize your library with swipes and on-device AI suggestions. You choose what stays and what goes. No App account required.', notice='This document is a translation. In case of ambiguity, the Traditional Chinese version prevails.'),
 'ja': dict(lang='ja', name='日本語', app='Tidy Hamster', home='ホーム', support='サポート', terms='利用規約', privacy='プライバシーポリシー', refund='返金ポリシー', accessibility='アクセシビリティ声明', skip='本文へ移動', nav='メインナビゲーション', languages='言語を選択', date='バージョン 1.0 · 発効日', archive='ポリシーの履歴', intro='ダンダンと一緒に、大切な思い出のためのスペースを。', desc='スワイプ操作とデバイス内の AI 提案で写真を整理します。残す写真と削除する写真はご自身で選べます。アプリのアカウント登録は不要です。', notice='本書は翻訳版です。解釈に相違がある場合は、繁体字中国語版が優先されます。'),
 'ko': dict(lang='ko', name='한국어', app='Tidy Hamster', home='홈', support='고객 지원', terms='이용약관', privacy='개인정보 처리방침', refund='환불 정책', accessibility='접근성 안내', skip='본문으로 이동', nav='주요 탐색', languages='언어 선택', date='버전 1.0 · 시행일', archive='정책 버전 기록', intro='단단과 함께 소중한 추억을 위한 공간을 만드세요.', desc='스와이프와 기기 내 AI 제안으로 사진을 정리합니다. 보관하거나 삭제할 사진은 직접 선택합니다. 앱 계정을 만들 필요가 없습니다.', notice='이 문서는 번역본입니다. 해석에 차이가 있는 경우 중국어 번체 버전이 우선합니다.'),
}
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

def render(locale,page,body,prefix=''):
    d=LANGS[locale]; title=d['home' if page=='index' else page]
    switch=''.join(f'<a href="{url(k,page,prefix)}" lang="{v["lang"]}" hreflang="{v["lang"]}"'+(' aria-current="true"' if k==locale else '')+f'>{v["name"]}</a>' for k,v in LANGS.items())
    notice=(f'<aside class="notice">{d["notice"]} <a href="{url("zh-hant",page,prefix)}" lang="zh-Hant">繁體中文</a></aside>' if page in POLICIES and locale!='zh-hant' else '')
    nav=''.join(f'<a href="{url(locale,k)}"'+(' aria-current="page"' if page==k and not prefix else '')+f'>{d["home" if k=="index" else k]}</a>' for k in ['index','support'])
    date=f'<p class="meta">{d["date"].replace(" · "," / ")} <time datetime="{DATE}">{DATE}</time></p>' if page in POLICIES else ''
    heading='' if page=='index' else f'<h1>{title}</h1>'
    return f'''<!doctype html>
<html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="color-scheme" content="light dark"><meta name="description" content="{escape(d['desc'],quote=True)}"><title>{title} · {d['app']}</title><link rel="icon" href="{BASE}/assets/icon.png"><link rel="stylesheet" href="{BASE}/assets/style.css">{''.join(f'<link rel="alternate" hreflang="{v["lang"]}" href="https://easonchang0115.github.io{url(k,page,prefix)}">' for k,v in LANGS.items())}</head>
<body class="{'home-page' if page=='index' else 'reading-page'}"><a class="skip" href="#main">{d['skip']}</a><header><a class="brand" href="{url(locale,'index')}"><img src="{BASE}/assets/icon.png" width="44" height="44" alt=""><span>{d['app']}</span></a><nav class="main-nav" aria-label="{d['nav']}">{nav}</nav><details class="language-menu"><summary aria-label="{d['languages']}">{d['name']}</summary><nav aria-label="{d['languages']}" class="languages">{switch}</nav></details></header><main id="main" tabindex="-1"><article>{heading}{date}{notice}{body}</article></main><footer><div class="footer-brand">{d['app']}</div><p>CHUNGHAO CHANG<br><a href="mailto:s8710606@gmail.com">s8710606@gmail.com</a></p><a href="{BASE}/versions/">{d['archive']}</a></footer></body></html>'''

def write(path,text):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)

def build():
    for locale,d in LANGS.items():
        for page,path in PAGES.items():
            if page=='index':
                g=GUIDES[locale]
                body=f'<section class="hero"><div class="hero-copy"><h1>{HEADLINES[locale]}</h1><p class="lead">{d["desc"]}</p><a class="button" href="{url(locale,"support")}">{d["support"]}</a></div><div class="mascot-wrap"><img class="mascot" src="{BASE}/assets/hello.webp" width="480" height="480" alt="" fetchpriority="high"></div></section><section class="help-intro"><h2>{g[0]}</h2><p>{g[1]}</p></section><section class="policy-index" aria-label="{d["terms"]}">'+''.join(f'<a class="policy-row" href="{url(locale,k)}"><span>{d[k]}</span><span class="row-description">{g[i+2]}</span></a>' for i,k in enumerate(POLICIES))+'</section>'
            else:
                body=markdown((ROOT/'content'/locale/(page+'.md')).read_text())
            write(f'{locale}/{path}',render(locale,page,body))
            if page in POLICIES:
                snapshot=ROOT/f'versions/{DATE}/{locale}/{path}'
                if not snapshot.exists():write(str(snapshot.relative_to(ROOT)),render(locale,page,body,f'/versions/{DATE}'))
    root_html=(ROOT/'en/index.html').read_text()
    write('index.html',root_html.replace('</head>',f'<script src="{BASE}/assets/language.js" defer></script></head>'))
    version_body='<h1>Policy version history</h1>'
    for version in sorted((ROOT/'versions').iterdir(),reverse=True):
        if not version.is_dir():continue
        version_body+=f'<h2>{version.name}</h2>'+''.join('<h3 lang="'+d['lang']+'">'+d['name']+'</h3><ul>'+''.join(f'<li><a href="{url(locale,page,"/versions/"+version.name)}" lang="{d["lang"]}">{d[page]}</a></li>' for page in POLICIES)+'</ul>' for locale,d in LANGS.items())
    write('versions/index.html',render('en','support',version_body).replace('<h1>Support</h1>','',1).replace('<title>Support','<title>Policy version history'))
    write('.nojekyll','')
    print('Built 30 localized pages, language gateway and policy archive.')

if __name__=='__main__':build()
