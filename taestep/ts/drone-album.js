/* DRONE MASTER 사진첩 — 교육 사진 · 교육 준비 사진 (2026-12-26 사용자 요청)
   사진은 이 기기에서 줄인 뒤(긴 변 2048 + 미리보기 640, 위치 정보는 사라짐) 관리자 열쇠로 암호화해 drone/album/<id>.bin · <id>-t.bin 으로,
   목록(제목 · 기수 · 날짜 · 설명)은 암호화해 drone/album/index.json 으로 올린다. 한 번 넣을 때 커밋 하나로 묶고, 바로 저장된다([저장] 단추와 따로).
   drone.html 의 $ · esc · store · courseIds · ensureKey · ab2b64 를 쓴다. */
const DAlbum=(()=>{
  const DIR='drone/album/',IX=DIR+'index.json',KINDS=['교육','교육 준비'],BIG=2048,SMALL=640,MAXN=60;
  let items=[],state='idle',err='',kind='',course='',mod='',io=null,at=0;
  const urls={},wait={},order=[];                       // 풀어 둔 사진 주소(큰 사진은 최근 12장만 들고 있는다)
  const E=(m,o)=>Object.assign(new Error(m),o);
  const nap=ms=>new Promise(r=>setTimeout(r,ms));
  const base=()=>{const c=TSStore.repo();return `https://api.github.com/repos/${c.owner}/${c.repo}`};
  const br=()=>encodeURIComponent(TSStore.repo().branch);
  async function gh(path,{method='GET',body,raw,soft}={},n=0){
    const c=TSStore.repo();let r;
    try{r=await fetch(base()+path,{method,cache:'no-store',headers:Object.assign({Accept:raw?'application/vnd.github.raw+json':'application/vnd.github+json'},c.token?{Authorization:'Bearer '+c.token}:{}),body:body?JSON.stringify(body):undefined})}
    catch{if(n<2){await nap(1500*(n+1));return gh(path,{method,body,raw,soft},n+1)}throw E('인터넷 연결을 확인해 주세요',{code:'offline'})}
    if(r.status===404&&soft)return null;
    const slow=r.status===429||(r.status===403&&(r.headers.get('retry-after')||r.headers.get('x-ratelimit-remaining')==='0'));
    if((slow||r.status>=500)&&n<3){const s=slow?Math.min(90,+r.headers.get('retry-after')||60):2*(n+1);if(slow)say(`GitHub 이 잠시 쉬어 달라고 해서 ${s}초 기다립니다…`);await nap(s*1000);return gh(path,{method,body,raw,soft},n+1)}
    if(!r.ok)throw E(r.status===401?'GitHub 토큰이 만료되었거나 틀렸습니다':r.status===403||r.status===404?'이 토큰으로는 저장할 수 없습니다(권한 확인)':'GitHub 요청 실패('+r.status+')',{status:r.status,code:r.status===401?'notoken':'net'});
    return raw?r:r.json();
  }
  const open=async f=>{if(!f)return[];const o=await TSAccess.decryptJson(f);if(!o||!Array.isArray(o.items))throw E('열쇠가 맞지 않아 사진 목록을 열 수 없습니다 — 관리자로 다시 들어가 주세요',{code:'nokey'});return o.items};
  async function load(force){
    if(state==='busy'||(!force&&state==='ok'&&Date.now()-at<60000))return;
    const first=state!=='ok';if(first)state='busy';
    try{let f=null;
      if(TSStore.repo().token){const r=await gh(`/contents/taestep/${IX}?ref=${br()}&t=${Date.now()}`,{raw:true,soft:true});f=r?await r.json():null}
      else{const r=await fetch(IX+'?t='+Date.now(),{cache:'no-store'});if(r.ok)f=await r.json();else if(r.status!==404)throw E('사진 목록을 불러오지 못했습니다')}
      const m=f&&f.modified||'';
      if(first||m>mod){items=await open(f);mod=m;state='ok';at=Date.now();paint();nav()}else{state='ok';at=Date.now()}
    }catch(e){if(first){state='err';err=e.message||String(e);paint()}}
  }
  /* 사진 파일과 목록을 커밋 하나로 올린다. 그사이 다른 곳에서 저장했으면 최신 목록에 다시 얹는다 */
  async function commit(msg,change,add=[],del=[]){
    if(!TSStore.repo().token)throw E('GitHub 연결이 필요합니다',{code:'notoken'});
    await ensureKey();
    for(let n=0;;n++){
      const head=(await gh(`/git/ref/heads/${br()}?t=${Date.now()}`)).object.sha,tree0=(await gh('/git/commits/'+head)).tree.sha;
      const r=await gh(`/contents/taestep/${IX}?ref=${head}`,{raw:true,soft:true}),list=change(await open(r?await r.json():null));
      const file=Object.assign({v:1,kind:'drone-album',modified:new Date().toISOString(),n:list.length},await TSAccess.encryptJson({items:list}));
      const tree=[{path:'taestep/'+IX,mode:'100644',type:'blob',content:JSON.stringify(file)+'\n'},...add.map(a=>({path:'taestep/'+DIR+a.name,mode:'100644',type:'blob',sha:a.sha})),...del.map(d=>({path:'taestep/'+DIR+d,mode:'100644',type:'blob',sha:null}))];
      const t=await gh('/git/trees',{method:'POST',body:{base_tree:tree0,tree}}),c=await gh('/git/commits',{method:'POST',body:{message:msg,tree:t.sha,parents:[head]}});
      try{await gh('/git/refs/heads/'+br(),{method:'PATCH',body:{sha:c.sha,force:false}})}
      catch(e){if((e.status===422||e.status===409)&&n<4){await nap(400*(n+1));continue}throw e}
      items=list;mod=file.modified;state='ok';at=Date.now();return;
    }
  }
  const put=async(u8,name)=>({name,sha:(await gh('/git/blobs',{method:'POST',body:{content:ab2b64(await TSAccess.encryptBytes(u8)),encoding:'base64'}})).sha});
  function src(id,small){ // 암호를 푼 사진 주소
    const k=id+(small?'-t':'');if(urls[k])return Promise.resolve(urls[k]);
    return wait[k]??=(async()=>{try{let b=null;
      try{const r=await fetch(DIR+k+'.bin');if(r.ok)b=await r.arrayBuffer()}catch{}
      if(!b&&TSStore.repo().token){const r=await gh(`/contents/taestep/${DIR}${k}.bin?ref=${br()}`,{raw:true,soft:true});if(r)b=await r.arrayBuffer()}
      if(!b)throw E('사진을 아직 받을 수 없습니다 — 올린 직후라면 2~5분 뒤에 다시 열어 주세요');
      return keep(k,new Blob([await TSAccess.decryptBytes(b)],{type:'image/jpeg'}))}finally{delete wait[k]}})();
  }
  function keep(k,blob){urls[k]=URL.createObjectURL(blob);
    if(!k.endsWith('-t')){order.push(k);while(order.length>12){const o=order.shift();const u=urls[o];delete urls[o];setTimeout(()=>URL.revokeObjectURL(u),20000)}}
    return urls[k]}

  /* ---------- 화면 ---------- */
  const day=d=>d?d.replace(/-/g,'.'):'';
  const cName=x=>x.c?((store.courses[x.c]||{}).name||x.cn||'삭제한 기수'):'';
  const byDate=(a,b)=>String(b.d||'').localeCompare(String(a.d||''))||String(a.at||'').localeCompare(String(b.at||''));
  const shown=()=>items.filter(x=>(!kind||x.k===kind)&&(!course||x.c===course)).sort(byDate);
  function groups(){const m=new Map();for(const x of shown()){const k=(x.c||'')+'|'+x.k;if(!m.has(k))m.set(k,{t:[cName(x),x.k].filter(Boolean).join(' · '),L:[]});m.get(k).L.push(x)}return[...m.values()]}
  const flat=()=>groups().flatMap(g=>g.L);
  const span=L=>{const d=L.map(x=>x.d).filter(Boolean).sort();return d.length?(d[0]===d.at(-1)?day(d[0]):day(d[0])+' – '+day(d.at(-1))):''};
  const ratio=x=>Math.max(.62,Math.min(2.2,(x.w||3)/(x.h||2)));
  const alt=x=>x.t||[cName(x),x.k,day(x.d)].filter(Boolean).join(' · ')+' 사진';
  const nav=()=>{const n=document.getElementById('nav');if(n&&!n.classList.contains('sorting'))n.innerHTML=navHTML()};
  function body(){
    if(state==='idle'||state==='busy')return `<section class="card"><p class="muted" style="margin:0">사진첩을 여는 중…</p></section>`;
    if(state==='err')return `<section class="card empty-state"><h3>사진첩을 열지 못했습니다</h3><p class="muted">${esc(err)}</p><button class="btn" data-al="reload">다시 시도</button></section>`;
    if(!items.length)return `<section class="al-empty"><h3>아직 사진이 없습니다</h3><p>교육하던 날의 사진, 장비를 챙기고 비행장을 꾸리던 준비 사진을 한곳에 모아 두세요.<br>여러 장을 한꺼번에 고르거나 이 화면에 끌어다 놓으면 됩니다.</p><button class="btn primary" data-al="add">사진 넣기</button></section>`;
    const cnt=k=>items.filter(x=>x.k===k).length,cs=[...new Set(items.map(x=>x.c).filter(Boolean))].sort((a,b)=>courseIds().indexOf(a)-courseIds().indexOf(b));
    const chip=(f,v,l,n)=>`<button class="chip" data-al="${f}" data-v="${esc(v)}" aria-pressed="${(f==='kind'?kind:course)===v}">${esc(l)}${n===''?'':` <span class="mono">${n}</span>`}</button>`;
    const G=groups(),all=flat(),hero=all.find(x=>x.star)||all[0];
    return `<div class="al-bar"><div class="chips" role="group" aria-label="사진 종류">${chip('kind','','전체',items.length)}${KINDS.map(k=>chip('kind',k,k,cnt(k))).join('')}</div>
      ${cs.length?`<div class="chips" role="group" aria-label="기수">${chip('course','','모든 기수','')}${cs.map(c=>chip('course',c,cName({c,cn:(items.find(x=>x.c===c)||{}).cn}),items.filter(x=>x.c===c).length)).join('')}</div>`:''}</div>
     ${!all.length?`<section class="card empty-state"><h3>여기에 맞는 사진이 없습니다</h3><button class="btn" data-al="clear">전체 보기</button></section>`:`
     <button class="al-hero" data-al="open" data-id="${hero.id}" aria-label="${esc(alt(hero))} 크게 보기"><img data-src="${hero.id}" data-full alt=""><span class="al-cap"><b>${esc(hero.t||[cName(hero),hero.k].filter(Boolean).join(' · '))}</b><span>${esc([hero.t?[cName(hero),hero.k].filter(Boolean).join(' · '):'',day(hero.d)].filter(Boolean).join('  |  '))}</span></span></button>
     ${G.map(g=>`<section class="al-group"><header><h3>${esc(g.t)}</h3><span>${[span(g.L),g.L.length+'장'].filter(Boolean).join('  |  ')}</span></header>
       <div class="al-row">${g.L.map(x=>`<button class="al-ph" style="--r:${ratio(x).toFixed(3)}" data-al="open" data-id="${x.id}" aria-label="${esc(alt(x))} 크게 보기"><img data-src="${x.id}" alt="">${x.t?`<span>${esc(x.t)}</span>`:''}</button>`).join('')}<i></i></div></section>`).join('')}`}`;
  }
  const view=()=>`<div class="pagehead al-head"><div><h2>사진첩</h2><p>교육 사진과 교육 준비 사진을 모아 둡니다. <span class="lockhint">관리자만 · 암호화해서 저장</span></p></div>${items.length?`<button class="btn primary" data-al="add">사진 넣기</button>`:''}</div><div id="alBody">${body()}</div>`;
  function paint(){if(route!=='album')return;const y=scrollY,m=document.getElementById('main');m.innerHTML=view();scrollTo(0,y);mount()}
  function mount(){
    if(route!=='album')return;
    if(io)io.disconnect();
    const fill=im=>{const f=im.hasAttribute('data-full');src(im.dataset.src,!f).then(u=>{im.src=u;im.decode?.().catch(()=>{}).then(()=>im.classList.add('on'))}).catch(()=>{const b=im.parentNode;if(b&&!b.querySelector('.al-no'))b.insertAdjacentHTML('beforeend','<em class="al-no">곧 보입니다</em>')})};
    io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);fill(e.target)}}),{rootMargin:'500px 0px'});
    document.querySelectorAll('#alBody img[data-src]').forEach(i=>{const k=i.dataset.src+(i.hasAttribute('data-full')?'':'-t');if(urls[k]){i.src=urls[k];i.classList.add('on')}else io.observe(i)});
    load();
  }

  /* ---------- 크게 보기 ---------- */
  let box=null,cur='',tok=0;
  function show(id){
    const L=flat(),i=L.findIndex(x=>x.id===id);if(i<0)return shut();cur=id;const x=L[i],my=++tok;
    if(!box){box=document.createElement('dialog');box.className='al-box';box.setAttribute('aria-label','사진 크게 보기');document.body.appendChild(box);
      box.addEventListener('close',()=>{tok++;const b=document.querySelector(`.al-ph[data-id="${cur}"]`);if(b)b.focus({preventScroll:false})});
      box.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();go(e.key==='ArrowRight'?1:-1)}});
      let sx=0,sy=0,sw=false;box.addEventListener('touchstart',e=>{sw=e.touches.length===1;sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
      box.addEventListener('touchend',e=>{if(!sw)return;const t=e.changedTouches[0],dx=t.clientX-sx;if(Math.abs(dx)>50&&Math.abs(dx)>1.5*Math.abs(t.clientY-sy))go(dx<0?1:-1)},{passive:true})}
    const f=document.activeElement&&box.contains(document.activeElement)&&document.activeElement.dataset.al;
    box.innerHTML=`<div class="al-stage"><img alt="${esc(alt(x))}"><p class="al-wait" role="status" hidden></p>
       ${L.length>1?`<button class="al-nav p" data-al="prev" aria-label="앞 사진"><svg class="hi" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button class="al-nav n" data-al="next" aria-label="다음 사진"><svg class="hi" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>`:''}</div>
      <div class="al-info"><div><b>${esc(x.t||[cName(x),x.k].filter(Boolean).join(' · '))}</b><span>${esc([i+1+' / '+L.length,x.t?[cName(x),x.k].filter(Boolean).join(' · '):'',day(x.d)].filter(Boolean).join('  |  '))}</span>${x.n?`<p>${esc(x.n)}</p>`:''}</div>
       <div class="row"><button class="btn sm" data-al="star" aria-pressed="${!!x.star}">${x.star?'대표 사진 해제':'대표 사진으로'}</button><button class="btn sm" data-al="edit">고치기</button><button class="btn sm" data-al="down">내려받기</button><button class="btn sm" data-al="del">지우기</button><button class="btn sm primary" data-al="close">닫기</button></div></div>`;
    if(!box.open)box.showModal();
    const to=f&&box.querySelector(`[data-al="${f}"]`)||box.querySelector('[data-al="close"]');to.focus({preventScroll:true});
    const im=box.querySelector('img'),w=box.querySelector('.al-wait');
    if(urls[x.id])im.src=urls[x.id];else{if(urls[x.id+'-t'])im.src=urls[x.id+'-t'];else{w.hidden=false;w.textContent='사진을 여는 중…'}
      src(x.id).then(u=>{if(my===tok){im.src=u;w.hidden=true}}).catch(e=>{if(my===tok){w.hidden=false;w.textContent=e.message||String(e)}})}
    [L[i+1],L[i-1]].forEach(y=>y&&src(y.id).catch(()=>{}));
  }
  const go=d=>{const L=flat(),i=L.findIndex(x=>x.id===cur);if(L.length>1)show(L[(i+d+L.length)%L.length].id)};
  const shut=()=>{if(box&&box.open)box.close()};
  const note=t=>{const p=box&&box.querySelector('.al-info span');if(p)p.textContent=t};

  /* ---------- 넣기 · 고치기 ---------- */
  let dlg=null,picks=[],editing='',busy=false;
  const say=(t,bad)=>{const m=dlg&&dlg.querySelector('.al-msg');if(m){m.textContent=t;m.classList.toggle('bad',!!bad)}};
  function form(x,files){
    if(busy)return;editing=x?x.id:'';clearPicks();
    if(!dlg){dlg=document.createElement('dialog');dlg.className='al-dlg';document.body.appendChild(dlg);
      dlg.addEventListener('cancel',e=>{if(busy)e.preventDefault()});dlg.addEventListener('close',()=>{clearPicks();editing=''});
      dlg.addEventListener('submit',e=>{e.preventDefault();if(!busy)(editing?saveEdit():upload())});
      dlg.addEventListener('change',e=>{if(e.target.type==='file'){addPicks([...e.target.files]);e.target.value=''}})}
    const v=x||{k:kind||'교육',c:course||'',d:'',t:'',n:''};
    dlg.innerHTML=`<form><h3>${x?'사진 정보 고치기':'사진 넣기'}</h3>
      ${x?'':`<label class="al-drop"><input type="file" accept="image/*" multiple><b>사진 고르기</b><span>여러 장을 한꺼번에 고르거나 끌어다 놓으세요 · 한 번에 ${MAXN}장까지</span></label><div class="al-picks"></div>`}
      <div class="al-f"><label>종류<select name="k">${KINDS.map(k=>`<option${v.k===k?' selected':''}>${k}</option>`).join('')}</select></label>
       <label>기수<select name="c"><option value="">기수 없음</option>${courseIds().map(c=>`<option value="${esc(c)}"${v.c===c?' selected':''}>${esc(store.courses[c].name||'(이름 없음)')}</option>`).join('')}${v.c&&!store.courses[v.c]?`<option value="${esc(v.c)}" selected>${esc(cName(v))}</option>`:''}</select></label>
       <label>날짜<input type="date" name="d" value="${esc(v.d||'')}"></label>
       <label class="wide">제목<input name="t" maxlength="80" value="${esc(v.t||'')}" placeholder="예: 야간 열화상 수색 실습"></label>
       <label class="wide">설명<textarea name="n" rows="2" maxlength="500">${esc(v.n||'')}</textarea></label></div>
      ${x?'':'<p class="al-tip">날짜를 비우면 사진에 적힌 촬영일을 씁니다. 제목과 설명은 고른 사진 모두에 똑같이 들어가고, 나중에 한 장씩 고칠 수 있습니다.</p>'}
      ${TSStore.repo().token?'':`<label class="al-tk">GitHub 토큰 <small>이 기기에서 처음 저장할 때 한 번</small><input name="tk" type="text" placeholder="github_pat_…" autocomplete="off" autocapitalize="off" spellcheck="false" data-lpignore="true" data-1p-ignore style="-webkit-text-security:disc"></label>`}
      <div class="al-prog" hidden><i></i></div>
      <div class="al-end"><p class="al-msg" role="status"></p><button type="button" class="btn" data-al="cancel">취소</button><button class="btn primary" id="alGo">${x?'저장':'올리기'}</button></div></form>`;
    dlg.showModal();if(files)addPicks(files);else picksHTML();
  }
  function clearPicks(){picks.forEach(p=>URL.revokeObjectURL(p.u));picks=[]}
  function addPicks(fs){if(busy)return;const ok=fs.filter(f=>/^image\//.test(f.type)||/\.(jpe?g|png|webp|gif|heic|heif)$/i.test(f.name)),bad=fs.length-ok.length;let over=0;
    for(const f of ok){if(picks.length>=MAXN){over++;continue}if(!picks.some(p=>p.f.name===f.name&&p.f.size===f.size&&p.f.lastModified===f.lastModified))picks.push({f,u:URL.createObjectURL(f),st:''})}
    picksHTML();say([bad?`사진이 아닌 파일 ${bad}개는 뺐습니다(영상은 기수 화면의 「사진·영상」에)`:'',over?`한 번에 ${MAXN}장까지라 ${over}장은 다음에 넣어 주세요`:''].filter(Boolean).join(' · '),bad||over)}
  function picksHTML(){const o=dlg.querySelector('.al-picks'),g=dlg.querySelector('#alGo');if(!o)return;
    o.innerHTML=picks.map((p,i)=>`<span class="${p.st}"><img src="${p.u}" alt="${esc(p.f.name)}"><button type="button" data-al="unpick" data-i="${i}" aria-label="${esc(p.f.name)} 빼기">×</button></span>`).join('');
    g.disabled=busy||!picks.length;g.textContent=picks.length?picks.length+'장 올리기':'올리기'}
  const val=()=>{const f=dlg.querySelector('form').elements,c=f.c.value;return{k:f.k.value,c,cn:c?((store.courses[c]||{}).name||(items.find(x=>x.c===c)||{}).cn||''):'',d:f.d.value,t:f.t.value.trim(),n:f.n.value.trim()}};
  function token(){const i=dlg.querySelector('[name=tk]');if(i&&i.value.trim())TSStore.setToken(i.value.trim());if(!TSStore.repo().token){say('GitHub 토큰을 넣어 주세요',true);if(i)i.focus();return false}return true}
  function lock(on){busy=on;dlg.querySelectorAll('input,select,textarea,button').forEach(e=>e.disabled=on);const p=dlg.querySelector('.al-prog');if(p)p.hidden=!on}
  const leave=e=>{e.preventDefault();e.returnValue=''};
  /* JPEG 의 촬영일(EXIF DateTimeOriginal). 없으면 '' — 파일 날짜로 짐작하지 않는다 */
  async function shotDay(f){try{const v=new DataView(await f.slice(0,262144).arrayBuffer());if(v.getUint16(0)!==0xFFD8)return'';
    for(let p=2;p+4<v.byteLength;){const m=v.getUint16(p),len=v.getUint16(p+2);if(m===0xFFE1&&v.getUint32(p+4)===0x45786966){const b=p+10,le=v.getUint16(b)===0x4949,u2=o=>v.getUint16(b+o,le),u4=o=>v.getUint32(b+o,le);
        const find=(d,t)=>{for(let i=0,n=u2(d);i<n;i++){const o=d+2+i*12;if(u2(o)===t)return u4(o+8)}return 0};
        const ex=find(u4(4),0x8769),o=ex&&find(ex,0x9003);if(!o)return'';let s='';for(let i=0;i<10;i++)s+=String.fromCharCode(v.getUint8(b+o+i));
        return /^(19|20)\d\d:(0[1-9]|1[0-2]):(0[1-9]|[12]\d|3[01])$/.test(s)?s.replace(/:/g,'-'):''}
      if((m&0xFF00)!==0xFF00||m===0xFFDA)return'';p+=2+len}}catch{}return''}
  async function shrink(p){let im;
    try{im=await createImageBitmap(p.f,{imageOrientation:'from-image'})}catch{im=new Image();im.src=p.u;try{await im.decode()}catch{throw E(/\.hei[cf]$/i.test(p.f.name)?'이 브라우저가 못 여는 HEIC 사진':'열 수 없는 사진')}}
    const W=im.width||im.naturalWidth,H=im.height||im.naturalHeight,out={};
    for(const [k,max,q] of [['big',BIG,.86],['small',SMALL,.8]]){const s=Math.min(1,max/Math.max(W,H)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(W*s));c.height=Math.max(1,Math.round(H*s));
      const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.imageSmoothingQuality='high';g.drawImage(im,0,0,c.width,c.height);
      out[k]=await new Promise((r,x)=>c.toBlob(b=>b?r(b):x(E('사진을 줄이지 못했습니다')),'image/jpeg',q));if(k==='big'){out.w=c.width;out.h=c.height}c.width=c.height=0}
    im.close?.();return out}
  async function upload(){
    if(!picks.length||!token())return;const v=val(),todo=picks.slice(),done=[],bad=[];let n=0,stop=null;
    lock(true);addEventListener('beforeunload',leave);const bar=dlg.querySelector('.al-prog i'),tick=()=>{say(`사진을 암호화해서 올리는 중… ${n} / ${todo.length}`);bar.style.width=n/todo.length*100+'%'};tick();
    try{await ensureKey();const q=todo.slice();
      const run=async()=>{for(let p;!stop&&(p=q.shift());){try{const s=await shrink(p),id='p'+uid(),d=v.d||await shotDay(p.f);
          const f=[await put(new Uint8Array(await s.big.arrayBuffer()),id+'.bin'),await put(new Uint8Array(await s.small.arrayBuffer()),id+'-t.bin')];
          done.push({p,f,s,x:{...v,id,d,w:s.w,h:s.h,at:new Date().toISOString()}});p.st='ok'}
        catch(e){if(e.code){stop=e;return}p.st='no';bad.push(p.f.name+': '+(e.message||e))}n++;tick()}};
      await Promise.all([run(),run()]);
      if(done.length){say('목록을 저장하는 중…');done.sort((a,b)=>todo.indexOf(a.p)-todo.indexOf(b.p));
        await commit(`DRONE MASTER 사진첩: ${done.length}장 추가`,L=>L.concat(done.map(o=>o.x)),done.flatMap(o=>o.f));
        done.forEach(o=>{keep(o.x.id+'-t',o.s.small);URL.revokeObjectURL(o.p.u)});picks=picks.filter(p=>!done.some(o=>o.p===p));
        if(kind&&kind!==v.k)kind='';if(course&&course!==v.c)course='';paint();nav()}
    }catch(e){stop=e}
    removeEventListener('beforeunload',leave);lock(false);picksHTML();
    if(!stop&&!bad.length){dlg.close();setSave(`사진 ${done.length}장을 사진첩에 넣었습니다`);return}
    say([done.length&&!picks.some(p=>p.st==='ok')?`${done.length}장은 넣었습니다`:'',stop?(stop.message||String(stop)):'',bad.length?`못 넣은 사진 ${bad.length}장 — ${bad.slice(0,3).join(', ')}`:''].filter(Boolean).join(' · '),true);
    picks.forEach(p=>p.st=p.st==='no'?'no':'');picksHTML();
  }
  async function saveEdit(){
    if(!token())return;const v=val(),id=editing;lock(true);dlg.querySelector('.al-prog').hidden=true;say('저장하는 중…');
    try{await commit('DRONE MASTER 사진첩: 정보 고침',L=>L.map(x=>x.id===id?{...x,...v}:x));lock(false);dlg.close();paint();if(flat().some(x=>x.id===id))show(id);else shut()}
    catch(e){lock(false);dlg.querySelector('.al-prog').hidden=true;say(e.message||String(e),true)}
  }
  document.addEventListener('click',async e=>{const b=e.target.closest('[data-al]');if(!b)return;const a=b.dataset.al,x=items.find(i=>i.id===cur);
    if(a==='add')form();else if(a==='reload'){state='idle';paint()}
    else if(a==='kind'){kind=b.dataset.v;paint()}else if(a==='course'){course=b.dataset.v;paint()}else if(a==='clear'){kind=course='';paint()}
    else if(a==='open')show(b.dataset.id);else if(a==='prev')go(-1);else if(a==='next')go(1);else if(a==='close')shut();
    else if(a==='cancel'){if(!busy)dlg.close()}else if(a==='unpick'){if(!busy){const[p]=picks.splice(+b.dataset.i,1);if(p)URL.revokeObjectURL(p.u);picksHTML()}}
    else if(a==='edit'&&x)form(x);
    else if(a==='down'&&x){try{const l=document.createElement('a');l.href=await src(x.id);l.download=[x.d,cName(x),x.t||x.k].filter(Boolean).join(' ').replace(/[\\/:*?"<>|]/g,' ')+'.jpg';document.body.appendChild(l);l.click();l.remove()}catch(er){note(er.message||String(er))}}
    else if((a==='star'||a==='del')&&x){
      if(!TSStore.repo().token)return note('이 기기는 GitHub 에 연결되어 있지 않습니다 — [고치기]에서 토큰을 먼저 넣어 주세요');
      if(a==='del'&&!armed(b,'한 번 더 누르면 지움'))return;
      const L=flat(),i=L.findIndex(y=>y.id===x.id),nx=(L[i+1]||L[i-1]||{}).id;box.querySelectorAll('.al-info button').forEach(y=>y.disabled=y.dataset.al!=='close');note(a==='del'?'지우는 중…':'저장하는 중…');
      try{if(a==='del'){await commit('DRONE MASTER 사진첩: 사진 지움',M=>M.filter(y=>y.id!==x.id),[],[x.id+'.bin',x.id+'-t.bin']);paint();nav();if(box.open&&cur===x.id)nx?show(nx):shut()}
        else{const on=!x.star;await commit('DRONE MASTER 사진첩: 대표 사진',M=>M.map(y=>{const z={...y};delete z.star;if(on&&y.id===x.id)z.star=1;return z}));paint();if(box.open&&cur===x.id)show(x.id)}}
      catch(er){if(box.open&&cur===x.id){show(x.id);note(er.message||String(er))}}}
  });
  /* 사진첩 화면이나 넣기 창에 끌어다 놓기 */
  const files=e=>EDIT&&route==='album'&&!busy&&!editing&&!(box&&box.open)&&e.dataTransfer&&[...(e.dataTransfer.types||[])].includes('Files');let dt=0;
  addEventListener('dragover',e=>{if(route!=='album'||!e.dataTransfer||![...e.dataTransfer.types].includes('Files'))return;e.preventDefault();if(!files(e))return;e.dataTransfer.dropEffect='copy';document.body.classList.add('al-drag');clearTimeout(dt);dt=setTimeout(()=>document.body.classList.remove('al-drag'),180)});
  addEventListener('drop',e=>{if(route!=='album'||!e.dataTransfer||!e.dataTransfer.files.length)return;e.preventDefault();document.body.classList.remove('al-drag');if(!files(e)||state!=='ok')return;const f=[...e.dataTransfer.files];dlg&&dlg.open?addPicks(f):form(null,f)});
  return{view,mount,count:()=>state==='ok'?items.length:0,pick:c=>{course=c;kind=''}};
})();
