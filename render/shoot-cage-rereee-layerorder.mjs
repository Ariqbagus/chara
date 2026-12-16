import puppeteer from 'puppeteer-core';import {homedir} from 'os';import {mkdirSync} from 'fs';
const chrome=homedir()+'/.cache/puppeteer/chrome-headless-shell/linux-156.0.8078.47/chrome-headless-shell-linux64/chrome-headless-shell';
mkdirSync('rig/cage-rereee-layerorder-frames',{recursive:true});
const browser=await puppeteer.launch({executablePath:chrome,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage();await page.setViewport({width:540,height:960});
page.on('pageerror',e=>console.log('PAGEERROR',e.message));
await page.goto('http://127.0.0.1:8932/render/cage-rereee-layerorder.html?v='+Date.now(),{waitUntil:'load',timeout:60000});
await page.waitForFunction(()=>window.ready===true,{timeout:60000});
for(const [name,pose,ang] of [['front','rest',0],['side','rest',90],['back','rest',180],['raise','raise',0]]){
 await page.evaluate((p,a)=>window.setPose(p,a),pose,ang);
 await page.screenshot({path:`rig/cage-rereee-layerorder-frames/${name}.png`});console.log(name);}
await browser.close();
