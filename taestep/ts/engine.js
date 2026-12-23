/* TAESTEP 슬라이드 엔진 — 교안(JSON)을 화면으로 그린다
   교안 = { title, theme, transition, org, footer, bg, slides: [ { id, layout, kicker, title, subtitle, body, items[], image, bg, notes, time, source, build, els[] } ] }
   · 장 유형(layout)의 칸: 글 안의 *강조* 는 강조색, 줄바꿈은 그대로 줄바꿈.
   · 자유 요소(els): 어느 장에나 얹을 수 있는 글상자 · 그림 · 도형 · 선 · 아이콘 · 표 · 차트. 좌표는 1920×1080 기준.
     색은 테마 이름표(title · fg · muted · accent · ink · bg2 · card · line)나 #색 — 이름표로 두면 테마를 바꿀 때 함께 바뀐다. */
'use strict';
const TS = (() => {
  const E = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const F = s => E(s).replace(/\*\*([^*\n]+)\*\*/g, '<b>$1</b>').replace(/==([^=\n]+)==/g, '<mark>$1</mark>').replace(/\*([^*\n]+)\*/g, '<em>$1</em>').replace(/\n/g, '<br>'); // *강조* · **굵게** · ==형광==
  const pad = n => String(n).padStart(2, '0');
  const MARK = '<svg viewBox="0 0 34 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><rect x="1.5" y="14.5" width="9" height="6" rx="1.4"/><rect x="12.5" y="9" width="9" height="6" rx="1.4"/><rect x="23.5" y="3.5" width="9" height="6" rx="1.4" stroke="var(--accent, #4DEBFF)"/></svg>';
  const STAIRS = '<svg viewBox="0 0 520 360" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><rect x="6" y="236" width="150" height="100" rx="14"/><rect x="184" y="132" width="150" height="100" rx="14"/><rect x="362" y="28" width="150" height="100" rx="14" stroke="var(--accent)" stroke-width="5"/></svg>';

  const LAYOUTS = {
    cover: { name: '표지', f: ['kicker', 'title', 'subtitle', 'meta'], tone: 'left', dim: .62 },
    section: { name: '장 구분', f: ['k', 'kicker', 'title', 'subtitle'], tone: 'left', dim: .66 },
    statement: { name: '한 문장', f: ['kicker', 'title', 'subtitle'], tone: 'left', dim: .7 },
    bullets: { name: '항목', f: ['kicker', 'title', 'subtitle', 'items', 'source'], it: ['t', 'd'], build: true, max: 5, tone: 'full', dim: .82 },
    stat: { name: '숫자', f: ['kicker', 'title', 'subtitle', 'items', 'source'], it: ['k', 'v', 'u', 't', 'd'], build: true, max: 4, tone: 'full', dim: .8 },
    cards: { name: '카드', f: ['kicker', 'title', 'subtitle', 'items', 'source'], it: ['k', 't', 'd'], build: true, max: 4, tone: 'full', dim: .8 },
    split: { name: '글 + 그림', f: ['kicker', 'title', 'body', 'items', 'image', 'side', 'source'], it: ['t', 'd'], max: 5, tone: 'full', dim: .86 },
    steps: { name: '단계(계단)', f: ['kicker', 'title', 'subtitle', 'items', 'source'], it: ['t', 'd'], build: true, max: 5, tone: 'full', dim: .82 },
    compare: { name: '비교', f: ['kicker', 'title', 'subtitle', 'items', 'source'], it: ['k', 't', 'd'], max: 2, tone: 'full', dim: .82 },
    agenda: { name: '진행 순서', f: ['kicker', 'title', 'subtitle', 'items'], it: ['k', 't', 'd'], max: 6, tone: 'full', dim: .84 },
    table: { name: '표', f: ['kicker', 'title', 'subtitle', 'body', 'source'], tone: 'full', dim: .86 },
    quote: { name: '인용', f: ['title', 'subtitle'], tone: 'full', dim: .76 },
    photo: { name: '사진', f: ['kicker', 'title', 'subtitle', 'source'], tone: 'bottom', dim: .55 },
    closing: { name: '마무리', f: ['kicker', 'title', 'subtitle', 'items', 'meta'], it: ['t'], max: 4, tone: 'full', dim: .72 },
    free: { name: '빈 장(자유 배치)', f: ['source'], tone: 'full', dim: .8 },
  };
  const FIELD_LABEL = { k: '번호', kicker: '머리말(작은 글)', title: '제목', subtitle: '부제 · 설명', body: '본문', meta: '아래 정보', items: '항목', image: '그림', side: '그림 위치', source: '출처' };
  const ITEM_LABEL = { k: '꼬리표', v: '숫자', u: '단위', t: '제목', d: '설명' };
  const MOTIONS = { 'zoom-in': '천천히 다가가기', 'zoom-out': '천천히 물러나기', 'pan-left': '왼쪽으로 흐르기', 'pan-right': '오른쪽으로 흐르기', rise: '위로 떠오르기', fall: '아래로 내려가기', none: '움직임 없음' };
  /* 모션: 요소가 나타나는 효과 · 강조 · 사라지는 효과 · 장 넘김 */
  const ANIMS = { rise: '아래에서 떠오르기', fade: '서서히 나타나기', drop: '위에서 내려오기', left: '왼쪽에서', right: '오른쪽에서', zoom: '커지며 나타나기', pop: '튀어나오기', wipe: '닦아내듯', blur: '흐림에서 선명하게', flip: '넘기듯', chars: '글자마다 차례로', type: '타자기(한 자씩 찍힘)', scramble: '글자 해독(암호가 풀리듯)', mask: '가림막에서 올라오기', path: '경로 따라 움직이기(모션 패스)', turn: '3D 돌아 들어오기', pin: '핀 떨어지기 + 파문', none: '효과 없이 바로' };   /* path · turn · pin(2026-12-14): 경로는 요소의 path(장 기준 좌표의 SVG 경로 — 요소 가운데가 따라감) */   /* type · scramble · mask: 2026-12-14 모션 레퍼런스 교안과 함께 더함 */
  const EMPHS = { pulse: '두근(커졌다 돌아옴)', shake: '흔들기', glow: '빛나기', blink: '깜빡임', mark: '형광펜 칠하기(글 안의 ==형광== · mark)', under: '밑줄 긋기(글 안의 밑줄 u)' };
  const KEEP = { mark: 1, under: 1 }; /* 한 번 칠하면 그대로 남는 강조(되돌아와도 칠해진 채) */
  const EXITS = { fade: '서서히 사라지기', fall: '아래로 떨어지기', zoom: '작아지며 사라지기', none: '바로 사라지기' };
  const TRANSITIONS = { fade: '부드럽게 겹치기', slide: '옆으로 밀어내기', up: '위로 밀어 올리기', cover: '옆에서 덮기', wipe: '닦아내기', zoom: '다가오며 나타나기', blur: '흐려졌다 선명하게', morph: '모핑 (같은 요소가 이동 · 변형)', none: '효과 없음' };
  const TONES = { left: '왼쪽을 어둡게', right: '오른쪽을 어둡게', bottom: '아래를 어둡게', full: '전체를 고르게', none: '덮지 않음' };
  const THEMES = { paper: '페이퍼 (흰색 · 남색) — 기본', midnight: '미드나잇 (남색 · 청록)', ember: '엠버 (검정 · 주황)', band: '밴드 (흰 바탕 · 평평한 파란 띠)', warm: '웜 (따뜻한 회색 · 숯색)', blue: '블루 리포트 (하늘색 바탕 · 둥근 흰 카드)' };
  const LIGHT = ['paper', 'band', 'warm', 'blue'];
  const isLight = deck => LIGHT.includes(themeOf(deck)); /* 밝은 테마: paper · band · warm · blue(밝은 규칙 T-paper 를 함께 씀) */
  const themeOf = deck => THEMES[deck && deck.theme] ? deck.theme : 'paper'; // 테마를 정하지 않은 교안은 밝은 테마
  /* 테마 색(engine.css 와 같은 값) — PPTX 내보내기처럼 CSS 를 못 쓰는 곳에서 쓴다 */
  const PALETTE = {
    midnight: { title: '#FFFFFF', fg: '#EAF0F8', muted: '#93A4BC', accent: '#4DEBFF', ink: '#04121F', bg: '#06101E', bg2: '#0B1B33', shade: [6, 16, 30] },
    ember: { title: '#FFFFFF', fg: '#F2ECE6', muted: '#A99C92', accent: '#FF7A29', ink: '#1A0B02', bg: '#0A0A0D', bg2: '#18110E', shade: [10, 10, 13] },
    paper: { title: '#0B1B33', fg: '#1B2A41', muted: '#5C6C84', accent: '#0E5FD8', ink: '#FFFFFF', bg: '#F4F6FA', bg2: '#FFFFFF', shade: [244, 246, 250] },
    warm: { title: '#1F1B17', fg: '#3A342E', muted: '#776D63', accent: '#2F2A25', ink: '#FFFFFF', bg: '#FAF8F5', bg2: '#F1ECE5', shade: [250, 248, 245] },
    blue: { title: '#0F2A5C', fg: '#1E3354', muted: '#56688A', accent: '#2563EB', ink: '#FFFFFF', bg: '#EEF4FD', bg2: '#FFFFFF', shade: [238, 244, 253] },
    band: { title: '#0B1F3A', fg: '#1F2D3D', muted: '#5B6B7E', accent: '#1F5FBF', ink: '#FFFFFF', bg: '#FFFFFF', bg2: '#F2F5F9', shade: [255, 255, 255] },
  };
  const palette = deck => Object.assign({}, PALETTE[themeOf(deck)], deck.accent ? { accent: deck.accent } : {});
  const TOKENS = { title: '--title', fg: '--fg', muted: '--muted', accent: '--accent', ink: '--accent-ink', bg2: '--bg2', bg: '--bg', card: '--card', line: '--line' };
  const col = v => !v || v === 'none' ? 'transparent' : TOKENS[v] ? `var(${TOKENS[v]})` : /^(#[0-9a-f]{3,8}|rgba?\([\d\s.,%]+\))$/i.test(v) ? v : 'transparent';

  const cssUrl = src => /^data:/.test(src) ? src : encodeURI(src).replace(/'/g, '%27').replace(/\(/g, '%28').replace(/\)/g, '%29');
  const isVideo = src => /\.(mp4|webm)(\?|$)/i.test(src || '');
  const POS = { center: [50, 50], top: [50, 0], bottom: [50, 100], left: [0, 50], right: [100, 50] };
  const bgPos = b => b.px != null || b.py != null ? `${b.px == null ? 50 : +b.px}% ${b.py == null ? 50 : +b.py}%` : (POS[b.pos] || POS.center).join('% ') + '%';

  /* 그림 없는 장에는 교안 기본 배경을 어둡게 깐다 */
  function bgOf(s, L, deck) {
    const own = s.bg || {}; const base = (deck && deck.bg) || {}; const fall = !own.src && !!base.src && !own.off;
    const b = fall ? Object.assign({}, base, { tone: 'full', dim: Math.max(base.dim == null ? .86 : base.dim, L.dim) }) : own;
    const okFill = v => typeof v === 'string' && /^[\w\s#%.,()\-+/]+$/.test(v) && !/url|expression|image-set/i.test(v) ? v : '';
    return { fill: okFill(own.fill), shade: /^\d{1,3},\s*\d{1,3},\s*\d{1,3}$/.test(b.shade || '') ? b.shade : '', fit: b.fit === 'contain' ? 'contain' : '', src: b.src || '', tone: b.src ? (b.tone || L.tone) : 'none', dim: b.dim == null ? L.dim : +b.dim, motion: b.motion || 'zoom-in', pos: bgPos(b), zoom: Math.max(1, +b.zoom || 1), speed: Math.max(.25, Math.min(4, +b.speed || 1)), amt: Math.max(.2, Math.min(2.5, +b.amt || 1)), poster: typeof b.poster === 'string' && /^[\w\-./]+\.(jpe?g|png|webp)$/i.test(b.poster) && !/\.\./.test(b.poster) ? b.poster : '' };
  }
  /* 그림 위 살아 있는 효과(bg.fx) — 그림과 함께 움직이게 그림 안에 넣는다. 자리 · 크기는 장(16:9) 기준 %.
     beacon(경광등 깜빡임) · glow(불빛 일렁임) · smoke(연기 피어오름) · embers(불티 · 먼지) · rain(비) · sweep(빛줄기 한 번)
     밝은 장용: aura(은은한 색 번짐이 천천히 떠다님) · ring(무전 · 레이더처럼 퍼지는 가는 고리) — 색 navy · orange · sky */
  const FXC = { red: '255,46,46', blue: '70,120,255', amber: '255,176,84', fire: '255,120,36', white: '255,255,255', smoke: '26,28,36', navy: '11,27,51', orange: '217,72,15', sky: '58,110,190', green: '64,192,87' };
  function fxHtml(list, depth) {
    if (!Array.isArray(list)) return '';
    const n = (v, d, lo, hi) => { v = +v; return isFinite(v) ? Math.max(lo, Math.min(hi, v)) : d; };
    return list.slice(0, 40).map((f, i) => { if (!f || typeof f !== 'object') return '';
      const t = String(f.t || ''), x = n(f.x, 50, -20, 120), y = n(f.y, 50, -20, 120), r = n(f.r, 10, 1, 120), c = FXC[f.c] || FXC[t === 'smoke' ? 'smoke' : 'amber'], d = n(f.d, 0, 0, 30), sp = n(f.s, 1, .2, 5), a = n(f.a, 1, .05, 1);
      const at = `left:${x}%;top:${y}%;width:${r}%;--c:${c};--d:${d}s;--s:${sp};--a:${a}`;
      if (t === 'beacon' || t === 'glow' || t === 'smoke' || t === 'aura') return `<i class="ts-fxl ts-fx-${t}" style="${at}"></i>`;
      if (t === 'embers') { const k = Math.round(n(f.n, 10, 1, 24)); let o = '';
        for (let j = 0; j < k; j++) { const q = ((i + 1) * 7919 + j * 104729) % 1000 / 1000, q2 = ((i + 3) * 6151 + j * 15485863) % 1000 / 1000; o += `<b style="left:${Math.round(q * 100)}%;--d:${(d + q2 * 9).toFixed(2)}s;--u:${(5 + q * 6).toFixed(1)}s;--w:${Math.round((q2 - .5) * 160)}%;--z:${(.5 + q * .9).toFixed(2)}"></b>`; }
        return `<i class="ts-fxl ts-fx-embers" style="${at}">${o}</i>`; }
      if (t === 'ring') return `<i class="ts-fxl ts-fx-ring" style="${at}"><b></b><b></b><b></b></i>`;
      if (t === 'rain') return `<i class="ts-fxl ts-fx-rain" style="--a:${a};--s:${sp}"></i>`;
      if (t === 'sweep') return `<i class="ts-fxl ts-fx-sweep" style="--d:${d}s;--a:${a}"></i>`;
      /* 밝은 장 고급 배경: dots(점 격자) · flow(흐르는 등고선) · orbit(천천히 도는 계측 고리) · dust(떠다니는 미세 입자) · shine(은은한 빛 띠) */
      if (t === 'dots') return `<i class="ts-fxl ts-fx-dots" style="${at};--x:${x}%;--y:${y}%"></i>`;
      if (t === 'flow') return `<i class="ts-fxl ts-fx-flow" style="top:${y}%;height:${r}%;--c:${c};--d:${d}s;--s:${sp};--a:${a}"><b></b><b></b></i>`;
      if (t === 'orbit') return `<i class="ts-fxl ts-fx-orbit" style="${at}"><b></b><b></b><b></b></i>`;
      if (t === 'dust') { const k = Math.round(n(f.n, 14, 1, 30)); let o = '';
        for (let j = 0; j < k; j++) { const q = ((i + 2) * 7919 + j * 104729) % 1000 / 1000, q2 = ((i + 5) * 6151 + j * 15485863) % 1000 / 1000; o += `<b style="left:${Math.round(q * 100)}%;top:${Math.round(q2 * 100)}%;--d:${(-q2 * 20).toFixed(2)}s;--u:${(14 + q * 12).toFixed(1)}s;--w:${Math.round((q - .5) * 90)}px;--z:${(.6 + q2 * 1.1).toFixed(2)}"></b>`; }
        return `<i class="ts-fxl ts-fx-dust" style="${at};height:${n(f.h, 100, 5, 120)}%">${o}</i>`; }
      if (t === 'shine') return `<i class="ts-fxl ts-fx-shine" style="--c:${c};--d:${d}s;--s:${sp};--a:${a}"></i>`;
      /* 표지급 모션: layer(그림에서 오려 낸 드론 등 — 날아 들어와 제자리에서 떠 있음, 안에 효과를 또 넣을 수 있음) · beam(흔들리는 탐색등)
         glint(물결 반짝임 · 도시 불빛 깜빡임, k = line · dot) · scan(위에서 아래로 훑는 조준선) */
      if (t === 'layer' && !depth && /^media\/[\w\-.]+\.(png|webp|jpg)$/.test(f.src || '')) { const ar = n(f.ar, 1, .1, 10), ax = n(f.ax, 0, -60, 60), ay = n(f.ay, 0, -60, 60);
        return `<i class="ts-fxl ts-fx-layer" style="left:${x}%;top:${y}%;width:${r}%;aspect-ratio:${ar};--d:${d}s;--s:${sp};--ax:${ax}%;--ay:${ay}%;--az:${n(f.az, 1.2, .5, 3)}"><b><img src="${E(f.src)}" alt="" decoding="async">${fxHtml(f.fx, 1)}</b></i>`; }
      if (t === 'beam') return `<i class="ts-fxl ts-fx-beam" style="${at};height:${n(f.h, 100, 5, 400)}%"></i>`;
      if (t === 'glint') { const k = Math.round(n(f.n, 24, 1, 60)), dot = f.k === 'dot'; let o = '';
        for (let j = 0; j < k; j++) { const q = ((i + 7) * 7919 + j * 104729) % 1000 / 1000, q2 = ((i + 11) * 6151 + j * 15485863) % 1000 / 1000, q3 = ((i + 13) * 3571 + j * 2750159) % 1000 / 1000;
          o += `<b style="left:${(q * 100).toFixed(1)}%;top:${(q2 * 100).toFixed(1)}%;--d:${(-q3 * 6).toFixed(2)}s;--u:${(dot ? 2.2 + q * 3 : 1.6 + q * 2.4).toFixed(2)}s;--z:${(.5 + q3).toFixed(2)}"></b>`; }
        return `<i class="ts-fxl ts-fx-glint${dot ? ' is-dot' : ''}" style="${at};height:${n(f.h, 20, 1, 100)}%">${o}</i>`; }
      if (t === 'scan') return `<i class="ts-fxl ts-fx-scan" style="${at};height:${n(f.h, 30, 1, 100)}%"><b></b></i>`;
      return ''; }).join('');
  }
  function bgHtml(s, L, deck) {
    const g = bgOf(s, L, deck); let img = '';
    if (g.src && isVideo(g.src) && g.poster && (s.bg || {}).vkb) img = `<div class="ts-bg-zoom" style="transform:scale(${g.zoom});transform-origin:${g.pos}"><div class="ts-bg-img kb-${E(g.motion)}" style="background-image:url('${cssUrl(g.poster)}');background-position:${g.pos};--kb-dur:${Math.round(300 / g.speed) / 10}s;--kb-amt:${g.amt}"><video class="ts-bg-vid" src="${E(g.src)}" poster="${E(g.poster)}" muted loop playsinline preload="auto" style="object-position:${g.pos}"></video>${fxHtml((s.bg || {}).fx)}</div></div>`;   /* vkb: 포스터가 있는 영상 배경을 그림 배경처럼 kb 움직임 · fx 를 그대로 얹는다 */
    else if (g.src && isVideo(g.src)) { const po = String((s.bg || {}).poster || ''), fx = fxHtml((s.bg || {}).fx);   // 영상 배경: 첫 그림(poster)을 먼저 보이고, 그림과 같은 효과(fx)를 위에 얹는다
      img = `<div class="ts-bg-zoom"><video class="ts-bg-img" src="${E(g.src)}"${po && !isVideo(po) ? ` poster="${E(po)}"` : ''} muted loop playsinline preload="metadata"></video>${fx ? `<div class="ts-bg-img ts-bg-fxonly">${fx}</div>` : ''}</div>`; }
    else if (g.src) img = `<div class="ts-bg-zoom" style="transform:scale(${g.zoom});transform-origin:${g.pos}"><div class="ts-bg-img kb-${E(g.motion)}" style="background-image:url('${cssUrl(g.src)}');background-position:${g.pos};${g.fit ? 'background-size:contain;background-repeat:no-repeat;' : ''}--kb-dur:${Math.round(300 / g.speed) / 10}s;--kb-amt:${g.amt}">${fxHtml((s.bg || {}).fx)}</div></div>`;
    else if (Array.isArray((s.bg || {}).fx) && s.bg.fx.length) img = `<div class="ts-bg-zoom"><div class="ts-bg-img ts-bg-fxonly">${fxHtml(s.bg.fx)}</div></div>`;   // 그림 없이 색 바탕에 효과만
    return `<div class="ts-bg"${g.fill ? ` style="background:${E(g.fill)}"` : ''}>${img}<div class="ts-bg-shade tone-${E(g.tone)}" style="--dim:${g.dim}${g.shade && g.src ? `;background:rgba(${g.shade},${g.dim})` : ''}"></div><div class="ts-bg-fx"></div></div>`;
  }
  /* data-f = 이 글이 교안의 어느 칸인지 (편집 화면에서 더블클릭하면 그 자리에서 고침) · data-fp = 오른쪽 칸에서 고치는 것 */
  const A = p => ` data-f="${p}"`;
  const tz = s => +s.titleScale > .3 && +s.titleScale < 1 ? `;--tz:${+s.titleScale}` : ''; // 긴 제목을 줄여 넣는 배율
  function head(s, c, tag) {
    return `<header class="ts-head">${s.kicker ? `<div class="ts-kicker in" style="--i:${c.i++}"><i></i><span${A('kicker')}>${F(s.kicker)}</span></div>` : ''}`
      + (s.title ? `<${tag || 'h2'} class="ts-title in" style="--i:${c.i++}${tz(s)}"${A('title')}>${F(s.title)}</${tag || 'h2'}>` : '')
      + (s.subtitle ? `<p class="ts-lead in" style="--i:${c.i++}"${A('subtitle')}>${F(s.subtitle)}</p>` : '') + '</header>';
  }
  const stepAttr = (s, L, c, idx, st = '') => (L.build && s.build !== false) ? `data-step="${idx + 1}"${st ? ` style="${st}"` : ''}` : `style="${st}--i:${c.i++}"`;
  const stepCls = (s, L) => (L.build && s.build !== false) ? '' : ' in';
  const items = (s, L) => (Array.isArray(s.items) ? s.items : []).map((x, i) => ({ x, i })).filter(o => o.x && (o.x.t || o.x.d || o.x.v || o.x.k)).slice(0, L.max || 9);
  const num = v => { const m = String(v == null ? '' : v).trim(); return /^[\d,]+(\.\d+)?$/.test(m) ? `<span data-count="${E(m)}">${E(m)}</span>` : F(m); };
  const wrap = inner => `<div class="ts-main"><div class="ts-fit">${inner}</div></div>`;
  const P = (cls, i, k, v) => v ? `<div class="${cls}"${A(`items.${i}.${k}`)}>${F(v)}</div>` : '';

  const R = {
    cover(s, c, d) {
      const meta = String(s.meta || '').split(/\n|\s\|\s/).map(x => x.trim()).filter(Boolean);
      return `<div class="ts-org in" style="--i:${c.i++}"><span class="ts-mark">${MARK}</span><span>${F(d.org || '')}</span></div>` + head(s, c, 'h1')
        + (meta.length ? `<div class="ts-meta in" data-fp="meta" style="--i:${c.i++}">${meta.map(m => { const k = m.match(/^([^:：]{1,12})[:：]\s*(.+)$/); return k ? `<span>${F(k[1])} &nbsp;<b>${F(k[2])}</b></span>` : `<span><b>${F(m)}</b></span>`; }).join('')}</div>` : '');
    },
    section(s, c) { return (s.deco === false ? '' : `<div class="ts-stairs in" style="--i:${c.i + 3}">${STAIRS}</div>`) + (s.k ? `<div class="ts-num in" style="--i:${c.i++}"${A('k')}>${F(s.k)}</div>` : '') + head(s, c); },
    statement(s, c) { return head(s, c); },
    bullets(s, c, d, L) {
      return head(s, c) + wrap(`<ul class="ts-list">${items(s, L).map(({ x, i }, n) => `<li class="ts-item${stepCls(s, L)}" ${stepAttr(s, L, c, n)}><span class="n">${pad(n + 1)}</span><div>${P('t', i, 't', x.t)}${P('d', i, 'd', x.d)}</div></li>`).join('')}</ul>`);
    },
    stat(s, c, d, L) {
      const a = items(s, L);
      return head(s, c) + wrap(`<div class="ts-stats" style="--n:${a.length || 1}">${a.map(({ x, i }, n) => `<div class="ts-stat ts-card${stepCls(s, L)}" ${stepAttr(s, L, c, n)}>${P('k', i, 'k', x.k)}<div class="v"><span data-fp="items.${i}.v">${num(x.v)}</span>${x.u ? `<small${A(`items.${i}.u`)}>${F(x.u)}</small>` : ''}</div>${P('t', i, 't', x.t)}${P('d', i, 'd', x.d)}</div>`).join('')}</div>`);
    },
    cards(s, c, d, L) {
      const a = items(s, L);
      return head(s, c) + wrap(`<div class="ts-cards" style="--n:${a.length || 1}">${a.map(({ x, i }, n) => `<div class="ts-cardi ts-card${stepCls(s, L)}" ${stepAttr(s, L, c, n)}>${P('k', i, 'k', x.k)}${P('t', i, 't', x.t)}${P('d', i, 'd', x.d)}</div>`).join('')}</div>`);
    },
    split(s, c, d, L) {
      const a = items(s, L); const im = s.image || {};
      const text = `<div class="ts-col">${head(s, c)}${s.body ? `<p class="ts-text in" style="--i:${c.i++}"${A('body')}>${F(s.body)}</p>` : ''}${a.length ? `<ul class="ts-points">${a.map(({ x, i }) => `<li class="in" style="--i:${c.i++}"><b${A(`items.${i}.t`)}>${F(x.t)}</b>${x.d ? ` <span>— <span${A(`items.${i}.d`)}>${F(x.d)}</span></span>` : ''}</li>`).join('')}</ul>` : ''}</div>`;
      const pic = `<figure class="ts-pic in" data-fp="image" style="--i:${c.i++};margin:0">${im.src ? imgInner(im) : ''}${im.caption ? `<figcaption>${F(im.caption)}</figcaption>` : ''}</figure>`;
      return text + pic;
    },
    steps(s, c, d, L) {
      const a = items(s, L); const lift = a.length > 4 ? 40 : 52;
      return head(s, c) + wrap(`<div class="ts-steps" style="--n:${a.length || 1};--lift:${lift}px">${a.map(({ x, i }, n) => `<div class="ts-step ts-card${n === a.length - 1 ? ' last' : ''}${stepCls(s, L)}" ${stepAttr(s, L, c, n, `--idx:${n};`)}><div class="n">STEP ${pad(n + 1)}</div>${P('t', i, 't', x.t)}${P('d', i, 'd', x.d)}</div>`).join('')}</div>`);
    },
    compare(s, c, d, L) {
      return head(s, c) + wrap(`<div class="ts-cmp">${items(s, L).map(({ x, i }, n) => `<div class="ts-side ts-card in ${n ? 'b' : 'a'}" style="--i:${c.i++}">${P('k', i, 'k', x.k)}${P('t', i, 't', x.t)}<ul data-fp="items.${i}.d">${String(x.d || '').split('\n').filter(l => l.trim()).map(l => `<li>${F(l.trim())}</li>`).join('')}</ul></div>`).join('')}</div>`);
    },
    agenda(s, c, d, L) {
      return head(s, c) + wrap(`<div class="ts-rows">${items(s, L).map(({ x, i }, n) => `<div class="ts-row in" style="--i:${c.i++}"><span class="k"${A(`items.${i}.k`)}>${F(x.k || pad(n + 1))}</span><span class="dot"></span><div>${P('t', i, 't', x.t)}${P('d', i, 'd', x.d)}</div></div>`).join('')}</div>`);
    },
    table(s, c) {
      const rows = String(s.body || '').split('\n').map(l => l.trim()).filter(Boolean).map(l => l.split('|').map(x => x.trim()));
      const hd = rows.shift() || [];
      return head(s, c) + wrap(`<table class="ts-card in" data-fp="body" style="--i:${c.i++}"><thead><tr>${hd.map(x => `<th>${F(x)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(x => `<td>${F(x)}</td>`).join('')}</tr>`).join('')}</tbody></table>`);
    },
    quote(s, c) { return `<div class="ts-q in" style="--i:${c.i++}">“</div><h2 class="ts-title in" style="--i:${c.i++}${tz(s)}"${A('title')}>${F(s.title)}</h2>${s.subtitle ? `<div class="ts-by in" style="--i:${c.i++}"${A('subtitle')}>${F(s.subtitle)}</div>` : ''}`; },
    photo(s, c) { return head(s, c); },
    closing(s, c, d, L) {
      const a = items(s, L);
      return head(s, c) + (a.length ? `<div class="ts-chips" style="--n:${a.length === 4 ? 2 : Math.min(3, a.length)}">${a.map(({ x, i }, n) => `<div class="ts-chip ts-card in" style="--i:${c.i++}"><span class="n">${pad(n + 1)}</span><span${A(`items.${i}.t`)}>${F(x.t)}</span></div>`).join('')}</div>` : '')
        + (s.meta ? `<div class="ts-meta in" style="--i:${c.i++}"${A('meta')}>${F(s.meta)}</div>` : '');
    },
    free() { return ''; },
  };

  /* ---------- 자유 요소 ---------- */
  /* 글상자 안의 서식: 정해 둔 태그 · 꾸밈만 남긴다 (붙여넣은 글에 섞여 온 것을 걸러 냄) */
  const OK_TAG = { B: 1, STRONG: 1, I: 1, EM: 1, U: 1, MARK: 1, SPAN: 1, BR: 1, DIV: 1, P: 1, UL: 1, OL: 1, LI: 1, FONT: 1, SMALL: 1 };
  const OK_CSS = ['color', 'background-color', 'font-size', 'font-weight', 'font-style', 'text-decoration', 'text-decoration-line'];
  function clean(html) {
    const t = document.createElement('template'); t.innerHTML = String(html || '');
    const walk = n => {
      [...n.childNodes].forEach(ch => {
        if (ch.nodeType === 3) return; if (ch.nodeType !== 1) { ch.remove(); return; }
        if (!OK_TAG[ch.tagName]) { if (/^(SCRIPT|STYLE|IFRAME|OBJECT|SVG|IMG|LINK|META|TITLE)$/i.test(ch.tagName)) { ch.remove(); return; } walk(ch); ch.replaceWith(...ch.childNodes); return; }
        const keep = {}; OK_CSS.forEach(k => { const v = ch.style && ch.style.getPropertyValue(k); if (v && !/url|expression/i.test(v)) keep[k] = v; });
        const fc = ch.tagName === 'FONT' && ch.getAttribute('color');
        const dc = ch.tagName === 'SPAN' && ch.getAttribute('data-count'); /* 숫자 카운트 표시는 남긴다 */
        [...ch.attributes].forEach(a => ch.removeAttribute(a.name)); if (dc && /^[\d,]+(\.\d+)?$/.test(dc)) ch.setAttribute('data-count', dc);
        Object.entries(keep).forEach(([k, v]) => ch.style.setProperty(k, v)); if (fc) ch.style.color = fc;
        walk(ch);
      });
    };
    walk(t.content); return t.innerHTML;
  }
  /* 옮겨 온 요소의 글: 실행될 수 있는 것만 걷어 낸다 (꾸밈은 그대로) */
  function cleanRaw(html) {
    html = String(html || ''); if (!/<\s*(script|iframe|object|embed|style|link|meta|base|form)\b|\son\w+\s*=|javascript:|vbscript:|data:text\/html/i.test(html)) return html;
    const t = document.createElement('template'); t.innerHTML = html; t.content.querySelectorAll('script,iframe,object,embed,style,link,meta,base,form').forEach(x => x.remove());
    t.content.querySelectorAll('*').forEach(x => { for (const a of [...x.attributes]) if (/^on/i.test(a.name) || (/^(href|src|xlink:href|action)$/i.test(a.name) && /^\s*(javascript|vbscript|data:text\/html)/i.test(a.value))) x.removeAttribute(a.name); });
    return t.innerHTML;
  }
  /* 영상 · 웹: 주소의 종류 */
  function embedKind(url) {
    url = String(url || '').trim(); let m = url.match(/(?:youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/)|youtu\.be\/)([\w-]{11})/);
    if (m) { const t = url.match(/[?&#](?:t|start)=(\d+)/i); return { kind: 'youtube', id: m[1], start: t ? +t[1] : 0 }; }
    m = url.match(/vimeo\.com\/(?:video\/)?(\d+)/); if (m) return { kind: 'vimeo', id: m[1] };
    if (/\.(mp4|webm|ogv|ogg|mov|m4v)(\?|#|$)/i.test(url)) return { kind: 'video', src: url };
    if (/^https?:\/\//i.test(url)) return { kind: 'web', src: url };
    return { kind: 'none' };
  }
  /* 큰 영상(100MB 넘어 조각으로 올린 것): bigvideo/소유자/저장소/꼬리표/조각수-조각크기-전체크기/이름.mp4
     서비스 워커가 조각을 이어 보내 주고, 그것이 안 되면 조각을 모두 받아 붙여서 튼다 */
  const bigRe = /(?:^|\/)bigvideo\/([^\/]+)\/([^\/]+)\/([^\/]+)\/(\d+)-(\d+)-(\d+)\/([^\/?#]+)/; const bigReady = {};
  function bigWhole(v, m, frag, autoplay) {
    if (v.dataset.big) return; v.dataset.big = '1'; const n = +m[4], total = +m[6]; let got = 0; const tip = document.createElement('div'); tip.className = 'ts-embed-wait'; if (v.parentNode) v.parentNode.appendChild(tip);
    const say = () => { tip.textContent = `영상을 받는 중… ${Math.floor(Math.min(1, got / total) * 100)}%`; }; say();
    const job = bigReady[m[3]] || (bigReady[m[3]] = (async () => { const parts = new Array(n); let next = 0; const w = async () => { while (next < n) { const i = next++; const r = await fetch(`https://raw.githubusercontent.com/${m[1]}/${m[2]}/${m[3].replace(/~/g, '/')}/p${String(i).padStart(4, '0')}`); if (!r.ok) throw new Error('part'); parts[i] = await r.blob(); got += parts[i].size; say(); } }; await Promise.all([w(), w(), w()]); return URL.createObjectURL(new Blob(parts, { type: /\.webm$/i.test(m[7]) ? 'video/webm' : 'video/mp4' })); })());
    job.then(u => { tip.remove(); v.src = u + frag; if (autoplay) { const pl = v.play(); if (pl && pl.catch) pl.catch(() => { }); } }, () => { delete bigReady[m[3]]; tip.textContent = '영상을 불러오지 못했습니다 — 인터넷 연결을 확인해 주세요'; });
  }
  /* 실제 재생 화면 (발표 화면에서 장이 열릴 때 · 눌렀을 때) */
  function embedPlayer(e, autoplay) {
    const p = embedKind(e.url); const st = +e.start || p.start || 0, en = +e.end || 0;
    if (p.kind === 'video') { const frag = st || en ? `#t=${st}${en ? ',' + en : ''}` : ''; const v = document.createElement('video'); v.controls = true; v.playsInline = true; v.preload = 'metadata'; if (e.poster && !autoplay) v.poster = e.poster; if (autoplay) v.autoplay = true; if (e.controls === false) v.controls = false; if (e.loop) v.loop = true; if (e.muted) v.muted = true;
      const m = bigRe.exec(p.src); if (m && (!navigator.serviceWorker || !navigator.serviceWorker.controller || location.protocol === 'file:')) setTimeout(() => bigWhole(v, m, frag, autoplay), 0); else { if (m) v.addEventListener('error', () => bigWhole(v, m, frag, autoplay)); v.src = p.src + frag; }
      if (en) v.addEventListener('timeupdate', () => { if (v.currentTime >= en) { if (e.loop) v.currentTime = st; else v.pause(); } }); return v; }
    if (p.kind === 'none') return null; const f = document.createElement('iframe');
    f.src = p.kind === 'youtube' ? `https://www.youtube-nocookie.com/embed/${p.id}?rel=0&modestbranding=1&playsinline=1${st ? '&start=' + st : ''}${en ? '&end=' + en : ''}${autoplay ? '&autoplay=1' : ''}${e.muted ? '&mute=1' : ''}${e.loop ? '&loop=1&playlist=' + p.id : ''}` : p.kind === 'vimeo' ? `https://player.vimeo.com/video/${p.id}${autoplay ? '?autoplay=1' : ''}` : p.src;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin'; return f;
  }
  const SHAPES = { rect: '사각형', round: '둥근 사각형', ellipse: '원', card: '카드(유리)', triangle: '삼각형', diamond: '마름모', hexagon: '육각형', pentagon: '오각형', star: '별', arrow: '화살 블록', chevron: '갈매기', speech: '말풍선' };
  const POLY = {
    triangle: '50,0 100,100 0,100', diamond: '50,0 100,50 50,100 0,50', hexagon: '25,0 75,0 100,50 75,100 25,100 0,50', pentagon: '50,0 100,38 81,100 19,100 0,38',
    star: '50,0 61,35 98,35 68,57 79,91 50,70 21,91 32,57 2,35 39,35', arrow: '0,28 60,28 60,0 100,50 60,100 60,72 0,72', chevron: '0,0 72,0 100,50 72,100 0,100 28,50', speech: '0,0 100,0 100,74 46,74 24,100 26,74 0,74',
  };
  const MASKS = { none: '없음', round: '둥근 모서리', circle: '원', hexagon: '육각형', arch: '아치', diamond: '마름모' };
  const MASK_CSS = { circle: 'border-radius:50%;', arch: 'border-radius:999px 999px 0 0;', hexagon: 'clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);', diamond: 'clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);' };
  const CHARTS = { bar: '세로 막대', hbar: '가로 막대', line: '꺾은선', pie: '원형', donut: '도넛' };
  /* 그림 자르기: 틀(요소 크기) 안에서 zoom 배 확대하고 (px, py)% 지점을 보여 준다 */
  function imgInner(im) {
    const z = Math.max(1, +im.zoom || 1), px = im.px == null ? 50 : +im.px, py = im.py == null ? 50 : +im.py;
    const f = [+im.sepia ? `sepia(${+im.sepia}%)` : '', +im.blur ? `blur(${+im.blur}px)` : '', im.br != null && +im.br !== 100 ? `brightness(${+im.br}%)` : '', im.ct != null && +im.ct !== 100 ? `contrast(${+im.ct}%)` : '', im.sat != null && +im.sat !== 100 ? `saturate(${+im.sat}%)` : '', im.gray ? 'grayscale(1)' : ''].filter(Boolean).join(' ');
    if (im.vsrc && isVideo(im.vsrc)) return `<video class="ts-img ts-vid" src="${E(im.vsrc)}"${im.src ? ` poster="${E(im.src)}"` : ''} muted${im.loop === false ? '' : ' loop'} playsinline preload="metadata" style="object-position:${px}% ${py}%;transform:scale(${im.flip ? -z : z}, ${im.flipV ? -z : z});transform-origin:${px}% ${py}%;${im.fit === 'contain' ? 'object-fit:contain;' : im.fit === 'fill' ? 'object-fit:fill;' : ''}${f ? 'filter:' + f : ''}"></video>`;
    return `<img class="ts-img" src="${E(im.src)}" alt="" draggable="false" style="object-position:${px}% ${py}%;transform:scale(${im.flip ? -z : z}, ${im.flipV ? -z : z});transform-origin:${px}% ${py}%;${im.fit === 'contain' ? 'object-fit:contain;' : im.fit === 'fill' ? 'object-fit:fill;' : ''}${f ? 'filter:' + f : ''}">`;
  }
  function chartSvg(e) {
    const W = Math.max(60, e.w), H = Math.max(60, e.h), fs = +e.fs || 24, kind = CHARTS[e.kind] ? e.kind : 'bar';
    const data = (e.data || []).map(r => [String(r[0] == null ? '' : r[0]), +String(r[1]).replace(/,/g, '') || 0]).slice(0, 12);
    const max = Math.max(1, ...data.map(d => d[1])); const u = E(e.unit || ''); const fmt = v => (Math.round(v * 100) / 100).toLocaleString('en-US') + u;
    const c = col(e.color || 'accent'); let g = ''; const ca = !e.color || e.color === 'accent'; /* 강조색 그대로인 차트: 테마가 여러 색을 줄 수 있게(.ca) */
    if (kind === 'bar' || kind === 'line') {
      const top = fs * 1.9, bot = fs * 1.9, ph = H - top - bot, sw = W / Math.max(1, data.length), bw = Math.min(sw * .58, 150);
      g += `<line x1="0" y1="${H - bot}" x2="${W}" y2="${H - bot}" stroke="var(--line)" stroke-width="2"/>`;
      const pts = data.map((d, i) => [sw * i + sw / 2, H - bot - ph * d[1] / max]);
      if (kind === 'line') g += `<polyline class="cg-d" pathLength="1" points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;
      data.forEach((d, i) => {
        const [x, y] = pts[i];
        g += kind === 'bar' ? `<rect class="cg-y" style="--k:${i}" x="${x - bw / 2}" y="${y}" width="${bw}" height="${Math.max(0, H - bot - y)}" rx="8" fill="${c}"/>` : `<circle class="cg-p" style="--k:${i}" cx="${x}" cy="${y}" r="9" fill="var(--bg)" stroke="${c}" stroke-width="5"/>`;
        if (e.values !== false) g += `<text class="cg-v" style="--k:${i}" x="${x}" y="${y - fs * .55}" text-anchor="middle" font-size="${fs}" font-weight="600" fill="var(--title)">${fmt(d[1])}</text>`;
        g += `<text x="${x}" y="${H - bot + fs * 1.35}" text-anchor="middle" font-size="${fs * .86}" fill="var(--muted)">${E(d[0])}</text>`;
      });
    } else if (kind === 'hbar') {
      const lw = Math.min(W * .34, fs * 9), rh = H / Math.max(1, data.length), bh = Math.min(rh * .56, 64), pw = W - lw - fs * 4.5;
      data.forEach((d, i) => {
        const y = rh * i + rh / 2; const w = Math.max(2, pw * d[1] / max);
        g += `<text x="${lw - 16}" y="${y + fs * .34}" text-anchor="end" font-size="${fs * .92}" fill="var(--fg)">${E(d[0])}</text><rect class="cg-x" style="--k:${i}" x="${lw}" y="${y - bh / 2}" width="${w}" height="${bh}" rx="8" fill="${c}"/>`;
        if (e.values !== false) g += `<text class="cg-v" style="--k:${i}" x="${lw + w + 14}" y="${y + fs * .34}" font-size="${fs}" font-weight="600" fill="var(--title)">${fmt(d[1])}</text>`;
      });
    } else {
      const sum = data.reduce((a, d) => a + d[1], 0) || 1, r = Math.min(H, W * .56) / 2 - 6, cx = r + 6, cy = H / 2, ir = kind === 'donut' ? r * .58 : 0; let a0 = -Math.PI / 2;
      const op = [1, .72, .5, .34, .22, .14, .6, .42, .28, .18, .1, .08];
      data.forEach((d, i) => {
        const a1 = a0 + Math.PI * 2 * d[1] / sum, big = a1 - a0 > Math.PI ? 1 : 0, p = (a, q) => `${cx + q * Math.cos(a)},${cy + q * Math.sin(a)}`;
        g += data.length === 1 ? `<circle class="cg-s" style="--k:${i};transform-origin:${cx}px ${cy}px" cx="${cx}" cy="${cy}" r="${r}" fill="${c}"/>` : `<path class="cg-s" style="--k:${i};transform-origin:${cx}px ${cy}px" d="M${p(a0, r)} A${r},${r} 0 ${big} 1 ${p(a1, r)} L${p(a1, ir)} ${ir ? `A${ir},${ir} 0 ${big} 0 ${p(a0, ir)}` : ''}Z" fill="${c}" opacity="${op[i]}" stroke="var(--bg)" stroke-width="3"/>`;
        const ly = cy - (data.length - 1) * fs * .8 + i * fs * 1.6;
        g += `<rect x="${cx + r + 40}" y="${ly - fs * .62}" width="${fs * .8}" height="${fs * .8}" rx="5" fill="${c}" opacity="${op[i]}"/><text x="${cx + r + 40 + fs * 1.2}" y="${ly + fs * .1}" font-size="${fs * .92}" fill="var(--fg)">${E(d[0])}${e.values !== false ? ` <tspan font-weight="600" fill="var(--title)">${fmt(d[1])}${e.pct ? ` (${Math.round(d[1] / sum * 100)}%)` : ''}</tspan>` : ''}</text>`; a0 = a1;
      });
      if (ir && data.length === 1) g += `<circle cx="${cx}" cy="${cy}" r="${ir}" fill="var(--bg)"/>`;
    }
    return `<svg class="ts-chart${ca ? ' ca' : ''}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%">${g}</svg>`;
  }
  const METALS = { gold: '금색 금속', silver: '은색 금속' }; /* 글상자 metal: 금속 질감 글자(발표 화면에서 빛이 천천히 흐름) */
  /* ---------- 살아 있는 장치(widget · 2026-12-14): 발표 중에 바늘이 돌고, 누르면 값이 바뀌고, 시계가 흐른다 ----------
     kind: countdown(초시계 — sec · unit · at · snd) · gauge(압력계 — 값 value · 답 보이는 클릭 ans) · airtime(공기 사용시간 계산 — 용기 L · bar · 분당 호흡량) · rotation(실습 회전 시계 — 조 · 시작 분 · 회전 길이) · metronome(박자 — bpm · 🔊 소리)
     설정은 data-cfg(JSON). 안의 data-step 은 장의 클릭 단계와 함께 나온다. 편집 화면 · 미리보기 그림에서는 마지막 모습으로 보인다 */
  const WG = {};
  const wgCfg = n => { try { return JSON.parse(n.dataset.cfg || '{}'); } catch (x) { return {}; } };
  const comma = v => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  WG.gauge = {
    html(e) { const max = +e.max || 300, v = Math.max(0, Math.min(max, +e.value || 0)); const A = x => -135 + 270 * x / max; const P = (x, r) => { const a = (A(x) - 90) * Math.PI / 180; return [200 + r * Math.cos(a), 200 + r * Math.sin(a)]; };
      const arc = (a0, a1, r) => { const p = P(a0, r), q = P(a1, r); return `M${p[0].toFixed(1)} ${p[1].toFixed(1)}A${r} ${r} 0 ${A(a1) - A(a0) > 180 ? 1 : 0} 1 ${q[0].toFixed(1)} ${q[1].toFixed(1)}`; };
      let tk = ''; for (let x = 0; x <= max; x += 10) { const big = x % 50 === 0; const a = P(x, 166), b = P(x, big ? 140 : 152); tk += `<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" stroke="${big ? '#e9eef6' : '#8193ad'}" stroke-width="${big ? 4 : 2}" stroke-linecap="round"/>`; }
      let nb = ''; for (let x = 0; x <= max; x += 50) { const p = P(x, 100); nb += `<text x="${p[0].toFixed(1)}" y="${(p[1] + 11).toFixed(1)}" text-anchor="middle" font-size="31" font-weight="700" fill="#dfe7f2" font-family="var(--mono, monospace)">${x}</text>`; }
      const red = +e.red || 80, grn = +e.green || 270, id = 'g' + String(e.id || 'x').replace(/\W/g, '');
      return `<svg class="wg-gsvg${v < red ? ' low' : ''}" viewBox="0 0 400 400" width="100%" height="100%" aria-label="압력계"><defs><linearGradient id="${id}b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".35" stop-color="#7d8798"/><stop offset=".55" stop-color="#e3e8ef"/><stop offset="1" stop-color="#3a4250"/></linearGradient><radialGradient id="${id}f" cx=".5" cy=".42" r=".62"><stop offset="0" stop-color="#1b2f52"/><stop offset="1" stop-color="#060d1a"/></radialGradient><radialGradient id="${id}c" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#58616f"/></radialGradient><filter id="${id}g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter></defs>
        <circle cx="200" cy="206" r="198" fill="#000" opacity=".45" filter="url(#${id}g)"/><circle cx="200" cy="200" r="196" fill="url(#${id}b)"/><circle cx="200" cy="200" r="182" fill="#0b1426"/><circle cx="200" cy="200" r="176" fill="url(#${id}f)"/>
        <path d="${arc(0, red, 158)}" stroke="#ff4d4f" stroke-width="16" fill="none" class="wg-zr"/><path d="${arc(red, grn, 158)}" stroke="#3b4b66" stroke-width="16" fill="none"/><path d="${arc(grn, max, 158)}" stroke="#2fd07a" stroke-width="16" fill="none"/>
        ${tk}${nb}<text x="200" y="292" text-anchor="middle" font-size="30" fill="#9fb0c8" font-weight="600">bar</text>
        <text class="wg-read" x="200" y="352" text-anchor="middle" font-size="46" font-weight="800" fill="#fff" font-family="var(--mono, monospace)">${v}</text>
        <g class="wg-ndl" style="transform:rotate(${A(0)}deg)" data-to="${A(v)}" data-from="${A(0)}"><g class="wg-ndl-q"><path d="M200 46 L208 200 L200 226 L192 200 Z" fill="#ff7a45"/><path d="M200 46 L204 200 L200 214 Z" fill="#ffd2b8" opacity=".55"/></g></g>
        <circle cx="200" cy="200" r="22" fill="url(#${id}c)"/><circle cx="200" cy="200" r="8" fill="#1a2233"/>
        <path d="M58 150 A150 150 0 0 1 342 150 A190 120 0 0 0 58 150Z" fill="#fff" opacity=".07"/></svg>`; },
    sync(n, c, step, on) { const g = n.querySelector('.wg-ndl'); if (!g) return; const shown = on && step >= (+c.step || 0); g.style.transform = `rotate(${shown ? g.dataset.to : g.dataset.from}deg)`; n.classList.toggle('ans', !!(on && c.ans && step >= +c.ans)); n.classList.toggle('lit', shown); }
  };
  /* countdown(2026-12-15): 생각할 시간을 재는 초시계 — sec 초(기본 10)부터 0까지, 둘레 띠가 줄어든다. 요소가 나타나는 클릭(step, 또는 at)에 시작하고, 그 앞 클릭으로 돌아가면 처음으로.
     마지막 3초는 붉게, 0이 되면 「끝」 표시. snd 면 마지막 3초 째깍 + 끝 소리. 편집 화면 · 미리보기 그림에서는 시작 숫자 그대로 */
  WG.countdown = {
    html(e) { const s = Math.max(1, Math.min(3600, Math.round(+e.sec || 10)));
      return `<div class="wcd"><svg viewBox="0 0 200 200" aria-hidden="true"><circle class="wcd-bg" cx="100" cy="100" r="90"/><circle class="wcd-ring" cx="100" cy="100" r="90" pathLength="100"/></svg><div class="wcd-n"><b>${s}</b><span>${E(e.unit || '초')}</span></div></div>`; },
    stop(n) { if (n._cdRaf) cancelAnimationFrame(n._cdRaf); n._cdRaf = 0; },
    show(n, c, left) { const s = Math.max(1, Math.round(+c.sec || 10)); const b = n.querySelector('.wcd-n b'), r = n.querySelector('.wcd-ring'); const k = Math.ceil(left - 1e-6);
      if (b && b.textContent !== String(k)) { b.textContent = k; if (n._cdOn && c.snd && k > 0 && k <= 3) sfx('tick', .6); }
      if (r) r.style.strokeDashoffset = String(100 * (1 - left / s)); n.classList.toggle('warn', left > 0 && left <= 3); },
    sync(n, c, step) { const at = Math.max(0, Math.round(+(c.at != null ? c.at : c.step) || 0)); const s = Math.max(1, Math.round(+c.sec || 10)); const W = WG.countdown;
      if (!n.closest || !n.closest('.ts-live')) return;
      if (step < at) { W.stop(n); n._cdOn = false; n.classList.remove('warn', 'end', 'run'); W.show(n, c, s); return; }
      if (n._cdOn) return; n._cdOn = true; n.classList.remove('end'); n.classList.add('run'); const wait = ((+c.delay || 0) + .35) * 1000; let t0 = 0;
      const tick = now => { if (!n.isConnected || !n._cdOn) { W.stop(n); return; } if (!t0) t0 = now + wait; const left = Math.max(0, s - Math.max(0, now - t0) / 1000); W.show(n, c, left);
        if (left <= 0) { n._cdRaf = 0; n.classList.remove('warn', 'run'); n.classList.add('end'); if (c.snd) sfx('buzz', .5); return; } n._cdRaf = requestAnimationFrame(tick); };
      W.stop(n); W.show(n, c, s); n._cdRaf = requestAnimationFrame(tick); }
  };
  WG.airtime = {
    rates: (c) => Array.isArray(c.rates) ? c.rates : [[40, '가만히 앉아 숨 쉴 때', 3], [80, '긴장하고 계단을 오를 때', 4]],
    html(e) { const c = e; const V = +c.vol || 6.8, P = +c.bar || 300, T = V * P; const rs = WG.airtime.rates(c); const mx = +c.scale || 60;
      const bars = rs.map((r, i) => `<div class="wa-row${i ? ' hot' : ''}" data-step="${r[2]}" data-i="${i}"><div class="wa-lb"><b>${E(r[1])}</b><span class="wa-rt">1분에 <em>${r[0]}</em> L</span></div><div class="wa-bar"><i style="--p:${Math.min(1, Math.floor(T / r[0]) / mx)}"></i>${[10, 20, 30, 40, 50].filter(x => x < mx).map(x => `<s style="left:${x / mx * 100}%"></s>`).join('')}</div><div class="wa-min">≈ <b>${Math.floor(T / r[0])}</b> 분</div></div>`).join('');
      return `<div class="wa${c.look === 'flat' ? ' wa-flat' : ''}"><div class="wa-cyl"><div class="wa-tank"><i class="wa-air" style="--lv:${P / 300}"></i><i class="wa-gloss"></i><i class="wa-neck"></i></div><div class="wa-cap"><b class="wa-v">${V}</b> L 용기</div></div>
        <div class="wa-main"><div class="wa-cap2">${E(c.cap || '교재 예시 · 6.8 L 용기를 300 bar 로 채웠을 때')}</div>
        <div class="wa-eq"><span data-step="1"><b class="wa-v">${V}</b><small>L</small></span><span class="op" data-step="1">×</span><span data-step="1"><b class="wa-p">${P}</b><small>bar</small></span><span class="op" data-step="2">=</span><span class="wa-tot" data-step="2">약 <b class="wa-t">${comma(T)}</b><small>L</small></span></div>
        <div class="wa-bars">${bars}</div>
        <div class="wa-ui" data-step="${Math.max(...rs.map(r => r[2]))}"><span class="wa-q">직접 바꿔 보기</span><span class="wa-g" data-k="bar">${(c.bars || [300, 270, 200, 150]).map(b => `<button type="button" data-v="${b}"${b === P ? ' class="on"' : ''}>${b} bar</button>`).join('')}</span><span class="wa-g" data-k="rate">${(c.rateOpts || [50, 60, 80]).map(b => `<button type="button" data-v="${b}"${b === rs[rs.length - 1][0] ? ' class="on"' : ''}>${b} L</button>`).join('')}</span></div>
        <div class="wa-foot" data-step="${Math.max(...rs.map(r => r[2]))}">${E(c.foot || '제품에 적힌 시간은 가만히 숨 쉴 때 기준 — 실제로는 훨씬 짧아집니다')}</div></div></div>`; },
    init(n, c) { const st = { V: +c.vol || 6.8, P: +c.bar || 300, R: WG.airtime.rates(c).map(r => r[0]) };
      const draw = () => { const T = st.V * st.P, mx = +c.scale || 60; n.querySelector('.wa-air').style.setProperty('--lv', st.P / 300); n.querySelector('.wa-p').textContent = st.P; n.querySelector('.wa-t').textContent = comma(T);
        n.querySelectorAll('.wa-row').forEach((row, i) => { const m = Math.floor(T / st.R[i]); row.querySelector('.wa-rt em').textContent = st.R[i]; const r0 = WG.airtime.rates(c)[i]; row.querySelector('.wa-lb b').textContent = st.R[i] === r0[0] ? r0[1] : '직접 고른 호흡량'; row.querySelector('.wa-min b').textContent = m; row.querySelector('.wa-bar i').style.setProperty('--p', Math.min(1, m / mx)); });
        n.querySelectorAll('.wa-g button').forEach(b => b.classList.toggle('on', +b.dataset.v === (b.parentNode.dataset.k === 'bar' ? st.P : st.R[st.R.length - 1]))); };
      n.addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; ev.stopPropagation(); const k = b.parentNode.dataset.k, v = +b.dataset.v; if (k === 'bar') st.P = v; else st.R[st.R.length - 1] = v; draw(); n.classList.remove('bump'); void n.offsetWidth; n.classList.add('bump'); b.blur(); });
      n._reset = () => { st.P = +c.bar || 300; st.R = WG.airtime.rates(c).map(r => r[0]); draw(); }; },
    sync(n, c, step, on) { if (step === 0 && n._reset) n._reset(); n.classList.toggle('full', on && step >= 1); }
  };
  /* 실습 회전 시계: 교육 시작부터 지난 시간으로 지금 조 · 단계 · 남은 시간을 보여 준다. 시작 시각은 이 기기에 남는다(다시 열어도 이어짐) */
  WG.rotation = {
    html(e) { const g = Array.isArray(e.groups) ? e.groups : []; const len = +e.len || 12, s0 = e.start == null || e.start === '' ? 28 : +e.start || 0, U = E(e.unit || '조'), c2 = +e.cols === 2; const hm = m => `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`;
      return `<div class="wr"><div class="wr-hd"><span>${E(e.cap || '회전표 · 교육 시작부터 지난 시간')}</span><b class="wr-clock">—:—</b></div>
        <div class="wr-rows${c2 ? ' wr-c2' : ''}"${c2 ? ` style="grid-template-rows:repeat(${Math.ceil(g.length / 2)},auto)"` : ''}>${g.map((x, i) => `<div class="wr-row" data-i="${i}"><i class="wr-fill"></i><b class="wr-no">${i + 1}${U}</b><span class="wr-tm">${hm(s0 + i * len)} – ${hm(s0 + (i + 1) * len)}</span><span class="wr-pp">${E(x)}</span><span class="wr-tag"></span></div>`).join('')}</div>
        <div class="wr-ft"><span class="wr-now">▶ 를 누르면 실습 시계가 갑니다</span><span class="wr-btns"><button type="button" data-a="go" title="실습 시작(교육 ${s0}분째부터) · 다시 누르면 멈춤">▶ 시작</button><button type="button" data-a="m" title="1분 되돌리기">−1분</button><button type="button" data-a="p" title="1분 앞으로">+1분</button><button type="button" data-a="snd" title="회전 · 대기 알림 소리 켜기/끄기">🔔</button><button type="button" data-a="x" title="처음 상태로">↺</button></span></div></div>`; },
    init(n, c) { const K = 'taestep:wg-rot:' + (c.key || c.id || 'x'); const len = (+c.len || 12) * 60, s0 = (c.start == null || c.start === '' ? 28 : +c.start || 0) * 60, G = (c.groups || []).length, U = c.unit || '조', NX = c.nextTag || '대기선으로'; const ph = Array.isArray(c.phases) ? c.phases : [];
      const ld = () => { try { return JSON.parse(localStorage.getItem(K) || '{}'); } catch (x) { return {}; } }; const sv = o => { try { localStorage.setItem(K, JSON.stringify(o)); } catch (x) { } };
      let S = ld(); if (S.snd == null) S.snd = 1; let last = null;
      const el = () => S.t0 ? (S.pz ? S.pz : Date.now()) / 1000 - S.t0 : null; /* 교육 시작부터 지난 초 */
      const beep = (k) => { if (!S.snd) return; try { const A = WG._ac || (WG._ac = new (window.AudioContext || window.webkitAudioContext)()); const t = A.currentTime; (k === 'turn' ? [660, 880, 990] : [740, 740]).forEach((f, i) => { const o = A.createOscillator(), v = A.createGain(); o.type = 'sine'; o.frequency.value = f; v.gain.setValueAtTime(0, t + i * .22); v.gain.linearRampToValueAtTime(.18, t + i * .22 + .02); v.gain.exponentialRampToValueAtTime(.001, t + i * .22 + .5); o.connect(v).connect(A.destination); o.start(t + i * .22); o.stop(t + i * .22 + .55); }); } catch (x) { } };
      const f2 = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`, f3 = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
      const slide = () => n.closest('.ts-slide');
      const hot = p => { const sl = slide(); if (sl) ph.forEach(x => { const d = x[3] && sl.querySelector(`.ts-el[data-el="${x[3]}"]`); if (d) d.classList.toggle('wg-hot', x === p); }); };
      const paint = () => { const s = el(); const run = !!S.t0 && !S.pz; const go = n.querySelector('[data-a="go"]'); go.textContent = !S.t0 ? '▶ 시작' : S.pz ? '▶ 이어서' : '⏸ 멈춤'; n.querySelector('[data-a="snd"]').classList.toggle('off', !S.snd); n.classList.toggle('run', run);
        n.querySelector('.wr-clock').textContent = s == null ? '—:—' : f3(Math.max(0, s)); let now = '▶ 를 누르면 실습 시계가 갑니다', ci = -1, pc = null, nx = -1;
        n.querySelectorAll('.wr-row').forEach((r, i) => { const a = s0 + i * len, b = a + len; const st = s == null ? '' : s >= b ? 'done' : s >= a ? 'cur' : a - s <= 120 ? 'next' : ''; r.className = 'wr-row' + (st ? ' ' + st : ''); r.style.setProperty('--p', st === 'cur' ? ((s - a) / len).toFixed(4) : st === 'done' ? 1 : 0);
          r.querySelector('.wr-tag').textContent = st === 'done' ? '✓ 끝' : st === 'cur' ? f2(b - s) + ' 남음' : st === 'next' ? NX : '';
          if (st === 'cur') { ci = i; const t = s - a; pc = ph.find(x => t >= x[0] * 60 && t < x[1] * 60) || null; now = `지금 ${i + 1}${U}${pc ? ' · ' + pc[2] : ''}`; } if (st === 'next') nx = i; });
        if (ci < 0 && s != null) now = s < s0 ? `실습 시작까지 ${f2(s0 - s)}${nx >= 0 ? ` · 1${U} 대기선으로` : ''}` : '실습 끝 · 장비 정리 · 활동지 풀이';
        hot(pc); n.querySelector('.wr-now').textContent = now;
        const sig = { ci, pn: pc ? pc[2] : '', nx }; if (last && run) { if (sig.ci !== last.ci || (sig.nx >= 0 && last.nx < 0)) beep('turn'); else if (sig.pn !== last.pn) beep('ph'); } last = sig; };
      n.addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; ev.stopPropagation(); b.blur(); const a = b.dataset.a; const now = Date.now() / 1000;
        if (a === 'go') { if (!S.t0) { S.t0 = now - s0; S.pz = 0; beep('turn'); } else if (S.pz) { S.t0 += now - S.pz / 1000; S.pz = 0; } else S.pz = Date.now(); }
        if (a === 'm' && S.t0) S.t0 += 60; if (a === 'p' && S.t0) S.t0 -= 60; if (a === 'snd') S.snd = S.snd ? 0 : 1; if (a === 'x') { if (S.t0 && !confirm('실습 시계를 처음 상태로 돌릴까요?')) return; S = { snd: S.snd }; }
        if (a === 'go' && S.snd) { try { (WG._ac || (WG._ac = new (window.AudioContext || window.webkitAudioContext)())).resume(); } catch (x) { } }
        sv(S); last = null; paint(); });
      paint(); n._tick = setInterval(() => { if (!n.isConnected) return clearInterval(n._tick); paint(); }, 1000); },
    sync() { }
  };
  /* 메트로놈(metronome · 2026-12-21): bpm 박자로 원이 뛰고 점이 차례로 켜진다(발표 화면에서 늘 움직임). 🔊 를 누르면 같은 박자로 딸깍 소리 — 다시 누르면 멈춤.
     설정 bpm(기본 110) · cap(아래 작은 글) · compact(한 줄 모양). 장을 넘기면 소리는 저절로 멈춘다 */
  WG.metronome = {
    html(e) { const b = Math.max(40, Math.min(220, Math.round(+e.bpm || 110))), d = (60 / b).toFixed(4);
      return `<div class="wm${e.compact ? ' wm-c' : ''}" style="--beat:${d}s"><div class="wm-o"><i class="wm-ring"></i><i class="wm-core"></i></div><div class="wm-t"><b>${b}</b><span>회/분</span></div><div class="wm-dots">${[0, 1, 2, 3].map(i => `<i style="animation-delay:${(i * 60 / b).toFixed(4)}s"></i>`).join('')}</div>${!e.compact && e.cap ? `<div class="wm-cap">${E(e.cap)}</div>` : ''}<button type="button" class="wm-snd" title="박자 소리 켜기/끄기">🔊 소리</button></div>`; },
    stop(n) { if (n._mt) clearInterval(n._mt); n._mt = 0; n.classList.remove('on'); },
    init(n, c) { const W = WG.metronome, b = Math.max(40, Math.min(220, Math.round(+c.bpm || 110)));
      n.addEventListener('click', ev => { const t = ev.target.closest('.wm-snd'); if (!t) return; ev.stopPropagation(); t.blur();
        if (n._mt) { W.stop(n); return; } n.classList.add('on'); sfx('tick', .7); n._mt = setInterval(() => { const sl = n.closest('.ts-slide'); if (!n.isConnected || (sl && !sl.classList.contains('is-active'))) return W.stop(n); sfx('tick', .7); }, 60000 / b); }); },
    sync(n, c, step) { if (step === 0 && n._mt) WG.metronome.stop(n); }
  };
  /* 단계 길잡이(rail · 2026-12-14): 여러 장에 걸친 순서(예: 착용 1~4 · 양압 5~8 · 벗기 9~12)에서 지금 어디인지 — 같은 id 로 장마다 두면 모핑으로 이어진다.
     g = 이 장의 묶음 번호(0부터), tiles = [[클릭, [요소 id …]], …] → 지금 클릭의 요소는 .wg-cur(빛남), 지난 것은 .wg-past(한발 물러남) */
  WG.rail = {
    html(e) { const G = Array.isArray(e.groups) ? e.groups : []; const g = +e.g || 0; let k = 0;
      return `<div class="wl">${G.map((x, i) => { const st = i < g ? 'past' : i === g ? 'cur' : 'next'; const dots = Array.from({ length: +x[1] || 0 }, (_, j) => { k++; return `<i class="wl-d" data-j="${j + 1}">${k}</i>`; }).join('<s></s>'); return `<div class="wl-g ${st}"><b>${E(x[0])}</b><span class="wl-ds">${dots}</span></div>`; }).join('<em class="wl-ar">›</em>')}</div>`; },
    sync(n, c, step, on) { const g = n.querySelectorAll('.wl-g')[+c.g || 0]; if (g) g.querySelectorAll('.wl-d').forEach(d => { const j = +d.dataset.j; d.classList.toggle('lit', j <= step); d.classList.toggle('now', j === step); });
      const sl = n.closest('.ts-slide'); if (!sl) return; (Array.isArray(c.tiles) ? c.tiles : []).forEach(t => (t[1] || []).forEach(id => { const x = sl.querySelector(`.ts-el[data-el="${id}"]`); if (!x) return; x.classList.toggle('wg-cur', step === +t[0]); x.classList.toggle('wg-past', step > +t[0]); })); }
  };
  /* 살아 있는 장면(mciflow · 2026-12-14): 사상자 47명이 현장 → 분류 → 의료소 → 병원으로 흐르고, 클릭마다 숫자가 새는 네 곳이 켜진다.
     숫자는 교안의 가상 예시(14:20 기준 사망 3 · 긴급 6 · 응급 11 · 비응급 27, 이송 25 · 미이송 22) 그대로. 새는 사람은 수를 적지 않는다 */
  WG.mciflow = (() => {
    const W = 1920, H = 1080, COL = { k: '#8d97a8', r: '#ff4d4f', y: '#ffc53d', g: '#52d273', w: '#e8eefc', b: '#4dabf7', o: '#ff8a3d' };
    const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
    const lerp = (a, b, u) => a + (b - a) * u, cl = u => Math.max(0, Math.min(1, u)), ez = u => u * u * (3 - 2 * u);
    const along = (p, u) => { u = cl(u); let L = 0; const seg = []; for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); seg.push(d); L += d; } let s = u * L; for (let i = 0; i < seg.length; i++) { if (s <= seg[i] || i === seg.length - 1) { const k = seg[i] ? s / seg[i] : 0; return [lerp(p[i][0], p[i + 1][0], k), lerp(p[i][1], p[i + 1][1], k)]; } s -= seg[i]; } return p[0]; };
    const S = [250, 420], T = [560, 420], A = [1080, 420], HO = [1600, 330], H2 = [1700, 590], TENT = { r: [820, 322], y: [820, 420], g: [820, 518] }, MOR = [600, 290];
    const ROAD = [A, [1172, 420], [1400, 392], HO], BYP = [S, [400, 590], [748, 640], [1200, 620], [1470, 500], HO];
    const kinds = []; [['k', 3], ['r', 6], ['y', 11], ['g', 27]].forEach(([k, n]) => { for (let i = 0; i < n; i++) kinds.push(k); });
    const order = kinds.map((k, i) => i).sort((a, b) => rnd(a + 9) - rnd(b + 9)); // 섞인 순서로 나온다
    let moved = 0; const P = order.map((src, i) => { const k = kinds[src]; const slot = kinds.slice(0, src).filter(x => x === k).length; const go = k === 'r' || k === 'y' || (k === 'g' && slot < 8); return { k, i, slot, go, gi: go ? moved++ : -1 }; });
    const tentSlot = (k, s) => { if (k === 'k') return [MOR[0] - 22 + s * 22, MOR[1]]; const c = k === 'g' ? 9 : 6, t = TENT[k]; return [t[0] - 70 + (s % c) * (140 / (c - 1)), t[1] - (k === 'g' ? 22 : 10) + Math.floor(s / c) * 22]; };
    const hosSlot = g => [HO[0] - 56 + (g % 7) * 19, HO[1] - 8 + Math.floor(g / 7) * 19];
    function pos(p, t) { const t0 = .8 + p.i * .2, a = t - t0; if (a < 0) return null; const j = [(rnd(p.i) - .5) * 30, (rnd(p.i + 50) - .5) * 30];
      if (a < 3) { const q = along([[S[0] + j[0], S[1] + j[1]], [400, 420 + j[1] * .6], T], ez(a / 3)); return { x: q[0], y: q[1], c: 'w', st: 0 }; }
      const ts = tentSlot(p.k, p.slot); if (a < 5) { const u = ez((a - 3) / 2); return { x: lerp(T[0], ts[0], u), y: lerp(T[1], ts[1], u), c: p.k, st: 1, flash: 1 - (a - 3) / .7 }; }
      if (!p.go) return { x: ts[0], y: ts[1], c: p.k, st: 2 };
      const d = Math.max(t0 + 6, 11 + p.gi * .55), b = t - d; if (b < 0) return { x: ts[0], y: ts[1], c: p.k, st: 2 };
      if (b < 1.4) { const u = ez(b / 1.4); return { x: lerp(ts[0], A[0], u), y: lerp(ts[1], A[1], u), c: p.k, st: 3 }; }
      if (b < 4.6) { const q = along(ROAD, ez((b - 1.4) / 3.2)); return { x: q[0], y: q[1], c: p.k, st: 4, amb: 1 }; }
      const hs = hosSlot(p.gi), u = ez(cl((b - 4.6) / .8)); return { x: lerp(HO[0], hs[0], u), y: lerp(HO[1], hs[1], u), c: p.k, st: 5 }; }
    function draw(n, t, step, total) {
      const cv = n.querySelector('canvas'); if (!cv) return; const r = cv.getBoundingClientRect(); const dpr = Math.min(2, window.devicePixelRatio || 1); const w = Math.max(2, Math.round(r.width * dpr)), h = Math.max(2, Math.round(r.height * dpr)); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
      const g = cv.getContext('2d'); g.setTransform(w / W, 0, 0, h / H, 0, 0); g.clearRect(0, 0, W, H); const fix = step >= 5;
      const glow = (x, y, rad, col, a) => { const gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.globalAlpha = a; g.fillStyle = gr; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); g.globalAlpha = 1; };
      const path = p => { g.beginPath(); p.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); };
      const label = (s, x, y, col, sz) => { g.font = `700 ${sz || 24}px Pretendard, sans-serif`; g.textAlign = 'center'; g.fillStyle = col || '#9fb0c8'; g.fillText(s, x, y); };
      // 바닥 격자(원근)
      g.save(); g.globalAlpha = .1; g.strokeStyle = '#4dabf7'; g.lineWidth = 1; for (let i = 0; i <= 12; i++) { const y = 250 + Math.pow(i / 12, 1.6) * 460; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let i = -6; i <= 26; i++) { g.beginPath(); g.moveTo(960 + (i * 96 - 960) * .72, 250); g.lineTo(960 + (i * 96 - 960) * 1.5, 710); g.stroke(); } g.restore();
      // 길
      const road = (p, wd, col, dash) => { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; path(p); g.strokeStyle = '#0c1830'; g.lineWidth = wd; g.stroke(); path(p); g.strokeStyle = col; g.globalAlpha = .5; g.lineWidth = 2; g.setLineDash(dash || [16, 18]); g.lineDashOffset = -t * 40; g.shadowColor = col; g.shadowBlur = 12; g.stroke(); g.restore(); };
      road([S, T, [TENT.y[0] - 110, 420]], 46, COL.b); road([[TENT.y[0] + 110, 420], A], 46, COL.b); road(ROAD, 46, COL.b);
      if (step >= 2) road(BYP, 34, fix ? COL.g : COL.r, [6, 14]);
      // 사고현장
      const fl = .75 + .25 * Math.sin(t * 9) * Math.sin(t * 5.3); g.globalCompositeOperation = 'lighter'; glow(S[0], S[1], 190, 'rgba(255,110,40,.9)', .5 * fl); glow(S[0] - 30, S[1] - 20, 80, 'rgba(255,200,90,1)', .6 * fl); g.globalCompositeOperation = 'source-over';
      g.save(); g.translate(S[0] - 20, S[1] - 6); g.rotate(-.5); g.fillStyle = '#18243c'; g.strokeStyle = '#ff8a3d'; g.lineWidth = 2; g.beginPath(); g.roundRect(-78, -26, 156, 52, 10); g.fill(); g.stroke(); g.fillStyle = 'rgba(255,170,80,.75)'; for (let i = 0; i < 5; i++) g.fillRect(-64 + i * 27, -18, 18, 12); g.restore();
      g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 16; i++) { const u = (t * .22 + rnd(i + 200)) % 1; glow(S[0] - 70 + rnd(i + 3) * 140 + Math.sin(t + i) * 10, S[1] - u * 190, 5, 'rgba(255,170,70,1)', (1 - u) * .9); } g.globalCompositeOperation = 'source-over';
      label('사고현장', S[0], S[1] + 96, '#ffb37a');
      // 분류 문
      g.save(); g.strokeStyle = COL.o; g.lineWidth = 4; g.shadowColor = COL.o; g.shadowBlur = 22; g.beginPath(); g.moveTo(T[0], T[1] - 48); g.lineTo(T[0], T[1] + 48); g.stroke(); g.beginPath(); g.arc(T[0], T[1], 62 + 6 * Math.sin(t * 3), -1.1, 1.1); g.globalAlpha = .5; g.stroke(); g.restore(); label('분류', T[0], T[1] - 66, '#ffb37a');
      // 천막
      [['r', '긴급'], ['y', '응급'], ['g', '비응급']].forEach(([k, s]) => { const c = TENT[k]; g.save(); g.shadowColor = COL[k]; g.shadowBlur = 26; g.fillStyle = 'rgba(10,20,40,.85)'; g.strokeStyle = COL[k]; g.lineWidth = 2.5; g.beginPath(); g.roundRect(c[0] - 104, c[1] - 42, 208, 84, 14); g.fill(); g.stroke(); g.restore(); g.fillStyle = COL[k]; g.globalAlpha = .9; g.beginPath(); g.roundRect(c[0] - 104, c[1] - 42, 208, 9, [14, 14, 0, 0]); g.fill(); g.globalAlpha = 1; g.font = '800 24px Pretendard, sans-serif'; g.textAlign = 'left'; g.fillStyle = COL[k]; g.fillText(s, c[0] + 116, c[1] + 8); });
      label('임시의료소', TENT.r[0], TENT.r[1] - 58, '#dce4f0'); label('임시영안소 (따로)', MOR[0], MOR[1] - 26, '#8d97a8');
      // 구급차 집결지 · 병원
      g.save(); g.strokeStyle = COL.b; g.lineWidth = 2; g.setLineDash([8, 8]); g.beginPath(); g.roundRect(A[0] - 46, A[1] - 46, 92, 92, 12); g.stroke(); g.restore(); label('구급차 집결지', A[0], A[1] + 78);
      const hosp = (c, s, big) => { const bw = big ? 190 : 150, bh = big ? 120 : 92; g.save(); g.shadowColor = '#6fe0ff'; g.shadowBlur = 30; g.fillStyle = 'rgba(12,26,52,.92)'; g.strokeStyle = '#6fe0ff'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(c[0] - bw / 2, c[1] - bh / 2, bw, bh, 12); g.fill(); g.stroke(); g.restore(); g.fillStyle = '#6fe0ff'; g.globalAlpha = .5 + .3 * Math.sin(t * 2); g.fillRect(c[0] + bw / 2 - 34, c[1] - bh / 2 + 10, 8, 24); g.fillRect(c[0] + bw / 2 - 42, c[1] - bh / 2 + 18, 24, 8); g.globalAlpha = 1; label(s, c[0], c[1] - bh / 2 - 14, '#bfeaff'); };
      hosp(HO, '병원', 1); if (step >= 4) hosp(H2, '다른 병원');
      // 사람 47명
      let cnt = 0, mv = 0; const tally = { k: 0, r: 0, y: 0, g: 0 }; g.globalCompositeOperation = 'lighter';
      P.forEach(p => { const q = pos(p, t); if (!q) return; if (q.st >= 1) { cnt++; tally[p.k]++; } if (q.st >= 4) mv++; const col = COL[q.c];
        if (q.amb) { g.globalCompositeOperation = 'source-over'; g.fillStyle = '#f4f7fb'; g.beginPath(); g.roundRect(q.x - 17, q.y - 10, 34, 20, 6); g.fill(); g.globalCompositeOperation = 'lighter'; const bl = Math.sin(t * 14 + p.i) > 0; glow(q.x, q.y - 10, 26, bl ? 'rgba(255,60,60,1)' : 'rgba(70,140,255,1)', .95); glow(q.x + 30, q.y, 34, 'rgba(255,255,220,1)', .35); }
        glow(q.x, q.y, 20, col, .55); g.globalAlpha = 1; g.fillStyle = col; g.beginPath(); g.arc(q.x, q.y, 7, 0, 7); g.fill(); if (q.flash > 0) { g.strokeStyle = col; g.globalAlpha = q.flash; g.lineWidth = 3; g.beginPath(); g.arc(q.x, q.y, 10 + (1 - q.flash) * 26, 0, 7); g.stroke(); g.globalAlpha = 1; } });
      g.globalCompositeOperation = 'source-over';
      // 새는 곳 — 상황판이 못 보는 사람(빈 고리)
      const ghost = (x, y, col, a) => { g.save(); g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = 2.5; g.setLineDash([4, 4]); g.shadowColor = col; g.shadowBlur = 14; g.beginPath(); g.arc(x, y, 8, 0, 7); g.stroke(); g.restore(); };
      const drop = (x, y0, y1, col, on) => { if (!on) return; g.save(); g.strokeStyle = col; g.lineWidth = 3; g.setLineDash([3, 12]); g.lineCap = 'round'; g.lineDashOffset = -t * 46; g.shadowColor = col; g.shadowBlur = 16; g.beginPath(); g.moveTo(x, y0); g.lineTo(x, y1); g.stroke(); g.restore(); g.globalCompositeOperation = 'lighter'; glow(x, y0, 26 + 8 * Math.sin(t * 5), col, .8); g.globalCompositeOperation = 'source-over'; };
      const WAIT = [470, 640];
      if (step >= 1) { if (fix) { g.save(); g.strokeStyle = COL.g; g.lineWidth = 3; g.shadowColor = COL.g; g.shadowBlur = 24; g.fillStyle = 'rgba(20,60,36,.55)'; g.beginPath(); g.roundRect(WAIT[0] - 92, WAIT[1] - 40, 184, 80, 12); g.fill(); g.stroke(); g.restore(); label('비응급 대기구역', WAIT[0], WAIT[1] - 52, COL.g); }
        for (let k = 0; k < 9; k++) { const u = (t * .11 + k / 9) % 1; const q = fix ? along([[S[0] + 20, S[1] + 40], [330, 560], [WAIT[0] - 60 + (k % 5) * 30, WAIT[1] - 10 + (k % 2) * 22]], Math.min(1, u * 1.5)) : along([[S[0] + 20, S[1] + 40], [324, 560], [324, 728]], u); if (fix) { glow(q[0], q[1], 16, COL.g, .5); g.fillStyle = COL.g; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill(); } else ghost(q[0], q[1], COL.g, Math.sin(u * Math.PI)); }
        drop(324, 600, 730, fix ? COL.g : COL.r, !fix); }
      if (step >= 2) { for (let k = 0; k < 4; k++) { const u = (t * .07 + k / 4) % 1, q = along(BYP, u), q2 = along(BYP, u + .01), an = Math.atan2(q2[1] - q[1], q2[0] - q[0]); g.save(); g.translate(q[0], q[1]); g.rotate(an); g.globalAlpha = Math.min(1, Math.sin(u * Math.PI) * 4); g.fillStyle = '#243450'; g.strokeStyle = fix ? COL.g : '#ff9a9a'; g.lineWidth = 2; g.setLineDash(fix ? [] : [4, 4]); g.beginPath(); g.roundRect(-15, -9, 30, 18, 6); g.fill(); g.stroke(); g.globalCompositeOperation = 'lighter'; glow(22, 0, 30, 'rgba(255,240,190,1)', .5); g.restore(); }
        drop(748, 660, 730, COL.r, !fix); }
      if (step >= 3) { const u = (t * .16) % 1, q = along(ROAD, .12 + u * .7), mix = cl((u - .35) * 4); g.globalCompositeOperation = 'lighter'; glow(q[0], q[1] - 34, 30, mix > .5 ? 'rgba(160,170,190,1)' : 'rgba(255,80,80,1)', .9); g.globalCompositeOperation = 'source-over'; g.fillStyle = mix > .5 ? COL.k : COL.r; g.beginPath(); g.arc(q[0], q[1] - 34, 9, 0, 7); g.fill(); g.strokeStyle = fix ? COL.g : '#fff'; g.lineWidth = 2; g.globalAlpha = 1 - Math.abs(mix - .5) * 2; g.beginPath(); g.arc(q[0], q[1] - 34, 14 + mix * 20, 0, 7); g.stroke(); g.globalAlpha = 1; drop(1172, 450, 730, COL.r, !fix); }
      if (step >= 4) { for (let k = 0; k < 2; k++) { const u = (t * .13 + k / 2) % 1, q = along([HO, [1720, 440], H2], ez(u)); if (fix) { glow(q[0], q[1], 16, COL.b, .6); g.fillStyle = COL.b; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill(); } else ghost(q[0], q[1], '#bfeaff', Math.sin(u * Math.PI)); } drop(1700, 640, 730, COL.r, !fix); }
      // 고쳤을 때: 병원 → 상황판으로 확인 신호
      if (fix) { [[HO, 0], [H2, .5], [WAIT, .25]].forEach(([c, ph]) => { const u = (t * .3 + ph) % 1, q = along([c, [lerp(c[0], 1560, .5), 150], [1560, 200]], ez(u)); g.globalCompositeOperation = 'lighter'; glow(q[0], q[1], 22, COL.g, 1 - u * .5); g.globalCompositeOperation = 'source-over'; }); }
      // 상황판
      const bx = 1330, by = 52, bw = 462, bh = 172, warn = step >= 1 && !fix; g.save(); g.shadowColor = fix ? COL.g : warn ? COL.r : COL.b; g.shadowBlur = 30 + (warn ? 14 * Math.sin(t * 5) : 0); g.fillStyle = 'rgba(8,16,34,.94)'; g.strokeStyle = fix ? COL.g : warn ? COL.r : '#35507f'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(bx, by, bw, bh, 16); g.fill(); g.stroke(); g.restore();
      g.textAlign = 'left'; g.font = '700 24px Pretendard, sans-serif'; g.fillStyle = '#9fb0c8'; const hm = 5 + Math.round(15 * Math.min(1, cnt / Math.max(1, P.length))); g.fillText('상황판 · 14:' + String(hm).padStart(2, '0') + ' 기준', bx + 24, by + 40);
      g.font = '800 76px "JetBrains Mono", Pretendard, monospace'; g.fillStyle = '#fff'; g.shadowColor = '#fff'; g.shadowBlur = 18; g.fillText(String(cnt), bx + 24, by + 118); g.shadowBlur = 0; const nw = g.measureText(String(cnt)).width; g.font = '700 28px Pretendard, sans-serif'; g.fillStyle = '#dce4f0'; g.fillText('명', bx + 30 + nw, by + 116);
      g.font = '700 24px Pretendard, sans-serif'; let tx = bx + 24;[['k', '사망'], ['r', '긴급'], ['y', '응급'], ['g', '비응급']].forEach(([k, s]) => { const str = s + ' ' + tally[k]; g.fillStyle = COL[k]; g.fillText(str, tx, by + 154); tx += g.measureText(str).width + 16; });
      g.textAlign = 'right'; g.fillStyle = '#9fb0c8'; g.fillText('이송 ' + mv + ' · 미이송 ' + (cnt - mv), bx + bw - 22, by + 40);
      if (step >= 1) { g.font = '800 30px Pretendard, sans-serif'; g.fillStyle = fix ? COL.g : COL.r; g.shadowColor = g.fillStyle; g.shadowBlur = 16; g.globalAlpha = fix ? 1 : .65 + .35 * Math.sin(t * 5); g.fillText(fix ? '✓ 다시 맞춤' : '상황판 밖 ?', bx + bw - 22, by + 112); g.globalAlpha = 1; g.shadowBlur = 0; }
    }
    return {
      html() { return '<canvas class="wg-cv" style="position:absolute;inset:0;width:100%;height:100%;display:block"></canvas>'; },
      init(n) { const sl = n.closest('.ts-slide'); let t0 = 0, was = false; const loop = now => { if (!n.isConnected) return; const on = !!sl && sl.classList.contains('is-active'); if (on && !was) t0 = now; was = on; if (on) { draw(n, (now - t0) / 1000, n._st || 0, n._tt || 5); requestAnimationFrame(loop); } else setTimeout(() => requestAnimationFrame(loop), 400); }; requestAnimationFrame(loop); },
      sync(n, c, step, on, total) { n._st = step; n._tt = total; if (!n._init) { const go = () => draw(n, 60, 5, 5); go(); setTimeout(go, 300); } }
    };
  })();
  /* 살아 있는 장면 공통(2026-12-14): 1920×1080 좌표의 캔버스. 그 장이 열려 있을 때만 그리고, 클릭이 들어온 시각(n._at)으로 등장 모션을 준다 */
  const WGS = (() => {
    const W = 1920, H = 1080, COL = { k: '#8d97a8', r: '#ff4d4f', y: '#ffc53d', g: '#52d273', w: '#e8eefc', b: '#4dabf7', o: '#ff8a3d', c: '#6fe0ff' };
    const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }, lerp = (a, b, u) => a + (b - a) * u, cl = u => Math.max(0, Math.min(1, u)), ez = u => u * u * (3 - 2 * u), pop = u => { u = cl(u); return 1 + .25 * Math.sin(u * Math.PI) * (1 - u); };
    const along = (p, u) => { u = cl(u); let L = 0; const seg = []; for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); seg.push(d); L += d; } let s = u * L; for (let i = 0; i < seg.length; i++) { if (s <= seg[i] || i === seg.length - 1) { const k = seg[i] ? s / seg[i] : 0; return [lerp(p[i][0], p[i + 1][0], k), lerp(p[i][1], p[i + 1][1], k)]; } s -= seg[i]; } return p[0]; };
    function kit(n) { const cv = n.querySelector('canvas'); if (!cv) return null; const r = cv.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1), w = Math.max(2, Math.round(r.width * dpr)), h = Math.max(2, Math.round(r.height * dpr)); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } const g = cv.getContext('2d'); g.setTransform(w / W, 0, 0, h / H, 0, 0); g.clearRect(0, 0, W, H);
      const K = { g, lit(f) { g.globalCompositeOperation = 'lighter'; f(); g.globalCompositeOperation = 'source-over'; },
        glow(x, y, rad, col, a) { const gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.globalAlpha = a; g.fillStyle = gr; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); g.globalAlpha = 1; },
        path(p) { g.beginPath(); p.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); },
        text(s, x, y, col, sz, wt, al) { g.font = `${wt || 700} ${sz || 24}px Pretendard, sans-serif`; g.textAlign = al || 'center'; g.fillStyle = col || '#9fb0c8'; g.fillText(s, x, y); },
        flow(p, col, t, wd, a) { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; K.path(p); g.strokeStyle = col; g.globalAlpha = a == null ? .9 : a; g.lineWidth = wd || 4; g.setLineDash([14, 16]); g.lineDashOffset = -t * 60; g.shadowColor = col; g.shadowBlur = 16; g.stroke(); g.restore(); },
        box(x, y, w2, h2, col, fill, a, dash) { g.save(); g.globalAlpha = a == null ? 1 : a; g.shadowColor = col; g.shadowBlur = 24; g.fillStyle = fill || 'rgba(10,20,40,.88)'; g.strokeStyle = col; g.lineWidth = 2.5; if (dash) g.setLineDash(dash); g.beginPath(); g.roundRect(x - w2 / 2, y - h2 / 2, w2, h2, 14); g.fill(); g.stroke(); g.restore(); },
        dot(x, y, col, a, rad) { g.globalAlpha = a == null ? 1 : a; K.lit(() => K.glow(x, y, (rad || 7) * 3, col, .55 * (a == null ? 1 : a))); g.globalAlpha = a == null ? 1 : a; g.fillStyle = col; g.beginPath(); g.arc(x, y, rad || 7, 0, 7); g.fill(); g.globalAlpha = 1; },
        /* 3D 구급차 그림(media/mci-amb3d.png, 3D 아이콘 레퍼런스 icon-06에서 오림) — 그림을 못 불러오면 평면 구급차로 그린다. dir < 0 이면 왼쪽을 본다 */
        amb3d(x, y, t, i, a, dir) { const im = WGS.AMB3D || (WGS.AMB3D = Object.assign(new Image(), { src: 'media/mci-amb3d.png' })); if (!im.complete || !im.naturalWidth) return K.amb(x, y, t, i, a); const w = 72, h = w * im.naturalHeight / im.naturalWidth; g.save(); g.globalAlpha = a == null ? 1 : a; g.translate(x, y); if (dir < 0) g.scale(-1, 1); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 10; g.shadowOffsetY = 4; g.drawImage(im, -w / 2, -h / 2, w, h); g.restore(); K.lit(() => { K.glow(x + (dir < 0 ? 8 : -8), y - h / 2 + 4, 26, Math.sin(t * 14 + i * 2) > 0 ? 'rgba(255,60,60,1)' : 'rgba(70,140,255,1)', .8 * (a == null ? 1 : a)); }); g.globalAlpha = 1; },
        amb(x, y, t, i, a) { g.globalAlpha = a == null ? 1 : a; g.fillStyle = '#f4f7fb'; g.beginPath(); g.roundRect(x - 19, y - 11, 38, 22, 6); g.fill(); g.fillStyle = '#e03131'; g.fillRect(x - 4, y - 6, 8, 12); g.fillRect(x - 8, y - 2, 16, 4); K.lit(() => { K.glow(x, y - 11, 28, Math.sin(t * 14 + i * 2) > 0 ? 'rgba(255,60,60,1)' : 'rgba(70,140,255,1)', .95 * (a == null ? 1 : a)); }); g.globalAlpha = 1; },
        fire(x, y, t) { const fl = .75 + .25 * Math.sin(t * 9) * Math.sin(t * 5.3); K.lit(() => { K.glow(x, y, 190, 'rgba(255,110,40,.9)', .5 * fl); K.glow(x - 30, y - 20, 80, 'rgba(255,200,90,1)', .6 * fl); }); g.save(); g.translate(x - 20, y - 6); g.rotate(-.5); g.fillStyle = '#18243c'; g.strokeStyle = '#ff8a3d'; g.lineWidth = 2; g.beginPath(); g.roundRect(-78, -26, 156, 52, 10); g.fill(); g.stroke(); g.fillStyle = 'rgba(255,170,80,.75)'; for (let i = 0; i < 5; i++) g.fillRect(-64 + i * 27, -18, 18, 12); g.restore(); K.lit(() => { for (let i = 0; i < 14; i++) { const u = (t * .22 + rnd(i + 200)) % 1; K.glow(x - 70 + rnd(i + 3) * 140 + Math.sin(t + i) * 10, y - u * 180, 5, 'rgba(255,170,70,1)', (1 - u) * .9); } }); },
        grid(y0, y1) { g.save(); g.globalAlpha = .1; g.strokeStyle = '#4dabf7'; g.lineWidth = 1; for (let i = 0; i <= 12; i++) { const y = y0 + Math.pow(i / 12, 1.6) * (y1 - y0); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let i = -6; i <= 26; i++) { g.beginPath(); g.moveTo(960 + (i * 96 - 960) * .72, y0); g.lineTo(960 + (i * 96 - 960) * 1.5, y1); g.stroke(); } g.restore(); } };
      return K; }
    const kind = (draw, total) => ({
      html() { return '<canvas class="wg-cv" style="position:absolute;inset:0;width:100%;height:100%;display:block"></canvas>'; },
      init(n) { const sl = n.closest('.ts-slide'); let t0 = 0, was = false; n._at = {}; const loop = now => { if (!n.isConnected) return; const on = !!sl && sl.classList.contains('is-active'); if (on && !was) { t0 = now; n._at = {}; for (let k = 1; k <= (n._st || 0); k++) n._at[k] = now - 9e4; } was = on; if (on) { const K = kit(n); if (K) draw(K, (now - t0) / 1000, n._st || 0, k => n._at[k] ? (now - n._at[k]) / 1000 : (k <= (n._st || 0) ? 99 : -1)); requestAnimationFrame(loop); } else setTimeout(() => requestAnimationFrame(loop), 400); }; requestAnimationFrame(loop); },
      sync(n, c, step) { if (n._at) { for (let k = (n._st || 0) + 1; k <= step; k++) n._at[k] = performance.now(); for (const k in n._at) if (+k > step) delete n._at[k]; } n._st = step; if (!n._init) { const go = () => { const K = kit(n); if (K) draw(K, 60, total, () => 99); }; go(); setTimeout(go, 300); } }
    });
    return { W, H, COL, rnd, lerp, cl, ez, pop, along, kind };
  })();
  /* mciplace: 임시의료소 배치 — 클릭 1 환자집결지 · 2 임시의료소(분류 → 응급처치 → 이송) · 3 구급차 집결지 · 비응급 대기구역 · 임시영안소와 두 동선 */
  WG.mciplace = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, along, pop, rnd } = WGS;
    const S = [250, 500], G = [530, 500], B = [[750, 500, '분류반', '#e03131'], [900, 500, '응급처치반', '#4c6ea8'], [1050, 500, '이송반', '#2f9e44']], LOAD = [1150, 500], AW = [1290, 690], OUT = [1470, 500], WZ = [770, 730], MO = [1010, 730];
    K.grid(270, 860); K.fire(S[0], S[1], t); K.text('사고현장', S[0], S[1] + 96, '#ffb37a');
    g.save(); g.strokeStyle = COL.r; g.lineWidth = 3; g.setLineDash([14, 12]); g.lineDashOffset = t * 20; g.shadowColor = COL.r; g.shadowBlur = 14; g.globalAlpha = .75 + .2 * Math.sin(t * 2); g.beginPath(); g.ellipse(S[0], S[1], 185, 170, 0, 0, 7); g.stroke(); g.restore(); K.text('1차 통제선', S[0], S[1] - 184, '#ff9a9a');
    const a1 = cl(since(1) / .7), a2 = cl(since(2) / .7), a3 = cl(since(3) / .7);
    if (a1 > 0) { K.flow([[S[0] + 90, S[1]], [G[0] - 75, G[1]]], COL.b, t, 4, a1); K.box(G[0], G[1], 140 * pop(since(1) / .7), 120, COL.b, null, a1); g.globalAlpha = a1; K.text('환자집결지', G[0], G[1] + 88, '#dce4f0'); g.globalAlpha = 1; }
    if (a2 > 0) { K.flow([[G[0] + 72, G[1]], [B[0][0] - 76, 500]], COL.b, t, 4, a2); K.box(900, 500, 480, 190, '#6f8fc9', 'rgba(16,30,58,.9)', a2); g.globalAlpha = a2; K.text('임시의료소', 900, 380, '#fff', 28, 800); g.globalAlpha = 1;
      B.forEach((b, i) => { const a = cl((since(2) - .25 - i * .25) / .5); if (a <= 0) return; g.save(); g.globalAlpha = a; g.shadowColor = b[3]; g.shadowBlur = 22; g.fillStyle = b[3]; g.beginPath(); g.roundRect(b[0] - 68, b[1] - 76, 136, 152, 12); g.fill(); g.restore(); g.globalAlpha = a; K.text(b[2], b[0], b[1] + 9, '#fff', 24, 800); g.globalAlpha = 1; if (i < 2) { g.globalAlpha = a; K.text('›', b[0] + 75, b[1] + 10, '#fff', 34, 800); g.globalAlpha = 1; } }); }
    if (a3 > 0) { const IN = [[1500, 690], AW, [1210, 610], LOAD, [1300, 500], OUT]; K.flow(IN, COL.o, t, 4, a3 * .9); K.box(AW[0], AW[1], 170 * pop(since(3) / .7), 96, COL.o, null, a3, [8, 8]); g.globalAlpha = a3; K.text('구급차 집결지', AW[0], AW[1] + 80, '#ffb37a'); K.text('병원 →', OUT[0] - 20, OUT[1] - 26, '#ffb37a'); g.globalAlpha = 1;
      const b3 = cl((since(3) - .4) / .6), c3 = cl((since(3) - .7) / .6); K.box(WZ[0], WZ[1], 210, 96, COL.g, 'rgba(20,60,36,.6)', b3); g.globalAlpha = b3; K.text('비응급 대기구역', WZ[0], WZ[1] + 80, COL.g); g.globalAlpha = 1; K.box(MO[0], MO[1], 210, 96, COL.k, 'rgba(40,46,58,.7)', c3); g.globalAlpha = c3; K.text('임시영안소 (별도)', MO[0], MO[1] + 80, '#aab4c4'); g.globalAlpha = 1;
      for (let k = 0; k < 3; k++) { const u = (t * .075 + k / 3) % 1, q = along(IN, u), q2 = along(IN, Math.min(1, u + .01)); K.amb3d(q[0], q[1], t, k, Math.min(1, Math.sin(u * Math.PI) * 5) * a3, q2[0] - q[0]); }
      g.globalAlpha = a3; g.save(); g.strokeStyle = COL.b; g.lineWidth = 5; g.shadowColor = COL.b; g.shadowBlur = 12; g.beginPath(); g.moveTo(128, 838); g.lineTo(188, 838); g.stroke(); g.strokeStyle = COL.o; g.shadowColor = COL.o; g.beginPath(); g.moveTo(360, 838); g.lineTo(420, 838); g.stroke(); g.restore(); K.text('환자 동선', 200, 847, '#dce4f0', 24, 700, 'left'); K.text('구급차 동선', 432, 847, '#dce4f0', 24, 700, 'left'); g.globalAlpha = 1; }
    // 사람
    for (let k = 0; k < 16; k++) { const u = (t * .055 + k / 16) % 1, j = (rnd(k) - .5) * 26, fade = Math.min(1, Math.sin(u * Math.PI) * 6); let q, col = COL.w;
      if (step < 1) { q = [S[0] + 60 + rnd(k + 7) * 80 + Math.sin(t * .8 + k) * 8, S[1] - 60 + rnd(k + 3) * 130 + Math.cos(t * .7 + k) * 8]; K.dot(q[0], q[1], col, .85, 6); continue; }
      if (step < 2) { const v = Math.min(1, u * 1.6); q = along([[S[0] + 70, S[1] + j], [G[0] - 40 + (k % 4) * 26, G[1] - 30 + (k % 3) * 28]], ez(v)); K.dot(q[0], q[1], col, fade, 6); continue; }
      const grn = step >= 3 && k % 4 === 1, gry = step >= 3 && k === 6;
      const p = grn ? [[S[0] + 70, S[1] + j], G, [B[0][0], 500], [B[0][0], 620], [WZ[0] - 70 + (k % 5) * 32, WZ[1] - 14 + (k % 2) * 26]] : gry ? [[S[0] + 70, S[1] + j], G, [B[0][0], 500], [B[0][0] + 60, 640], [MO[0] - 40, MO[1]]] : [[S[0] + 70, S[1] + j], G, [B[0][0], 500 + j * .6], [B[1][0], 500 + j * .6], [B[2][0], 500 + j * .6], step >= 3 ? LOAD : [B[2][0] + 20, 500 + j]];
      q = along(p, grn || gry ? Math.min(1, u * 1.3) : u); if (q[0] > B[0][0] - 20) col = grn ? COL.g : gry ? COL.k : [COL.r, COL.y, COL.y, COL.r][k % 4]; K.dot(q[0], q[1], col, fade, 6); }
  }, 5);
  /* mcifirst5: 첫 5분 — 지휘 화면 위에 C · R · A · P · T 가 한 클릭씩 쌓인다(시간 배분은 강사 권장안) */
  WG.mcifirst5 = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, along, pop, rnd } = WGS; const X0 = 800, X1 = 1792, Y0 = 250, Y1 = 912;
    g.save(); g.shadowColor = COL.b; g.shadowBlur = 30; g.fillStyle = 'rgba(6,14,30,.86)'; g.strokeStyle = '#35507f'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(X0, Y0, X1 - X0, Y1 - Y0, 20); g.fill(); g.stroke(); g.clip(); g.globalAlpha = .13; g.strokeStyle = COL.b; g.lineWidth = 1; g.shadowBlur = 0; for (let x = X0; x < X1; x += 62) { g.beginPath(); g.moveTo(x, Y0); g.lineTo(x, Y1); g.stroke(); } for (let y = Y0; y < Y1; y += 62) { g.beginPath(); g.moveTo(X0, y); g.lineTo(X1, y); g.stroke(); }
    g.globalAlpha = .18; const sy = Y0 + ((t * 90) % (Y1 - Y0)); const lg = g.createLinearGradient(0, sy - 80, 0, sy); lg.addColorStop(0, 'rgba(77,171,247,0)'); lg.addColorStop(1, 'rgba(77,171,247,1)'); g.fillStyle = lg; g.fillRect(X0, sy - 80, X1 - X0, 80); g.restore();
    // 5분 눈금
    const bx = X0 + 40, bw = X1 - X0 - 80, by = Y0 + 62; for (let i = 0; i < 5; i++) { const on = step > i, cur = step === i + 1, x = bx + i * bw / 5; g.save(); g.fillStyle = on ? COL.o : '#1b2d4f'; if (on) { g.shadowColor = COL.o; g.shadowBlur = cur ? 22 + 10 * Math.sin(t * 5) : 10; } g.globalAlpha = on ? (cur ? 1 : .7) : 1; g.beginPath(); g.roundRect(x + 4, by, bw / 5 - 8, 12, 6); g.fill(); g.restore(); K.text(i + '~' + (i + 1) + '분', x + bw / 10, by - 14, on ? '#ffd2b0' : '#6f819e', 24, 700); }
    const SI = [1040, 660], CP = [880, 836], PIN = [[1250, 640, '환자집결지', COL.b], [1430, 610, '임시의료소', COL.o], [1620, 650, '구급차 집결지', COL.c]];
    K.fire(SI[0], SI[1], t); g.fillStyle = '#243450'; g.strokeStyle = COL.w; g.lineWidth = 2; g.beginPath(); g.roundRect(CP[0] - 30, CP[1] - 16, 60, 32, 8); g.fill(); g.stroke(); g.beginPath(); g.moveTo(CP[0] + 16, CP[1] - 16); g.lineTo(CP[0] + 16, CP[1] - 46); g.stroke(); K.text('지휘', CP[0], CP[1] + 48, '#dce4f0');
    if (step >= 1) { for (let k = 0; k < 3; k++) { const u = (t * .5 + k / 3) % 1; g.save(); g.strokeStyle = COL.o; g.lineWidth = 3; g.globalAlpha = (1 - u) * (step === 1 ? 1 : .45); g.shadowColor = COL.o; g.shadowBlur = 14; g.beginPath(); g.arc(CP[0] + 16, CP[1] - 46, 14 + u * (step === 1 ? 150 : 70), -2.6, -.5); g.stroke(); g.restore(); }
      [[X1 - 40, 420], [X1 - 40, 800], [1300, Y1 - 30]].forEach((s, k) => { const a = cl(since(1) / .6 - k * .3); if (a <= 0) return; const u = step === 1 ? (t * .12 + k / 3) % 1 : 1, tg = [SI[0] + 150 + k * 20, SI[1] - 30 + k * 40]; g.save(); g.globalAlpha = a * .6; g.strokeStyle = COL.w; g.setLineDash([4, 10]); g.lineWidth = 2; g.beginPath(); g.moveTo(s[0], s[1]); g.lineTo(tg[0], tg[1]); g.stroke(); g.restore(); if (step === 1) { const q = [WGS.lerp(s[0], tg[0], u * .6), WGS.lerp(s[1], tg[1], u * .6)]; K.amb(q[0], q[1], t, k, a); } }); }
    if (step >= 2) { const a = cl(since(2) / .6); if (step === 2) { const an = t * 1.6; g.save(); g.globalAlpha = .28; g.fillStyle = COL.c; g.beginPath(); g.moveTo(SI[0], SI[1]); g.arc(SI[0], SI[1], 230, an, an + .7); g.closePath(); g.fill(); g.restore(); }
      [['위치', -150, -150], ['유형', 30, -190], ['보이는 사상자', -40, 150], ['위험요소', 170, -110]].forEach((x, i) => { const b = cl(since(2) / .4 - i * .5); if (b <= 0) return; const px = SI[0] + x[1], py = SI[1] + x[2]; g.save(); g.globalAlpha = b * (step === 2 ? 1 : .55); g.strokeStyle = COL.c; g.lineWidth = 1.5; g.beginPath(); g.moveTo(SI[0] + x[1] * .25, SI[1] + x[2] * .25); g.lineTo(px, py + (x[2] > 0 ? -20 : 14)); g.stroke(); g.font = '700 24px Pretendard, sans-serif'; const tw = g.measureText(x[0]).width + 28; g.shadowColor = COL.c; g.shadowBlur = 14; g.fillStyle = 'rgba(8,24,44,.95)'; g.beginPath(); g.roundRect(px - tw / 2, py - 20, tw, 40, 10); g.fill(); g.stroke(); g.restore(); g.globalAlpha = b * (step === 2 ? 1 : .55); K.text(x[0], px, py + 9, '#d6f4ff'); g.globalAlpha = 1; }); }
    if (step >= 3) { ['구급대', '신속대응반', 'DMAT', '경찰'].forEach((s, i) => { const b = ez(cl(since(3) / .5 - i * .45)); if (b <= 0) return; const x = 1090 + i * 180, y = 852 + (1 - b) * 80, ok = since(3) > .9 + i * .45; g.save(); g.globalAlpha = b * (step === 3 ? 1 : .6); g.shadowColor = ok ? COL.g : COL.w; g.shadowBlur = 16; g.fillStyle = 'rgba(10,22,44,.95)'; g.strokeStyle = ok ? COL.g : '#8aa0c4'; g.lineWidth = 2; g.beginPath(); g.roundRect(x - 84, y - 24, 168, 48, 12); g.fill(); g.stroke(); g.restore(); g.globalAlpha = b * (step === 3 ? 1 : .6); K.text((ok ? '✓ ' : '') + s, x, y + 9, ok ? '#bff3cc' : '#dce4f0'); g.globalAlpha = 1; }); }
    if (step >= 4) { const pts = [[SI[0] + 90, SI[1]]].concat(PIN.map(p => [p[0], p[1]])); K.flow(pts, COL.b, t, 3, cl(since(4) - .8) * .8);
      PIN.forEach((p, i) => { const u = cl(since(4) / .45 - i * .6); if (u <= 0) return; const dy = (1 - ez(u)) * -160 + (u >= 1 ? 0 : 0), y = p[1] + dy, s = pop(u); g.save(); g.translate(p[0], y); g.scale(s, s); g.shadowColor = p[3]; g.shadowBlur = 22; g.fillStyle = p[3]; g.beginPath(); g.arc(0, -34, 20, Math.PI, 0); g.lineTo(0, 0); g.closePath(); g.fill(); g.fillStyle = '#071226'; g.beginPath(); g.arc(0, -34, 8, 0, 7); g.fill(); g.restore(); if (u >= 1) { const rp = (t * .7 + i * .3) % 1; g.save(); g.strokeStyle = p[3]; g.globalAlpha = 1 - rp; g.lineWidth = 2; g.beginPath(); g.ellipse(p[0], p[1], 10 + rp * 40, 4 + rp * 14, 0, 0, 7); g.stroke(); g.restore(); } g.globalAlpha = u; K.text(p[2], p[0], p[1] + 44, '#fff', 24, 800); g.globalAlpha = 1; }); }
    if (step >= 5) { const P2 = PIN[1], a = cl(since(5) / .6), cols = [COL.r, COL.y, COL.g, COL.g, COL.y, COL.g, COL.r, COL.g, COL.g, COL.y]; cols.forEach((c, i) => { const b = cl(since(5) / .3 - i * .35); const x = P2[0] - 90 + (i % 5) * 45, y = P2[1] - 150 + Math.floor(i / 5) * 38; K.dot(x, y, b > 0 ? c : COL.w, a, 9); if (b > 0 && b < 1) { g.save(); g.strokeStyle = c; g.globalAlpha = 1 - b; g.lineWidth = 3; g.beginPath(); g.arc(x, y, 10 + b * 22, 0, 7); g.stroke(); g.restore(); } });
      const b = cl((since(5) - 1.2) / .6); if (b > 0) { g.save(); g.globalAlpha = b; g.shadowColor = COL.o; g.shadowBlur = 22 + 8 * Math.sin(t * 4); g.fillStyle = COL.o; g.beginPath(); g.roundRect(P2[0] - 150, P2[1] - 250, 300, 52, 14); g.fill(); g.restore(); g.globalAlpha = b; K.text('기준 시각 + 첫 숫자', P2[0], P2[1] - 215, '#0a1426', 26, 800); g.globalAlpha = 1; } }
  }, 6);
  /* tjlines: 통제선 — 처음엔 선이 없어 사람이 현장까지 밀려든다. 클릭 1 제2통제선(경찰) · 2 제1통제선(통제단장) · 3 두 선 사이의 시설 · 4 출입증 */
  WG.tjlines = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, rnd, lerp, pop } = WGS; const C = [560, 590], R2 = [430, 268], R1 = [172, 106];
    K.grid(300, 900); const on = (p, k) => [C[0] + Math.cos(k) * p[0], C[1] + Math.sin(k) * p[1]];
    const ring = (R, col, a, lw) => { if (a <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = lw; g.setLineDash([18, 12]); g.lineDashOffset = -t * 26; g.shadowColor = col; g.shadowBlur = 20 + 8 * Math.sin(t * 3); g.beginPath(); g.ellipse(C[0], C[1], R[0], R[1], 0, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * ez(a)); g.stroke(); g.globalAlpha = .07 * a; g.fillStyle = col; g.setLineDash([]); g.beginPath(); g.ellipse(C[0], C[1], R[0], R[1], 0, 0, 7); g.fill(); g.restore(); };
    const a1 = cl(since(1) / 1.2), a2 = cl(since(2) / 1.2), a3 = cl(since(3) / .6), a4 = cl(since(4) / .6);
    ring(R2, COL.b, a1, 5); ring(R1, COL.o, a2, 5);
    g.save(); g.translate(C[0] + 20, C[1] - 10); g.scale(.62, .62); g.translate(-C[0] - 20, -C[1] + 10); K.fire(C[0] + 20, C[1] - 10, t); g.restore(); K.text('재난현장', C[0], C[1] + 70, '#ffb37a', 30, 800);
    if (a1 > 0) { g.globalAlpha = a1; K.text('제2통제선 · 경찰관서장', C[0], C[1] - R2[1] - 22, '#a9d6ff', 26, 800); g.globalAlpha = 1; for (let k = 0; k < 4; k++) { const an = k * 1.571 + .5 + Math.sin(t * .3 + k) * .12, q = on([R2[0] + 6, R2[1] + 6], an), a = cl(since(1) / .5 - .4 - k * .3); if (a <= 0) continue; g.globalAlpha = a; g.fillStyle = '#16233f'; g.strokeStyle = COL.b; g.lineWidth = 2; g.beginPath(); g.roundRect(q[0] - 19, q[1] - 11, 38, 22, 6); g.fill(); g.stroke(); K.lit(() => K.glow(q[0], q[1] - 11, 30, Math.sin(t * 12 + k) > 0 ? 'rgba(70,140,255,1)' : 'rgba(255,70,70,1)', .9 * a)); g.globalAlpha = 1; } }
    if (a2 > 0) { g.globalAlpha = a2; K.text('제1통제선 · 통제단장', C[0], C[1] + R1[1] + 38, '#ffc9a3', 24, 800); g.globalAlpha = 1; }
    // 구경하는 사람 · 관계없는 차 — 선이 없으면 현장까지, 제2통제선이 서면 거기서 멈춘다
    for (let k = 0; k < 22; k++) { const an = k / 22 * 6.283 + rnd(k) * .2, ph = (t * (.09 + rnd(k + 5) * .05) + rnd(k + 9)) % 1, sw = .5 - .5 * Math.cos(ph * 6.283); const far = 1.42, near = step >= 1 ? lerp(.22 + rnd(k) * .4, 1.07, ez(a1)) : .22 + rnd(k) * .4; const r = lerp(far, near, sw), q = on([R2[0] * r, R2[1] * r], an); if (q[1] < 290 || q[1] > 930 || q[0] > 1060) continue; K.dot(q[0], q[1], '#c9d2e3', .8, 5); if (step >= 1 && a1 >= 1 && sw > .9) { g.save(); g.strokeStyle = COL.b; g.globalAlpha = (sw - .9) * 8; g.lineWidth = 2; g.beginPath(); g.arc(q[0], q[1], 12, 0, 7); g.stroke(); g.restore(); } }
    // 지원 인력(파랑) — 제1통제선이 서면 그 밖에서 멈춘다 · 직접 참여 인력(주황)은 안에서 움직인다
    for (let k = 0; k < 8; k++) { const an = k / 8 * 6.283 + .4, ph = (t * .12 + k / 8) % 1, sw = .5 - .5 * Math.cos(ph * 6.283), near = step >= 2 ? lerp(.5, 1.28, ez(a2)) : .5, r = lerp(2.1, near, sw), q = on([R1[0] * r, R1[1] * r], an); K.dot(q[0], q[1], COL.b, step >= 1 ? .95 : .5, 6); }
    for (let k = 0; k < 7; k++) { const an = t * .5 * (k % 2 ? 1 : -1) + k, r = .5 + .3 * Math.sin(t * .7 + k * 2), q = on([R1[0] * r, R1[1] * r], an); K.dot(q[0], q[1], COL.o, 1, 7); }
    // 구급차 길 — 제2통제선에 열어 둔 출동로
    if (a1 >= 1) { const u = (t * .1) % 1, v = u < .5 ? ez(u * 2) : ez(2 - u * 2), x = lerp(1050, C[0] + R1[0] + 60, v), y = C[1] - 150 + v * 60; K.amb(x, y, t, 0, 1); }
    // 두 선 사이의 시설
    if (a3 > 0) { [['현장지휘소', 286, 478, COL.o], ['지원기관 지휘소', 250, 590, COL.b], ['자원대기소', 290, 702, COL.b], ['현장(임시)응급의료소', 800, 448, COL.g], ['임시영안소', 852, 690, COL.k], ['언론 브리핑', 560, 802, COL.c]].forEach((f, i) => { const a = cl(since(3) / .45 - i * .35); if (a <= 0) return; g.font = '700 24px Pretendard, sans-serif'; const w = g.measureText(f[0]).width + 30, s = pop(a); g.save(); g.translate(f[1], f[2]); g.scale(s, s); g.globalAlpha = a; g.shadowColor = f[3]; g.shadowBlur = 18; g.fillStyle = 'rgba(8,18,38,.95)'; g.strokeStyle = f[3]; g.lineWidth = 2; g.beginPath(); g.roundRect(-w / 2, -24, w, 48, 12); g.fill(); g.stroke(); g.restore(); g.globalAlpha = a; K.text(f[0], f[1], f[2] + 9, '#fff'); g.globalAlpha = 1; }); }
    // 출입증 — 초록 표를 단 사람만 제1통제선을 지난다
    if (a4 > 0) { const gate = on(R1, Math.PI * .65); K.lit(() => K.glow(gate[0], gate[1], 46 + 8 * Math.sin(t * 5), 'rgba(82,210,115,1)', .7 * a4)); for (let k = 0; k < 3; k++) { const u = (t * .16 + k / 3) % 1, v = u < .5 ? ez(u * 2) : ez(2 - u * 2), q = [lerp(gate[0] - 130, gate[0] + 70, v), lerp(gate[1] + 60, gate[1] - 20, v)]; K.dot(q[0], q[1], '#fff', a4, 6); g.save(); g.globalAlpha = a4; g.fillStyle = COL.g; g.shadowColor = COL.g; g.shadowBlur = 12; g.beginPath(); g.roundRect(q[0] + 6, q[1] - 16, 14, 10, 3); g.fill(); g.restore(); } g.globalAlpha = a4; K.text('출입증', gate[0] - 96, gate[1] + 104, COL.g, 24, 800); g.globalAlpha = 1; }
  }, 5);
  /* tjladder: 지휘권 — 지휘관이 한 명씩 도착한다. 표식(현장지휘관)은 도착만으로는 넘어가지 않고, 3번(소방서장)은 '지휘권 선언' 뒤에 넘어간다. 4 = 선언 전 상급자문관, 5 = 필요 시, 6 = 생략 · 우회 */
  WG.tjladder = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, lerp, pop } = WGS; const X = i => 293 + i * 333.5, Y = i => 452 - i * 14;
    K.grid(270, 560);
    g.save(); g.strokeStyle = '#35507f'; g.lineWidth = 3; g.setLineDash([2, 12]); g.lineCap = 'round'; g.beginPath(); g.moveTo(X(0), Y(0) + 62); g.lineTo(X(4), Y(4) + 62); g.stroke(); g.restore();
    const dec = step >= 3 ? cl((since(3) - 1.5) / .9) : 0; // 3번의 선언 뒤 이동
    const hold = step <= 0 ? -1 : step === 1 ? 0 : step === 2 ? 1 : 2, mv = step === 1 ? cl(since(1) / .8) : step === 2 ? cl((since(2) - .5) / .8) : step >= 3 ? dec : 0, from = step === 1 ? -1 : step === 2 ? 0 : 1;
    const fig = (i, a, st) => { const x = X(i), y = Y(i) + (1 - ez(a)) * -90, col = st === 'on' ? COL.o : st === 'adv' ? COL.c : st === 'opt' ? '#8aa0c4' : '#6f8fc9'; g.save(); g.globalAlpha = a * (st === 'opt' ? .7 : 1); if (st === 'on') K.lit(() => K.glow(x, y, 120, 'rgba(255,138,61,1)', .35 + .1 * Math.sin(t * 4))); g.shadowColor = col; g.shadowBlur = st === 'on' ? 30 : 14; g.fillStyle = st === 'on' ? '#3a1e08' : 'rgba(10,22,44,.95)'; g.strokeStyle = col; g.lineWidth = 3; if (st === 'opt') g.setLineDash([7, 7]);
      g.beginPath(); g.roundRect(x - 40, y + 8, 80, 52, [26, 26, 10, 10]); g.fill(); g.stroke(); g.beginPath(); g.arc(x, y - 18, 24, 0, 7); g.fill(); g.stroke(); g.setLineDash([]); g.beginPath(); g.arc(x, y - 22, 26, Math.PI, 0); g.lineTo(x + 32, y - 20); g.lineTo(x - 32, y - 20); g.closePath(); g.fillStyle = col; g.fill(); g.restore(); g.globalAlpha = a; K.text(String(i + 1), x, y + 46, st === 'on' ? '#ffd2b0' : '#dce4f0', 26, 800); g.globalAlpha = 1; };
    const chip = (s, x, y, col, a, ink) => { if (a <= 0) return; g.font = '800 24px Pretendard, sans-serif'; const w = g.measureText(s).width + 30; g.save(); g.globalAlpha = a; g.shadowColor = col; g.shadowBlur = 18; g.fillStyle = ink ? col : 'rgba(8,18,38,.95)'; g.strokeStyle = col; g.lineWidth = 2; g.beginPath(); g.roundRect(x - w / 2, y - 22, w, 44, 12); g.fill(); g.stroke(); g.restore(); g.globalAlpha = a; K.text(s, x, y + 9, ink ? '#0a1426' : '#fff', 24, 800); g.globalAlpha = 1; };
    for (let i = 0; i < 5; i++) { if (step < i + 1) continue; const a = cl(since(i + 1) / .7); const cur = (i === hold && mv >= 1) || (i === from && mv < 1 && step >= 2); fig(i, a, cur ? 'on' : i === 3 ? 'adv' : i === 4 ? 'opt' : 'off'); }
    // 표식(현장지휘관)
    if (hold >= 0) { const a = from < 0 ? [X(0), Y(0) - 220] : [X(from), Y(from) - 96], b = [X(hold), Y(hold) - 96], u = ez(mv), x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u) - Math.sin(u * Math.PI) * 70; K.lit(() => { K.glow(x, y, 70 + 10 * Math.sin(t * 5), 'rgba(255,170,80,1)', .8); for (let k = 1; k < 6 && mv > 0 && mv < 1; k++) { const v = ez(cl(mv - k * .04)); K.glow(lerp(a[0], b[0], v), lerp(a[1], b[1], v) - Math.sin(v * Math.PI) * 70, 26, 'rgba(255,170,80,1)', .5 - k * .07); } }); g.save(); g.translate(x, y); g.rotate(Math.sin(t * 2) * .08); g.fillStyle = '#ffd08a'; g.strokeStyle = '#fff'; g.lineWidth = 2; g.shadowColor = COL.o; g.shadowBlur = 24; g.beginPath(); for (let k = 0; k < 10; k++) { const r = k % 2 ? 11 : 25, an = -Math.PI / 2 + k * Math.PI / 5; g.lineTo(Math.cos(an) * r, Math.sin(an) * r); } g.closePath(); g.fill(); g.stroke(); g.restore(); chip('현장지휘관', x, y - 52, COL.o, 1, 1); }
    if (step >= 3) { const w = since(3); if (w < 1.5) { chip('도착', X(2), Y(2) - 96, '#8aa0c4', cl(w / .4) * cl((1.5 - w) / .3)); } if (w > 1.1 && w < 3.2) { for (let k = 0; k < 3; k++) { const u = cl((w - 1.1 - k * .22) / 1.2); if (u <= 0 || u >= 1) continue; g.save(); g.strokeStyle = COL.o; g.globalAlpha = 1 - u; g.lineWidth = 4; g.shadowColor = COL.o; g.shadowBlur = 20; g.beginPath(); g.arc(X(2), Y(2), 40 + u * 190, 0, 7); g.stroke(); g.restore(); } } chip('지휘권 선언', X(2) - 168, Y(2) - 26, COL.o, cl((w - 1.1) / .4)); }
    if (step >= 4) { const a = cl((since(4) - .6) / .5); chip('선언 전 · 상급자문관', X(3), Y(3) - 96, COL.c, a); g.save(); g.globalAlpha = a * .8; g.strokeStyle = COL.c; g.lineWidth = 3; g.setLineDash([4, 10]); g.lineDashOffset = -t * 30; g.beginPath(); g.moveTo(X(2) + 60, Y(2) + 20); g.lineTo(X(3) - 60, Y(3) + 20); g.stroke(); g.restore(); }
    if (step >= 5) chip('필요 시', X(4), Y(4) - 96, '#8aa0c4', cl((since(5) - .6) / .5));
    if (step >= 6) { const a = cl(since(6) / .8); [[0, 2], [1, 3]].forEach(([p, q], k) => { g.save(); g.globalAlpha = a; g.strokeStyle = COL.g; g.lineWidth = 4; g.setLineDash([12, 12]); g.lineDashOffset = -t * 50; g.shadowColor = COL.g; g.shadowBlur = 18; g.beginPath(); g.moveTo(X(p), Y(p) + 76); g.quadraticCurveTo((X(p) + X(q)) / 2, Y(p) + 176 + k * 8, X(q), Y(q) + 76); g.stroke(); g.restore(); const u = (t * .4 + k * .5) % 1, mx = (X(p) + X(q)) / 2, cy = Y(p) + 176 + k * 8, bx = (1 - u) * (1 - u) * X(p) + 2 * u * (1 - u) * mx + u * u * X(q), by = (1 - u) * (1 - u) * (Y(p) + 76) + 2 * u * (1 - u) * cy + u * u * (Y(q) + 76); K.lit(() => K.glow(bx, by, 22, 'rgba(82,210,115,1)', a)); }); chip('생략 · 우회', 1470, 552, COL.g, a); }
  }, 6);
  /* scbalanes: 공기호흡기 실습장 — 6레인에서 A(착용자)가 쓰고 B(확인자)가 확인한다. 클릭 1 레인 · 2 다음 조가 대기선에서 들어와 교대 · 3 코치 1명이 2레인을 오간다 · 4 A/B 강조 */
  /* scbalanes 이어달리기(mode relay · 2026-12-14): 착용자가 끝나면 레인에서 나가고, 확인자가 착용자로 올라서고, 대기선의 다음 사람이 확인자로 들어온다. 클릭 1 레인 · 2 대기선 · 이어달리기 · 3 강사 1명이 6레인을 오감 · 4 착용자/확인자 강조 */
  const scRelay = (K, t, step, since) => { const { g } = K, { COL, cl, ez, lerp, pop } = WGS; const L = i => 252 + 186 * i, P = 9; const a1 = cl(since(1) / .8); if (a1 <= 0) return;
    const mix = (u) => { const B = [77, 171, 247], W = [226, 236, 252], A = [255, 138, 61], f = u < .5 ? B : W, t2 = u < .5 ? W : A, v = u < .5 ? u * 2 : u * 2 - 1; return `rgb(${f.map((x, k) => Math.round(lerp(x, t2[k], v))).join(',')})`; };
    const who = (x, y, r, s, col, a, hot) => { if (a <= 0) return; g.save(); g.globalAlpha = a; if (hot) K.lit(() => K.glow(x, y, r * 2.2, col, .35)); g.shadowColor = col; g.shadowBlur = hot ? 26 : 12; g.fillStyle = 'rgba(8,18,38,.95)'; g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.stroke(); g.restore(); if (s && r > 24) { g.globalAlpha = a; K.text(s, x, y + r * .3, col, Math.round(r * .85), 800); g.globalAlpha = 1; } };
    const relay = step >= 2, hotAll = step >= 4;
    for (let i = 0; i < 6; i++) { const x = L(i), la = cl(since(1) / .5 - i * .25); if (la <= 0) continue; g.save(); g.globalAlpha = la; g.fillStyle = 'rgba(16,30,58,.55)'; g.strokeStyle = '#35507f'; g.lineWidth = 2; g.beginPath(); g.roundRect(x - 84, 378, 168, 300, 14); g.fill(); g.stroke(); g.restore();
      const ph = ((t + i * .7) % P) / P, don = cl(ph / .55), chk = cl((ph - .57) / .06), mv = relay ? ez(cl((ph - .7) / .22)) : 0;
      // 착용자: 끝나면 위로 빠져나감(퇴장)
      const ya = 508 - mv * 64, aA = la * (1 - ez(cl(mv * 1.6)));
      who(x, ya, 44, 'A', COL.o, aA, hotAll || don < 1);
      if (aA > .05) { g.save(); g.globalAlpha = aA; g.strokeStyle = COL.o; g.lineWidth = 7; g.lineCap = 'round'; g.shadowColor = COL.o; g.shadowBlur = 16; g.beginPath(); g.arc(x, ya, 54, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (mv > 0 ? 1 : don)); g.stroke(); g.restore();
        if (chk > 0) { const s = pop(chk); g.save(); g.translate(x + 52, ya - 44); g.scale(s, s); g.globalAlpha = aA; g.fillStyle = COL.g; g.shadowColor = COL.g; g.shadowBlur = 18; g.beginPath(); g.arc(0, 0, 20, 0, 7); g.fill(); g.restore(); g.globalAlpha = aA; K.text('✓', x + 52, ya - 35, '#06210f', 26, 800); g.globalAlpha = 1; } }
      // 확인자 → 착용자 자리로 올라섬(색이 파랑 → 주황)
      const yb = lerp(620, 508, mv), rb = lerp(40, 44, mv);
      who(x, yb, rb, mv > .5 ? 'A' : 'B', mix(mv), la, hotAll || (chk > 0 && chk < 1) || (mv > 0 && mv < 1));
      if (!mv && chk <= 0 && don < 1 && don > .02) { g.save(); g.globalAlpha = la * .7; g.strokeStyle = COL.b; g.lineWidth = 3; g.setLineDash([4, 8]); g.lineDashOffset = -t * 30; g.beginPath(); g.moveTo(x, yb - 42); g.lineTo(x, ya + 56); g.stroke(); g.restore(); }
      // 대기선의 다음 사람 → 확인자 자리로
      if (relay) { const a2 = cl(since(2) / .6) * la; who(x, lerp(708, 620, mv), lerp(14, 40, mv), mv > .6 ? 'B' : '', COL.b, a2, mv > 0 && mv < 1); if (mv > 0) who(x, 708 + (1 - mv) * 30, 14, '', COL.b, a2 * mv); } }
    if (relay) { const a2 = cl(since(2) / .8); g.save(); g.globalAlpha = a2; g.strokeStyle = '#ffd08a'; g.lineWidth = 4; g.setLineDash([16, 12]); g.lineDashOffset = -t * 24; g.shadowColor = '#ffd08a'; g.shadowBlur = 14; g.beginPath(); g.moveTo(168, 726); g.lineTo(168 + 1100 * ez(a2), 726); g.stroke(); g.restore(); }
    if (step >= 3) { const a = cl(since(3) / .6), u = .5 - .5 * Math.cos(t * .45), x = lerp(L(0) - 50, L(5) + 50, u); g.save(); g.globalAlpha = a; g.strokeStyle = COL.g; g.lineWidth = 3; g.shadowColor = COL.g; g.shadowBlur = 14; g.beginPath(); g.moveTo(L(0) - 70, 452); g.lineTo(L(0) - 70, 440); g.lineTo(L(5) + 70, 440); g.lineTo(L(5) + 70, 452); g.stroke(); g.restore(); who(x, 440, 17, '', COL.g, a, true); g.save(); g.globalAlpha = a; g.fillStyle = COL.g; g.beginPath(); g.arc(x, 440, 8, 0, 7); g.fill(); g.restore(); }
  };
  const scPair = (K, t, step, since) => { const { g } = K, { COL, cl, ez, lerp, pop } = WGS; const L = i => 252 + 186 * i, P = 13; const a1 = cl(since(1) / .8); if (a1 <= 0) return;
    const who = (x, y, r, s, col, a, hot) => { if (a <= 0) return; g.save(); g.globalAlpha = a; if (hot) K.lit(() => K.glow(x, y, r * 2.2, col, .35)); g.shadowColor = col; g.shadowBlur = hot ? 26 : 12; g.fillStyle = 'rgba(8,18,38,.95)'; g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.stroke(); g.restore(); if (s && r > 24) { g.globalAlpha = a; K.text(s, x, y + r * .3, col, Math.round(r * .85), 800); g.globalAlpha = 1; } };
    for (let i = 0; i < 6; i++) { const x = L(i), la = cl(since(1) / .5 - i * .25); if (la <= 0) continue; g.save(); g.globalAlpha = la; g.fillStyle = 'rgba(16,30,58,.55)'; g.strokeStyle = '#35507f'; g.lineWidth = 2; g.beginPath(); g.roundRect(x - 84, 378, 168, 300, 14); g.fill(); g.stroke(); g.restore();
      const ph = ((t + i * .45) % P) / P, don = cl(ph / .5), chk = cl((ph - .52) / .08), rot = step >= 2 ? ez(cl((ph - .76) / .22)) : 0, out = step >= 2 ? 1 - rot : 1 - cl((ph - .9) / .08) + cl((ph - .98) / .02) * 0;
      const hotA = step >= 4, ya = 508 - rot * 110, yb = 620 - rot * 110; who(x, ya, 44, 'A', COL.o, la * out, hotA || don < 1); who(x, yb, 40, 'B', COL.b, la * out, hotA || (chk > 0 && chk < 1));
      if (out > .05) { g.save(); g.globalAlpha = la * out; g.strokeStyle = COL.o; g.lineWidth = 7; g.lineCap = 'round'; g.shadowColor = COL.o; g.shadowBlur = 16; g.beginPath(); g.arc(x, ya, 54, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * don); g.stroke(); g.restore(); if (chk > 0) { const s = pop(chk); g.save(); g.translate(x + 52, ya - 44); g.scale(s, s); g.globalAlpha = la * out; g.fillStyle = COL.g; g.shadowColor = COL.g; g.shadowBlur = 18; g.beginPath(); g.arc(0, 0, 20, 0, 7); g.fill(); g.restore(); g.globalAlpha = la * out; K.text('✓', x + 52, ya - 35, '#06210f', 26, 800); g.globalAlpha = 1; g.save(); g.globalAlpha = la * out * (1 - cl((ph - .6) / .1)); g.strokeStyle = COL.b; g.lineWidth = 3; g.setLineDash([4, 8]); g.beginPath(); g.moveTo(x, yb - 42); g.lineTo(x, ya + 56); g.stroke(); g.restore(); } }
      if (step >= 2) { const a2 = cl(since(2) / .6); // 다음 조: 대기선 → 레인
        who(lerp(x - 26, x, rot), lerp(700, 508, rot), lerp(11, 44, rot), rot > .7 ? 'A' : '', COL.o, a2 * la); who(lerp(x + 26, x, rot), lerp(700, 620, rot), lerp(11, 40, rot), rot > .7 ? 'B' : '', COL.b, a2 * la); if (rot > 0) { who(x - 26, 700 + (1 - rot) * 44, 11, '', COL.o, a2 * rot); who(x + 26, 700 + (1 - rot) * 44, 11, '', COL.b, a2 * rot); } } }
    if (step >= 2) { const a2 = cl(since(2) / .8); g.save(); g.globalAlpha = a2; g.strokeStyle = '#ffd08a'; g.lineWidth = 4; g.setLineDash([16, 12]); g.lineDashOffset = -t * 24; g.shadowColor = '#ffd08a'; g.shadowBlur = 14; g.beginPath(); g.moveTo(168, 726); g.lineTo(168 + 1100 * ez(a2), 726); g.stroke(); g.restore(); }
    if (step >= 3) { for (let k = 0; k < 3; k++) { const a = cl(since(3) / .5 - k * .3); if (a <= 0) continue; const x0 = L(2 * k), x1 = L(2 * k + 1), u = .5 - .5 * Math.cos(t * .9 + k * 2), x = lerp(x0 + 40, x1 - 40, u); g.save(); g.globalAlpha = a; g.strokeStyle = COL.g; g.lineWidth = 3; g.shadowColor = COL.g; g.shadowBlur = 14; g.beginPath(); g.moveTo(x0 - 70, 452); g.lineTo(x0 - 70, 440); g.lineTo(x1 + 70, 440); g.lineTo(x1 + 70, 452); g.stroke(); g.restore(); who(x, 440, 15, '', COL.g, a, true); g.save(); g.globalAlpha = a; g.fillStyle = COL.g; g.beginPath(); g.arc(x, 440, 7, 0, 7); g.fill(); g.restore(); } }
  };
  WG.scbalanes = (() => { const R = WGS.kind(scRelay, 4), Q = WGS.kind(scPair, 5); const pick = c => c && c.mode === 'relay' ? R : Q;
    return { html: e => pick(e).html(e), init(n, c) { return pick(c).init(n, c); }, sync(n, c, step, on, total) { return pick(c).sync(n, c, step, on, total); } }; })();
  /* pairrelay(2026-12-14): 21장 짝 역할 — 왼쪽 착용자 자리 · 오른쪽 확인자 자리에 순번 사람이 앉는다. 클릭 1 착용자 · 2 확인자 · 4 이어달리기
     (착용 고리가 차면 ✓ → 착용자는 왼쪽으로 퇴장, 확인자는 위로 돌아 착용자 자리로, 오른쪽에서 다음 순번이 들어와 확인자). 번호는 레인 순번 */
  WG.pairrelay = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, lerp, pop, along } = WGS; const AX = 288, BX = 1632, Y = 418, P = 7.5;
    const mix = u => { const B = [77, 171, 247], W = [226, 236, 252], A = [255, 138, 61], f = u < .5 ? B : W, t2 = u < .5 ? W : A, v = u < .5 ? u * 2 : u * 2 - 1; return `rgb(${f.map((x, k) => Math.round(lerp(x, t2[k], v))).join(',')})`; };
    const tok = (x, y, r, n, col, a, hot) => { if (a <= 0 || r <= 0) return; g.save(); g.globalAlpha = a; K.lit(() => K.glow(x, y, r * 1.9, col, hot ? .45 : .22)); const gr = g.createLinearGradient(x, y - r, x, y + r); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(10,24,48,1)'); g.fillStyle = 'rgba(10,22,44,.96)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.globalAlpha = a * .55; g.fillStyle = gr; g.fill(); g.globalAlpha = a; g.lineWidth = 5; g.strokeStyle = col; g.shadowColor = col; g.shadowBlur = hot ? 30 : 14; g.stroke(); g.restore(); g.globalAlpha = a; K.text(String(n), x, y + r * .34, '#fff', Math.round(r * .95), 800); g.globalAlpha = 1; };
    const chip = (s, x, y, col, a) => { if (a <= 0) return; g.font = '800 26px Pretendard, sans-serif'; const w = g.measureText(s).width + 32; g.save(); g.globalAlpha = a; g.shadowColor = col; g.shadowBlur = 18; g.fillStyle = 'rgba(8,18,38,.95)'; g.strokeStyle = col; g.lineWidth = 2; g.beginPath(); g.roundRect(x - w / 2, y - 24, w, 48, 14); g.fill(); g.stroke(); g.restore(); g.globalAlpha = a; K.text(s, x, y + 9, '#fff', 26, 800); g.globalAlpha = 1; };
    const s1 = cl(since(1) / .5), s2 = cl(since(2) / .5); if (s1 <= 0) return;
    const run = step >= 4, tt = run ? Math.max(0, since(4)) : 0, k = run ? Math.floor(tt / P) % 12 : 0, ph = run ? (tt % P) / P : 0;
    const don = run ? cl(ph / .5) : 0, chk = run ? cl((ph - .52) / .06) : 0, mv = run ? ez(cl((ph - .64) / .26)) : 0;
    const A = 1 + k, B = 2 + k, N = 3 + k;
    // 착용자: 고리 → ✓ → 왼쪽으로 퇴장
    const ax = lerp(AX, AX - 190, mv), aa = s1 * (1 - mv);
    tok(ax, Y, 82 * pop(s1) * (1 - .3 * mv), A, COL.o, aa, run && don < 1);
    if (run && aa > .05) { g.save(); g.globalAlpha = aa; g.strokeStyle = '#ffd08a'; g.lineWidth = 8; g.lineCap = 'round'; g.shadowColor = COL.o; g.shadowBlur = 20; g.beginPath(); g.arc(ax, Y, 98, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * don); g.stroke(); g.restore();
      if (chk > 0) { const s = pop(chk); g.save(); g.translate(ax + 70, Y - 70); g.scale(s, s); g.globalAlpha = aa; g.fillStyle = COL.g; g.shadowColor = COL.g; g.shadowBlur = 22; g.beginPath(); g.arc(0, 0, 26, 0, 7); g.fill(); g.restore(); g.globalAlpha = aa; K.text('✓', ax + 70, Y - 58, '#06210f', 34, 800); g.globalAlpha = 1; } }
    if (run) chip('퇴장', AX - 40, 314, COL.o, cl((ph - .58) / .05) * cl((.74 - ph) / .04));
    // 확인자: 위로 올라가 건너가서 착용자 자리로 내려옴(파랑 → 주황) — 글자 위를 지나지 않게
    const TOP = 246, PATH = [[BX, Y], [BX, TOP], [AX, TOP], [AX, Y]], at = u => { const q = along(PATH, u); const up = cl((Y - q[1]) / (Y - TOP)); return [q[0], q[1], lerp(lerp(74, 82, u), 40, up)]; };
    if (s2 > 0) { const u = mv, [bx, by, br0] = at(u), br = br0 * (u > 0 ? 1 : pop(s2));
      if (run && mv > 0 && mv < 1) K.lit(() => { for (let j = 1; j < 7; j++) { const q = at(cl(u - j * .03)); K.glow(q[0], q[1], 26, mix(cl(u - j * .03)), .5 - j * .06); } });
      tok(bx, by, br, B, mix(u), s2, run && ((chk > 0 && chk < 1) || (mv > 0 && mv < 1))); }
    if (run) chip('확인자 → 착용자', 960, 314, '#e2ecfc', cl((ph - .7) / .04) * cl((.86 - ph) / .04));
    // 다음 순번: 오른쪽 대기에서 확인자 자리로
    if (run) { const nx = lerp(BX + 170, BX, cl((mv - .55) / .45)), q = cl((mv - .55) / .45), na = cl(since(4) / .6) * (.35 + .65 * q); tok(nx, Y + 4, lerp(34, 74, q), N, COL.b, na, q > 0 && q < 1); chip('다음 순번 입장', BX + 10, 540, COL.b, cl((ph - .8) / .05) * cl((1 - ph) / .05)); }
  }, 4);
  function wgHtml(e) { const k = WG[e.kind]; const cfg = Object.assign({}, e); delete cfg.html; return `<div class="ts-wg wg-${E(e.kind || '')}" data-kind="${E(e.kind || '')}" data-cfg="${E(JSON.stringify(cfg))}">${k ? k.html(e) : ''}</div>`; }
  function wgSync(el, step, total) { el.querySelectorAll('.ts-wg').forEach(n => { const k = WG[n.dataset.kind]; if (!k) return; const c = wgCfg(n); if (!n._init && k.init && el.closest && el.closest('.ts-live')) { n._init = 1; k.init(n, c); } if (k.sync) k.sync(n, c, step, true, total); }); }
  function elInner(e) {
    if (e.type === 'widget') return wgHtml(e);
    if (e.type === 'text') {
      const st = `font-size:${+e.fs || 32}px;color:${col(e.color || 'fg')};text-align:${E(e.align || 'left')};line-height:${+e.lh || 1.4};font-weight:${+e.weight || 400};${e.font === 'mono' ? 'font-family:var(--mono);' : e.font === 'serif' ? "font-family:'Noto Serif KR','Nanum Myeongjo',serif;" : ''}${e.ls ? `letter-spacing:${+e.ls}em;` : ''}${e.outline ? `-webkit-text-stroke:3px ${col(e.color || 'accent')};color:transparent;` : ''}justify-content:${{ middle: 'center', bottom: 'flex-end' }[e.valign] || 'flex-start'};${e.fill ? `background:${col(e.fill)};padding:${+e.pad || 0}px;border-radius:${+e.radius || 0}px;` : ''}`;
      return `<div class="tx${METALS[e.metal] ? ' metal metal-' + e.metal : ''}" style="${st}"><div class="tx-in">${clean(e.html)}</div></div>`;
    }
    if (e.type === 'image') {
      const m = e.mask || 'none'; const r = m === 'round' ? `border-radius:${e.radius == null ? 24 : +e.radius}px;` : MASK_CSS[m] || '';
      const KB = { 'zoom-in': 1, 'zoom-out': 1, 'pan-left': 1, 'pan-right': 1, rise: 1, fall: 1 };   /* 그림 요소의 살아 있는 움직임: kb(천천히 밀고 당기기) + fx(불빛 · 연기 등, 그림 기준 %) */
      const live = e.src && (KB[e.kb] || (Array.isArray(e.fx) && e.fx.length)) ? `<div class="ts-kb${KB[e.kb] ? ' kb-' + e.kb : ''}" style="--kb-dur:${Math.round(300 / Math.max(.25, Math.min(4, +e.kbSpeed || 1))) / 10}s;--kb-amt:${Math.max(.2, Math.min(2.5, +e.kbAmt || .6))}">${imgInner(e)}${fxHtml(e.fx)}</div>` : '';
      return `<div class="ts-imgbox${e.fit === 'contain' || e.fit === 'fill' ? ' fit' : ''}" style="${r}">${live || (e.src ? imgInner(e) : '<span class="ts-ph">그림을 넣으세요</span>')}${e.shine ? '<i class="ts-shine"></i>' : ''}${e.stroke && +e.sw && !/clip-path/.test(r) ? `<i style="position:absolute;inset:0;border:${+e.sw}px solid ${col(e.stroke)};border-radius:inherit;pointer-events:none"></i>` : ''}</div>`;
    }
    if (e.type === 'shape') {
      const sh = SHAPES[e.shape] ? e.shape : 'rect';
      const tx = `<div class="tx sh-tx" style="font-size:${+e.fs || 30}px;color:${col(e.color || 'title')};text-align:${E(e.align || 'center')};font-weight:${+e.weight || 600};line-height:${+e.lh || 1.35}"><div class="tx-in">${clean(e.html)}</div></div>`;
      if (POLY[sh]) return `<svg class="ts-shp" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="${POLY[sh]}" fill="${col(e.fill || 'accent')}" stroke="${col(e.stroke)}" stroke-width="${+e.sw || 0}" vector-effect="non-scaling-stroke" stroke-linejoin="round"${e.op != null ? ` opacity="${+e.op}"` : ''}/></svg>${tx}`;
      const rad = sh === 'ellipse' ? '50%' : sh === 'rect' ? '0' : `${e.radius == null ? 22 : +e.radius}px`;
      return `<div class="ts-shp${sh === 'card' ? ' ts-card' : ''}${e.look ? ' lk-' + String(e.look).replace(/[^a-z]/g, '') : ''}" style="border-radius:${rad};${sh === 'card' ? '' : `background:${col(e.fill || 'accent')};`}${e.stroke && +e.sw ? `border:${+e.sw}px ${e.dash ? 'dashed' : 'solid'} ${col(e.stroke)};` : sh === 'card' ? '' : 'border:0;'}${e.op != null ? `opacity:${+e.op};` : ''}${+e.spot > 0 ? `box-shadow:0 0 0 6000px rgba(4,10,22,${Math.min(.95, +e.spot)});` : ''}"></div>${tx}`;   /* spot(0~0.95): 도형 바깥을 어둡게 덮는 스포트라이트 — 도형 자리만 밝게 남는다 */
    }
    if (e.type === 'line') {
      const w = Math.max(0, e.w), h = Math.max(0, e.h), sw = +e.sw || 4, c = col(e.stroke || 'accent');
      const a0 = e.flip ? [0, h, w, 0] : [0, 0, w, h]; const a = e.rev ? [a0[2], a0[3], a0[0], a0[1]] : a0; const ang = Math.atan2(a[3] - a[1], a[2] - a[0]); const hd = Math.max(14, sw * 4.2);
      const tip = (x, y, dir) => { const b = ang + (dir ? Math.PI : 0); const q = t => `${x - hd * Math.cos(b + t)},${y - hd * Math.sin(b + t)}`; return `<polygon points="${x},${y} ${q(.42)} ${q(-.42)}" fill="${c}"/>`; };
      const cut = (x, y, k) => [x - k * hd * .7 * Math.cos(ang), y - k * hd * .7 * Math.sin(ang)];
      const end = e.arrow === 'end' || e.arrow === 'both'; const p2 = end ? cut(a[2], a[3], 1) : [a[2], a[3]], p1 = e.arrow === 'both' ? cut(a[0], a[1], -1) : [a[0], a[1]];
      return `<svg class="ts-line" xmlns="http://www.w3.org/2000/svg" width="${Math.max(1, w)}" height="${Math.max(1, h)}" style="overflow:visible"><line class="hit" x1="${a[0]}" y1="${a[1]}" x2="${a[2]}" y2="${a[3]}" stroke="transparent" stroke-width="${Math.max(26, sw)}"/><line x1="${p1[0]}" y1="${p1[1]}" x2="${p2[0]}" y2="${p2[1]}" stroke="${c}" stroke-width="${sw}" stroke-linecap="round"${e.dash ? ` stroke-dasharray="${sw * 2.4} ${sw * 2.2}"` : ''}/>${e.idle === 'travel' ? `<line class="ts-trv" x1="${p1[0]}" y1="${p1[1]}" x2="${p2[0]}" y2="${p2[1]}" pathLength="100" stroke-width="${sw * 2}" stroke-linecap="round"/>` : ''}${end ? tip(a[2], a[3], 0) : ''}${e.arrow === 'both' ? tip(a[0], a[1], 1) : ''}</svg>`;
    }
    if (e.type === 'icon') return `<svg class="ts-ico" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="${col(e.color || 'accent')}" stroke-width="${+e.sw || 1.75}" stroke-linecap="round" stroke-linejoin="round">${(typeof TS_ICONS !== 'undefined' && TS_ICONS[e.name]) || ''}</svg>`;
    if (e.type === 'table') {
      const rows = Array.isArray(e.rows) ? e.rows : [];
      return `<table class="ts-tbl${e.head !== false ? ' head' : ''}${e.stripe ? ' stripe' : ''}${e.plain ? '' : ' ts-card'}" style="font-size:${+e.fs || 28}px"><tbody>${rows.map((r, ri) => `<tr>${r.map((v, ci) => `<td data-c="${ri},${ci}">${F(v)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
    }
    if (e.type === 'chart') return chartSvg(e);
    if (e.type === 'dpv') { /* 다른 앱(DPV)에서 옮겨 온 요소: 그린 모습 그대로(꾸밈이 글에 박혀 있음). 크기를 바꾸면 통째로 늘고 준다 */
      const bw = +e.bw || +e.w || 1, bh = +e.bh || +e.h || 1; let h = cleanRaw(e.html); if (h.indexOf('data-cd=') >= 0) h = h.replace(/ data-cd="([\d.]+)"( style=")?/g, (m, d, st) => st ? ` style="--cd:${d}s;` : ` style="--cd:${d}s"`); if (e.pg) h = h.replace(/⟦n⟧/g, '<span data-pg="n"></span>').replace(/⟦N⟧/g, '<span data-pg="N"></span>');
      return `<div class="dpv-box" style="width:${bw}px;height:${bh}px;transform:scale(${(+e.w || bw) / bw}, ${(+e.h || bh) / bh})">${h}</div>`; }
    if (e.type === 'embed') { const p = embedKind(e.url); const poster = p.kind === 'youtube' ? `https://i.ytimg.com/vi/${p.id}/hqdefault.jpg` : e.poster || '';
      return `<div class="ts-embed" style="border-radius:${+e.radius || 0}px;${poster ? `background-image:url('${cssUrl(poster)}')` : ''}" data-kind="${p.kind}"><div class="ts-embed-ph"><b>${p.kind === 'web' ? '◎' : '▶'}</b><span>${{ youtube: 'YouTube', vimeo: 'Vimeo', video: '동영상', web: '웹 페이지', none: '영상 · 웹 주소를 넣으세요' }[p.kind]}${p.kind === 'web' ? '<br><small>' + E(String(e.url).slice(0, 60)) + '</small>' : ''}</span></div></div>`; }
    return '';
  }
  const traceSvg = e => {   /* 빛나는 선: 테두리를 한 번 쭉 긋고(t1), 빛 머리(t2)가 계속 돈다 — 상자 크기 그대로(1920 기준 px) */
    const w = Math.max(2, +e.w || 0), h = Math.max(2, +e.h || 0);
    const r = Math.min(w / 2, h / 2, Math.max(0, +(e.idleR != null ? e.idleR : e.type === 'shape' ? (e.shape === 'ellipse' ? 9999 : e.shape === 'rect' ? 0 : (e.radius == null ? 22 : e.radius)) : e.radius || 0)));
    const a = 1, b = 1, W = w - 1, H = h - 1, q = Math.max(0, Math.min(r, (W - a) / 2, (H - b) / 2));   /* 둥근 사각형 경로(path — 사파리도 pathLength 를 따름), 왼쪽 위에서 시계 방향 */
    const d = `M${a + q} ${b}H${W - q}${q ? `A${q} ${q} 0 0 1 ${W} ${b + q}` : ''}V${H - q}${q ? `A${q} ${q} 0 0 1 ${W - q} ${H}` : ''}H${a + q}${q ? `A${q} ${q} 0 0 1 ${a} ${H - q}` : ''}V${b + q}${q ? `A${q} ${q} 0 0 1 ${a + q} ${b}` : ''}Z`;
    return `<svg class="ts-trace" viewBox="0 0 ${w} ${h}" aria-hidden="true"><path class="t1" d="${d}" pathLength="100"/><path class="t3" d="${d}" pathLength="100"/><path class="t2" d="${d}" pathLength="100"/></svg>`;
  };
  const elStyle = e => `${e.alpha != null && +e.alpha < 1 ? `--op:${+e.alpha};` : ''}left:${+e.x || 0}px;top:${+e.y || 0}px;width:${Math.max(0, +e.w || 0)}px;height:${Math.max(0, +e.h || 0)}px;${e.rot ? `rotate:${+e.rot}deg;` : ''}${e.shadow ? 'filter:drop-shadow(0 18px 34px rgba(0,0,0,.45));' : ''}`;
  function elHtml(e, c, opts) {
    if (e.hide && !(opts && opts.edit)) return '';
    // 한 번만 트는 도입 영상은 발표 이외의 화면과 동작 줄이기에서 원본 사진을 쓴다.
    if (e.type === 'image' && e.vsrc && e.loop === false && !opts?.motion) e = { ...e, vsrc: '' };
    const step = Math.max(0, Math.round(+e.step || 0)); const an = ANIMS[e.anim] ? e.anim : 'rise';
    const at = `${step ? ` data-step="${step}"` : ''} data-anim="${an}"${EMPHS[e.emph] ? ` data-emph="${e.emph}"${+e.emphAt > step ? ` data-emph-at="${Math.round(+e.emphAt)}"` : ''}` : ''}${+e.exit > step ? ` data-exit="${Math.round(+e.exit)}" data-exit-anim="${EXITS[e.exitAnim] ? e.exitAnim : 'fade'}"` : ''}`;
    const IDLES = { shine: 1, ripple: 1, glow: 1, travel: 1, float: 1, trace: 1, tilt: 1 };   /* tilt(2026-12-14): 카드 · 기기 사진이 천천히 입체로 기울어졌다 돌아옴, idleA = 기울기 세기 */   /* trace(2026-12-14): 글 상자 테두리에 빛나는 선이 쭉 그어진 뒤, 빛 머리가 테두리를 따라 돎 */   /* float(2026-12-14: 이모티콘 · 작은 그림이 둥둥 떠서 살짝 기울어짐, idleA = 높이) */   /* travel(가는 선 · 화살 위로 빛 점이 흐름, idleRev 면 반대 방향) */   /* 등장한 뒤에도 계속 움직임(idle): shine(빛 띠가 지나감) · ripple(테두리 물결) · glow(은은한 빛 숨쉬기) — 색 idleC(r,g,b), 반지름 idleR, 시작 idleAt(초), 주기 idleP(초) */
    const idle = (e.count === 'odo' ? ' data-cnt="odo"' : '') + (IDLES[e.idle] ? ` data-idle="${e.idle}"` : '') + (an === 'path' && e.path ? ` data-path="${E(String(e.path))}"${e.pathRot ? ' data-prot="1"' : ''}` : '') + (SFX[e.sfx] ? ` data-sfx="${e.sfx}"${e.sfxAt === 'emph' ? ' data-sfx-at="emph"' : ''}${+e.sfxVol > 0 ? ` data-sfx-vol="${Math.min(1, +e.sfxVol)}"` : ''}` : '');
    const idleSt = idle ? `--ir:${Math.max(0, +(e.idleR != null ? e.idleR : e.type === 'shape' ? (e.shape === 'ellipse' ? 9999 : e.shape === 'rect' ? 0 : (e.radius == null ? 22 : e.radius)) : e.radius || 0))}px;--ic:${/^\d{1,3},\s*\d{1,3},\s*\d{1,3}$/.test(e.idleC || '') ? e.idleC : '255,255,255'};--idd:${Math.max(0, +e.idleAt || 0)}s;--idp:${Math.max(1, +e.idleP || 8)}s;--ia:${Math.max(.05, Math.min(1, +e.idleA || .5))};${e.idleRev ? '--idr:reverse;' : ''}` : '';
    return `<div class="ts-el ts-el-${E(e.type)}${step ? '' : ' in'}${e.hide ? ' is-hidden' : ''}${e.lock ? ' is-locked' : ''}${e.link ? ' has-link' : ''}" data-el="${E(e.id)}"${e.link ? ` data-link="${E(e.link)}"` : ''}${at}${idle} style="${elStyle(e)}${idleSt}--dur:${+e.dur > 0 ? +e.dur : .8}s;--delay:${+e.delay > 0 ? +e.delay : 0}s;--i:${c.i++}">${elInner(e)}${e.idle === 'trace' ? traceSvg(e) : ''}${an === 'pin' ? `<i class="ts-pinrip" style="--pc:${col(e.pinC || e.color || 'accent')}"></i><i class="ts-pinrip r2" style="--pc:${col(e.pinC || e.color || 'accent')}"></i>` : ''}</div>`
      + (an === 'path' && e.path && e.pathTrail && !(opts && opts.edit) ? `<div class="ts-ptrail${step ? '' : ' in'}"${step ? ` data-step="${step}"` : ''} style="--dur:${+e.dur > 0 ? +e.dur : .8}s;--delay:${+e.delay > 0 ? +e.delay : 0}s"><svg viewBox="0 0 1920 1080" aria-hidden="true"><path d="${E(String(e.path))}" pathLength="1" stroke="${col(e.pathTrail === true ? 'accent' : e.pathTrail)}"/></svg></div>` : '');
  }

  /* 교안이 쓰는 웹 글꼴(deck.fonts: Google Fonts 이름)을 한 번만 불러온다 — 옮겨 온 교안의 명조 제목 등. 인터넷이 없으면 기기 글꼴로 보인다 */
  const fontSeen = new Set();
  function webFonts(deck) { (Array.isArray(deck && deck.fonts) ? deck.fonts : []).forEach(f => { f = String(f); if (fontSeen.has(f) || !/^[A-Za-z0-9 ]{2,40}$/.test(f) || typeof document === 'undefined') return; fontSeen.add(f);
    const l = document.createElement('link'); l.rel = 'stylesheet'; if (f === 'KaTeX') { l.href = 'ts/vendor/katex/katex.min.css'; /* 수식 글꼴은 앱에 넣어 둠 (KaTeX, MIT) */ l.dataset.tsFont = f; document.head.appendChild(l); return; } if (f === 'Noto Serif KR') { const k = document.createElement('link'); k.rel = 'stylesheet'; k.href = 'ts/fonts-serif.css'; k.dataset.tsFont = f + ' (앱)'; document.head.appendChild(k); } /* 굵은 명조는 앱에 들어 있다. 다른 굵기는 아래 Google Fonts 에서 */ const w = FONT_W[f]; l.href = 'https://fonts.googleapis.com/css2?family=' + f.replace(/ /g, '+') + (w ? ':wght@' + w : '') + '&display=swap'; l.dataset.tsFont = f; document.head.appendChild(l); }); }
  const FONT_W = { 'Noto Serif KR': '400;700;900', 'Noto Sans KR': '300;400;500;700;900', 'Nanum Gothic': '400;700;800', 'Nanum Myeongjo': '400;700;800', 'IBM Plex Sans KR': '300;400;600;700', 'Gothic A1': '300;400;600;800', 'Gowun Batang': '400;700', 'Hahmlet': '300;400;600;800', 'Sunflower': '300;500;700', 'Dongle': '300;400;700', 'Gaegu': '300;400;700', 'Nanum Gothic Coding': '400;700' };
  /* 글자마다 차례로(chars): 낱말은 붙여 두고(줄이 낱말 중간에서 안 끊기게) 글자마다 --ci 순서를 준다. 편집 화면에서는 나누지 않는다(저장되는 글에 섞이지 않게) */
  function splitChars(root) { let k = 0; const walk = nd => { [...nd.childNodes].forEach(c => { if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(w => { if (!w) return; if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(w)); return; } const wd = document.createElement('span'); wd.className = 'wd'; [...w].forEach(ch => { const x = document.createElement('span'); x.className = 'ch'; x.style.setProperty('--ci', k++); x.textContent = ch; wd.appendChild(x); }); f.appendChild(wd); }); c.replaceWith(f); } else if (c.nodeType === 1 && !c.hasAttribute('data-count')) walk(c); }); }; walk(root); }
  function slideEl(deck, s, i, total, opts) {
    const lay = R[s.layout] ? s.layout : 'bullets'; const L = LAYOUTS[lay];
    webFonts(deck);
    const el = document.createElement('section');
    const hasImg = !!((s.bg && s.bg.src) || (deck.bg && deck.bg.src && !(s.bg && s.bg.off)));
    el.className = `ts-slide L-${lay} T-${themeOf(deck)}${themeOf(deck) !== 'paper' && isLight(deck) ? ' T-paper' : ''}${(s.finish != null ? s.finish : deck && deck.finish) ? (String(s.finish != null ? s.finish : deck.finish) === 'mix' ? ' F-lux F-mix' : ' F-' + String(s.finish != null ? s.finish : deck.finish).replace(/[^a-z]/g, '')) : ''}${s.bare ? ' is-bare' : ''}${hasImg ? ' has-img' : ''}${lay === 'split' && s.side === 'left' ? ' side-left' : ''}`;
    el.dataset.id = s.id || ''; el.dataset.index = i; el.dataset.tr = trOf(deck, s); if (ANIMS[s.itemAnim]) el.dataset.ia = s.itemAnim; // 장 유형 항목(클릭마다 나오는 것)의 등장 효과
    if (deck.accent) el.style.setProperty('--accent', deck.accent);
    if (deck.stagger != null && isFinite(+deck.stagger)) el.style.setProperty('--stg', Math.max(0, Math.min(400, +deck.stagger)) + 'ms'); // 장이 열릴 때 요소 순서마다 늦추는 시간
    const c = { i: 0 };
    el.innerHTML = bgHtml(s, L, deck) + `<div class="ts-body">${R[lay](s, c, deck, L)}</div>`
      + `<div class="ts-els">${(Array.isArray(s.els) ? s.els : []).map(e => elHtml(e, c, opts)).join('')}</div>`
      + (s.source ? `<div class="ts-source"${A('source')}>${F(s.source)}</div>` : '')
      + `<footer class="ts-foot"><span class="ts-mark">${MARK}</span><span class="ts-foot-t">${E(deck.footer || deck.title || '')}</span><span class="ts-foot-n">${pad(i + 1)}<b>/</b>${pad(total)}</span></footer><div class="ts-prog" style="width:${(i + 1) / total * 100}%"></div>`;
    el.querySelectorAll('[data-pg]').forEach(n => { n.textContent = n.dataset.pg === 'n' ? i + 1 : total; });
    if (!(opts && opts.edit)) el.querySelectorAll('.ts-el:is([data-anim="chars"], [data-anim="type"], [data-anim="scramble"]) .tx-in').forEach(splitChars);
    return el;
  }
  /* 내용이 넘치면 본문만 줄여서 한 장 안에 넣는다 (화면에 붙은 뒤에 불러야 함) */
  function fit(el) {
    const main = el.querySelector('.ts-main'), box = el.querySelector('.ts-fit'); if (!main || !box) return;
    box.style.zoom = ''; let z = 1;
    while (z > .56 && box.scrollHeight * z > main.clientHeight + 2) { z -= .04; box.style.zoom = z; if (box.offsetHeight <= main.clientHeight + 2) break; }
  }
  /* 작은 그림 한 장 (목록 · 편집 미리보기용). host 안의 다른 것(편집 덧층)은 건드리지 않는다 */
  function thumb(deck, s, i, total, host, opts) {
    host.classList.add('ts-thumb'); host.querySelectorAll(':scope > .ts-slide').forEach(x => x.remove());
    const el = slideEl(deck, s, i, total, opts); host.prepend(el);
    const apply = () => { const x = host.querySelector(':scope > .ts-slide'); const w = host.clientWidth; if (x && w) x.style.transform = `scale(${w / 1920})`; if (host._onResize) host._onResize(); };
    apply(); fit(el);
    if (window.ResizeObserver && !host._ro) { host._ro = new ResizeObserver(apply); host._ro.observe(host); }
    return el;
  }
  /* 글자 해독(scramble): 글자마다 무작위 글자(한글은 한글, 숫자는 숫자)로 돌다가 앞에서부터 차례로 제 글자로 멈춘다. 글자 폭은 제 글자 폭으로 묶어 줄이 흔들리지 않게 */
  const HANG = () => String.fromCharCode(0xAC00 + Math.floor(Math.random() * 11172)), PICK = s => s[Math.floor(Math.random() * s.length)];
  function scramble(host) {
    const chs = [...host.querySelectorAll('.ch')]; if (!chs.length) return; const run = (host._sc = (host._sc || 0) + 1);
    chs.forEach(c => { if (c.dataset.f == null) c.dataset.f = c.textContent; c.textContent = c.dataset.f; c.classList.remove('sc'); c.style.width = ''; });
    if (host.classList.contains('quick') || host.closest('.no-motion')) return;
    chs.forEach(c => { c.style.width = c.getBoundingClientRect().width / (host.closest('.ts-slide').getBoundingClientRect().width / 1920 || 1) + 'px'; });
    const wait = (parseFloat(host.style.getPropertyValue('--delay')) || 0) * 1000 + (host.classList.contains('in') ? 260 : 60);
    const D = Math.max(500, (parseFloat(host.style.getPropertyValue('--dur')) || .8) * 1400), n = chs.length; let t0 = 0, last = 0;
    const glyph = f => /[가-힣]/.test(f) ? HANG() : /\d/.test(f) ? PICK('0123456789') : /[A-Za-z]/.test(f) ? PICK('ABCDEFGHJKLMNPQRSTUVWXYZ') : f;
    const tick = t => { if (host._sc !== run) return; if (!t0) t0 = t; const el = t - t0; const swap = t - last > 55; if (swap) last = t;
      chs.forEach((c, i) => { const at = D * (.25 + .75 * i / Math.max(1, n - 1)); if (el >= at) { if (c.classList.contains('sc')) { c.textContent = c.dataset.f; c.classList.remove('sc'); } } else if (swap) { const g = glyph(c.dataset.f); if (g !== c.dataset.f) { c.textContent = g; c.classList.add('sc'); } } });
      if (el < D + 40) requestAnimationFrame(tick); else chs.forEach(c => { c.textContent = c.dataset.f; c.classList.remove('sc'); c.style.width = ''; }); };
    chs.forEach(c => { if (/[가-힣\dA-Za-z]/.test(c.dataset.f)) { c.textContent = glyph(c.dataset.f); c.classList.add('sc'); } });
    setTimeout(() => requestAnimationFrame(tick), wait);
  }
  /* 경로 따라 움직이기(path): 요소 가운데가 장 기준 좌표의 SVG 경로를 따라가고 끝점에 머문다. 빠르게 지나간 단계 · 움직임 끈 화면은 바로 끝점 */
  let PSVG = null;
  function pathRun(x) {
    const d = x.dataset.path; if (!d) return; if (x._pa) { x._pa.cancel(); x._pa = null; }
    if (!PSVG) { PSVG = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); PSVG.setAttribute('style', 'position:fixed;left:-9999px;top:0;width:10px;height:10px'); PSVG.appendChild(document.createElementNS('http://www.w3.org/2000/svg', 'path')); document.body.appendChild(PSVG); }
    const p = PSVG.firstChild; p.setAttribute('d', d); let L = 0; try { L = p.getTotalLength(); } catch (e) { } if (!L || !x.animate) return;
    const cx = x.offsetLeft + x.offsetWidth / 2, cy = x.offsetTop + x.offsetHeight / 2, rot = !!x.dataset.prot, n = 72; const kf = [];
    for (let i = 0; i <= n; i++) { const a = p.getPointAtLength(L * i / n), b = p.getPointAtLength(Math.min(L, L * i / n + 1)), c = p.getPointAtLength(Math.max(0, L * i / n - 1));
      kf.push({ transform: `translate(${a.x - cx}px, ${a.y - cy}px)${rot ? ` rotate(${Math.atan2(b.y - c.y, b.x - c.x) * 180 / Math.PI}deg)` : ''}` }); }
    const fast = x.classList.contains('quick') || x.closest('.no-motion');
    x._pa = x.animate(fast ? [kf[n], kf[n]] : kf, { duration: fast ? 1 : Math.max(.3, parseFloat(x.style.getPropertyValue('--dur')) || .8) * 1000, delay: fast ? 0 : (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000, easing: 'cubic-bezier(.45, .05, .25, 1)', fill: 'both' });
  }
  /* 효과음(sfx): 파일 없이 브라우저에서 합성 — 발표 화면 음량(taestep:vol)을 따른다 */
  const SFX = { siren: '사이렌 · 경보음', radio: '무전(잡음 + 삑)', ding: '딩(정답 · 알림)', buzz: '부저(오답)', whoosh: '휙(지나감)', tick: '딸깍', drum: '두둥(공개)' };
  let AC = null;
  function sfx(kind, v) {
    if (!SFX[kind]) return; let o = {}; try { o = JSON.parse(localStorage.getItem('taestep:vol') || '{}') || {}; } catch (e) { } if (o.off) return;
    const vol = Math.max(0, Math.min(1, (typeof o.v === 'number' ? o.v : 1) * (v > 0 ? v : .6))); if (!vol) return;
    try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); if (AC.state === 'suspended') AC.resume(); } catch (e) { return; }
    const t = AC.currentTime + .02, out = AC.createGain(); out.gain.value = vol * .5; out.connect(AC.destination);
    const env = (g, a, peak, hold, rel) => { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.setValueAtTime(peak, t + a + hold); g.gain.exponentialRampToValueAtTime(.0001, t + a + hold + rel); };
    const osc = (type, f) => { const n = AC.createOscillator(); n.type = type; n.frequency.setValueAtTime(f, t); return n; };
    const noise = sec => { const b = AC.createBuffer(1, Math.ceil(AC.sampleRate * sec), AC.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; const n = AC.createBufferSource(); n.buffer = b; return n; };
    const chain = (src, g, ...fx) => { let a = src; fx.forEach(f => { a.connect(f); a = f; }); a.connect(g); g.connect(out); src.start(t); };
    const bq = (type, f, q) => { const b = AC.createBiquadFilter(); b.type = type; b.frequency.setValueAtTime(f, t); if (q) b.Q.value = q; return b; };
    if (kind === 'siren') { const n = osc('sawtooth', 700), g = AC.createGain(); for (let i = 0; i < 4; i++) { n.frequency.linearRampToValueAtTime(1300, t + .4 * i + .2); n.frequency.linearRampToValueAtTime(700, t + .4 * i + .4); } env(g, .05, .5, 1.45, .25); chain(n, g, bq('lowpass', 2400)); n.stop(t + 1.8); }
    else if (kind === 'radio') { const a = noise(.5), g = AC.createGain(); env(g, .005, .55, .08, .06); chain(a, g, bq('bandpass', 1800, .8)); a.stop(t + .2);
      const b = osc('sine', 1250), g2 = AC.createGain(); g2.gain.setValueAtTime(0, t + .17); g2.gain.linearRampToValueAtTime(.45, t + .18); g2.gain.setValueAtTime(.45, t + .3); g2.gain.linearRampToValueAtTime(0, t + .31); b.connect(g2); g2.connect(out); b.start(t); b.stop(t + .4);
      const c = noise(.6), g3 = AC.createGain(); g3.gain.setValueAtTime(0, t + .33); g3.gain.linearRampToValueAtTime(.18, t + .35); g3.gain.exponentialRampToValueAtTime(.0001, t + .8); c.connect(bq('bandpass', 2200, 1.2)).connect(g3); g3.connect(out); c.start(t + .33); c.stop(t + .9); }
    else if (kind === 'ding') { [880, 1318.5].forEach((f, i) => { const n = osc('sine', f), g = AC.createGain(); env(g, .005, i ? .25 : .5, .02, 1.3); chain(n, g); n.stop(t + 1.5); }); }
    else if (kind === 'buzz') { const n = osc('square', 140), g = AC.createGain(); env(g, .01, .35, .45, .08); chain(n, g, bq('lowpass', 1200)); n.stop(t + .6); }
    else if (kind === 'whoosh') { const a = noise(.8), g = AC.createGain(), f = bq('bandpass', 300, 1.4); f.frequency.exponentialRampToValueAtTime(3200, t + .35); f.frequency.exponentialRampToValueAtTime(600, t + .7); env(g, .25, .7, .05, .35); chain(a, g, f); a.stop(t + .8); }
    else if (kind === 'tick') { const n = osc('square', 2200), g = AC.createGain(); env(g, .001, .4, .005, .03); chain(n, g, bq('highpass', 1500)); n.stop(t + .06); }
    else if (kind === 'drum') { [0, .22].forEach((d, i) => { const n = AC.createOscillator(), g = AC.createGain(); n.frequency.setValueAtTime(i ? 120 : 95, t + d); n.frequency.exponentialRampToValueAtTime(42, t + d + .35); g.gain.setValueAtTime(0, t + d); g.gain.linearRampToValueAtTime(i ? 1 : .75, t + d + .005); g.gain.exponentialRampToValueAtTime(.0001, t + d + (i ? .9 : .4)); n.connect(g); g.connect(out); n.start(t + d); n.stop(t + d + 1); }); }
  }
  function sfxOf(x, at) { if (!x.dataset || !x.dataset.sfx || (x.dataset.sfxAt || '') !== at || x.classList.contains('quick')) return; const w = at ? 0 : (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000; setTimeout(() => sfx(x.dataset.sfx, +x.dataset.sfxVol || 0), w); }
  /* 숫자 굴리기(count "odo", 2026-12-19): 기계식 계수기처럼 자리마다 숫자 띠가 위로 굴러 제 숫자에 멈춘다.
     왼쪽 자리는 한 바퀴, 오른쪽으로 갈수록 한 바퀴씩 더 돌고 조금씩 늦게 멈춘다. 쉼표 · 소수점은 그대로 둔다. */
  function odometer(n, raw, wait) {
    const cols = [...raw]; const digits = cols.filter(c => /\d/.test(c)).length; let j = 0;
    n.textContent = ''; n.classList.add('odo');
    const strips = [];
    cols.forEach(c => {
      if (!/\d/.test(c)) { n.appendChild(document.createTextNode(c)); return; }
      const d = +c, turns = 1 + j, steps = turns * 10 + d;
      const col = document.createElement('span'); col.className = 'odo-c';
      const ghost = document.createElement('span'); ghost.className = 'odo-g'; ghost.textContent = c;
      const st = document.createElement('span'); st.className = 'odo-s';
      st.textContent = Array.from({ length: steps + 1 }, (_, k) => k % 10).join('\n');
      col.append(ghost, st); n.appendChild(col);
      st.style.setProperty('--odo-to', steps); st.style.setProperty('--odo-i', j); strips.push(st); j++;
    });
    n.style.setProperty('--odo-n', digits);
    setTimeout(() => requestAnimationFrame(() => strips.forEach(st => st.classList.add('go'))), wait + 120);
  }
  function countUp(root) {
    const back = !!(root.classList && root.classList.contains('ts-slide')); /* 뒤로 넘어와 다 보인 채 열린 장: 경로는 끝점, 소리 없음 */
    [...(root.matches && root.matches('.ts-el[data-path]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-path]')].forEach(x => { if (back) x.classList.add('quick'); pathRun(x); });
    if (!back) [...(root.matches && root.matches('.ts-el[data-sfx]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-sfx]')].forEach(x => sfxOf(x, ''));
    [...(root.matches && root.matches('.ts-el[data-anim="scramble"]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-anim="scramble"]')].forEach(scramble);
    root.querySelectorAll('[data-count]').forEach(n => {
      /* 끝 숫자는 화면에 적힌 숫자(편집기에서 숫자만 고친 경우에도 맞게) — 없으면 표시값 */
      if (!n._raw) { const shown = n.textContent.trim(); n._raw = /^[\d,]+(\.\d+)?$/.test(shown) ? shown : n.dataset.count; } const raw = n._raw; const dec = (raw.split('.')[1] || '').length; const comma = raw.includes(','); const to = parseFloat(raw.replace(/,/g, ''));
      if (!isFinite(to) || n._done) return; n._done = true;
      const fmt = v => { const t = v.toFixed(dec); return comma ? t.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : t; };
      /* 요소의 등장 지연(--delay)만큼 기다렸다가 센다 — 늦게 나오는 숫자가 다 센 뒤에 보이지 않게. 빠르게 넘긴 단계는 바로 끝 숫자 */
      const host = n.closest && n.closest('.ts-el'); if (host && host.classList.contains('quick')) { n.textContent = raw; return; }
      const wait = host ? (parseFloat(host.style.getPropertyValue('--delay')) || 0) * 1000 : 0;
      if (host && host.dataset.cnt === 'odo') { odometer(n, raw, wait); return; } const dur = to > 0 && to <= 12 && !dec ? 900 + to * 60 : 1300;
      n.textContent = fmt(0); let t0 = 0;
      const tick = t => { if (!t0) t0 = t; const p = Math.min(1, (t - t0) / dur); n.textContent = fmt(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); else n.textContent = raw; };
      setTimeout(() => requestAnimationFrame(tick), wait + 150);
    });
  }
  const trOf = (deck, s) => TRANSITIONS[s && s.tr] ? s.tr : TRANSITIONS[deck && deck.transition] ? deck.transition : 'fade';
  /* 한 장의 클릭 단계를 다룬다 (발표 화면과 편집 화면의 미리 재생이 함께 씀)
     data-step = 그 클릭에 나타남 · data-emph-at = 그 클릭에 강조 · data-exit = 그 클릭에 사라짐
     .done = 등장이 끝난 요소(그대로 보임) · .em = 강조 중 · .out = 사라짐 */
  function live(el) {
    if (el._live) return el._live;
    const q = s => [...el.querySelectorAll(s)]; const nums = (sel, k) => q(sel).map(x => +x.dataset[k] || 0);
    const total = Math.max(0, ...nums('[data-step]', 'step'), ...nums('[data-emph-at]', 'emphAt'), ...nums('[data-exit]', 'exit'));
    let step = 0; const still = () => !!el.closest('.no-motion');
    el.addEventListener('animationend', ev => { const x = ev.target; if (!x.classList || !x.classList.contains('ts-el') || ev.target !== x) return;
      if (/^(a-|ts-rise|ts-pop)/.test(ev.animationName)) { x.classList.add('done'); if (x.dataset.emph && !x.dataset.emphAt) x.classList.add('em'); } else if (/^e-/.test(ev.animationName)) x.classList.remove('em'); });
    const keep = x => KEEP[x.dataset.emph] && !x.dataset.emphAt; /* 형광펜 · 밑줄: 빠르게 지나가거나 움직임을 끈 화면에서도 칠해진 채로 */
    const apply = (n, quick) => { q(`[data-step="${n}"]`).forEach(x => { x.classList.add('on'); if (quick || still()) { x.classList.add('quick', 'done'); if (keep(x)) x.classList.add('em'); } countUp(x); });
      q(`[data-emph-at="${n}"]`).forEach(x => { if (quick || still()) { if (KEEP[x.dataset.emph]) x.classList.add('done', 'em', 'qk'); return; } x.classList.remove('em'); void x.offsetWidth; x.classList.add('done', 'em'); sfxOf(x, 'emph'); });
      q(`[data-exit="${n}"]`).forEach(x => { x.classList.add('out'); if (quick || still()) x.classList.add('quick'); }); };
    const undo = n => { q(`[data-step="${n}"]`).forEach(x => { x.classList.remove('on', 'quick', 'done', 'em'); if (x._pa) { x._pa.cancel(); x._pa = null; } }); q(`[data-emph-at="${n}"]`).forEach(x => x.classList.remove('em', 'qk')); q(`[data-exit="${n}"]`).forEach(x => x.classList.remove('out', 'quick')); };
    return (el._live = { total, get step() { return step; },
      reset(all) { q('.mo').forEach(x => x.classList.remove('mo')); q('.ts-el[data-path]').forEach(x => { if (x._pa) { x._pa.cancel(); x._pa = null; } }); q('[data-step]').forEach(x => x.classList.remove('on', 'quick')); q('.ts-el').forEach(x => x.classList.remove('done', 'em', 'out', 'quick', 'qk')); q('[data-count]').forEach(x => { x._done = false; }); step = 0;
        if (still()) q('.ts-el.in').forEach(x => { x.classList.add('done'); if (keep(x)) x.classList.add('em'); }); if (all) { q('.ts-el.in').forEach(x => { x.classList.add('done'); if (keep(x)) x.classList.add('em', 'qk'); }); for (let n = 1; n <= total; n++) apply(n, true); step = total; } wgSync(el, step, total); },
      next() { if (step >= total) return false; step++; apply(step); wgSync(el, step, total); return true; }, prev() { if (step <= 0) return false; undo(step); step--; wgSync(el, step, total); return true; } });
  }
  /* 모핑: 앞 장(a)과 지금 장(b)에 같은 요소(같은 id)가 있으면 앞 장의 자리 · 크기 · 기울기에서 지금 자리로 부드럽게 옮긴다 */
  function morph(a, b) {
    const pairs = [];
    b.querySelectorAll('.ts-el.in, .ts-el.on').forEach(y => { const x = a.querySelector(`.ts-el[data-el="${y.dataset.el}"]`); const shown = x && !x.classList.contains('out') && (x.classList.contains('in') || x.classList.contains('on') || x.classList.contains('done')); // 등장하는 중이어도 이어 움직인다
      if (!shown || !y.offsetWidth || !y.offsetHeight) return;
      const dx = (x.offsetLeft + x.offsetWidth / 2) - (y.offsetLeft + y.offsetWidth / 2), dy = (x.offsetTop + x.offsetHeight / 2) - (y.offsetTop + y.offsetHeight / 2);
      pairs.push({ y, from: { transform: `translate(${dx}px, ${dy}px) scale(${x.offsetWidth / y.offsetWidth}, ${x.offsetHeight / y.offsetHeight})`, rotate: x.style.rotate || '0deg' }, to: { transform: 'translate(0px, 0px) scale(1, 1)', rotate: y.style.rotate || '0deg' } }); });
    /* 장 유형의 글(같은 칸: 제목 · 부제 · 항목 n …)과 카드(같은 순서)도 자리 · 크기를 잇는다 */
    const k = (b.getBoundingClientRect().width || 1920) / 1920; const seen = new Set(); const lay = [];
    const vis = x => { for (let n = x; n && n !== a && n !== b; n = n.parentElement) if (n.hasAttribute('data-step') && !n.classList.contains('on')) return false; return true; }; // 앞 장에서 보이던 것만 (아직 안 나온 클릭 항목은 뺀다). 장이 물러난 뒤라 투명도로는 알 수 없다
    const host = n => (n.classList.contains('in') || n.hasAttribute('data-step')) ? n : (n.closest('.in, [data-step]') || n); // 움직일 것은 등장 모션이 걸린 덩어리
    const link = (x, y) => { x = host(x); y = host(y); if (!x || !y || seen.has(y) || y.closest('.ts-el') || x.closest('.ts-el') || !vis(x)) return; if (y.hasAttribute('data-step') && !y.classList.contains('on')) return; const ra = x.getBoundingClientRect(), rb = y.getBoundingClientRect(); if (!rb.width || !rb.height || !ra.width) return; seen.add(y);
      const s = Math.max(.2, Math.min(5, (parseFloat(getComputedStyle(x).fontSize) * (ra.width / (x.offsetWidth || 1))) / (parseFloat(getComputedStyle(y).fontSize) * (rb.width / (y.offsetWidth || 1))) || ra.height / rb.height));
      const card = y.classList.contains('ts-card'); lay.push({ y, from: { transform: `translate(${(ra.left - rb.left) / k}px, ${(ra.top - rb.top) / k}px) scale(${card ? ra.width / rb.width : s}, ${card ? ra.height / rb.height : s})` } }); };
    b.querySelectorAll('.ts-body [data-f]').forEach(y => { const x = a.querySelector(`.ts-body [data-f="${y.dataset.f}"]`); if (x) link(x, y); });
    const ca = [...a.querySelectorAll('.ts-body .ts-card')], cb = [...b.querySelectorAll('.ts-body .ts-card')]; if (ca.length && ca.length === cb.length) cb.forEach((y, i) => link(ca[i], y));
    return { count: pairs.length + lay.length, run(ms) { const o = { duration: ms || 900, easing: 'cubic-bezier(.3, .7, .2, 1)' }; pairs.forEach(p => { p.y.classList.add('done'); if (p.y.animate) p.y.animate([p.from, p.to], o); });
      lay.forEach(p => { p.y.classList.add('mo'); p.y.style.transformOrigin = '0 0'; if (p.y.animate) { const an = p.y.animate([p.from, { transform: 'translate(0px, 0px) scale(1, 1)' }], o); an.onfinish = () => { p.y.style.transformOrigin = ''; }; } }); } };
  }
  const uid = () => Math.random().toString(36).slice(2, 10);
  const blank = (layout) => {
    const L = LAYOUTS[layout] || LAYOUTS.bullets; const s = { id: uid(), layout: LAYOUTS[layout] ? layout : 'bullets', notes: '' };
    if (s.layout !== 'free') s.title = '제목을 입력하세요';
    if (L.it) s.items = Array.from({ length: Math.min(3, L.max || 3) }, (_, i) => { const o = {}; L.it.forEach(k => o[k] = k === 't' ? '항목 ' + (i + 1) : k === 'v' ? '0' : ''); return o; });
    return s;
  };
  /* 새 요소의 기본값 */
  function newEl(type, x, y, w, h, more) {
    const D = {
      text: { w: 640, h: 80, html: '글을 입력하세요', fs: 36, color: 'fg', align: 'left', lh: 1.4, weight: 400 },
      image: { w: 640, h: 400, mask: 'round', radius: 24 }, shape: { w: 320, h: 220, shape: 'round', fill: 'accent', color: 'ink', fs: 30, html: '' },
      line: { w: 400, h: 0, stroke: 'accent', sw: 5, arrow: 'none' }, icon: { w: 140, h: 140, name: '불', color: 'accent' },
      table: { w: 1000, h: 300, rows: [['구분', '내용', '비고'], ['', '', ''], ['', '', '']], head: true, fs: 28 },
      chart: { w: 860, h: 460, kind: 'bar', data: [['가', 12], ['나', 19], ['다', 27]], fs: 24, color: 'accent' },
      embed: { w: 960, h: 540, url: '', radius: 16 },
      widget: { w: 230, h: 230, kind: 'countdown', sec: 10, unit: '초' },
    }[type] || {};
    const e = Object.assign({ id: uid(), type }, D, more || {}); if (w > 12 || h > 12) { e.w = Math.round(w); e.h = Math.round(h); }
    e.x = Math.round(x); e.y = Math.round(y); return e;
  }

  /* ---------- 장 유형으로 그린 장을 요소 단위로 풀기 (PPTX 내보내기도 이것을 쓴다) ----------
     화면 밖에 그려 본 뒤 글 · 카드 · 그림 · 선의 자리와 모양을 재서 자유 요소로 옮긴다. */
  function explode(deck, s, i, total) {
    const host = document.createElement('div'); host.style.cssText = 'position:fixed;left:-99999px;top:0;width:1920px;height:1080px;overflow:hidden'; document.body.appendChild(host);
    const el = slideEl(deck, Object.assign({}, s, { els: [] }), i, total); el.style.transform = 'none'; host.appendChild(el); fit(el);
    const o = el.getBoundingClientRect(); const pal = palette(deck); const out = [];
    const rgba = c => (String(c).match(/[\d.]+/g) || []).map(Number);
    const token = c => { const m = rgba(c); if (m.length < 3 || m[3] === 0) return 'none'; const h = '#' + m.slice(0, 3).map(v => (v | 0).toString(16).padStart(2, '0')).join('').toUpperCase(); const solid = m[3] == null || m[3] > .95; const k = solid && Object.keys(pal).find(k => typeof pal[k] === 'string' && pal[k].toUpperCase() === h); return k || (solid ? h : `rgba(${m.slice(0, 4).join(',')})`); };
    const alpha = c => { const m = rgba(c); return m.length < 3 ? 0 : m[3] == null ? 1 : m[3]; };
    const box = n => { const r = n.getBoundingClientRect(); return { x: Math.round(r.left - o.left), y: Math.round(r.top - o.top), w: Math.round(r.width), h: Math.round(r.height) }; };
    const zoomOf = n => { let z = 1; for (let x = n; x && x !== el; x = x.parentElement) z *= parseFloat(x.style.zoom) || 1; return z; }; // 본문 줄임 · 제목 배율을 모두 곱한다
    const INLINE = { EM: 1, B: 1, SPAN: 1, SMALL: 1, BR: 1, STRONG: 1, I: 1, U: 1 };
    const isLeaf = n => n.textContent.trim() && [...n.children].every(ch => INLINE[ch.tagName] && getComputedStyle(ch).display.startsWith('inline'));
    const ser = (n, base) => [...n.childNodes].map(ch => {
      if (ch.nodeType === 3) return E(ch.textContent); if (ch.nodeType !== 1) return ''; if (ch.tagName === 'BR') return '<br>'; if (ch.tagName === 'MARK') return `<mark>${ser(ch, getComputedStyle(ch))}</mark>`;
      const cs = getComputedStyle(ch); const st = []; if (cs.color !== base.color) { const t = token(cs.color); st.push('color:' + (TOKENS[t] ? `var(${TOKENS[t]})` : t)); }
      const r = parseFloat(cs.fontSize) / parseFloat(base.fontSize); if (Math.abs(r - 1) > .04) st.push(`font-size:${Math.round(r * 100) / 100}em`);
      if (cs.fontWeight !== base.fontWeight) st.push('font-weight:' + cs.fontWeight);
      const inner = ser(ch, cs); return st.length ? `<span style="${st.join(';')}">${inner}</span>` : inner;
    }).join('');
    const visit = n => {
      if (n.nodeType !== 1 || n.classList.contains('ts-stairs') || n.classList.contains('ts-mark') || n.tagName.toLowerCase() === 'svg') return;
      const cs = getComputedStyle(n); if (cs.display === 'none') return; const b = box(n), z = zoomOf(n);
      const card = n.classList.contains('ts-card');
      if (n.classList.contains('ts-pic')) { const im = s.image || {}; if (im.src) out.push(Object.assign(newEl('image', b.x, b.y, b.w, b.h), { src: im.src, zoom: im.zoom, px: im.px, py: im.py, mask: 'round', radius: 26, shadow: true })); if (im.caption) out.push(Object.assign(newEl('text', b.x + 30, b.y + b.h - 56, b.w - 60, 40), { html: F(im.caption), fs: 22, color: '#FFFFFF' })); return; }
      if (n.tagName === 'TABLE') { out.push(Object.assign(newEl('table', b.x, b.y, b.w, b.h), { rows: [...n.rows].map(r => [...r.cells].map(c => c.textContent)), head: true, fs: Math.round(parseFloat(cs.fontSize) * z) })); return; }
      if (n.tagName === 'I') { if (b.w > 8 && alpha(cs.backgroundColor)) out.push(Object.assign(newEl('shape', b.x, b.y, b.w, b.h), { shape: 'rect', fill: token(cs.backgroundColor), html: '' })); return; }
      if (card) out.push(Object.assign(newEl('shape', b.x, b.y, b.w, b.h), { shape: 'card', radius: Math.round(parseFloat(cs.borderTopLeftRadius) * z), html: '' }, n.matches('.last, .b') ? { stroke: 'accent', sw: 2 } : {}, n.closest('[data-step]') ? { step: +n.closest('[data-step]').dataset.step, anim: ANIMS[s.itemAnim] ? s.itemAnim : 'rise' } : {}));
      else {
        if (parseFloat(cs.borderTopWidth) >= 1 && b.w > 40) out.push(Object.assign(newEl('line', b.x, b.y, b.w, 0), { h: 0, stroke: 'line', sw: 2 }));
        if (parseFloat(cs.borderBottomWidth) >= 1 && b.w > 40) out.push(Object.assign(newEl('line', b.x, b.y + b.h, b.w, 0), { h: 0, stroke: 'line', sw: 2 }));
      }
      if (isLeaf(n)) {
        const al = cs.textAlign === 'center' ? 'center' : cs.textAlign === 'right' || cs.textAlign === 'end' ? 'right' : 'left'; const fs = parseFloat(cs.fontSize) * z;
        const outline = parseFloat(cs.webkitTextStrokeWidth) > 0; const pl = card ? parseFloat(cs.paddingLeft) * z : 0, pt = card ? parseFloat(cs.paddingTop) * z : 0;
        const e = Object.assign(newEl('text', b.x + pl, b.y + pt, b.w - pl * 2 + 12, b.h - pt * 2), { h: Math.max(10, Math.round(b.h - pt * 2)), html: (n.tagName === 'LI' ? '– ' : '') + ser(n, cs), fs: Math.round(fs * 10) / 10, color: outline ? 'accent' : token(cs.color), align: al, lh: Math.round(parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) * 100) / 100 || 1.4, weight: +cs.fontWeight || 400 });
        if (/mono/i.test(cs.fontFamily.split(',')[0])) e.font = 'mono'; const ls = parseFloat(cs.letterSpacing) / parseFloat(cs.fontSize); if (ls && Math.abs(ls) > .005) e.ls = Math.round(ls * 1000) / 1000;
        if (outline) e.outline = true; const sp = n.closest('[data-step]'); if (sp) { e.step = +sp.dataset.step; e.anim = ANIMS[s.itemAnim] ? s.itemAnim : 'rise'; }
        if (cs.textTransform === 'uppercase') e.html = e.html.replace(/>[^<]+|^[^<]+/g, m => m.toUpperCase());
        if (!card && alpha(cs.backgroundColor) > .5) Object.assign(e, { fill: token(cs.backgroundColor), radius: Math.round(parseFloat(cs.borderTopLeftRadius) * z), valign: 'middle', align: 'center', x: b.x, w: b.w, lh: 1.2 });
        out.push(e); return;
      }
      [...n.children].forEach(visit);
    };
    visit(el.querySelector('.ts-body')); host.remove();
    return out;
  }
  return { cleanRaw, embedKind, embedPlayer, E, F, pad, MARK, LAYOUTS, FIELD_LABEL, ITEM_LABEL, MOTIONS, TONES, THEMES, themeOf, isLight, ANIMS, EMPHS, EXITS, TRANSITIONS, SFX, sfx, trOf, live, morph, PALETTE, palette, TOKENS, col, SHAPES, MASKS, CHARTS, slideEl, fit, thumb, countUp, uid, blank, isVideo, newEl, elInner, elStyle, elHtml, clean, explode, bgOf, cssUrl };
})();
