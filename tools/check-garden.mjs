import puppeteer from 'puppeteer-core';
import fs from 'node:fs/promises';
import {spawn} from 'node:child_process';
const server=spawn(process.execPath,['server/garden-start.js'],{env:{...process.env,PORT:'3312',HH_DATA_DIR:'./artifacts/test-farm',HH_HELPER:'off',HH_TELEMETRY:'off'},stdio:['ignore','pipe','pipe']});
server.stderr.on('data',d=>process.stderr.write(d));
for(let n=0;n<120;n++){try{const r=await fetch('http://localhost:3312/');if(r.ok)break;}catch{} await new Promise(r=>setTimeout(r,500));}
const browser = await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio']});
await fs.mkdir('artifacts',{recursive:true});
const page=await browser.newPage();
const errors=[];
page.on('pageerror',e=>errors.push(e.message));
await page.setViewport({width:1440,height:900});
try {
 await page.goto('http://localhost:3312/',{waitUntil:'networkidle2',timeout:90000});
 await page.screenshot({path:'artifacts/intro.png'});
 console.log('INTRO',await page.locator('body').map(x=>x.innerText).wait());
 await page.goto('http://localhost:3312/?slot=p1&name=Gardener',{waitUntil:'networkidle2',timeout:90000});
 await page.waitForFunction(()=>window.__hh?.state?.farm && document.querySelector('.garden-letter-button'),{timeout:90000});
 await page.waitForFunction(()=>document.getElementById('boot')?.hidden,{timeout:45000});
 await page.screenshot({path:'artifacts/garden-en.png'});
 console.log('STATE',await page.evaluate(()=>({wallet:window.__hh.state.farm.wallet,text:document.body.innerText.slice(0,2000)})));
 await page.evaluate(async()=>{const m=await import('/js/i18n/index.js');await m.setLang('ar');});
 await page.screenshot({path:'artifacts/garden-ar.png'});
 await page.click('.garden-letter-button');
 await page.screenshot({path:'artifacts/letter-ar.png'});
 console.log('AR',await page.evaluate(()=>({lang:document.documentElement.lang,dir:document.documentElement.dir,text:document.body.innerText.slice(0,1500)})));
 await page.setViewport({width:390,height:844});
 await new Promise(r=>setTimeout(r,1200));
 await page.screenshot({path:'artifacts/mobile-letter-ar.png'});
 console.log('ERRORS',errors);
 if(errors.length)process.exitCode=1;
} finally {await browser.close();server.kill();}
