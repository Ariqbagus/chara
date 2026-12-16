import puppeteer from 'puppeteer-core';
import { homedir } from 'os';
const chrome = homedir() + '/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
const shots = [
  [0,   'sudut-000-depan.png',        ''],
  [45,  'sudut-045-depan-kiri.png',   ''],
  [90,  'sudut-090-kiri.png',         ''],
  [180, 'sudut-180-belakang.png',     ''],
  [270, 'sudut-270-kanan.png',        ''],
  [315, 'sudut-315-depan-kanan.png',  ''],
  [0,   'sudut-closeup-wajah.png',    '&close=1'],
];
const only = process.argv[2];
const browser = await puppeteer.launch({
  executablePath: chrome,
  args: ['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],
});
const page = await browser.newPage();
await page.setViewport({width:540, height:960});
page.on('console', m => console.log('PAGE', m.type(), m.text()));
page.on('pageerror', e => console.log('PAGEERROR', e.message));
for (const [a, name, extra] of shots) {
  if (only && !name.includes(only)) continue;
  const t0 = Date.now();
  await page.goto(`http://127.0.0.1:8931/render/angles.html?a=${a}${extra}`, {waitUntil:'load', timeout:60000});
  await page.waitForFunction(() => document.title === 'DONE' || document.title.startsWith('ERR'), {timeout:60000});
  const title = await page.title();
  if (title !== 'DONE') throw new Error(name + ' ' + title);
  await new Promise(r => setTimeout(r, 300));
  await page.screenshot({path: homedir() + '/workspace/roblox-avatar-yt/angles/' + name});
  console.log(name, ((Date.now()-t0)/1000).toFixed(1) + 's');
}
await browser.close();
