import puppeteer from 'puppeteer-core';
import { homedir } from 'os';
const chrome = homedir() + '/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
const out = process.argv[2] || '../set-jalan-kota/frame.png';
const browser = await puppeteer.launch({executablePath: chrome,
  args: ['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page = await browser.newPage();
await page.setViewport({width:720, height:1280});
page.on('pageerror', e => console.log('PAGEERROR', e.message));
page.on('console', m => console.log('CONSOLE', m.type(), m.text()));
await page.goto('http://127.0.0.1:8941/Roblox%20Animation/metode/set-jalan-kota/index.html', {waitUntil:'load', timeout:60000});
await page.waitForFunction(() => window.ready === true, {timeout:60000});
await new Promise(r => setTimeout(r, 600));
await page.screenshot({path: out});
console.log('done', out);
await browser.close();
