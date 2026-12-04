#!/usr/bin/env node
// Render a Pixel Forge trailer page to MP4, frame-exact.
//
// Usage: node scripts/render-trailer.mjs <trailer.html> <music.wav|-> <out.mp4>
//
// Trailer page contract (see agents/pixel-animator.md):
//   <canvas id="screen" width="320" height="180">
//   window.TRAILER = { fps: 30, duration: <seconds> }
//   window.drawFrame(t)  // draws the frame at time t (seconds). Pure: same t -> same pixels.
//
// Frames are read from the 320x180 canvas and upscaled to 1280x720 with
// nearest-neighbour scaling, so pixels stay crisp.

import { spawn } from 'node:child_process';
import { existsSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import puppeteer from 'puppeteer-core';

const [htmlArg, wavArg, outArg] = process.argv.slice(2);
if (!htmlArg || !wavArg || !outArg) {
  console.error('usage: node scripts/render-trailer.mjs <trailer.html> <music.wav|-> <out.mp4>');
  process.exit(2);
}
const html = resolve(htmlArg);
const wav = wavArg === '-' ? null : resolve(wavArg);
const out = resolve(outArg);
if (!existsSync(html)) throw new Error(`trailer page not found: ${html}`);
if (wav && !existsSync(wav)) throw new Error(`music not found: ${wav}`);
mkdirSync(dirname(out), { recursive: true });

// Headless browser: Firefox by default; BROWSER=chrome to use Chrome.
// BROWSER_PATH overrides the executable for either.
const BROWSER = (process.env.BROWSER ?? 'firefox').toLowerCase();
const browser = BROWSER === 'chrome'
  ? await puppeteer.launch({
      executablePath: process.env.BROWSER_PATH ?? '/usr/bin/google-chrome-stable',
      headless: true,
      args: ['--no-sandbox', '--use-angle=swiftshader'],
    })
  : await puppeteer.launch({
      browser: 'firefox',
      executablePath: process.env.BROWSER_PATH ?? '/usr/bin/firefox',
      headless: true,
    });

try {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto(`${pathToFileURL(html).href}?render=1`, { waitUntil: 'load' });
  await page.waitForFunction('window.TRAILER && typeof window.drawFrame === "function"', { timeout: 10000 });
  if (errors.length) throw new Error(`page errors:\n${errors.join('\n')}`);

  const { fps, duration } = await page.evaluate(() => window.TRAILER);
  if (!(fps > 0 && duration > 0)) throw new Error(`bad window.TRAILER: ${JSON.stringify({ fps, duration })}`);
  const total = Math.round(fps * duration);
  console.log(`rendering ${total} frames (${duration}s @ ${fps}fps) from ${htmlArg}`);

  const ffArgs = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-'];
  if (wav) ffArgs.push('-i', wav);
  ffArgs.push(
    '-vf', 'scale=1280:720:flags=neighbor,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
  );
  if (wav) ffArgs.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
  ffArgs.push(out);
  const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });
  const ffDone = new Promise((res, rej) => ff.on('close', (c) => (c === 0 ? res() : rej(new Error(`ffmpeg exited ${c}`)))));

  for (let i = 0; i < total; i++) {
    const dataUrl = await page.evaluate((t) => {
      window.drawFrame(t);
      return document.getElementById('screen').toDataURL('image/png');
    }, i / fps);
    const png = Buffer.from(dataUrl.split(',')[1], 'base64');
    if (!ff.stdin.write(png)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % fps === 0) process.stdout.write(`\r  ${Math.round((100 * i) / total)}%`);
  }
  ff.stdin.end();
  await ffDone;
  if (errors.length) throw new Error(`page errors during render:\n${errors.join('\n')}`);
  console.log(`\r  100% -> ${outArg}`);
} finally {
  await browser.close();
}
