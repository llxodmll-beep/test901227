/* TAESTEP 홀로그램 · 음성 명령 (2026-12-25 사용자 요청 「신기한 느낌의 유니크한 자비스」)
   ① 미니어처가 떠서 돈다: ts/art/spin-<이름>-<판>.webp = 25장을 가로로 이은 그림(좌우 42도 왕복, tools/hub-mini/make.py 의 TURN 으로 뽑음)
      · 메인 PC: 가리킨 메뉴의 미니어처가 인물 옆에 홀로그램으로 뜬다. 가만히 두면 지금 묶음의 메뉴를 차례로 보여 준다
      · 휴대전화 · 태블릿: 그 자리에서 돈다. 다른 화면의 메뉴 줄 · 전체 메뉴 판은 가리킨 칸만 돈다
   ② 조준 표시: 가리킨 메뉴 · 보여 주는 메뉴에 모서리 꺾쇠가 잡힌다
   ③ 음성 명령(메인의 마이크 단추 · 글쇠 V): 브라우저의 음성 인식으로 메뉴 열기 · 교안 찾기 · 인물 바꾸기 · 시각 묻기. 지원하지 않는 브라우저에서는 단추를 감춘다.
      말소리는 브라우저 회사의 음성 인식 서비스로 보내진다 — 단추를 누를 때만 듣고, 처음 누를 때 화면에 적어 알린다. TAESTEP 은 저장하지 않는다.
   뜻 없는 숫자 · 글자는 넣지 않는다. 움직임 줄이기를 켠 기기에서는 돌지 않는다. */
