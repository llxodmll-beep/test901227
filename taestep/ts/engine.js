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
  const ANIMS = { swing: '문처럼 돌아 들어오기(3D)', swingr: '오른쪽을 축으로 돌아 들어오기(3D)', fold: '위에서 접혀 내려오기(3D)', flap: '글자가 한 자씩 돌아서 서기(3D)', rise: '아래에서 떠오르기', fade: '서서히 나타나기', drop: '위에서 내려오기', left: '왼쪽에서', right: '오른쪽에서', zoom: '커지며 나타나기', pop: '튀어나오기', wipe: '닦아내듯', blur: '흐림에서 선명하게', flip: '넘기듯', chars: '글자마다 차례로', type: '타자기(한 자씩 찍힘)', scramble: '글자 해독(암호가 풀리듯)', mask: '가림막에서 올라오기', path: '경로 따라 움직이기(모션 패스)', pull: '멀리서 당겨 들어오기(전경 → 확대)', turn: '3D 돌아 들어오기', pin: '핀 떨어지기 + 파문', slice: '줄무늬로 썰려 나타나기', stack: '눕혀 떨어진 뒤 일어서기(판 쌓기)', iris: '원형으로 열리기', track: '자간 벌어지며 나타나기(글)', none: '효과 없이 바로' };   /* slice · stack · iris · track(2026-12-25): 레퍼런스 022 의 움직임 — slice 는 요소의 sliceN(줄 수, 기본 8) */   /* path · turn · pin(2026-12-14): 경로는 요소의 path(장 기준 좌표의 SVG 경로 — 요소 가운데가 따라감) */   /* type · scramble · mask: 2026-12-14 모션 레퍼런스 교안과 함께 더함 */
  const EMPHS = { pulse: '두근(커졌다 돌아옴)', shake: '흔들기', glow: '빛나기', blink: '깜빡임', mark: '형광펜 칠하기(글 안의 ==형광== · mark)', under: '밑줄 긋기(글 안의 밑줄 u)' };
  /* 글자 빠르기(chSpd · 2026-12-31): 한 자씩 나오는 등장(타자기 · 글자마다 · 돌아서 서기)에서 글자와 글자 사이 간격의 배수. 없으면 전과 같은 기본 */
  const CHSPD = { slow2: ['아주 느리게', 3], slow: ['느리게', 1.6], fast: ['빠르게', .55], fast2: ['아주 빠르게', .3] }, CHGAP = { type: [62, 140], chars: [42, 1000], flap: [40, 850] };
  const chGap = (anim, spd) => CHGAP[anim] ? CHGAP[anim][0] * (CHSPD[spd] ? CHSPD[spd][1] : 1) / 1000 : 0; // 한 자에 걸리는 초
  const scTime = (dur, spd) => Math.max(500, (+dur > 0 ? +dur : .8) * 1400) * (CHSPD[spd] ? CHSPD[spd][1] : 1) / 1000; // 글자 해독이 다 풀릴 때까지 걸리는 초(글자 수와 상관없음)
  const chTime = e => { if (e.anim === 'scramble') return scTime(e.dur, e.chSpd); const g = CHGAP[e.anim]; if (!g) return 0; const d = document.createElement('div'); d.innerHTML = clean(String(e.html || '')); const n = [...d.textContent.replace(/\s+/g, '')].length; return n ? (n - 1) * chGap(e.anim, e.chSpd) + g[1] / 1000 : 0; }; // 다 나올 때까지 걸리는 초
  const KEEP = { mark: 1, under: 1 }; /* 한 번 칠하면 그대로 남는 강조(되돌아와도 칠해진 채) */
  const EXITS = { fade: '서서히 사라지기', fall: '아래로 떨어지기', zoom: '작아지며 사라지기', none: '바로 사라지기', under: '새 장면이 덮은 뒤 내리기' };
  /* 가속 곡선(요소의 ease, 2026-12-24): 없으면 효과마다 정해 둔 기본 곡선. 글자마다 · 타자기 · 해독 효과에는 먹지 않는다 */
  const EASES = { walk: 1, linear: '같은 빠르기 (linear)', in: '천천히 출발 (ease-in)', out: '천천히 멈추기 (ease-out)', inout: '천천히 출발 · 멈추기 (ease-in-out)', back: '살짝 넘쳤다 돌아오기 (back)' };
  const EASE_CSS = { linear: 'linear', in: 'cubic-bezier(.55, 0, .9, .4)', out: 'cubic-bezier(.1, .7, .2, 1)', inout: 'cubic-bezier(.65, 0, .35, 1)', back: 'cubic-bezier(.3, 1.5, .5, 1)', walk: 'cubic-bezier(.3, .13, .7, .87)' };   /* walk = 천천히 발을 떼고 천천히 멈춤 */
  const TRANSITIONS = { fade: '부드럽게 겹치기', slide: '옆으로 밀어내기', up: '위로 밀어 올리기', cover: '옆에서 덮기', wipe: '닦아내기', zoom: '다가오며 나타나기', blur: '흐려졌다 선명하게', morph: '모핑 (같은 요소가 이동 · 변형)', iris: '원형으로 열기', none: '효과 없음' };
  const TONES = { left: '왼쪽을 어둡게', right: '오른쪽을 어둡게', bottom: '아래를 어둡게', full: '전체를 고르게', none: '덮지 않음' };
  const THEMES = { paper: '페이퍼 (흰색 · 남색) — 기본', midnight: '미드나잇 (남색 · 청록)', ember: '엠버 (검정 · 주황)', cocoa: '코코아 (짙은 초콜릿 · 금빛)', band: '밴드 (흰 바탕 · 평평한 파란 띠)', warm: '웜 (따뜻한 회색 · 숯색)', blue: '블루 리포트 (하늘색 바탕 · 둥근 흰 카드)' };
  const LIGHT = ['paper', 'band', 'warm', 'blue'];
  const isLight = deck => LIGHT.includes(themeOf(deck)); /* 밝은 테마: paper · band · warm · blue(밝은 규칙 T-paper 를 함께 씀) */
  const themeOf = deck => THEMES[deck && deck.theme] ? deck.theme : 'paper'; // 테마를 정하지 않은 교안은 밝은 테마
  /* 테마 색(engine.css 와 같은 값) — PPTX 내보내기처럼 CSS 를 못 쓰는 곳에서 쓴다 */
  const PALETTE = {
    midnight: { title: '#FFFFFF', fg: '#EAF0F8', muted: '#93A4BC', accent: '#4DEBFF', ink: '#04121F', bg: '#06101E', bg2: '#0B1B33', shade: [6, 16, 30] },
    cocoa: { title: '#FFF9F2', fg: '#F3EAE0', muted: '#B9A796', accent: '#E3B877', ink: '#1A110D', bg: '#1A110D', bg2: '#2A1C15', shade: [26, 17, 13] },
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
      /* flame(2026-12-25): 움직이는 불꽃 그림(투명 배경의 반복 재생 그림, f.src) — x · y = 불꽃 밑동 가운데, r = 너비 */
      if (t === 'flame' && f.src) return `<i class="ts-fxl ts-fx-flame" style="${at}"><img src="${E(String(f.src))}" alt="" draggable="false"></i>`;
      if (t === 'beacon' || t === 'glow' || t === 'smoke' || t === 'aura') return `<i class="ts-fxl ts-fx-${t}" style="${at}"></i>`;
      if (t === 'embers') { const k = Math.round(n(f.n, 10, 1, 24)); let o = '';
        for (let j = 0; j < k; j++) { const q = ((i + 1) * 7919 + j * 104729) % 1000 / 1000, q2 = ((i + 3) * 6151 + j * 15485863) % 1000 / 1000; o += `<b style="left:${Math.round(q * 100)}%;--d:${(d + q2 * 9).toFixed(2)}s;--u:${(5 + q * 6).toFixed(1)}s;--w:${Math.round((q2 - .5) * 160)}%;--wq:${Math.round((q2 - .5) * 160)}cqw;--z:${(.5 + q * .9).toFixed(2)}"></b>`; }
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
    /* 대표 그림을 영상 뒤의 바탕(.ts-bg-zoom)에도 깐다 — 영상 칸에 깔면 그 칸이 다시 그려지는 동안 함께 빈다: 영상이 시작되거나 받아 둔 것으로 갈아 끼우는 순간 바탕색이 번쩍이던 것을 막는다 */
    else if (g.src && isVideo(g.src)) { const po = String((s.bg || {}).poster || ''), fx = fxHtml((s.bg || {}).fx);   // 영상 배경: 첫 그림(poster)을 먼저 보이고, 그림과 같은 효과(fx)를 위에 얹는다
      img = `<div class="ts-bg-zoom"${po && !isVideo(po) ? ` style="background:url('${cssUrl(po)}') center / cover"` : ''}><video class="ts-bg-img" src="${E(g.src)}"${po && !isVideo(po) ? ` poster="${E(po)}"` : ''} muted loop playsinline preload="metadata"></video>${fx ? `<div class="ts-bg-img ts-bg-fxonly">${fx}</div>` : ''}</div>`; }
    else if (g.src) img = `<div class="ts-bg-zoom" style="transform:scale(${g.zoom});transform-origin:${g.pos}"><div class="ts-bg-img kb-${E(g.motion)}" style="background-image:url('${cssUrl(g.src)}');background-position:${g.pos};${g.fit ? 'background-size:contain;background-repeat:no-repeat;' : ''}--kb-dur:${Math.round(300 / g.speed) / 10}s;--kb-amt:${g.amt}">${fxHtml((s.bg || {}).fx)}</div></div>`;
    else if (Array.isArray((s.bg || {}).fx) && s.bg.fx.length) img = `<div class="ts-bg-zoom"><div class="ts-bg-img ts-bg-fxonly">${fxHtml(s.bg.fx)}</div></div>`;   // 그림 없이 색 바탕에 효과만
    const ba = (s.bg || {}).src ? altOf(s.bg) : '';   // 배경 설명 글: 이 장이 직접 고른 배경에만
    return `<div class="ts-bg"${ba ? ` role="img" aria-label="${E(ba)}"` : ''}${g.fill ? ` style="background:${E(g.fill)}"` : ''}>${img}<div class="ts-bg-shade tone-${E(g.tone)}" style="--dim:${g.dim}${g.shade && g.src ? `;background:rgba(${g.shade},${g.dim})` : ''}"></div><div class="ts-bg-fx"></div></div>`;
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
  const SHAPES = { rect: '사각형', round: '둥근 사각형', ellipse: '원', card: '카드(유리)', triangle: '삼각형', diamond: '마름모', hexagon: '육각형', pentagon: '오각형', star: '별', arrow: '화살 블록', chevron: '갈매기', speech: '말풍선', block: '입체 블록', penO: '손글씨 동그라미', penX: '손글씨 가위표', penV: '손글씨 체크', penArrow: '손글씨 화살표' };
  const POLY = {
    triangle: '50,0 100,100 0,100', diamond: '50,0 100,50 50,100 0,50', hexagon: '25,0 75,0 100,50 75,100 25,100 0,50', pentagon: '50,0 100,38 81,100 19,100 0,38',
    star: '50,0 61,35 98,35 68,57 79,91 50,70 21,91 32,57 2,35 39,35', arrow: '0,28 60,28 60,0 100,50 60,100 60,72 0,72', chevron: '0,0 72,0 100,50 72,100 0,100 28,50', speech: '0,0 100,0 100,74 46,74 24,100 26,74 0,74',
  };
  const MASKS = { none: '없음', round: '둥근 모서리', circle: '원', hexagon: '육각형', arch: '아치', diamond: '마름모' };
  const MASK_CSS = { circle: 'border-radius:50%;', arch: 'border-radius:999px 999px 0 0;', hexagon: 'clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);', diamond: 'clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);' };
  const CHARTS = { bar: '세로 막대', hbar: '가로 막대', line: '꺾은선', pie: '원형', donut: '도넛' };
  /* 그림 자르기: 틀(요소 크기) 안에서 zoom 배 확대하고 (px, py)% 지점을 보여 준다 */
  /* 그림 설명 글(alt · 2026-12-27): 화면에는 안 보이고 화면을 소리로 읽어 주는 프로그램이 읽는다. 비우면 꾸밈으로 보고 건너뛴다.
     그림 요소는 바깥 틀 하나에만 붙인다 — 걷는 인물 · 영상처럼 안에 그림이 여러 겹이어도 한 번만 읽히게 */
  const altOf = o => String((o && o.alt) || '').replace(/\s+/g, ' ').trim();
  function imgInner(im) {
    const z = Math.max(1, +im.zoom || 1), px = im.px == null ? 50 : +im.px, py = im.py == null ? 50 : +im.py;
    const f = [+im.sepia ? `sepia(${+im.sepia}%)` : '', +im.blur ? `blur(${+im.blur}px)` : '', im.br != null && +im.br !== 100 ? `brightness(${+im.br}%)` : '', im.ct != null && +im.ct !== 100 ? `contrast(${+im.ct}%)` : '', im.sat != null && +im.sat !== 100 ? `saturate(${+im.sat}%)` : '', im.gray ? 'grayscale(1)' : ''].filter(Boolean).join(' ');
    if (im.vsrc && isVideo(im.vsrc)) return `<video class="ts-img ts-vid" src="${E(im.vsrc)}"${im.src ? ` poster="${E(im.src)}"` : ''} muted${im.loop === false ? (+im.loopAt ? ` data-loopat="${+im.loopAt}"` : '') : ' loop'} playsinline preload="metadata" style="${im.src && /\.mp4(\?|$)/i.test(im.vsrc) && !isVideo(im.src) ? `background:url('${cssUrl(im.src)}') ${px}% ${py}% / ${im.fit === 'contain' ? 'contain' : im.fit === 'fill' ? '100% 100%' : 'cover'} no-repeat;` : ''}object-position:${px}% ${py}%;transform:scale(${im.flip ? -z : z}, ${im.flipV ? -z : z});transform-origin:${px}% ${py}%;${im.fit === 'contain' ? 'object-fit:contain;' : im.fit === 'fill' ? 'object-fit:fill;' : ''}${f ? 'filter:' + f : ''}"></video>`;
    return `<img class="ts-img" src="${E(im.src)}" alt="${im.type ? '' : E(altOf(im))}" draggable="false" style="object-position:${px}% ${py}%;transform:scale(${im.flip ? -z : z}, ${im.flipV ? -z : z});transform-origin:${px}% ${py}%;${im.fit === 'contain' ? 'object-fit:contain;' : im.fit === 'fill' ? 'object-fit:fill;' : ''}${f ? 'filter:' + f : ''}">`;
  }
  function chartSvg(e) {
    const W = Math.max(60, e.w), H = Math.max(60, e.h), fs = +e.fs || 24, kind = CHARTS[e.kind] ? e.kind : 'bar';
    const data = (e.data || []).map(r => [String(r[0] == null ? '' : r[0]), +String(r[1]).replace(/,/g, '') || 0]).slice(0, 12);
    const max = Math.max(1, ...data.map(d => d[1])); const u = E(e.unit || ''); const fmt = v => (Math.round(v * 100) / 100).toLocaleString('en-US') + u;
    const hs = new Set(String(e.hi == null ? '' : e.hi).split(/[^0-9]+/).filter(Boolean).map(Number)); /* hi: 강조할 항목 번호(1부터 · 여러 개는 쉼표) — 그 막대 · 점 · 조각만 hiColor(기본 강조색), 나머지는 color(안 정했으면 회색) */
    const c = hs.size && !e.color ? '#AAB4C8' : col(e.color || 'accent'), hc = col(e.hiColor || 'accent'), cf = i => hs.has(i + 1) ? hc : c, vw = i => hs.has(i + 1) ? 800 : 600; let g = ''; const ca = !hs.size && (!e.color || e.color === 'accent'); /* 강조색 그대로인 차트: 테마가 여러 색을 줄 수 있게(.ca) */
    if (kind === 'bar' || kind === 'line') {
      const top = fs * 1.9, bot = fs * 1.9, ph = H - top - bot, sw = W / Math.max(1, data.length), bw = Math.min(sw * .58, 150);
      g += `<line x1="0" y1="${H - bot}" x2="${W}" y2="${H - bot}" stroke="var(--line)" stroke-width="2"/>`;
      const pts = data.map((d, i) => [sw * i + sw / 2, H - bot - ph * d[1] / max]);
      if (kind === 'line') g += `<polyline class="cg-d" pathLength="1" points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;
      data.forEach((d, i) => {
        const [x, y] = pts[i];
        g += kind === 'bar' ? `<rect class="cg-y" style="--k:${i}" x="${x - bw / 2}" y="${y}" width="${bw}" height="${Math.max(0, H - bot - y)}" rx="8" fill="${cf(i)}"/>` : `<circle class="cg-p" style="--k:${i}" cx="${x}" cy="${y}" r="${hs.has(i + 1) ? 12 : 9}" fill="${hs.has(i + 1) ? hc : 'var(--bg)'}" stroke="${cf(i)}" stroke-width="5"/>`;
        if (e.values !== false) g += `<text class="cg-v" style="--k:${i}" x="${x}" y="${y - fs * .55}" text-anchor="middle" font-size="${fs}" font-weight="${vw(i)}" fill="var(--title)">${fmt(d[1])}</text>`;
        g += `<text x="${x}" y="${H - bot + fs * 1.35}" text-anchor="middle" font-size="${fs * .86}" fill="var(--muted)">${E(d[0])}</text>`;
      });
    } else if (kind === 'hbar') {
      const lw = Math.min(W * .34, fs * 9), rh = H / Math.max(1, data.length), bh = Math.min(rh * .56, 64), pw = W - lw - fs * 4.5;
      data.forEach((d, i) => {
        const y = rh * i + rh / 2; const w = Math.max(2, pw * d[1] / max);
        g += `<text x="${lw - 16}" y="${y + fs * .34}" text-anchor="end" font-size="${fs * .92}" fill="var(--fg)">${E(d[0])}</text><rect class="cg-x" style="--k:${i}" x="${lw}" y="${y - bh / 2}" width="${w}" height="${bh}" rx="8" fill="${cf(i)}"/>`;
        if (e.values !== false) g += `<text class="cg-v" style="--k:${i}" x="${lw + w + 14}" y="${y + fs * .34}" font-size="${fs}" font-weight="${vw(i)}" fill="var(--title)">${fmt(d[1])}</text>`;
      });
    } else {
      const sum = data.reduce((a, d) => a + d[1], 0) || 1, r = Math.min(H, W * .56) / 2 - 6, cx = r + 6, cy = H / 2, ir = kind === 'donut' ? r * .58 : 0; let a0 = -Math.PI / 2;
      const op = [1, .72, .5, .34, .22, .14, .6, .42, .28, .18, .1, .08];
      data.forEach((d, i) => {
        const a1 = a0 + Math.PI * 2 * d[1] / sum, big = a1 - a0 > Math.PI ? 1 : 0, p = (a, q) => `${cx + q * Math.cos(a)},${cy + q * Math.sin(a)}`;
        g += data.length === 1 ? `<circle class="cg-s" style="--k:${i};transform-origin:${cx}px ${cy}px" cx="${cx}" cy="${cy}" r="${r}" fill="${c}"/>` : `<path class="cg-s" style="--k:${i};transform-origin:${cx}px ${cy}px" d="M${p(a0, r)} A${r},${r} 0 ${big} 1 ${p(a1, r)} L${p(a1, ir)} ${ir ? `A${ir},${ir} 0 ${big} 0 ${p(a0, ir)}` : ''}Z" fill="${cf(i)}" opacity="${hs.has(i + 1) ? 1 : op[i]}" stroke="var(--bg)" stroke-width="3"/>`;
        const ly = cy - (data.length - 1) * fs * .8 + i * fs * 1.6;
        g += `<rect x="${cx + r + 40}" y="${ly - fs * .62}" width="${fs * .8}" height="${fs * .8}" rx="5" fill="${cf(i)}" opacity="${hs.has(i + 1) ? 1 : op[i]}"/><text x="${cx + r + 40 + fs * 1.2}" y="${ly + fs * .1}" font-size="${fs * .92}" fill="var(--fg)">${E(d[0])}${e.values !== false ? ` <tspan font-weight="600" fill="var(--title)">${fmt(d[1])}${e.pct ? ` (${Math.round(d[1] / sum * 100)}%)` : ''}</tspan>` : ''}</text>`; a0 = a1;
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
      /* 납작한 모양: 숫자를 눈금 바깥에 두어 바늘이 숫자를 가리지 않는다 */
      if (e.look === 'flat') { let t = '', m = ''; for (let x = 0; x <= max; x += 10) { const big = x % 50 === 0, a = P(x, 148), b = P(x, big ? 122 : 136); t += `<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" stroke="${big ? '#ECE9E2' : '#8B877F'}" stroke-width="${big ? 4 : 2}"/>`; if (big) { const p = P(x, 178); m += `<text x="${p[0].toFixed(1)}" y="${(p[1] + 12).toFixed(1)}" text-anchor="middle" font-size="36" fill="#D6D2C9">${x}</text>`; } }
        return `<svg class="wg-gsvg wg-flat${v < red ? ' low' : ''}" viewBox="0 0 400 400" width="100%" height="100%" aria-label="압력계"><circle cx="200" cy="200" r="156" fill="#17181A"/><path d="${arc(0, red, 148)}" stroke="#F2705F" stroke-width="16" fill="none" class="wg-zr"/><path d="${arc(red, grn, 148)}" stroke="#4A4946" stroke-width="16" fill="none"/><path d="${arc(grn, max, 148)}" stroke="#AFC98A" stroke-width="16" fill="none"/>${t}<g class="wg-num">${m}<text class="wg-read" x="200" y="322" text-anchor="middle" font-size="84" fill="#F4F1EA">${v}</text></g><text x="200" y="352" text-anchor="middle" font-size="26" fill="#B9B4AA" font-weight="600">bar</text>
          <g class="wg-ndl" style="transform:rotate(${A(0)}deg)" data-to="${A(v)}" data-from="${A(0)}"><g class="wg-ndl-q"><path d="M200 60 L207 200 L200 228 L193 200 Z" fill="#E8A45C"/></g></g><circle cx="200" cy="200" r="18" fill="#ECE9E2"/><circle cx="200" cy="200" r="6" fill="#17181A"/></svg>`; }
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
    txt: (c, k) => c.mmss ? Math.floor(k / 60) + ':' + String(k % 60).padStart(2, '0') : String(k),   /* mmss: 쉬는 시간처럼 긴 시계는 분:초로 · look:'dark' 는 어두운 장용 */
    html(e) { const s = Math.max(1, Math.min(3600, Math.round(+e.sec || 10)));
      return `<div class="wcd${e.mmss ? ' mmss' : ''}${e.look === 'dark' ? ' dk' : ''}"><svg viewBox="0 0 200 200" aria-hidden="true"><circle class="wcd-bg" cx="100" cy="100" r="90"/><circle class="wcd-ring" cx="100" cy="100" r="90" pathLength="100"/></svg><div class="wcd-n"><b>${WG.countdown.txt(e, s)}</b><span>${E(e.unit || '초')}</span></div></div>`; },
    stop(n) { if (n._cdRaf) cancelAnimationFrame(n._cdRaf); n._cdRaf = 0; },
    show(n, c, left) { const s = Math.max(1, Math.round(+c.sec || 10)); const b = n.querySelector('.wcd-n b'), r = n.querySelector('.wcd-ring'); const k = Math.ceil(left - 1e-6);
      const tx = WG.countdown.txt(c, k); if (b && b.textContent !== tx) { b.textContent = tx; if (n._cdOn && c.snd && k > 0 && k <= 3) sfx('tick', .6); }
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
      return `<div class="wa${c.look === 'flat' ? ' wa-flat' : c.look === 'field' ? ' wa-flat wa-field' : ''}"><div class="wa-cyl"><div class="wa-tank"><i class="wa-air" style="--lv:${P / 300}"></i><i class="wa-gloss"></i><i class="wa-neck"></i></div><div class="wa-cap"><b class="wa-v">${V}</b> L 용기</div></div>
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
      const F = e.look === 'flat'; /* 큰 화면 진행판: 지금 차례 · 남은 시간을 크게, 차례표는 일곱 칸씩 두 줄 */
      return `<div class="wr${F ? ' wr-flat' : ''}"><div class="wr-hd"><span>${E(e.cap || '회전표 · 교육 시작부터 지난 시간')}</span><b class="wr-clock">—:—</b></div>${F ? `<div class="wr-big"><b class="wb-no"></b><span class="wb-t"><em></em><span></span></span><b class="wb-left"></b><i class="wb-bar"><i></i>${(Array.isArray(e.phases) ? e.phases : []).slice(1).map(x => `<u style="left:${(+x[0] / len * 100).toFixed(2)}%"></u>`).join('')}</i><span class="wb-nx"><span></span><b></b></span></div>` : ''}
        <div class="wr-rows${c2 ? ' wr-c2' : ''}"${c2 ? ` style="grid-template-rows:repeat(${Math.ceil(g.length / 2)},auto)"` : ''}>${g.map((x, i) => `<div class="wr-row" data-i="${i}"><i class="wr-fill"></i><b class="wr-no">${i + 1}${U}</b><span class="wr-tm">${hm(s0 + i * len)} – ${hm(s0 + (i + 1) * len)}</span><span class="wr-pp">${E(x)}</span><span class="wr-tag"></span></div>`).join('')}</div>
        <div class="wr-ft"><span class="wr-now">▶ 를 누르면 실습 시계가 갑니다</span><span class="wr-btns"><button type="button" data-a="go" title="실습 시작(교육 ${s0}분째부터) · 다시 누르면 멈춤">▶ 시작</button><button type="button" data-a="m" title="1분 되돌리기">−1분</button><button type="button" data-a="p" title="1분 앞으로">+1분</button><button type="button" data-a="snd" title="회전 · 대기 알림 소리 켜기/끄기">🔔</button><button type="button" data-a="x" title="처음 상태로">↺</button></span></div></div>`; },
    init(n, c) { const K = 'taestep:wg-rot:' + (c.key || c.id || 'x'); const len = (+c.len || 12) * 60, s0 = (c.start == null || c.start === '' ? 28 : +c.start || 0) * 60, G = (c.groups || []).length, U = c.unit || '조', NX = c.nextTag || '대기선으로'; const ph = Array.isArray(c.phases) ? c.phases : [];
      const ld = () => { try { return JSON.parse(localStorage.getItem(K) || '{}'); } catch (x) { return {}; } }; const sv = o => { try { localStorage.setItem(K, JSON.stringify(o)); } catch (x) { } };
      let S = ld(); if (S.snd == null) S.snd = 1; let last = null;
      const el = () => S.t0 ? (S.pz ? S.pz : Date.now()) / 1000 - S.t0 : null; /* 교육 시작부터 지난 초 */
      const beep = (k) => { if (!S.snd) return; try { const A = WG._ac || (WG._ac = new (window.AudioContext || window.webkitAudioContext)()); const t = A.currentTime; (k === 'turn' ? [660, 880, 990] : [740, 740]).forEach((f, i) => { const o = A.createOscillator(), v = A.createGain(); o.type = 'sine'; o.frequency.value = f; v.gain.setValueAtTime(0, t + i * .22); v.gain.linearRampToValueAtTime(.18, t + i * .22 + .02); v.gain.exponentialRampToValueAtTime(.001, t + i * .22 + .5); o.connect(v).connect(A.destination); o.start(t + i * .22); o.stop(t + i * .22 + .55); }); } catch (x) { } };
      const f2 = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`, f3 = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
      const slide = () => n.closest('.ts-slide');
      const hot = p => { const sl = slide(); if (sl) ph.forEach(x => { const d = x[3] && sl.querySelector(`.ts-el[data-el="${x[3]}"]`); if (d) d.classList.toggle(c.look === 'flat' ? 'wg-on' : 'wg-hot', x === p); }); };
      const B = n.querySelector('.wr-big'), GP = c.groups || [];
      /* 큰 칸: 시작 전에는 첫 차례를 흐리게, 끝나면 「끝」 */
      const big = (s, ci, nx, pc) => { const q = x => B.querySelector(x), i = s == null || s < s0 ? 0 : ci, live = ci >= 0; B.classList.toggle('live', live); B.classList.toggle('call', nx >= 0);
        q('.wb-no').innerHTML = i < 0 ? '<small class="wb-end">끝</small>' : `${i + 1}<small>${E(U)}</small>`; B.classList.toggle('on', s != null); q('.wb-t em').textContent = live ? (pc ? pc[2] : '지금') : i < 0 ? '실습 끝' : '시작 전'; q('.wb-t span').innerHTML = E(i < 0 ? '장비 정리 · 활동지 풀이' : GP[i] || '').replace(/^(.*?) · (.*)$/, '<span>$1 ·</span> <span>$2</span>');
        const a = s0 + i * len; q('.wb-left').textContent = i < 0 ? '' : f2(live ? a + len - s : len); q('.wb-bar > i').style.setProperty('--p', live ? ((s - a) / len).toFixed(4) : i < 0 ? 1 : 0);
        const k = nx >= 0 ? nx : live ? ci + 1 : i < 0 ? G : 1, has = k < G; q('.wb-nx > span').textContent = has ? `다음 ${k + 1}${U}　${GP[k] || ''}` : live ? '마지막 차례' : ''; q('.wb-nx > b').textContent = has && nx >= 0 ? NX : ''; };
      const paint = () => { const s = el(); const run = !!S.t0 && !S.pz; const go = n.querySelector('[data-a="go"]'); go.textContent = !S.t0 ? '▶ 시작' : S.pz ? '▶ 이어서' : '⏸ 멈춤'; n.querySelector('[data-a="snd"]').classList.toggle('off', !S.snd); n.classList.toggle('run', run);
        n.querySelector('.wr-clock').textContent = s == null ? '—:—' : f3(Math.max(0, s)); let now = '▶ 를 누르면 실습 시계가 갑니다', ci = -1, pc = null, nx = -1;
        n.querySelectorAll('.wr-row').forEach((r, i) => { const a = s0 + i * len, b = a + len; const st = s == null ? '' : s >= b ? 'done' : s >= a ? 'cur' : a - s <= 120 ? 'next' : ''; r.className = 'wr-row' + (st ? ' ' + st : ''); r.style.setProperty('--p', st === 'cur' ? ((s - a) / len).toFixed(4) : st === 'done' ? 1 : 0);
          r.querySelector('.wr-tag').textContent = st === 'done' ? '✓ 끝' : st === 'cur' ? f2(b - s) + ' 남음' : st === 'next' ? NX : '';
          if (st === 'cur') { ci = i; const t = s - a; pc = ph.find(x => t >= x[0] * 60 && t < x[1] * 60) || null; now = `지금 ${i + 1}${U}${pc ? ' · ' + pc[2] : ''}`; } if (st === 'next') nx = i; });
        if (ci < 0 && s != null) now = s < s0 ? `실습 시작까지 ${f2(s0 - s)}${nx >= 0 ? ` · 1${U} 대기선으로` : ''}` : '실습 끝 · 장비 정리 · 활동지 풀이';
        hot(pc); if (B) big(s, ci, nx, pc); n.querySelector('.wr-now').textContent = now;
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
  /* 사진 비교 밀기(compare — 2026-12-31 사용자 결정 「두 효과 넣기」): 같은 자리의 그림 두 장(a = 왼쪽 · 전, b = 오른쪽 · 후)을 가운데 손잡이로 밀어 견준다.
     a · b(그림 주소) · la · lb(꼬리표) · pos(처음 자리 0~100, 기본 50) · posAt({ 클릭 번호: 자리 } — 그 클릭에 손잡이가 저절로 그 자리로) · fit('contain' 이면 잘리지 않게) · focus('70% 40%' — 잘릴 때 보일 자리) · radius.
     손잡이를 끌거나 ← → 글쇠로 움직인다. 이 장치 위에서 누르고 끄는 것은 장을 넘기지 않는다. */
  WG.compare = {
    P: v => Math.max(0, Math.min(100, isFinite(+v) ? +v : 50)),
    html(e) { const p = WG.compare.P(e.pos == null ? 50 : e.pos), ft = e.fit === 'contain' ? 'contain' : 'cover', im = (src, cls) => src ? `<img class="${cls}" src="${E(src)}" alt="" draggable="false" style="object-fit:${ft}${/^\d{1,3}% \d{1,3}%$/.test(e.focus || '') ? ';object-position:' + e.focus : ''}">` : `<span class="${cls} wcp-ph">그림 주소(${cls === 'wcp-b' ? 'b' : 'a'})를 넣으세요</span>`;
      return `<div class="wcp" style="--p:${p}%;border-radius:${+e.radius || 0}px">${im(e.b, 'wcp-b')}<div class="wcp-a">${im(e.a, 'wcp-ai')}</div>${e.la ? `<span class="wcp-l wcp-la">${E(e.la)}</span>` : ''}${e.lb ? `<span class="wcp-l wcp-lb">${E(e.lb)}</span>` : ''}<div class="wcp-h" role="slider" tabindex="0" aria-label="${E((e.la || '왼쪽 그림') + ' · ' + (e.lb || '오른쪽 그림') + ' 견주기')}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(p)}"><i></i><b><svg viewBox="0 0 48 24" aria-hidden="true"><path d="M17 5 9 12l8 7M31 5l8 7-8 7" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></b></div></div>`; },
    set(n, p, glide) { const b = n.querySelector('.wcp'); if (!b) return; p = WG.compare.P(p); n._cp = p; b.classList.toggle('gl', !!glide); b.style.setProperty('--p', p + '%'); const h = n.querySelector('.wcp-h'); if (h) h.setAttribute('aria-valuenow', Math.round(p)); },
    init(n, c) { const W = WG.compare, b = n.querySelector('.wcp'), h = n.querySelector('.wcp-h'); if (!b || !h) return; n._cp = W.P(c.pos == null ? 50 : c.pos); let drag = false;
      const at = ev => { const r = b.getBoundingClientRect(); if (r.width > 0) W.set(n, (ev.clientX - r.left) / r.width * 100, false); };
      b.addEventListener('pointerdown', ev => { if (ev.button) return; ev.stopPropagation(); drag = true; n._cu = 1; try { b.setPointerCapture(ev.pointerId); } catch (x) {} at(ev); });
      b.addEventListener('pointermove', ev => { if (drag) at(ev); });
      ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(k => b.addEventListener(k, () => { drag = false; }));
      ['click', 'touchstart', 'touchmove', 'touchend', 'mousedown'].forEach(k => b.addEventListener(k, ev => ev.stopPropagation(), k === 'click' || k === 'mousedown' ? false : { passive: true }));
      h.addEventListener('keydown', ev => { const d = { ArrowLeft: -2, ArrowRight: 2, Home: -200, End: 200 }[ev.key]; if (!d) return; ev.preventDefault(); ev.stopPropagation(); n._cu = 1; W.set(n, n._cp + (ev.shiftKey ? d * 5 : d), false); }); },
    sync(n, c, step) { const W = WG.compare, on = step >= (+c.step || 0); let t = c.pos == null ? 50 : c.pos, key = -1; if (c.posAt && typeof c.posAt === 'object') Object.keys(c.posAt).forEach(k => { if (+k <= step && +k > key) { key = +k; t = c.posAt[k]; } });
      if (!on) { n._cu = 0; n._ck = null; W.set(n, c.pos == null ? 50 : c.pos, false); return; }
      if (n._ck !== key) { const first = n._ck == null; n._ck = key; n._cu = 0; W.set(n, t, !first && !!n.closest('.ts-live') && !n.closest('.no-motion')); } }
  };
  /* 빈칸 채우기(fill — 2027-01-01 사용자 요청 「빈칸에 직접 써 넣고 맞추는 기능」): 글 안의 [정답] 이 발표 화면에서 글자를 써 넣는 칸이 된다.
     q(글 — 줄마다 한 줄, 정답은 대괄호. 여러 정답은 [하나|둘]) · fs(글자 크기, 기본 48) · align · ans(이 클릭에 정답이 모두 나옴) · snd(맞으면 딩 · 틀리면 삑) · noui(아래 단추 숨기기 — 표의 칸처럼 작게 놓을 때) · lab(휴대전화 세로의 읽는 글에서만 앞에 붙는 이름).
     Enter = 그 칸 맞추고 다음 칸으로. 띄어쓰기 · 쉼표 · 대소문자는 따지지 않고, 숫자는 값이 같으면(25.5 = 25.50) 맞다. 뒤에 적힌 단위까지 써도 맞다.
     쓴 글은 화면을 닫을 때까지만 남는다(저장소 · 기기에 저장하지 않음). 휴대전화 세로의 읽는 글에도 같은 칸이 나오고 쓴 글을 함께 쓴다. */
  WG.fill = {
    read: 1, MEM: new Map(),
    cut: q => String(q || '').split('\n').map(l => l.split(/(\[[^\[\]\n]*[^\[\]\s][^\[\]\n]*\])/).map((t, i) => i % 2 ? { a: t.slice(1, -1).split('|').map(x => x.trim()).filter(Boolean) } : { t }).filter(p => p.t !== '' && (!p.a || p.a.length))),
    blanks(q) { const r = []; WG.fill.cut(q).forEach(l => l.forEach((p, i) => { if (p.a) r.push({ a: p.a, after: (l[i + 1] && l[i + 1].t) || '' }); })); return r; },
    norm: s => String(s).normalize('NFKC').toLowerCase().replace(/\s+/g, '').replace(/(\d),(?=\d{3})/g, '$1').replace(/[.。]$/, ''),
    ok(b, v) { const N = WG.fill.norm, x = N(v); if (!x) return false; const num = /^[-+]?\d+(\.\d+)?/, af = N(b.after);
      return b.a.some(k => { const y = N(k); if (x === y) return true; const m = x.match(num), n = y.match(num); if (!m || !n || n[0] !== y) return false; const u = x.slice(m[0].length); return +m[0] === +y && (!u || af.startsWith(u)); }); },
    html(e) { let k = 0; const wid = a => Math.min(16, Math.max(3.2, 1.5 + Math.max(...a.map(s => [...s].reduce((w, c) => w + (/[\u1100-\uffff]/.test(c) ? 1 : .62), 0))))).toFixed(2);
      const rows = WG.fill.cut(e.q).map(l => `<div class="wfb-l">${l.map(p => p.a ? `<span class="wfb-b" data-b="${k}"><input type="text" readonly tabindex="-1" style="width:${wid(p.a)}em" aria-label="${e.lab ? E(e.lab) + ' ' : ''}빈칸 ${++k}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="next"></span>` : `<span>${E(p.t)}</span>`).join('') || '&nbsp;'}</div>`).join('');
      return `<div class="wfb${e.noui ? ' noui' : ''}" style="--fs:${Math.max(24, Math.min(160, +e.fs || 48))}px;--al:${{ left: 'flex-start', center: 'center' }[e.align] || 'flex-start'}">${e.lab ? `<div class="wfb-h">${E(e.lab)}</div>` : ''}<div class="wfb-q">${rows}</div><div class="wfb-ui"><button type="button" data-k="chk" tabindex="-1">맞추기</button><button type="button" data-k="ans" tabindex="-1">정답 보기</button><button type="button" data-k="re" tabindex="-1">다시</button><span class="wfb-s" role="status"></span></div>${+e.ans > 0 ? `<i data-step="${Math.round(+e.ans)}" hidden></i>` : ''}</div>`; },
    st(c) { const F = WG.fill, key = (c.id || '') + '|' + c.q; let s = F.MEM.get(key); if (!s) F.MEM.set(key, s = { B: F.blanks(c.q), v: [], r: [], show: false, at: false, ns: new Set() }); return s; },   // r: 1 맞음 · 0 틀림 · 없음 = 아직
    draw(s) { const open = s.show || s.at, done = s.B.length && s.B.every((b, i) => s.r[i] === 1), good = s.B.filter((b, i) => s.r[i] === 1).length, seen = s.B.some((b, i) => s.r[i] != null);
      s.ns.forEach(n => { if (!n.isConnected && n._seen) { s.ns.delete(n); return; } if (n.isConnected) n._seen = 1;
        n.querySelectorAll('.wfb-b').forEach(w => { const i = +w.dataset.b, x = w.firstChild, give = open && s.r[i] !== 1, v = give ? s.B[i].a[0] : s.v[i] || ''; if (x.value !== v) x.value = v; x.readOnly = give || s.r[i] === 1; if (x.readOnly && x === document.activeElement) x.blur();
          w.classList.toggle('ok', s.r[i] === 1); w.classList.toggle('no', !give && s.r[i] === 0); w.classList.toggle('give', give); x.setAttribute('aria-invalid', !give && s.r[i] === 0 ? 'true' : 'false'); });
        const t = done ? '모두 맞았습니다' : open ? '정답을 보여 주고 있습니다' : seen ? `${s.B.length}칸 중 ${good}칸 맞음` : '', o = n.querySelector('.wfb-s'); if (o.textContent !== t) o.textContent = t;
        n.querySelector('[data-k="chk"]').disabled = open || done; const a = n.querySelector('[data-k="ans"]'); a.disabled = done || s.at; a.textContent = s.show ? '정답 가리기' : '정답 보기'; }); },
    check(s, i, c) { const v = (s.v[i] || '').trim(); if (!v) { s.r[i] = null; return null; } s.r[i] = WG.fill.ok(s.B[i], v) ? 1 : 0; if (s.r[i]) { const m = v.match(/^([-+]?[\d,]+(?:\.\d+)?)\s*\D+$/); if (m && !s.B[i].a.some(k => WG.fill.norm(k) === WG.fill.norm(v))) s.v[i] = m[1]; } return s.r[i]; },   // 단위까지 쓴 답은 숫자만 남긴다(「34분 분」으로 겹치지 않게)
    init(n, c) { const F = WG.fill, s = F.st(c), ins = [...n.querySelectorAll('.wfb-b input')]; n._fb = s; s.ns.add(n); [...ins, ...n.querySelectorAll('.wfb-ui button')].forEach(x => { x.removeAttribute('tabindex'); x.readOnly = false; });
      const open = () => s.show || s.at, snd = g => { if (c.snd) sfx(g ? 'ding' : 'buzz', .5); }, left = from => { const L = ins.map((x, i) => i).filter(i => s.r[i] !== 1); return L.find(i => i > from) ?? L[0]; }, go = i => { const x = ins[i]; if (x) { x.focus({ preventScroll: true }); x.select(); } };
      ins.forEach((x, i) => {
        x.addEventListener('input', () => { s.v[i] = x.value; s.r[i] = null; F.draw(s); });
        x.addEventListener('keydown', ev => { if (x.readOnly || /^(PageDown|PageUp|F\d+)$/.test(ev.key) || ev.ctrlKey || ev.metaKey || ev.altKey) return; ev.stopPropagation();   /* 발표 리모컨(PageDown · PageUp)은 쓰는 중에도 장을 넘긴다 */
          if (ev.isComposing || ev.keyCode === 229) return; if (ev.key === 'Escape') { ev.preventDefault(); x.blur(); return; } if (ev.key !== 'Enter') return; ev.preventDefault();
          const r = F.check(s, i, c); F.draw(s); if (r == null) return; snd(r); if (r) { const j = left(i); if (j != null) return go(j); /* 이 장치를 다 맞혔으면 같은 장의 다음 빈칸 장치로 */ const A = [...(n.closest('.ts-slide') || n.parentNode.parentNode).querySelectorAll('.wfb-b:not(.ok):not(.give) input')].filter(y => getComputedStyle(y).visibility !== 'hidden'), y = A.find(y => x.compareDocumentPosition(y) & 4); y ? y.focus({ preventScroll: !y.closest('.pkg-rd') }) : x.blur(); } else x.select(); });
        ['pointerdown', 'touchstart'].forEach(k => x.addEventListener(k, ev => ev.stopPropagation(), { passive: true })); });
      n.querySelector('.wfb-ui').addEventListener('click', ev => { ev.stopPropagation(); const b = ev.target.closest('button'); if (!b || b.disabled) return; const k = b.dataset.k;
        if (k === 'chk') { const R = s.B.map((_, i) => F.check(s, i, c)); F.draw(s); if (R.some(r => r != null)) snd(R.every(r => r === 1)); const j = s.r.findIndex(r => r === 0), e = R.findIndex(r => r == null); if (j >= 0 || e >= 0) go(j >= 0 ? j : e); else b.blur(); }
        else if (k === 'ans') { s.show = !s.show; F.draw(s); b.blur(); } else { s.v = []; s.r = []; s.show = false; F.draw(s); s.at ? b.blur() : go(0); } });
      /* 글 줄을 누르면 빈칸으로 간다(칸을 살짝 빗나가도 장이 넘어가지 않게). 다 맞혔거나 정답이 나온 뒤에는 전처럼 다음으로 */
      n.querySelector('.wfb-q').addEventListener('click', ev => { const x = ev.target.closest('input'); if (x && !x.readOnly) { ev.stopPropagation(); return; } const j = left(-1); if (open() || j == null) { if (x) { ev.stopPropagation(); } return; } ev.stopPropagation(); go(j); });
      F.draw(s); },
    sync(n, c, step) { const s = n._fb; if (!s) return; const at = +c.ans > 0 && step >= +c.ans; if (s.at !== at) { s.at = at; if (!at) s.show = false; } if ((step < (+c.step || 0) || (+c.exit > 0 && step >= +c.exit)) && n.contains(document.activeElement)) document.activeElement.blur(); WG.fill.draw(s); }
  };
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
      return `<div class="wl${e.look === 'flat' ? ' wl-flat' : ''}">${G.map((x, i) => { const st = i < g ? 'past' : i === g ? 'cur' : 'next'; const dots = Array.from({ length: +x[1] || 0 }, (_, j) => { k++; return `<i class="wl-d" data-j="${j + 1}">${k}</i>`; }).join('<s></s>'); return `<div class="wl-g ${st}"><b>${E(x[0])}</b><span class="wl-ds">${dots}</span></div>`; }).join('<em class="wl-ar">›</em>')}</div>`; },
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
      g.textAlign = 'left'; g.font = '700 24px Pretendard, sans-serif'; g.fillStyle = '#9fb0c8'; const hm = 5 + Math.round(15 * Math.min(1, cnt / Math.max(1, P.length))); g.fillText('14:' + String(hm).padStart(2, '0') + ' 기준', bx + 24, by + 40);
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
  /* mciflowl: mciflow 의 밝은 판(2026-12-27, 다수사상자 미니어처 판) — 같은 배치 · 같은 움직임 · 같은 숫자, 흰 칸 · 진한 글자 · 빛 번짐 없음, 구급차는 미니어처(media/iso/mci-amb-mini.png) */
  WG.mciflowl = (() => {
    const W = 1920, H = 1080, COL = { k: '#495057', r: '#E03131', y: '#F59F00', g: '#2F9E44', w: '#3B4960', b: '#1C7ED6', o: '#E8590C' };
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
      const glow = (x, y, rad, col, a) => { const gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.globalAlpha = a * .28; g.fillStyle = gr; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); g.globalAlpha = 1; };
      const path = p => { g.beginPath(); p.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); };
      const label = (s, x, y, col, sz) => { g.font = `700 ${sz || 24}px Pretendard, sans-serif`; g.textAlign = 'center'; g.fillStyle = col || '#56657C'; g.fillText(s, x, y); };
      // 바닥 격자(원근)
      g.save(); g.globalAlpha = .55; g.strokeStyle = '#D5DEEA'; g.lineWidth = 1; for (let i = 0; i <= 12; i++) { const y = 250 + Math.pow(i / 12, 1.6) * 460; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let i = -6; i <= 26; i++) { g.beginPath(); g.moveTo(960 + (i * 96 - 960) * .72, 250); g.lineTo(960 + (i * 96 - 960) * 1.5, 710); g.stroke(); } g.restore();
      // 길
      const road = (p, wd, col, dash) => { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; path(p); g.strokeStyle = '#DDE4EE'; g.lineWidth = wd; g.stroke(); path(p); g.strokeStyle = col; g.globalAlpha = .5; g.lineWidth = 2; g.setLineDash(dash || [16, 18]); g.lineDashOffset = -t * 40; g.shadowColor = col; g.shadowBlur = 0; g.stroke(); g.restore(); };
      road([S, T, [TENT.y[0] - 110, 420]], 46, COL.b); road([[TENT.y[0] + 110, 420], A], 46, COL.b); road(ROAD, 46, COL.b);
      if (step >= 2) road(BYP, 34, fix ? COL.g : COL.r, [6, 14]);
      // 사고현장
      const fl = .75 + .25 * Math.sin(t * 9) * Math.sin(t * 5.3); g.globalCompositeOperation = 'source-over'; glow(S[0], S[1], 190, 'rgba(255,110,40,.9)', .5 * fl); glow(S[0] - 30, S[1] - 20, 80, 'rgba(255,200,90,1)', .6 * fl); g.globalCompositeOperation = 'source-over';
      g.save(); g.translate(S[0] - 20, S[1] - 6); g.rotate(-.5); g.fillStyle = '#FFFFFF'; g.strokeStyle = '#E8590C'; g.lineWidth = 2; g.beginPath(); g.roundRect(-78, -26, 156, 52, 10); g.fill(); g.stroke(); g.fillStyle = 'rgba(232,89,12,.55)'; for (let i = 0; i < 5; i++) g.fillRect(-64 + i * 27, -18, 18, 12); g.restore();
      g.globalCompositeOperation = 'source-over'; for (let i = 0; i < 16; i++) { const u = (t * .22 + rnd(i + 200)) % 1; glow(S[0] - 70 + rnd(i + 3) * 140 + Math.sin(t + i) * 10, S[1] - u * 190, 5, 'rgba(255,170,70,1)', (1 - u) * .9); } g.globalCompositeOperation = 'source-over';
      label('사고현장', S[0], S[1] + 96, '#C2410C');
      // 분류 문
      g.save(); g.strokeStyle = COL.o; g.lineWidth = 4; g.shadowColor = COL.o; g.shadowBlur = 0; g.beginPath(); g.moveTo(T[0], T[1] - 48); g.lineTo(T[0], T[1] + 48); g.stroke(); g.beginPath(); g.arc(T[0], T[1], 62 + 6 * Math.sin(t * 3), -1.1, 1.1); g.globalAlpha = .5; g.stroke(); g.restore(); label('분류', T[0], T[1] - 66, '#C2410C');
      // 천막
      [['r', '긴급'], ['y', '응급'], ['g', '비응급']].forEach(([k, s]) => { const c = TENT[k]; g.save(); g.shadowColor = COL[k]; g.shadowBlur = 0; g.fillStyle = '#FFFFFF'; g.strokeStyle = COL[k]; g.lineWidth = 2.5; g.beginPath(); g.roundRect(c[0] - 104, c[1] - 42, 208, 84, 14); g.fill(); g.stroke(); g.restore(); g.fillStyle = COL[k]; g.globalAlpha = .9; g.beginPath(); g.roundRect(c[0] - 104, c[1] - 42, 208, 9, [14, 14, 0, 0]); g.fill(); g.globalAlpha = 1; g.font = '800 24px Pretendard, sans-serif'; g.textAlign = 'left'; g.fillStyle = COL[k]; g.fillText(s, c[0] + 116, c[1] + 8); });
      label('임시의료소', TENT.r[0], TENT.r[1] - 58, '#14213D'); label('임시영안소 (따로)', MOR[0], MOR[1] - 26, '#56657C');
      // 구급차 집결지 · 병원
      g.save(); g.strokeStyle = COL.b; g.lineWidth = 2; g.setLineDash([8, 8]); g.beginPath(); g.roundRect(A[0] - 46, A[1] - 46, 92, 92, 12); g.stroke(); g.restore(); label('구급차 집결지', A[0], A[1] + 78);
      const hosp = (c, s, big) => { const bw = big ? 190 : 150, bh = big ? 120 : 92; g.save(); g.shadowColor = '#1C7ED6'; g.shadowBlur = 0; g.fillStyle = '#FFFFFF'; g.strokeStyle = '#1C7ED6'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(c[0] - bw / 2, c[1] - bh / 2, bw, bh, 12); g.fill(); g.stroke(); g.restore(); g.fillStyle = '#1C7ED6'; g.globalAlpha = .5 + .3 * Math.sin(t * 2); g.fillRect(c[0] + bw / 2 - 34, c[1] - bh / 2 + 10, 8, 24); g.fillRect(c[0] + bw / 2 - 42, c[1] - bh / 2 + 18, 24, 8); g.globalAlpha = 1; label(s, c[0], c[1] - bh / 2 - 14, '#1C7ED6'); };
      hosp(HO, '병원', 1); if (step >= 4) hosp(H2, '다른 병원');
      // 사람 47명
      let cnt = 0, mv = 0; const tally = { k: 0, r: 0, y: 0, g: 0 }; g.globalCompositeOperation = 'source-over';
      P.forEach(p => { const q = pos(p, t); if (!q) return; if (q.st >= 1) { cnt++; tally[p.k]++; } if (q.st >= 4) mv++; const col = COL[q.c];
        if (q.amb) { const im = WGS.AMBMINI || (WGS.AMBMINI = Object.assign(new Image(), { src: 'media/iso/mci-amb-mini.png' })); const bl = Math.sin(t * 14 + p.i) > 0; if (im.complete && im.naturalWidth) { const aw = 64, ah = aw * im.naturalHeight / im.naturalWidth; g.drawImage(im, q.x - aw / 2, q.y - ah / 2 - 6, aw, ah); g.fillStyle = bl ? '#FF3B3B' : '#3B7BFF'; g.beginPath(); g.arc(q.x - 8, q.y - ah / 2, 4, 0, 7); g.fill(); return; } g.fillStyle = '#FFFFFF'; g.strokeStyle = '#3B4960'; g.lineWidth = 2; g.beginPath(); g.roundRect(q.x - 17, q.y - 10, 34, 20, 6); g.fill(); g.stroke(); }
        glow(q.x, q.y, 20, col, .55); g.globalAlpha = 1; g.fillStyle = col; g.beginPath(); g.arc(q.x, q.y, 7, 0, 7); g.fill(); if (q.flash > 0) { g.strokeStyle = col; g.globalAlpha = q.flash; g.lineWidth = 3; g.beginPath(); g.arc(q.x, q.y, 10 + (1 - q.flash) * 26, 0, 7); g.stroke(); g.globalAlpha = 1; } });
      g.globalCompositeOperation = 'source-over';
      // 새는 곳 — 상황판이 못 보는 사람(빈 고리)
      const ghost = (x, y, col, a) => { g.save(); g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = 2.5; g.setLineDash([4, 4]); g.shadowColor = col; g.shadowBlur = 0; g.beginPath(); g.arc(x, y, 8, 0, 7); g.stroke(); g.restore(); };
      const drop = (x, y0, y1, col, on) => { if (!on) return; g.save(); g.strokeStyle = col; g.lineWidth = 3; g.setLineDash([3, 12]); g.lineCap = 'round'; g.lineDashOffset = -t * 46; g.shadowColor = col; g.shadowBlur = 0; g.beginPath(); g.moveTo(x, y0); g.lineTo(x, y1); g.stroke(); g.restore(); g.globalCompositeOperation = 'source-over'; glow(x, y0, 26 + 8 * Math.sin(t * 5), col, .8); g.globalCompositeOperation = 'source-over'; };
      const WAIT = [470, 640];
      if (step >= 1) { if (fix) { g.save(); g.strokeStyle = COL.g; g.lineWidth = 3; g.shadowColor = COL.g; g.shadowBlur = 0; g.fillStyle = 'rgba(47,158,68,.10)'; g.beginPath(); g.roundRect(WAIT[0] - 92, WAIT[1] - 40, 184, 80, 12); g.fill(); g.stroke(); g.restore(); label('비응급 대기구역', WAIT[0], WAIT[1] - 52, COL.g); }
        for (let k = 0; k < 9; k++) { const u = (t * .11 + k / 9) % 1; const q = fix ? along([[S[0] + 20, S[1] + 40], [330, 560], [WAIT[0] - 60 + (k % 5) * 30, WAIT[1] - 10 + (k % 2) * 22]], Math.min(1, u * 1.5)) : along([[S[0] + 20, S[1] + 40], [324, 560], [324, 728]], u); if (fix) { glow(q[0], q[1], 16, COL.g, .5); g.fillStyle = COL.g; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill(); } else ghost(q[0], q[1], COL.g, Math.sin(u * Math.PI)); }
        drop(324, 600, 730, fix ? COL.g : COL.r, !fix); }
      if (step >= 2) { for (let k = 0; k < 4; k++) { const u = (t * .07 + k / 4) % 1, q = along(BYP, u), q2 = along(BYP, u + .01), an = Math.atan2(q2[1] - q[1], q2[0] - q[0]); g.save(); g.translate(q[0], q[1]); g.rotate(an); g.globalAlpha = Math.min(1, Math.sin(u * Math.PI) * 4); g.fillStyle = '#FFFFFF'; g.strokeStyle = fix ? COL.g : '#E03131'; g.lineWidth = 2; g.setLineDash(fix ? [] : [4, 4]); g.beginPath(); g.roundRect(-15, -9, 30, 18, 6); g.fill(); g.stroke(); g.globalCompositeOperation = 'source-over'; glow(22, 0, 30, 'rgba(255,240,190,1)', .5); g.restore(); }
        drop(748, 660, 730, COL.r, !fix); }
      if (step >= 3) { const u = (t * .16) % 1, q = along(ROAD, .12 + u * .7), mix = cl((u - .35) * 4); g.globalCompositeOperation = 'source-over'; glow(q[0], q[1] - 34, 30, mix > .5 ? 'rgba(160,170,190,1)' : 'rgba(255,80,80,1)', .9); g.globalCompositeOperation = 'source-over'; g.fillStyle = mix > .5 ? COL.k : COL.r; g.beginPath(); g.arc(q[0], q[1] - 34, 9, 0, 7); g.fill(); g.strokeStyle = fix ? COL.g : '#14213D'; g.lineWidth = 2; g.globalAlpha = 1 - Math.abs(mix - .5) * 2; g.beginPath(); g.arc(q[0], q[1] - 34, 14 + mix * 20, 0, 7); g.stroke(); g.globalAlpha = 1; drop(1172, 450, 730, COL.r, !fix); }
      if (step >= 4) { for (let k = 0; k < 2; k++) { const u = (t * .13 + k / 2) % 1, q = along([HO, [1720, 440], H2], ez(u)); if (fix) { glow(q[0], q[1], 16, COL.b, .6); g.fillStyle = COL.b; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill(); } else ghost(q[0], q[1], '#1C7ED6', Math.sin(u * Math.PI)); } drop(1700, 640, 730, COL.r, !fix); }
      // 고쳤을 때: 병원 → 상황판으로 확인 신호
      if (fix) { [[HO, 0], [H2, .5], [WAIT, .25]].forEach(([c, ph]) => { const u = (t * .3 + ph) % 1, q = along([c, [lerp(c[0], 1560, .5), 150], [1560, 200]], ez(u)); g.globalCompositeOperation = 'source-over'; glow(q[0], q[1], 22, COL.g, 1 - u * .5); g.globalCompositeOperation = 'source-over'; }); }
      // 상황판
      const bx = 1330, by = 52, bw = 462, bh = 172, warn = step >= 1 && !fix; g.save(); g.shadowColor = fix ? COL.g : warn ? COL.r : COL.b; g.shadowBlur = 0; g.fillStyle = '#FFFFFF'; g.strokeStyle = fix ? COL.g : warn ? COL.r : '#C3CEDD'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(bx, by, bw, bh, 16); g.fill(); g.stroke(); g.restore();
      g.textAlign = 'left'; g.font = '700 24px Pretendard, sans-serif'; g.fillStyle = '#56657C'; const hm = 5 + Math.round(15 * Math.min(1, cnt / Math.max(1, P.length))); g.fillText('14:' + String(hm).padStart(2, '0') + ' 기준', bx + 24, by + 40);
      g.font = '800 76px "JetBrains Mono", Pretendard, monospace'; g.fillStyle = '#14213D'; g.shadowColor = '#14213D'; g.shadowBlur = 0; g.fillText(String(cnt), bx + 24, by + 118); g.shadowBlur = 0; const nw = g.measureText(String(cnt)).width; g.font = '700 28px Pretendard, sans-serif'; g.fillStyle = '#14213D'; g.fillText('명', bx + 30 + nw, by + 116);
      g.font = '700 24px Pretendard, sans-serif'; let tx = bx + 24;[['k', '사망'], ['r', '긴급'], ['y', '응급'], ['g', '비응급']].forEach(([k, s]) => { const str = s + ' ' + tally[k]; g.fillStyle = COL[k]; g.fillText(str, tx, by + 154); tx += g.measureText(str).width + 16; });
      g.textAlign = 'right'; g.fillStyle = '#56657C'; g.fillText('이송 ' + mv + ' · 미이송 ' + (cnt - mv), bx + bw - 22, by + 40);
      if (step >= 1) { g.font = '800 30px Pretendard, sans-serif'; g.fillStyle = fix ? COL.g : COL.r; g.shadowColor = g.fillStyle; g.shadowBlur = 0; g.globalAlpha = fix ? 1 : .65 + .35 * Math.sin(t * 5); g.fillText(fix ? '✓ 다시 맞춤' : '상황판 밖 ?', bx + bw - 22, by + 112); g.globalAlpha = 1; g.shadowBlur = 0; }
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
        /* 3D 구급차 그림(media/iso/s-amb3d-e.png = 바퀴 · 지붕 구멍을 메운 mci-amb3d.png, 3D 아이콘 레퍼런스 icon-06에서 오림) — 그림을 못 불러오면 평면 구급차로 그린다. dir < 0 이면 왼쪽을 본다 */
        amb3d(x, y, t, i, a, dir) { const im = WGS.AMB3D || (WGS.AMB3D = Object.assign(new Image(), { src: 'media/iso/s-amb3d-e.png' })); if (!im.complete || !im.naturalWidth) return K.amb(x, y, t, i, a); const w = 72, h = w * im.naturalHeight / im.naturalWidth; g.save(); g.globalAlpha = a == null ? 1 : a; g.translate(x, y); if (dir < 0) g.scale(-1, 1); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 10; g.shadowOffsetY = 4; g.drawImage(im, -w / 2, -h / 2, w, h); g.restore(); K.lit(() => { K.glow(x + (dir < 0 ? 8 : -8), y - h / 2 + 4, 26, Math.sin(t * 14 + i * 2) > 0 ? 'rgba(255,60,60,1)' : 'rgba(70,140,255,1)', .8 * (a == null ? 1 : a)); }); g.globalAlpha = 1; },
        amb(x, y, t, i, a) { g.globalAlpha = a == null ? 1 : a; g.fillStyle = '#f4f7fb'; g.beginPath(); g.roundRect(x - 19, y - 11, 38, 22, 6); g.fill(); g.fillStyle = '#e03131'; g.fillRect(x - 4, y - 6, 8, 12); g.fillRect(x - 8, y - 2, 16, 4); K.lit(() => { K.glow(x, y - 11, 28, Math.sin(t * 14 + i * 2) > 0 ? 'rgba(255,60,60,1)' : 'rgba(70,140,255,1)', .95 * (a == null ? 1 : a)); }); g.globalAlpha = 1; },
        fire(x, y, t) { const fl = .75 + .25 * Math.sin(t * 9) * Math.sin(t * 5.3); K.lit(() => { K.glow(x, y, 190, 'rgba(255,110,40,.9)', .5 * fl); K.glow(x - 30, y - 20, 80, 'rgba(255,200,90,1)', .6 * fl); }); g.save(); g.translate(x - 20, y - 6); g.rotate(-.5); g.fillStyle = '#18243c'; g.strokeStyle = '#ff8a3d'; g.lineWidth = 2; g.beginPath(); g.roundRect(-78, -26, 156, 52, 10); g.fill(); g.stroke(); g.fillStyle = 'rgba(255,170,80,.75)'; for (let i = 0; i < 5; i++) g.fillRect(-64 + i * 27, -18, 18, 12); g.restore(); K.lit(() => { for (let i = 0; i < 14; i++) { const u = (t * .22 + rnd(i + 200)) % 1; K.glow(x - 70 + rnd(i + 3) * 140 + Math.sin(t + i) * 10, y - u * 180, 5, 'rgba(255,170,70,1)', (1 - u) * .9); } }); },
        grid(y0, y1) { g.save(); g.globalAlpha = .1; g.strokeStyle = '#4dabf7'; g.lineWidth = 1; for (let i = 0; i <= 12; i++) { const y = y0 + Math.pow(i / 12, 1.6) * (y1 - y0); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let i = -6; i <= 26; i++) { g.beginPath(); g.moveTo(960 + (i * 96 - 960) * .72, y0); g.lineTo(960 + (i * 96 - 960) * 1.5, y1); g.stroke(); } g.restore(); } };
      return K; }
    const kind = (draw, total) => ({
      html() { return '<canvas class="wg-cv" style="position:absolute;inset:0;width:100%;height:100%;display:block"></canvas>'; },
      init(n) { const sl = n.closest('.ts-slide'); let t0 = 0, was = false; n._at = {}; const loop = now => { if (!n.isConnected) return; const on = !!sl && sl.classList.contains('is-active'); if (on && !was) { t0 = now; n._at = {}; for (let k = 1; k <= (n._st || 0); k++) n._at[k] = now - 9e4; } was = on; if (on) { const K = kit(n); if (K) draw(K, (now - t0) / 1000, n._st || 0, k => n._at[k] ? (now - n._at[k]) / 1000 : (k <= (n._st || 0) ? 99 : -1), n._c); requestAnimationFrame(loop); } else setTimeout(() => requestAnimationFrame(loop), 400); }; requestAnimationFrame(loop); },
      sync(n, c, step) { if (n._at) { for (let k = (n._st || 0) + 1; k <= step; k++) n._at[k] = performance.now(); for (const k in n._at) if (+k > step) delete n._at[k]; } n._st = step; n._c = c; if (!n._init) { const go = () => { const K = kit(n); if (K) draw(K, 60, total, () => 99, c); }; go(); setTimeout(go, 300); } }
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
    if (a3 > 0) { const IN = [[1500, 690], AW, [1210, 610], LOAD, [1300, 500], OUT]; K.flow(IN, COL.o, t, 4, a3 * .9); K.box(AW[0], AW[1], 170 * pop(since(3) / .7), 96, COL.o, null, a3, [8, 8]); g.globalAlpha = a3; K.text('구급차 집결지', AW[0], AW[1] + 80, '#ffb37a'); K.text('병원 →', OUT[0] - 20, OUT[1] - 70, '#ffb37a'); g.globalAlpha = 1;
      const b3 = cl((since(3) - .4) / .6), c3 = cl((since(3) - .7) / .6); K.box(WZ[0], WZ[1], 210, 96, COL.g, 'rgba(20,60,36,.6)', b3); g.globalAlpha = b3; K.text('비응급 대기구역', WZ[0], WZ[1] + 80, COL.g); g.globalAlpha = 1; K.box(MO[0], MO[1], 210, 96, COL.k, 'rgba(40,46,58,.7)', c3); g.globalAlpha = c3; K.text('임시영안소 (별도)', MO[0], MO[1] + 80, '#aab4c4'); g.globalAlpha = 1;
      for (let k = 0; k < 3; k++) { const u = (t * .075 + k / 3) % 1, q = along(IN, u), q2 = along(IN, Math.min(1, u + .01)); K.amb3d(q[0], q[1], t, k, Math.min(1, Math.sin(u * Math.PI) * 5) * a3, q2[0] - q[0]); }
      g.globalAlpha = a3; g.save(); g.strokeStyle = COL.b; g.lineWidth = 5; g.shadowColor = COL.b; g.shadowBlur = 12; g.beginPath(); g.moveTo(128, 838); g.lineTo(188, 838); g.stroke(); g.strokeStyle = COL.o; g.shadowColor = COL.o; g.beginPath(); g.moveTo(360, 838); g.lineTo(420, 838); g.stroke(); g.restore(); K.text('환자 동선', 200, 847, '#dce4f0', 24, 700, 'left'); K.text('구급차 동선', 432, 847, '#dce4f0', 24, 700, 'left'); g.globalAlpha = 1; }
    // 사람
    for (let k = 0; k < 16; k++) { const u = (t * .055 + k / 16) % 1, j = (rnd(k) - .5) * 26, fade = Math.min(1, Math.sin(u * Math.PI) * 6); let q, col = COL.w;
      if (step < 1) { q = [S[0] + 60 + rnd(k + 7) * 80 + Math.sin(t * .8 + k) * 8, S[1] - 60 + rnd(k + 3) * 130 + Math.cos(t * .7 + k) * 8]; K.dot(q[0], q[1], col, .85, 6); continue; }
      if (step < 2) { const v = Math.min(1, u * 1.6); q = along([[S[0] + 70, S[1] + j], [G[0] - 40 + (k % 4) * 26, G[1] - 30 + (k % 3) * 28]], ez(v)); K.dot(q[0], q[1], col, fade, 6); continue; }
      const grn = step >= 3 && k % 4 === 1, gry = step >= 3 && k === 6;
      const p = grn ? [[S[0] + 70, S[1] + j], G, [B[0][0], 548], [B[0][0], 620], [WZ[0] - 70 + (k % 5) * 32, WZ[1] - 14 + (k % 2) * 26]] : gry ? [[S[0] + 70, S[1] + j], G, [B[0][0], 548], [B[0][0] + 60, 640], [MO[0] - 40, MO[1]]] : [[S[0] + 70, S[1] + j], G, [B[0][0], 548 + j * .3], [B[1][0], 548 + j * .3], [B[2][0], 548 + j * .3], step >= 3 ? LOAD : [B[2][0] + 20, 548 + j * .3]];
      q = along(p, grn || gry ? Math.min(1, u * 1.3) : u); if (q[0] > B[0][0] - 20) col = grn ? COL.g : gry ? COL.k : [COL.r, COL.y, COL.y, COL.r][k % 4]; K.dot(q[0], q[1], col, fade, 6); }
  }, 5);
  /* mciplacel: mciplace 의 밝은 판(2026-12-27, 다수사상자 미니어처 판) — 같은 배치 · 같은 움직임, 흰 칸 · 진한 글자 · 빛 번짐 없음, 구급차는 미니어처(media/iso/mci-amb-mini.png) */
  WG.mciplacel = WGS.kind((K, t, step, since) => { const { g } = K, { cl, ez, along, pop, rnd } = WGS;
    const C = { r: '#E03131', y: '#F59F00', g: '#2F9E44', k: '#495057', w: '#3B4960', b: '#1C7ED6', o: '#E8590C' }, INK = '#14213D', SUB = '#3B4960';
    const S = [250, 500], G = [530, 500], B = [[750, 500, '분류반', '#E03131'], [900, 500, '응급처치반', '#4C6EA8'], [1050, 500, '이송반', '#2F9E44']], LOAD = [1150, 500], AW = [1290, 690], OUT = [1470, 500], WZ = [770, 730], MO = [1010, 730];
    const flow = (p, col, wd, a) => { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; K.path(p); g.strokeStyle = col; g.globalAlpha = a == null ? .9 : a; g.lineWidth = wd || 4; g.setLineDash([14, 16]); g.lineDashOffset = -t * 60; g.stroke(); g.restore(); };
    const box = (x, y, w2, h2, col, fill, a, dash) => { g.save(); g.globalAlpha = a == null ? 1 : a; g.shadowColor = 'rgba(20,33,61,.12)'; g.shadowBlur = 14; g.shadowOffsetY = 4; g.fillStyle = fill || '#FFFFFF'; g.strokeStyle = col; g.lineWidth = 2.5; if (dash) g.setLineDash(dash); g.beginPath(); g.roundRect(x - w2 / 2, y - h2 / 2, w2, h2, 14); g.fill(); g.shadowColor = 'transparent'; g.stroke(); g.restore(); };
    const dot = (x, y, col, a) => { g.globalAlpha = a == null ? 1 : a; g.fillStyle = col; g.strokeStyle = '#FFFFFF'; g.lineWidth = 2; g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); g.stroke(); g.globalAlpha = 1; };
    const amb = (x, y, i, a, dir) => { const im = WGS.AMBMINI || (WGS.AMBMINI = Object.assign(new Image(), { src: 'media/iso/mci-amb-mini.png' })); if (!im.complete || !im.naturalWidth) return K.amb(x, y, t, i, a); const w = 80, h = w * im.naturalHeight / im.naturalWidth; g.save(); g.globalAlpha = a == null ? 1 : a; g.translate(x, y); if (dir < 0) g.scale(-1, 1); g.shadowColor = 'rgba(20,33,61,.25)'; g.shadowBlur = 8; g.shadowOffsetY = 4; g.drawImage(im, -w / 2, -h / 2, w, h); g.restore(); g.globalAlpha = (a == null ? 1 : a) * (Math.sin(t * 14 + i * 2) > 0 ? .9 : .25); g.fillStyle = Math.sin(t * 14 + i * 2) > 0 ? '#FF3B3B' : '#3B7BFF'; g.beginPath(); g.arc(x + (dir < 0 ? 10 : -10), y - h / 2 + 6, 5, 0, 7); g.fill(); g.globalAlpha = 1; };
    // 바닥 격자
    g.save(); g.globalAlpha = .35; g.strokeStyle = '#C3CEDD'; g.lineWidth = 1; for (let i = 0; i <= 12; i++) { const y = 270 + Math.pow(i / 12, 1.6) * 590; g.beginPath(); g.moveTo(0, y); g.lineTo(WGS.W, y); g.stroke(); } g.restore();
    // 사고현장 — 넘어진 버스와 불티
    const fl = .75 + .25 * Math.sin(t * 9) * Math.sin(t * 5.3); K.glow(S[0], S[1], 150, 'rgba(255,140,60,.55)', .45 * fl);
    g.save(); g.translate(S[0] - 20, S[1] - 6); g.rotate(-.5); g.fillStyle = '#FFFFFF'; g.strokeStyle = '#E8590C'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(-78, -26, 156, 52, 10); g.fill(); g.stroke(); g.fillStyle = '#5C7CFA'; for (let i = 0; i < 5; i++) g.fillRect(-64 + i * 27, -18, 18, 12); g.restore();
    for (let i = 0; i < 12; i++) { const u = (t * .22 + rnd(i + 200)) % 1; g.globalAlpha = (1 - u) * .8; g.fillStyle = '#F76707'; g.beginPath(); g.arc(S[0] - 70 + rnd(i + 3) * 140 + Math.sin(t + i) * 10, S[1] - u * 170, 3.5, 0, 7); g.fill(); } g.globalAlpha = 1;
    K.text('사고현장', S[0], S[1] + 96, '#C2410C', 28, 800);
    g.save(); g.strokeStyle = C.r; g.lineWidth = 3; g.setLineDash([14, 12]); g.lineDashOffset = t * 20; g.globalAlpha = .8; g.beginPath(); g.ellipse(S[0], S[1], 185, 170, 0, 0, 7); g.stroke(); g.restore(); K.text('1차 통제선', S[0], S[1] - 184, '#C92A2A', 26, 800);
    const a1 = cl(since(1) / .7), a2 = cl(since(2) / .7), a3 = cl(since(3) / .7);
    if (a1 > 0) { flow([[S[0] + 90, S[1]], [G[0] - 75, G[1]]], C.b, 4, a1); box(G[0], G[1], 140 * pop(since(1) / .7), 120, C.b, '#EAF3FD', a1); g.globalAlpha = a1; K.text('환자집결지', G[0], G[1] + 88, INK, 26, 800); g.globalAlpha = 1; }
    if (a2 > 0) { flow([[G[0] + 72, G[1]], [B[0][0] - 76, 500]], C.b, 4, a2); box(900, 500, 480, 190, '#4C6EA8', '#F3F6FB', a2); g.globalAlpha = a2; K.text('임시의료소', 900, 380, INK, 30, 800); g.globalAlpha = 1;
      B.forEach((b, i) => { const a = cl((since(2) - .25 - i * .25) / .5); if (a <= 0) return; g.save(); g.globalAlpha = a; g.fillStyle = b[3]; g.beginPath(); g.roundRect(b[0] - 68, b[1] - 76, 136, 152, 12); g.fill(); g.restore(); g.globalAlpha = a; K.text(b[2], b[0], b[1] + 9, '#fff', 24, 800); g.globalAlpha = 1; if (i < 2) { g.globalAlpha = a; K.text('›', b[0] + 75, b[1] + 10, INK, 34, 800); g.globalAlpha = 1; } }); }
    if (a3 > 0) { const IN = [[1500, 690], AW, [1210, 610], LOAD, [1300, 500], OUT]; flow(IN, C.o, 4, a3 * .9); box(AW[0], AW[1], 170 * pop(since(3) / .7), 96, C.o, '#FFF4E6', a3, [8, 8]); g.globalAlpha = a3; K.text('구급차 집결지', AW[0], AW[1] + 80, '#C2410C', 26, 800); K.text('병원 →', OUT[0] - 20, OUT[1] - 70, '#C2410C', 26, 800); g.globalAlpha = 1;
      const b3 = cl((since(3) - .4) / .6), c3 = cl((since(3) - .7) / .6); box(WZ[0], WZ[1], 210, 96, C.g, '#EBFBEE', b3); g.globalAlpha = b3; K.text('비응급 대기구역', WZ[0], WZ[1] + 80, '#2B8A3E', 26, 800); g.globalAlpha = 1; box(MO[0], MO[1], 210, 96, C.k, '#F1F3F5', c3); g.globalAlpha = c3; K.text('임시영안소 (별도)', MO[0], MO[1] + 80, SUB, 26, 800); g.globalAlpha = 1;
      for (let k = 0; k < 3; k++) { const u = (t * .075 + k / 3) % 1, q = along(IN, u), q2 = along(IN, Math.min(1, u + .01)); amb(q[0], q[1], k, Math.min(1, Math.sin(u * Math.PI) * 5) * a3, q2[0] - q[0]); }
      g.globalAlpha = a3; g.save(); g.lineWidth = 5; g.strokeStyle = C.b; g.beginPath(); g.moveTo(128, 838); g.lineTo(188, 838); g.stroke(); g.strokeStyle = C.o; g.beginPath(); g.moveTo(360, 838); g.lineTo(420, 838); g.stroke(); g.restore(); K.text('환자 동선', 200, 847, INK, 24, 700, 'left'); K.text('구급차 동선', 432, 847, INK, 24, 700, 'left'); g.globalAlpha = 1; }
    for (let k = 0; k < 16; k++) { const u = (t * .055 + k / 16) % 1, j = (rnd(k) - .5) * 26, fade = Math.min(1, Math.sin(u * Math.PI) * 6); let q, col = C.w;
      if (step < 1) { q = [S[0] + 60 + rnd(k + 7) * 80 + Math.sin(t * .8 + k) * 8, S[1] - 60 + rnd(k + 3) * 130 + Math.cos(t * .7 + k) * 8]; dot(q[0], q[1], col, .9); continue; }
      if (step < 2) { const v = Math.min(1, u * 1.6); q = along([[S[0] + 70, S[1] + j], [G[0] - 40 + (k % 4) * 26, G[1] - 30 + (k % 3) * 28]], ez(v)); dot(q[0], q[1], col, fade); continue; }
      const grn = step >= 3 && k % 4 === 1, gry = step >= 3 && k === 6;
      const p = grn ? [[S[0] + 70, S[1] + j], G, [B[0][0], 548], [B[0][0], 620], [WZ[0] - 70 + (k % 5) * 32, WZ[1] - 14 + (k % 2) * 26]] : gry ? [[S[0] + 70, S[1] + j], G, [B[0][0], 548], [B[0][0] + 60, 640], [MO[0] - 40, MO[1]]] : [[S[0] + 70, S[1] + j], G, [B[0][0], 548 + j * .3], [B[1][0], 548 + j * .3], [B[2][0], 548 + j * .3], step >= 3 ? LOAD : [B[2][0] + 20, 548 + j * .3]];
      q = along(p, grn || gry ? Math.min(1, u * 1.3) : u); if (q[0] > B[0][0] - 20) col = grn ? C.g : gry ? C.k : [C.r, C.y, C.y, C.r][k % 4]; dot(q[0], q[1], col, fade); }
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
  /* mcifirst5l: mcifirst5 의 밝은 장용(2026-12-27, 다수사상자 미니어처 판) — 화면 안은 같고, 바깥 파란 빛 대신 그림자 · 테두리를 준 불투명한 'XVR 모니터' */
  WG.mcifirst5l = WGS.kind((K, t, step, since) => { const { g } = K, { COL, cl, ez, along, pop, rnd } = WGS; const X0 = 800, X1 = 1792, Y0 = 250, Y1 = 912;
    g.save(); g.shadowColor = 'rgba(20,33,61,.30)'; g.shadowBlur = 24; g.shadowOffsetY = 8; g.fillStyle = '#0B1529'; g.strokeStyle = '#2D3B52'; g.lineWidth = 6; g.beginPath(); g.roundRect(X0, Y0, X1 - X0, Y1 - Y0, 20); g.fill(); g.stroke(); g.clip(); g.globalAlpha = .13; g.strokeStyle = COL.b; g.lineWidth = 1; g.shadowBlur = 0; for (let x = X0; x < X1; x += 62) { g.beginPath(); g.moveTo(x, Y0); g.lineTo(x, Y1); g.stroke(); } for (let y = Y0; y < Y1; y += 62) { g.beginPath(); g.moveTo(X0, y); g.lineTo(X1, y); g.stroke(); }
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
  /* <firstin3d> */
  /* firstin3d (2026-12-24): 선착대장 실기평가표 해설 — 빌라(4층) 화재 3D 모형 장면. 캔버스 2D 에 직접 투영한다(바깥 묶음 없음).
     cfg.shot = 구간(cover · enroute · declare · sizeup · strategy · priority · deploy · assign · request · risk · safety · radio · handover · qa), cfg.cx = 화면 중심 x(1920 기준).
     원본: tools/firstin-deck/scene3d.js — 고친 뒤 tools/firstin-deck/inject.py 로 engine.js 에 다시 넣는다. 장면은 교육용 가상 예시이고 축척은 맞지 않는다 */
  WG.firstin3d = WGS.kind((K, t, step, since, cfg) => {
    /* 해설 모드(cfg.view = 'talk'): 그 구간이 끝난 현장을 그대로 두고, 카메라만 물러나며 돌아 왼쪽에 자리 잡는다. 클릭마다 조금씩 돌고 당긴다(글은 장의 요소가 맡는다) */
    const talk = (cfg || {}).view === 'talk', tt = t, since0 = since; if (talk) { t += 60; step = 9; since = () => 99; }
    const { g } = K, { cl, ez, lerp, rnd } = WGS, c = cfg || {}, shot = c.shot || 'qa';
    const ORDER = ['enroute', 'declare', 'sizeup', 'strategy', 'priority', 'deploy', 'assign', 'request', 'risk', 'safety', 'radio', 'handover', 'qa'];
    const INFO = shot === 'steps3' || shot === 'time30' || shot === 'bar100';
    const idx = shot === 'cover' ? -1 : shot === 'orbit' ? 2 : Math.max(0, ORDER.indexOf(shot));
    const on = k => step >= k, a = k => cl(since(k) * 1.6), mv = (k, sec) => ez(cl(since(k) / (sec || 3)));
    const FOG = [232, 237, 243], INK = '#0F2540', RED = '#D9342B', AMB = '#E8590C', BLU = '#1C6FD0', GRN = '#2B8A3E', TEAL = '#0B9BAA';
    /* ---------- 카메라 ---------- */
    const cam = { tx: 2, ty: 4, tz: 4, yaw: .6, pitch: .5, dist: 62, f: 1500, cx: talk ? 660 : c.cx || 660, cy: talk ? 580 : c.cy || 580 };
    const P_STOP = [-3, 10.6], T_STOP = [10.5, 10.6], FIX = [12.2, 7.4], DOOR = [0, 5.1];
    let pump = { x: P_STOP[0], z: P_STOP[1], h: Math.PI }, tank = { x: T_STOP[0], z: T_STOP[1], h: Math.PI };
    if (shot === 'cover') { const u = ez(cl(t / 8.6)); pump.x = lerp(150, P_STOP[0], u); tank.x = pump.x + 14 + (1 - u) * 6; Object.assign(cam, { tx: lerp(pump.x - 14, 3, ez(cl(t / 8))), ty: lerp(3, 5, u), tz: lerp(10, 4, u), yaw: lerp(1.25, .62, u), pitch: lerp(.2, .42, u), dist: lerp(40, 58, u) }); }
    else if (shot === 'enroute') { const u = cl(t / 17), e = u * u * (3 - 2 * u); pump.x = lerp(200, 34, e); tank.x = pump.x + 15; Object.assign(cam, { tx: pump.x - 9, ty: 3, tz: 9, yaw: 1.05 - .12 * e, pitch: .26, dist: 36 }); }
    else if (shot === 'declare') { const u = ez(cl(t / 3.4)); pump.x = lerp(34, P_STOP[0], u); tank.x = lerp(49, T_STOP[0], ez(cl((t - .5) / 3.6))); Object.assign(cam, { tx: lerp(pump.x - 9, 2, u), ty: lerp(3, 4, u), tz: lerp(9, 5, u), yaw: lerp(.93, .5, u), pitch: lerp(.26, .44, u), dist: lerp(36, 50, u) }); }
    else if (shot === 'sizeup') Object.assign(cam, { yaw: .62 + .3 * Math.sin(t * .16 - .4), pitch: .5, dist: 64, tx: 0, tz: 1, ty: 5 });
    else if (shot === 'strategy') Object.assign(cam, { yaw: .42 + .08 * Math.sin(t * .2), pitch: .4, dist: 46, tx: 1, tz: 5, ty: 4.5 });
    else if (shot === 'priority') Object.assign(cam, { yaw: .2 + .1 * Math.sin(t * .18), pitch: .34, dist: 44, tx: 0, tz: 4, ty: 6 });
    else if (shot === 'deploy') Object.assign(cam, { yaw: .78 + .06 * Math.sin(t * .15), pitch: .7, dist: 96, tx: 20, tz: 10, ty: 0, cy: 560 });
    else if (shot === 'assign') Object.assign(cam, { yaw: 1.0 + .07 * Math.sin(t * .17), pitch: .52, dist: 66, tx: 10, tz: 6, ty: 3 });
    else if (shot === 'request') Object.assign(cam, { yaw: .85 + .06 * Math.sin(t * .15), pitch: .62, dist: 92, tx: 22, tz: 12, ty: 0 });
    else if (shot === 'risk') Object.assign(cam, { yaw: -.35 + .1 * Math.sin(t * .16), pitch: .42, dist: 50, tx: -1, tz: 4, ty: 5 });
    else if (shot === 'safety') Object.assign(cam, { yaw: .3 + .08 * Math.sin(t * .17), pitch: .42, dist: 48, tx: 1, tz: 5, ty: 5 });
    else if (shot === 'radio') Object.assign(cam, { yaw: .62 + .07 * Math.sin(t * .15), pitch: .5, dist: 60, tx: 5, tz: 6, ty: 3 });
    else if (shot === 'handover') Object.assign(cam, { yaw: .95 + .06 * Math.sin(t * .16), pitch: .4, dist: 40, tx: 13, tz: 8, ty: 2.5 });
    else if (shot === 'orbit') Object.assign(cam, { yaw: .58 + .2 * Math.sin(t * .11), pitch: .46, dist: 72, tx: 3, tz: 3, ty: 5 });
    else if (shot === 'steps3') Object.assign(cam, { yaw: .4 + .05 * Math.sin(t * .3), pitch: .34, dist: 31, tx: -1.2, tz: 0, ty: 2 });
    else if (shot === 'time30') Object.assign(cam, { yaw: .14 + .04 * Math.sin(t * .3), pitch: .5, dist: 33, tx: -1.4, tz: 0, ty: .6 });
    else if (shot === 'bar100') Object.assign(cam, { yaw: .46 + .06 * Math.sin(t * .25), pitch: .3, dist: 34, tx: 0, tz: 0, ty: 3.9 });
    else Object.assign(cam, { yaw: .5 + .22 * Math.sin(t * .1), pitch: .52, dist: 76, tx: 6, tz: 5, ty: 4 });
    /* 장면 잇기: 앞 구간이 끝난 시점에서 이 구간의 시점으로 2.4초 동안 미끄러진다(한 편의 영상처럼) */
    { const BASE = { declare: { tx: 2, ty: 4, tz: 5, yaw: .5, pitch: .44, dist: 50 }, sizeup: { tx: 0, ty: 5, tz: 1, yaw: .62, pitch: .5, dist: 64 }, strategy: { tx: 1, ty: 4.5, tz: 5, yaw: .42, pitch: .4, dist: 46 }, priority: { tx: 0, ty: 6, tz: 4, yaw: .2, pitch: .34, dist: 44 }, deploy: { tx: 20, ty: 0, tz: 10, yaw: .78, pitch: .7, dist: 96, cy: 560 }, assign: { tx: 10, ty: 3, tz: 6, yaw: 1.0, pitch: .52, dist: 66 }, request: { tx: 22, ty: 0, tz: 12, yaw: .85, pitch: .62, dist: 92 }, risk: { tx: -1, ty: 5, tz: 4, yaw: -.35, pitch: .42, dist: 50 }, safety: { tx: 1, ty: 5, tz: 5, yaw: .3, pitch: .42, dist: 48 }, radio: { tx: 5, ty: 3, tz: 6, yaw: .62, pitch: .5, dist: 60 }, handover: { tx: 13, ty: 2.5, tz: 8, yaw: .95, pitch: .4, dist: 40 } };
      const pv = idx >= 2 && shot !== 'orbit' && !INFO && t < 2.4 ? BASE[ORDER[idx - 1]] : null;
      if (pv) { const u = ez(cl(t / 2.4)), D = { tx: 2, ty: 4, tz: 4, cy: c.cy || 580 }; ['tx', 'ty', 'tz', 'yaw', 'pitch', 'dist', 'cy'].forEach(k => { cam[k] = lerp(pv[k] == null ? D[k] : pv[k], cam[k], u); }); } }
    const GY = { enroute: .95, declare: .5, sizeup: .62, strategy: .42, priority: .2, deploy: .78, assign: 1, request: .85, risk: -.35, safety: .3, radio: .62, handover: .95, qa: .5 };
    if (talk) { const k1 = ez(cl(tt / 3)), sb = n => ez(cl(since0(n) / 1.9)), s1 = sb(1), s2 = sb(2), s3 = sb(3), s4 = sb(4), D0 = cam.dist;
      cam.yaw += .62 * k1 + .13 * s1 + .13 * s2 + .13 * s3 - .3 * s4 + .035 * Math.sin(tt * .22);
      cam.dist = Math.max(62, Math.min(112, D0 * (1 + .42 * k1))) * (1 - .1 * s1 + .04 * s2 - .08 * s3 + .2 * s4);
      cam.pitch = lerp(cam.pitch, Math.min(.66, cam.pitch + .1), k1); cam.cx = lerp(cam.cx, c.tcx || 372, k1); cam.cy = lerp(cam.cy, c.tcy || 640, k1); }
    const cyw = Math.cos(cam.yaw), syw = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    const CP = [cam.tx + cam.dist * syw * cp, cam.ty + cam.dist * sp, cam.tz + cam.dist * cyw * cp];
    const toCam = p => { const dx = p[0] - cam.tx, dy = p[1] - cam.ty, dz = p[2] - cam.tz, x1 = dx * cyw - dz * syw, z1 = dx * syw + dz * cyw; return [x1, dy * cp - z1 * sp, cam.dist - (dy * sp + z1 * cp)]; };
    const scr = q => [cam.cx + cam.f * q[0] / q[2], cam.cy - cam.f * q[1] / q[2]];
    const pr = p => { const q = toCam(p); return q[2] < .6 ? null : [...scr(q), q[2]]; };
    const NEAR = .8, clip = P => { const out = []; for (let i = 0; i < P.length; i++) { const A = P[i], B = P[(i + 1) % P.length], ia = A[2] >= NEAR, ib = B[2] >= NEAR; if (ia) out.push(A); if (ia !== ib) { const u = (NEAR - A[2]) / (B[2] - A[2]); out.push([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, NEAR]); } } return out; };
    const poly = pts => { const q = clip(pts.map(toCam)); if (q.length < 3) return null; return q.map(scr); };
    const trace = s => { g.beginPath(); s.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); };
    const rgb = (col, k, dep) => { let r = col[0] * k, gg = col[1] * k, b = col[2] * k; const fo = cl(((dep || 0) - 70) / 190) * .72; r = lerp(r, FOG[0], fo); gg = lerp(gg, FOG[1], fo); b = lerp(b, FOG[2], fo); return `rgb(${Math.min(255, r) | 0},${Math.min(255, gg) | 0},${Math.min(255, b) | 0})`; };
    const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
    /* ---------- 바닥 ---------- */
    const gp = (pts, fill, stroke, lw, dash, al) => { const s = poly(pts.map(p => [p[0], p[2] || .02, p[1]])); if (!s) return; g.save(); g.globalAlpha = al == null ? 1 : al; trace(s); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 3; if (dash) { g.setLineDash(dash); g.lineDashOffset = -t * 14; } g.stroke(); } g.restore(); };
    /* 솟은 구역: 바닥 도형의 변마다 반투명 벽을 세운다(차량 · 사람과 앞뒤가 맞게 함께 정렬) */
    const fence = (pts, h, col, al) => { if (al <= 0) return; const hh = h * ez(cl(al)); pts.forEach((p0, i) => { const p1 = pts[(i + 1) % pts.length], q = [[p0[0], .03, p0[1]], [p1[0], .03, p1[1]], [p1[0], hh, p1[1]], [p0[0], hh, p0[1]]]; items.push({ dep: toCam([(p0[0] + p1[0]) / 2, hh / 2, (p0[1] + p1[1]) / 2])[2], draw() { const sq = poly(q); if (!sq) return; g.save(); trace(sq); g.globalAlpha = .2 * al; g.fillStyle = col; g.fill(); const tp = poly([q[3], q[2]]); if (tp && tp.length === 2) { g.globalAlpha = .95 * al; g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.moveTo(tp[0][0], tp[0][1]); g.lineTo(tp[1][0], tp[1][1]); g.stroke(); } g.restore(); } }); }); };
    /* 입체 띠: 건물의 한 층(또는 전체)을 감싸는 반투명 상자 — 카메라 쪽 면만 */
    const vol = (x0, z0, x1, z1, y0, y1, col, al, dash) => { if (al <= 0) return; over.push(() => { const F = [[[x0, z1], [x1, z1], [0, 0, 1]], [[x1, z1], [x1, z0], [1, 0, 0]], [[x1, z0], [x0, z0], [0, 0, -1]], [[x0, z0], [x0, z1], [-1, 0, 0]]]; g.save(); F.forEach(([p0, p1, n]) => { const cx = (p0[0] + p1[0]) / 2, cz = (p0[1] + p1[1]) / 2; if (n[0] * (CP[0] - cx) + n[2] * (CP[2] - cz) <= 0) return; const sq = poly([[p0[0], y0, p0[1]], [p1[0], y0, p1[1]], [p1[0], y1, p1[1]], [p0[0], y1, p0[1]]]); if (!sq) return; trace(sq); g.globalAlpha = .13 * al; g.fillStyle = col; g.fill(); g.globalAlpha = al; g.strokeStyle = col; g.lineWidth = 5; g.lineJoin = 'round'; if (dash) { g.setLineDash(dash); g.lineDashOffset = -t * 20; } g.stroke(); }); g.restore(); }); };
    const rect = (x0, z0, x1, z1) => [[x0, z0], [x1, z0], [x1, z1], [x0, z1]];
    const ring = (x, z, r, n) => { const o = []; for (let i = 0; i < (n || 28); i++) { const an = i / (n || 28) * 6.2832; o.push([x + Math.cos(an) * r, z + Math.sin(an) * r]); } return o; };
    const gline = (pts, col, wd, al, dash, y) => { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = col; g.globalAlpha = al == null ? 1 : al; if (dash) { g.setLineDash(dash); g.lineDashOffset = -t * 30; } let pen = false; g.beginPath(); let w = wd; pts.forEach(p => { const q = pr([p[0], y == null ? .08 : y, p[1]]); if (!q) { pen = false; return; } w = Math.max(1.5, wd * cam.f / q[2] / 26); if (pen) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); pen = true; }); g.lineWidth = w; g.stroke(); g.restore(); };
    const part = (pts, u) => { u = cl(u); let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; } let s = u * L; const out = [pts[0]]; for (let i = 0; i < seg.length; i++) { if (s >= seg[i]) { out.push(pts[i + 1]); s -= seg[i]; } else { const k = seg[i] ? s / seg[i] : 0; out.push([lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)]); break; } } return out; };
    const at = (pts, u) => { const o = part(pts, u); return o[o.length - 1]; };
    /* ---------- 상자(면 정렬) ---------- */
    let items = [], grp = null;
    const LIGHT = [.42, .78, .46];
    const hull = P => { P = P.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); const cr = (o, p, q) => (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]), lo = [], up = []; P.forEach(p => { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }); P.slice().reverse().forEach(p => { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); }); return lo.slice(0, -1).concat(up.slice(0, -1)); };
    const SH = [-LIGHT[0] / LIGHT[1] * .6, -LIGHT[2] / LIGHT[1] * .6];
    const shadow = (x, z, w, d, h, ry, al) => { const cs = Math.cos(ry || 0), sn = Math.sin(ry || 0), c = [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]].map(([lx, lz]) => [x + lx * cs + lz * sn, z - lx * sn + lz * cs]), P = hull(c.concat(c.map(q => [q[0] + SH[0] * h, q[1] + SH[1] * h])));
      items.push({ dep: 1e9, draw() { const q = poly(P.map(v => [v[0], .03, v[1]])); if (!q) return; g.save(); g.globalAlpha = al == null ? .16 : al; trace(q); g.fillStyle = '#1B2A44'; g.fill(); g.restore(); } }); };
    const box = (x, y, z, w, h, d, col, ry, dec) => { const cs = Math.cos(ry || 0), sn = Math.sin(ry || 0), cc = typeof col === 'string' ? hex(col) : col;
      const V = (lx, ly, lz) => [x + lx * cs + lz * sn, y + ly, z - lx * sn + lz * cs], N = (nx, nz) => [nx * cs + nz * sn, 0, -nx * sn + nz * cs];
      const w2 = w / 2, d2 = d / 2;
      const F = [['pz', [V(-w2, 0, d2), V(w2, 0, d2), V(w2, h, d2), V(-w2, h, d2)], N(0, 1)], ['nz', [V(w2, 0, -d2), V(-w2, 0, -d2), V(-w2, h, -d2), V(w2, h, -d2)], N(0, -1)], ['px', [V(w2, 0, d2), V(w2, 0, -d2), V(w2, h, -d2), V(w2, h, d2)], N(1, 0)], ['nx', [V(-w2, 0, -d2), V(-w2, 0, d2), V(-w2, h, d2), V(-w2, h, -d2)], N(-1, 0)], ['py', [V(-w2, h, d2), V(w2, h, d2), V(w2, h, -d2), V(-w2, h, -d2)], [0, 1, 0]]];
      F.forEach(([id, pts, n]) => { const cx = (pts[0][0] + pts[2][0]) / 2, cy = (pts[0][1] + pts[2][1]) / 2, cz = (pts[0][2] + pts[2][2]) / 2; if (n[0] * (CP[0] - cx) + n[1] * (CP[1] - cy) + n[2] * (CP[2] - cz) <= 0) return;
        const dep = toCam([cx, cy, cz])[2], k = .66 + .36 * Math.max(0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);
        const it = { dep, draw() { const s = poly(pts); if (!s) return; trace(s); let y0 = 1e9, y1 = -1e9; for (const q0 of s) { if (q0[1] < y0) y0 = q0[1]; if (q0[1] > y1) y1 = q0[1]; } if (id !== 'py' && dep < 58 && y1 - y0 > 90) { const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, rgb(cc, k * 1.05, dep)); gr.addColorStop(1, rgb(cc, k * .87, dep)); g.fillStyle = gr; } else g.fillStyle = rgb(cc, k, dep); g.fill(); g.strokeStyle = rgb(cc, k * .9, dep); g.lineWidth = 1; g.lineJoin = 'round'; g.stroke();
          const fn = dec && (dec[id] || (id !== 'py' && dec.side)); if (!fn || s.length !== 4) return; const q = pts.map(pr); if (q.some(v => !v)) return;
          const UV = (u, v) => { const bx = lerp(pts[0][0], pts[1][0], u), bz = lerp(pts[0][2], pts[1][2], u), by = lerp(pts[0][1], pts[3][1], v), ex = id === 'py' ? lerp(bx, lerp(pts[3][0], pts[2][0], u), v) : bx, ez2 = id === 'py' ? lerp(bz, lerp(pts[3][2], pts[2][2], u), v) : bz; return pr([ex, id === 'py' ? pts[0][1] : by, ez2]); };
          const quad = (u0, v0, u1, v1, fc, al) => { const qs = [UV(u0, v0), UV(u1, v0), UV(u1, v1), UV(u0, v1)]; if (qs.some(v => !v)) return; g.globalAlpha = al == null ? 1 : al; trace(qs); g.fillStyle = typeof fc === 'string' ? fc : rgb(fc, k, dep); g.fill(); g.globalAlpha = 1; };
          const txt = (s2, u, v, hgt, fc) => { const o = UV(u, v), ax = UV(u + .1, v), ay = UV(u, v + .1); if (!o || !ax || !ay) return; const wm = Math.hypot(pts[1][0] - pts[0][0], pts[1][2] - pts[0][2]) || 1, hm = (pts[3][1] - pts[0][1]) || 1; g.save(); g.transform((ax[0] - o[0]) * 10 / wm, (ax[1] - o[1]) * 10 / wm, -(ay[0] - o[0]) * 10 / hm, -(ay[1] - o[1]) * 10 / hm, o[0], o[1]); if ((ax[0] - o[0]) * -(ay[1] - o[1]) - (ax[1] - o[1]) * -(ay[0] - o[0]) < 0) g.scale(-1, 1); g.scale(.01, .01); g.font = `800 ${hgt * 100}px Pretendard, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fc; g.fillText(s2, 0, 0); g.restore(); };
          fn({ quad, txt, id, k, dep }); } };
        (grp || items).push(it); }); };
    const group = (x, y, z, fn) => { const sub = []; grp = sub; fn(); grp = null; if (!sub.length) return; sub.sort((p, q) => q.dep - p.dep); items.push({ dep: toCam([x, y, z])[2], draw() { sub.forEach(s => s.draw()); } }); };
    const sprite = (p, fn) => { const q = pr(p); if (q) (grp || items).push({ dep: q[2], draw() { fn(q, cam.f / q[2]); } }); };
    const fmix = (cc, k, dep) => { const fo = cl((dep - 70) / 190) * .72; return `rgb(${cc.map((v, i) => Math.round(lerp(Math.min(255, v * k), FOG[i], fo))).join(',')})`; };
    /* 둥근 것: 공(나무 · 머리) · 다각형 면 · 바퀴(12각 원통) */
    const ball = (x, y, z, r, cc) => sprite([x, y, z], (q, s) => { const R = r * s; if (R < 7) g.fillStyle = fmix(cc, 1, q[2]); else { const gr = g.createRadialGradient(q[0] - R * .35, q[1] - R * .45, R * .1, q[0], q[1], R); gr.addColorStop(0, fmix(cc, 1.3, q[2])); gr.addColorStop(.7, fmix(cc, 1, q[2])); gr.addColorStop(1, fmix(cc, .8, q[2])); g.fillStyle = gr; } g.beginPath(); g.arc(q[0], q[1], R, 0, 7); g.fill(); });
    const face = (pts, n, cc, extra) => { let cx = 0, cy = 0, cz = 0; pts.forEach(q => { cx += q[0]; cy += q[1]; cz += q[2]; }); cx /= pts.length; cy /= pts.length; cz /= pts.length; if (n[0] * (CP[0] - cx) + n[1] * (CP[1] - cy) + n[2] * (CP[2] - cz) <= 0) return; const dep = toCam([cx, cy, cz])[2], k = .66 + .36 * Math.max(0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);
      (grp || items).push({ dep, draw() { const s = poly(pts); if (!s) return; trace(s); g.fillStyle = rgb(cc, k, dep); g.fill(); if (extra) extra((P2, c2) => { const s2 = poly(P2); if (!s2) return; trace(s2); g.fillStyle = rgb(c2, k, dep); g.fill(); }); } }); };
    const wheel = (x, y, z, r, wd, ry) => { const cs = Math.cos(ry), sn = Math.sin(ry), V = (lx, ly, lz) => [x + lx * cs + lz * sn, y + ly, z - lx * sn + lz * cs], N = (nx, ny, nz) => [nx * cs + nz * sn, ny, -nx * sn + nz * cs], n = 12, rg = (lz, rr) => { const o = []; for (let i = 0; i < n; i++) { const an = i / n * 6.2832; o.push(V(Math.cos(an) * rr, r + Math.sin(an) * rr, lz)); } return o; };
      [1, -1].forEach(sg => face(rg(sg * wd / 2, r), N(0, 0, sg), [30, 32, 36], f => { f(rg(sg * wd / 2, r * .6), [190, 194, 202]); f(rg(sg * wd / 2, r * .24), [92, 96, 104]); }));
      const A = rg(wd / 2, r), B2 = rg(-wd / 2, r); for (let i = 0; i < n; i++) { const j = (i + 1) % n, am = (i + .5) / n * 6.2832; face([A[i], B2[i], B2[j], A[j]], N(Math.cos(am), Math.sin(am), 0), [44, 46, 52]); } };
    /* ---------- 건물 ---------- */
    const fireLv = idx < 0 ? .9 : idx <= 3 ? .75 + .08 * idx : idx < 7 ? 1 : idx < 10 ? .7 : idx < 12 ? .42 : .2;
    const WIN = [.1, .29, .62, .81]; /* 정면 창 4칸의 왼쪽 끝(u) — 폭 .13 */
    const villa = () => { shadow(0, 0, 14.4, 10.4, 12.7); group(0, 6, 0, () => {
      for (let f = 0; f < 4; f++) box(0, f * 3, 0, 14, 3, 10, f === 2 ? [206, 196, 186] : [222, 216, 206], 0, { side(d) { d.quad(0, .93, 1, 1, [168, 160, 150]);
        if (d.id === 'pz') { if (f === 0) { d.quad(.43, 0, .57, .8, [70, 78, 92]); d.quad(.445, 0, .555, .74, '#2B3442'); d.quad(.06, .18, .34, .78, [96, 104, 116]); d.quad(.66, .18, .94, .78, [96, 104, 116]); } else WIN.forEach((u, i) => { const burn = f === 2 && i < 2, sm = f === 3 && i < 2; d.quad(u - .012, .2, u + .142, .76, [246, 246, 244]); d.quad(u, .23, u + .13, .73, burn ? '#3A1A0E' : sm ? '#5B5550' : '#7E93A8'); if (burn) { d.quad(u, .23, u + .13, .73, '#FF7A1A', .55 + .3 * Math.sin(t * 9 + i * 2)); d.quad(u - .02, .76, u + .15, .93, '#2A2420', .5); } else if (sm) d.quad(u - .025, 0, u + .155, .2, '#2A2420', .34); else { d.quad(u, .23, u + .062, .73, '#93A8BC'); d.quad(u + .008, .52, u + .05, .7, '#C9D8E6', .55); } }); if (f === 0) d.quad(0, 0, 1, .05, '#1B2A44', .08); }
        else if (d.id === 'px' || d.id === 'nx') { if (f > 0) [.2, .62].forEach((u, i) => { d.quad(u - .014, .2, u + .194, .76, [246, 246, 244]); const burn = f === 2 && d.id === 'nx' && i === 1; d.quad(u, .23, u + .18, .73, burn ? '#3A1A0E' : '#7E93A8'); if (burn) d.quad(u, .23, u + .18, .73, '#FF7A1A', .5 + .3 * Math.sin(t * 8)); }); else d.quad(.3, 0, .46, .7, [96, 104, 116]); }
        else if (f > 0) [.14, .44, .74].forEach(u => { d.quad(u, .26, u + .12, .7, '#7E93A8'); }); } });
      box(0, 2.55, 5.7, 3.4, .2, 1.4, [148, 152, 160]); box(-7.14, 0, 2.6, .14, 9.4, .14, [232, 190, 40]); [[-5.2, 3.3], [4.1, 3.3], [4.1, 9.3], [6.7, 6.3]].forEach(q => box(q[0], q[1], 5.28, .95, .62, .5, [232, 234, 238], 0, { side(d) { if (d.id === 'pz') d.quad(.14, .16, .86, .84, [176, 182, 190]); } }));
      box(0, 12, 0, 14.4, .7, 10.4, [190, 184, 176]); box(3.6, 12.7, -2, 4, 2.2, 3.4, [200, 194, 186]); box(-4.2, 12.7, 1.6, 1.6, 1.3, 1.6, [120, 150, 190]); }); };
    const blocks = () => { const B = [[-23, -1, 14, 6, 12, [214, 220, 228]], [21.5, -2, 9, 6, 11, [226, 220, 210]], [-2, -19, 20, 12, 10, [214, 214, 208]], [22, -20, 12, 9, 12, [222, 226, 232]], [-24, -20, 14, 15, 10, [228, 222, 214]], [-44, -3, 16, 9, 12, [226, 222, 214]], [-46, -20, 14, 12, 10, [216, 220, 226]]];
      if (idx <= 1) for (let i = 0; i < 16; i++) B.push([44 + i * 11.5, -1 - rnd(i) * 2, 9.4, 6 + Math.floor(rnd(i + 9) * 4) * 3, 10, [214 + rnd(i + 3) * 14, 216 + rnd(i + 5) * 10, 214 + rnd(i + 7) * 16]]);
      else { B.push([44, -1, 12, 9, 10, [220, 222, 226]]); B.push([62, -2, 14, 12, 11, [226, 220, 212]]); B.push([80, -1, 12, 6, 10, [214, 220, 228]]); B.push([44, -20, 14, 9, 10, [226, 222, 214]]); }
      for (let x = -62; x < (idx <= 1 ? 230 : 112); x += 13) { if (x > 40 && x < 76) continue; shadow(x, 21.5, 2.6, 2.6, 4.4, 0, .13); group(x, 2, 21.5, () => { box(x, 0, 21.5, .4, 1.6, .4, [120, 96, 70]); [[0, 2.9, 0, 1.6], [-.85, 2.45, .4, 1.1], [.9, 2.6, -.3, 1.15], [.15, 3.95, .1, 1.05]].forEach(b => ball(x + b[0], b[1], 21.5 + b[2], b[3], [104, 158, 98])); }); }
      B.forEach(b => { shadow(b[0], b[1], b[2], b[4], b[3], 0, .13); group(b[0], b[3] / 2, b[1], () => { const nf = Math.round(b[3] / 3); box(b[0], 0, b[1], b[2], b[3], b[4], b[5], 0, { side(d) { for (let f = 0; f < nf; f++) for (let i = 0; i < 3; i++) { d.quad(.11 + i * .3, (f + .27) / nf, .31 + i * .3, (f + .75) / nf, [240, 240, 238], .9); d.quad(.12 + i * .3, (f + .3) / nf, .3 + i * .3, (f + .72) / nf, [150, 166, 184], .9); } d.quad(0, 0, 1, .04, '#1B2A44', .06); } }); box(b[0], b[3], b[1], b[2] + .3, .35, b[4] + .3, [b[5][0] - 22, b[5][1] - 22, b[5][2] - 20]); }); }); };
    /* ---------- 차량 · 사람 ---------- */
    const ORG = [234, 84, 20], YEL = [250, 214, 40], DRK = [38, 42, 50];
    const chev = d => { d.quad(0, .3, 1, .5, YEL); for (let i = 0; i < 6; i++) d.quad(i / 6, .3, i / 6 + .085, .5, [205, 34, 30]); };
    const truck = (v, kind, lit) => { const cs = Math.cos(v.h), sn = Math.sin(v.h), L = (lx, lz) => [v.x + lx * cs + lz * sn, v.z - lx * sn + lz * cs], bob = Math.sin(t * 22 + v.x) * .015;
      shadow(v.x, v.z, (kind === 'cmd' ? 5.2 : kind === 'tank' ? 9.4 : 7.6) + .3, 2.6, kind === 'cmd' ? 1.9 : 2.8, v.h, .24);
      group(v.x, 1.5, v.z, () => { const HUB = { side(d) { if (d.id === 'pz' || d.id === 'nz') { d.quad(.26, .26, .74, .74, [176, 180, 188]); d.quad(.4, .4, .6, .6, [90, 94, 102]); } } }; const B = (lx, y, lz, w, h, d, col, dec) => { const p = L(lx, lz); box(p[0], y + bob, p[1], w, h, d, col, v.h, dec); }; const W2 = (lx, lz, r, wd) => { const p = L(lx, lz); wheel(p[0], bob, p[1], r, wd, v.h); };
        if (kind === 'cmd') { B(0, .35, 0, 5.2, .5, 2.0, DRK); [[1.6, .95], [1.6, -.95], [-1.6, .95], [-1.6, -.95]].forEach(q => W2(q[0], q[1], .42, .3)); B(0, .7, 0, 5.2, .75, 2.0, [196, 30, 34], { side(d) { d.quad(0, .62, 1, .86, [245, 245, 245]); if (d.id === 'pz' || d.id === 'nz') d.txt('119', .5, .36, .42, '#fff'); } }); B(-.3, 1.45, 0, 4.2, .75, 1.9, [226, 228, 232], { side(d) { d.quad(.06, .12, .94, .82, '#25303E'); } }); B(-.2, 2.2, 0, 1.5, .16, 1.3, [220, 40, 40]); B(-1.2, 2.2, 0, .9, .4, 1.1, [40, 44, 52]); return; }
        const len = kind === 'tank' ? 9.4 : 7.6, bl = len - 2.5, bx = -len / 2 + bl / 2, cx2 = len / 2 - 1.15;
        B(0, .45, 0, len, .5, 2.3, DRK); [[cx2 - .2, 1.1], [cx2 - .2, -1.1], [-len / 2 + 1.5, 1.1], [-len / 2 + 1.5, -1.1], ...(kind === 'tank' ? [[-len / 2 + 2.7, 1.1], [-len / 2 + 2.7, -1.1]] : [])].forEach(q => W2(q[0], q[1], .54, .38));
        B(cx2, .95, 0, 2.3, 1.2, 2.4, ORG, { side(d) { d.quad(0, .48, 1, .8, YEL); for (let i = 0; i < 6; i++) d.quad(i / 6, .48, i / 6 + .085, .8, [205, 34, 30]); d.quad(0, 0, 1, .1, [60, 64, 72]); if (d.id === 'px') { d.quad(.06, .14, .24, .36, '#FFF4C2'); d.quad(.76, .14, .94, .36, '#FFF4C2'); d.quad(.3, .12, .7, .4, [44, 48, 56]); d.quad(.43, .55, .57, .73, [246, 246, 246]); } else if (d.id !== 'nx') d.txt('119', .5, .26, .5, '#fff'); } });
        B(cx2 - .1, 2.15, 0, 2.1, .72, 2.32, ORG, { side(d) { if (d.id === 'px') { d.quad(.05, .06, .95, .9, '#1E2A38'); d.quad(.1, .14, .36, .84, '#5A7590', .5); } else if (d.id !== 'nx') { d.quad(.5, .08, .93, .9, '#1E2A38'); d.quad(.07, .08, .44, .9, '#1E2A38'); d.quad(.54, .16, .68, .84, '#5A7590', .5); } } });
        B(cx2 + 1.2, .55, 0, .16, .42, 2.44, [52, 56, 64]); [1.3, -1.3].forEach(z2 => B(cx2 + .95, 2.0, z2, .12, .46, .16, [40, 44, 52]));
        B(cx2 - .1, 2.85, 0, .7, .1, 2.0, [60, 64, 72]);
        B(cx2 - .1, 2.85, 0, .5, .2, 1.7, [224, 36, 36]);
        if (kind === 'tank') { B(bx, .95, 0, bl, 2.1, 2.4, ORG, { side(d) { chev(d); d.quad(0, 0, 1, .07, YEL); if (d.id === 'pz' || d.id === 'nz') { d.quad(.08, .58, .92, .9, [244, 244, 244], .95); d.txt('119', .5, .74, .5, '#D0241E'); } } }); B(bx, 3.05, 0, bl - .6, .12, 1.2, [176, 182, 190]); }
        else { B(bx, .95, 0, bl, 2.0, 2.4, ORG, { side(d) { chev(d); d.quad(0, 0, 1, .07, YEL); if (d.id === 'pz' || d.id === 'nz') { [[.06, .44], [.5, .94]].forEach(([u0, u1]) => { d.quad(u0, .56, u1, .94, [200, 206, 214]); for (let r = 1; r < 5; r++) d.quad(u0, .56 + r * .076, u1, .568 + r * .076, [150, 156, 166]); }); d.quad(.5, .06, .94, .26, [120, 126, 136]); d.quad(.56, .1, .66, .22, [214, 60, 50]); d.quad(.72, .1, .82, .22, [220, 224, 230]); } else if (d.id === 'nx') d.quad(.15, .2, .85, .9, [150, 156, 166]); } }); B(bx, 2.95, .5, bl - .4, .16, .5, [190, 194, 200], { py(d) { for (let r = 0; r < 9; r++) d.quad(.04 + r * .11, .12, .07 + r * .11, .88, [110, 116, 126]); } }); B(bx, 2.95, -.6, bl - .6, .22, .4, [70, 74, 82]); } });
      if (lit !== false) sprite([...L(len2(kind), 0).slice(0, 1), 3.2, L(len2(kind), 0)[1]], (q, s) => { const bl2 = Math.sin(t * 13 + v.x) > 0; K.lit(() => { K.glow(q[0], q[1], 2.6 * s, bl2 ? 'rgba(255,50,40,.95)' : 'rgba(255,120,60,.7)', .8); }); }); };
    const len2 = kind => kind === 'cmd' ? -.2 : (kind === 'tank' ? 9.4 : 7.6) / 2 - 1.25;
    const TAN = [196, 160, 100], HEL = { c: [18, 154, 168], f: [24, 26, 30], r: [214, 40, 36], d: [240, 120, 30], w: [245, 245, 245] }, BAND = { c: [255, 122, 30], f: [190, 240, 60] };
    const man = (x, z, role, o) => { o = o || {}; const sc = 1.3, hd = o.h || 0, walk = o.walk ? Math.sin(t * 9 + x * 3) * .05 : 0, y = (o.y || 0) + Math.abs(walk), al = o.a == null ? 1 : o.a; if (al <= .02) return;
      shadow(x, z, 1.0, .7, 1.2, hd, .2 * al);
      group(x, y + 1, z, () => { const b = (ly, w, h, d, col, dec) => box(x, y + ly * sc, z, w * sc, h * sc, d * sc, col, hd, dec); const hc = Math.cos(hd), hs = Math.sin(hd), bo = (lx, lz, ly, w, h, d, col, dec) => box(x + (lx * hc + lz * hs) * sc, y + ly * sc, z + (-lx * hs + lz * hc) * sc, w * sc, h * sc, d * sc, col, hd, dec); const bd = BAND[role === 'c' ? 'c' : 'f'];
        if (role === 'v') { b(0, .4, .78, .26, [70, 96, 150]); b(.78, .46, .6, .3, [226, 226, 230]); b(1.38, .24, .26, .24, [236, 200, 170]); return; }
        const sw = walk * 3; [-.12, .12].forEach((lx, i) => { bo(lx, i ? sw : -sw, 0, .19, .82, .28, [150, 122, 76], { side(d) { d.quad(0, .12, 1, .24, bd); d.quad(0, 0, 1, .1, [34, 36, 40]); } }); });
        b(.82, .5, .62, .34, TAN, { side(d) { d.quad(0, .1, 1, .24, bd); d.quad(0, .56, 1, .7, bd); } });
        [-.39, .39].forEach((lx, i) => bo(lx, i ? -sw : sw, .84, .15, .5, .2, TAN, { side(d) { d.quad(0, .1, 1, .26, bd); d.quad(0, 0, 1, .08, [40, 42, 46]); } }));
        if (role !== 'c') { bo(0, -.25, .92, .22, .46, .18, [226, 206, 60]); bo(0, -.2, .86, .4, .1, .12, [30, 32, 36]); }
        sprite([x, y + 1.6 * sc, z], (q, s) => { const r = s * sc * .17, hc2 = HEL[role] || HEL.f; g.fillStyle = fmix([236, 200, 170], 1, q[2]); g.beginPath(); g.arc(q[0], q[1] + r * .3, r * .82, 0, 7); g.fill(); const gr = g.createRadialGradient(q[0] - r * .35, q[1] - r * .6, r * .1, q[0], q[1] - r * .1, r * 1.3); gr.addColorStop(0, fmix(hc2.map(v => v + 80), 1, q[2])); gr.addColorStop(1, fmix(hc2, 1, q[2])); g.fillStyle = gr; g.beginPath(); g.arc(q[0], q[1] - r * .1, r * 1.12, Math.PI, 0); g.lineTo(q[0] + r * 1.3, q[1] + r * .08); g.lineTo(q[0] - r * 1.3, q[1] + r * .08); g.closePath(); g.fill(); g.fillStyle = fmix(role === 'c' ? [255, 255, 255] : [230, 230, 60], 1, q[2]); g.fillRect(q[0] - r * 1.08, q[1] - r * .28, r * 2.16, r * .2); }); });
      if (al < 1) items[items.length - 1].al = al; };
    /* ---------- 표시 ---------- */
    const over = [];
    const tag = (p, s, col, al, o) => { if (al <= 0 || talk) return; o = o || {}; over.push(() => { const q = pr(p); if (!q) return; g.save(); g.globalAlpha = al; g.font = `800 ${o.fs || 26}px Pretendard, sans-serif`; const w = g.measureText(s).width + 36, h = (o.fs || 26) + 22, lift = (o.lift == null ? 78 : o.lift) + (1 - al) * 14, x = Math.max(16, Math.min((o.maxX || 1300) - w, q[0] - w / 2 + (o.dx || 0))), y = Math.max(150, Math.min(852 - h, q[1] - lift - h));
      g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(x + w / 2, y + h); g.stroke(); g.fillStyle = col; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill();
      g.fillStyle = o.fill || col; g.beginPath(); g.roundRect(x, y, w, h, 8); g.fill(); g.fillStyle = o.ink || '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, x + w / 2, y + h / 2 + 1); g.restore(); }); };
    const letter = (x, z, s, al) => { if (al <= 0) return; over.push(() => { const q = pr([x, .1, z]); if (!q) return; g.save(); g.globalAlpha = al; const r = 34; g.fillStyle = INK; g.beginPath(); g.arc(q[0], q[1], r, 0, 7); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 4; g.stroke(); g.font = '800 40px Pretendard, sans-serif'; g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, q[0], q[1] + 2); g.restore(); }); };
    const waves = (p, col, al) => { if (al <= 0 || talk) return; over.push(() => { const q = pr(p); if (!q) return; g.save(); g.strokeStyle = col; g.lineWidth = 4; for (let i = 0; i < 3; i++) { const u = (t * .8 + i / 3) % 1; g.globalAlpha = al * (1 - u); g.beginPath(); g.arc(q[0], q[1], 14 + u * 60, 0, 7); g.stroke(); } g.restore(); }); };
    const link = (p0, p1, col, al) => { if (al <= 0 || talk) return; over.push(() => { const A = pr(p0), B = pr(p1); if (!A || !B) return; const mx = (A[0] + B[0]) / 2, my = Math.min(A[1], B[1]) - 90; g.save(); g.globalAlpha = al; g.strokeStyle = col; g.lineWidth = 4; g.setLineDash([4, 12]); g.lineCap = 'round'; g.lineDashOffset = -t * 40; g.beginPath(); g.moveTo(A[0], A[1]); g.quadraticCurveTo(mx, my, B[0], B[1]); g.stroke(); g.restore(); }); };
    const mark = (p, al) => { if (al <= 0) return; over.push(() => { const q = pr(p); if (!q) return; const y = q[1] - 26 + Math.sin(t * 3) * 4; g.save(); g.globalAlpha = al; g.fillStyle = TEAL; g.beginPath(); g.moveTo(q[0], y + 22); g.lineTo(q[0] - 15, y); g.lineTo(q[0] + 15, y); g.closePath(); g.fill(); g.font = '800 26px Pretendard, sans-serif'; const s = '현장지휘관', w = g.measureText(s).width + 30; g.beginPath(); g.roundRect(q[0] - w / 2, y - 46, w, 46, 8); g.fill(); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, q[0], y - 22); g.restore(); }); };
    /* ---------- 이론 장의 입체 도식(steps3 · time30 · bar100) — 바탕을 칠하지 않아 장 배경이 그대로 보인다 ---------- */
    if (INFO) { const up = (k, sec) => ez(cl(since(k) / (sec || .9))), dash = (x0, z0, x1, z1) => gp(rect(x0, z0, x1, z1), null, 'rgba(15,37,64,.22)', 2, [8, 8]);
      const hop = (P, role) => { const k = Math.min(P.length - 1, step), u = k > 0 ? ez(cl((since(k) - .55) / .9)) : 1, A = P[Math.max(0, k - 1)], B = P[k], px = lerp(A[0], B[0], u), py = lerp(A[1], B[1], u) + (k > 0 ? Math.sin(u * Math.PI) * 1.5 : 0), done = k === P.length - 1 && u >= 1; man(px, 0, role || (done ? 'c' : 'f'), { y: py, h: 0, walk: u > 0 && u < 1 }); if (done) mark([px, py + 3.0, 0], cl(since(k) - 1.5)); };
      if (shot === 'steps3') { const ST = [[-9, 1.3, [92, 124, 168], '60점 이상'], [0, 2.7, [11, 155, 170], '60점 이상'], [9, 4.2, [232, 89, 12], '70점 이상']];
        ST.forEach((s, i) => { dash(s[0] - 3.6, -3, s[0] + 3.6, 3); const u = on(i + 1) ? up(i + 1) : 0; if (u <= 0) return; const h = s[1] * u; shadow(s[0], 0, 7.2, 6, h); group(s[0], h / 2, 0, () => box(s[0], 0, 0, 7.2, h, 6, s[2], 0, { pz(d) { d.txt(String(i + 1), .5, .5, Math.min(.78, 1.5 / s[1]), '#fff'); } })); tag([s[0] - 3.2, h, 2.9], s[3], i === 2 ? AMB : INK, cl(since(i + 1) * 1.6 - .9), { lift: 150 }); });
        hop([[-15, 0], [-9, 1.3], [0, 2.7], [9, 4.2]]); }
      if (shot === 'time30') { const TL = [[5, [92, 124, 168], '평가 안내 5분', 1.0], [20, [232, 89, 12], '가상(VR) 현장지휘 20분', 1.8], [5, [85, 98, 122], '질의응답 5분', 1.0]]; let x0 = -13.6;
        TL.forEach((s, i) => { const w = s[0] * .9, xa = x0; x0 += w + .2; dash(xa, -2.2, xa + w, 2.2); const u = on(i + 1) ? up(i + 1, 1.1) : 0; if (u <= 0) return; const ww = Math.max(.05, w * u); shadow(xa + ww / 2, 0, ww, 4.4, s[3]); group(xa + ww / 2, s[3] / 2, 0, () => box(xa + ww / 2, 0, 0, ww, s[3], 4.4, s[1])); tag([xa + w / 2, s[3], -2.2], s[2], i === 1 ? AMB : INK, cl(since(i + 1) * 1.6 - 1.2), { lift: i === 1 ? 150 : 100 }); });
        hop([[-16.6, 0], [-11.35, 1.0], [.1, 1.8], [11.55, 1.0]], 'c'); }
      if (shot === 'bar100') { const TW = [[7], [5, -10, 5], [-10, 7, -10, 5, 7, -10], [7, 7], [10]], GC = [[92, 124, 168], [60, 170, 182], [244, 184, 140], [136, 118, 204], [110, 122, 146]], SUM = [7, 20, 49, 14, 10], foc = step === 2 ? [0, 1] : step === 3 ? [2] : step === 4 ? [3, 4] : null;
        TW.forEach((tw, i) => { const x = (i - 2) * 4.6; dash(x - 1.7, -1.7, x + 1.7, 1.7); const u = on(1) ? ez(cl((since(1) - i * .18) / 1.0)) : 0; if (u <= 0) return; const dim = foc && !foc.includes(i), H = SUM[i] * .17 * u; let y = 0; shadow(x, 0, 3.4, 3.4, H);
          group(x, H / 2, 0, () => tw.forEach((p, j) => { const h = Math.abs(p) * .17 * u, star = p < 0; let col = star ? [232, 89, 12] : GC[i].map(v => Math.min(255, v + (j % 2 ? 16 : 0))); if (dim) col = col.map(v => lerp(v, 228, .74)); box(x, y, 0, 3.4, Math.max(.02, h - .07), 3.4, col, 0, star ? { pz(d) { d.txt('★', .5, .5, .66, '#fff'); } } : null); y += h; }));
          tag([x, H, 0], '①②③④⑤'[i] + ' ' + SUM[i] + '점', i === 2 ? AMB : INK, cl(since(1) * 1.6 - 1.8 - i * .3) * (dim ? .3 : 1), { lift: 46 }); }); }
      items.sort((p, q) => q.dep - p.dep); items.forEach(it => { if (it.al != null) { g.save(); g.globalAlpha = it.al; it.draw(); g.restore(); } else it.draw(); }); over.forEach(f => f()); return; }
    if (step > 0 && !INFO && idx >= 0 && shot !== 'orbit') { const s0 = since(step); if (s0 >= 0 && s0 < 1.8) { const pu = Math.sin(cl(s0 / 1.8) * Math.PI); cam.dist *= 1 - .05 * pu; cam.pitch -= .012 * pu; } }
    /* ---------- 장면 상태 ---------- */
    const arrived = idx >= 1 || (shot === 'cover' && t > 8.4);
    let cmdP = [-1.2, 8.3];
    if (shot === 'sizeup') cmdP = at([[-1.2, 8.3], [5, 8], FIX], mv(3, 3.5)); else if (idx > 2) cmdP = FIX;
    const HOSE = [[-.6, 9.3], [-.9, 7.6], [-.2, 6.2], DOOR];
    const hoseU = shot === 'strategy' ? mv(1, 4) : idx > 3 ? 1 : 0;
    const supU = shot === 'deploy' ? mv(5, 3) : idx > 5 ? 1 : 0;
    const HYD = [-15.5, 7.2], P2_WAIT = [44, 10.6], P2_SET = [12.6, 1.2];
    const p2In = shot === 'deploy' ? mv(3, 4) : idx > 5 ? 1 : 0, p2Go = shot === 'assign' ? mv(1, 5) : idx > 6 ? 1 : 0;
    let p2 = null; if (p2In > 0) { if (p2Go > 0) { const q = at([P2_WAIT, [17, 10.6], [14.4, 9], [13.2, 4], P2_SET], p2Go), q2 = at([P2_WAIT, [17, 10.6], [14.4, 9], [13.2, 4], P2_SET], Math.min(1, p2Go + .02)); p2 = { x: q[0], z: q[1], h: p2Go >= 1 ? Math.PI / 2 : Math.atan2(-(q2[1] - q[1]), q2[0] - q[0]) }; } else p2 = { x: lerp(110, P2_WAIT[0], p2In), z: P2_WAIT[1], h: Math.PI }; }
    const ambIn = shot === 'request' ? mv(1, 4) : idx > 7 ? 1 : 0, carIn = shot === 'handover' ? mv(1, 4) : idx > 11 ? 1 : 0;
    const evac = shot === 'safety' ? mv(3, 4) : 0;
    /* ---------- 그리기: 바닥 ---------- */
    { const sky = g.createLinearGradient(0, 0, 0, 520); sky.addColorStop(0, '#CBDCEE'); sky.addColorStop(1, `rgb(${FOG[0]},${FOG[1]},${FOG[2]})`); g.fillStyle = sky; g.fillRect(0, 0, 1920, 1080); }
    const far = idx <= 1;
    gp(rect(-70, -60, far ? 240 : 120, 70), '#DCE2E8');
    gp(rect(-70, 7.6, far ? 240 : 120, 17.6), '#B4BBC4'); gp(rect(12, -34, 15.4, 7.6), '#BCC2CA');
    gp(rect(-70, 6.2, far ? 240 : 120, 7.6), '#CFD5DB'); gp(rect(-70, 17.6, far ? 240 : 120, 19), '#CFD5DB');
    for (let x = -66; x < (far ? 236 : 116); x += 7) gp(rect(x, 12.5, x + 3.4, 12.72), '#F4F6F8');
    gp(rect(48, 20.5, 70, 33), '#C9D0D8', '#AEB6C0', 2);
    for (let z = 8.2; z < 17.2; z += 1.3) gp(rect(18, z, 21, z + .65), '#F4F6F8');
    /* 구역 */
    if (shot === 'deploy' && on(2)) { const al = a(2); gp(ring(0, 0, 13.5, 40), 'rgba(217,52,43,.13)', RED, 4, [14, 10], al); gp(rect(-3.4, 5.6, 3.4, 7.4), 'rgba(232,89,12,.3)', AMB, 4, null, al); gp(rect(48, 20.5, 70, 33), 'rgba(28,111,208,.22)', BLU, 4, [14, 10], al); fence(ring(0, 0, 13.5, 40), 1.5, RED, al); fence(rect(-3.4, 5.6, 3.4, 7.4), 1.1, AMB, al); fence(rect(48, 20.5, 70, 33), 2.2, BLU, al); }
    if (shot === 'risk' && on(2)) { const al = a(2); gp(rect(-10.5, -5.5, -7.2, 6), 'rgba(217,52,43,.28)', RED, 4, [10, 8], al); gp(rect(-7, 5.2, -1.2, 7), 'rgba(217,52,43,.28)', RED, 4, [10, 8], al); fence(rect(-10.5, -5.5, -7.2, 6), 3.4, RED, al); fence(rect(-7, 5.2, -1.2, 7), 3.4, RED, al); }
    if (shot === 'sizeup' && on(3)) { gp(ring(FIX[0], FIX[1], 1.7, 24), 'rgba(11,155,170,.2)', TEAL, 4, null, a(3)); fence(ring(FIX[0], FIX[1], 1.7, 24), .7, TEAL, a(3)); }
    if (shot === 'safety' && on(2)) { gp(rect(-1.6, 5.3, 1.6, 7.6), 'rgba(43,138,62,.25)', GRN, 4, null, a(2)); fence(rect(-1.6, 5.3, 1.6, 7.6), 1.1, GRN, a(2)); }
    if (evac > 0) { gp(ring(5.5, 8.4, 2.6, 24), 'rgba(28,111,208,.2)', BLU, 4, null, evac); fence(ring(5.5, 8.4, 2.6, 24), .8, BLU, cl(evac * 2)); }
    if (shot === 'handover' && on(2)) fence(ring(13, 7.6, 2.3, 24), .7, TEAL, a(2) * (on(3) ? .5 : 1));
    /* 호스 */
    if (hoseU > 0) { gline(part(HOSE, hoseU), '#F3F0E6', 5.5); gline(part(HOSE, hoseU), '#C9C2AE', 2, .7, [3, 9]); }
    if (supU > 0) { const S1 = [[T_STOP[0] - 4.9, 10.6], [3.6, 9.5], [1.4, 9.6]], S2 = [HYD, [-12, 8.3], [-7.2, 9.4]]; gline(part(S1, supU), '#F3F0E6', 6); gline(part(S1, supU), BLU, 2.4, .9, [6, 10]); gline(part(S2, supU), '#F3F0E6', 6); gline(part(S2, supU), BLU, 2.4, .9, [6, 10]); }
    const H2 = [[12.6, 3.4], [10.6, 3.2], [9.2, 1.4]]; const h2U = shot === 'assign' ? ez(cl((since(1) - 5) / 3)) : idx > 6 ? 1 : 0; if (h2U > 0) { gline(part(H2, h2U), '#F3F0E6', 5.5); }
    /* ---------- 그리기: 입체 ---------- */
    blocks(); villa();
    group(HYD[0], .5, HYD[1], () => { box(HYD[0], 0, HYD[1], .5, 1.0, .5, [214, 40, 36]); box(HYD[0], 1.0, HYD[1], .62, .2, .62, [236, 196, 40]); });
    truck(pump, 'pump'); truck(tank, 'tank');
    if (p2) truck(p2, 'pump');
    if (ambIn > 0) { const v = { x: lerp(120, 54, ambIn), z: 24, h: Math.PI }; group(v.x, 1.2, v.z, () => { box(v.x, .4, v.z, 5.6, 2.2, 2.1, [244, 244, 244], v.h, { side(d) { d.quad(0, .3, 1, .42, [36, 150, 80]); if (d.id === 'pz' || d.id === 'nz') d.txt('119', .5, .68, .5, '#D0241E'); } }); box(v.x - .4, 2.6, v.z, 1.2, .18, 1.4, [220, 40, 40], v.h); }); const w = { x: lerp(128, 62, ambIn), z: 28.5, h: Math.PI }; group(w.x, 1.4, w.z, () => { box(w.x, .5, w.z, 8.6, 2.2, 2.4, [214, 40, 36], w.h, { side(d) { chev(d); } }); box(w.x + .6, 2.8, w.z, 7.4, .4, 1.0, [200, 204, 210], w.h); }); }
    if (carIn > 0) truck({ x: lerp(90, 21.5, carIn), z: 10.6, h: Math.PI }, 'cmd');
    /* 사람 */
    if (arrived || (shot === 'declare' && t > 3.6)) { const ap = shot === 'declare' ? cl((t - 3.6) * 2) : 1; man(cmdP[0], cmdP[1], 'c', { walk: shot === 'sizeup' && since(3) > 0 && since(3) < 3.5, a: ap, h: .3 });
      man(-6.6, 9.1, 'd', { a: ap });                                         /* 펌프 조작 운전원 */
      const idleA = [[2.2, 8.5], [3.1, 8.7]], idleB = [[4.2, 8.4], [5.2, 8.7]];
      const inA = shot === 'strategy' ? mv(1, 4) : idx > 3 ? 1 : 0, inB = shot === 'priority' ? mv(2, 4) : idx > 4 ? 1 : 0;
      const out = evac;                                                      /* 긴급탈출: 건물 밖 집결 */
      idleA.forEach((p, i) => { let q = at([p, [-.4 + i * .8, 7.4], [-.2 + i * .5, 5.6]], inA), al = inA >= 1 ? 0 : 1; if (out > 0) { q = at([DOOR, [2, 6.8], [4.8 + i * .9, 8.2]], out); al = cl(out * 4); } man(q[0], q[1], 'f', { a: al * ap, walk: (inA > 0 && inA < 1) || (out > 0 && out < 1) }); });
      idleB.forEach((p, i) => { let q = at([p, [.8 + i * .7, 7.2], [.2 + i * .5, 5.6]], inB), al = inB >= 1 ? 0 : 1; if (out > 0) { q = at([DOOR, [2.4, 7.2], [5.2 + i * .9, 9.2]], out); al = cl(out * 4 - .6); } man(q[0], q[1], i ? 'f' : 'r', { a: al * ap, walk: (inB > 0 && inB < 1) || (out > 0 && out < 1) }); });
      /* 투시: 건물 안으로 들어간 대원을 벽 너머로 비춰 보인다(3층 진압조 · 4층 구조조) */
      if (!(out > 0) && idx >= 3 && idx <= 11) { const xr = (x, y, z, role, al) => { if (al <= 0) return; over.push(() => { const q = pr([x, y, z]); if (!q) return; const u = cam.f / q[2], bw = u * .62, bh = u * 1.25, hr = u * .27, bob = Math.sin(t * 2.2 + x) * u * .03; g.save(); g.globalAlpha = .34 * al; g.fillStyle = '#EAF6F8'; g.beginPath(); g.ellipse(q[0], q[1] - u * .95, u * .8, u * 1.3, 0, 0, 7); g.fill(); g.globalAlpha = .95 * al; g.strokeStyle = TEAL; g.lineWidth = 2.5; g.setLineDash([7, 6]); g.lineDashOffset = -t * 10; g.stroke(); g.setLineDash([]); g.fillStyle = '#A8874F'; g.beginPath(); g.roundRect(q[0] - bw / 2, q[1] - bh + bob, bw, bh, bw * .28); g.fill(); g.fillStyle = '#D8E84A'; g.fillRect(q[0] - bw / 2, q[1] - bh * .62 + bob, bw, bh * .1); g.fillRect(q[0] - bw / 2, q[1] - bh * .2 + bob, bw, bh * .08); g.fillStyle = '#ECC8AA'; g.beginPath(); g.arc(q[0], q[1] - bh - hr * .55 + bob, hr * .8, 0, 7); g.fill(); g.fillStyle = role === 'r' ? '#D8342C' : '#2A2E36'; g.beginPath(); g.arc(q[0], q[1] - bh - hr * .75 + bob, hr, Math.PI, 0); g.closePath(); g.fill(); g.restore(); }); };
        const aIn = shot === 'strategy' ? cl((since(1) - 4.2) / 1.2) : inA >= 1 ? 1 : 0, bIn = shot === 'priority' ? cl((since(2) - 4.2) / 1.2) : inB >= 1 ? 1 : 0, resc = idx > 9 || (shot === 'safety' && step >= 3);
        [0, 1].forEach(i => xr(-1.6 + i * 1.5, 6.3, 3.9, 'f', aIn)); [0, 1].forEach(i => xr(resc ? 1.6 + i * 1.5 : -5.4 + i * 1.5, resc ? 6.3 : 9.4, 3.9, i ? 'f' : 'r', bIn)); }
      if (shot === 'safety' && on(2) || idx > 9) { const al = shot === 'safety' ? a(2) : 1; if (!(evac > 0)) { man(-1, 6.4, 'f', { a: al }); man(.9, 6.5, 'f', { a: al }); } }
      if (p2 && p2Go >= 1) { man(10, 2.6, 'f'); man(9.3, 1.2, 'f'); man(13.6, 4.4, 'd'); }
      if (carIn >= 1) { const u = shot === 'handover' ? ez(cl((since(1) - 4) / 2.5)) : 1; const q = at([[19.4, 8.6], [13.9, 7.8]], u); man(q[0], q[1], 'c', { walk: u > 0 && u < 1, h: -1.2 }); } }
    /* 구조대상자(4층 창) */
    const saved = idx > 9 || (shot === 'safety' && step >= 3);
    if (!saved) sprite([-4.6, 10.4, 5.05], (q, s) => { const w = s * .55, wv = Math.sin(t * 6) * .25; g.fillStyle = '#E9D2B8'; g.beginPath(); g.arc(q[0], q[1] - s * .62, w * .42, 0, 7); g.fill(); g.fillStyle = '#3B6FB8'; g.fillRect(q[0] - w * .5, q[1] - s * .42, w, s * .5); g.strokeStyle = '#3B6FB8'; g.lineWidth = Math.max(2, s * .12); g.lineCap = 'round'; g.beginPath(); g.moveTo(q[0] + w * .4, q[1] - s * .34); g.lineTo(q[0] + w * (1 + wv), q[1] - s * .9); g.stroke(); });
    items.sort((p, q) => q.dep - p.dep); items.forEach(it => { if (it.al != null) { g.save(); g.globalAlpha = it.al; it.draw(); g.restore(); } else it.draw(); });
    /* ---------- 불 · 연기 · 물 ---------- */
    const front = CP[2] > 5, west = CP[0] < -7;
    const flame = (p, wd) => { const q = pr(p); if (!q) return; const s = cam.f / q[2] * wd; K.lit(() => { K.glow(q[0], q[1] - s * .3, s * 2.4, 'rgba(255,120,30,.9)', .34 * fireLv); }); for (let i = 0; i < 4; i++) { const ph = t * (5 + i) + i * 2 + p[0], hh = s * (1 + .35 * Math.sin(ph)) * (.7 + fireLv * .5), xx = q[0] + (i - 1.5) * s * .3; const gr = g.createLinearGradient(0, q[1], 0, q[1] - hh * 1.5); gr.addColorStop(0, 'rgba(255,214,90,.95)'); gr.addColorStop(.5, 'rgba(255,120,20,.85)'); gr.addColorStop(1, 'rgba(220,50,10,0)'); g.fillStyle = gr; g.beginPath(); g.moveTo(xx - s * .22, q[1]); g.quadraticCurveTo(xx - s * .3, q[1] - hh * .7, xx + Math.sin(ph * 1.3) * s * .16, q[1] - hh * 1.5); g.quadraticCurveTo(xx + s * .3, q[1] - hh * .7, xx + s * .22, q[1]); g.fill(); } };
    const smoke = (p, n, sz, dark) => { for (let i = 0; i < n; i++) { const u = (t * .16 + rnd(i * 3.1 + p[0])) % 1, q = pr([p[0] + (rnd(i + 5) - .5) * 1.6 + u * 3.2 + Math.sin(t * .7 + i) * .5, p[1] + u * 13, p[2] + u * 1.2 - .4]); if (!q) continue; const s = cam.f / q[2] * sz * (.6 + u * 2.1), sh = dark ? 52 + u * 60 : 120 + u * 50; g.globalAlpha = (1 - u) * (u < .08 ? u / .08 : 1) * .66 * (.45 + fireLv * .55); const cs2 = `${sh | 0},${sh | 0},${(sh + 6) | 0}`; g.fillStyle = `rgb(${cs2})`; const al0 = g.globalAlpha; g.globalAlpha = al0 * .55; g.beginPath(); g.arc(q[0], q[1], s * 1.15, 0, 7); g.fill(); g.globalAlpha = al0 * .75; g.beginPath(); g.arc(q[0], q[1], s * .78, 0, 7); g.fill(); } g.globalAlpha = 1; };
    if (front) { [WIN[0], WIN[1]].forEach(u => { const x = -7 + (u + .065) * 14; flame([x, 6.9, 5.05], 1.5); smoke([x, 8.4, 5.2], 9, .95, true); }); smoke([-7 + (WIN[0] + .065) * 14, 11.4, 5.2], 5, .8); }
    if (west) { flame([-7.05, 6.9, -2], 1.5); smoke([-7.2, 8.4, -2], 8, .95, true); }
    smoke([-3.5, 12.9, 1], 10, 1.25, false);
    if (front && idx >= 0) { const q = pr([-3.6, .1, 8.2]); if (q) { const fl = .8 + .2 * Math.sin(t * 9) * Math.sin(t * 5.3); K.lit(() => K.glow(q[0], q[1], cam.f / q[2] * 7, 'rgba(255,130,50,1)', .16 * fireLv * fl)); } }
    if (h2U >= 1 && shot !== 'cover') { const A = pr([9.2, 1.4, 1.4]), B = pr([7.3, 6.6, .6]); if (A && B) { g.save(); g.strokeStyle = 'rgba(90,170,245,.8)'; g.lineWidth = 6; g.lineCap = 'round'; g.setLineDash([16, 10]); g.lineDashOffset = -t * 70; g.beginPath(); g.moveTo(A[0], A[1]); g.quadraticCurveTo((A[0] + B[0]) / 2, Math.min(A[1], B[1]) - 60, B[0], B[1]); g.stroke(); g.restore(); } }
    /* ---------- 구간별 표시 ---------- */
    const CM = [cmdP[0], 2.9, cmdP[1]];
    const cmdMark = shot === 'orbit' ? 0 : shot === 'declare' ? a(1) : shot === 'handover' ? 1 - a(3) : (idx >= 2 && idx <= 11) ? 1 : 0;
    if (shot !== 'cover') mark(CM, cmdMark);
    if (shot === 'enroute') { const PP = [pump.x, 3.4, pump.z]; if (on(1)) { waves(PP, BLU, a(1) * (on(2) ? .4 : 1)); tag(PP, '① 정보수집 — 상황실 · 지령서', BLU, a(1), { lift: 120, dx: -40 }); } if (on(2)) { link(PP, [tank.x, 3.4, tank.z], AMB, a(2)); tag([tank.x, 3.4, tank.z], '② 중요정보 전파 — 출동대 전체', AMB, a(2), { lift: 60, dx: 60 }); } }
    if (shot === 'declare' && on(1)) { waves(CM, TEAL, a(1)); }
    if (shot === 'sizeup') { if (on(1)) { tag([-4, 7.4, 5], '3층 화염 · 연기 분출', RED, a(1), { lift: 30, dx: -150 }); tag([-4.6, 10.6, 5], '4층 구조대상자', AMB, a(1), { lift: 120, dx: 120 }); tag([15, 9, 4.5], '인접 건물', INK, a(1), { lift: 60 }); }
      if (on(2)) { letter(0, 9, 'A', a(2)); letter(-10.5, 0, 'B', a(2)); letter(0, -8.5, 'C', a(2)); letter(10, 0, 'D', a(2)); }
      if (on(3)) tag([FIX[0], .1, FIX[1]], '고정지휘 위치 — A · D 두 면이 보이는 곳', TEAL, a(3), { lift: 150 }); }
    if (shot === 'strategy') { if (on(1)) tag([0, 2.4, 5.1], '공격전략 — 내부 진입', RED, a(1) * (on(2) ? .45 : 1), { lift: 110, dx: 150 }); if (on(2)) { const al = a(2); vol(-7.5, -5.5, 7.5, 5.5, 0, 12.6, BLU, al * (.65 + .35 * Math.sin(t * 4)), [18, 12]); tag([7, 11, 5.1], '상황 변화 → 방어전략으로 전환', BLU, al, { lift: 90, dx: 90 }); } }
    if (shot === 'priority') { if (on(1)) tag([DOOR[0], 2.2, DOOR[1]], '대원안전 — 2인 1조 · 진입 통제', GRN, a(1), { lift: 30, dx: 230 }); if (on(2)) { vol(-7.2, -5.2, 7.2, 5.2, 9.3, 12.4, AMB, a(2) * (on(3) ? .45 : 1)); tag([-4.6, 10.6, 5], '인명구조 — 4층 구조대상자', AMB, a(2), { lift: 110, dx: 110 }); } if (on(3)) { vol(-7.2, -5.2, 7.2, 5.2, 6.2, 9.3, RED, a(3)); tag([-4, 7.2, 5], '사고안정화 — 3층 화점', RED, a(3), { lift: 20, dx: -170 }); } }
    if (shot === 'deploy') { if (on(1)) { const al = a(1); vol(-7.2, -5.2, 7.2, 5.2, 6.2, 9.3, RED, al); vol(-7.2, -5.2, 7.2, 5.2, 9.3, 12.4, AMB, al); const a1 = al * (on(2) ? 0 : 1); tag([7, 7.5, 5.1], '발화층(3층)', RED, a1, { lift: 10, dx: 150 }); tag([7, 10.5, 5.1], '직상층(4층)', AMB, a1, { lift: 60, dx: 150 }); }
      if (on(2)) { const a2 = a(2) * (on(4) ? 0 : 1); tag([-9.5, .1, 9.5], '① 위험구역', RED, a2, { lift: 60, dx: -120 }); tag([2.6, .1, 6.6], '② 직전대기', AMB, a2, { lift: 230, dx: 60 }); tag([59, .1, 27], '③ 자원대기소', BLU, a(2), { lift: 110 }); }
      if (on(3) && p2) tag([p2.x, 3.2, p2.z], '대기 1단계 — 임무대기 보고', INK, a(3) * (on(5) ? 0 : 1), { lift: 70 });
      if (on(4)) { tag([pump.x, 3.2, pump.z], '1선 펌프', RED, a(4), { lift: 150, dx: -40 }); tag([tank.x, 3.3, tank.z], '중요 탱크', BLU, a(4), { lift: 110, dx: 40 }); }
      if (on(5)) tag([HYD[0], 1.2, HYD[1]], '소화전 점령 · 급수', BLU, a(5), { lift: 90, dx: -40 }); }
    if (shot === 'assign') { if (on(1)) { link(CM, [p2.x, 3.2, p2.z], TEAL, a(1) * (p2Go >= 1 ? .3 : 1)); tag([p2.x, 3.2, p2.z], p2Go >= 1 ? 'D방면 — 외부 연소확대 방지' : '임무지시: 목표 · 위치 · 임무', TEAL, a(1), { lift: 80 }); } if (on(2)) { tag([-3.5, 13, 1], '효과 확인 → 임무 조정', INK, a(2), { lift: 130 }); waves(CM, TEAL, a(2) * .7); } }
    if (shot === 'request') { if (on(1)) { waves(CM, AMB, a(1) * .8); tag([56, 2.6, 26], '추가 소방력 · 유관기관 도착', BLU, a(1), { lift: 90 }); } if (on(2)) tag(CM, '필요 시 대응단계 발령 · 통제단 가동 건의', AMB, a(2), { lift: 150, dx: 40 }); }
    if (shot === 'risk') { if (on(1)) { tag([-2, 9.5, 5.1], '외부 — 유리 · 외장재 낙하', AMB, a(1), { lift: 90, dx: 140 }); tag([-7.1, 3, 2], '외부 — 가스 배관 · 전선', AMB, a(1), { lift: 60, dx: -120 }); tag([0, 6.8, 5.1], '내부 — 급격한 연소 확대', RED, a(1), { lift: -110, dx: 210 }); } if (on(2)) tag([-8.8, .1, 3], '진입 금지 구역', RED, a(2), { lift: 40, dx: -40 }); }
    if (shot === 'safety') { if (on(1)) { tag([-4.6, 10.6, 5], '구조대상자 정보 공유 · 전파', AMB, a(1) * (on(3) ? 0 : 1), { lift: 110, dx: 120 }); waves(CM, AMB, a(1) * (on(2) ? 0 : .8)); } if (on(2)) tag([0, .1, 6.6], evac > 0 ? '신속동료구조팀(RIT) 대기' : '비상탈출로 확보 · 신속동료구조팀(RIT)', GRN, a(2), { lift: 170, dx: -170 }); if (on(3)) { tag([5.5, 2.6, 8.4], evac >= 1 ? '인원점검 — 4명 / 4명' : '긴급탈출 — 건물 밖 집결', BLU, a(3), { lift: 90, dx: 120 }); waves([pump.x, 3.2, pump.z], RED, a(3) * (evac >= 1 ? 0 : 1)); } }
    if (shot === 'radio') { if (on(1)) { link(CM, [DOOR[0], 2, DOOR[1]], TEAL, a(1)); waves(CM, TEAL, a(1) * .8); } if (on(2)) { link(CM, [pump.x, 3, pump.z], INK, a(2) * .7); if (p2) link(CM, [p2.x, 3, p2.z], INK, a(2) * .7); tag(CM, '무전 통제 — 지휘관 중심', INK, a(2) * (on(3) ? .4 : 1), { lift: 150 }); } if (on(3)) { waves([DOOR[0], 2, DOOR[1]], RED, a(3)); tag([DOOR[0], 2.4, DOOR[1]], '우선순위보고 — 끼어들기 허용', RED, a(3), { lift: 60, dx: -190 }); } }
    if (shot === 'handover') { const N = [13.9, 2.9, 7.8]; if (on(1) && carIn < 1) tag([lerp(90, 21.5, carIn), 2.6, 10.6], '지휘차 도착', INK, a(1), { lift: 60 }); if (on(2)) { gp(ring(13, 7.6, 2.3, 24), 'rgba(11,155,170,.18)', TEAL, 4, null, a(2)); tag([13, .1, 7.6], '대면 브리핑 — 인수 · 인계', TEAL, a(2) * (on(3) ? .4 : 1), { lift: 210, dx: -80 }); } if (on(3)) { mark(N, a(3)); waves(N, TEAL, a(3) * .8); } }
    if (talk && c.gl) { const ry = (GY[shot] == null ? .5 : GY[shot]) + .82, R = [Math.cos(ry), 0, -Math.sin(ry)], U = [-Math.sin(ry), 0, -Math.cos(ry)], sz = cam.dist * .07, d = cam.dist * .19;
      g.save(); g.font = '800 100px Pretendard, sans-serif'; const wd = g.measureText(c.gl).width * sz / 100; g.restore();
      const P = [cam.tx + Math.sin(ry) * d - R[0] * wd / 2, .06, cam.tz + Math.cos(ry) * d - R[2] * wd / 2], A = pr(P), B = pr([P[0] + R[0], P[1], P[2] + R[2]]), C = pr([P[0] + U[0], P[1], P[2] + U[2]]);
      if (A && B && C) { g.save(); g.globalAlpha = .5 * ez(cl((tt - 1.2) / 1.6)); g.transform(B[0] - A[0], B[1] - A[1], A[0] - C[0], A[1] - C[1], A[0], A[1]); g.scale(sz / 100, sz / 100); g.font = '800 100px Pretendard, sans-serif'; g.textAlign = 'left'; g.fillStyle = INK; g.fillText(c.gl, 0, 0); g.fillStyle = AMB; g.fillRect(0, 22, g.measureText(c.gl).width, 9); g.restore(); } }
    over.forEach(f => f());
    if (talk) { const k1 = ez(cl(tt / 2.2)), F = a => `rgba(243,245,249,${a})`; let gr = g.createLinearGradient(590, 0, 790, 0); gr.addColorStop(0, F(0)); gr.addColorStop(1, F(.95 * k1)); g.fillStyle = gr; g.fillRect(590, 0, 1330, 1080);
      gr = g.createLinearGradient(0, 0, 0, 250); gr.addColorStop(0, F(.96 * k1)); gr.addColorStop(.6, F(.8 * k1)); gr.addColorStop(1, F(0)); g.fillStyle = gr; g.fillRect(0, 0, 1920, 250);
      gr = g.createLinearGradient(0, 960, 0, 1030); gr.addColorStop(0, F(0)); gr.addColorStop(1, F(.92 * k1)); g.fillStyle = gr; g.fillRect(0, 960, 1920, 120); }
    if (shot === 'orbit') { const gr = g.createLinearGradient(880, 0, 1240, 0); gr.addColorStop(0, 'rgba(243,245,249,1)'); gr.addColorStop(1, 'rgba(243,245,249,0)'); g.fillStyle = gr; g.fillRect(0, 0, 1240, 1080); }
    if (shot !== 'cover' && shot !== 'orbit' && !talk) { g.save(); g.font = '600 24px Pretendard, sans-serif'; g.fillStyle = 'rgba(15,37,64,.55)'; g.textAlign = 'left'; g.fillText('교육용 가상 장면 · 축척 아님', 40, 1048); g.restore(); }
  }, 6);
  /* </firstin3d> */
  /* 실시간 입체 평면도(floor3d · 2026-12-28): 그리는 곳은 ts/floor3d.js — 이 장치가 든 교안에서만 부른다. 편집 · 목록 · WebGL 이 없는 기기에서는 정지 그림(stills) */
  WG.floor3d = {
    html(e) { const L = e.stills || []; return `<img class="f3-s" src="${E(L[L.length - 1] || '')}" alt="" loading="lazy" decoding="async"><canvas class="f3-c"></canvas><div class="f3-o">${(e.rooms || []).map(r => `<div class="f3-p" style="--c:${E(r.c)}"><i>${E(r.no)}</i><b>${E(r.n)}</b><em>${E(r.who)}</em></div>`).join('')}</div><div class="f3-t"><svg viewBox="0 0 48 24" aria-hidden="true"><path d="M10 5 3 12l7 7M38 5l7 7-7 7M4 12h40" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>끌어서 돌려 보기</div>`; },
    init(n, c) { const go = () => { if (n.isConnected) { n._f3 = window.TSFloor3d.make(n, c, [...n.querySelectorAll('.f3-p')]); n._f3.step(n._f3s || 0); } }; if (window.TSFloor3d) return go(); const s = document.createElement('script'); s.src = 'ts/floor3d.js?v=4'; s.onload = go; s.onerror = () => { s.remove(); setTimeout(() => WG.floor3d.init(n, c), 1200); }; document.head.appendChild(s); },
    sync(n, c, step) { n._f3s = Math.max(0, Math.round(step) || 0); if (n._f3) n._f3.step(n._f3s); }
  };
  /* 눌러 보는 판단 표(pickgrid · 2026-12-31 사용자 요청 「네모칸을 누르면 하나하나 설명이 나오게」): 칸을 누르면 그 칸과 같은 줄 · 같은 열 이름이 밝아지고, 정해진 자리에 답 · 까닭 · 예가 나온다.
     cols · rows(머리글, [이름, 작은 글]도 됨) · cells(줄 순서, [답, 까닭, 예, 색]) · hint(누르기 전 안내, 줄바꿈 \n) · exl(예 앞에 붙는 말). 칸을 눌러도 장은 넘어가지 않고, 같은 칸 · Esc 는 닫기 */
  WG.pickgrid = {
    html(e) { const C = e.cols || [], R = e.rows || [], hd = v => Array.isArray(v) ? `<b>${E(v[0])}</b><small>${E(v[1])}</small>` : `<b>${E(v)}</b>`;
      return `<div class="pkg" style="--pkgc:${C.length}"><div class="pkg-t"><i></i>${C.map((c, j) => `<div class="pkg-h pkg-ch" data-c="${j}">${hd(c)}</div>`).join('')}${R.map((r, i) => `<div class="pkg-h pkg-rh" data-r="${i}">${hd(r)}</div>` + C.map((c, j) => { const k = i * C.length + j, x = (e.cells || [])[k] || [], nm = v => Array.isArray(v) ? v[0] : v; return `<button type="button" class="pkg-b" data-k="${k}" data-r="${i}" data-c="${j}" style="--pkgk:${E(x[3] || '#2F5F9E')};--pkgd:${k * .05}s" aria-pressed="false" aria-label="${E(nm(r))}, ${E(nm(c))}: ${E(x[0] || '')}. 까닭 보기">${E(x[0] || '')}</button>`; }).join('')).join('')}</div>${e.note ? `<div class="pkg-n">${E(e.note)}</div>` : ''}<div class="pkg-x" aria-live="polite"><div class="pkg-hint">${E(e.hint || '칸을 누르면 까닭이 나옵니다').replace(/\n/g, '<br>')}</div></div></div>`; },
    pick(n, c, k) { const bs = [...n.querySelectorAll('.pkg-b')], b = bs[k], x = (c.cells || [])[k]; n._pk = b && x ? k : -1; n.classList.toggle('pkg-on', n._pk >= 0); bs.forEach((q, i) => { q.classList.toggle('sel', i === n._pk); q.setAttribute('aria-pressed', i === n._pk); q.classList.toggle('ln', !!b && i !== k && (q.dataset.r === b.dataset.r || q.dataset.c === b.dataset.c)); });
      n.querySelectorAll('.pkg-h').forEach(h => h.classList.toggle('sel', n._pk >= 0 && (h.dataset.r === b.dataset.r || h.dataset.c === b.dataset.c)));
      const o = n.querySelector('.pkg-x'); if (n._pk < 0) { o.innerHTML = n._pgh; return; } b.classList.add('seen'); o.innerHTML = `<div class="pkg-a" style="background:${E(x[3] || '#2F5F9E')}">${E(x[0])}</div><div class="pkg-w"><p>${E(x[1])}</p><span><em>${E(c.exl || '예')}</em>${E(x[2] || '')}</span></div>`; },
    init(n, c) { const P = k => WG.pickgrid.pick(n, c, k); n._pgh = n.querySelector('.pkg-x').innerHTML; n._pk = -1;
      n.addEventListener('click', ev => { const b = ev.target.closest('.pkg-b'); if (!b) { if (ev.target.closest('.pkg-x')) ev.stopPropagation(); return; } ev.stopPropagation(); P(+b.dataset.k === n._pk ? -1 : +b.dataset.k); if (ev.detail) b.blur(); });
      n.addEventListener('keydown', ev => { if (ev.target.closest('.pkg-b') && (ev.key === 'Enter' || ev.key === ' ')) ev.stopPropagation(); });
      addEventListener('keydown', ev => { if (ev.key !== 'Escape' || n._pk < 0 || n.inert || !n.isConnected || !(n.closest('.is-active') || n.closest('.play-read'))) return; ev.preventDefault(); ev.stopImmediatePropagation(); P(-1); }, true); },
    sync(n, c, step) { const on = step >= (+c.step || 0) && !(+c.exit && step >= +c.exit); n.inert = !on && !!n.closest('.ts-live'); if (!on && n._pk >= 0) WG.pickgrid.pick(n, c, -1); },
    read: 1
  };
  /* 누르면 펼쳐지는 칸(pickcard · 2027-01-02 사용자 요청 「행동지표를 하나씩 누를 때마다 세부지표가 나오게」): 이미 그려진 칸 위에 보이지 않는 단추를 얹는다. 누르면 정해진 자리에 목록이 펼쳐지고, 다른 칸을 누르면 바뀐다.
     cells = { b: [x, y, w, h](장 좌표), no, t(이름), tag(배점), hot(★), L: [글 …], p: [x, y, w](목록 자리), up(1 = 아래끝 기준) } · head(목록 머리말). 같은 칸 · 바깥 · Esc · 다음 단계 = 닫기. 장은 넘어가지 않는다 */
  const pcd = (e, x) => `<div class="pcd-h"><span>${x.hot ? '<i>★</i> ' : ''}${E(x.no)}</span><b>${E(x.t)}</b><em>${E(x.tag)}</em></div><small>${E(e.head || '')}</small><ul>${(x.L || []).map((v, i) => `<li style="--k:${i}">${E(v)}</li>`).join('')}</ul>`;
  WG.pickcard = {
    html: e => `<div class="pcd">${(e.cells || []).map((x, k) => { const b = x.b || [0, 0, 0, 0]; return `<button type="button" class="pcd-b${x.hot ? ' hot' : ''}" data-k="${k}" aria-expanded="false" style="left:${+b[0]}px;top:${+b[1]}px;width:${+b[2]}px;height:${+b[3]}px"><span><i>${x.hot ? '★ ' : ''}${E(x.no)}</i> ${E(x.t)} <em>${E(x.tag)}</em></span></button>`; }).join('')}<div class="pcd-p" aria-live="polite" hidden></div></div>`,
    pick(n, c, k) { const x = (c.cells || [])[k], p = n.querySelector('.pcd-p'), bs = [...n.querySelectorAll('.pcd-b')]; n._pk = x ? k : -1; n.classList.toggle('pcd-on', !!x); bs.forEach((b, i) => { b.classList.toggle('sel', i === n._pk); b.setAttribute('aria-expanded', i === n._pk); }); if (!x) { p.hidden = true; return; }
      bs[k].classList.add('seen'); p.className = 'pcd-p' + (x.hot ? ' hot' : ''); p.innerHTML = pcd(c, x); p.hidden = false; if (n.closest('.pkg-rd')) { bs[k].after(p); return; }
      const q = x.p || [0, 0, 900]; p.style.left = q[0] + 'px'; p.style.width = q[2] + 'px'; p.style.top = x.up ? 'auto' : q[1] + 'px'; p.style.bottom = x.up ? `calc(100% - ${q[1]}px)` : 'auto'; },
    init(n, c) { const P = k => WG.pickcard.pick(n, c, k); n._pk = -1;
      n.addEventListener('click', ev => { const b = ev.target.closest('.pcd-b'); if (b) { ev.stopPropagation(); P(+b.dataset.k === n._pk ? -1 : +b.dataset.k); if (ev.detail) b.blur(); } else if (n._pk >= 0) { ev.stopPropagation(); if (!ev.target.closest('.pcd-p')) P(-1); } });
      n.addEventListener('keydown', ev => { if (ev.target.closest('.pcd-b') && (ev.key === 'Enter' || ev.key === ' ')) ev.stopPropagation(); });
      addEventListener('keydown', ev => { if (ev.key !== 'Escape' || n._pk < 0 || n.inert || !n.isConnected || !(n.closest('.is-active') || n.closest('.play-read'))) return; ev.preventDefault(); ev.stopImmediatePropagation(); P(-1); }, true); },
    sync(n, c, step) { const on = step >= (+c.step || 0) && !(+c.exit && step >= +c.exit); n.inert = !on && !!n.closest('.ts-live'); if (n._pk >= 0 && n._ps !== step) WG.pickcard.pick(n, c, -1); n._ps = step; },
    read: 1
  };
  /* 누르면 현장의 그 자리만 밝게(spot · 2027-01-02 사용자 요청 16쪽): 설명 줄(b)을 누르면 s 의 네모들만 남고 나머지가 어두워진다.
     cells = { b: [x, y, w, h], t(이름), s: [[x, y, w, h] …] } · keep = [x, y, w, h](늘 밝게 둘 설명 판). 같은 줄 · 바깥 · Esc · 다음 단계 = 되돌림 */
  let spN = 0;
  WG.spot = {
    html(e) { const id = 'ts-sp' + (++spN), q = e.keep; return `<div class="pcd spt"><svg viewBox="0 0 1920 1080" preserveAspectRatio="none" aria-hidden="true"><defs><filter id="${id}b"><feGaussianBlur stdDeviation="14"/></filter><mask id="${id}"><rect width="1920" height="1080" fill="#fff"/><g class="spt-h" fill="#000" filter="url(#${id}b)"></g>${q ? `<rect x="${+q[0]}" y="${+q[1]}" width="${+q[2]}" height="${+q[3]}" rx="12" fill="#000"/>` : ''}</mask></defs><rect class="spt-d" width="1920" height="1080" fill="#060A16" mask="url(#${id})"/></svg>${(e.cells || []).map((x, k) => { const b = x.b || [0, 0, 0, 0]; return `<button type="button" class="pcd-b" data-k="${k}" aria-pressed="false" style="left:${+b[0]}px;top:${+b[1]}px;width:${+b[2]}px;height:${+b[3]}px"><span>${E(x.t)}</span></button>`; }).join('')}</div>`; },
    pick(n, c, k) { const x = (c.cells || [])[k]; n._pk = x ? k : -1; n.classList.toggle('spt-on', !!x); n.querySelectorAll('.pcd-b').forEach((b, i) => { b.classList.toggle('sel', i === n._pk); b.setAttribute('aria-pressed', i === n._pk); });
      if (x) n.querySelector('.spt-h').innerHTML = (x.s || []).map(r => `<rect x="${+r[0]}" y="${+r[1]}" width="${+r[2]}" height="${+r[3]}" rx="26"/>`).join(''); },
    init(n, c) { const P = k => WG.spot.pick(n, c, k); n._pk = -1;
      n.addEventListener('click', ev => { const b = ev.target.closest('.pcd-b'); if (b) { ev.stopPropagation(); P(+b.dataset.k === n._pk ? -1 : +b.dataset.k); if (ev.detail) b.blur(); } else if (n._pk >= 0) { ev.stopPropagation(); P(-1); } });
      n.addEventListener('keydown', ev => { if (ev.target.closest('.pcd-b') && (ev.key === 'Enter' || ev.key === ' ')) ev.stopPropagation(); });
      addEventListener('keydown', ev => { if (ev.key !== 'Escape' || n._pk < 0 || n.inert || !n.isConnected || !n.closest('.is-active')) return; ev.preventDefault(); ev.stopImmediatePropagation(); P(-1); }, true); },
    sync(n, c, step) { const on = step >= (+c.step || 0) && !(+c.exit && step >= +c.exit); n.inert = !on && !!n.closest('.ts-live'); if (n._pk >= 0 && n._ps !== step) WG.spot.pick(n, c, -1); n._ps = step; }
  };
  /* 전체 지도에서 그 단계 그림 속으로 들어가기(dive · 2027-01-02 사용자 요청 「단계별로 진입할 때마다 그 이미지로 흡수되면서」): 장이 열릴 때 한 번만 지나가고 비켜난다.
     src(지도 그림) · img(들어갈 그림) · r = [x, y, w, h](지도에서 그 그림의 자리) · done = [[x, y, w, h] …](마친 단계 = 어둡게 + 「완료」) · rest = 아직 안 간 단계. 앞으로 넘겨 올 때만 움직이고, 되돌아올 때 · 움직임 줄이기 · 인쇄 · 편집에서는 보이지 않는다 */
  WG.dive = {
    html(e) { const r = (e.r || [0, 0, 1920, 1080]).map(Number), s = Math.max(1920 / r[2], 1080 / r[3]) * 1.01, bx = (q, c, h) => `<i class="${c}" style="left:${+q[0]}px;top:${+q[1]}px;width:${+q[2]}px;height:${+q[3]}px">${h || ''}</i>`;
      return `<div class="dv" aria-hidden="true"><div class="dv-w" style="--dx:${(960 - s * (r[0] + r[2] / 2)).toFixed(1)}px;--dy:${(540 - s * (r[1] + r[3] / 2)).toFixed(1)}px;--ds:${s.toFixed(3)}"><img src="${E(e.src)}" alt="">${(e.rest || []).map(q => bx(q, 'dv-r')).join('')}${(e.done || []).map(q => bx(q, 'dv-d', '<b>완료</b>')).join('')}<img class="dv-i" src="${E(e.img)}" alt="" style="left:${r[0]}px;top:${r[1]}px;width:${r[2]}px;height:${r[3]}px">${bx(r, 'dv-o')}</div></div>`; }
  };
  /* 휴대폰 세로 읽기 보기: 누르는 장치(read)를 손가락 크기로 따로 만들어 준다 */
  function wgRead(e) { const k = WG[e && e.kind]; if (!k || !k.read) return null; const d = document.createElement('div'); d.className = 'pkg-rd'; d.innerHTML = wgHtml(e); const n = d.firstChild; n._init = 1; k.init(n, wgCfg(n)); return d; }
  function wgHtml(e) { const k = WG[e.kind]; const cfg = Object.assign({}, e); delete cfg.html; const h = k ? k.html(e) : '', a = altOf(e); return `<div class="ts-wg wg-${E(e.kind || '')}" data-kind="${E(e.kind || '')}" data-cfg="${E(JSON.stringify(cfg))}"${a ? ` role="${/<(button|input|select|a)\b/.test(h) ? 'group' : 'img'}" aria-label="${E(a)}"` : ''}>${h}</div>`; }   // 설명 글: 누르는 단추가 든 장치는 단추까지 읽히게 group
  function wgWarm(el) { if (!el || el._warm) return; el._warm = 1; el.querySelectorAll('.ts-wg').forEach(n => { const k = WG[n.dataset.kind]; if (k && k.init && !n._init) { n._init = 1; k.init(n, wgCfg(n)); } }); }
  function wgSync(el, step, total) { el.querySelectorAll('.ts-wg').forEach(n => { const k = WG[n.dataset.kind]; if (!k) return; const c = wgCfg(n); if (!n._init && k.init && el.closest && el.closest('.ts-live')) { n._init = 1; k.init(n, c); } if (k.sync) k.sync(n, c, step, true, total); }); }
  function elInner(e) {
    if (e.type === 'widget') return wgHtml(e);
    const wrapSt = e => (e.wrap || e.tnum) ? ` style="${{ balance: 'text-wrap:balance;', word: 'text-wrap:wrap;', char: 'word-break:break-all;text-wrap:wrap;' }[e.wrap] || ''}${e.tnum ? 'font-variant-numeric:tabular-nums;' : ''}"` : '';
    if (e.type === 'text') {
      const st = `font-size:${+e.fs || 32}px;color:${col(e.color || 'fg')};text-align:${E(e.align || 'left')};line-height:${+e.lh || 1.4};font-weight:${+e.weight || 400};${e.font === 'mono' ? 'font-family:var(--mono);' : e.font === 'serif' ? "font-family:'Noto Serif KR','Nanum Myeongjo',serif;" : fontCss(e.font)}${e.ls ? `letter-spacing:${+e.ls}em;` : ''}${e.outline ? `-webkit-text-stroke:3px ${col(e.color || 'accent')};color:transparent;` : ''}justify-content:${{ middle: 'center', bottom: 'flex-end' }[e.valign] || 'flex-start'};${e.fill ? `background:${col(e.fill)};padding:${+e.pad || 0}px;border-radius:${+e.radius || 0}px;` : ''}`;
      return `<div class="tx${METALS[e.metal] ? ' metal metal-' + e.metal : ''}" style="${st}"><div class="tx-in"${wrapSt(e)}>${clean(e.html)}</div></div>`;
    }
    if (e.type === 'image') {
      const m = e.mask || 'none'; const r = m === 'round' ? `border-radius:${e.radius == null ? 24 : +e.radius}px;` : MASK_CSS[m] || '';
      const KB = { 'zoom-in': 1, 'zoom-out': 1, 'pan-left': 1, 'pan-right': 1, rise: 1, fall: 1 };   /* 그림 요소의 살아 있는 움직임: kb(천천히 밀고 당기기) + fx(불빛 · 연기 등, 그림 기준 %) */
      const live = e.src && (KB[e.kb] || (Array.isArray(e.fx) && e.fx.length)) ? `<div class="ts-kb${KB[e.kb] ? ' kb-' + e.kb : ''}" style="--kb-dur:${Math.round(300 / Math.max(.25, Math.min(4, +e.kbSpeed || 1))) / 10}s;--kb-amt:${Math.max(.2, Math.min(2.5, +e.kbAmt || .6))}">${imgInner(e)}${fxHtml(e.fx)}</div>` : '';
      /* 걷는 인물(walk): 한 장짜리 인물 그림을 윗몸 · 왼다리 · 오른다리로 나눠 겹쳐 놓고, 경로를 따라 움직이는 동안(.walking) 다리를 번갈아 든다. 멈추면 원래 그림과 똑같다. */
      /* 걷기 컷(sheet = 걷는 컷 수): 그림 한 장에 [서 있는 컷 1 + 걷는 컷 N]이 가로로 놓여 있다. 움직이는 동안만 걷는 컷을 돌리고, 멈추면 서 있는 컷. */
      const sheetN = e.walk && e.src && !e.vsrc && +e.sheet >= 2 ? Math.min(24, Math.round(+e.sheet)) : 0;
      const wk = sheetN ? `<div class="ts-walk ts-sheet" style="--n:${sheetN};--wk:${Math.max(.15, Math.min(1.2, +e.walkT || .3))}s${e.flip ? ';transform:scaleX(-1)' : ''}"><img src="${E(e.src)}" alt="" draggable="false"></div>` : e.walk && e.src && !e.vsrc ? `<div class="ts-walk" style="--hip:${Math.max(30, Math.min(75, +e.walkHip || 53))}%;--wcx:${Math.max(25, Math.min(75, +e.walkC || 50))}%;--wk:${Math.max(.25, Math.min(1.2, +e.walkT || .5))}s;--wa:${Math.max(.5, Math.min(2.5, +e.walkAmp || 1))}"><i class="w-l">${imgInner(e)}</i><i class="w-r">${imgInner(e)}</i><i class="w-t">${imgInner(e)}</i></div>` : '';
      return `<div class="ts-imgbox${e.fit === 'contain' || e.fit === 'fill' ? ' fit' : ''}"${e.src && altOf(e) ? ` role="img" aria-label="${E(altOf(e))}"` : ''} style="${r}">${wk || live || (e.src ? imgInner(e) : '<span class="ts-ph">그림을 넣으세요</span>')}${e.shine ? '<i class="ts-shine"></i>' : ''}${e.stroke && +e.sw && !/clip-path/.test(r) ? `<i style="position:absolute;inset:0;border:${+e.sw}px solid ${col(e.stroke)};border-radius:inherit;pointer-events:none"></i>` : ''}</div>`;
    }
    if (e.type === 'shape') {
      const sh = SHAPES[e.shape] ? e.shape : 'rect';
      const tx = `<div class="tx sh-tx" style="font-size:${+e.fs || 30}px;color:${col(e.color || 'title')};text-align:${E(e.align || 'center')};font-weight:${+e.weight || 600};line-height:${+e.lh || 1.35}"><div class="tx-in"${wrapSt(e)}>${clean(e.html)}</div></div>`;
      if (sh === 'block') {   /* 입체 블록(2026-12-24): 앞면 + 윗면(밝게) + 옆면(어둡게). depth = 두께(px). 막대 · 계단 · 받침에 쓴다 */
        const W = Math.max(8, +e.w || 100), H = Math.max(8, +e.h || 100), d = Math.max(2, Math.min(+e.depth || 16, W / 2, H / 2)), f = col(e.fill || 'accent');
        return `<svg class="ts-shp ts-blk" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none"${e.op != null ? ` opacity="${+e.op}"` : ''}><polygon points="0,${d} ${d},0 ${W},0 ${W - d},${d}" fill="${f}"/><polygon points="0,${d} ${d},0 ${W},0 ${W - d},${d}" fill="#fff" opacity=".26"/><polygon points="${W - d},${d} ${W},0 ${W},${H - d} ${W - d},${H}" fill="${f}"/><polygon points="${W - d},${d} ${W},0 ${W},${H - d} ${W - d},${H}" fill="#000" opacity=".34"/><rect x="0" y="${d}" width="${W - d}" height="${H - d}" fill="${f}"/></svg><div class="tx sh-tx" style="inset:${d}px ${d}px 0 0;font-size:${+e.fs || 30}px;color:${col(e.color || 'title')};text-align:${E(e.align || 'center')};font-weight:${+e.weight || 600};line-height:${+e.lh || 1.35}"><div class="tx-in"${wrapSt(e)}>${clean(e.html)}</div></div>`;
      }
      if (PEN[sh]) return penSvg(e, sh) + tx;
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
  /* 손글씨 표시(penO · penX · penV · penArrow — 2026-12-31 사용자 결정 「두 효과 넣기」): 손으로 그은 듯 살짝 흔들리는 선. 나타날 때 한 획씩 그어진다.
     색 = stroke(없으면 fill, 없으면 강조색), 굵기 sw(기본 8). 화살표는 왼쪽 → 오른쪽으로 그리므로 방향은 rot 로 돌린다. 흔들림은 요소 id 로 정해져 다시 그려도 같다. */
  const PEN = { penO: 1, penX: 1, penV: 1, penArrow: 1 };
  const penSvg = (e, sh) => {
    const W = Math.max(12, +e.w || 100), H = Math.max(12, +e.h || 100), sw = Math.max(2, +e.sw || 8), m = sw / 2 + 2, w = W - m * 2, h = H - m * 2;
    let sd = 7; String(e.id || '').split('').forEach(ch => { sd = (sd * 31 + ch.charCodeAt(0)) % 2147483647; }); const rnd = () => { sd = (sd * 48271) % 2147483647; return sd / 2147483647 - .5; };
    const f = v => Math.round(v * 10) / 10, X = u => f(m + u * w), Y = v => f(m + v * h), j = k => rnd() * k; let ps = [];
    if (sh === 'penO') { const N = 30, a0 = -1.9 + j(.3), T = Math.PI * 2 * 1.09; const pt = []; for (let i = 0; i <= N; i++) { const t = i / N, a = a0 + T * t, r = .47 + (t - .5) * .05 + j(.014); pt.push([X(.5 + Math.cos(a) * r), Y(.5 + Math.sin(a) * r)]); }
      let d = `M${pt[0][0]} ${pt[0][1]}`; for (let i = 1; i < pt.length - 1; i++) d += `Q${pt[i][0]} ${pt[i][1]} ${f((pt[i][0] + pt[i + 1][0]) / 2)} ${f((pt[i][1] + pt[i + 1][1]) / 2)}`; ps = [d + `L${pt[N][0]} ${pt[N][1]}`]; }
    else if (sh === 'penX') ps = [`M${X(.06 + j(.04))} ${Y(.07 + j(.04))}Q${X(.55 + j(.06))} ${Y(.44 + j(.06))} ${X(.94 + j(.04))} ${Y(.93 + j(.04))}`, `M${X(.93 + j(.04))} ${Y(.06 + j(.04))}Q${X(.45 + j(.06))} ${Y(.56 + j(.06))} ${X(.07 + j(.04))} ${Y(.94 + j(.04))}`];
    else if (sh === 'penV') ps = [`M${X(.05 + j(.03))} ${Y(.55 + j(.04))}Q${X(.2 + j(.03))} ${Y(.66 + j(.04))} ${X(.36 + j(.03))} ${Y(.93)}Q${X(.56 + j(.04))} ${Y(.42 + j(.05))} ${X(.95 + j(.03))} ${Y(.07 + j(.04))}`];
    else { const x1 = X(.03), y1 = Y(.62 + j(.08)), cx = X(.48 + j(.08)), cy = Y(.22 + j(.1)), x2 = X(.95), y2 = Y(.5 + j(.06)), ang = Math.atan2(y2 - cy, x2 - cx), L = Math.max(sw * 2.6, Math.min(W * .24, H * .62, 90)), tip = t => `${f(x2 - L * Math.cos(ang + t))} ${f(y2 - L * Math.sin(ang + t))}`;
      ps = [`M${x1} ${y1}Q${cx} ${cy} ${x2} ${y2}`, `M${tip(.5 + j(.08))}L${x2} ${y2}L${tip(-.5 + j(.08))}`]; }
    return `<svg class="ts-shp ts-pen" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}"${e.op != null ? ` opacity="${+e.op}"` : ''}>${ps.map((d, k) => `<path d="${d}" pathLength="1" style="--k:${k}" fill="none" stroke="${col(e.stroke || e.fill || 'accent')}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>`;
  };
  const traceSvg = e => {   /* 빛나는 선: 테두리를 한 번 쭉 긋고(t1), 빛 머리(t2)가 계속 돈다 — 상자 크기 그대로(1920 기준 px) */
    const w = Math.max(2, +e.w || 0), h = Math.max(2, +e.h || 0);
    const r = Math.min(w / 2, h / 2, Math.max(0, +(e.idleR != null ? e.idleR : e.type === 'shape' ? (e.shape === 'ellipse' ? 9999 : e.shape === 'rect' ? 0 : (e.radius == null ? 22 : e.radius)) : e.radius || 0)));
    const a = 1, b = 1, W = w - 1, H = h - 1, q = Math.max(0, Math.min(r, (W - a) / 2, (H - b) / 2));   /* 둥근 사각형 경로(path — 사파리도 pathLength 를 따름), 왼쪽 위에서 시계 방향 */
    const d = `M${a + q} ${b}H${W - q}${q ? `A${q} ${q} 0 0 1 ${W} ${b + q}` : ''}V${H - q}${q ? `A${q} ${q} 0 0 1 ${W - q} ${H}` : ''}H${a + q}${q ? `A${q} ${q} 0 0 1 ${a} ${H - q}` : ''}V${b + q}${q ? `A${q} ${q} 0 0 1 ${a + q} ${b}` : ''}Z`;
    return `<svg class="ts-trace" viewBox="0 0 ${w} ${h}" aria-hidden="true"><path class="t1" d="${d}" pathLength="100"/><path class="t3" d="${d}" pathLength="100"/><path class="t2" d="${d}" pathLength="100"/></svg>`;
  };
  /* pull(2026-12-25): 요소가 e.pull = [dx, dy, 배율] 만큼 옮겨지고 줄어든 모습(전경)에서 시작해 제자리로 당겨 들어온다 */
  const elStyle = e => `${e.anim === 'slice' ? `--slw:${Math.max(4, (+e.w || 0) / Math.max(2, Math.min(24, Math.round(+e.sliceN) || 8)))}px;--slh:${Math.max(0, +e.h || 0) + 2}px;` : ''}${+e.par ? `--par:${Math.max(-3, Math.min(3, +e.par))};` : ''}${e.anim === 'pull' && Array.isArray(e.pull) ? `--pfx:${+e.pull[0] || 0}px;--pfy:${+e.pull[1] || 0}px;--pfs:${+e.pull[2] || 1};transform-origin:0 0;` : ''}${e.alpha != null && +e.alpha < 1 ? `--op:${+e.alpha};` : ''}left:${+e.x || 0}px;top:${+e.y || 0}px;width:${Math.max(0, +e.w || 0)}px;height:${Math.max(0, +e.h || 0)}px;${e.rot ? `rotate:${+e.rot}deg;` : ''}${Array.isArray(e.ao) ? `transform-origin:${(+e.ao[0] || 0) - (+e.x || 0)}px ${(+e.ao[1] || 0) - (+e.y || 0)}px;` : ''}${e.shadow ? 'filter:drop-shadow(0 18px 34px rgba(0,0,0,.45));' : ''}`;
  function elHtml(e, c, opts) {
    if (e.hide && !(opts && opts.edit)) return '';
    // 한 번만 트는 도입 영상은 발표 이외의 화면과 동작 줄이기에서 원본 사진을 쓴다.
    if (e.type === 'image' && e.vsrc && e.loop === false && !opts?.motion) e = { ...e, vsrc: '' };
    const step = Math.max(0, Math.round(+e.step || 0)); const an = ANIMS[e.anim] ? e.anim : 'rise';
    const at = `${step ? ` data-step="${step}"` : ''} data-anim="${an}"${EASES[e.ease] ? ` data-ease="${e.ease}"` : ''}${EMPHS[e.emph] ? ` data-emph="${e.emph}"${EASES[e.emphEase] ? ` data-emph-ease="${e.emphEase}"` : ''}${+e.emphAt > step ? ` data-emph-at="${Math.round(+e.emphAt)}"` : ''}` : ''}${+e.exit > step ? ` data-exit="${Math.round(+e.exit)}" data-exit-anim="${EXITS[e.exitAnim] ? e.exitAnim : 'fade'}"${e.exitAnim === 'under' && +e.exitHold ? ` data-hold="${+e.exitHold}"` : ''}${EASES[e.exitEase] ? ` data-exit-ease="${e.exitEase}"` : ''}` : ''}`;
    const IDLES = { breathe: 1, shine: 1, ripple: 1, glow: 1, travel: 1, float: 1, trace: 1, tilt: 1 };   /* tilt(2026-12-14): 카드 · 기기 사진이 천천히 입체로 기울어졌다 돌아옴, idleA = 기울기 세기 */   /* trace(2026-12-14): 글 상자 테두리에 빛나는 선이 쭉 그어진 뒤, 빛 머리가 테두리를 따라 돎 */   /* float(2026-12-14: 이모티콘 · 작은 그림이 둥둥 떠서 살짝 기울어짐, idleA = 높이) */   /* travel(가는 선 · 화살 위로 빛 점이 흐름, idleRev 면 반대 방향) */   /* 등장한 뒤에도 계속 움직임(idle): shine(빛 띠가 지나감) · ripple(테두리 물결) · glow(은은한 빛 숨쉬기) — 색 idleC(r,g,b), 반지름 idleR, 시작 idleAt(초), 주기 idleP(초) */
    const idle = (e.count === 'odo' ? ' data-cnt="odo"' : '') + (+e.par ? ` data-par="${e.parY ? 'y' : 'x'}"` : '') + (IDLES[e.idle] ? ` data-idle="${e.idle}"` : '') + (e.type === 'image' && e.walk ? ` data-walk="${e.walk === 'always' ? 'always' : '1'}"` : '') + (e.vanish ? ' data-vanish="1"' : '') + (e.type === 'image' && e.gait ? ' data-gait="1"' : '') + (e.type === 'image' && e.car ? ' data-car="1"' : '') + (e.type === 'image' && Array.isArray(e.wheels) ? ` data-wheels="${E(e.wheels.map(w => w.map(v => +v || 0).join(',')).join(' '))}"` : '') + (e.type === 'image' && e.vsrc && Array.isArray(e.orbit) && e.orbit.length > 2 ? ` data-orbit="${E(e.orbit.map(x => +x || 0).join(','))}"${e.orbitPack ? ` data-opack="${E(e.orbitPack)}"` : ''}${e.orbitFine ? ` data-ofine="${E(e.orbitFine)}"` : ''}${e.orbitSmoke ? ` data-osmoke="${E(typeof e.orbitSmoke === 'string' ? e.orbitSmoke : '1')}"` : ''}${/^ts\/orbit-[\w-]+\.js(\?v=\d+)?$/.test(e.orbitFx || '') ? ` data-osfx="${e.orbitFx}"` : ''}` : '') /* orbit(2026-12-26): 끌어서 돌려 보는 한 바퀴 영상 — 같은 각도 간격마다의 영상 시각(초) */ + (an === 'path' && e.path ? ` data-path="${E(String(e.path))}"${e.pathRot ? ' data-prot="1"' : ''}${e.tidy ? ` data-tidy="${E(String(e.tidy))}"` : ''}${e.pathNear ? ` data-pnear="${E(String(e.pathNear))}"` : ''}` : '') + (SFX[e.sfx] ? ` data-sfx="${e.sfx}"${e.sfxAt === 'emph' ? ' data-sfx-at="emph"' : ''}${+e.sfxVol > 0 ? ` data-sfx-vol="${Math.min(1, +e.sfxVol)}"` : ''}${+e.sfxDur > 0 ? ` data-sfx-dur="${Math.min(12, +e.sfxDur)}"${e.sfxDir === 'out' ? ' data-sfx-dir="out"' : ''}` : ''}` : '');
    const idleSt = idle ? `--ir:${Math.max(0, +(e.idleR != null ? e.idleR : e.type === 'shape' ? (e.shape === 'ellipse' ? 9999 : e.shape === 'rect' ? 0 : (e.radius == null ? 22 : e.radius)) : e.radius || 0))}px;--ic:${/^\d{1,3},\s*\d{1,3},\s*\d{1,3}$/.test(e.idleC || '') ? e.idleC : '255,255,255'};--idd:${Math.max(0, +e.idleAt || 0)}s;--idp:${Math.max(1, +e.idleP || 8)}s;--ia:${Math.max(.05, Math.min(1, +e.idleA || .5))};${e.idleRev ? '--idr:reverse;' : ''}` : '';
    return `<div class="ts-el ts-el-${E(e.type)}${step ? '' : ' in'}${e.hide ? ' is-hidden' : ''}${e.lock ? ' is-locked' : ''}${e.link ? ' has-link' : ''}" data-el="${E(e.id)}"${e.link ? ` data-link="${E(e.link)}"` : ''}${at}${idle} style="${elStyle(e)}${idleSt}--dur:${+e.dur > 0 ? +e.dur : .8}s;--delay:${+e.delay > 0 ? +e.delay : 0}s;--i:${c.i++}${(CHGAP[an] || an === 'scramble') && CHSPD[e.chSpd] ? `;--cs:${CHSPD[e.chSpd][1]}` : ''}">${elInner(e)}${e.idle === 'trace' ? traceSvg(e) : ''}${an === 'pin' ? `<i class="ts-pinrip" style="--pc:${col(e.pinC || e.color || 'accent')}"></i><i class="ts-pinrip r2" style="--pc:${col(e.pinC || e.color || 'accent')}"></i>` : ''}</div>`
      + (an === 'path' && e.path && e.pathTrail && !(opts && opts.edit) ? `<div class="ts-ptrail${step ? '' : ' in'}"${step ? ` data-step="${step}"` : ''} style="--dur:${+e.dur > 0 ? +e.dur : .8}s;--delay:${+e.delay > 0 ? +e.delay : 0}s"><svg viewBox="0 0 1920 1080" aria-hidden="true"><path d="${E(String(e.path))}" pathLength="1" stroke="${col(e.pathTrail === true ? 'accent' : e.pathTrail)}"/></svg></div>` : '');
  }

  /* 교안이 쓰는 웹 글꼴(deck.fonts: Google Fonts 이름)을 한 번만 불러온다 — 옮겨 온 교안의 명조 제목 등. 인터넷이 없으면 기기 글꼴로 보인다 */
  const fontSeen = new Set();
  function webFonts(deck) { (Array.isArray(deck && deck.fonts) ? deck.fonts : []).forEach(webFont); }
  function webFont(f) { { f = String(f); if (fontSeen.has(f) || !/^[A-Za-z0-9 ]{2,40}$/.test(f) || typeof document === 'undefined') return; fontSeen.add(f);
    const l = document.createElement('link'); l.rel = 'stylesheet'; if (f === 'KaTeX') { l.href = 'ts/vendor/katex/katex.min.css'; /* 수식 글꼴은 앱에 넣어 둠 (KaTeX, MIT) */ l.dataset.tsFont = f; document.head.appendChild(l); return; } if (f === 'Noto Serif KR') { const k = document.createElement('link'); k.rel = 'stylesheet'; k.href = 'ts/fonts-serif.css'; k.dataset.tsFont = f + ' (앱)'; document.head.appendChild(k); } /* 굵은 명조는 앱에 들어 있다. 다른 굵기는 아래 Google Fonts 에서 */ const w = FONT_W[f]; l.href = 'https://fonts.googleapis.com/css2?family=' + f.replace(/ /g, '+') + (w ? ':wght@' + w : '') + '&display=swap'; l.dataset.tsFont = f; document.head.appendChild(l); } }
  /* 글상자의 글꼴(2026-12-24): font 에 Google Fonts 이름을 적으면 그 글꼴을 불러와 쓴다. 굵기가 하나뿐인 글꼴은 가짜 굵게를 만들지 않는다. 인터넷이 없으면 기본 글꼴로 보인다 */
  function fontCss(f) { f = String(f || ''); if (!f || f === 'body' || !/^[A-Za-z0-9 ]{2,40}$/.test(f)) return ''; webFont(f); return "font-family:'" + f + "',var(--font);font-synthesis:none;"; }
  const FONTS = { 'Noto Sans KR': '고딕 · Noto Sans KR', 'IBM Plex Sans KR': '고딕 · IBM Plex Sans KR', 'Gothic A1': '고딕 · Gothic A1', 'Nanum Gothic': '고딕 · 나눔고딕', 'Gowun Dodum': '부드러운 고딕 · 고운돋움', 'Sunflower': '부드러운 고딕 · Sunflower', 'Black Han Sans': '굵은 제목 · 검은고딕', 'Do Hyeon': '굵은 제목 · 도현', 'Gasoek One': '굵은 제목 · 가석', 'Gugi': '굵은 제목 · 구기', 'Jua': '둥근 제목 · 주아', 'Bagel Fat One': '둥근 제목 · 베이글', 'Nanum Pen Script': '손글씨 · 나눔손글씨 펜', 'Gaegu': '손글씨 · 개구', 'Hi Melody': '손글씨 · 하이멜로디', 'Gamja Flower': '손글씨 · 감자꽃', 'Noto Serif KR': '바탕 · Noto Serif KR', 'Gowun Batang': '바탕 · 고운바탕', 'Hahmlet': '바탕 · 함렛', 'Nanum Myeongjo': '바탕 · 나눔명조', 'Bebas Neue': '숫자 · 영문 · Bebas Neue', 'Barlow Condensed': '숫자 · 영문 · Barlow Condensed', 'Oswald': '숫자 · 영문 · Oswald' };
  const FONT_W = { 'Noto Serif KR': '400;700;900', 'Noto Sans KR': '300;400;500;700;900', 'Nanum Gothic': '400;700;800', 'Nanum Myeongjo': '400;700;800', 'IBM Plex Sans KR': '300;400;600;700', 'Gothic A1': '300;400;600;800', 'Gowun Batang': '400;700', 'Hahmlet': '300;400;600;800', 'Sunflower': '300;500;700', 'Dongle': '300;400;700', 'Gaegu': '300;400;700', 'Nanum Gothic Coding': '400;700', 'Barlow Condensed': '500;600;700', 'Oswald': '400;600;700', 'Inter': '400;600;800' };
  /* 글자마다 차례로(chars): 낱말은 붙여 두고(줄이 낱말 중간에서 안 끊기게) 글자마다 --ci 순서를 준다. 편집 화면에서는 나누지 않는다(저장되는 글에 섞이지 않게) */
  function splitChars(root) { let k = 0; const walk = nd => { [...nd.childNodes].forEach(c => { if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(w => { if (!w) return; if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(w)); return; } const wd = document.createElement('span'); wd.className = 'wd'; [...w].forEach(ch => { const x = document.createElement('span'); x.className = 'ch'; x.style.setProperty('--ci', k++); x.textContent = ch; wd.appendChild(x); }); f.appendChild(wd); }); c.replaceWith(f); } else if (c.nodeType === 1 && !c.hasAttribute('data-count')) walk(c); }); }; walk(root); }
  function slideEl(deck, s, i, total, opts) {
    const lay = R[s.layout] ? s.layout : 'bullets'; const L = LAYOUTS[lay];
    webFonts(deck);
    const el = document.createElement('section');
    const hasImg = !!((s.bg && s.bg.src) || (deck.bg && deck.bg.src && !(s.bg && s.bg.off)));
    el.className = `ts-slide L-${lay} T-${themeOf(deck)}${themeOf(deck) !== 'paper' && isLight(deck) ? ' T-paper' : ''}${(s.finish != null ? s.finish : deck && deck.finish) ? (String(s.finish != null ? s.finish : deck.finish) === 'mix' ? ' F-lux F-mix' : ' F-' + String(s.finish != null ? s.finish : deck.finish).replace(/[^a-z]/g, '')) : ''}${s.bare ? ' is-bare' : ''}${hasImg ? ' has-img' : ''}${lay === 'split' && s.side === 'left' ? ' side-left' : ''}`;
    el.dataset.id = s.id || ''; el.dataset.index = i; el.dataset.tr = trOf(deck, s); if (+s.parAmt > 0) el.style.setProperty('--pamt', Math.min(600, +s.parAmt) + 'px'); if (+s.parDur > 0) el.style.setProperty('--pdur', Math.min(60, +s.parDur) + 's'); if (ANIMS[s.itemAnim]) el.dataset.ia = s.itemAnim; if (EASES[s.itemEase]) el.dataset.ie = s.itemEase; // 장 유형 항목(클릭마다 나오는 것)의 등장 효과
    if (deck.accent) el.style.setProperty('--accent', deck.accent);
    const stg = s.stagger != null ? s.stagger : deck.stagger; if (stg != null && isFinite(+stg)) el.style.setProperty('--stg', Math.max(0, Math.min(400, +stg)) + 'ms'); // 장이 열릴 때 요소 순서마다 늦추는 시간(장의 stagger 가 교안 것보다 우선)
    const c = { i: 0 };
    const bodyH = R[lay](s, c, deck, L), parts = (Array.isArray(s.els) ? s.els : []).map(e => [!!e.under, elHtml(e, c, opts)]);   // 만드는 순서는 전과 같게(c 번호)
    const under = parts.filter(x => x[0]).map(x => x[1]).join('');   /* under(2026-12-31): 장 유형의 글(제목 등) 밑에 까는 요소 — 장 표지 위 영상처럼 글을 가리면 안 되는 것 */
    el.innerHTML = bgHtml(s, L, deck) + (under ? `<div class="ts-els ts-els-under">${under}</div>` : '') + `<div class="ts-body">${bodyH}</div>`
      + `<div class="ts-els">${parts.filter(x => !x[0]).map(x => x[1]).join('')}</div>`
      + (s.source ? `<div class="ts-source"${A('source')}>${F(s.source)}</div>` : '')
      + `<footer class="ts-foot"><span class="ts-mark">${MARK}</span><span class="ts-foot-t">${E(deck.footer || deck.title || '')}</span><span class="ts-foot-n">${pad(i + 1)}<b>/</b>${pad(total)}</span></footer><div class="ts-prog" style="width:${(i + 1) / total * 100}%"></div>`;
    el.querySelectorAll('[data-pg]').forEach(n => { n.textContent = n.dataset.pg === 'n' ? i + 1 : total; });
    if (!(opts && opts.edit)) el.querySelectorAll('.ts-el:is([data-anim="chars"], [data-anim="flap"], [data-anim="type"], [data-anim="scramble"]) .tx-in').forEach(splitChars);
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
  /* 목록 카드에 보일 4장: 표지 + 교안 전체에서 고르게 3장(숨긴 장 제외) */
  const pick4 = d => { const v = d.slides.map((s, i) => [s, i]).filter(x => !x[0].hidden), L = v.length ? v : d.slides.map((s, i) => [s, i]), n = L.length; if (n <= 4) return L; return [0, Math.round(n * .25), Math.round(n * .5), Math.round(n * .75)].map(i => L[Math.min(n - 1, i)]); };
  /* 안의 그림 · 배경 그림이 모두 준비될 때까지 기다린다(길어도 ms) — 글이 먼저 뜨고 그림이 뒤늦게 튀어나오지 않게 */
  function settled(host, ms) {
    const us = new Set(); host.querySelectorAll('img').forEach(i => { i.loading = 'eager'; if (i.src) us.add(i.src); }); host.querySelectorAll('video[poster]').forEach(v => us.add(v.poster));
    host.querySelectorAll('[style*="url("]').forEach(x => { for (const m of (x.style.backgroundImage || '').matchAll(/url\(["']?([^"')]+)["']?\)/g)) us.add(m[1]); });
    const all = [...us].map(u => { const i = new Image(); i.src = u; return i.decode ? i.decode().catch(() => { }) : new Promise(r => { i.onload = i.onerror = r; }); }); if (document.fonts && document.fonts.ready) all.push(document.fonts.ready);
    return Promise.race([Promise.all(all), new Promise(r => setTimeout(r, ms || 4000))]);
  }
  /* 글자 해독(scramble): 글자마다 무작위 글자(한글은 한글, 숫자는 숫자)로 돌다가 앞에서부터 차례로 제 글자로 멈춘다. 글자 폭은 제 글자 폭으로 묶어 줄이 흔들리지 않게 */
  const HANG = () => String.fromCharCode(0xAC00 + Math.floor(Math.random() * 11172)), PICK = s => s[Math.floor(Math.random() * s.length)];
  function scramble(host) {
    const chs = [...host.querySelectorAll('.ch')]; if (!chs.length) return; const run = (host._sc = (host._sc || 0) + 1);
    chs.forEach(c => { if (c.dataset.f == null) c.dataset.f = c.textContent; c.textContent = c.dataset.f; c.classList.remove('sc'); c.style.width = ''; });
    if (host.classList.contains('quick') || host.closest('.no-motion')) return;
    chs.forEach(c => { c.style.width = c.getBoundingClientRect().width / (host.closest('.ts-slide').getBoundingClientRect().width / 1920 || 1) + 'px'; });
    const wait = (parseFloat(host.style.getPropertyValue('--delay')) || 0) * 1000 + (host.classList.contains('in') ? 260 : 60);
    const D = Math.max(500, (parseFloat(host.style.getPropertyValue('--dur')) || .8) * 1400) * (parseFloat(host.style.getPropertyValue('--cs')) || 1), n = chs.length; let t0 = 0, last = 0;
    const glyph = f => /[가-힣]/.test(f) ? HANG() : /\d/.test(f) ? PICK('0123456789') : /[A-Za-z]/.test(f) ? PICK('ABCDEFGHJKLMNPQRSTUVWXYZ') : f;
    const tick = t => { if (host._sc !== run) return; if (!t0) t0 = t; const el = t - t0; const swap = t - last > 55; if (swap) last = t;
      chs.forEach((c, i) => { const at = D * (.25 + .75 * i / Math.max(1, n - 1)); if (el >= at) { if (c.classList.contains('sc')) { c.textContent = c.dataset.f; c.classList.remove('sc'); } } else if (swap) { const g = glyph(c.dataset.f); if (g !== c.dataset.f) { c.textContent = g; c.classList.add('sc'); } } });
      if (el < D + 40) requestAnimationFrame(tick); else chs.forEach(c => { c.textContent = c.dataset.f; c.classList.remove('sc'); c.style.width = ''; }); };
    chs.forEach(c => { if (/[가-힣\dA-Za-z]/.test(c.dataset.f)) { c.textContent = glyph(c.dataset.f); c.classList.add('sc'); } });
    setTimeout(() => requestAnimationFrame(tick), wait);
  }
  /* 경로 따라 움직이기(path): 요소 가운데가 장 기준 좌표의 SVG 경로를 따라가고 끝점에 머문다. 빠르게 지나간 단계 · 움직임 끈 화면은 바로 끝점 */
  let PSVG = null;
  /* 흩어졌다가 제자리로(tidy · 2026-12-27): "x0 y0 각0 x1 y1 각1 떠다니는초 맞춰지는초 [out]" — 제자리에서 벗어난 거리(px)와 기울기. 떠다니다가 제자리에 맞춰 들어간다. out = 들어가면서 사라진다 */
  /* 장이 열리는 순간(2027-01-02 사용자 요청 「처음부터 퍼진 상태에서 정렬」): 제자리에 놓인 모습이 잠깐 비치지 않게 처음부터 흩어진 자리에 둔다. 지연이 있는 것은 제 차례까지 숨긴다 */
  function tidyPrime(x) {
    if (!x.animate || x.dataset.step || x.classList.contains('quick')) return; const [x0, y0, r0] = x.dataset.tidy.split(' ').map(Number), late = (parseFloat(x.style.getPropertyValue('--delay')) || 0) > 0, k = { transform: `translate(${x0}px, ${y0}px) rotate(${r0}deg)`, opacity: late ? 0 : 1 };
    if (x._pa) x._pa.cancel(); x._pa = x.animate([k, k], { duration: 1, fill: 'both' }); x._tp = !late;
  }
  function tidyRun(x) {
    const seen = x._tp; x._tp = 0;
    const v = x.dataset.tidy.split(' '), [x0, y0, r0, x1, y1, r1, hold, fly] = v.map(Number), out = v[8] === 'out', T = hold + fly, kf = [], fast = x.classList.contains('quick') || x.closest('.no-motion');
    const f = (t, X, Y, r, s, o) => kf.push({ offset: Math.min(1, t / T), transform: `translate(${X.toFixed(1)}px, ${Y.toFixed(1)}px) rotate(${r.toFixed(2)}deg) scale(${s.toFixed(3)})`, opacity: o });
    for (let i = 0; i <= 20 && hold > 0; i++) { const u = i / 20, e = u * u * (3 - 2 * u), w = Math.sin(u * 6.28) * (1 - u) * 14; f(u * hold, x0 + (x1 - x0) * e + (x0 || x1 ? w : 0), y0 + (y1 - y0) * e - (y0 || y1 ? w : 0), r0 + (r1 - r0) * e, seen ? 1 : .9 + .1 * Math.min(1, u * 5), seen ? 1 : Math.min(1, u * 6)); }
    for (let i = 1; i <= 24; i++) { const u = i / 24, k = u - 1, e = 1 + 1.9 * k * k * k + .9 * k * k; f(hold + u * fly, x1 * (1 - e), y1 * (1 - e), r1 * (1 - e), 1, out ? 1 - u : 1); }
    x._pa = x.animate(fast ? [kf[kf.length - 1], kf[kf.length - 1]].map(q => ({ ...q, offset: null })) : kf, { duration: fast ? 1 : T * 1000, delay: fast ? 0 : (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000, fill: 'both' });
  }
  function pathRun(x) {
    const d = x.dataset.path; if (!d) return; if (x._pa) { x._pa.cancel(); x._pa = null; }
    if (x.dataset.tidy && x.animate) return tidyRun(x);
    if (!PSVG) { PSVG = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); PSVG.setAttribute('style', 'position:fixed;left:-9999px;top:0;width:10px;height:10px'); PSVG.appendChild(document.createElementNS('http://www.w3.org/2000/svg', 'path')); document.body.appendChild(PSVG); }
    const p = PSVG.firstChild; p.setAttribute('d', d); let L = 0; try { L = p.getTotalLength(); } catch (e) { } if (!L || !x.animate) return;
    const cx = x.offsetLeft + x.offsetWidth / 2, cy = x.offsetTop + x.offsetHeight / 2, rot = !!x.dataset.prot, n = Math.max(72, Math.min(240, Math.round(L / 5))); const kf = [];
    /* pathNear = "먼 쪽 배율,먼 쪽 y,가까운 쪽 y"(장 좌표): 경로의 높이에 따라 크기를 바꾸고, 가까운 절반에서는 다른 요소 위로 올린다 — 건물을 한 바퀴 도는 드론처럼 */
    const pn = (x.dataset.pnear || '').split(',').map(Number), near = pn.length >= 3 && pn[0] > 0 && pn[2] !== pn[1];
    for (let i = 0; i <= n; i++) { const a = p.getPointAtLength(L * i / n), b = p.getPointAtLength(Math.min(L, L * i / n + 1)), c = p.getPointAtLength(Math.max(0, L * i / n - 1));
      kf.push({ transform: `translate(${a.x - cx}px, ${a.y - cy}px)${rot ? ` rotate(${Math.atan2(b.y - c.y, b.x - c.x) * 180 / Math.PI}deg)` : ''}` });
      if (near) { const t = Math.max(0, Math.min(1, (a.y - pn[1]) / (pn[2] - pn[1]))); kf[i].transform += ` scale(${(pn[0] + (1 - pn[0]) * t).toFixed(3)})`; if (pn.length < 4) kf[i].zIndex = t >= .5 ? 6 : 0; } /* 넷째 값이 있으면 앞뒤 차례는 그대로 둔다(가리는 그림 뒤로 지나가게) */ }
    const fast = x.classList.contains('quick') || x.closest('.no-motion');
    x._pa = x.animate(fast ? [kf[n], kf[n]] : kf, { duration: fast ? 1 : Math.max(.3, parseFloat(x.style.getPropertyValue('--dur')) || .8) * 1000, delay: fast ? 0 : (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000, easing: EASE_CSS[x.dataset.ease] || 'cubic-bezier(.45, .05, .25, 1)', fill: 'both' });
    ride(x, p, L, fast);
    if (x.dataset.walk) { clearTimeout(x._wt); x.classList.remove('walking', 'vanished'); if (fast) { if (x.dataset.vanish) x.classList.add('vanished'); } else { const pa = x._pa; x._wt = setTimeout(() => { if (x._pa === pa) x.classList.add('walking'); }, (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000); const stop = () => { if (x._pa === pa || !x._pa) x.classList.remove('walking'); }; pa.onfinish = () => { stop(); if (x._pa === pa && x.dataset.vanish) x.classList.add('vanished'); }; pa.oncancel = stop; } }
  }
  /* 미니어처 움직임(2026-12-26): gait = 발놀림을 실제로 나아간 거리에 묶는다 — 느려지면 발도 느려지고, 멈추면 선 자세로 끝난다. 길이 되꺾이면(계단참) 몸을 돌린다.
     car = 달리는 동안 잔진동, 멈출 때 차체가 앞으로 쏠렸다 돌아온다(바퀴 자리는 그대로) */
  /* wheels = [[가로 비율, 세로 비율, 반지름(폭의 비율)], …] (2026-12-28 사용자 요청 「진짜 운행하듯이」): 바퀴만 같은 그림에서 둥글게 떼어, 나아간 거리만큼 굴린다. 멈추면 처음 그림과 똑같이 선다 */
  function roll(x, p, L, tm) {
    const b = x.firstElementChild, im = b && (b.matches('img') ? b : b.querySelector('img')); if (!im || !x.dataset.wheels) return; const W = x.offsetWidth, H = x.offsetHeight, dx = p.getPointAtLength(L).x - p.getPointAtLength(0).x;
    if (!x._wh) { const box = im.parentNode; if (box !== x && getComputedStyle(box).position === 'static') box.style.position = 'relative'; x._wh = x.dataset.wheels.split(' ').map(s => { const [u, v, r] = s.split(',').map(Number), d = document.createElement('i'), R = r * W; d.style.cssText = `position:absolute;left:${u * W - R}px;top:${v * H - R}px;width:${2 * R}px;height:${2 * R}px;border-radius:50%;pointer-events:none;background:url("${im.currentSrc || im.src}") ${R - u * W}px ${R - v * H}px / ${W}px ${H}px no-repeat`; d._r = R; box.appendChild(d); return d; }); }
    x._wh.forEach(d => x._ra.push(d.animate([{ transform: `rotate(${(-dx / (d._r * 1.12)).toFixed(3)}rad)` }, { transform: 'rotate(0rad)' }], tm)));
  }
  function ride(x, p, L, fast) {
    (x._ra || []).forEach(a => a.cancel()); x._ra = []; if (fast || !(x.dataset.gait || x.dataset.car)) return;
    const st = k => parseFloat(x.style.getPropertyValue(k)) || 0, dur = Math.max(.3, st('--dur') || .8) * 1000, delay = st('--delay') * 1000, tm = { duration: dur, delay, easing: EASE_CSS[x.dataset.ease] || 'linear', fill: 'both' };
    const dx = (a, b) => p.getPointAtLength(b).x - p.getPointAtLength(a).x; roll(x, p, L, tm);
    if (x.dataset.gait) { const w = x.querySelector('.ts-sheet'), im = w && w.firstElementChild; if (!im) return; const n = +w.style.getPropertyValue('--n'), H = n / 2, F = Math.max(1, Math.round(dur / 1000 / (2 * (parseFloat(w.style.getPropertyValue('--wk')) || .3)) * 2)) * H, q0 = Math.round(n / 4), kf = [];      /* 두 발이 모인 자세에서 떼기 시작해 모인 자세로 멈춘다 */
      for (let j = 0; j < F; j++) kf.push({ offset: j / F, easing: 'steps(1, end)', transform: `translateX(${-100 * (1 + (j + q0) % n) / (n + 1)}%)` }); kf.push({ offset: 1, transform: 'translateX(0%)' }); x._ra.push(im.animate(kf, { ...tm, fill: 'forwards' }));
      const K = 60, d = Array.from({ length: K }, (_, i) => Math.sign(Math.round(dx(L * i / K, L * (i + 1) / K) * 20))), last = d.filter(Boolean).pop() || 0, base = /scaleX\(-1\)/.test(w.style.transform) ? -1 : 1;      /* 도착할 때의 방향이 그림에 정해 둔 방향 */
      if (last && d.some(v => v && v !== last)) { let cur = d.find(Boolean); const f = [{ offset: 0, easing: 'steps(1, end)', transform: `scaleX(${base * cur * last})` }]; d.forEach((v, i) => { if (v && v !== cur) { f.push({ offset: Math.max(.001, i / K - .012), transform: `scaleX(${base * cur * last})` }, { offset: i / K, transform: `scaleX(${.35 * base * cur * last})`, easing: 'steps(1, start)' }, { offset: i / K + .0005, transform: `scaleX(${.35 * base * v * last})` }, { offset: i / K + .013, easing: 'steps(1, end)', transform: `scaleX(${base * v * last})` }); cur = v; } }); f.push({ offset: 1, transform: `scaleX(${base})` }); x._ra.push(w.animate(f, tm)); } }
    else { const b = x.firstElementChild; if (!b) return; const s = Math.sign(dx(L * .8, L)) || 1, T = dur + 900, kf = [], a = 1.15, br = .62, ez = v => v * v * (3 - 2 * v);
      for (let i = 0; i <= 90; i++) { const t = i / 90 * T, u = t / dur, run = u < 1 ? Math.min(1, u * 8) * Math.min(1, (1 - u) * 3) : 0; let k = 0; if (u < .12) k = -.35 * Math.sin(u / .12 * Math.PI); else if (u > br && u <= 1) k = ez((u - br) / (1 - br)); else if (u > 1) { const v = (t - dur) / 900; k = Math.exp(-5 * v) * Math.cos(v * 9.5) * (1 - v); }
        kf.push({ transform: `translateY(${(run * .9 * Math.sin(i * 2.4)).toFixed(2)}px) skewX(${(-s * a * k).toFixed(3)}deg) scaleY(${(1 - .006 * Math.max(0, k)).toFixed(4)})` }); }
      b.style.transformOrigin = '50% 82%'; x._ra.push(b.animate(kf, { duration: T, delay, easing: 'linear', fill: 'none' }));
      const K = 40, g = Array.from({ length: K + 1 }, (_, i) => { const u = Math.min(L - 1, L * i / K), A = p.getPointAtLength(Math.max(0, u - L * .03)), B = p.getPointAtLength(Math.min(L, u + L * .03)); return Math.atan2(B.y - A.y, Math.abs(B.x - A.x)) * 57.3; }), g1 = g[K];      /* 길이 휘면 차머리도 그쪽으로 조금 돌린다 — 옆으로 미끄러져 보이지 않게(2026-12-27) */
      if (g.some(v => Math.abs(v - g1) > 4)) x._ra.push(b.animate(g.map((v, i) => ({ offset: i / K, transform: `rotate(${(s * Math.max(-7, Math.min(7, .38 * (v - g1)))).toFixed(2)}deg)` })), { ...tm, composite: 'add' })); }
  }
  /* 효과음(sfx): 파일 없이 브라우저에서 합성 — 발표 화면 음량(taestep:vol)을 따른다 */
  const SFX = { siren: '사이렌 · 경보음', radio: '무전(잡음 + 삑)', ding: '딩(정답 · 알림)', buzz: '부저(오답)', whoosh: '휙(지나감)', tick: '딸깍', drum: '두둥(공개)', boom: '폭발음(1.1초 뒤 폭발)' };
  /* 파일로 내는 효과음(2026-12-27 사용자 요청 「폭발 소리」): 미리 받아 두었다가 낸다. 만든 곳 tools/firstin-deck/cut/boom.py */
  const SND = { boom: 'ts/snd/boom.mp3' }, SBUF = {};
  const sndLoad = k => { if (!SND[k] || SBUF[k]) return; SBUF[k] = fetch(SND[k]).then(q => q.arrayBuffer()).catch(() => { SBUF[k] = null; return null; }); };
  let AC = null, LONG = [];
  /* 길게 우는 소방차 사이렌(sfxDur 초 · 2026-12-25): 느리게 오르내리는 소리 + 막판의 빠른 소리. dir in = 다가옴(작게 → 크게), out = 멀어짐. 장을 넘기면 멈춘다 */
  function sfxStop() { LONG.forEach(o => { try { const t = AC.currentTime; o.g.gain.cancelScheduledValues(t); o.g.gain.setTargetAtTime(0, t, .08); o.n.forEach(x => x.stop(t + .5)); } catch (e) { } }); LONG = []; }
  function wail(out, t, sec, dir) {
    const g = AC.createGain(), lp = AC.createBiquadFilter(), far = dir === 'out'; lp.type = 'lowpass'; lp.Q.value = .8;
    lp.frequency.setValueAtTime(far ? 3000 : 1100, t); lp.frequency.linearRampToValueAtTime(far ? 900 : 3000, t + sec * .8);
    g.gain.setValueAtTime(0, t);
    if (far) { g.gain.linearRampToValueAtTime(.7, t + .25); g.gain.setValueAtTime(.7, t + sec * .35); g.gain.linearRampToValueAtTime(0, t + sec); }
    else { g.gain.linearRampToValueAtTime(.2, t + .3); g.gain.linearRampToValueAtTime(.7, t + sec * .7); g.gain.setValueAtTime(.7, t + sec - .5); g.gain.linearRampToValueAtTime(0, t + sec); }
    const n = [['sawtooth', 1, .7], ['square', 1.006, .3]].map(([type, k, a]) => { const o = AC.createOscillator(), m = AC.createGain(); o.type = type; m.gain.value = a; o.frequency.setValueAtTime(620 * k, t);
      let c = t, up = true; while (c < t + sec) { const fast = c > t + sec * .62, d = fast ? .19 : 1.05; c += d; o.frequency.exponentialRampToValueAtTime((up ? 1420 : 620) * k, c); up = !up; }
      o.connect(m); m.connect(lp); o.start(t); o.stop(t + sec + .1); return o; });
    lp.connect(g); g.connect(out); LONG.push({ g, n });
  }
  function sfx(kind, v, sec, dir) {
    if (!SFX[kind]) return; let o = {}; try { o = JSON.parse(localStorage.getItem('taestep:vol') || '{}') || {}; } catch (e) { } if (o.off) return;
    const vol = Math.max(0, Math.min(1, (typeof o.v === 'number' ? o.v : 1) * (v > 0 ? v : .6))); if (!vol) return;
    try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); if (AC.state === 'suspended') AC.resume(); } catch (e) { return; }
    const t = AC.currentTime + .02, out = AC.createGain(); out.gain.value = vol * .5; out.connect(AC.destination);
    const env = (g, a, peak, hold, rel) => { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.setValueAtTime(peak, t + a + hold); g.gain.exponentialRampToValueAtTime(.0001, t + a + hold + rel); };
    const osc = (type, f) => { const n = AC.createOscillator(); n.type = type; n.frequency.setValueAtTime(f, t); return n; };
    const noise = sec => { const b = AC.createBuffer(1, Math.ceil(AC.sampleRate * sec), AC.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; const n = AC.createBufferSource(); n.buffer = b; return n; };
    const chain = (src, g, ...fx) => { let a = src; fx.forEach(f => { a.connect(f); a = f; }); a.connect(g); g.connect(out); src.start(t); };
    const bq = (type, f, q) => { const b = AC.createBiquadFilter(); b.type = type; b.frequency.setValueAtTime(f, t); if (q) b.Q.value = q; return b; };
    if (SND[kind]) { sndLoad(kind); const at = AC.currentTime; Promise.resolve(SBUF[kind]).then(b => b && (b.duration ? b : AC.decodeAudioData(b))).then(b => { if (!b) return; SBUF[kind] = b; const n = AC.createBufferSource(), g = AC.createGain(), late = AC.currentTime - at; g.gain.value = 1.9; n.buffer = b; n.connect(g); g.connect(out); n.start(0, Math.max(0, late)); LONG.push({ g, n: [n] }); }).catch(() => { }); return; }
    if (kind === 'siren' && sec > 0) return wail(out, t, Math.min(12, sec), dir);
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
  function sfxOf(x, at) { if (!x.dataset || !x.dataset.sfx || (x.dataset.sfxAt || '') !== at || x.classList.contains('quick')) return; const w = at ? 0 : (parseFloat(x.style.getPropertyValue('--delay')) || 0) * 1000; sndLoad(x.dataset.sfx); setTimeout(() => { const sl = x.closest('.ts-slide'); if (x.dataset.sfxDur && (!x.isConnected || (sl && !sl.classList.contains('is-active')))) return; sfx(x.dataset.sfx, +x.dataset.sfxVol || 0, +x.dataset.sfxDur || 0, x.dataset.sfxDir);
    if (x.dataset.sfxDur) { const end = Date.now() + 12500, iv = setInterval(() => { if (Date.now() > end) return clearInterval(iv); if (!x.isConnected || (sl && !sl.classList.contains('is-active'))) { clearInterval(iv); sfxStop(); } }, 120); } }, w); }
  /* 숫자 굴리기(count "odo", 2026-12-19): 기계식 계수기처럼 자리마다 숫자 띠가 위로 굴러 제 숫자에 멈춘다.
     왼쪽 자리는 한 바퀴, 오른쪽으로 갈수록 한 바퀴씩 더 돌고 조금씩 늦게 멈춘다. 쉼표 · 소수점은 그대로 둔다. */
  function odometer(n, raw, wait, ok) {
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
    n.style.setProperty('--odo-n', digits); if (wait < 0) return strips.forEach(st => st.classList.add('go', 'still'));
    if (wait === Infinity) return;
    setTimeout(() => requestAnimationFrame(() => { if (!ok || ok()) strips.forEach(st => st.classList.add('go')); }), wait + 120);
  }
  /* 장이 열리는 순간: 저절로 세는 숫자를 0 에 맞춰 둔다 — 세기 전에 끝 숫자가 잠깐 비치지 않게 (2026-12-28) */
  function countPrime(el) { if (el.closest('.no-motion')) return; el.querySelectorAll('.ts-el.in[data-tidy]').forEach(tidyPrime); el.querySelectorAll('.ts-el.in [data-count]').forEach(n => { if (n.closest('[data-step]')) return; if (!n._raw) { const t = n.textContent.trim(); n._raw = /^[\d,]+(\.\d+)?$/.test(t) ? t : n.dataset.count; } if (!isFinite(parseFloat(n._raw.replace(/,/g, '')))) return; if (n.closest('.ts-el').dataset.cnt === 'odo') odometer(n, n._raw, Infinity); else n.textContent = (0).toFixed((n._raw.split('.')[1] || '').length); }); }
  function countUp(root) {
    const back = !!(root.classList && root.classList.contains('ts-slide')); /* 뒤로 넘어와 다 보인 채 열린 장: 경로는 끝점, 소리 없음 */
    [...(root.matches && root.matches('.ts-el[data-path]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-path]')].forEach(x => { if (back) x.classList.add('quick'); pathRun(x); });
    if (!back) [...(root.matches && root.matches('.ts-el[data-sfx]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-sfx]')].forEach(x => sfxOf(x, ''));
    [...(root.matches && root.matches('.ts-el[data-anim="scramble"]') ? [root] : []), ...root.querySelectorAll('.ts-el[data-anim="scramble"]')].forEach(scramble);
    root.querySelectorAll('[data-count]').forEach(n => {
      /* 끝 숫자는 화면에 적힌 숫자(편집기에서 숫자만 고친 경우에도 맞게) — 없으면 표시값 */
      if (!n._raw) { const shown = n.textContent.trim(); n._raw = /^[\d,]+(\.\d+)?$/.test(shown) ? shown : n.dataset.count; } const raw = n._raw; const dec = (raw.split('.')[1] || '').length; const comma = raw.includes(','); const to = parseFloat(raw.replace(/,/g, ''));
      if (!isFinite(to) || n._done) return; n._done = true; const run = (n._run = (n._run || 0) + 1); /* 되돌렸다 다시 셀 때 앞서 세던 것이 끼어들지 않게 */
      const fmt = v => { const t = v.toFixed(dec); return comma ? t.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : t; };
      /* 요소의 등장 지연(--delay)만큼 기다렸다가 센다 — 늦게 나오는 숫자가 다 센 뒤에 보이지 않게. 빠르게 넘긴 단계는 바로 끝 숫자 */
      const host = n.closest && n.closest('.ts-el'); if (back || (host && host.classList.contains('quick'))) { if (host && host.dataset.cnt === 'odo') odometer(n, raw, -1); else n.textContent = raw; return; } /* 굴러 멈춘 모양과 같은 자리에 — 뒤로 갈 때 숫자가 위아래로 튀지 않게 */
      const wait = host ? (parseFloat(host.style.getPropertyValue('--delay')) || 0) * 1000 : 0;
      if (host && host.dataset.cnt === 'odo') { odometer(n, raw, wait, () => n._run === run); return; } const dur = to > 0 && to <= 12 && !dec ? 900 + to * 60 : 1300;
      n.textContent = fmt(0); let t0 = 0;
      const tick = t => { if (n._run !== run) return; if (!t0) t0 = t; const p = Math.min(1, (t - t0) / dur); n.textContent = fmt(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); else n.textContent = raw; };
      setTimeout(() => requestAnimationFrame(tick), wait + 150);
    });
  }
  /* 장 넘김의 가속 곡선(2026-12-25): 장의 trEase → 교안의 transitionEase → 없음(효과 기본). back 은 장 가장자리가 비어 보여 쓰지 않는다 */
  const trEaseOf = (deck, s) => { const ok = k => EASES[k] && k !== 'back'; return ok(s && s.trEase) ? s.trEase : ok(deck && deck.transitionEase) ? deck.transitionEase : ''; };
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
    /* 뒤로(이전): 나왔던 것이 뚝 사라지지 않고 짧게 흐려진다. 다시 앞으로 가면 바로 걷어 내고 등장 효과를 처음부터 (2026-12-28) */
    const fx = (x, a, b) => { if (x._ua) { x._ua.cancel(); x._ua = null; } if (still() || !x.animate || !x.classList.contains('ts-el') || !el.classList.contains('is-active') || (a <= .02 && b <= .02)) return; const A = (x._ua = x.animate([{ opacity: a }, { opacity: b }], { duration: 200, easing: 'ease-out' })); A.onfinish = A.oncancel = () => { if (x._ua === A) x._ua = null; }; };
    const op = x => parseFloat(getComputedStyle(x).opacity) || 0;
    const recount = x => [...(x.matches('[data-count]') ? [x] : []), ...x.querySelectorAll('[data-count]')].forEach(c => { c._done = false; c._run = (c._run || 0) + 1; if (c._raw && !c.classList.contains('odo')) c.textContent = c._raw; }); /* 다시 나올 때 숫자도 다시 센다 */
    const apply = (n, quick) => { q(`[data-step="${n}"], [data-exit="${n}"]`).forEach(x => { if (x._ua) x._ua.cancel(); }); q(`[data-step="${n}"]`).forEach(x => { x.classList.add('on'); if (quick || still()) { x.classList.add('quick', 'done'); if (keep(x)) x.classList.add('em'); } countUp(x); });
      q(`[data-emph-at="${n}"]`).forEach(x => { if (quick || still()) { if (KEEP[x.dataset.emph]) x.classList.add('done', 'em', 'qk'); return; } x.classList.remove('em'); void x.offsetWidth; x.classList.add('done', 'em'); sfxOf(x, 'emph'); });
      q(`[data-exit="${n}"]`).forEach(x => { if (x.dataset.hold) x.style.setProperty('--xh', x.dataset.hold + 's'); x.classList.add('out'); if (quick || still()) x.classList.add('quick'); }); };
    const undo = n => { q(`[data-step="${n}"]`).forEach(x => { const a = op(x); x.classList.remove('on', 'quick', 'done', 'em', 'walking', 'vanished'); clearTimeout(x._wt); if (x._pa) { x._pa.cancel(); x._pa = null; } recount(x); fx(x, a, 0); }); q(`[data-emph-at="${n}"]`).forEach(x => x.classList.remove('em', 'qk')); q(`[data-exit="${n}"]`).forEach(x => { const a = op(x); x.classList.remove('out', 'quick'); x.classList.add('done'); /* 등장이 다 끝나기 전에 넘겼다 돌아와도 처음부터 다시 나타나지 않게(보였다 사라졌다 다시 뜨던 것, 2026-12-28) */ if (x.dataset.exitAnim && x.dataset.exitAnim !== 'none' && x.dataset.exitAnim !== 'under') fx(x, a, op(x) || 1); }); };
    return (el._live = { total, get step() { return step; },
      reset(all) { q('.ts-el').forEach(x => { if (x._ua) x._ua.cancel(); }); q('.mo').forEach(x => x.classList.remove('mo')); q('.ts-el[data-path]').forEach(x => { if (x._pa) { x._pa.cancel(); x._pa = null; } clearTimeout(x._wt); x.classList.remove('walking', 'vanished'); }); q('[data-step]').forEach(x => x.classList.remove('on', 'quick')); q('.ts-el').forEach(x => x.classList.remove('done', 'em', 'out', 'quick', 'qk')); q('[data-count]').forEach(x => { x._done = false; }); step = 0;
        if (still()) q('.ts-el.in').forEach(x => { x.classList.add('done'); if (keep(x)) x.classList.add('em'); }); if (all) { q('.ts-el.in').forEach(x => { x.classList.add('done'); if (keep(x)) x.classList.add('em', 'qk'); }); for (let n = 1; n <= total; n++) apply(n, true); step = total; } wgSync(el, step, total); },
      next() { if (step >= total) return false; step++; apply(step); wgSync(el, step, total); return true; }, prev() { if (step <= 0) return false; undo(step); step--; wgSync(el, step, total); return true; } });
  }
  /* 모핑: 앞 장(a)과 지금 장(b)에 같은 요소(같은 id)가 있으면 앞 장의 자리 · 크기 · 기울기에서 지금 자리로 부드럽게 옮긴다 */
  /* 모핑 때 늦춰 둔 '새로 나오는 요소'의 지연을 되돌린다 (장에 들어올 때마다 먼저 부른다) */
  function morphClear(b) { b.querySelectorAll('.ts-el[data-late]').forEach(y => { y.style.setProperty('--delay', y.dataset.late); delete y.dataset.late; }); }
  function morph(a, b) {
    morphClear(b); const pairs = [];
    b.querySelectorAll('.ts-el.in, .ts-el.on').forEach(y => { const x = a.querySelector(`.ts-el[data-el="${y.dataset.el}"]`); const shown = x && !x.classList.contains('out') && (x.classList.contains('in') || x.classList.contains('on') || x.classList.contains('done')); // 등장하는 중이어도 이어 움직인다
      if (!shown || !y.offsetWidth || !y.offsetHeight) return;
      const from = { rotate: x.style.rotate || '0deg' }, to = { rotate: y.style.rotate || '0deg' }; const sub = [];
      /* 색 · 테두리 · 모서리도 이어 변한다 (2026-12-25): 앞 장의 값에서 이 장의 값으로 */
      const tw = (sel, props) => { const p = x.querySelector(sel), q = y.querySelector(sel); if (!p || !q) return; const a1 = getComputedStyle(p), b1 = getComputedStyle(q), f = {}, t = {}; props.forEach(k => { if (a1[k] !== b1[k]) { f[k] = a1[k]; t[k] = b1[k]; } }); if (Object.keys(f).length) sub.push({ n: q, f, t }); };
      tw(':scope > .tx', ['color', 'backgroundColor']); tw(':scope > div.ts-shp', ['backgroundColor', 'borderTopColor', 'borderRightColor', 'borderBottomColor', 'borderLeftColor', 'borderTopLeftRadius', 'borderTopRightRadius', 'borderBottomLeftRadius', 'borderBottomRightRadius', 'opacity']); tw(':scope > svg.ts-shp polygon', ['fill', 'stroke']);
      const xs = x.querySelector(':scope > div.ts-shp'), ys = y.querySelector(':scope > div.ts-shp'), xt = x.querySelector(':scope > .tx:not(.sh-tx)'), yt = y.querySelector(':scope > .tx:not(.sh-tx)');
      const fa = xt && yt ? parseFloat(getComputedStyle(xt).fontSize) : 0, fb = fa ? parseFloat(getComputedStyle(yt).fontSize) : 0;
      if (xs && ys && !y.style.transformOrigin && !x.style.transformOrigin) { /* 네모 · 둥근 네모 · 원: 늘려 보이지 않고 실제 크기를 바꾼다 — 길이가 달라져도 모서리 · 테두리가 일그러지지 않는다 */
        Object.assign(from, { left: x.offsetLeft + 'px', top: x.offsetTop + 'px', width: x.offsetWidth + 'px', height: x.offsetHeight + 'px' }); Object.assign(to, { left: y.offsetLeft + 'px', top: y.offsetTop + 'px', width: y.offsetWidth + 'px', height: y.offsetHeight + 'px' });
      } else if (fa && fb && Math.abs(fa - fb) > .5) { /* 글자 크기가 다른 글: 가로세로 같은 비율로 — 글 맞춤(왼쪽 · 가운데 · 오른쪽 / 위 · 가운데 · 아래) 쪽을 붙여 움직인다 */
        const k2 = fa / fb, cs = getComputedStyle(yt), al = cs.textAlign, jc = cs.justifyContent, W = y.offsetWidth, H = y.offsetHeight, cx = y.offsetLeft + W / 2, cy = y.offsetTop + H / 2;
        const dx = (al === 'center' ? x.offsetLeft + x.offsetWidth / 2 : al === 'right' || al === 'end' ? x.offsetLeft + x.offsetWidth - k2 * W / 2 : x.offsetLeft + k2 * W / 2) - cx;
        const dy = (jc === 'center' ? x.offsetTop + x.offsetHeight / 2 : jc === 'flex-end' ? x.offsetTop + x.offsetHeight - k2 * H / 2 : x.offsetTop + k2 * H / 2) - cy;
        from.transform = `translate(${dx}px, ${dy}px) scale(${k2}, ${k2})`; to.transform = 'translate(0px, 0px) scale(1, 1)';
      } else {
        const dx = (x.offsetLeft + x.offsetWidth / 2) - (y.offsetLeft + y.offsetWidth / 2), dy = (x.offsetTop + x.offsetHeight / 2) - (y.offsetTop + y.offsetHeight / 2);
        from.transform = `translate(${dx}px, ${dy}px) scale(${x.offsetWidth / y.offsetWidth}, ${x.offsetHeight / y.offsetHeight})`; to.transform = 'translate(0px, 0px) scale(1, 1)';
      }
      pairs.push({ y, from, to, sub }); });
    /* 장 유형의 글(같은 칸: 제목 · 부제 · 항목 n …)과 카드(같은 순서)도 자리 · 크기를 잇는다 */
    const k = (b.getBoundingClientRect().width || 1920) / 1920; const seen = new Set(); const lay = [];
    const vis = x => { for (let n = x; n && n !== a && n !== b; n = n.parentElement) if (n.hasAttribute('data-step') && !n.classList.contains('on')) return false; return true; }; // 앞 장에서 보이던 것만 (아직 안 나온 클릭 항목은 뺀다). 장이 물러난 뒤라 투명도로는 알 수 없다
    const host = n => (n.classList.contains('in') || n.hasAttribute('data-step')) ? n : (n.closest('.in, [data-step]') || n); // 움직일 것은 등장 모션이 걸린 덩어리
    const link = (x, y) => { x = host(x); y = host(y); if (!x || !y || seen.has(y) || y.closest('.ts-el') || x.closest('.ts-el') || !vis(x)) return; if (y.hasAttribute('data-step') && !y.classList.contains('on')) return; const ra = x.getBoundingClientRect(), rb = y.getBoundingClientRect(); if (!rb.width || !rb.height || !ra.width) return; seen.add(y);
      const s = Math.max(.2, Math.min(5, (parseFloat(getComputedStyle(x).fontSize) * (ra.width / (x.offsetWidth || 1))) / (parseFloat(getComputedStyle(y).fontSize) * (rb.width / (y.offsetWidth || 1))) || ra.height / rb.height));
      const card = y.classList.contains('ts-card'); lay.push({ y, from: { transform: `translate(${(ra.left - rb.left) / k}px, ${(ra.top - rb.top) / k}px) scale(${card ? ra.width / rb.width : s}, ${card ? ra.height / rb.height : s})` } }); };
    b.querySelectorAll('.ts-body [data-f]').forEach(y => { const x = a.querySelector(`.ts-body [data-f="${y.dataset.f}"]`); if (x) link(x, y); });
    const ca = [...a.querySelectorAll('.ts-body .ts-card')], cb = [...b.querySelectorAll('.ts-body .ts-card')]; if (ca.length && ca.length === cb.length) cb.forEach((y, i) => link(ca[i], y));
    return { count: pairs.length + lay.length, run(ms, late) { const o = { duration: ms || 900, easing: EASE_CSS[b.dataset.trEase] || 'cubic-bezier(.3, .7, .2, 1)' }; pairs.forEach(p => { p.y.classList.add('done'); if (p.y.animate) { p.y.animate([p.from, p.to], o); p.sub.forEach(q => q.n.animate([q.f, q.t], o)); } });
      if (late) { const got = new Set(pairs.map(p => p.y)); b.querySelectorAll('.ts-el.in').forEach(y => { if (got.has(y) || y.dataset.late != null) return; const d0 = y.style.getPropertyValue('--delay') || '0s'; y.dataset.late = d0; y.style.setProperty('--delay', Math.round(((parseFloat(d0) || 0) + o.duration * .00025) * 1000) / 1000 + 's'); }); } /* trLate: 짝이 없는 새 요소는 이어 움직임 길이의 1/4 만큼 늦게 나타난다 */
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
    const e = Object.assign({ id: uid(), type }, D, more || {}); if (w > 12 || h > 12) { e.w = Math.round(w); e.h = Math.round(h); } if (e.kind === 'fill') { x = Math.max(0, Math.min(x, 1860 - e.w)); y = Math.max(0, Math.min(y, 1040 - e.h)); }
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
      if (n.classList.contains('ts-pic')) { const im = s.image || {}; if (im.src) out.push(Object.assign(newEl('image', b.x, b.y, b.w, b.h), { src: im.src, ...(im.alt ? { alt: im.alt } : {}), zoom: im.zoom, px: im.px, py: im.py, mask: 'round', radius: 26, shadow: true })); if (im.caption) out.push(Object.assign(newEl('text', b.x + 30, b.y + b.h - 56, b.w - 60, 40), { html: F(im.caption), fs: 22, color: '#FFFFFF' })); return; }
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
  return { cleanRaw, embedKind, embedPlayer, E, F, pad, MARK, LAYOUTS, FIELD_LABEL, ITEM_LABEL, MOTIONS, TONES, THEMES, themeOf, isLight, ANIMS, EMPHS, EXITS, EASES, CHSPD, chGap, chTime, scTime, morphClear, TRANSITIONS, SFX, sfx, trOf, trEaseOf, live, morph, PALETTE, palette, TOKENS, col, SHAPES, MASKS, CHARTS, FONTS, slideEl, fit, thumb, pick4, settled, countUp, countPrime, uid, blank, isVideo, wgRead, wgWarm, newEl, elInner, elStyle, elHtml, clean, explode, bgOf, cssUrl };
})();
