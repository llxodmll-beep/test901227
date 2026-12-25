import { createRequire } from 'module'; const { chromium } = createRequire('/tmp/x.js')('playwright'); import fs from 'fs';
const f=fs.readFileSync('P.woff2').toString('base64'); const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1100,height:260}});
for(const [n,t,c] of [['nm','지휘역량강화센터','font-weight:800;font-size:112px;letter-spacing:-.025em;color:#fff'],['sub','인천소방학교','font-weight:600;font-size:46px;letter-spacing:.32em;text-indent:.32em;color:#DADAD6']]){
 await p.setContent(`<style>@font-face{font-family:P;font-weight:45 920;src:url(data:font/woff2;base64,${f})}body{margin:0;background:transparent;display:grid;place-items:center;height:260px;font-family:P;white-space:nowrap}</style><div style="${c}">${t}</div>`);
 await p.evaluate(()=>document.fonts.load('800 100px P','지').then(()=>document.fonts.ready)); await p.waitForTimeout(300); await p.screenshot({path:n+'.png',omitBackground:true});}
await b.close();
