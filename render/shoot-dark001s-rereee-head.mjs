import puppeteer from 'puppeteer-core';
import { homedir } from 'os'; import fs from 'fs';
const chrome=homedir()+'/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
fs.mkdirSync('dark001s/frames-rereee-head',{recursive:true});
const browser=await puppeteer.launch({executablePath:chrome,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage();await page.setViewport({width:540,height:960});
page.on('pageerror',e=>console.log('PAGEERROR',e.message));
for(const [name,a] of [['depan',0],['samping',90],['belakang',180],['45',45]]){
 await page.goto(`http://127.0.0.1:8932/render/dark001s-rereee-head.html?a=${a}`,{waitUntil:'load',timeout:60000});
 await page.waitForFunction(()=>document.title==='DONE'||document.title.startsWith('ERR'),{timeout:60000});
 console.log(name,await page.title());
 await new Promise(r=>setTimeout(r,200));
 await page.screenshot({path:`dark001s/frames-rereee-head/${name}.png`});
}
await browser.close();
