/* 회의록(claude.ai) 링크: 안드로이드에서는 누르면 Claude 앱이 가로채 열고, 앱 안에서는 마이크가 막혀 녹음이 안 된다(2026-12-27 갤럭시탭 진단).
   그래서 안드로이드에서는 크롬을 지정해 연다. 크롬이 없으면 원래 주소로. 다른 기기는 그대로 새 창 */
window.TSOut = u => { if (!/^https:\/\/claude\.ai\//.test(u) || !/Android/i.test(navigator.userAgent)) return false; location.href = 'intent://' + u.slice(8) + '#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=' + encodeURIComponent(u) + ';end'; return true; };
document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('a[href^="https://claude.ai/"]'); if (a && !e.defaultPrevented && window.TSOut(a.href)) e.preventDefault(); });
/* TAESTEP 메뉴 건너가기 — 교안 · 드론 · 문서 화면 위쪽에서 다른 메뉴로 한 번에 간다(메인을 거치지 않게).
   · <script src="ts/menu.js" data-cur="deck|drone|doc|indoor|ictc|send|library|skin"> 로 지금 메뉴를 알려 준다.
   · 드론 · 문서는 관리자 전용이라 관리자에게만 보인다(access.js 가 html 에 is-admin 을 붙인다). */
'use strict';
(() => {
  const cur = (document.currentScript && document.currentScript.dataset.cur) || '';
  const css = `.tsm{display:inline-flex;align-items:center;gap:2px;padding:3px;border-radius:999px;background:rgba(221,221,219,.08);border:1px solid rgba(221,221,219,.16);flex:none;white-space:nowrap}
.tsm a{display:inline-flex;align-items:center;min-height:28px;padding:0 11px;border-radius:999px;font-size:14px;font-weight:600;letter-spacing:0;color:#C2C2C2;text-decoration:none}
@media (pointer:coarse){.tsm a{min-height:38px;padding:0 13px}}
.tsm a:hover{color:#fff;background:rgba(221,221,219,.14)}.tsm a.on{color:#121314;background:#F8F8F6}
.tsm a[data-adm]{display:none}html.is-admin .tsm a[data-adm]{display:inline-flex}
.tsm a{flex:none}
@media (max-width:599px){.tsm{display:flex;flex:1 0 100%;width:100%;max-width:100%;box-sizing:border-box;overflow-x:auto;scrollbar-width:none}.tsm::-webkit-scrollbar{display:none}.tsm a{flex:1 0 auto;justify-content:center;padding:0 4px}header.top>:has(>.tsm){flex:1 0 100%;min-width:0;max-width:100%;box-sizing:border-box}}
@media (max-width:980px){.hm-top{flex-wrap:wrap;height:auto;padding-top:8px;padding-bottom:8px;row-gap:8px}.hm-top .tsm{order:4}}
@media (min-width:600px) and (max-width:980px){.hm-top .brand{order:-2}.hm-top .tsm{order:-1}.hm-top .hm-search{order:5;flex:1 1 200px;max-width:none}}
html.is-guest .tsm{flex:0 0 auto;width:auto;max-width:max-content}html.is-guest .tsm a{flex:none;padding:0 14px}
html.field .tsm{display:none}
@media print{.tsm{display:none!important}}
.tsm a{transition:background .15s,color .15s}.tsm a:focus-visible{outline:2px solid #E2E2E0;outline-offset:2px}
.tsm-all{display:inline-flex;align-items:center;gap:6px;min-height:28px;padding:0 11px 0 9px;margin:0;border:0;border-radius:999px;background:none;color:#E2E2E0;font:inherit;font-size:14px;font-weight:700;letter-spacing:0;cursor:pointer;flex:none}
.tsm-all svg,.tsm-x svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}
.tsm-all:hover,.tsm-all[aria-expanded="true"]{color:#fff;background:rgba(221,221,219,.14)}.tsm-all:focus-visible,.tsm-x:focus-visible,.tsm-it:focus-visible{outline:2px solid #E2E2E0;outline-offset:2px}
.tsm-sep{flex:none;width:1px;height:16px;margin:0 5px;background:rgba(221,221,219,.24)}.tsm-sep[data-adm]{display:none}html.is-admin .tsm-sep[data-adm]{display:block}
@media (pointer:coarse){.tsm-all{min-height:38px}}
@media (max-width:599px){.tsm-all{padding:0 8px}.tsm-all span{display:none}.tsm-sep{margin:0 2px}}
@media (max-width:380px){.tsm-all{padding:0 5px}.tsm-sep{margin:0}.tsm a{padding:0 2px}}
@media (min-width:600px) and (max-width:1480px){.hm-top .tsm-all{padding:0 8px}.hm-top .tsm-all span{display:none}}
.tsm-side{position:fixed;inset:0;z-index:9000;font-family:inherit}.tsm-side[hidden]{display:none}
.tsm-dim{position:absolute;inset:0;width:100%;height:100%;margin:0;padding:0;border:0;background:rgba(0,0,0,.56);opacity:0;transition:opacity .2s;cursor:default}
.tsm-pan{position:absolute;left:0;top:0;bottom:0;width:min(332px,88vw);display:flex;flex-direction:column;background:#1A1A1B;border-right:1px solid rgba(221,221,219,.18);box-shadow:12px 0 40px -12px rgba(0,0,0,.7);color:#F8F8F6;transform:translateX(-100%);transition:transform .2s ease;padding-left:env(safe-area-inset-left)}
.tsm-side.open .tsm-dim{opacity:1}.tsm-side.open .tsm-pan{transform:none}
.tsm-hd{display:flex;align-items:center;justify-content:space-between;flex:none;height:56px;padding:0 10px 0 20px;border-bottom:1px solid rgba(221,221,219,.14)}.tsm-hd b{font-size:15px;font-weight:800;letter-spacing:.14em}
.tsm-x{display:grid;place-items:center;width:40px;height:40px;margin:0;padding:0;border:0;border-radius:8px;background:none;color:#C2C2C2;cursor:pointer}.tsm-x:hover{color:#fff;background:rgba(221,221,219,.12)}
.tsm-ls{flex:1;min-height:0;overflow-y:auto;padding:10px 10px 14px}
.tsm-grp[data-adm],.tsm-it[data-adm]{display:none}html.is-admin .tsm-grp[data-adm]{display:block}html.is-admin .tsm-it[data-adm]{display:flex}
.tsm-gt{margin:16px 10px 6px;font-size:14px;font-weight:700;letter-spacing:.04em;color:#9A9A9A}
.tsm-it{display:flex;align-items:center;gap:12px;min-height:52px;padding:7px 10px;border-radius:8px;color:#E2E2E0;text-decoration:none;transition:background .15s}
.tsm-it:hover{background:rgba(221,221,219,.09);color:#fff}
.tsm-n{display:grid;place-items:center;flex:none;width:26px;height:26px;border-radius:50%;border:1px solid rgba(221,221,219,.34);font-size:14px;font-weight:700;font-variant-numeric:tabular-nums;color:#C2C2C2}
.tsm-n svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}
.tsm-tx{display:flex;flex-direction:column;gap:2px;min-width:0;flex:1}.tsm-tx b{font-size:15px;font-weight:700;letter-spacing:.01em;line-height:1.25}.tsm-tx small{font-size:14px;line-height:1.35;color:#9A9A9A}
.tsm-it em{flex:none;font-style:normal;font-size:14px;font-weight:700;color:#5A5A5A}
.tsm-it.on{background:#F8F8F6;color:#121314}.tsm-it.on .tsm-n{background:#F0863A;border-color:#F0863A;color:#121314}.tsm-it.on small{color:#5A5A5A}
.tsm-ft{flex:none;margin:0;padding:12px 20px calc(12px + env(safe-area-inset-bottom));border-top:1px solid rgba(221,221,219,.14);font-size:14px;color:#8A8A8A}
@media (pointer:coarse){.tsm-ft{display:none}}
html.is-guest .tsm-ft{display:none}
@media (prefers-reduced-motion:reduce){.tsm-pan,.tsm-dim{transition:none}}
html.field .tsm-side{display:none}@media print{.tsm-side{display:none!important}}`;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  /* 전체 메뉴 판의 묶음 · 순서 · 숫자는 메인 화면(가운데 인물의 메뉴 가지 · 숫자 1~8)과 같다.
     위쪽 줄의 순서는 손에 익은 그대로 둔다: 홈 · 교안 · 드론 · 문서 · 지도 · 센터 · 전송 · 자료실(2026-12-24 사용자 결정).
     [키, 줄에 쓰는 짧은 이름, 주소, 관리자 전용, 정식 이름, 하는 일, 숫자] */
  const groups = [
    ['', [['home', '홈', './', 0, 'TAESTEP 홈', '첫 화면으로', '']]],
    ['훈련 · 교육', [['deck', '교안', './#slides', 0, 'COMMAND DECK', '교안 만들기 · 고치기 · 발표', '1'], ['drone', '드론', 'drone.html', 1, 'DRONE MASTER', '드론교육 운영 · 지정 준비', '2'], ['library', '자료실', 'library.html', 0, '자료실', '교육 자료 보기 · 내려받기', '3'], ['skin', '스킨', 'skins.html', 0, '스킨 레퍼런스', '교안 색 한 벌 고르기 · 대비 확인', '9']]],
    ['현장지휘', [['indoor', '지도', 'indoor.html', 1, 'INDOOR MAP', '실내 드론 투입 지도', '4'], ['ictc', '센터', 'ictc.html', 1, 'ICTC BOARD', '자격인증 교육 · 평가 현황', '5'], ['manual', '매뉴얼', 'manual.html', 0, '자격인증제 매뉴얼', '소방청 운영매뉴얼 보기 · 찾기', '']]],
    ['업무', [['doc', '문서', 'doc.html', 1, 'DOC MASTER', '보고서 · 계획서 보관 · 찾기', '6'], ['send', '전송', 'send.html', 1, 'FILE SEND', '업무 PC ↔ 휴대폰 파일', '7'], ['meet', '회의록', 'https://claude.ai/artifact/T8c6XeZWqZsXo98U24Lv8P', 1, 'MEETING NOTE', '회의 받아쓰기 · 회의록(새 창)', '8']]]
  ];
  /* 각 화면 안쪽 메뉴(교안 목록 왼쪽 · 드론 왼쪽 · 문서함 · 센터 탭)를 전체 메뉴 판과 같은 형식으로:
     묶음 제목 · 둥근 표시 · 지금 있는 곳 = 흰 바탕 + 주황 표시. 화면마다 따로 두지 않고 여기 한 곳에서 맞춘다. */
  const inCss = `html body.home .hm-nav h6,html nav.side .grp{margin:0;padding:16px 10px 6px;font-size:14px;font-weight:700;letter-spacing:.04em;color:#9A9A9A}
html body.home .hm-nav .hm-row>svg:first-child{box-sizing:content-box;flex:none;width:14px;height:14px;padding:5px;border:1px solid transparent;border-radius:50%;color:#B4B4B2}
html body.home .hm-row small,html nav.side a .n{font-variant-numeric:tabular-nums}
html body.home .hm-row.on,html body.home .chip.hm-row.on,html body.home .hm-row.on:hover{background:#F8F8F6;color:#121314;box-shadow:none;font-weight:700}
html body.home .hm-row.on small,html body.home .hm-row.on .hm-ren,html body.home .hm-row.on .lk{color:#3A3A3A}
html body.home .hm-nav .hm-row.on>svg:first-child{background:#F0863A;border-color:#F0863A;color:#121314}
html nav.side a[data-go]::before,html nav.side a[href]::before{content:'';flex:none;width:8px;height:8px;margin:0 2px 0 2px;border:1.5px solid rgba(221,221,219,.42);border-radius:50%;align-self:center}
html nav.side a[aria-current="page"]:not(.nav-hole):not(.dropon),html nav.side a[aria-current="page"]:not(.nav-hole):not(.dropon):hover{background:#F8F8F6;color:#121314;box-shadow:none;font-weight:700}
html nav.side a[aria-current="page"]::before{background:#F0863A;border-color:#F0863A}
html nav.side a[aria-current="page"] .n{background:rgba(18,19,20,.1);color:#121314;padding:1px 7px;border-radius:999px}
html nav.side a[aria-current="page"] .n.alert{background:rgba(176,38,28,.14);color:#A3231A}
html nav.side a[aria-current="page"] .ren{color:#3A3A3A}
html nav.tabs{gap:4px;padding:8px 16px;align-items:center}
html nav.tabs button{border-bottom:0;border-radius:8px;padding:0 13px;transition:background .15s,color .15s}
html nav.tabs button:hover{background:rgba(221,221,219,.09)}
html nav.tabs button[aria-selected="true"],html nav.tabs button[aria-selected="true"]:hover{background:#F8F8F6;color:#121314;font-weight:700}
html nav.tabs button[aria-selected="true"] .cnt{color:#A8500F}
html nav.tabs .tsm-fold{margin-left:13px;position:relative;display:flex;align-items:center;gap:5px;font-family:inherit;font-size:14px;font-weight:700;color:#C9C9C6}html nav.tabs .tsm-fold.none{display:none}html nav.tabs [data-folded]{display:none}
html nav.tabs .tsm-fold small{margin-left:3px}html nav.tabs .tsm-fold.here{color:#fff;box-shadow:inset 0 -3px 0 #F0863A}html nav.tabs .tsm-fold:focus-visible{outline:2px solid #E2E2E0;outline-offset:-2px}
@media (max-width:860px){html nav.tabs .tsm-fold{margin-left:4px;background:rgba(255,255,255,.06)}html nav.tabs .tsm-fold.first{display:none}}
@media (min-width:861px){html nav.tabs .tsm-fold::before{content:'';position:absolute;left:-9px;top:50%;width:1px;height:16px;margin-top:-8px;background:rgba(221,221,219,.24)}}
@media (max-width:900px){html nav.side a[data-go]::before,html nav.side a[href]::before{display:none}}
@media (max-width:860px){html body.home .hm-nav .hm-row>svg:first-child{padding:0;border:0;background:none!important;color:inherit}}`;
  /* 팝업 창(비밀번호 창 · 각 화면의 창) 공통 꾸밈 — 바탕 흐림 없음 · 모서리 8px · 칸 이름 = 묶음 제목 글꼴 · 주 단추 = 흰 바탕. app.css 끝에도 같은 것이 있다(편집 · 발표 화면용) */
  const popCss = `html body .modal{-webkit-backdrop-filter:none;backdrop-filter:none;background:rgba(12,12,13,.74)}
html body dialog::backdrop{background:rgba(12,12,13,.74)}
html body .modal .sheet{border-radius:8px}
@media (min-width:561px) and (min-height:481px){html body dialog{border-radius:8px}}
html body .modal .sheet h3,html body dialog h3{font-size:19px;font-weight:800;letter-spacing:-.01em}
html body dialog .f>span{font-size:14px;font-weight:700;letter-spacing:.04em;color:#9A9A9A}
html body .modal .sheet .f>span{font-size:15px;font-weight:700;letter-spacing:0;color:#B9B9B5}
html body .modal .sheet .f>span small{margin-left:8px;font-size:14px}
html body .modal .sheet .muted.small,html body .modal .sheet .xlist small,html body .modal .sheet .pf>summary>small{font-size:14px}
@media (pointer:coarse){html body .modal .sheet :is(.btn,.m-x,select,input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color])){min-height:44px}html body .modal .sheet .m-x{min-width:44px}}
html body .modal .sheet .f>span small,html body dialog .f>span small{font-weight:500;letter-spacing:0}
html body .modal .sheet .btn.pri,html body .modal .sheet .btn.primary,html body dialog .btn.pri,html body dialog .btn.primary{background:#F8F8F6;border-color:#F8F8F6;color:#121314;filter:none}
html body .modal .sheet .btn.pri:hover,html body .modal .sheet .btn.primary:hover,html body dialog .btn.pri:hover,html body dialog .btn.primary:hover{background:#fff}
html body .modal .sheet input:focus-visible,html body .modal .sheet textarea:focus-visible,html body .modal .sheet select:focus-visible,html body dialog input:focus-visible,html body dialog textarea:focus-visible,html body dialog select:focus-visible{outline:2px solid #F8F8F6;outline-offset:1px}
html body :is(.modal .sheet,dialog) .pf{margin:10px 0 0;border-top:1px solid rgba(221,221,219,.16)}
html body :is(.modal .sheet,dialog) .pf>summary{display:flex;align-items:center;gap:8px;min-height:44px;padding:4px 6px 4px 2px;border-radius:8px;cursor:pointer;list-style:none;font-size:14.5px;font-weight:700;line-height:1.4;color:#F2F2F0;word-break:keep-all}
html body :is(.modal .sheet,dialog) .pf>summary::-webkit-details-marker{display:none}
html body :is(.modal .sheet,dialog) .pf>summary::before{content:"";flex:none;width:7px;height:7px;margin:0 4px 0 3px;border:solid #A9A9A5;border-width:2px 2px 0 0;transform:rotate(45deg);transition:transform .16s}
html body :is(.modal .sheet,dialog) .pf[open]>summary::before{transform:rotate(135deg)}
html body :is(.modal .sheet,dialog) .pf>summary:hover{background:rgba(221,221,219,.09)}
html body :is(.modal .sheet,dialog) .pf>summary:focus-visible{outline:2px solid #F8F8F6;outline-offset:-2px}
html body :is(.modal .sheet,dialog) .pf>summary>small{margin-left:auto;min-width:0;max-width:62%;font-size:14px;font-weight:500;text-align:right;color:#B0B0B0}
html body :is(.modal .sheet,dialog) .pf>.pf-in{padding:4px 2px 12px}
html body :is(.modal .sheet,dialog) .pf>.pf-in>:last-child{margin-bottom:0}
html body :is(.modal .sheet,dialog) .pf+:not(.pf){margin-top:14px}
@media (prefers-reduced-motion:reduce){html body :is(.modal .sheet,dialog) .pf>summary::before{transition:none}}`;
  /* 본문 묶음(카드) 접기 — 드론 · 문서 안쪽 화면(2026-12-28). 화면을 그린 뒤 부른다. L = [{ el, head, k(기억할 이름 — 없으면 기억 안 함), shut(처음에 접을지), st(제목 옆 글) }]. 둘 이상일 때만 접기를 둔다.
     제목은 암호화 자료일 수 있어 기기에 남기지 않는다 — k 에는 화면이 정한 이름만 넣는다 */
  const cardCss = `.tsm-ch>.tsm-cf{display:flex;align-items:center;gap:8px;box-sizing:border-box;width:calc(100% + 16px);min-height:40px;margin:-8px;padding:6px 8px 6px 6px;border:0;border-radius:8px;background:none;color:inherit;font:inherit;letter-spacing:inherit;text-align:left;word-break:keep-all;cursor:pointer}
.tsm-ch>.tsm-cf:hover{background:rgba(221,221,219,.08)}.tsm-ch>.tsm-cf:focus-visible{outline:2px solid #F8F8F6;outline-offset:-2px}
.tsm-cf>svg{width:16px;height:16px;flex:none;fill:none;stroke:#A9A9A5;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:rotate .16s}.tsm-cf[aria-expanded="true"]>svg{rotate:90deg}
.tsm-cf>span:first-of-type{min-width:0}.tsm-cf>span:first-of-type:not(:last-child){flex:none;max-width:70%}.tsm-cf>span:not(:first-of-type),.tsm-cf>small{flex-shrink:99;min-width:0}.tsm-cf>span:not(:first-of-type),.tsm-cf>small{margin-left:auto;text-align:right}
@media screen{.tsm-cs>:not(.tsm-ch){display:none!important}}.tsm-cs>.tsm-ch{margin-bottom:0!important}main>.tsm-cs+.tsm-cs,#stdBody>.tsm-cs+.tsm-cs{margin-top:-12px}.cols2:has(>.tsm-cs){grid-template-columns:minmax(0,1fr)}
.tsm-ca{display:flex;justify-content:flex-end;margin:-8px 0 -14px}.side>.tsm-ca{margin:0 0 6px}.tsm-ca button{min-height:36px;padding:0 10px;border:0;border-radius:8px;background:none;color:#C9C9C6;font:inherit;font-size:14px;font-weight:600;cursor:pointer}.tsm-ca button:hover{background:rgba(221,221,219,.09);color:#fff}.tsm-ca button:focus-visible{outline:2px solid #F8F8F6;outline-offset:-2px}
@media (pointer:coarse){.tsm-ch>.tsm-cf,.tsm-ca button{min-height:44px}}@media print{.tsm-ca,.tsm-cf>svg{display:none}}@media (prefers-reduced-motion:reduce){.tsm-cf>svg{transition:none}}`;
  { const KEY = 'taestep:fold:' + cur + ':in'; let mem = {}; try { mem = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { } const put = () => { try { localStorage.setItem(KEY, JSON.stringify(mem)); } catch (e) { } };
    const set = (el, op) => { el.classList.toggle('tsm-cs', !op); el.tsmB.setAttribute('aria-expanded', op); if (!op) el.querySelectorAll('video').forEach(v => v.pause()); };
    window.TSCards = L => { L = L.filter(x => x.el && x.head); if (L.length < 2) return; let all = null;
      const label = () => { if (all) all.textContent = L.some(x => x.el.classList.contains('tsm-cs')) ? '모두 펼치기' : '모두 접기'; }, keep = (x, op) => { set(x.el, op); if (x.k) mem[x.k] = op ? 1 : 0; };
      L.forEach(x => { if (x.el.tsmB) return; const b = document.createElement('button'), sp = document.createElement('span'), h = x.head; b.type = 'button'; b.className = 'tsm-cf'; b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
        while (h.firstChild && !(/^(SMALL|SPAN)$/.test(h.firstChild.nodeName) && sp.childNodes.length)) sp.append(h.firstChild);
        b.append(sp, ...h.childNodes); h.append(b); h.classList.add('tsm-ch'); x.el.tsmB = b;
        if (x.st) { const m = document.createElement('small'); m.textContent = x.st; b.append(m); }
        set(x.el, x.k && x.k in mem ? !!mem[x.k] : !x.shut); b.onclick = e => { e.stopPropagation(); keep(x, x.el.classList.contains('tsm-cs')); put(); label(); }; });
      if (L.length > 3) { const w = document.createElement('div'); w.className = 'tsm-ca'; all = document.createElement('button'); all.type = 'button'; w.append(all); L[0].el.before(w); all.onclick = () => { const op = L.some(x => x.el.classList.contains('tsm-cs')); L.forEach(x => keep(x, op)); put(); label(); }; label(); } };
    /* 바로 가기로 접힌 묶음 안을 찾아갈 때: 펼치고(기억은 바꾸지 않음) 그 자리를 돌려준다 */
    window.TSCards.show = el => { const c = el && el.closest('.tsm-cs'); if (c) set(c, true); return el; }; }
  const st2 = document.createElement('style'); st2.textContent = inCss + popCss + cardCss; document.head.appendChild(st2);
  /* 휴대전화(2026-12-25): 메뉴 칸을 눌러 담지 않는다 — 칸마다 40px 넘게 두고 옆으로 민다. 지금 있는 칸이 보이게 맞추고, 더 있으면 오른쪽 끝을 흐리게 */
  const st3 = document.createElement('style'); st3.textContent = `.ts-notice{box-sizing:border-box!important;width:min(100%,520px)!important;max-width:520px!important;margin:clamp(40px,16vh,180px) auto 0!important;padding:32px 28px!important;text-align:center!important;border-radius:8px!important}.ts-notice h2,.ts-notice h3{font-size:20px!important;line-height:1.35;margin:0 0 10px!important;justify-content:center}.ts-notice p{font-size:15px;line-height:1.6;word-break:keep-all}.ts-notice .row{justify-content:center;flex-wrap:wrap}.ts-notice .btn{min-height:40px;display:inline-flex;align-items:center;justify-content:center;vertical-align:middle}@media (max-width:599px){.ts-notice{margin-top:32px!important;padding:26px 18px!important}}
@media (pointer:coarse){.tsm a,.tsm-all{min-height:40px}.tsm a{min-width:40px;justify-content:center;box-sizing:border-box}.hm-mode button{min-height:40px}}
@media (max-width:599px){html.is-admin .tsm a{flex:none;min-height:40px;padding:0 13px}html .tsm .tsm-all{min-width:40px;min-height:40px;padding:0;justify-content:center}html.is-admin .tsm{scroll-behavior:auto;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}
.tsm.more{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 34px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 34px),transparent)}html.is-admin .tsm .tsm-all{position:sticky;left:0;z-index:1;background:#29292A;box-shadow:-8px 0 0 #29292A,8px 0 10px -6px rgba(0,0,0,.7)}}`; document.head.appendChild(st3);
  const st4 = document.createElement('style'); st4.textContent = `/* 계기판(2026-12-25 사용자 요청): 메인의 눈금 링을 다른 화면에도 — ① 머리줄 아래 눈금자와 지금 메뉴를 가리키는 주황 표시 ② 실제 비율이 있는 칸의 계기(TSDial) ③ 불러오는 중 · 안내 화면의 링. 무채색 + 주황 하나, 뜻 없는 숫자는 넣지 않는다 */
.ts-rule{position:absolute;left:0;right:0;bottom:0;height:5px;pointer-events:none;background:repeating-linear-gradient(90deg,rgba(255,255,255,.2) 0 1px,transparent 1px 10px) 0 100%/100% 3px no-repeat,repeating-linear-gradient(90deg,rgba(255,255,255,.34) 0 1px,transparent 1px 50px) 0 100%/100% 5px no-repeat}
.ts-rule i{position:absolute;left:0;bottom:0;height:3px;width:0;background:#F0863A;transition:transform .35s cubic-bezier(.2,.8,.2,1),width .35s}
.ts-dial{display:block;flex:none;overflow:visible;fill:none}.ts-dial .t{stroke:rgba(255,255,255,.26);stroke-width:2}.ts-dial .o{stroke:#F0863A;stroke-width:2.6}.ts-dial .r{stroke:rgba(255,255,255,.14);stroke-width:1.5}.ts-dial .n{stroke:#F0863A;stroke-width:5}
.ts-has-dial{position:relative;padding-right:104px!important}.ts-has-dial>.ts-dial{position:absolute;right:16px;top:50%;margin-top:-38px;width:76px;height:76px}
.ts-wait{display:flex!important;align-items:center;gap:14px;margin:clamp(40px,16vh,180px) auto 0!important;width:max-content;max-width:100%}.ts-wait .ts-dial{width:44px;height:44px}
.ts-notice::before,.acc-box::before{content:'';display:block;width:64px;height:64px;margin:0 auto 14px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' fill='none'%3E%3Cpath stroke='%23fff' stroke-opacity='.34' stroke-width='1.6' d='M50.0 8.0L50.0 2.0M55.5 8.4L56.3 2.4M60.9 9.4L62.4 3.6M66.1 11.2L68.4 5.7M71.0 13.6L74.0 8.4M75.6 16.7L79.2 11.9M79.7 20.3L83.9 16.1M83.3 24.4L88.1 20.8M86.4 29.0L91.6 26.0M88.8 33.9L94.3 31.6M90.6 39.1L96.4 37.6M91.6 44.5L97.6 43.7M92.0 50.0L98.0 50.0M91.6 55.5L97.6 56.3M90.6 60.9L96.4 62.4M88.8 66.1L94.3 68.4M86.4 71.0L91.6 74.0M83.3 75.6L88.1 79.2M79.7 79.7L83.9 83.9M75.6 83.3L79.2 88.1M71.0 86.4L74.0 91.6M66.1 88.8L68.4 94.3M60.9 90.6L62.4 96.4M55.5 91.6L56.3 97.6M50.0 92.0L50.0 98.0M44.5 91.6L43.7 97.6M39.1 90.6L37.6 96.4M33.9 88.8L31.6 94.3M29.0 86.4L26.0 91.6M24.4 83.3L20.8 88.1M20.3 79.7L16.1 83.9M16.7 75.6L11.9 79.2M13.6 71.0L8.4 74.0M11.2 66.1L5.7 68.4M9.4 60.9L3.6 62.4M8.4 55.5L2.4 56.3M8.0 50.0L2.0 50.0M8.4 44.5L2.4 43.7M9.4 39.1L3.6 37.6M11.2 33.9L5.7 31.6M13.6 29.0L8.4 26.0M16.7 24.4L11.9 20.8M20.3 20.3L16.1 16.1M24.4 16.7L20.8 11.9M29.0 13.6L26.0 8.4M33.9 11.2L31.6 5.7M39.1 9.4L37.6 3.6M44.5 8.4L43.7 2.4'/%3E%3Cpath stroke='%23F0863A' stroke-width='3' d='M50 14A36 36 0 0 1 81.2 32'/%3E%3Cpath stroke='%23fff' stroke-opacity='.3' stroke-width='3' d='M18.8 68A36 36 0 0 1 14 50'/%3E%3Crect x='36' y='47' width='28' height='21' rx='3' stroke='%23E4E4E0' stroke-width='3'/%3E%3Cpath d='M42 47v-7a8 8 0 0 1 16 0v7' stroke='%23E4E4E0' stroke-width='3'/%3E%3C/svg%3E") center/contain no-repeat}
@media (prefers-reduced-motion:no-preference){.ts-wait .ts-dial .s{animation:tsDialSpin 1.6s linear infinite;transform-origin:50px 50px}.ts-dial .o{animation:tsDialOn .7s cubic-bezier(.2,.8,.2,1) both;transform-origin:50px 50px}}
@keyframes tsDialSpin{to{transform:rotate(360deg)}}@keyframes tsDialOn{from{opacity:0;transform:rotate(-70deg)}}
@media (max-width:1240px){.ts-has-dial{padding-right:82px!important}.ts-has-dial>.ts-dial{width:58px;height:58px;margin-top:-29px;right:14px}}
@media (max-width:420px){.ts-has-dial{padding-right:14px!important}.ts-has-dial>.ts-dial{top:12px;right:10px;margin:0;width:40px;height:40px}}
`; document.head.appendChild(st4);
  /* 계기: 눈금 60칸 가운데 값만큼 주황. 값은 화면이 계산한 실제 비율(0~100)만 받는다. p 가 null 이면 불러오는 중 */
  const tick = (i, a, b) => { const t = (i * 6 - 90) * Math.PI / 180, f = r => (50 + r * Math.cos(t)).toFixed(1) + ' ' + (50 + r * Math.sin(t)).toFixed(1); return `M${f(a)}L${f(b)}`; };
  window.TSDial = p => { const wait = p === null, v = wait ? 9 : Math.max(0, Math.min(100, +p || 0)), k = wait ? 9 : v > 0 ? Math.max(1, Math.round(v * .6)) : 0; let on = '', off = '';
    for (let i = 0; i < 60; i++) if (i < k) on += tick(i, 37, 48); else off += tick(i, i % 15 ? 41 : 37, 48);
    return `<svg class="ts-dial" viewBox="0 0 100 100" aria-hidden="true"><path class="t" d="${off}"/><circle class="r" cx="50" cy="50" r="30"/>${on ? `<path class="${wait ? 'o s' : 'o'}" d="${on}"/>` : ''}</svg>`; };
  /* 메뉴 상징 = 메인과 같은 입체 미니어처(tools/hub-mini/make.py). 그림을 고치면 판 이름(-b, -c)을 올리고 index.html · sw.js 도 함께 바꾼다 */
  const MINI = { home: 'home-t', deck: 'deck-t', drone: 'drone-t', library: 'library-t', skin: 'skins-t', indoor: 'indoor-t', ictc: 'ictc-t', manual: 'manual-a', doc: 'doc-t', send: 'send-t', meet: 'note-t' };
  const mini = (k, lazy) => `<img src="ts/art/mini-${MINI[k]}.webp" alt="" width="224" height="224" decoding="async" draggable="false"${lazy ? ' loading="lazy"' : ''}>`;
  /* 누르는 순간의 반응(4회차): 살짝 눌리고 한 단계 밝아진다. 지금 화면 · 고른 칸(흰 바탕)은 한 단계 어두워진다 */
  const st7 = document.createElement('style'); st7.textContent = `.tsm a,.tsm button,.tsm-it,.tsm-x{-webkit-tap-highlight-color:transparent;transition:background .15s,color .15s,scale .16s cubic-bezier(.2,.8,.2,1)}
.tsm a:active,.tsm button:active{background:rgba(221,221,219,.3);color:#fff;scale:.94;transition-duration:.05s}
.tsm-side .tsm-it:active{background:rgba(221,221,219,.22);scale:.985;transition-duration:.05s}.tsm-side .tsm-x:active{background:rgba(221,221,219,.3);scale:.9;transition-duration:.05s}
html .tsm .tsm-all.tsm-all:active{background:#565655}
.tsm a.on:active,.tsm-side .tsm-it.on:active{background:#D6D6D2;color:#121314}
html body .hm-row:not(.on):active,html nav.side a:not([aria-current="page"]):active,html nav.side button:not(.on):active,html nav.tabs button:not(.on):not([aria-selected=true]):active{background:rgba(221,221,219,.22);transition-duration:.05s}
@media (prefers-reduced-motion:reduce){.tsm a:active,.tsm button:active,.tsm-side .tsm-it:active,.tsm-side .tsm-x:active{scale:none}}`;
  const st6 = document.createElement('style'); st6.textContent = `.tsm-w{margin-left:auto;flex:none;font-size:14px;font-weight:700;color:#FFA35F;white-space:nowrap}.tsm-it.tsm-go{background:rgba(255,138,61,.14)}.tsm-it.on.tsm-go{background:#F8F8F6}.tsm-it.on .tsm-w{color:#A84A08}.tsm-go em,.tsm-go .tsm-k{display:none}.tsm a.tsm-go{animation:tsmGo .8s ease-in-out infinite alternate}@keyframes tsmGo{to{opacity:.45}}@media (prefers-reduced-motion:reduce){.tsm a.tsm-go{animation:none;opacity:.6}}`; document.head.appendChild(st6); document.head.appendChild(st7);
  /* 지금 칸의 그림 뒤에는 어느 화면 크기든 먹색 판(#1D1E20)을 둔다(2026-12-30 정기 10회차): 그림에 흰 부분이 많아 흰 칸에 바로 얹으면 묻힌다 */
  const st5 = document.createElement('style'); st5.textContent = `.tsm img,.tsm-n img{display:block;height:auto;pointer-events:none;-webkit-user-drag:none;user-select:none}
.tsm a{gap:5px;min-height:32px;padding:0 10px 0 6px}.tsm a i{flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%}.tsm a i img{width:25px}.tsm a.on i{background:#1D1E20}.tsm a.on i img{width:22px}.tsm-all{min-height:32px}
.tsm-it{min-height:58px;gap:14px}.tsm-n{position:relative;width:46px;height:46px;border:1px solid rgba(255,255,255,.16);background:radial-gradient(circle at 50% 30%,#34363A,#17181A 72%);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}.tsm-n img{width:50px;max-width:none;filter:drop-shadow(0 3px 3px rgba(0,0,0,.5));transition:scale .2s cubic-bezier(.2,.8,.2,1)}
.tsm-it.on .tsm-n{background:radial-gradient(circle at 50% 30%,#34363A,#17181A 72%);border:2px solid #F0863A}@media (hover:hover){.tsm-it:hover .tsm-n img{scale:1.12}}.tsm-it:focus-visible .tsm-n img{scale:1.12}
.tsm-k{flex:none;min-width:22px;height:22px;box-sizing:border-box;display:grid;place-items:center;border:1px solid rgba(221,221,219,.26);border-radius:5px;font-size:14px;font-weight:700;color:#9A9A9A}.tsm-it.on .tsm-k{display:none}@media (pointer:coarse){.tsm-k{display:none}.tsm a,.tsm-all{min-height:40px}}
@media (min-width:600px) and (max-width:1679px){.tsm{padding:2px;border-radius:14px;align-items:stretch;gap:1px}.tsm a,html.is-guest .tsm a{flex-direction:column;justify-content:center;gap:0;min-width:46px;min-height:46px;box-sizing:border-box;padding:1px 6px 3px;border-radius:12px;font-size:14px;line-height:1.2}.tsm a i{width:27px;height:27px}.tsm a i img{width:28px}.tsm a.on i{width:36px;height:25px;margin:2px -5px 0;border-radius:8px}.tsm a.on i img{width:25px}.tsm .tsm-all{min-width:42px;min-height:46px;padding:0 9px;justify-content:center;border-radius:12px}.tsm .tsm-all span{display:none}header.top .tsm{margin:-4px 0}.hm-top .tsm a,html.is-guest .hm-top .tsm a,.hm-top .tsm .tsm-all{min-height:42px;padding-top:0;padding-bottom:1px}.hm-top .tsm a i{height:25px}.hm-top .tsm a i img{width:26px}.hm-top .tsm a.on i{height:23px}.hm-top .tsm a.on i img{width:23px}.hm-top .btn{flex:none}}
@media (min-width:981px) and (max-width:1200px){html .hm-top .hm-search{flex:1 1 90px;min-width:90px;width:auto}html .hm-top .hm-search .kb,html .hm-top .hm-search kbd{display:none}html .hm-top{gap:8px}}
@media (max-width:599px){.tsm{border-radius:16px;align-items:stretch}html .tsm a,html.is-admin .tsm a,html.is-guest .tsm a{flex:none;flex-direction:column;justify-content:center;gap:1px;min-width:52px;min-height:54px;padding:3px 6px 4px;border-radius:12px;font-size:14px;line-height:1.25}.tsm a i{width:32px;height:32px}.tsm a i img{width:32px}.tsm a.on i{width:42px;margin:0 -5px;border-radius:8px}.tsm a.on i img{width:30px}html .tsm .tsm-all{min-height:54px;border-radius:12px}}
@media (prefers-reduced-motion:reduce){.tsm-n img{transition:none}}
/* 접히는 묶음 제목 */
nav.side [data-folded]{display:none!important}nav.side.tsm-drag a[data-box][data-folded]{display:flex!important}
html nav.side .tsm-fold{display:flex;align-items:center;gap:6px;width:100%;min-height:38px;margin:8px 0 0;padding:0 10px;border:0;border-radius:8px;background:none;color:#C9C9C6;font-family:inherit;font-size:14px;font-weight:700;letter-spacing:.02em;text-align:left;cursor:pointer;flex:none}
html nav.side .tsm-fold:hover{background:rgba(221,221,219,.09);color:#fff}html nav.side .tsm-fold:focus-visible{outline:2px solid #E2E2E0;outline-offset:-2px}
.tsm-fold svg{width:16px;height:16px;flex:none;fill:none;stroke:#A9A9A5;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:rotate .16s}.tsm-fold[aria-expanded="true"] svg{rotate:90deg}
.tsm-fold small{margin-left:auto;font-size:14px;font-weight:600;font-variant-numeric:tabular-nums;color:#A9A9A5}.tsm-fold small.bad{min-width:22px;box-sizing:border-box;padding:1px 7px;border-radius:999px;text-align:center;background:rgba(255,122,112,.16);color:#FFA79F}.tsm-fold small:empty{display:none}
html nav.side .tsm-fold.here{color:#fff;box-shadow:inset 3px 0 0 #F0863A}
@media (pointer:coarse){html nav.side .tsm-fold{min-height:44px}}
@media (max-width:860px){html nav.side .tsm-fold{width:auto;margin:0;min-height:40px;background:rgba(255,255,255,.06)}html nav.side .tsm-fold.first,html nav.side .tsm-fold.none{display:none}}
@media (min-width:861px) and (max-width:900px){html body nav.side#nav[aria-label="문서함"] .tsm-fold{width:auto;margin:0;background:rgba(255,255,255,.06)}html body nav.side#nav[aria-label="문서함"] .tsm-fold:is(.first,.none){display:none}}
@media (prefers-reduced-motion:reduce){.tsm-fold svg{transition:none}}
/* 6회차: 가로 안쪽 메뉴의 끝 흐림 */
.tsm-or{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent)}.tsm-ol{-webkit-mask-image:linear-gradient(270deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(270deg,#000 calc(100% - 40px),transparent)}.tsm-ol.tsm-or{-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent)}
/* 5회차: 위쪽 줄의 짧은 이름(교안 · 센터 …)을 정식 이름 옆에 나란히 — 같은 메뉴인 것을 이름으로 알 수 있게 */
.tsm-sn{margin-left:5px;font-style:normal;font-size:14px;font-weight:600;letter-spacing:0;color:#C2C2C2;white-space:nowrap}.tsm-it.on .tsm-sn{color:#4A4A48}@media (max-width:389px){.tsm-go .tsm-sn{display:none}}
.tsm-dim,.tsm-pan{touch-action:none}.tsm-ls{touch-action:pan-y;overscroll-behavior:contain}.tsm-ls:not(.long){touch-action:none}
/* 낮은 화면(노트북 1366×768 · 1280×800 등): 전체 메뉴 판의 줄 높이를 줄여 메뉴가 스크롤 없이 다 보이게 한다(2026-12-25 — 768 높이에서 FILE SEND · MEETING NOTE 가 아래로 숨었다) */
@media (max-height:820px){.tsm-ls{padding:6px 10px 8px}.tsm-gt{margin:10px 10px 3px}.tsm-it{min-height:54px;padding:4px 10px}.tsm-n{width:44px;height:44px}.tsm-n img{width:48px}}
@media (max-height:740px){.tsm-it{min-height:50px;padding:3px 10px}.tsm-n{width:42px;height:42px}.tsm-n img{width:46px}.tsm-tx small{line-height:1.3}}
/* 묶음 접었다 펼치기 */
.tsm-ls .tsm-gt{display:flex;align-items:center;gap:6px;width:100%;min-height:40px;box-sizing:border-box;margin:6px 0 2px;padding:0 10px 0 6px;border:0;border-radius:8px;background:none;color:#C9C9C6;font-family:inherit;font-size:14px;font-weight:700;letter-spacing:.02em;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent}.tsm-ls .tsm-gt:hover{background:rgba(221,221,219,.09);color:#fff}.tsm-ls .tsm-gt:active{background:rgba(221,221,219,.22)}.tsm-ls .tsm-gt:focus-visible{outline:2px solid #E2E2E0;outline-offset:-2px}
.tsm-gt svg{width:16px;height:16px;flex:none;fill:none;stroke:#A9A9A5;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:rotate .16s}.tsm-gt[aria-expanded="true"] svg{rotate:90deg}.tsm-gt span{flex:none}.tsm-gt small{margin-left:auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:14px;font-weight:500;letter-spacing:0;color:#B0B0B0}.tsm-gt small:empty{display:none}
.tsm-ls .tsm-gt[aria-expanded="false"]{background:rgba(255,255,255,.05)}.tsm-ls .tsm-gt.here{color:#fff;box-shadow:inset 3px 0 0 #F0863A}.tsm-ls .tsm-gt.solo{cursor:default;background:none;padding-left:10px}.tsm-gt.solo svg{display:none}.tsm-grp.shut .tsm-it{display:none!important}
@media (pointer:coarse){.tsm-ls .tsm-gt:not(.solo){min-height:44px}}@media (max-height:820px) and (pointer:fine){.tsm-ls .tsm-gt{min-height:34px;margin:4px 0 1px}.tsm-ls .tsm-it{min-height:52px;padding-top:3px;padding-bottom:3px}}@media (prefers-reduced-motion:reduce){.tsm-gt svg{transition:none}}
/* 그래도 다 안 들어가는 화면(휴대전화 가로 등): 아래에 더 있다는 것을 아래 줄에 알린다 */
/* 칸 사이 간격 한 벌(2026-12-29 정기 9회차 · 고퀄리티): 메뉴끼리 · 접힌 묶음끼리 4px, 펼친 묶음 뒤에서는 넓게 — 올림 · 초점 · 흰 「지금 화면」 칸이 옆 칸에 붙지 않고, 묶음이 덩어리로 읽힌다 */
html .tsm-ls .tsm-gt{margin:4px 0 0}html .tsm-ls .tsm-it{margin:4px 0 0}html .tsm-ls .tsm-grp:first-child>.tsm-it:first-child{margin-top:0}html .tsm-ls .tsm-grp:not(.shut)+.tsm-grp>.tsm-gt{margin-top:12px}
@media (max-height:820px){html .tsm-ls .tsm-grp:not(.shut)+.tsm-grp>.tsm-gt{margin-top:8px}}
/* 모두 펼쳤을 때 낮은 화면에서도 스크롤 없이 한눈에: 간격 2px · 칸 높이 2px 줄임 */
@media (max-height:900px){html .tsm-ls:not(:has(.tsm-grp.shut)) .tsm-it{margin-top:2px;min-height:58px;padding-top:3px;padding-bottom:3px}html .tsm-ls:not(:has(.tsm-grp.shut)) .tsm-grp+.tsm-grp>.tsm-gt{margin-top:6px}}
@media (max-height:820px){html .tsm-ls:not(:has(.tsm-grp.shut)) .tsm-it{min-height:48px;padding-top:2px;padding-bottom:2px}html .tsm-ls:not(:has(.tsm-grp.shut)) .tsm-grp+.tsm-grp>.tsm-gt{margin-top:4px}}
.tsm-ls.more+.tsm-ft{display:block;border-top-color:rgba(221,221,219,.34)}.tsm-ls.more+.tsm-ft::before{content:'↓ 아래에 메뉴가 더 있습니다 · ';color:#F8F8F6;font-weight:700}
@media (pointer:coarse){.tsm-ls.more+.tsm-ft{font-size:0}.tsm-ls.more+.tsm-ft::before{content:'↓ 아래에 메뉴가 더 있습니다';font-size:14px}}`; document.head.appendChild(st5);
  /* 메뉴 줄 자리 고정(2026-12-29 정기 8회차 · 보편적): 넓은 화면에서는 어느 화면이든 아래로 내려도 메뉴 줄이 위에 남고, 화면을 옮겨도 같은 자리에 있다.
     전에는 드론 · 지도 · 센터만 메뉴가 함께 사라졌다. 위에 붙는 다른 줄(센터 탭 · 드론 왼쪽 메뉴 등)은 머리줄 높이(--tsmh)만큼 아래에 붙는다. 휴대폰 · 낮은 화면은 자리가 아까워 전처럼 함께 올라간다 */
  if (/^(drone|doc|indoor|ictc|send|library|skin|manual)$/.test(cur)) { const R = document.documentElement, H = document.querySelector('header.top'), st8 = document.createElement('style'); R.classList.add('tsm-pg'); st8.textContent = `@media screen and (min-width:901px) and (min-height:521px){html.tsm-pg{scroll-padding-top:calc(var(--tsmh,65px) + 10px)}html.tsm-pg:not(.field) header.top{position:sticky;top:0;z-index:20;padding:10px max(18px,env(safe-area-inset-right,0px)) 10px max(18px,env(safe-area-inset-left,0px))}
html.tsm-pg :is(#alertsCard,#pointCard){scroll-margin-top:0}
html.tsm-pg nav.tabs,html.tsm-pg[data-tsm=drone] nav.side,html.tsm-pg .stdbar{top:var(--tsmh,65px)}html.tsm-pg[data-tsm=drone] nav.side{min-height:calc(100vh - var(--tsmh,65px))}}
/* 좁은 · 낮은 화면(2026-12-30 정기 11회차 · 완성도): 메뉴 줄이 화면마다 왼쪽 16~20 · 위 2~12px 로 달라 메뉴를 옮길 때 흔들리고, 다음 줄의 제목이 메뉴에 붙었다. 일곱 화면 모두 왼쪽 16 · 위 8px, 다음 줄과 10px */
@media screen and (max-width:900px),screen and (max-height:520px){html.tsm-pg:not(.field) header.top{padding:8px max(16px,env(safe-area-inset-right,0px)) 8px max(16px,env(safe-area-inset-left,0px));row-gap:10px}html.tsm-pg:not(.field) header.top>:has(>.tsm){row-gap:10px}html.tsm-pg:not(.field) header.top .tsm{margin:0}html.tsm-pg header.top>.sp:last-child{display:none}}
/* 메뉴 줄에 칸이 없는 화면(매뉴얼)에서는 [메뉴] 단추가 「지금 여기」(2026-12-31 정기 13회차 · 보편적 — 휴대폰 앱의 「더보기」와 같은 방식) */
html .tsm .tsm-all.on.on{background:#F8F8F6;color:#121314}html .tsm .tsm-all.on.on:hover,html .tsm .tsm-all.on.on[aria-expanded="true"]{background:#E6E6E2}html .tsm .tsm-all.on.on:active{background:#D6D6D2}`; document.head.appendChild(st8); R.dataset.tsm = cur;
    /* 이 파일을 <head> 에서 부르는 화면은 아직 머리줄이 없다 — 놓일 때(put) 잰다 */
    let seen0 = 0; const watch = h => { if (seen0 || !h || !window.ResizeObserver) return; seen0 = 1; new ResizeObserver(() => R.style.setProperty('--tsmh', h.offsetHeight + 'px')).observe(h); }; watch(H); window.TSMenuWatch = watch; }
  /* 메뉴 다시 짜기(2026-12-31 사용자 요청 「직관적이고 이해하기 쉽게, 단순하지만 고급스럽게」)
     · 위쪽 줄 = 글자만. 작은 그림 아홉 개가 뭉쳐 읽히지 않았다. 그림은 크게 보이는 전체 메뉴에만 둔다. 지금 화면 = 흰 글자 + 주황 밑줄 하나
     · 휴대전화 = [≡ 지금 화면] 단추 하나. 옆으로 밀어 찾지 않고, 눌러서 전체 메뉴를 한눈에 본다. 같은 말이던 화면 제목 줄을 없앴다
     · 전체 메뉴 = 넓은 화면은 위에서 내려오는 한 장(묶음 = 세로 칸), 휴대전화는 왼쪽 판. 접지 않는다. 우리말 이름 먼저, 정식 이름은 작게
     · 순서 · 칸 수 · 주소는 그대로 */
  /* 이 기기에 관리자로 들어온 기록이 있으면 확인을 기다리지 않고 관리자 메뉴 모양으로 먼저 그린다(2027-01-01 정기 24회차) — 전에는 네 칸이었다가 아홉 칸으로 늘며 밀렸다. 보이는 것만 먼저일 뿐, 화면을 여는 권한은 각 화면의 access.js 가 전처럼 확인한다 */
  try { if (localStorage.getItem('taestep:admin')) document.documentElement.classList.add('tsm-adm'); } catch (e) { }
  const st9 = document.createElement('style'); st9.textContent = `html .ts-rule.ts-rule{display:none}html.tsm-adm:not(.is-guest) .tsm a[data-adm]{display:inline-flex}
html .tsm.t2.t2{align-items:center;gap:2px;margin:0;padding:0;border:0;border-radius:0;background:none}
html .tsm.t2.t2 a,html .tsm.t2.t2 .tsm-all{position:relative;flex:none;flex-direction:row;justify-content:center;gap:0;box-sizing:border-box;min-width:40px;min-height:44px;padding:0 11px;border-radius:8px;background:none;color:#BDBDB9;font-size:15px;font-weight:600;line-height:1}
html .tsm.t2.t2 .tsm-all{gap:8px;margin-right:6px;padding:0 12px;color:#F2F2F0;background:rgba(255,255,255,.07)}html .tsm.t2.t2 .tsm-all svg{width:18px;height:18px}html .tsm.t2.t2 .tsm-all span,html .tsm.t2.t2 .tsm-now{display:none}
@media (hover:hover){html .tsm.t2.t2 a:hover{color:#fff;background:rgba(255,255,255,.07)}html .tsm.t2.t2 .tsm-all:hover{background:rgba(255,255,255,.14)}}html .tsm.t2.t2 .tsm-all[aria-expanded="true"]{background:rgba(255,255,255,.14)}
html .tsm.t2.t2 a:active,html .tsm.t2.t2 .tsm-all:active{background:rgba(255,255,255,.2)}html .tsm.t2.t2 a.on{color:#fff;font-weight:700}html .tsm.t2.t2 a.on::after,html .tsm.t2.t2 .tsm-all.on::after{content:'';position:absolute;left:11px;right:11px;bottom:3px;height:3px;border-radius:2px;background:#F0863A}html .tsm.t2.t2 a.tsm-go{color:#FFA35F}
html .tsm.t2.t2 .tsm-all.on.on .tsm-now{display:inline;font-weight:700}
@media (min-width:1440px){html .tsm.t2.t2 a{padding:0 14px;font-size:16px}html .tsm.t2.t2 a.on::after{left:14px;right:14px}html.tsm-pg .tsm.t2.t2 .tsm-all:not(.on) span{display:inline;font-size:16px}}
@media (max-width:1599px){html .hm-top .tsm.t2.t2 a{padding:0 8px;font-size:15px}html .hm-top .tsm.t2.t2 a.on::after{left:8px;right:8px}}
@media (min-width:901px) and (max-width:1365px){html[data-tsm=drone] header.top h1 .sub{display:none}}@media (min-width:901px) and (max-width:1200px){html[data-tsm=drone] header.top h1{display:none}}
@media (min-width:701px) and (max-width:1080px){html .tsm.t2.t2 a{padding:0 8px}html .tsm.t2.t2 a.on::after{left:8px;right:8px}}
@media (max-width:700px){html:is(.is-admin,.tsm-adm:not(.is-guest)) .tsm.t2.t2{display:inline-flex;flex:none;width:auto;max-width:none;overflow:visible;-webkit-mask-image:none;mask-image:none}html:is(.is-admin,.tsm-adm:not(.is-guest)) .tsm.t2.t2 a{display:none}html:is(.is-admin,.tsm-adm:not(.is-guest)) .tsm.t2.t2 .tsm-all{position:relative;margin:0;box-shadow:none;background:rgba(255,255,255,.08)}html:is(.is-admin,.tsm-adm:not(.is-guest)) .tsm.t2.t2 .tsm-now{display:inline;font-size:17px;font-weight:700;color:#fff}html:is(.is-admin,.tsm-adm:not(.is-guest)) .tsm.t2.t2 .tsm-all.on::after{display:none}
html.is-guest .tsm.t2.t2 .tsm-all{padding:0 11px}html.is-guest .tsm.t2.t2 a{padding:0 9px}
html.tsm-pg:is(.is-admin,.tsm-adm:not(.is-guest)):not(.field) header.top>:has(>.tsm){flex:0 0 auto;width:auto;max-width:none}html.tsm-pg:is(.is-admin,.tsm-adm:not(.is-guest)):not(.field) header.top :has(>.tsm)>:is(h1,.tag){position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
html:is(.is-admin,.tsm-adm:not(.is-guest)) .hm-top.hm-top .tsm.t2.t2{order:-1}html:is(.is-admin,.tsm-adm:not(.is-guest)) .hm-top.hm-top .brand{display:none}}
/* 휴대전화 머리줄: [≡ 지금 화면] 옆에 그 화면의 단추를 바로 붙여 한 줄을 아낀다 */
@media (max-width:700px){html.tsm-pg:is(.is-admin,.tsm-adm:not(.is-guest)):not(.field) header.top{gap:8px;justify-content:flex-start}html[data-tsm=drone]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top .tools,html[data-tsm=indoor]:is(.is-admin,.tsm-adm:not(.is-guest)):not(.field) header.top .htools{display:contents}
html[data-tsm=drone]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top #saveState{order:1;flex:1 1 90px;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-align:right}html[data-tsm=drone]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top #saveBtn{order:2;min-height:44px;padding:0 16px}html[data-tsm=drone]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top :is(.switch,#xlsxBtn,#modeSw){order:3}
html[data-tsm=ictc]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top .tools,html[data-tsm=send]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top .dev{margin-left:auto}
html[data-tsm=doc]:is(.is-admin,.tsm-adm:not(.is-guest)):not(.field) header.top .tsm.t2{grid-column:1;grid-row:1}html[data-tsm=doc]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top :is(#palBtn,label.btn){grid-row:1}
html[data-tsm=library]:is(.is-admin,.tsm-adm:not(.is-guest)) header.top .btn{flex:1 1 90px;padding:0 6px;white-space:nowrap}}
/* 화면 이름이 메뉴 글자 바로 옆에 붙어 메뉴의 한 칸처럼 보이지 않게(2027-01-01 정기 24회차): 사이에 세로선 하나. 휴대전화 게스트는 메뉴 줄에 지금 화면이 이미 표시되므로 이름을 뺀다 */
@media (min-width:901px){html .tsm.t2.t2+h1{margin-left:8px;padding-left:18px;box-shadow:inset 1px 0 0 rgba(255,255,255,.22)}}@media (min-width:701px) and (max-width:900px){html.is-guest:not([data-tsm=doc],[data-tsm=send]) .tsm.t2.t2+h1{margin-left:8px;padding-left:16px;box-shadow:inset 1px 0 0 rgba(255,255,255,.22)}}
@media (max-width:700px){html.is-guest header.top .tsm.t2.t2+h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
/* 안쪽 메뉴(센터 탭)가 한 줄에 다 들어갈 때 */
nav.tabs.tsm-flat>.tsm-fold{display:none!important}nav.tabs.tsm-flat>.tsm-fold+button{margin-left:17px!important}nav.tabs.tsm-flat>.tsm-fold+button::before{content:'';position:absolute;left:-10px;top:12px;bottom:12px;width:1px;background:rgba(255,255,255,.18)}
/* 전체 메뉴 */
html .tsm-side.t2 .tsm-pan{background:#18191A;border-color:rgba(255,255,255,.12)}html .t2 .tsm-hd{height:60px;border-bottom-color:rgba(255,255,255,.1)}html .t2 .tsm-hd b{font-size:18px;font-weight:700;letter-spacing:0}html .t2 .tsm-x{width:44px;height:44px}html .t2 .tsm-x svg{width:20px;height:20px}
html .t2 .tsm-ls .tsm-gt.tsm-gt{display:block;min-height:0;margin:0;padding:18px 12px 6px;font-size:14px;font-weight:600;letter-spacing:0;color:#A9A9A5;background:none;cursor:default}
html .t2 .tsm-ls .tsm-it.tsm-it{position:relative;min-height:58px;margin:0;padding:4px 12px;gap:14px;border-radius:10px;color:#F2F2F0}html .t2 .tsm-it.on.on{background:rgba(255,255,255,.08);color:#fff}html .t2 .tsm-it.on.on::before{content:'';position:absolute;left:0;top:14px;bottom:14px;width:3px;border-radius:2px;background:#F0863A}
html .t2 .tsm-it .tsm-n.tsm-n{width:46px;height:46px;border:0;background:none;box-shadow:none}html .t2 .tsm-n.tsm-n img{width:50px}html .t2 .tsm-tx b{font-size:17px;font-weight:700;letter-spacing:0}html .t2 .tsm-tx small,html .t2 .tsm-it.on small{font-size:14px;color:#A9A9A5}html .t2 .tsm-sn.tsm-sn,html .t2 .tsm-it.on .tsm-sn.tsm-sn{margin-left:4px;font-size:14px;font-weight:600;letter-spacing:.02em;color:#8E8E8A}
html .t2 .tsm-it em{font-size:14px;font-weight:600;color:#F0A067}html .t2 .tsm-k.tsm-k{min-width:0;height:auto;border:0;font-size:14px;font-weight:600;color:#7E7E7A}html .t2 .tsm-ft.tsm-ft{font-size:14px;color:#A9A9A5}
@media (max-width:700px){html .tsm-side.t2 .tsm-pan{width:min(360px,92vw)}html .t2 .tsm-ls.tsm-ls{padding:8px 8px 16px}html .t2 .tsm-sn.tsm-sn,html .t2 .tsm-it em{display:none}html .t2 .tsm-ls .tsm-it.tsm-it{min-height:52px;padding:2px 12px}html .t2 .tsm-ls .tsm-gt.tsm-gt{padding:12px 12px 4px}}
@media (max-width:700px) and (max-height:799px){html .t2 .tsm-ls .tsm-it.tsm-it{min-height:44px;padding:0 12px}html .t2 .tsm-it .tsm-n.tsm-n{width:38px;height:38px}html .t2 .tsm-n.tsm-n img{width:42px}html .t2 .tsm-tx small{display:none}html .t2 .tsm-ls .tsm-gt.tsm-gt{padding:10px 12px 2px}html .t2 .tsm-hd{height:50px}html .t2 .tsm-ls.tsm-ls{padding:4px 8px 6px}}
@media (max-width:700px) and (max-height:655px){html .t2 .tsm-hd{height:46px}html .t2 .tsm-ls .tsm-it.tsm-it{min-height:40px;padding:0 12px}html .t2 .tsm-ls .tsm-gt.tsm-gt{padding:6px 12px 0}html .t2 .tsm-ls.tsm-ls{padding:0 8px 4px}}
@media (min-width:701px){html .tsm-side.t2 .tsm-pan{right:0;bottom:auto;width:auto;max-height:100%;border-right:0;border-bottom:1px solid rgba(255,255,255,.14);box-shadow:0 24px 48px -16px rgba(0,0,0,.7);transform:translateY(-14px);opacity:0;transition:transform .22s cubic-bezier(.2,.8,.2,1),opacity .16s}html .tsm-side.t2.open .tsm-pan{transform:none;opacity:1}
html .t2 .tsm-ls.tsm-ls{display:grid;grid-template-columns:minmax(150px,.6fr) repeat(3,minmax(0,1fr));gap:0 20px;align-items:start;width:100%;max-width:1320px;box-sizing:border-box;padding:10px 18px 20px}html .t2 .tsm-hd{padding:0 18px 0 30px;border-bottom:0}html .t2 .tsm-ls .tsm-grp:first-child{padding-top:55px}html .t2 .tsm-ls .tsm-gt.tsm-gt{box-sizing:border-box;height:47px;margin:0 0 8px!important;padding:16px 12px 8px;border-bottom:1px solid rgba(255,255,255,.12);border-radius:0}html .t2 .tsm-ls .tsm-it.tsm-it{min-height:66px}html .t2 .tsm-it .tsm-n.tsm-n{width:54px;height:54px}html .t2 .tsm-n.tsm-n img{width:58px}html .t2 .tsm-ft.tsm-ft{padding:12px 30px;border-top-color:rgba(255,255,255,.1)}
html.is-guest .t2 .tsm-ls.tsm-ls{grid-template-columns:minmax(150px,.5fr) repeat(2,minmax(0,1fr));max-width:900px}}
@media (min-width:701px) and (max-width:1180px){html .t2 .tsm-sn.tsm-sn,html .t2 .tsm-it em{display:none}html .t2 .tsm-ls.tsm-ls{gap:0 10px}}
@media (min-width:701px) and (max-width:900px){html .t2 .tsm-ls.tsm-ls{grid-template-columns:minmax(110px,.6fr) repeat(3,minmax(0,1fr))}html .t2 .tsm-ls .tsm-it.tsm-it{padding:4px 8px;gap:10px}html .t2 .tsm-it .tsm-n.tsm-n{width:44px;height:44px}html .t2 .tsm-n.tsm-n img{width:48px}}
@media (min-width:701px) and (max-width:900px) and (max-height:520px){html .t2 .tsm-tx small{display:none}}
/* 태블릿 세로(2027-01-01 정기 15회차 · 직관적): 휴대폰에도 나오는 「하는 일」 설명이 태블릿에서만 빠져 「지도 · 센터」가 무엇인지 알 수 없었다. 「홈」을 윗줄로 올려 세 칸을 넓히고 설명을 보인다 */
@media (min-width:701px) and (max-width:1080px) and (min-height:521px){html .t2 .tsm-ls.tsm-ls{grid-template-columns:repeat(3,minmax(0,1fr));padding-top:0}html.is-guest .t2 .tsm-ls.tsm-ls{grid-template-columns:repeat(2,minmax(0,1fr))}html .t2 .tsm-ls .tsm-grp:first-child{grid-column:1/-1;padding-top:0}html .t2 .tsm-ls .tsm-grp:first-child .tsm-it{width:fit-content;padding-right:20px}html .t2 .tsm-tx b{word-break:keep-all}html .t2 .tsm-tx small{line-height:1.3;word-break:keep-all;text-wrap:balance}}
@media (min-width:701px) and (max-width:780px) and (min-height:521px){html .t2 .tsm-ls .tsm-it.tsm-it{min-height:76px}html .t2 .tsm-ls .tsm-grp:first-child .tsm-it{min-height:60px}}
@media (min-width:701px) and (max-height:520px){html .t2 .tsm-hd{height:48px}html .t2 .tsm-ls.tsm-ls{padding:0 12px 8px}html .t2 .tsm-ls .tsm-it.tsm-it{min-height:54px}html .t2 .tsm-ls .tsm-gt.tsm-gt{height:37px;margin:0 0 4px!important;padding:8px 12px 6px}html .t2 .tsm-ls .tsm-grp:first-child{padding-top:41px}}
@media (pointer:coarse){html .t2 .tsm-ls.tsm-ls.more+.tsm-ft{font-size:0}html .t2 .tsm-ls.tsm-ls.more+.tsm-ft::before{font-size:14px;font-weight:600}}
/* 17회차: 돋보기 단추가 들어온 뒤 좁아진 머리줄 — 교안 목록은 로고 칸의 빈자리를 검색 칸에 주고(친 글이 안 보였다), 태블릿 자료실은 바로 옆 메뉴에 있는 「스킨」과 겹치는 단추를 빼 [이 주소 복사]가 화면 밖으로 나가지 않게 */
@media (min-width:861px){html body.home .hm-top .hm-search{flex-grow:999}}@media (min-width:861px) and (max-width:1599px){html body.home .hm-top.hm-top .brand{width:auto;margin-right:4px}html body.home .hm-top .hm-search kbd{display:none}}@media (min-width:861px) and (max-width:1199px){html body.home .hm-top.hm-top .brand b{display:none}}
@media (min-width:1280px) and (max-width:1365px){html[data-tsm=indoor]:not(.field) header.top .tag{display:none}}@media (min-width:701px) and (max-width:860px){html[data-tsm=library] header.top a.btn[href="skins.html"]{display:none}}
/* 글쇠 초점 테두리는 칸 안쪽에 — 칸 사이에 틈이 없어 밖으로 그리면 위아래 칸을 덮는다(16회차) */
html .tsm-side.t2 .tsm-ls .tsm-it.tsm-it:focus-visible{outline-offset:-2px}@media (max-width:700px){html .t2 .tsm-ar{display:none}}
@media (prefers-reduced-motion:reduce){html .tsm-side.t2 .tsm-pan{transition:none}}`; document.head.appendChild(st9);
  window.TSMenuList = groups.flatMap(g => g[1]); window.TSMenuCur = cur; window.TSMini = k => mini(k); /* 바로 찾기(ts/find.js)가 쓴다 */
  const here = groups.flatMap(g => g[1]).find(x => x[0] === cur), nav = document.createElement('nav'); nav.className = 'tsm t2'; nav.setAttribute('aria-label', 'TAESTEP 메뉴');
  nav.innerHTML = '<button type="button" class="tsm-all" aria-haspopup="dialog" aria-expanded="false" aria-controls="tsmSide" title="전체 메뉴 — 묶음별로 보기 (글쇠 M)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>메뉴</span>' + (here ? `<b class="tsm-now">${here[1] || here[4]}</b>` : '') + '</button><button type="button" class="tf-go" data-find aria-haspopup="dialog" aria-label="바로 찾기" title="바로 찾기 — 교안 · 메뉴 (Ctrl K)"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>'
    + ['home', 'deck', 'drone', 'doc', 'indoor', 'ictc', 'send', 'library', 'skin'].map(k => groups.flatMap(g => g[1]).find(x => x[0] === k)).map(([k, t, h, adm, nm, ds]) => `<a href="${h}" title="${nm} — ${ds}"${k === cur ? ' class="on" aria-current="page"' : ''}${adm ? ' data-adm' : ''}>${t}</a>`).join('');
  /* 전체 메뉴(왼쪽에서 나오는 판) — 묶음 제목 · 숫자 · 정식 이름 · 하는 일 · 지금 있는 곳 */
  const side = document.createElement('div'); side.className = 'tsm-side t2'; side.id = 'tsmSide'; side.hidden = true;
  side.innerHTML = '<button type="button" class="tsm-dim" tabindex="-1" aria-label="메뉴 닫기"></button><div class="tsm-pan" role="dialog" aria-modal="true" aria-label="TAESTEP 전체 메뉴"><div class="tsm-hd"><b>전체 메뉴</b><button type="button" class="tsm-x" aria-label="메뉴 닫기"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="tsm-ls">'
    + groups.map(([g, l]) => `<div class="tsm-grp"${l.every(x => x[3]) ? ' data-adm' : ''}>${g ? `<h2 class="tsm-gt">${g}</h2>` : ''}`
      + l.map(([k, t, h, adm, nm, ds, n]) => `<a class="tsm-it${k === cur ? ' on' : ''}" href="${h}"${k === cur ? ' aria-current="page"' : ''}${adm ? ' data-adm' : ''}${n ? ` data-n="${n}"` : ''} data-t="${t || nm}"${/^https?:/.test(h) ? ' target="_blank" rel="noopener"' : ''}><span class="tsm-n">${mini(k, 1)}</span><span class="tsm-tx"><b>${k === 'home' ? '홈' : t && !nm.includes(t) ? `${t} <i class="tsm-sn">${nm}</i>` : nm}</b><small>${ds.replace(/ · /g, '\u00a0· ')}</small></span>${k === cur ? '<em>지금 화면</em>' : ''}${n ? `<span class="tsm-k" aria-hidden="true">${n}</span>` : ''}</a>`).join('') + '</div>').join('')
    + '</div><p class="tsm-ft">글쇠 M 열기·닫기 · <span class="tsm-ar">화살표 옮기기 · </span>숫자 1~9 바로 가기</p></div>';
  const bt = nav.querySelector('.tsm-all'), only = !nav.querySelector('a.on') && groups.flatMap(g => g[1]).find(x => x[0] === cur);
  if (here) bt.setAttribute('aria-label', `전체 메뉴 — 지금 화면: ${here[1] || here[4]}`);
  if (only) { bt.classList.add('on'); bt.title = `지금 화면: ${only[4]} — 전체 메뉴에 있습니다 (글쇠 M)`; bt.setAttribute('aria-label', `메뉴 — 지금 화면: ${only[4]}`); }
  /* 전체 메뉴 판: 목록이 판보다 길면 아래 줄에 알린다 */
  const ls = side.querySelector('.tsm-ls'), more = () => { ls.classList.toggle('more', ls.scrollHeight - ls.scrollTop - ls.clientHeight > 8); ls.classList.toggle('long', ls.scrollHeight > ls.clientHeight + 1); };
  /* 묶음은 접지 않는다(2026-12-31 사용자 요청 「직관적이며 이해하기 쉽게」): 전에는 접힌 묶음을 하나씩 펼쳐야 했다. 묶음 이름은 제목으로만 쓰고, 모든 메뉴를 한 화면에 보인다 */
  const can = a => !a.hasAttribute('data-adm') || document.documentElement.classList.contains('is-admin');
  ls.addEventListener('scroll', more, { passive: true }); addEventListener('resize', more);
  const edge = () => { const m = nav.scrollWidth - nav.clientWidth; nav.classList.toggle('more', m > 4 && nav.scrollLeft < m - 4); nav.classList.toggle('less', m > 4 && nav.scrollLeft > 4); };
  const aim = () => { const on = nav.querySelector('a.on'); if (on && nav.scrollWidth > nav.clientWidth + 4) { /* 6회차: 맨 앞 [메뉴] 단추가 떠 있는 자리를 빼고 가운데에 맞춘 뒤, 앞 칸이 단추 밑에 반쯤 걸리지 않게 칸 경계에 맞춘다 */
      const N = nav.getBoundingClientRect().left - nav.scrollLeft, L = [...nav.querySelectorAll('a')].filter(a => a.offsetWidth).map(a => a.getBoundingClientRect()), lead = L[0].left - N, O = on.getBoundingClientRect(), x = O.left - N, m = nav.scrollWidth - nav.clientWidth, want = Math.min(m, x - lead - (nav.clientWidth - lead - O.width) / 2);
      const at = L.map(q => q.left - N - lead).filter(v => v <= Math.max(0, want) + 1).pop() || 0; nav.scrollLeft = x + O.width - at > nav.clientWidth - 30 ? m : at; } edge(); };
  /* 6회차: 안쪽 메뉴가 가로 한 줄일 때(교안 폴더 · 작은 묶음 · 센터 탭) 고른 칸을 보이는 자리로 옮기고, 옆으로 더 있으면 그 끝을 흐리게. 드론 · 문서는 화면에 같은 것이 이미 있다 */
  const lane = () => { const seen = new WeakMap(), all = () => document.querySelectorAll('.hm-nav, #subBar, nav.tabs'), mk = el => { const m = el.scrollWidth - el.clientWidth, h = m > 4 && getComputedStyle(el).flexDirection === 'row'; el.classList.toggle('tsm-ol', h && el.scrollLeft > 4); el.classList.toggle('tsm-or', h && el.scrollLeft < m - 4); };
    const fit = force => all().forEach(el => { if (!el.dataset.lane) { el.dataset.lane = 1; el.addEventListener('scroll', () => mk(el), { passive: true }); } const o = [...el.querySelectorAll('.on, [aria-selected="true"]')].find(x => x.offsetWidth); if (o && el.scrollWidth > el.clientWidth + 4 && getComputedStyle(el).flexDirection === 'row') { const k = o.dataset.f || o.dataset.nav || o.dataset.sub || o.dataset.tab || '-', a = el.getBoundingClientRect(), b = o.getBoundingClientRect(); if (force === true || seen.get(el) !== k) { seen.set(el, k); if (b.left < a.left + 30 || b.right > a.right - 30) el.scrollLeft += b.left - a.left - (a.width - b.width) / 2; } } mk(el); });
    const mo = new MutationObserver(() => fit()); document.querySelectorAll('.hm-nav, nav.tabs').forEach(el => mo.observe(el, { childList: true, subtree: true, attributes: true, attributeFilter: ['aria-selected'] })); addEventListener('resize', () => fit(true)); addEventListener('load', () => fit(true)); addEventListener('hashchange', () => requestAnimationFrame(() => fit(true))); fit(); };
  nav.addEventListener('scroll', edge, { passive: true }); addEventListener('resize', aim); addEventListener('load', () => { aim(); setTimeout(aim, 600); });
  if (window.ResizeObserver) new ResizeObserver(aim).observe(nav);
  const rule = document.createElement('i'); rule.className = 'ts-rule'; rule.setAttribute('aria-hidden', 'true'); rule.appendChild(document.createElement('i'));
  const mark = () => { const h = rule.parentElement; if (!h) return; const on = nav.querySelector('.on'), m = rule.firstChild, H = h.getBoundingClientRect(), N = nav.getBoundingClientRect(), r = on && on.getBoundingClientRect();
    if (!r || r.width < 4 || N.bottom < H.bottom - 26) { m.style.width = '0'; return; } /* 게스트에게 없는 메뉴이거나, 메뉴 줄이 머리줄 맨 아래에 있지 않으면(휴대전화의 여러 줄 머리) 표시하지 않는다 */
    const l = Math.max(r.left, N.left), w = Math.min(r.right, N.right) - l; m.style.width = Math.max(0, w).toFixed(0) + 'px'; m.style.transform = `translateX(${(l - H.left).toFixed(0)}px)`; };
  nav.addEventListener('scroll', mark, { passive: true }); addEventListener('resize', mark); addEventListener('load', () => { mark(); setTimeout(mark, 700); }); if (window.ResizeObserver) new ResizeObserver(mark).observe(nav);
  const dress = () => { const h = nav.closest('header'); if (window.TSMenuWatch) TSMenuWatch(h); if (h && !rule.isConnected) { if (getComputedStyle(h).position === 'static') h.style.position = 'relative'; h.appendChild(rule); mark(); }
    const w = document.querySelector('main > p:only-child, #decks > p:only-child'); if (w && !w.classList.contains('ts-wait') && /^불러오는 중/.test(w.textContent)) { w.classList.add('ts-wait'); w.insertAdjacentHTML('afterbegin', TSDial(null)); } };
  /* 휴대전화의 뒤로 가기 = 메뉴 판만 닫기(브라우저가 지원할 때. 방문 기록은 건드리지 않는다) */
  let cw = null; const unwatch = () => { const w = cw; cw = null; if (w) w.destroy(); };
  const watch = () => { unwatch(); if (!window.CloseWatcher) return; try { cw = new CloseWatcher(); cw.onclose = () => { cw = null; shut(); }; } catch (e) { cw = null; } };
  const shut = back => { if (side.hidden) return; unwatch(); side.classList.remove('open'); bt.setAttribute('aria-expanded', 'false'); setTimeout(() => { if (!side.classList.contains('open')) side.hidden = true; }, 200); if (back !== false) bt.focus(); };
  const open = () => { if (!side.isConnected) document.body.appendChild(side); side.querySelectorAll('img[loading]').forEach(i => { if (can(i.closest('a'))) i.loading = 'eager'; }); /* 접힌 묶음의 그림도 미리 받아, 펼칠 때 빈 동그라미가 보이지 않게 */ side.hidden = false; side.offsetWidth; side.classList.add('open'); bt.setAttribute('aria-expanded', 'true'); const f = shown().find(a => a.classList.contains('on') || a.classList.contains('here')) || shown()[0]; more(); /* 아래 안내 줄이 먼저 자리를 잡은 뒤에 지금 화면 칸을 보이게 한다 */ if (f) { f.focus({ preventScroll: true }); f.scrollIntoView({ block: 'nearest' }); } more(); watch(); };
  const shown = () => [...side.querySelectorAll('a.tsm-it')].filter(a => a.offsetParent); 
  bt.addEventListener('click', () => side.classList.contains('open') ? shut() : open());
  side.addEventListener('click', e => { if (e.target.closest('.tsm-dim, .tsm-x')) shut(); else { const a = e.target.closest('a.tsm-it'); if (a && (a.target || e.ctrlKey || e.metaKey || e.shiftKey)) shut(false); } });
  /* 누른 메뉴가 열릴 때까지 「여는 중」을 보인다 — 판만 닫히고 옛 화면이 남아 있으면 안 눌린 것처럼 보인다. 새 화면이 뜨면 이 화면과 함께 사라진다 */
  let gone = 0; const stay = () => { clearTimeout(gone); document.querySelectorAll('.tsm-go').forEach(a => { a.classList.remove('tsm-go'); a.removeAttribute('aria-busy'); const m = a.querySelector('.tsm-w'); if (m) m.remove(); }); };
  document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('.tsm a, a.tsm-it'); if (!a || a.target || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey) return;
    stay(); const u = new URL(a.href), h = location; if (u.pathname.replace(/index\.html$/, '') === h.pathname.replace(/index\.html$/, '') && u.search === h.search && (u.hash || u.href === h.href)) { shut(false); return; } /* 같은 화면 안에서 옮기는 것 */
    a.classList.add('tsm-go'); a.setAttribute('aria-busy', 'true'); const it = a.classList.contains('tsm-it'); if (it) a.insertAdjacentHTML('beforeend', '<span class="tsm-w" role="status">여는 중…</span>');
    gone = setTimeout(() => { const m = a.querySelector('.tsm-w'); if (m) m.textContent = '다시 누르기'; }, 8000); });
  addEventListener('beforeunload', e => setTimeout(() => { if (e.defaultPrevented) { stay(); shut(false); } }, 300)); /* 「저장 안 함」 확인에서 머물기를 골랐을 때 */
  addEventListener('pageshow', stay);
  side.addEventListener('keydown', e => {
    if (e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); shut(); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const l = shown(), i = l.indexOf(document.activeElement), x = side.querySelector('.tsm-x');
    /* 16회차: 묶음이 옆으로 나란할 때 ←→ 는 옆 묶음의 같은 높이 칸으로(끝에서는 그대로). 한 줄로 선 휴대전화 판에서는 옆 칸이 없어 아무 일도 없다 */
    if ((e.key === 'ArrowLeft' || e.key === 'ArrowRight') && i >= 0 && !e.altKey && !e.ctrlKey && !e.metaKey) { e.preventDefault(); const c = l[i].getBoundingClientRect(), d = e.key === 'ArrowRight' ? 1 : -1, t = l.map(a => [a, a.getBoundingClientRect()]).filter(([, r]) => d > 0 ? r.left >= c.right - 1 : r.right <= c.left + 1).map(([a, r]) => [a, d > 0 ? r.left - c.right : c.left - r.right, Math.abs(r.top - c.top)]).sort((x, y) => Math.abs(x[1] - y[1]) > 2 ? x[1] - y[1] : x[2] - y[2])[0]; if (t) (d > 0 && !i ? l[1] : t[0]).focus(); /* 「홈」에서 → 는 늘 다음 메뉴인 「교안」(태블릿 세로는 「홈」이 윗줄에 따로 있어 건너뛰었다 · 2027-01-02 사용자 요청) */ }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); l[(i + (e.key === 'ArrowDown' ? 1 : l.length - 1)) % l.length].focus(); }
    else if (e.key === 'Home' || e.key === 'End') { e.preventDefault(); l[e.key === 'Home' ? 0 : l.length - 1].focus(); } /* 맨 위 · 맨 아래 메뉴로 한 번에 */
    else if (e.key === 'Tab') { const all = [x, ...l], j = all.indexOf(document.activeElement); if (e.shiftKey ? j <= 0 : j === all.length - 1) { e.preventDefault(); all[e.shiftKey ? all.length - 1 : 0].focus(); } }
    else if (/^[1-9]$/.test(e.key)) { const a = [...side.querySelectorAll('a.tsm-it')].filter(can).find(a => a.dataset.n === e.key); if (a) { e.preventDefault(); a.click(); } }
  });
  /* 글쇠 M(한글 상태의 ㅡ 도 같은 자리) = 전체 메뉴 열기 · 닫기(2026-12-31 정기 12회차 · 효율적). M 다음 숫자면 어느 화면에서든 두 번에 간다. 글을 쓰는 중 · 팝업이 떠 있을 때 · 현장 기록 모드 · 발표 화면(M = 소리 끄기)에서는 듣지 않는다 */
  document.addEventListener('keydown', e => { if (e.code !== 'KeyM' || e.defaultPrevented || e.isComposing || e.repeat || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || document.body.classList.contains('play')) return;
    if (side.classList.contains('open')) { e.preventDefault(); shut(); return; }
    const t = e.target; if (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName || '') && !/^(checkbox|radio|button|range|color)$/.test(t.type)) return;
    if (!bt.getClientRects().length || document.documentElement.classList.contains('field') || document.querySelector('dialog[open], .modal:not([hidden]), #demo:not([hidden])')) return;
    e.preventDefault(); open(); });
  /* 열린 동안 뒤 화면은 움직이지 않는다(목록이 길 때 목록만 구른다). 왼쪽으로 밀면 닫힌다 */
  side.addEventListener('wheel', e => { if (!e.ctrlKey && !(ls.contains(e.target) && ls.scrollHeight > ls.clientHeight + 1)) e.preventDefault(); }, { passive: false });
  const pan = side.querySelector('.tsm-pan'); let t0 = null;
  const rest = () => { pan.style.transition = ''; pan.style.transform = ''; t0 = null; };
  side.addEventListener('touchstart', e => { if (e.touches.length > 1) { rest(); return; } t0 = { x: e.touches[0].clientX, y: e.touches[0].clientY, d: 0, on: false }; }, { passive: true });
  side.addEventListener('touchmove', e => { if (!t0 || innerWidth > 700) return; /* 왼쪽으로 밀어 닫기는 옆에서 나오는 휴대전화 판에서만 */ const x = e.touches[0].clientX - t0.x, y = e.touches[0].clientY - t0.y;
    if (!t0.on) { if (Math.abs(y) > 10 && Math.abs(y) > Math.abs(x)) { t0 = null; return; } if (x > -10 || Math.abs(x) < Math.abs(y) * 1.5) return; t0.on = true; pan.style.transition = 'none'; }
    t0.d = Math.min(0, x); pan.style.transform = `translateX(${t0.d}px)`; }, { passive: true });
  side.addEventListener('touchend', () => { const far = t0 && t0.on && t0.d < -60; rest(); if (far) shut(); });
  side.addEventListener('touchcancel', rest);
  /* 발표 화면: 메뉴 판에서 누른 글쇠로 뒤의 장이 넘어가지 않게 한다 */
  if (document.body && document.body.classList.contains('play')) side.addEventListener('keydown', e => e.stopPropagation());
  addEventListener('pageshow', () => { unwatch(); side.classList.remove('open'); side.hidden = true; bt.setAttribute('aria-expanded', 'false'); });
  const put = () => { const back = document.querySelector('header.top a.back'); if (back) { back.replaceWith(nav); return; } const b = document.querySelector('.hm-top .brand'); if (b) b.after(nav); };
  /* 다른 메뉴 화면을 미리 받아 둔다 — 마우스를 올리거나 손가락을 대는 순간 받기 시작해, 눌렀을 때 바로 뜬다(화면 글만 받는다. 자료는 열 때 받는다) */
  const seen = new Set(), warm = h => { if (!h || h.startsWith('./') || /^https?:/.test(h) || seen.has(h) || (navigator.connection || {}).saveData) return; seen.add(h); const l = document.createElement('link'); l.rel = 'prefetch'; l.href = h; document.head.appendChild(l); };
  const hot = e => { const a = e.target.closest && e.target.closest('.tsm a, a.tsm-it, a.gate-card, .jv-dk a'); if (a) warm(a.getAttribute('href')); };
  addEventListener('pointerover', hot, { passive: true }); addEventListener('touchstart', hot, { passive: true }); addEventListener('focusin', hot); /* 글쇠(Tab · 화살표)로 고를 때도 미리 받는다 */
  /* 드론 · 문서 왼쪽 메뉴의 묶음을 접고 펼친다(2026-12-28 사용자 요청, 교안 목록의 참고 자료 · 업무 보관과 같은 모양).
     화면이 메뉴를 다시 그릴 때마다 묶음 제목을 단추로 바꾼다. 처음에는 첫 묶음만 펼치고 나머지는 접는다. 지금 화면이 든 묶음은 저절로 펼친다. 이 기기에 기억.
     접힌 묶음의 확인할 일(빨간 숫자)은 제목 옆에 합쳐 보여 준다. 가로 한 줄(휴대전화)에서는 첫 묶음을 늘 펼친다 */
  const fold = nv => { const KEY = 'taestep:fold:' + cur, get = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }, set = m => { try { localStorage.setItem(KEY, JSON.stringify(m)); } catch (e) { } }; let last = null; const tabs = nv.matches('.tabs'), oneRow = () => tabs ? innerWidth <= 860 : getComputedStyle(nv).flexDirection === 'row'; /* 센터의 위쪽 탭 줄은 넓은 화면에서도 가로라, 폭으로 가른다 */
    const paint = () => { const gs = [...nv.querySelectorAll(':scope > .grp')]; if (!gs.length) return; const row = oneRow(), m = get(), flat = tabs && !row && innerWidth >= 1180, roomy = !row && (tabs || innerHeight > 170 + gs.length * 50 + (nv.children.length - gs.length) * 41); nv.classList.toggle('tsm-flat', flat); /* 자리가 넉넉하면 처음부터 다 보인다(2026-12-31). 센터 탭은 한 줄에 다 들어가면 묶음 단추를 빼고 세로선만 */
      const parts = gs.map(g => { const l = []; for (let e = g.nextElementSibling; e && !e.classList.contains('grp'); e = e.nextElementSibling) l.push(e); return l; });
      const at = nv.querySelector('a[aria-current="page"],[aria-selected="true"]'), key = at ? at.dataset.tab || at.dataset.go || at.dataset.oid || at.getAttribute('href') || at.textContent : ''; const gi = parts.findIndex(l => l.includes(at));
      if (key !== last) { last = key; if (gi > 0 || (gi === 0 && m[gs[0].dataset.k || gs[0].textContent] === 0)) { m[gs[gi].dataset.k || gs[gi].textContent] = 1; set(m); } }
      gs.forEach((g, i) => { let b = g; if (g.tagName !== 'BUTTON') { b = document.createElement('button'); b.type = 'button'; b.className = 'grp tsm-fold'; b.dataset.k = g.textContent; b.innerHTML = '<span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg><small></small>'; b.firstChild.textContent = g.textContent; g.replaceWith(b); }
        const k = b.dataset.k, op = flat || (row && !i) || (k in m ? !!m[k] : !i || roomy), l = parts[i]; l.forEach(e => e.toggleAttribute('data-folded', !op)); b.setAttribute('aria-expanded', op); b.classList.toggle('first', !i); b.classList.toggle('here', !op && l.includes(at));
        const bad = op ? 0 : l.reduce((n, e) => { const x = e.querySelector && e.querySelector('.n.alert,.cnt'); return n + (x ? parseInt(x.textContent, 10) || 0 : 0); }, 0), box = l.filter(e => e.dataset.box), c = b.lastChild; c.className = bad ? 'bad' : ''; c.textContent = bad || (box.length ? box.reduce((n, e) => n + (parseInt((e.querySelector('.n') || {}).textContent, 10) || 0), 0) : ''); if (bad) c.title = (tabs ? '확인 필요 ' : '확인할 일 ') + bad + '건'; else c.removeAttribute('title');
        b.classList.toggle('none', row && !l.some(e => { const f = e.hasAttribute('data-folded'); e.removeAttribute('data-folded'); const v = e.offsetWidth; e.toggleAttribute('data-folded', f); return v; })); }); };
    nv.addEventListener('click', e => { const b = e.target.closest('.tsm-fold'); if (!b) return; e.stopPropagation(); const m = get(); m[b.dataset.k] = b.getAttribute('aria-expanded') === 'true' ? 0 : 1; set(m); paint(); dispatchEvent(new Event('resize'));
      /* 가로 한 줄에서 펼치면 안의 메뉴가 화면 밖에 있으므로 제목을 앞으로 당긴다 */
      if (m[b.dataset.k] && getComputedStyle(nv).flexDirection === 'row') nv.scrollLeft += b.getBoundingClientRect().left - nv.getBoundingClientRect().left - 44; else b.scrollIntoView({ block: 'nearest', inline: 'nearest' }); });
    /* 문서 카드 · 파일을 끄는 동안에는 접힌 문서함도 펼쳐 놓을 자리를 보여 준다 */
    const drag = v => nv.classList.toggle('tsm-drag', v); document.addEventListener('dragstart', () => drag(true)); document.addEventListener('dragenter', () => drag(true)); ['dragend', 'drop'].forEach(t => document.addEventListener(t, () => drag(false), true)); document.addEventListener('dragleave', e => { if (!e.relatedTarget) drag(false); });
    let was = ''; addEventListener('resize', () => { const f = String(oneRow()); if (f !== was) { was = f; paint(); } });
    new MutationObserver(paint).observe(nv, { childList: true }); paint(); };
  let laned = 0; const go = () => { put(); dress(); if (!laned) { laned = 1; lane(); const nv = document.querySelector('nav.side, nav.tabs'); if (nv) fold(nv); } }; window.TSMenuPut = go; /* access.js 의 gate 가 먼저 부를 수 있다(두 번 불러도 같다) */
  /* 머리줄이 읽히는 순간 메뉴를 먼저 놓는다(2026-12-31 정기 21회차). 전에는 화면을 다 읽은 뒤에 끼워 넣어, 열 때마다 아래 내용이 휴대폰은 60~70px · PC 는 6~8px 밀려 내려갔다 */
  const early = () => { const h = document.querySelector('header.top'); if (!h || !h.nextElementSibling) return false; put(); dress(); return true; };
  if (document.readyState !== 'loading') go(); else { addEventListener('DOMContentLoaded', go); if (!early() && window.MutationObserver) { const mo = new MutationObserver(() => { if (early()) mo.disconnect(); }); mo.observe(document.documentElement, { childList: true, subtree: true }); addEventListener('DOMContentLoaded', () => mo.disconnect()); } }
})();
