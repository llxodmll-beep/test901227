/* TAESTEP 메뉴 건너가기 — 교안 · 드론 · 문서 화면 위쪽에서 다른 메뉴로 한 번에 간다(메인을 거치지 않게).
   · <script src="ts/menu.js" data-cur="deck|drone|doc|indoor|ictc|send|library"> 로 지금 메뉴를 알려 준다.
   · 드론 · 문서는 관리자 전용이라 관리자에게만 보인다(access.js 가 html 에 is-admin 을 붙인다). */
'use strict';
(() => {
  const cur = (document.currentScript && document.currentScript.dataset.cur) || '';
  const css = `.tsm{display:inline-flex;align-items:center;gap:2px;padding:3px;border-radius:999px;background:rgba(150,190,255,.08);border:1px solid rgba(150,190,255,.16);flex:none;white-space:nowrap}
.tsm a{display:inline-flex;align-items:center;min-height:28px;padding:0 11px;border-radius:999px;font-size:13px;font-weight:600;letter-spacing:0;color:#B4C3E2;text-decoration:none}
@media (pointer:coarse){.tsm a{min-height:38px;padding:0 13px}}
.tsm a:hover{color:#fff;background:rgba(150,190,255,.14)}.tsm a.on{color:#0A1423;background:#EAF1FF}
.tsm a[data-adm]{display:none}html.is-admin .tsm a[data-adm]{display:inline-flex}
.tsm a{flex:none}
@media (max-width:599px){.tsm{display:flex;flex:1 0 100%;width:100%;max-width:100%;box-sizing:border-box;overflow-x:auto;scrollbar-width:none}.tsm::-webkit-scrollbar{display:none}.tsm a{flex:1 0 auto;justify-content:center;padding:0 4px}header.top>:has(>.tsm){flex:1 0 100%;min-width:0;max-width:100%;box-sizing:border-box}}
@media (max-width:980px){.hm-top{flex-wrap:wrap;height:auto;padding-top:8px;padding-bottom:8px;row-gap:8px}.hm-top .tsm{order:4}}
@media (min-width:600px) and (max-width:980px){.hm-top .brand{order:-2}.hm-top .tsm{order:-1}.hm-top .hm-search{order:5;flex:1 1 200px;max-width:none}}
html.is-guest .tsm{flex:0 0 auto;width:auto;max-width:max-content}html.is-guest .tsm a{flex:none;padding:0 14px}
html.field .tsm{display:none}
@media print{.tsm{display:none!important}}
.tsm a{transition:background .15s,color .15s}.tsm a:focus-visible{outline:2px solid #5FD4FF;outline-offset:2px}`;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const it = [['home', '홈', './', 0, 'TAESTEP 첫 화면'], ['deck', '교안', './#slides', 0, 'COMMAND DECK — 교안 만들기 · 발표'], ['drone', '드론', 'drone.html', 1, 'DRONE MASTER — 드론교육 운영 · 지정 준비'], ['doc', '문서', 'doc.html', 1, 'DOC MASTER — 보고서 · 계획서 보관'], ['indoor', '지도', 'indoor.html', 1, 'INDOOR MAP — 실내 드론 투입 지도'], ['ictc', '센터', 'ictc.html', 1, 'ICTC BOARD — 자격인증 교육 · 평가 현황'], ['send', '전송', 'send.html', 1, 'FILE SEND — 업무 PC ↔ 휴대폰 파일 주고받기'], ['library', '자료실', 'library.html', 0, '자료실 — 교육 자료 보기 · 내려받기']];
  const nav = document.createElement('nav'); nav.className = 'tsm'; nav.setAttribute('aria-label', 'TAESTEP 메뉴');
  nav.innerHTML = it.map(([k, t, h, adm, tip]) => `<a href="${h}" title="${tip}"${k === cur ? ' class="on" aria-current="page"' : ''}${adm ? ' data-adm' : ''}>${t}</a>`).join('');
  const put = () => { const back = document.querySelector('header.top a.back'); if (back) { back.replaceWith(nav); return; } const b = document.querySelector('.hm-top .brand'); if (b) b.after(nav); };
  /* 다른 메뉴 화면을 미리 받아 둔다 — 마우스를 올리거나 손가락을 대는 순간 받기 시작해, 눌렀을 때 바로 뜬다(화면 글만 받는다. 자료는 열 때 받는다) */
  const seen = new Set(), warm = h => { if (!h || h.startsWith('./') || /^https?:/.test(h) || seen.has(h) || (navigator.connection || {}).saveData) return; seen.add(h); const l = document.createElement('link'); l.rel = 'prefetch'; l.href = h; document.head.appendChild(l); };
  const hot = e => { const a = e.target.closest && e.target.closest('.tsm a, a.gate-card, a.hub-node'); if (a) warm(a.getAttribute('href')); };
  addEventListener('pointerover', hot, { passive: true }); addEventListener('touchstart', hot, { passive: true });
  if (document.readyState === 'loading') addEventListener('DOMContentLoaded', put); else put();
})();
