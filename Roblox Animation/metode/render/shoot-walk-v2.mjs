import puppeteer from 'puppeteer-core';
import { homedir } from 'os';
import { mkdirSync } from 'fs';
const chrome = homedir() + '/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
const outDir = process.argv[2] || '/tmp/walk-frames';
const frames = parseInt(process.argv[3] || '300');
mkdirSync(outDir, {recursive:true});
const browser = await puppeteer.launch({
  executablePath: chrome,
  args: ['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],
});
const page = await browser.newPage();
await page.setViewport({width:540, height:960});
page.on('pageerror', e => console.log('PAGEERROR', e.message));
await page.goto('http://127.0.0.1:8931/render/walk-v2.html', {waitUntil:'load', timeout:60000});
await page.waitForFunction(() => window.ready === true, {timeout:60000});
const t0 = Date.now();
for (let i=0;i<frames;i++){
  const t = parseFloat(process.env.START||'0') + i/30;
  await page.evaluate((tt)=>window.setTime(tt), t);
  await page.screenshot({path: `${outDir}/f${String(i).padStart(3,'0')}.png`});
  if (i%60===0) console.log(i, ((Date.now()-t0)/1000).toFixed(1)+'s');
}
console.log('done', frames, ((Date.now()-t0)/1000).toFixed(1)+'s');
await browser.close();
