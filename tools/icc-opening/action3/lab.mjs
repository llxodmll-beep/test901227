import { createRequire } from 'module'; const { chromium } = createRequire('/tmp/x.js')('playwright'); import fs from 'fs';
const f=fs.readFileSync('P.woff2').toString('base64'); const b=await chromium.launch(); const p=await b.newPage({viewport:{width:240,height:60}});
for(const [n,t] of [['l0','드론'],['l1','소방차'],['l2','소방호스'],['l3','복식사다리'],['l4','구급차'],['l5','소방헬기']]){
 await p.setContent(`<style>@font-face{font-family:P;font-weight:45 920;src:url(data:font/woff2;base64,${f})}body{margin:0;background:transparent;display:grid;place-items:center;height:60px;font-family:P;white-space:nowrap}</style><div style="font-weight:700;font-size:26px;letter-spacing:.04em;color:#fff">${t}</div>`);
 await p.evaluate(()=>document.fonts.load('700 26px P','드').then(()=>document.fonts.ready)); await p.waitForTimeout(200); await p.screenshot({path:n+'.png',omitBackground:true});}
await b.close();
