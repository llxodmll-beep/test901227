// node fit.js <repoRoot> <deck> <out.json> — 20보다 작은 글을 20으로 키워도 제 칸 안에 들어가는 요소를 찾는다
const { chromium } = require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const [root,deck,out]=process.argv.slice(2);
const types={'.html':'text/html','.js':'application/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.webp':'image/webp','.mp4':'video/mp4'};
const d=JSON.parse(fs.readFileSync(path.join(root,'taestep/decks',deck+'.json')));
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/admin.json')){r.writeHead(404);return r.end();}let f=path.join(root,p);if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!fs.existsSync(f)||/\.mp4$/.test(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(0,async()=>{
  const port=srv.address().port; const b=await chromium.launch(); const res={};
  for(let n=1;n<=d.slides.length;n++){
    const s=d.slides[n-1]; const cand=[];
    for(const e of s.els){ let f=0; if(e.type==='text') f=+e.fs||0; else if(e.type==='dpv'&&e.kind==='text'){const m=/font-size:([\d.]+)px/.exec(e.html); f=m?+m[1]:0;} if(f>0&&f<20) cand.push([e.id,e.type,f]); }
    if(!cand.length) continue;
    const steps=Math.max(0,...s.els.map(e=>+e.step||0));
    const pg=await b.newPage({viewport:{width:1920,height:1080}});
    await pg.goto(`http://localhost:${port}/taestep/play.html?deck=${encodeURIComponent(deck)}#${n}`,{waitUntil:'load'});
    await pg.waitForTimeout(2200);
    for(let i=0;i<steps;i++){await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(250);}
    await pg.waitForTimeout(900);
    res[s.id]=await pg.evaluate(([cand,sid])=>{
      const ok=[]; const all=[...document.querySelectorAll('.ts-el')];
      const sl=all.map(x=>x.closest('.ts-slide')).find(Boolean);
      const cur=[...document.querySelectorAll('.ts-slide')].find(x=>x.dataset.id===sid);
      const rectOf=h=>{const r=document.createRange(); r.selectNodeContents(h); const rs=[...r.getClientRects()].filter(q=>q.width>0.5&&q.height>0.5); if(!rs.length) return null; return {l:Math.min(...rs.map(q=>q.left)),t:Math.min(...rs.map(q=>q.top)),r:Math.max(...rs.map(q=>q.right)),b:Math.max(...rs.map(q=>q.bottom))};};
      const others=[...cur.querySelectorAll('.ts-el-text,.ts-el-dpv')].map(x=>{const h=x.querySelector('[data-edit]')||x.querySelector('.tx-in'); if(!h||!h.textContent.trim()) return null; const st=getComputedStyle(x); if(st.display==='none') return null; const r=rectOf(h); return r?{id:x.dataset.el,r}:null;}).filter(Boolean);
      const hit=(a,b)=>a.l<b.r-2&&a.r>b.l+2&&a.t<b.b-2&&a.b>b.t+2;
      for(const [id,type,f] of cand){
        const el=cur.querySelector(`.ts-el[data-el="${CSS.escape(id)}"]`); if(!el) continue;
        const hold=el.querySelector('[data-edit]')||el.querySelector('.tx-in')||el; const tgt=el.firstElementChild;
        const meas=()=>{const r=document.createRange(); r.selectNodeContents(hold); const rects=[...r.getClientRects()].filter(q=>q.width>0.5); if(!rects.length) return null; return {l:Math.min(...rects.map(q=>q.left)),t:Math.min(...rects.map(q=>q.top)),r:Math.max(...rects.map(q=>q.right)),b:Math.max(...rects.map(q=>q.bottom)),n:new Set(rects.map(q=>Math.round(q.top))).size};};
        const box=el.getBoundingClientRect(); const sc=box.width/el.offsetWidth||1; const before=meas(); if(!before) continue;
        const old=tgt.style.fontSize; tgt.style.fontSize='20px'; const holdOld=hold.style.fontSize; if(hold!==tgt&&hold.style.fontSize) hold.style.fontSize='20px';
        const a=meas(); tgt.style.fontSize=old; hold.style.fontSize=holdOld;
        if(!a) continue;
        const tol=1.5*sc;
        const clash=others.some(o=>o.id!==id&&hit(a,o.r)&&!hit(before,o.r)); if(!clash&&(a.b-a.t)>(before.b-before.t)+0.5&&a.r<=box.right+tol&&a.b<=box.bottom+tol&&a.l>=box.left-tol&&a.t>=box.top-tol&&a.n<=before.n) ok.push(id);
      }
      return ok; }, [cand,s.id]);
    console.log(n, cand.length, res[s.id].length);
    await pg.close();
  }
  fs.writeFileSync(out,JSON.stringify(res,null,1)); await b.close(); srv.close();
});
