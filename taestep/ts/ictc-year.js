/* ICTC BOARD 연간 일정 그래프(2026-12-27 사용자 요청 "나열하지 말고 그래프 · 모션으로").
   가로 = 1년(주), 계단 = 기수(옅은 칸 이론 → 꽉 찬 칸 실습), 곡선 = 같은 대상의 다음 인증평가로 이어지는 길, 위 기둥 = 그 주에 교육받는 인원.
   세로선(지금 보는 주)을 끌거나 [1년 재생]으로 훑으면 위 칸의 내용이 함께 바뀐다. 숫자는 모두 S.plan 에서 센다. */
const ICTCYear=(()=>{
  let cur=-1,sel=-1,shown=false,timer=0,M=null,box=null;
  const DAY=864e5,T=d=>Date.parse(d+'T00:00:00Z'),iso=t=>new Date(t).toISOString().slice(0,10),num=n=>parseInt(n,10)||0,Q=s=>box.querySelector(s);
  const still=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
  const short=x=>x.kind==='exam'?`인증평가 제${x.no}회`:x.kind==='special'?`드론활용 지휘 전술 제${x.no}기`:`${x.course.replace(/\s*양성반$/,'')}(${x.target}) 제${x.no}기`;
  function weeksOf(pl){if(pl.weeks&&pl.weeks.length)return pl.weeks;let t=Date.UTC(pl.year,0,1);t-=((new Date(t).getUTCDay()+6)%7)*DAY;const o=[];for(let w=1;t<Date.UTC(pl.year+1,0,1);w++,t+=7*DAY)o.push({w,s:iso(t),e:iso(t+6*DAY),t:[],k:''});return o}
  function model(pl){const W=weeksOf(pl),d0=T(W[0].s),tot=W.length*7,pos=t=>(t-d0)/DAY/tot*100;
    const I=pl.items.map((x,i)=>({...x,i,a:T(x.s),b:T(x.e)+DAY})).filter(x=>x.b>d0&&x.a<d0+tot*DAY);
    for(const x of I){x.l=pos(x.a);x.r=pos(x.b);if(x.kind==='exam')continue;x.seg=[];
      if(x.kind==='edu')for(const w of W)for(const t of w.t){const m=t.match(/제\s*(\d+)\s*기.*\((.)\)\s*-\s*(이론|실습)/);if(m&&+m[1]===x.no&&m[2]===x.target&&T(w.s)<x.b&&T(w.e)>=x.a)x.seg.push({n:m[3],a:Math.max(T(w.s),x.a),b:Math.min(T(w.e)+DAY,x.b)})}
      if(!x.seg.length)x.seg=[{n:x.kind==='edu'?'교육':'과정',a:x.a,b:x.b}];
      const q=x.kind==='edu'&&I.filter(e=>e.kind==='exam'&&e.target===x.target&&T(e.s)>=x.b).sort((p,c)=>T(p.s)-T(c.s))[0];x.next=q?q.i:-1}
    const G=[];for(const x of I){const k=x.kind==='special'?'드론 특성화':x.target||'그 밖';let g=G.find(g=>g.k===k);if(!g)G.push(g={k,c:[],x:[],n:0});(x.kind==='exam'?g.x:g.c).push(x)}
    for(const g of G){let p=null;g.lanes=0;for(const x of g.c.sort((a,b)=>a.a-b.a)){x.lane=p&&x.a-p.b<14*DAY?p.lane+1:0; /* 두 주 안에 이어지면 한 칸 아래로 — 휴대폰에서 번호가 앞 막대를 덮지 않는다 */ g.lanes=Math.max(g.lanes,x.lane+1);p=x;g.n+=num(x.n)}g.name=g.k.length>1?g.k:`${(g.c[0]||{course:''}).course.replace(/\s*양성반$/,'')||'평가'} (${g.k})`}
    G.sort((a,b)=>(a.k.length>1)-(b.k.length>1)||(a.c[0]||a.x[0]).a-(b.c[0]||b.x[0]).a);
    const edu=I.filter(x=>x.kind!=='exam');W.forEach((w,i)=>{});const ww=W.map(w=>{const a=T(w.s),b=T(w.e)+DAY,on=I.filter(x=>x.a<b&&x.b>a);return {...w,a,b,on,n:on.filter(x=>x.kind!=='exam').reduce((p,x)=>p+num(x.n),0),done:edu.filter(x=>x.b<=b).reduce((p,x)=>p+num(x.n),0)}});
    return {W:ww,I,G,pos,by:i=>I.find(x=>x.i===i),max:Math.max(1,...ww.map(w=>w.n)),all:edu.reduce((p,x)=>p+num(x.n),0),year:pl.year}}
  const nowWeek=()=>{const t=T(today()),i=M.W.findIndex(w=>w.a<=t&&t<w.b);return i};
  const LH=26;
  function group(g){const h=g.lanes*LH,H=h+(g.x.length?LH+10:0),ey=h+10;
    const bars=g.c.map(x=>x.seg.map((s,j)=>{const l=M.pos(s.a),w=M.pos(s.b)-l;return `<i class="yb ${x.kind} ${s.n==='이론'?'th':'pr'}${j===x.seg.length-1?' z':''}${x.seg.length===1?' solo':''}" data-y="${x.i}" style="left:${l.toFixed(3)}%;width:${w.toFixed(3)}%;top:${x.lane*LH}px;--d:${(l*14).toFixed(0)}ms">${j?'':`<b>${x.no}</b>`}</i>`}).join('')).join('');
    const ex=g.x.map(x=>`<i class="yb exam" data-y="${x.i}" style="left:${x.l.toFixed(3)}%;width:${(x.r-x.l).toFixed(3)}%;top:${ey}px;--d:${(x.l*14+250).toFixed(0)}ms"><b>${x.no}<u>회</u></b></i>`).join('');
    const path=g.c.filter(x=>x.next>=0).map(x=>{const e=M.by(x.next),y=x.lane*LH+10,z=ey+10,a=x.r,b=e.l,c=Math.max(.8,(b-a)*.6);return `<path data-y="${x.i}" data-e="${e.i}" d="M${a.toFixed(3)} ${y}C${(a+c).toFixed(3)} ${y} ${(b-c).toFixed(3)} ${z} ${b.toFixed(3)} ${z}"/>`}).join('');
    return `<div class="yg"><div class="yl"><b>${esc(g.name)}</b><small>${g.c.length}기수${g.n?` · ${g.n}명`:''}</small></div><div class="yr" style="height:${H}px">${path?`<svg viewBox="0 0 100 ${H}" preserveAspectRatio="none" aria-hidden="true">${path}</svg>`:''}${bars}${ex}</div></div>`}
  function view(pl){M=model(pl);clearInterval(timer);timer=0;if(cur<0||cur>=M.W.length)cur=Math.max(0,nowWeek());if(sel>=0&&!M.by(sel))sel=-1;setTimeout(bind);
    const mo=Array.from({length:12},(_,i)=>`<span style="left:${M.pos(Date.UTC(M.year,i,1)).toFixed(3)}%">${i+1}<i>월</i></span>`).join('');
    const band=M.W.map((w,i)=>w.k==='off'||w.k==='prep'?`<i class="${w.k}" style="left:${(i/M.W.length*100).toFixed(3)}%;width:${(100/M.W.length).toFixed(3)}%"></i>`:'').join('');
    const nw=nowWeek();
    return `<section class="card yc${shown||still()?'':' play'}" id="year"><div class="yh"><h2>${M.year}년 한눈에 <small>교육이 평가로 이어지는 흐름</small></h2><div class="yt2"><button class="btn sm" data-yr="play" aria-pressed="false">1년 재생</button><button class="btn sm" data-yr="now"${nw<0?' hidden':''}>이번 주</button></div></div>${pl.weeks&&pl.weeks.length?'':'<p class="note">휴일 · 준비 기간과 이론 · 실습 구분은 「센터 교육일정 2027 (가져오기)」 파일이나 운영계획 한글 파일을 자료에 넣으면 함께 나옵니다.</p>'}
      ${flow()}
      <div class="yo" id="yOut" aria-live="polite"></div>
      <div class="yw"><div class="yg yn"><div class="yl"><b>주별 교육 인원</b><small>가장 많은 주 ${M.max}명</small></div><div class="yr">${M.W.map((w,i)=>`<i style="left:${(i/M.W.length*100).toFixed(3)}%;width:${(100/M.W.length).toFixed(3)}%;--h:${(w.n/M.max*100).toFixed(1)}%;--d:${i*24}ms"${w.n===M.max?' class="mx"':''}></i>`).join('')}</div></div>
        <div class="yg ym"><div class="yl"></div><div class="yr">${mo}</div></div>
        ${M.G.map(group).join('')}
        <div class="yg yf"><div class="yl"><b>휴일 · 준비</b></div><div class="yr">${band}</div></div>
        <div class="yx"><div class="yl"></div><div class="yr" id="yRail" role="slider" tabindex="0" aria-label="보는 주" aria-valuemin="1" aria-valuemax="${M.W.length}">${nw>=0?`<span class="ynow" style="left:${((nw+.5)/M.W.length*100).toFixed(3)}%"></span>`:''}<span class="yp" id="yP"><em></em></span></div></div></div>
      <div class="yk"><span><i class="th"></i>이론</span><span><i class="pr"></i>실습</span><span><i class="sp"></i>특성화 과정</span><span><i class="ex"></i>인증평가</span><span>그래프를 끌면 그 주의 내용이 나오고, 막대를 누르면 이어지는 길이 나옵니다</span></div></section>`}
  /* 휴대전화(760px 이하): 가로 1년을 좁은 폭에 욱여넣지 않고 위 → 아래로 흐르게 한다. 겹치는 기수만 옆 칸으로 나뉜다 */
  function flow(){const W=M.W,nw=nowWeek(),R=[];let mon='',line=1;const show=W.map(w=>w.on.length>0||w.t.length>0);const at=W.map((w,i)=>{const m=iso(Math.max(w.a,Date.UTC(M.year,0,1))).slice(5,7);if(m!==mon){mon=m;R.push([line++,m])}return show[i]?line++:line});
    const span=x=>{const i=W.findIndex(w=>w.b>x.a);let j=i;while(j+1<W.length&&W[j+1].a<x.b)j++;return [i,j]};
    const L=M.I.slice().sort((a,b)=>a.a-b.a);let cl=[],end=0;const lay=()=>{const n=Math.max(0,...cl.map(x=>x.vl))+1;cl.forEach(x=>x.vn=n);cl=[]};
    for(const x of L){if(cl.length&&x.a>=end)lay();const used=cl.filter(c=>c.b>x.a).map(c=>c.vl);let v=0;while(used.includes(v))v++;x.vl=v;cl.push(x);end=Math.max(cl.length>1?end:0,x.b)}lay();
    const busy=new Set();const cards=L.map(x=>{const [i,j]=span(x);for(let k=i;k<=j;k++)busy.add(k);const w=12/x.vn,pos=`grid-row:${at[i]}/${at[j]+1};grid-column:${2+x.vl*w}/span ${w}`;
      if(x.kind==='exam')return `<button class="vc ex" data-yr="sel" data-v="${x.i}" style="${pos}"><span><b>인증평가 제${x.no}회${x.target?` (${esc(x.target)})`:''}</b><small>${md(x.s)} ~ ${md(x.e)}${x.n?` · ${esc(x.n)}명`:''}</small></span></button>`;
      const nm=x.kind==='special'?`드론활용 지휘 전술 ${x.no}기`:`${esc(x.course.replace(/\s*양성반$/,''))}(${esc(x.target)}) ${x.no}기`,two=x.seg.length>1;
      return `<button class="vc ${x.kind==='special'?'sp':'ed'}" data-yr="sel" data-v="${x.i}" style="${pos}">${x.seg.map((s,k)=>`<span class="${s.n==='이론'?'th':'pr'}">${k?'':`<b>${nm}</b>`}<small>${two?(x.vn>1?(k?`${s.n} · ${x.n}명`:s.n):`${s.n} ${md(iso(s.a))} ~ ${md(iso(s.b-DAY))}${k?` · ${x.n}명`:''}`):`${md(x.s)} ~ ${md(x.e)}${x.n?` · ${x.n}명`:''}`}</small></span>`).join('')}</button>`}).join('');
    const ax=W.map((w,i)=>!show[i]?'':`<span class="vw${i===nw?' now':''}${busy.has(i)?'':' q'}" data-w="${i}" style="grid-row:${at[i]}">${md(w.s)}</span>${busy.has(i)?'':`<span class="vq" style="grid-row:${at[i]}">${esc(w.t.join(' · '))}</span>`}`).join('');
    const mh=R.map(([r,m])=>`<b class="vm" id="yM${+m}" style="grid-row:${r}">${+m}월</b>`).join('');
    const mx=R.map(([,m])=>{const g=W.filter(w=>iso(Math.max(w.a,Date.UTC(M.year,0,1))).slice(5,7)===m);return {m:+m,n:Math.max(0,...g.map(w=>w.n)),ex:g.some(w=>w.on.some(x=>x.kind==='exam'))}});
    return `<div class="yv"><nav class="vn" aria-label="달로 가기">${mx.map(o=>`<button data-yr="mon" data-v="${o.m}" aria-label="${o.m}월로 가기"><i style="--h:${o.n/M.max}"></i><b>${o.m}</b><em${o.ex?' class="ex"':''}></em></button>`).join('')}</nav>
      <div class="vk"><span><i class="ba"></i>교육 인원</span><span><i class="ex"></i>인증평가 있는 달</span></div>
      <div class="vg">${mh}${ax}${cards}</div><div class="vs" id="yS" role="status" hidden></div></div>`}
  const pathOf=x=>{const e=x.kind!=='exam'&&x.next>=0?M.by(x.next):null;if(x.kind==='exam'){const f=M.I.filter(c=>c.next===x.i);return [`인증평가 제${x.no}회${x.target?` (${x.target})`:''}`,f.length?`앞서 끝나는 교육 ${f.map(c=>c.no+'기').join(' · ')} (${f.reduce((p,c)=>p+num(c.n),0)}명)`:'']}
    return [short(x),e?`${md(iso(x.b-DAY))} 마침 → ${Math.round((e.a-x.b)/DAY)}일 뒤 인증평가 제${e.no}회(${md(e.s)}) · 같은 대상의 다음 회차`:`${md(x.s)} ~ ${md(x.e)}`]};
  const phone=()=>matchMedia('(max-width:760px)').matches;
  const steps=a=>`<ol class="ys">${a.map(([h,d,s,c])=>`<li class="${c||''}"><b>${esc(h)}</b><span>${d}</span>${s?`<small>${esc(s)}</small>`:''}</li>`).join('')}</ol>`;
  function out(){const o=Q('#yOut'),w=M.W[cur],x=sel>=0?M.by(sel):null;
    if(x&&x.kind!=='exam'){const e=x.next>=0?M.by(x.next):null,L=x.seg.map(s=>[s.n,`${md(iso(s.a))} ~ ${md(iso(s.b-DAY))}`,x.n?`${x.n}명`:'',s.n==='이론'?'th':'pr']);if(e)L.push([`인증평가 제${e.no}회`,`${md(e.s)} ~ ${md(e.e)}`,`교육을 마치고 ${Math.round((e.a-x.b)/DAY)}일 뒤 · 같은 대상의 다음 회차`,'ex']);
      o.innerHTML=`<div class="yw1"><b>${esc(short(x))}</b><button class="btn sm" data-yr="all">전체 보기</button></div>${steps(L)}`}
    else if(x){const f=M.I.filter(c=>c.next===x.i);o.innerHTML=`<div class="yw1"><b>${esc(short(x))}${x.target?` (${esc(x.target)})`:''}</b><button class="btn sm" data-yr="all">전체 보기</button></div>${steps([...(f.length?[['앞서 끝나는 교육',f.map(c=>c.no+'기').join(' · '),`${f.length}기수 ${f.reduce((p,c)=>p+num(c.n),0)}명`,'pr']]:[]),['평가 기간',`${md(x.s)} ~ ${md(x.e)}`,[x.n?`계획 ${x.n}명`:'',x.memo||''].filter(Boolean).join(' · '),'ex']])}`}
    else{const nx=M.I.filter(e=>e.kind==='exam'&&e.a>=w.b)[0],nm=M.W[cur].on;
      o.innerHTML=`<div class="yw0"><b class="num">${w.w}<small>주차</small></b><span>${md(w.s)} ~ ${md(w.e)}</span></div>
        <div class="ye">${nm.length?nm.map(c=>{const s=c.seg&&c.seg.find(s=>s.a<w.b&&s.b>w.a);return `<button data-yr="sel" data-v="${c.i}" class="${c.kind==='exam'?'ex':c.kind==='special'?'sp':s&&s.n==='이론'?'th':'pr'}">${esc(short(c))}${s&&s.n!=='과정'&&s.n!=='교육'?` <em>${s.n}</em>`:''}</button>`}).join(''):`<span class="mut">${esc(w.t.join(' · ')||'잡힌 일정 없음')}</span>`}</div>
        <div class="yq"><span>이 주 교육 인원<b class="num">${w.n}<small>명</small></b></span><span>여기까지 마친 교육(계획)<b class="num">${w.done}<small>/ ${M.all}명</small></b><i style="--v:${M.all?w.done/M.all:0}"></i></span><span>다음 평가<b class="num">${nm.some(c=>c.kind==='exam')?'진행 중':nx?Math.ceil((nx.a-w.a)/DAY/7)+'<small>주 뒤</small>':'없음'}</b></span></div>`}
    {const s=Q('#yS'),V=Q('.yv');V.classList.toggle('pick',!!x);s.hidden=!x;if(x){const [h,d]=pathOf(x);s.innerHTML=`<p><b>${esc(h)}</b><span>${esc(d)}</span></p><button class="btn sm" data-yr="all">닫기</button>`}V.querySelectorAll('.vc').forEach(e=>{const c=M.by(+e.dataset.v);const on=!!x&&(c.i===x.i||c.i===x.next||c.next===x.i);e.classList.toggle('on',on);e.setAttribute('aria-pressed',String(!!x&&c.i===x.i))})}
    const r=Q('#yRail'),p=Q('#yP');p.style.left=((cur+.5)/M.W.length*100)+'%';p.firstChild.textContent=w.w+'주';p.classList.toggle('fl',cur<2);p.classList.toggle('fr',cur>M.W.length-3);
    r.setAttribute('aria-valuenow',w.w);r.setAttribute('aria-valuetext',`${w.w}주차 ${md(w.s)} ~ ${md(w.e)} ${w.on.map(short).join(', ')||w.t.join(' ')}`);
    const hit=new Set(x?[x.i,x.next,...M.I.filter(c=>c.next===x.i).map(c=>c.i)]:w.on.map(c=>c.i));
    box.classList.toggle('pick',!!x);box.querySelectorAll('.yb').forEach(e=>{const c=M.by(+e.dataset.y);e.classList.toggle('on',hit.has(c.i));e.classList.toggle('late',!!timer&&c.a>=w.b)});
    box.querySelectorAll('svg path').forEach(e=>{const c=M.by(+e.dataset.y);e.classList.toggle('on',x?(c.i===x.i||c.next===x.i):false);e.classList.toggle('late',!!timer&&c.b>w.b)});
    box.querySelectorAll('.yn .yr i').forEach((e,i)=>{e.classList.toggle('on',i===cur);e.classList.toggle('late',!!timer&&i>cur)})}
  const stop=()=>{clearInterval(timer);timer=0;const b=box&&Q('[data-yr=play]');if(b){b.textContent='1년 재생';b.setAttribute('aria-pressed','false')}if(box)box.classList.remove('run')};
  function play(){if(timer){stop();out();return}sel=-1;if(cur>=M.W.length-1||cur===nowWeek())cur=0;const me=box,b=Q('[data-yr=play]');b.textContent='멈춤';b.setAttribute('aria-pressed','true');box.classList.add('run');if(box.getBoundingClientRect().bottom>innerHeight)box.scrollIntoView({block:'start',behavior:still()?'auto':'smooth'});Q('#yOut').setAttribute('aria-live','off');
    timer=setInterval(()=>{if(!me.isConnected){clearInterval(timer);timer=0;return}if(document.hidden)return;if(cur>=M.W.length-1){stop();Q('#yOut').setAttribute('aria-live','polite');out();return}cur++;out()},300);out()}
  function bind(){box=document.getElementById('year');if(!box)return;shown=true;out();
    if(box.classList.contains('play')&&phone()&&window.IntersectionObserver){const io=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});box.querySelectorAll('.vc').forEach(e=>io.observe(e))}else box.querySelectorAll('.vc').forEach(e=>e.classList.add('in'));const r=Q('.yw'),rail=Q('#yRail');let down=false,mv=false,x0=0;
    const at=e=>{const q=rail.getBoundingClientRect();return Math.max(0,Math.min(M.W.length-1,Math.floor((e.clientX-q.left)/q.width*M.W.length)))};
    const to=i=>{if(i!==cur||sel>=0){cur=i;sel=-1;out()}};
    r.addEventListener('pointerdown',e=>{if(e.button)return;const q=rail.getBoundingClientRect();if(e.clientX<q.left-4)return;down=true;mv=false;x0=e.clientX;if(timer)stop()});
    r.addEventListener('pointermove',e=>{if(!down)return;if(!mv&&Math.abs(e.clientX-x0)<5)return;if(!mv){mv=true;try{r.setPointerCapture(e.pointerId)}catch{}}to(at(e))});
    const up=e=>{if(!down)return;down=false;if(mv||e.type!=='pointerup')return;
      const near=[...box.querySelectorAll('.yb')].map(b=>{const q=b.getBoundingClientRect(),dx=Math.max(q.left-e.clientX,0,e.clientX-q.right),dy=Math.max(q.top-e.clientY,0,e.clientY-q.bottom);return [Math.hypot(dx,dy),b]}).sort((a,b)=>a[0]-b[0])[0];
      cur=at(e);sel=near&&near[0]<=(e.pointerType==='touch'?9:1)?+near[1].dataset.y:-1;out()};
    r.addEventListener('pointerup',up);r.addEventListener('pointercancel',up);
    rail.addEventListener('keydown',e=>{const n=M.W.length-1,k={ArrowRight:cur+1,ArrowUp:cur+1,ArrowLeft:cur-1,ArrowDown:cur-1,PageDown:cur+4,PageUp:cur-4,Home:0,End:n}[e.key];if(k==null)return;e.preventDefault();if(timer)stop();sel=-1;cur=Math.max(0,Math.min(n,k));out()});
    box.addEventListener('click',e=>{const b=e.target.closest('[data-yr]');if(!b)return;const k=b.dataset.yr;if(k==='play')return play();if(timer)stop();const jump=e=>e&&e.scrollIntoView({block:'start',behavior:still()?'auto':'smooth'});if(k==='mon')return jump(document.getElementById('yM'+b.dataset.v));if(k==='now'){sel=-1;cur=Math.max(0,nowWeek());if(phone())jump(Q('.vw.now'))}else if(k==='all')sel=-1;else if(k==='sel')sel=sel===+b.dataset.v&&b.classList.contains('vc')?-1:+b.dataset.v;out();if(k!=='now'&&!phone())rail.focus({preventScroll:true})})}
  return{view,fresh:()=>{shown=false;sel=-1},model:pl=>model(pl)};
})();