'use strict';
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)'), got = {};
  const strip = src => { const m = /mini-([a-z]+)-([a-z])\.webp/.exec(src || ''); return m ? src.replace(/mini-[a-z]+-[a-z]\.webp.*/, `spin-${m[1]}-${m[2]}.webp`) : ''; };
  const need = u => got[u] || (got[u] = new Promise((ok, no) => { const im = new Image(); im.onload = () => (im.decode ? im.decode() : Promise.resolve()).then(() => ok(u), () => ok(u)); im.onerror = () => { delete got[u]; no(); }; im.src = u; }));
  /* img 자리에 도는 그림을 겹친다. 그림을 받은 뒤에만 바꿔 끼워 깜빡이지 않는다 */
  const spin = img => { if (still.matches || !img || img._sp) return; const u = strip(img.getAttribute('src')); if (!u) return; img._sp = 1;
    need(u).then(() => { if (!img._sp || !img.isConnected) return; const s = document.createElement('span'); s.className = 'ts-spin'; s.style.backgroundImage = `url('${u}')`; img.after(s); img._sp = s; img.classList.add('spun'); }, () => { img._sp = 0; }); };
  const stop = img => { if (!img || !img._sp) return; if (img._sp.remove) img._sp.remove(); img._sp = 0; img.classList.remove('spun'); };
  const st = document.createElement('style'); st.textContent = `.ts-spin{position:absolute;left:50%;top:50%;width:var(--sp,100%);aspect-ratio:1;translate:-50% -50%;background-size:2500% 100%;background-repeat:no-repeat;pointer-events:none;animation:tsTurn 1.7s steps(25,jump-none) -.85s infinite alternate}
@keyframes tsTurn{from{background-position:0 0}to{background-position:100% 0}}
img.spun{opacity:0}.tsm a i,.tsm-n{position:relative}.tsm a i{--sp:34px}.tsm-n{--sp:56px}.tsm-n .ts-spin{filter:drop-shadow(0 3px 3px rgba(0,0,0,.5))}`; document.head.appendChild(st);
  /* 다른 화면의 메뉴 줄 · 전체 메뉴 판 */
  const cell = t => t && t.closest && t.closest('.tsm a, a.tsm-it');
  const on = e => { const a = cell(e.target); if (a) spin(a.querySelector('img')); }, off = e => { const a = cell(e.target); if (a && !a.contains(e.relatedTarget)) stop(a.querySelector('img')); };
  addEventListener('pointerover', on, { passive: true }); addEventListener('pointerout', off, { passive: true }); addEventListener('focusin', on); addEventListener('focusout', off);

  const g = document.getElementById('gate'); if (!g || !g.classList.contains('hub')) return;
  const fig = document.getElementById('hubFig'), nodes = [...g.querySelectorAll('.hub-node')], Q = (a, b) => (b || g).querySelector(a);
  const shown = () => !g.hidden && document.visibilityState !== 'hidden', guest = () => document.documentElement.classList.contains('is-guest');
  const locked = n => guest() && !!Q('.hub-lock', n), pc = () => matchMedia('(min-width: 900px) and (min-height: 560px) and (min-aspect-ratio: 1/1)').matches;
  nodes.forEach(n => Q('.hub-ic', n).insertAdjacentHTML('beforeend', '<span class="hub-aim" aria-hidden="true"></span>'));
  /* 인물 옆 홀로그램(PC) */
  const holo = document.createElement('div'); holo.className = 'hub-holo'; holo.innerHTML = '<i class="beam"></i><i class="disc"></i><i class="disc b"></i><div class="obj"><span class="ts-spin"></span></div>'; fig.appendChild(holo);
  let cur = null, tok = 0, hot = null, k = 0, last = 0;
  const aim = n => { if (cur === n) return; if (cur) { cur.classList.remove('aim'); stop(Q('.hub-mini', cur)); } cur = n; const t = ++tok; holo.classList.remove('on'); if (!n) return;
    n.classList.add('aim'); const img = Q('.hub-mini', n); if (!pc()) { spin(img); return; }
    const u = strip(img.getAttribute('src')); need(u).then(() => setTimeout(() => { if (t !== tok || !pc()) return; holo.classList.toggle('r', !!n.closest('.hub-col.r')); holo.classList.toggle('dim', locked(n)); Q('.obj .ts-spin', holo).style.backgroundImage = `url('${u}')`; holo.classList.add('on'); }, 140), () => {}); };
  nodes.forEach(n => { const a = () => { hot = n; aim(n); }, b = () => { if (hot === n) { hot = null; last = Date.now(); } }; n.addEventListener('pointerenter', a); n.addEventListener('pointerleave', b); n.addEventListener('focus', a); n.addEventListener('blur', b); });
  /* 가만히 두면 지금 인물의 묶음에서 열 수 있는 메뉴를 차례로 하나씩 */
  const tour = () => { if (!shown() || hot || still.matches || g.classList.contains('boot') || g.classList.contains('ear')) return; const f = (Q('.hub-tabs button.on') || {}).dataset; if (!f) return;
    const l = nodes.filter(n => n.dataset.f === f.f && !locked(n)); if (!l.length) { aim(null); return; } if (cur && l.includes(cur) && Date.now() - last < 3900) return; last = Date.now(); k = cur && l.includes(cur) ? (l.indexOf(cur) + 1) % l.length : 0; aim(l[k]); };
  setInterval(tour, 400); addEventListener('resize', () => { const n = cur; aim(null); if (hot) aim(n); });
  /* 인물이 바뀔 때 위에서 아래로 훑는 선 */
  const scan = document.createElement('i'); scan.className = 'hub-scan'; fig.appendChild(scan); let seen = '';
  const sweep = () => { const i = Q('img.on', fig); if (!i || i.dataset.f === seen) return; seen = i.dataset.f; scan.classList.remove('go'); void scan.offsetWidth; scan.classList.add('go'); }; new MutationObserver(sweep).observe(fig, { attributes: true, subtree: true, attributeFilter: ['class'] }); setTimeout(sweep, 60);
  g.addEventListener('click', e => { const n = e.target.closest('a.hub-node'); if (n) { hot = n; aim(n); n.classList.add('lockon'); setTimeout(() => n.classList.remove('lockon'), 700); } });
  addEventListener('pageshow', () => { hot = null; });

  /* ── 음성 명령 ── */
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition, tabs = Q('.hub-tabs'); if (!SR || !tabs) return;
  const mic = document.createElement('button'); mic.type = 'button'; mic.className = 'hub-mic'; mic.title = '말로 열기 (글쇠 V)'; mic.setAttribute('aria-label', '말로 열기'); mic.setAttribute('aria-pressed', 'false');
  mic.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3"/></svg>'; tabs.after(mic);
  const say = document.createElement('div'); say.className = 'hub-say'; say.hidden = true; say.setAttribute('role', 'status'); say.setAttribute('aria-live', 'polite'); say.innerHTML = '<span class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><p></p><small></small>'; mic.after(say);
  const EX = '“드론 열어” · “공기호흡기 찾아 줘” · “현장지휘 보여 줘”', NOTE = '듣는 동안의 말소리는 브라우저의 음성 인식 서비스로 보내집니다.';
  const tell = (t, s) => { say.hidden = false; Q('p', say).textContent = t; Q('small', say).textContent = s || ''; };
  const voice = t => { try { if (!window.speechSynthesis) return; speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'ko-KR'; u.rate = 1.08; speechSynthesis.speak(u); } catch (e) { } };
  const MENU = [['#slides', '교안 목록', /교안|슬라이드|커맨드|코맨드|커멘드/], ['drone.html', '드론 마스터', /드론|드롱/], ['library.html', '자료실', /자료/], ['skins.html', '스킨 레퍼런스', /스킨|색상/], ['indoor.html', '실내 지도', /지도|인도어|도면/], ['ictc.html', '센터 현황', /센터|자격|평가|대시보드/], ['doc.html', '문서', /문서|닥|독 ?마스터|덕 ?마스터|보고서|계획서/], ['send.html', '파일 전송', /전송|파일|보내/], ['https://claude.ai', '회의록', /회의/]];
  const FIG = [[1, '훈련 · 교육', /훈련|교육/], [2, '현장지휘', /현장|지휘/], [3, '업무', /업무|근무/]];
  let rec = null, timer = 0, heard = false;
  const quiet = ms => { clearTimeout(timer); timer = setTimeout(() => { say.hidden = true; }, ms); };
  const ear = v => { g.classList.toggle('ear', v); mic.setAttribute('aria-pressed', String(v)); };
  const find = w => { const q = document.getElementById('q'); location.hash = '#slides'; if (!q) return; q.value = w; /* 목록을 아직 받는 중이면 다 받은 뒤에 한 번 더 걸러 낸다 */ [80, 900, 2500].forEach(t => setTimeout(() => { if (q.value === w) q.dispatchEvent(new Event('input', { bubbles: true })); }, t)); };
  const act = raw => { const t = raw.trim().replace(/[.?!]/g, ''); let m;
    const done = (msg, fn) => { tell(msg, `“${t}”`); voice(msg); quiet(3200); if (fn) setTimeout(fn, 1100); return true; };
    if (/몇 ?시|시간|며칠|날짜|무슨 ?요일/.test(t)) { const d = new Date(); return done(`${d.getMonth() + 1}월 ${d.getDate()}일 ${'일월화수목금토'[d.getDay()]}요일, ${d.getHours()}시 ${d.getMinutes()}분입니다`); }
    if ((m = /^(.+?)\s*(?:교안)?\s*(?:을|를)?\s*(?:찾아|검색)/.exec(t)) && m[1].replace(/교안|좀|\s/g, '')) { const w = m[1].replace(/\s*교안\s*$/, '').trim(); return done(`교안 목록에서 ${w} 찾습니다`, () => find(w)); }
    if (/보여|바꿔/.test(t) || !MENU.some(x => x[2].test(t))) { const f = FIG.find(x => x[2].test(t)); if (f && !/드론|센터|회의|문서|자료|전송|지도|교안/.test(t)) return done(`${f[1]} 메뉴입니다`, () => { const b = Q(`.hub-tabs button[data-f="${f[0]}"]`); if (b) b.click(); }); }
    const x = MENU.find(x => x[2].test(t)); if (!x) return false; const n = nodes.find(a => a.getAttribute('href').startsWith(x[0])); if (!n) return false;
    hot = n; aim(n); if (locked(n)) return done(`${x[1]} 메뉴는 관리자만 열 수 있습니다`, () => { hot = null; });
    return done(`${x[1]} 엽니다`, () => { n.classList.add('lockon'); if (window.TSOut && TSOut(n.href)) return; if (n.target === '_blank') location.href = n.href; else n.click(); }); };
  const WHY = { 'not-allowed': ['마이크를 쓸 수 없습니다', '주소창 왼쪽의 설정에서 마이크를 허용해 주세요.'], 'service-not-allowed': ['이 브라우저에서는 음성 인식이 막혀 있습니다', '크롬이나 엣지에서 다시 해 보세요.'], 'audio-capture': ['마이크를 찾지 못했습니다', '마이크가 연결돼 있는지 봐 주세요.'], network: ['음성 인식 서비스에 연결하지 못했습니다', '인터넷 연결이나 기관 보안 설정 때문일 수 있습니다.'] };
  const hear = () => { if (rec) { rec.abort(); return; } try { speechSynthesis.cancel(); } catch (e) { } clearTimeout(timer); heard = false; let err = '', best = []; const r = rec = new SR(); r.lang = 'ko-KR'; r.interimResults = true; r.maxAlternatives = 4;
    r.onresult = e => { const s = e.results[e.results.length - 1]; tell(s[0].transcript, '듣고 있습니다'); if (s.isFinal) { heard = true; best = [...s].map(a => a.transcript); } };
    r.onerror = e => { err = e.error; };
    r.onend = () => { rec = null; ear(false); if (heard) { if (!best.some(b => act(b))) { tell('알아듣지 못했습니다', `“${best[0]}” — ${EX}`); quiet(6000); } } else if (WHY[err]) { tell(...WHY[err]); quiet(7000); } else if (err === 'aborted') { say.hidden = true; } else { tell('들린 말이 없습니다', EX); quiet(5000); } };
    let first = true; try { first = !localStorage.getItem('taestep:voice'); localStorage.setItem('taestep:voice', '1'); } catch (e) { }
    try { r.start(); ear(true); tell('듣고 있습니다', first ? EX + '\n' + NOTE : EX); } catch (e) { rec = null; ear(false); tell('음성 인식을 시작하지 못했습니다'); quiet(4000); } };
  mic.onclick = hear; addEventListener('visibilitychange', () => { if (document.hidden && rec) rec.abort(); });
  addEventListener('keydown', e => { if (g.hidden || e.ctrlKey || e.metaKey || e.altKey || e.repeat || /INPUT|TEXTAREA|SELECT/.test((e.target || {}).tagName || '') || document.querySelector('.modal:not([hidden])')) return; if (e.code === 'KeyV') { e.preventDefault(); hear(); } else if (e.key === 'Escape' && rec) rec.abort(); });
})();
