import puppeteer from 'puppeteer-core';import {homedir} from 'os';import {mkdirSync} from 'fs';
const chrome=homedir()+'/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
mkdirSync('rig/cage-dua-frames',{recursive:true});
const browser=await puppeteer.launch({executablePath:chrome,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage();await page.setViewport({width:1080,height:960});
page.on('pageerror',e=>console.log('PAGEERROR',e.message));
await page.goto('http://127.0.0.1:8932/render/cage-dua-badan.html',{waitUntil:'load',timeout:60000});
await page.waitForFunction(()=>window.ready===true,{timeout:60000});
for(const pose of ['rest','raise','bend']){
 await page.evaluate((p)=>window.setPose(p),pose);
 await page.screenshot({path:`rig/cage-dua-frames/${pose}.png`});console.log(pose);}
await browser.close();
