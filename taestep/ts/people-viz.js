/* 교육생 현황 그림(2026-12-29) — DRONE MASTER 와 ICTC BOARD 가 함께 쓴다. 꾸밈은 people-viz.css.
   사람 하나 = 교육생 한 명. 계급 · 소속을 누르면 그 사람들만 남는다. 값은 부르는 쪽이 명단(암호화 자료)에서 화면에서만 센 것이고, 여기서 저장하지 않는다. */
window.PV=(()=>{
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const RANKS=['소방사시보','소방사','소방교','소방장','소방위','소방경','소방령','소방정','소방준감','소방감','소방정감','소방총감'];
  /* 높은 계급부터, 모르는 이름은 뒤, 미입력은 맨 뒤 */
  const rankAt=k=>{const i=RANKS.indexOf(k);return i>=0?RANKS.length-i:k==='미입력'?99:50};
  /* p: {s 상태(d 꽉 참 · f 테두리 · p 회색 · x 어두운 회색 · 0 빈자리), r 계급, o 소속, t 도움말} */
  const one=p=>`<i class="pvp p${p.s}"${p.r!=null?` data-r="${esc(p.r)}" data-o="${esc(p.o)}"`:''}${p.t?` data-tip="${esc(p.t)}"`:''}></i>`;
  /* 맨 위: 큰 숫자 + 한 문장 + 나눈 막대(글을 바로 붙임) + 곁 숫자 */
  const hero=h=>{const T=h.segs.reduce((a,s)=>a+s.n,0)||1;return `<div class="pvh"><div class="pvh1"><b>${h.n}<small>${h.u}</small></b><p>${h.say}</p></div>
   <dl class="pvh2">${h.stats.map(s=>`<div><dt>${s.l}</dt><dd>${s.v}<small>${s.u||''}</small></dd><p>${s.s}</p></div>`).join('')}</dl>
   <div class="pvbar an" role="img" aria-label="${esc(h.segs.map(s=>`${s.k} ${s.n}명`).join(', '))}">${h.segs.filter(s=>s.n).map(s=>`<span style="flex:${s.n}" data-tip="${esc(`${s.k} ${s.n}명 · ${(s.n/T*100).toFixed(1)}%`)}"><i class="p${s.c}"></i></span>`).join('')}</div>
   <div class="pvlg">${h.segs.filter(s=>s.n).map(s=>`<span><i class="pvp p${s.c}"></i><b>${s.n}</b>${esc(s.k)}</span>`).join('')}${h.more||''}</div></div>`};
  /* 줄 하나 = 기수(드론) 또는 과정(센터), 줄 안의 묶음 = 기수 */
  const field=(L,cls)=>`<div class="pvf ${cls||''}">${L.map((l,i)=>{const tag=l.attr?'button':'div';return `<${tag} class="pvl an" style="--i:${i}"${l.attr?' '+l.attr:''}><span class="pvlh"><b>${esc(l.k)}</b><small>${l.sub}</small></span><span class="pvbs">${l.blocks.map(b=>`<span class="pvb"${b.tip?` data-tip="${esc(b.tip)}"`:''}><span class="pvps">${b.people.map(one).join('')}</span>${b.k?`<span class="pvbk"><b>${esc(b.k)}</b> ${b.sub||''}</span>`:''}</span>`).join('')}</span><span class="pvlr"><b>${l.big}</b><small>${l.note||''}</small></span></${tag}>`}).join('')}</div>`;
  /* 칸이 짙을수록 사람이 많다. rows [[이름, [칸…], 합]] 칸 = {n 짙기, t 글} */
  const heat=(name,cols,rows,o={})=>{const m=Math.max(1,...rows.flatMap(r=>r[1].map(c=>c.n)));return `<div class="pvhw"><table class="pvht${o.b2?' b2':''}"><thead><tr><th scope="col">${esc(name)}</th>${cols.map(c=>`<th scope="col">${esc(c)}</th>`).join('')}<th scope="col">합계</th></tr></thead><tbody>${rows.map(([k,c,sum])=>`<tr><th scope="row">${o.f?`<button data-pvf="${o.f}" data-v="${esc(k)}" aria-pressed="false">${esc(k)}</button>`:esc(k)}</th>${c.map(x=>`<td${x.n?` style="--h:${(.1+.5*x.n/m).toFixed(3)}" class="h${x.g?' g':''}"`:''}>${x.n?x.t:'<span class="z">–</span>'}</td>`).join('')}<td class="s">${sum}</td></tr>`).join('')}</tbody></table></div>`};
  /* 순위 목록: rows [{k, v 글, s [[값, 색 · 클래스]], tip}] */
  const rank=(rows,f,top=8)=>{const m=Math.max(1,...rows.map(r=>r.s.reduce((a,x)=>a+x[0],0)));return `<ol class="pvrk${rows.length>top?' cut':''}" style="--top:${top}">${rows.map((r,i)=>`<li${i>=top?' class="ov"':''}><button data-pvf="${f}" data-v="${esc(r.k)}" aria-pressed="false" data-tip="${esc(r.tip)}"><span class="k">${esc(r.k)}</span><span class="v">${r.v}</span><span class="w">${r.s.map(([v,c])=>v?`<i${c[0]==='#'?'':` class="p${c}"`} style="width:${(v/m*100).toFixed(2)}%${c[0]==='#'?`;background:${c}`:''}"></i>`:'').join('')}</span></button></li>`).join('')}</ol>${rows.length>top?`<button class="btn pvmore" data-pvmore>나머지 ${rows.length-top}곳 더 보기</button>`:''}`};
  /* 흐름 띠: 두께 = 사람 수(과정끼리 같은 눈금). rows [{k, side, st:[{k,n,sub,c}]}] */
  const flow=rows=>{const m=Math.max(1,...rows.flatMap(r=>r.st.map(s=>s.n||0))),H=100,h=n=>Math.max(n/m*H,n?3:0);
    return `<div class="pvfl">${rows.map((r,i)=>{const W=400,w=W/4;return `<div class="pvfr an" style="--i:${i}"><div class="pvfk"><b>${esc(r.k)}</b><small>${r.side}</small></div><div class="pvfb"><div class="pvfn">${r.st.map(s=>`<span><em>${esc(s.k)}</em><b>${(s.n||0).toLocaleString('ko-KR')}</b><small>${s.sub||'&nbsp;'}</small></span>`).join('')}</div><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true">${r.st.map((s,j)=>{const a=h(s.n||0)/2,nx=r.st[j+1],b=nx?h(nx.n||0)/2:a,x=j*w,y=H/2,x1=x+w*.56,x2=x+w-1.2,q=(x1+x2)/2;return `<path fill="${s.c}" d="M${x} ${y-a}H${x1}C${q} ${y-a} ${q} ${y-b} ${x2} ${y-b}V${y+b}C${q} ${y+b} ${q} ${y+a} ${x1} ${y+a}H${x}Z"/>`}).join('')}</svg></div></div>`}).join('')}</div>`};
  /* 고르기: 누른 계급 · 소속의 사람만 남기고 아래 띠에 센 값을 보여 준다 */
  let cur=null,bar=null,onList=null;
  const clear=()=>{cur=null;if(bar)bar.hidden=true;document.body.classList.remove('pv-pick');document.querySelectorAll('.pvp.on').forEach(e=>e.classList.remove('on'));document.querySelectorAll('[data-pvf][aria-pressed=true]').forEach(e=>e.setAttribute('aria-pressed','false'))};
  const pick=(f,v)=>{const same=cur&&cur[0]===f&&cur[1]===v;clear();if(same)return;cur=[f,v];const E=[...document.querySelectorAll('.pvf .pvp')].filter(e=>e.dataset[f]===v),n={};E.forEach(e=>{e.classList.add('on');const s=e.className.match(/ p(\w)/)[1];n[s]=(n[s]||0)+1});
    document.body.classList.add('pv-pick');document.querySelectorAll('[data-pvf]').forEach(e=>{if(e.dataset.pvf===f&&e.dataset.v===v)e.setAttribute('aria-pressed','true')});
    if(!bar){bar=document.createElement('div');bar.className='pvpick';bar.setAttribute('role','status');document.body.appendChild(bar)}
    const names=PV.names||{};bar.innerHTML=`<span><b>${esc(v)}</b> ${E.length}명${Object.keys(names).filter(k=>n[k]).map(k=>` · <i>${names[k]} ${n[k]}</i>`).join('')}</span><button data-pvsee>그림 보기</button>${f==='o'&&onList?'<button data-pvlist>명단 보기</button>':''}<button data-pvx aria-label="고르기 풀기">풀기</button>`;bar.hidden=false;
    const q=document.querySelector('.pvf').getBoundingClientRect();bar.querySelector('[data-pvsee]').hidden=q.bottom>120&&q.top<innerHeight-160};
  document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('[data-pvf],[data-pvx],[data-pvsee],[data-pvlist],[data-pvmore]');if(!t)return;const d=t.dataset;
    if('pvf' in d)pick(d.pvf,d.v);else if('pvx' in d)clear();
    else if('pvsee' in d){document.querySelector('.pvf').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});t.hidden=true}
    else if('pvlist' in d){const v=cur[1];clear();onList(v)}
    else{const o=t.previousElementSibling,c=o.classList.toggle('cut');t.textContent=c?`나머지 ${o.querySelectorAll('.ov').length}곳 더 보기`:'접기'}});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&cur)clear()});
  return {esc,rankAt,hero,field,heat,rank,flow,clear,set onList(f){onList=f},names:null}})();
