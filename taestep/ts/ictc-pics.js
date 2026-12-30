/* ICTC BOARD — 사진 · 그림(2026-12-27). 자료에 이미지를 함께 넣어 두고 크게 본다.
   넣을 때 줄여서(긴 쪽 2600px) 새로 그리므로 사진 속 위치 정보(EXIF)는 남지 않는다. 원본은 훈련 시스템 도면과 같은 길로
   암호화해 ictc/sys/<key>.bin, 이름 · 설명 · 작은 그림은 data.json 의 암호 칸(S.imgs)에 둔다. */
const ICTCPics=(()=>{
  const MAX=2600,L=()=>S.imgs||(S.imgs=[]),url={};let cur=0,big=false,tok=0,into='',one=null;
  const EXT=/\.(jpe?g|png|webp|gif|bmp|svg|heic|heif|avif)$/i;
  const is=(name,buf)=>{if(EXT.test(name))return true;const u=new Uint8Array(buf,0,Math.min(12,buf.byteLength)),a=String.fromCharCode(...u);return (u[0]===255&&u[1]===216&&u[2]===255)||a.slice(1,4)==='PNG'||a.startsWith('GIF8')||(a.startsWith('RIFF')&&a.slice(8)==='WEBP')||/^ftyp(hei|mif|avif)/.test(a.slice(4))};
  const load=(name,buf)=>new Promise((ok,no)=>{const i=new Image(),u=URL.createObjectURL(new Blob([buf],/\.svg$/i.test(name)?{type:'image/svg+xml'}:{}));i.onload=()=>ok([i,u]);i.onerror=()=>{URL.revokeObjectURL(u);no(new Error(/\.hei[cf]$/i.test(name)?'이 브라우저가 못 읽는 HEIC 사진 — JPG 로 바꿔 넣어 주세요':'그림을 읽지 못함'))};i.src=u});
  const draw=(i,max,q)=>new Promise((ok,no)=>{const W=i.naturalWidth||1200,H=i.naturalHeight||900,k=Math.min(1,max/Math.max(W,H)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(W*k));c.height=Math.max(1,Math.round(H*k));const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);c.toBlob(b=>b?ok([b,c.width,c.height]):no(new Error('그림이 너무 큼')),'image/jpeg',q)});
  const data=b=>new Promise(ok=>{const f=new FileReader();f.onload=()=>ok(f.result);f.readAsDataURL(b)});
  /* 넣기: 같은 그림이면 false */
  async function add(name,buf){const at=into;const [i,u]=await load(name,buf);
    try{const [b,w,hh]=await draw(i,MAX,.88),[tb]=await draw(i,360,.7),u8=new Uint8Array(await b.arrayBuffer()),k=await ICTCSys.stash(u8);
      const was=L().find(x=>x.h===k.h);if(was){if(!at||was.room===at)return false;was.room=at;return true} /* 같은 사진을 방에서 다시 넣으면 그 방으로 옮긴다 */
      L().push({key:k.key,h:k.h,up:1,name,t:name.replace(/\.[^.]+$/,''),at:today(),w,hh,size:u8.length,th:await data(tb),...(at?{room:at}:{})});return true}finally{URL.revokeObjectURL(u)}}
  const src=async x=>url[x.key]||(url[x.key]=URL.createObjectURL(new Blob([await ICTCSys.bytes(x)],{type:'image/jpeg'})));
  const rooms=()=>S.sys&&S.sys.rooms||[],rn=id=>(rooms().find(r=>r.id===id)||{}).n||'';
  const li=(x,i)=>`<li><button data-pic-open="${i}"><img src="${x.th}" alt="" loading="lazy"><span><b>${esc(x.t||'이름 없음')}</b><small>${x.up?'저장 전':esc(x.at)}${tab!=='sys'&&rn(x.room)?' · '+esc(rn(x.room)):''}</small></span></button></li>`;
  /* 훈련 시스템의 방 설명 안 */
  const room=id=>{const a=L().map((x,i)=>[x,i]).filter(([x])=>x.room===id);return `${a.length?`<ul class="pc in">${a.map(([x,i])=>li(x,i)).join('')}</ul>`:''}<p style="margin:10px 0 0"><button class="btn sm" data-pic-add="${esc(id)}">이 방 사진 넣기</button></p>`};
  function view(){const a=L();return `<section class="card" id="pics" style="margin-top:14px"><h2>사진 · 그림 <small>${a.length?a.length+'장 · 누르면 크게 봅니다':''}</small></h2>
    ${a.length?`<ul class="pc">${a.map(li).join('')}</ul>`:'<p class="mut" style="margin:6px 0 12px">현장 사진, 배치도, 문서를 찍은 사진을 함께 넣어 둘 수 있습니다.</p>'}
    <button class="btn" data-pic-add>사진 고르기</button><p class="note">컴퓨터에서는 끌어다 놓거나 복사한 그림을 붙여 넣어도(Ctrl+V) 됩니다. 사진도 명단처럼 [저장]할 때 관리자 열쇠로 암호화해 올립니다.</p></section>`}
  function open(i){one=null;cur=i;stage()}
  /* 안내 그림을 크게(고치기 · 빼기 없음) */
  function peek(x,t){one={...x,t};stage()}
  function stage(){let d=document.getElementById('imV');
    if(!d){d=document.createElement('dialog');d.id='imV';d.setAttribute('aria-label','사진 크게 보기');document.body.append(d);
      d.innerHTML=`<div class="vh"><input id="imT" aria-label="사진 이름" placeholder="사진 이름" maxlength="80" autocomplete="off"><select id="imR" aria-label="어느 방 사진인지"></select><button class="btn" data-pic-x autofocus>닫기</button></div><div class="vw"><p class="msg" role="status"></p><img alt=""></div><div class="vf"><button class="btn" data-pic-go="-1">이전</button><span class="num"></span><button class="btn" data-pic-go="1">다음</button><i></i><button class="btn" data-pic-dl>내려받기</button><button class="btn warn" data-pic-del>빼기</button></div>`;
      d.querySelector('.vw').onclick=e=>{const w=e.currentTarget,im=w.querySelector('img');if(e.target!==im)return;const r=im.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;big=!big;d.classList.toggle('big',big);if(big){w.scrollLeft=x*im.offsetWidth-w.clientWidth/2;w.scrollTop=y*im.offsetHeight-w.clientHeight/2}};
      d.addEventListener('keydown',e=>{if(e.target.id==='imT'){if(e.key==='Enter')e.target.blur();return}if(one||e.target.id==='imR')return;if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)});
      d.addEventListener('close',()=>{if(one)return;const y=scrollY;render();scrollTo(0,y);const b=document.querySelector(`[data-pic-open="${cur}"]`);if(b)b.focus({preventScroll:true})})}
    if(!d.open)d.showModal();show()}
  async function show(){const d=document.getElementById('imV'),x=one||L()[cur],n=++tok,im=d.querySelector('img'),msg=d.querySelector('.msg');big=false;d.classList.remove('big');
    d.classList.toggle('one',!!one);d.querySelector('#imT').value=x.t||'';d.querySelector('#imT').readOnly=!!one;const sl=d.querySelector('#imR');sl.hidden=!!one||!rooms().length;sl.innerHTML='<option value="">방 정하지 않음</option>'+rooms().map(r=>`<option value="${esc(r.id)}"${r.id===x.room?' selected':''}>${esc(r.n)}</option>`).join('');d.querySelector('.num').textContent=`${cur+1} / ${L().length}`;d.querySelectorAll('[data-pic-go]').forEach(b=>b.disabled=L().length<2);
    im.alt=x.t||'';im.width=x.w;im.height=x.hh;if(url[x.key]||x.th)im.src=url[x.key]||x.th;else im.removeAttribute('src');msg.textContent=url[x.key]?'':'사진 여는 중…';
    try{const u=await src(x);if(n===tok){im.src=u;msg.textContent=''}}catch(e){if(n===tok)msg.textContent=e.message}}
  const step=k=>{const n=L().length;if(n>1){cur=(cur+k+n)%n;show()}};
  const touch=()=>{dirty=true;setSave('저장하지 않은 변경이 있습니다',true);document.getElementById('saveBtn').disabled=false};
  document.addEventListener('click',async e=>{const t=e.target.closest('[data-pic-open],[data-pic-add],[data-pic-x],[data-pic-go],[data-pic-dl],[data-pic-del]');if(!t)return;const s=t.dataset;
    if('picOpen'in s)open(+s.picOpen);else if('picAdd'in s){into=s.picAdd;document.getElementById('pickImg').click()}else if('picX'in s)document.getElementById('imV').close();else if('picGo'in s)step(+s.picGo);
    else if('picDl'in s){const x=one||L()[cur];try{const a=document.createElement('a');a.href=await src(x);a.download=(x.t||'사진').replace(/[\\/:*?"<>|]/g,' ')+'.jpg';a.click()}catch(r){toast(r.message)}}
    else if('picDel'in s&&await TSAsk.ok('이 사진을 뺄까요?\n[저장]을 눌러야 저장된 내용에서도 빠집니다.',{ok:'빼기',danger:true})){L().splice(cur,1);touch();if(!L().length)document.getElementById('imV').close();else{cur=Math.min(cur,L().length-1);show()}}});
  document.addEventListener('change',e=>{if(e.target.id==='imT'){const x=L()[cur];if(x){x.t=e.target.value.trim();touch()}}else if(e.target.id==='imR'){const x=L()[cur];if(x){if(e.target.value)x.room=e.target.value;else delete x.room;touch()}}
    else if(e.target.id==='pickImg'){const f=[...e.target.files],y=scrollY,r=into;e.target.value='';importFiles(f).then(()=>{if(r)scrollTo(0,y)}).finally(()=>into='')}});
  for(const t of ['cancel','drop','change'])document.addEventListener(t,e=>{if(t!=='change'||e.target.id==='pick')into=''},true); /* 방에서 고르다 그만두면 다음 사진이 그 방에 붙지 않게 */
  document.addEventListener('paste',e=>{const f=[...(e.clipboardData&&e.clipboardData.files||[])].filter(x=>/^image\//.test(x.type));if(!f.length||lockedOut||!D||document.querySelector('dialog[open]'))return;e.preventDefault();into='';importFiles(f.map(x=>new File([x],/^image\.\w+$/.test(x.name)?`붙여 넣은 그림 ${today()}.png`:x.name,{type:x.type})))});
  return {is,add,view,room,peek,get into(){return into}}})();
