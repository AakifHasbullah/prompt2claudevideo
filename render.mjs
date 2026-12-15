// Render index.html frame demi frame -> MP4 (dengan audio narration).
// Guna: node render.mjs [--preview t1,t2,...]   (preview = simpan PNG pada masa tertentu sahaja)
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
const require = createRequire(execSync('npm root -g').toString().trim() + '/');
const { chromium } = require('playwright');
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

const FPS = 30;
const root = resolve('.');
const out = resolve(process.env.OUT_DIR || 'out');
const prev = process.argv.includes('--preview') ? process.argv[process.argv.indexOf('--preview') + 1].split(',').map(Number) : null;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto('file://' + root + '/index.html');
await page.evaluate(() => document.fonts.ready);
const total = await page.evaluate(() => window.TOTAL);

if (prev) {
  mkdirSync(out + '/preview', { recursive: true });
  for (const t of prev) {
    await page.evaluate(t => render(t), t);
    await page.screenshot({ path: `${out}/preview/t${t}.png` });
  }
  await browser.close();
  process.exit(0);
}

const frames = out + '/frames';
if (existsSync(frames)) rmSync(frames, { recursive: true });
mkdirSync(frames, { recursive: true });
const n = Math.ceil(total * FPS);
for (let i = 0; i < n; i++) {
  await page.evaluate(t => render(t), i / FPS);
  await page.screenshot({ path: `${frames}/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 94 });
  if (i % 150 === 0) console.log(`frame ${i}/${n}`);
}
await browser.close();
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', `${frames}/f%05d.jpg`,
  '-i', 'assets/narration.wav', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
  '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'seratus-kisah-teladan.mp4'], { stdio: 'inherit' });
console.log('siap: seratus-kisah-teladan.mp4');
