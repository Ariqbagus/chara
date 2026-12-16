import puppeteer from 'puppeteer-core';
import { homedir } from 'os';
import { mkdirSync } from 'fs';
const chrome = homedir() + '/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
const outDir = process.argv[2];
const frames = parseInt(process.argv[3] || '240');
mkdirSync(outDir, {recursive:true});
const browser = await puppeteer.launch({executablePath: chrome,
  args: ['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page = await browser.newPage();
await page.setViewport({width:360, height:640});
page.on('pageerror', e => console.log('PAGEERROR', e.message));
await page.goto('http://127.0.0.1:8937/Roblox%20Animation/metode/video-jalan-orbit/index.html', {waitUntil:'load', timeout:60000});
await page.waitForFunction(() => window.ready === true, {timeout:60000});
const t0 = Date.now();
for (let i=0;i<frames;i++){
  await page.evaluate((tt)=>window.setTime(tt), i/24);
  await page.screenshot({path: `${outDir}/f${String(i).padStart(3,'0')}.png`});
  if (i%48===0) console.log(i, ((Date.now()-t0)/1000).toFixed(1)+'s');
}
console.log('done', frames, ((Date.now()-t0)/1000).toFixed(1)+'s');
await browser.close();
