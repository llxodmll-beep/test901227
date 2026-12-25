// node ovl.js <root> <deck> — 마지막 클릭 화면에서 글끼리 겹치거나 제 칸 아래로 넘친 곳을 찾는다
const { chromium } = require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const [root,deck]=process.argv.slice(2);
const types={'.html':'text/html','.js':'application/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.webp':'image/webp'};
const d=JSON.parse(fs.readFileSync(path.join(root,'taestep/decks',deck+'.json')));
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);let f=path.join(root,p);if(!fs.existsSync(f)||fs.statSync(f).isDirectory()||/\.mp4$|admin\.json$/.test(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(0,async()=>{
  const b=await chromium.launch();
  for(let n=1;n<=d.slides.length;n++){ const s=d.slides[n-1];
    const pg=await b.newPage({viewport:{width:1920,height:1080}});
    await pg.goto(`http://localhost:${srv.address().port}/taestep/play.html?deck=${encodeURIComponent(deck)}#${n}`,{waitUntil:'load'}); await pg.waitForTimeout(1500);
    const meta=Object.fromEntries(s.els.map(e=>[e.id,[e.step||0,e.exit||0]]));
    const out=await pg.evaluate(([sid,meta])=>{ const cur=[...document.querySelectorAll('.ts-slide')].find(x=>x.dataset.id===sid); if(!cur) return ['no slide'];
      const sc=cur.getBoundingClientRect().width/1920;
      const it=[...cur.querySelectorAll('.ts-el-text,.ts-el-dpv')].map(x=>{const h=x.querySelector('[data-edit]')||x.querySelector('.tx-in'); if(!h||!h.textContent.trim()) return null; const r=document.createRange(); r.selectNodeContents(h); const rs=[...r.getClientRects()].filter(q=>q.width>1&&q.height>1); if(!rs.length) return null; const b=x.getBoundingClientRect(); return {id:x.dataset.el,t:h.textContent.trim().slice(0,16),l:Math.min(...rs.map(q=>q.left))/sc,tp:Math.min(...rs.map(q=>q.top))/sc,r:Math.max(...rs.map(q=>q.right))/sc,b:Math.max(...rs.map(q=>q.bottom))/sc,bb:b.bottom/sc};}).filter(Boolean);
      const res=[]; const live=(a,b)=>{const [s1,e1]=meta[a.id]||[0,0],[s2,e2]=meta[b.id]||[0,0]; const lo=Math.max(s1,s2); return !(e1&&e1<=lo)&&!(e2&&e2<=lo);};
      for(let i=0;i<it.length;i++){ const a=it[i]; if(a.b>a.bb+14) res.push('넘침 '+a.id+' "'+a.t+'" +'+Math.round(a.b-a.bb));
        for(let j=i+1;j<it.length;j++){const c=it[j]; if(!live(a,c)) continue; const ox=Math.min(a.r,c.r)-Math.max(a.l,c.l), oy=Math.min(a.b,c.b)-Math.max(a.tp,c.tp); if(ox>8&&oy>8) res.push('겹침 '+a.id+' "'+a.t+'" × '+c.id+' "'+c.t+'" '+Math.round(oy));}}
      return res; },[s.id,meta]);
    if(out.length) console.log(n, out.join(' | ')); await pg.close(); }
  await b.close(); srv.close(); });
