// Bundles the hero scene and exports its still picture. Run in this folder: npm ci && npm run build
//   CHROME_PATH  Chrome or Chromium binary used to draw the still picture
//   FRAMES=0,5   optional: also write preview frames at these seconds to hero/frames/
import { build } from 'esbuild';
import puppeteer from 'puppeteer-core';
import sharp from 'sharp';
import { readFile, writeFile, mkdir, copyFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url)), root = path.dirname(here), out = path.join(root, 'assets/hero');
await mkdir(out, { recursive: true });
const { version } = JSON.parse(await readFile(path.join(here, 'node_modules/three/package.json'), 'utf8'));
const options = { bundle: true, minify: true, target: 'es2022', legalComments: 'none' };
await build({ ...options, entryPoints: [path.join(here, 'scene.js')], format: 'esm', outfile: path.join(out, 'scene.js'), banner: { js: `/* Includes three.js ${version}, MIT License, Copyright 2010-2026 three.js authors. See LICENSE-three.txt */` } });
await build({ ...options, entryPoints: [path.join(here, 'hero.js')], format: 'esm', outfile: path.join(out, 'hero.js') });
await copyFile(path.join(here, 'node_modules/three/LICENSE'), path.join(out, 'LICENSE-three.txt'));

const { outputFiles } = await build({ ...options, entryPoints: [path.join(here, 'scene.js')], format: 'iife', globalName: 'Hero', write: false });
const image = async (n) => `data:image/webp;base64,${(await readFile(path.join(root, `assets/mascot/${n}.webp`))).toString('base64')}`;
const browser = await puppeteer.launch({ executablePath: process.env.CHROME_PATH ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
try {
  const page = await browser.newPage();
  page.on('pageerror', (e) => console.error(e)); page.on('console', (m) => console.log(m.text()));
  await page.setContent('<canvas style="width:700px;height:700px"></canvas>');
  await page.addScriptTag({ content: outputFiles[0].text });
  const draw = (scheme, time, size, light = false) => page.evaluate(async (scheme, time, size, light, search, cheer) => {
    const load = async (s) => { const i = new Image(); i.src = s; await i.decode(); return i; };
    const target = document.createElement('canvas'); target.style.cssText = `width:${size}px;height:${Math.round(size * 0.86)}px`; document.body.replaceChildren(target);
    const s = Hero.create({ target, poses: { search: await load(search), cheer: await load(cheer) }, scheme, light, maxRatio: 1, still: true });
    s.draw(time ?? s.STILL);
    const r = target.toDataURL('image/png'); s.dispose(); return r;
  }, scheme, time, size, light, SEARCH, CHEER);
  const SEARCH = await image('search'), CHEER = await image('cheer');
  const save = (file, data) => writeFile(file, Buffer.from(data.split(',')[1], 'base64'));
  if (process.env.FRAMES) {
    await mkdir(path.join(here, 'frames'), { recursive: true });
    for (const t of process.env.FRAMES.split(',')) await save(path.join(here, `frames/${t}.png`), await draw(process.env.SCHEME ?? 'light', +t, 600, !!process.env.LIGHT));
  } else for (const scheme of ['light', 'dark']) { // one at a time: both use the same page
    const source = sharp(Buffer.from((await draw(scheme, undefined, 2400)).split(',')[1], 'base64')), file = path.join(out, `still-${scheme}-`);
    await Promise.all([656, 1200].flatMap((w) => [source.clone().resize(w).avif({ quality: w === 656 ? 40 : 50, effort: 5 }).toFile(`${file}${w}.avif`), source.clone().resize(w).webp({ quality: 76 }).toFile(`${file}${w}.webp`)]));
  }
} finally { await browser.close(); }
