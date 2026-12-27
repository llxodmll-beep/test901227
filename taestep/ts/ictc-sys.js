/* ICTC BOARD 「훈련 시스템」 — 가상재난환경 지휘훈련 시스템 유지보수 안내.
   설명 글 · 배치 · 장비함 칸 · 원본 도면은 이 파일에 없다(공개 저장소). 가져오기 파일(kind: ictc-sys)을 화면에 넣으면
   설명은 ictc/data.json 의 secret 안에, 원본 PDF 는 관리자 열쇠로 암호화해 ictc/sys/<이름>.bin 으로 올린다.
   ictc.html 의 $ · esc · toast · setSave · S · ensureKey 를 쓴다. */
'use strict';
const ICTCSys=(()=>{
  const DIR='ictc/sys/',SUBS=[['map','한눈에'],['fix','고장 났을 때'],['rack','장비함'],['dev','장비 사전'],['log','유지보수 기록'],['pdf','원본 도면']];
  const E=(m,o)=>Object.assign(new Error(m),o||{}),nap=t=>new Promise(r=>setTimeout(r,t));
  let sub='map',room='',rack='',unit=-1,fixOpen=0,q='',grp='',bs='A',bn=1,docs={},V=null,edit=-1;
  const X=()=>S.sys,dv=id=>X().dev.find(d=>d.id===id)||{n:id,easy:'',q:''};
  const refOf=r=>{const m=/^([a-z]+)(\d+)$/.exec(r||''),f=m&&X().files.find(f=>f.id===m[1]);return f&&f.pages[m[2]-1]!=null?{f,p:+m[2]}:null};
  const refBtn=(r,t)=>{const o=refOf(r);return o?`<button class="btn sm" data-sys="ref" data-v="${esc(r)}">${t||'원본 도면 보기'} <span class="mut">${esc(o.f.t)} ${o.p}쪽</span></button>`:''};
  const devBtn=id=>{const d=dv(id);return `<button class="sy-d" data-sys="dev" data-v="${esc(id)}"><b>${esc(d.n)}</b><small>${esc(d.easy)}</small></button>`};

  /* ── 화면 ── */
  function view(){const x=X();
    if(!x)return `<section class="card empty"><h3>훈련 시스템 안내가 아직 없습니다</h3><p>가상재난환경 지휘훈련 시스템의 안내 파일(ictc-sys.json)을 넣으면 배치 · 장비 · 고장 점검 순서와 원본 도면을 여기에서 볼 수 있습니다.</p><button class="btn primary" data-act="pick">안내 파일 고르기</button><p class="note" style="margin-top:14px">[저장]을 누르면 설명과 원본 도면을 관리자 열쇠로 암호화해 올립니다.</p></section>`;
    return `<div class="sy"><div class="sy-top"><h2>${esc(x.title)} 유지보수</h2><span class="mut">기준: ${esc(x.asof)}</span></div>
      <div class="sy-sub" role="group" aria-label="훈련 시스템 화면">${SUBS.map(([k,l])=>`<button data-sys="sub" data-v="${k}" aria-pressed="${k===sub}">${l}</button>`).join('')}</div>
      ${({map:vMap,fix:vFix,rack:vRack,dev:vDev,log:vLog,pdf:vPdf})[sub]()}</div>`}

  function vMap(){const x=X(),r=x.rooms.find(a=>a.id===room)||x.rooms[0];
    const box=a=>`<g class="rm${a.id===r.id?' on':''}${a.rack?' rk':''}" data-sys="room" data-v="${a.id}" role="button" tabindex="0" aria-label="${a.no}. ${esc(a.n)}"><rect x="${a.x}" y="${a.y}" width="${a.w}" height="${a.h}" rx="6"/><circle cx="${a.x+a.w/2}" cy="${a.y+a.h/2}" r="25"/><text x="${a.x+a.w/2}" y="${a.y+a.h/2}">${a.no}</text></g>`;
    return `<section class="card"><p class="sy-lead">${esc(x.lead)}</p><div class="kpis sy-k">${x.kpi.map(([l,v,u,s])=>`<div class="kpi"><div class="l">${esc(l)}</div><div class="v num">${esc(v)}<small>${esc(u)}</small></div><div class="s">${esc(s)}</div></div>`).join('')}</div></section>
    <div class="grid" style="margin-top:14px"><section class="card c7"><h2>2층 배치 <small>번호를 누르면 설명이 나옵니다</small></h2>
      <svg class="sy-map" viewBox="${x.view.join(' ')}" role="group" aria-label="2층 배치">${x.walls.map(w=>`<rect class="wl" x="${w[0]}" y="${w[1]}" width="${w[2]}" height="${w[3]}"/>`).join('')}${x.deco.map(d=>`<g class="dc"><rect x="${d.x}" y="${d.y}" width="${d.w}" height="${d.h}"/><text x="${d.x+d.w/2}" y="${d.y+d.h/2}">${esc(d.n)}</text></g>`).join('')}${x.rooms.map(box).join('')}</svg>
      <div class="sy-rl">${x.rooms.map(a=>`<button data-sys="room" data-v="${a.id}" aria-pressed="${a.id===r.id}"><b>${a.no}</b>${esc(a.n)}</button>`).join('')}</div><p class="note">평면도를 보고 단순하게 다시 그린 그림입니다. 정확한 치수는 원본 도면을 보세요.</p></section>
    <section class="card c5" id="syRoom" aria-live="polite"><h2>${r.no}. ${esc(r.n)}</h2><p class="sy-p">${esc(r.what)}</p><p class="sy-p sy-hi">${esc(r.link)}</p><h3 class="sy-h">여기 있는 장비</h3><div class="sy-ds">${r.has.map(devBtn).join('')}</div><div class="sy-act">${r.rack?`<button class="btn sm primary" data-sys="rack" data-v="${r.rack}">장비함 속 보기</button>`:''}${refBtn(r.ref)}</div></section>
    <section class="card c12"><h2>화면이 만들어져서 보이기까지</h2><ol class="sy-flow">${x.flow.map(f=>`<li><b><i>${f.n}</i>${esc(f.t)}</b>${f.s?`<p>${esc(f.s)}</p>`:''}${f.to?`<div class="sy-to">${f.to.map(t=>`<button data-sys="dev" data-v="${t.d}"><b>${esc(t.t)}</b><small>${esc(t.s)}</small></button>`).join('')}</div>`:`<button class="sy-ln" data-sys="dev" data-v="${f.d}">${esc(dv(f.d).n)}란?</button>`}</li>`).join('')}</ol><p class="note">${esc(x.back)}</p></section></div>`}

  const pcRack=()=>{for(const r of X().racks)for(const u of r.u)if(u.l===`${bs}_PC ${bn}번`)return{r,u};return null};
  function vFix(){const x=X(),o=pcRack();
    return `<div class="grid"><section class="card c7"><h2>증상을 고르세요 <small>위에서부터 차례로 확인</small></h2><div class="sy-fx">${x.fix.map((f,i)=>`<div class="fx${i===fixOpen?' on':''}"><button class="fh" data-sys="fix" data-v="${i}" aria-expanded="${i===fixOpen}">${esc(f.t)}</button>${i===fixOpen?`<div class="fb"><ol>${f.s.map(s=>`<li>${esc(s)}</li>`).join('')}</ol><div class="sy-ds">${f.d.map(devBtn).join('')}</div><div class="sy-act">${refBtn(f.ref,'연결 도면')}<button class="btn sm" data-sys="tolog" data-v="${i}">기록 남기기</button></div></div>`:''}</div>`).join('')}</div></section>
    <div class="c5 sy-col"><section class="card"><h2>이 부스의 본체는 어디에?</h2><div class="filters"><select id="syBs" aria-label="훈련실">${['A','B'].map(s=>`<option value="${s}"${s===bs?' selected':''}>${s}훈련실</option>`).join('')}</select><select id="syBn" aria-label="부스 번호">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<option value="${n}"${n===bn?' selected':''}>${n===10?'지휘관실':n+'번 부스'}</option>`).join('')}</select></div>${o?`<p class="sy-ans"><b>${esc(o.r.n)}</b> 아래에서 ${o.u.a}~${o.u.b}번째 칸<br><span class="mut">${esc(o.u.l)} · ${esc(o.u.s)}</span></p><button class="btn sm" data-sys="rack" data-v="${o.r.id}" data-u="${o.r.u.indexOf(o.u)}">장비함에서 위치 보기</button>`:''}</section>
    <section class="card"><h2>먼저 알아 둘 것</h2><ul class="sy-ul">${x.caution.map(c=>`<li>${esc(c)}</li>`).join('')}</ul></section></div></div>`}

  function vRack(){const x=X(),r=x.racks.find(a=>a.id===rack)||x.racks[0],u=r.u[unit];
    return `<div class="sy-rl sy-rk">${x.racks.map(a=>`<button data-sys="rack" data-v="${a.id}" aria-pressed="${a.id===r.id}">${esc(a.n)}<small>${esc(a.s)}</small></button>`).join('')}</div>
    <div class="grid"><section class="card c7"><h2>${esc(r.n)} <small>앞에서 본 모습 · 숫자는 아래에서 센 칸(전체 45칸)</small></h2><div class="sy-rack">${r.u.map((v,i)=>[v,i]).sort((a,b)=>b[0].a-a[0].a).map(([v,i],k,L)=>{const up=k?L[k-1][0].a:46,gap=up-v.b-1;return `${gap>0?`<div class="gap" style="height:${Math.min(gap,6)*5}px"></div>`:''}<button class="u" style="min-height:${Math.max(40,(v.b-v.a+1)*13)}px" data-sys="unit" data-v="${i}" aria-pressed="${i===unit}"><span class="no">${v.a===v.b?v.a:v.a+'~'+v.b}</span><span><b>${esc(v.l)}</b>${v.s?`<small>${esc(v.s)}</small>`:''}</span></button>`}).join('')}</div></section>
    <section class="card c5" id="syUnit" aria-live="polite">${u?(d=>`<h2>${esc(u.l)}</h2><p class="sy-p sy-hi">${esc(d.easy)}</p><p class="sy-p">${esc(d.does)}</p><h3 class="sy-h">고장 나면</h3><p class="sy-p">${esc(d.bad)}</p><p class="sy-p mut">모델 ${esc(d.model)} · 도면 기준 전체 ${esc(d.q)}</p>`)(dv(u.d)):'<h2>칸을 눌러 보세요</h2><p class="sy-p mut">무슨 장비인지, 고장 나면 어떻게 되는지 나옵니다.</p>'}<div class="sy-act">${refBtn(r.ref)}</div></section></div>`}

  function vDev(){const x=X(),gs=[...new Set(x.dev.map(d=>d.g))],k=q.trim().toLowerCase(),L=x.dev.filter(d=>(!grp||d.g===grp)&&(!k||[d.n,d.easy,d.does,d.model,d.where].join(' ').toLowerCase().includes(k)));
    return `<div class="filters"><input type="search" id="syQ" value="${esc(q)}" placeholder="이름 · 모델 · 위치로 찾기" aria-label="장비 찾기"><div class="chips">${['',...gs].map(g=>`<button class="chip" data-sys="grp" data-v="${esc(g)}" aria-pressed="${g===grp}">${esc(g||'전체')}</button>`).join('')}</div></div>
    <div class="sy-dl">${L.map(d=>`<section class="card" id="syD-${d.id}"><h2>${esc(d.n)} <small>${esc(d.g)} · ${esc(d.q)}</small></h2><p class="sy-p sy-hi">${esc(d.easy)}</p><p class="sy-p">${esc(d.does)}</p><dl><dt>어디에</dt><dd>${esc(d.where)}</dd><dt>고장 나면</dt><dd>${esc(d.bad)}</dd><dt>모델</dt><dd>${esc(d.model)}</dd></dl>${refBtn(d.ref)}</section>`).join('')||'<p class="mut">찾는 장비가 없습니다.</p>'}</div>
    <section class="card" style="margin-top:14px"><h2>계통도의 선 색 <small>도면을 읽을 때</small></h2><div class="sy-cb">${x.cable.map(c=>`<span><i style="background:${esc(c[1])}"></i><b>${esc(c[0])}</b> ${esc(c[2])}</span>`).join('')}</div></section>`}

  const CF=[['co','업체 이름'],['tel','연락처'],['term','유지보수 계약 기간'],['war','보증 기간'],['memo','메모']],ST=['확인 중','업체 연락함','조치 완료'];
  const today=()=>{const d=new Date();return new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
  function vLog(){const x=X(),c=x.contact||{},L=(x.log||[]).map((l,i)=>[l,i]).sort((a,b)=>(b[0].d||'').localeCompare(a[0].d||'')||b[1]-a[1]),e=(x.log||[])[edit]||x.draft||{};
    return `<div class="grid"><section class="card c5"><h2>${edit>=0?'기록 고치기':'점검 · 고장 기록 남기기'}</h2><form id="syF" class="sy-form"><label>날짜<input type="date" name="d" value="${esc(e.d||today())}" required></label><label>상태<select name="st">${ST.map(s=>`<option${s===e.st?' selected':''}>${s}</option>`).join('')}</select></label><label class="w">어디<input name="w" value="${esc(e.w||'')}" placeholder="예: A훈련실 3번 부스" required></label><label class="w">증상 · 한 일<textarea name="t" rows="3" required>${esc(e.t||'')}</textarea></label><div class="sy-act w"><button class="btn primary">${edit>=0?'고치기':'기록 추가'}</button>${edit>=0?'<button type="button" class="btn" data-sys="noedit">취소</button>':''}</div></form><p class="note">기록한 뒤 위의 [저장]을 눌러야 다른 기기에서도 보입니다.</p></section>
    <section class="card c7"><h2>지난 기록 <small>${L.length}건 · 조치 전 ${L.filter(([l])=>l.st!==ST[2]).length}건</small></h2>${L.length?`<div class="sy-lg">${L.map(([l,i])=>`<article><div><b>${esc(l.d)}</b> <span class="tag ${l.st===ST[2]?'':'no'}">${esc(l.st)}</span></div><p><b>${esc(l.w)}</b> ${esc(l.t)}</p><div class="sy-act"><button class="btn sm" data-sys="ledit" data-v="${i}">고치기</button><button class="btn sm" data-sys="ldel" data-v="${i}">지우기</button></div></article>`).join('')}</div>`:'<p class="mut">아직 기록이 없습니다.</p>'}</section>
    <section class="card c12"><h2>유지보수 업체 · 계약 <small>도면에 없는 내용이라 직접 적습니다</small></h2><div class="sy-form sy-ct">${CF.map(([k,l])=>`<label${k==='memo'?' class="w"':''}>${l}<input data-ct="${k}" value="${esc(c[k]||'')}" placeholder="확인 필요"></label>`).join('')}</div></section></div>`}

  function vPdf(){const x=X();
    return `<div class="sy-pl">${x.files.map(f=>`<section class="card"><h2>${esc(f.t)} <small>${f.pages.length}쪽 · ${(f.size/1048576).toFixed(1)}MB</small></h2><p class="desc">${esc(f.name)}</p><ol>${f.pages.map((p,i)=>`<li><button data-sys="ref" data-v="${f.id}${i+1}"><span class="num">${i+1}쪽</span>${esc(p)}</button></li>`).join('')}</ol><button class="btn sm" data-sys="down" data-v="${f.id}">원본 PDF 내려받기</button></section>`).join('')}</div>
    <section class="card" style="margin-top:14px"><h2>도면끼리 서로 다른 곳 <small>실물 확인 필요</small></h2><ul class="sy-ul">${x.diff.map(d=>`<li><b>${esc(d.t)}</b> — ${esc(d.s)}<span class="sy-act">${d.ref.map(r=>refBtn(r,'')).join('')}</span></li>`).join('')}</ul></section>
    <p class="note"><button class="btn sm" data-sys="del">훈련 시스템 안내 빼기</button></p>`}

  /* ── 원본 파일 읽기 · 올리기 ── */
  const mem={};
  async function gh(path,{method='GET',body,raw,soft}={},n=0){const c=TSStore.repo();let r;
    try{r=await fetch(`https://api.github.com/repos/${c.owner}/${c.repo}${path}`,{method,cache:'no-store',headers:Object.assign({Accept:raw?'application/vnd.github.raw+json':'application/vnd.github+json'},c.token?{Authorization:'Bearer '+c.token}:{}),body:body&&JSON.stringify(body)})}
    catch{if(n<2){await nap(1500*(n+1));return gh(path,{method,body,raw,soft},n+1)}throw E('인터넷 연결을 확인해 주세요')}
    if(r.status===404&&soft)return null;
    if(r.status>=500&&n<2){await nap(2000*(n+1));return gh(path,{method,body,raw,soft},n+1)}
    if(!r.ok)throw E(r.status===401?'GitHub 토큰이 만료되었거나 틀렸습니다':r.status===403?'GitHub 토큰에 저장 권한이 없거나 요청이 너무 많습니다':'GitHub 요청이 실패했습니다('+r.status+')',{status:r.status,code:r.status===401?'notoken':'net'});
    return raw?r:r.json()}
  const b64=u8=>new Promise((ok,no)=>{const f=new FileReader();f.onload=()=>ok(String(f.result).split(',')[1]);f.onerror=()=>no(E('파일을 읽지 못했습니다'));f.readAsDataURL(new Blob([u8]))});
  async function bytes(f){if(mem[f.key])return mem[f.key];let b=null;
    try{const r=await fetch(DIR+f.key+'.bin');if(r.ok)b=await r.arrayBuffer()}catch{}
    if(!b){const r=await gh(`/contents/taestep/${DIR}${f.key}.bin?ref=${encodeURIComponent(TSStore.repo().branch)}`,{raw:true,soft:true});if(r)b=await r.arrayBuffer()}
    if(!b)throw E('원본 파일을 찾지 못했습니다 — 방금 저장했다면 2~3분 뒤 다시 열어 주세요');
    return mem[f.key]=await TSAccess.decryptBytes(b)}
  /* [저장] 때 data.json 보다 먼저 부른다: 새 원본만 커밋 하나로 올린다 */
  async function upload(){const x=X(),L=x?x.files.filter(f=>f.up):[];if(!L.length)return;const tree=[];
    for(const[i,f]of L.entries()){setSave(`원본 도면 올리는 중 ${i+1}/${L.length}…`);const u=mem[f.key];if(!u)throw E('원본 도면이 이 화면에 없습니다 — 안내 파일을 다시 넣어 주세요');
      tree.push({path:`taestep/${DIR}${f.key}.bin`,mode:'100644',type:'blob',sha:(await gh('/git/blobs',{method:'POST',body:{content:await b64(await TSAccess.encryptBytes(u)),encoding:'base64'}})).sha})}
    const br=encodeURIComponent(TSStore.repo().branch);
    for(let n=0;;n++){const head=(await gh(`/git/ref/heads/${br}?t=${Date.now()}`)).object.sha,t0=(await gh('/git/commits/'+head)).tree.sha,t=await gh('/git/trees',{method:'POST',body:{base_tree:t0,tree}}),c=await gh('/git/commits',{method:'POST',body:{message:'ICTC BOARD 훈련 시스템 원본 저장(암호화)',tree:t.sha,parents:[head]}});
      try{await gh('/git/refs/heads/'+br,{method:'PATCH',body:{sha:c.sha,force:false}});break}catch(e){if(n<3&&(e.status===422||e.status===409)){await nap(1200*(n+1));continue}throw e}}
    for(const f of L)delete f.up}

  /* 안내 파일 넣기. 기록과 업체 정보는 그대로 두고 설명과 원본만 바꾼다 */
  async function take(o){if(!o||o.kind!=='ictc-sys'||!o.sys||!Array.isArray(o.files))throw E('훈련 시스템 안내 파일이 아닙니다');
    const old=X(),files=[];
    for(const f of o.files){const u=Uint8Array.from(atob(f.b64),c=>c.charCodeAt(0)),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',u))].map(b=>b.toString(16).padStart(2,'0')).join(''),was=old&&old.files.find(x=>x.h===h),key=was?was.key:'s'+[...crypto.getRandomValues(new Uint8Array(8))].map(b=>b.toString(16).padStart(2,'0')).join('');
      mem[key]=u;const n={id:f.id,t:f.t,name:f.name,size:f.size,pages:f.pages,h,key};if(!was||was.up)n.up=1;files.push(n)}
    S.sys={...o.sys,files,log:old&&old.log||[],contact:old&&old.contact||{}};docs={};sub='map'}

  /* ── 원본 보기 ── */
  let lib=null;const PB=new URL('ts/vendor/pdfjs/',location.href).href;
  async function doc(f){if(docs[f.key])return docs[f.key];if(!lib){lib=await import(PB+'pdf.min.mjs');lib.GlobalWorkerOptions.workerSrc=PB+'pdf.worker.min.mjs'}
    const u=await bytes(f);return docs[f.key]=await lib.getDocument({data:u.slice(),cMapUrl:PB+'cmaps/',cMapPacked:true,standardFontDataUrl:PB+'standard_fonts/'}).promise}
  function open(ref){const o=refOf(ref);if(!o)return;let d=$('#syV');
    if(!d){d=document.createElement('dialog');d.id='syV';d.setAttribute('aria-label','원본 도면');document.body.append(d);
      d.addEventListener('close',()=>{if(V&&V.task)V.task.cancel();V=null;d.innerHTML=''});
      d.addEventListener('keydown',e=>{if(e.target.matches('select'))return;if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();turn(1)}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();turn(-1)}else if(e.key==='+'||e.key==='=')zoom(1.4);else if(e.key==='-')zoom(1/1.4)});
      d.addEventListener('change',e=>{if(e.target.id==='syPg'){V.p=+e.target.value;V.z=1;paint()}});
      let g=null;d.addEventListener('pointerdown',e=>{const w=e.target.closest('.vw');if(w&&e.pointerType==='mouse'){g={w,x:e.clientX,y:e.clientY,l:w.scrollLeft,t:w.scrollTop};e.preventDefault()}});
      addEventListener('pointermove',e=>{if(g){g.w.scrollLeft=g.l-(e.clientX-g.x);g.w.scrollTop=g.t-(e.clientY-g.y)}});addEventListener('pointerup',()=>g=null);
      let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>V&&paint(),200)})}
    V={f:o.f,p:o.p,z:1,n:0};d.innerHTML=`<div class="vh"><b>${esc(o.f.t)}</b><select id="syPg" aria-label="쪽 고르기">${o.f.pages.map((t,i)=>`<option value="${i+1}">${i+1}쪽 · ${esc(t)}</option>`).join('')}</select><button class="btn sm" data-sys="vx">닫기</button></div><div class="vw"><p class="msg" role="status"></p><canvas></canvas></div><div class="vf"><button class="btn sm" data-sys="vp">이전</button><span id="syNo" class="num"></span><button class="btn sm" data-sys="vn">다음</button><i></i><button class="btn sm" data-sys="vm" aria-label="작게">－</button><button class="btn sm" data-sys="vz" aria-label="크게">＋</button><button class="btn sm" data-sys="v0">화면에 맞춤</button></div>`;
    if(!d.open)d.showModal();paint()}
  const turn=n=>{const p=V.p+n;if(p<1||p>V.f.pages.length)return;V.p=p;V.z=1;paint()};
  const zoom=k=>{const w=$('#syV .vw'),cx=(w.scrollLeft+w.clientWidth/2)/w.scrollWidth,cy=(w.scrollTop+w.clientHeight/2)/w.scrollHeight;V.z=Math.min(8,Math.max(1,V.z*k));paint([cx,cy])};
  async function paint(at){const v=V,n=++v.n,d=$('#syV'),w=d.querySelector('.vw'),msg=d.querySelector('.msg'),old=w.querySelector('canvas');
    $('#syPg').value=v.p;$('#syNo').textContent=v.p+' / '+v.f.pages.length;d.querySelector('[data-sys=vp]').disabled=v.p<2;d.querySelector('[data-sys=vn]').disabled=v.p>=v.f.pages.length;
    if(v.task)v.task.cancel();const tm=setTimeout(()=>{if(V===v&&n===v.n)msg.textContent='원본을 여는 중…'},250);
    try{const pg=await(await doc(v.f)).getPage(v.p);if(V!==v||n!==v.n)return;
      const b=pg.getViewport({scale:1}),fit=Math.min((w.clientWidth-2)/b.width,(w.clientHeight-2)/b.height),k=fit*v.z,dpr=Math.min(window.devicePixelRatio||1,Math.sqrt(16e6/(b.width*b.height*k*k))),vp=pg.getViewport({scale:k*dpr}),c=document.createElement('canvas');
      c.width=Math.floor(vp.width);c.height=Math.floor(vp.height);c.style.width=b.width*k+'px';c.style.height=b.height*k+'px';
      v.task=pg.render({canvasContext:c.getContext('2d'),viewport:vp,background:'#fff'});await v.task.promise;if(V!==v||n!==v.n)return;
      msg.textContent='';old.replaceWith(c);w.scrollLeft=at?at[0]*w.scrollWidth-w.clientWidth/2:0;w.scrollTop=at?at[1]*w.scrollHeight-w.clientHeight/2:0}
    catch(e){if(V===v&&n===v.n&&!(e&&e.name==='RenderingCancelledException'))msg.textContent=e&&e.message||'원본을 열지 못했습니다'}finally{clearTimeout(tm)}}

  /* ── 누르기 ── */
  const touch=()=>{dirty=true;$('#saveBtn').disabled=false;setSave('저장하지 않은 변경이 있습니다',true)};
  const show=(id,only)=>{const e=document.getElementById(id);if(!e)return;const r=e.getBoundingClientRect();if(!only||r.top>innerHeight*.75)e.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
  const top0=()=>{if(scrollY>160)scrollTo(0,0)};
  async function act(a,v,t){const x=X();
    switch(a){
      case 'sub':sub=v;edit=-1;render();top0();break;
      case 'room':room=v;render();show('syRoom',1);break;
      case 'rack':sub='rack';rack=v;unit=t.dataset.u?+t.dataset.u:-1;render();top0();break;
      case 'unit':rack=rack||x.racks[0].id;unit=+v;render();show('syUnit',1);break;
      case 'fix':fixOpen=fixOpen===+v?-1:+v;render();break;
      case 'dev':sub='dev';q='';grp='';render();show('syD-'+v);{const e=document.getElementById('syD-'+v);if(e)e.classList.add('hit')}break;
      case 'grp':grp=v;render();break;
      case 'ref':open(v);break;
      case 'tolog':x.draft={t:x.fix[+v].t};sub='log';edit=-1;render();delete x.draft;top0();$('#syF [name=w]').focus();break;
      case 'ledit':edit=+v;render();$('#syF').scrollIntoView({block:'center'});break;
      case 'noedit':edit=-1;render();break;
      case 'ldel':if(confirm('이 기록을 지울까요?\n[저장]을 눌러야 저장된 내용에서도 지워집니다.')){x.log.splice(+v,1);edit=-1;touch();render()}break;
      case 'del':if(confirm('훈련 시스템 안내와 유지보수 기록을 모두 뺄까요?\n[저장]을 눌러야 저장된 내용에서도 빠집니다. 이미 올린 원본 파일은 암호화된 채 저장소에 남습니다.')){S.sys=null;touch();render()}break;
      case 'down':{const f=x.files.find(f=>f.id===v);t.disabled=true;try{const u=await bytes(f),l=document.createElement('a');l.href=URL.createObjectURL(new Blob([u],{type:'application/pdf'}));l.download=f.name;l.click();setTimeout(()=>URL.revokeObjectURL(l.href),3e4)}catch(e){toast(e.message)}t.disabled=false}break;
      case 'vx':$('#syV').close();break;case 'vp':turn(-1);break;case 'vn':turn(1);break;case 'vz':zoom(1.6);break;case 'vm':zoom(1/1.6);break;case 'v0':V.z=1;paint();break;
    }}
  document.addEventListener('click',e=>{const t=e.target.closest('[data-sys]');if(t)act(t.dataset.sys,t.dataset.v,t)});
  document.addEventListener('keydown',e=>{const t=e.target.closest&&e.target.closest('g[data-sys]');if(t&&(e.key==='Enter'||e.key===' ')){e.preventDefault();const v=t.dataset.v;act('room',v,t);const g=document.querySelector(`g[data-v="${v}"]`);if(g)g.focus()}});
  document.addEventListener('submit',e=>{if(e.target.id!=='syF')return;e.preventDefault();const o=Object.fromEntries(new FormData(e.target)),x=X();x.log=x.log||[];if(edit>=0)x.log[edit]=o;else x.log.push(o);edit=-1;touch();render()});
  document.addEventListener('input',e=>{const t=e.target;if(t.dataset.ct){(X().contact=X().contact||{})[t.dataset.ct]=t.value;touch()}
    else if(t.id==='syQ'&&!e.isComposing){q=t.value;const p=t.selectionStart;render();const n=$('#syQ');n.focus();n.setSelectionRange(p,p)}});
  document.addEventListener('compositionend',e=>{if(e.target.id==='syQ')e.target.dispatchEvent(new Event('input',{bubbles:true}))});
  document.addEventListener('change',e=>{if(e.target.id==='syBs'||e.target.id==='syBn'){const id=e.target.id;if(id==='syBs')bs=e.target.value;else bn=+e.target.value;render();$('#'+id).focus()}});
  return{view,take,upload};
})();
