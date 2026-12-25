// Draws the five 1200x630 share pictures from the still picture and SHARE in search_copy.py.
// Run after build.py: npm run share
import puppeteer from 'puppeteer-core';
import { execFileSync } from 'node:child_process';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const share = JSON.parse(execFileSync('python3', ['-c', 'import json,search_copy as s,build as b;print(json.dumps({k:[b.LANGS[k]["lang"],*v] for k,v in s.SHARE.items()}))'], { cwd: root }));
const data = async (f, type) => `data:${type};base64,${(await readFile(path.join(root, f))).toString('base64')}`;
const [cjk, latin, still, icon] = await Promise.all([data(process.env.FONT ?? 'assets/fonts/huninn-cjk.woff2', 'font/woff2'), data('assets/fonts/huninn-latin.woff2', 'font/woff2'), data('assets/hero/still-light-1200.webp', 'image/webp'), data('assets/icon.png', 'image/png')]);
await mkdir(path.join(root, 'assets/og'), { recursive: true });
const browser = await puppeteer.launch({ executablePath: process.env.CHROME_PATH ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
try {
  const page = await browser.newPage(); await page.setViewport({ width: 1200, height: 630 });
  for (const [key, [lang, name, line, note]] of Object.entries(share)) {
    await page.setContent(`<!doctype html><html lang="${lang}"><style>
      @font-face{font-family:L;src:url(${latin});unicode-range:U+0-1FFF}
      @font-face{font-family:H;src:url(${latin});unicode-range:U+0-1FFF}@font-face{font-family:H;src:url(${cjk});unicode-range:U+2000-FFFF}
      *{margin:0;font-weight:400}body{width:1200px;height:630px;background:#FFF8F1;color:#3D2C29;font-family:${key === 'ja' ? 'L' : 'H'},'Hiragino Maru Gothic ProN','Apple SD Gothic Neo','PingFang TC',sans-serif;position:relative;overflow:hidden}
      .art{position:absolute;right:-6px;top:22px;width:680px}.text{position:absolute;left:64px;top:0;bottom:0;width:520px;display:flex;flex-direction:column;justify-content:center}
      .brand{display:flex;align-items:center;gap:16px;font-size:32px;margin-bottom:34px}.brand img{width:64px;border-radius:16px}
      h1{font-size:${{ en: 49, ko: 52, ja: 48 }[key] ?? 56}px;line-height:1.35;white-space:pre-line}p{margin-top:28px;font-size:25px;color:#5E4B46;line-height:1.5}
    </style><img class="art" src="${still}"><div class="text"><div class="brand"><img src="${icon}">${name}</div><h1>${line}</h1><p>${note}</p></div></html>`);
    await page.evaluate(() => document.fonts.ready);
    await writeFile(path.join(root, `assets/og/${key}.jpg`), await page.screenshot({ type: 'jpeg', quality: 86 }));
  }
} finally { await browser.close(); }
