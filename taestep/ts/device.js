/* TAESTEP 기기 점검 — 이 기기의 브라우저에서 주요 동작을 실제로 돌려 본다
   (개발할 때 쓰는 검사 환경에는 실제 휴대폰 · 사파리가 없어서, 쓰는 기기에서 직접 확인할 수 있게 만든 화면) */
'use strict';
(async () => {
  const rows = []; let grp = ''; const add = (state, name, note) => rows.push({ grp, state, name, note: note || '' });
  const test = async (name, fn, need) => { try { const r = await fn(); if (r === true || (r && r.ok)) add('ok', name, r && r.note); else add(need === false ? 'warn' : 'no', name, (r && r.note) || (typeof r === 'string' ? r : '')); } catch (e) { add(need === false ? 'warn' : 'no', name, String(e && e.message || e).slice(0, 140)); } };
  const host = document.getElementById('stageHost'); const css = (p, v) => window.CSS && CSS.supports && CSS.supports(p, v);
  const deck = { title: '점검', theme: 'paper', slides: [{ id: 'a', layout: 'cards', title: '점검 *제목*', items: [{ k: '1', t: '하나', d: '설명' }, { k: '2', t: '둘', d: '설명' }, { k: '3', t: '셋', d: '설명' }], els: [{ id: 'e1', type: 'text', x: 100, y: 800, w: 500, h: 60, html: '글상자', fs: 40, rot: 20 }, { id: 'e2', type: 'shape', x: 800, y: 780, w: 200, h: 120, shape: 'star', step: 4, anim: 'left' }, { id: 'e3', type: 'chart', x: 1200, y: 700, w: 500, h: 300, kind: 'bar', data: [['가', 1], ['나', 2]] }] }, { id: 'b', layout: 'free', tr: 'morph', els: [{ id: 'e1', type: 'text', x: 900, y: 300, w: 500, h: 60, html: '글상자', fs: 40 }] }] };
  /* 1. 저장 */ grp = '저장 · 연결';
  await test('이 기기에 작업본 보관 (IndexedDB)', async () => { const d = { id: '__device_check__', title: 't', modified: new Date().toISOString(), slides: [{}] }; if (!(await TSStore.draftPut(d))) return '보관에 실패했습니다 — 사생활 보호 모드이거나 저장 공간이 없습니다'; const g = await TSStore.draftGet(d.id); await TSStore.draftDel(d.id); return !!g && g.title === 't'; });
  await test('보관함 (30일)', async () => { await TSStore.keepPut({ id: '__device_check__', title: 't', slides: [{}] }, '점검'); const k = await TSStore.keepList('__device_check__'); for (const x of k) await TSStore.keepDel(x.key); return k.length > 0; });
  await test('교안 목록 읽기', async () => { const l = await TSStore.list(); return { ok: Array.isArray(l), note: l.length + '개' }; });
  await test('GitHub 연결', async () => { const c = TSStore.repo(); return c.token ? { ok: true, note: '이 기기는 연결되어 있습니다' } : { ok: false, note: '아직 연결하지 않았습니다 — 편집 화면에서 [저장] 을 누르면 토큰을 한 번 묻습니다 (없어도 편집은 됩니다)' }; }, false);
  /* 2. 그리기 */ grp = '화면 그리기';
  let el = null;
  await test('슬라이드 그리기 · 내용 맞춤', () => { el = TS.slideEl(deck, deck.slides[0], 0, 2); host.appendChild(el); TS.fit(el); const t = el.querySelector('.ts-title'); return { ok: el.querySelectorAll('.ts-card').length === 3 && t.offsetHeight > 20 && el.querySelectorAll('.ts-el').length === 3, note: '카드 3 · 요소 3 · 제목 높이 ' + t.offsetHeight }; });
  await test('글꼴 (Pretendard)', async () => { if (!document.fonts) return { ok: false, note: '글꼴 확인을 지원하지 않는 브라우저 — 기본 글꼴로 보일 수 있습니다' }; await document.fonts.load('600 40px "Pretendard Variable"', '가'); return document.fonts.check('600 40px "Pretendard Variable"') || '글꼴을 받지 못했습니다 — 기본 글꼴로 보입니다'; }, false);
  await test('요소 회전 (rotate)', () => css('rotate', '20deg') && getComputedStyle(el.querySelector('[data-el="e1"]')).rotate === '20deg' ? true : '이 브라우저는 요소 회전을 지원하지 않습니다 (iOS 14.1 미만)');
  await test('내용이 많을 때 줄여 넣기 (zoom)', () => css('zoom', '.8') ? true : '줄여 넣기가 되지 않아 긴 내용이 넘칠 수 있습니다', false);
  await test('유리 느낌 카드 (backdrop-filter)', () => css('backdrop-filter', 'blur(4px)') || css('-webkit-backdrop-filter', 'blur(4px)') ? true : '카드가 조금 덜 또렷하게 보입니다', false);
  await test('편집 화면 크기 맞춤 (container query)', () => css('width', '1cqw') ? true : '옛 방식으로 맞춥니다 — 쓰는 데는 지장 없습니다', false);
  /* 3. 모션 */ grp = '모션';
  await test('클릭 단계 (등장 · 되돌리기)', () => { const st = document.createElement('div'); st.className = 'ts-stage ts-live'; host.appendChild(st); st.appendChild(el); const c = TS.live(el); c.reset(false); el.classList.add('is-active'); const n = c.total; let k = 0; while (c.next()) k++; const back = c.prev(); return { ok: n === 4 && k === 4 && back, note: '클릭 ' + n + '단계' }; });
  await test('모핑 · 움직임 (Web Animations)', () => { const b = TS.slideEl(deck, deck.slides[1], 1, 2); el.parentNode.appendChild(b); const m = TS.morph(el, b); return typeof b.animate === 'function' && m.count >= 1 ? { ok: true, note: '이어지는 요소 ' + m.count + '개' } : '요소가 이어 움직이지 않고 바로 바뀝니다'; }, false);
  /* 4. 편집 */ grp = '편집';
  await test('터치 · 펜 입력 (pointer events)', () => 'PointerEvent' in window ? { ok: true, note: (navigator.maxTouchPoints || 0) + '점 터치' } : '요소를 끌 수 없습니다');
  await test('그 자리에서 글 고치기', () => { const d = document.createElement('div'); d.contentEditable = 'plaintext-only'; const a = d.contentEditable === 'plaintext-only'; d.contentEditable = 'true'; return d.isContentEditable !== undefined ? { ok: true, note: a ? '' : '서식 없는 붙여넣기는 일반 방식으로 처리' } : false; });
  await test('글 서식 명령 (굵게 · 형광펜)', () => typeof document.execCommand === 'function' && document.queryCommandSupported && document.queryCommandSupported('bold') ? true : '굵게 · 형광펜 단추가 듣지 않을 수 있습니다', false);
  await test('그림 줄여 넣기 (canvas)', () => { const c = document.createElement('canvas'); c.width = 8; c.height = 8; const x = c.getContext('2d'); x.fillRect(0, 0, 8, 8); return c.toDataURL('image/jpeg', .8).startsWith('data:image/jpeg'); });
  await test('개요로 장 만들기', () => { const r = TSOutline.parse('# 제목\n## 장\n- 하나: 설명\n- 둘: 설명'); return r.slides.length === 2 && r.slides[1].layout === 'cards'; });
  await test('복사 · 붙여넣기 (이 기기 안)', () => { try { localStorage.setItem('taestep:probe', '1'); localStorage.removeItem('taestep:probe'); return true; } catch (e) { return '브라우저 저장이 막혀 있어 다른 교안으로 붙여넣기가 안 됩니다'; } }, false);
  /* 5. 발표 · 내보내기 */ grp = '발표 · 내보내기';
  await test('전체 화면', () => { const d = document.documentElement; return d.requestFullscreen || d.webkitRequestFullscreen ? true : '이 기기는 전체 화면을 지원하지 않습니다 — 아이폰은 공유 → "홈 화면에 추가"로 앱처럼 열면 주소창 없이 볼 수 있습니다'; }, false);
  await test('발표자 화면 연결 (BroadcastChannel)', () => 'BroadcastChannel' in window ? true : '발표자 화면이 발표 창을 따라가지 못합니다 (iOS 15.4 미만)', false);
  await test('파일 내려받기 (PPTX · 단독 HTML)', () => 'download' in document.createElement('a') && typeof Blob === 'function' ? true : '파일이 새 창으로 열릴 수 있습니다 — 공유 → 파일에 저장', false);
  await test('인터넷 없이 열기 (서비스 워커)', () => 'serviceWorker' in navigator ? true : '인터넷이 끊기면 앱이 열리지 않습니다', false);
  await test('나갈 때 경고', () => /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1) ? { ok: false, note: '아이폰 · 아이패드의 브라우저는 창을 닫을 때 경고를 띄우지 않습니다 — 대신 고친 내용은 자동으로 이 기기에 작업본으로 남고, 앱 안의 [← 목록] 에서는 저장할지 묻습니다' } : true, false);
  host.innerHTML = '';
  const bad = rows.filter(r => r.state === 'no').length, warn = rows.filter(r => r.state === 'warn').length;
  document.getElementById('sum').innerHTML = bad ? `<b class="bad">꼭 필요한 기능 ${bad}가지가 이 기기에서 되지 않습니다.</b> 아래 빨간 항목을 확인해 주세요.` : warn ? `<b>쓰는 데 필요한 기능은 모두 됩니다.</b> 다만 ${warn}가지는 이 기기에서 다르게 동작합니다(주황 항목).` : '<b>모든 항목이 정상입니다.</b> 이 기기에서 그대로 쓰시면 됩니다.';
  /* 요약 숫자 세 칸 + 결과 건수(둥근 표시) */
  const okN = rows.length - bad - warn, cnt = document.getElementById('cnt'), rc = document.getElementById('rowsN');
  if (cnt) cnt.innerHTML = `<span class="ok"><i>${okN}</i>정상</span><span class="warn${warn ? '' : ' z'}"><i>${warn}</i>다름</span><span class="no${bad ? '' : ' z'}"><i>${bad}</i>안 됨</span>`;
  if (rc) rc.textContent = rows.length;
  /* 묶음마다 접었다 펼친다(2026-12-28). 점검할 때마다 결과가 달라지므로 접은 상태를 기억하지 않고, 다름 · 안 됨이 있는 묶음을 저절로 펼친다 */
  const CH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>', T = document.getElementById('rows'), names = rows.map(r => r.grp).filter((g, i, a) => a.indexOf(g) === i);
  T.innerHTML = names.map((g, i) => { const l = rows.filter(r => r.grp === g), n = st => l.filter(r => r.state === st).length, b = n('no'), w = n('warn');
    return `<tbody class="dg"><tr><th colspan="2"><button type="button" class="dgh" aria-expanded="${b + w ? 'true' : 'false'}" aria-controls="dg${i}">${CH}<span>${g}</span>${b ? `<em class="no">안 됨 ${b}</em>` : ''}${w ? `<em class="warn">다름 ${w}</em>` : ''}${b + w ? '' : '<em>모두 정상</em>'}<small>${l.length}</small></button></th></tr></tbody><tbody id="dg${i}"${b + w ? '' : ' hidden'}>${l.map(r => `<tr class="${r.state}"><td>${r.state === 'ok' ? '정상' : r.state === 'warn' ? '다름' : '안 됨'}</td><td>${TS.E(r.name)}${r.note ? `<small>${TS.E(r.note)}</small>` : ''}</td></tr>`).join('')}</tbody>`; }).join('');
  const hs = [].slice.call(T.querySelectorAll('.dgh')), all = document.getElementById('allBtn'), isOp = b => b.getAttribute('aria-expanded') === 'true', put = (b, op) => { b.setAttribute('aria-expanded', op ? 'true' : 'false'); document.getElementById(b.getAttribute('aria-controls')).hidden = !op; }, lab = () => { if (all) all.textContent = hs.every(isOp) ? '모두 접기' : '모두 펼치기'; };
  hs.forEach(b => { b.onclick = () => { put(b, !isOp(b)); lab(); }; }); if (all) { all.hidden = false; all.onclick = () => { const op = !hs.every(isOp); hs.forEach(b => put(b, op)); lab(); }; } lab();
  const cf = document.getElementById('copyFold'); if (cf) { cf.onclick = () => put(cf, !isOp(cf)); if (bad) put(cf, true); }
  document.getElementById('copy').value = `TAESTEP 기기 점검 ${new Date().toLocaleString('ko-KR')}\n${navigator.userAgent}\n화면 ${innerWidth}×${innerHeight} · 배율 ${devicePixelRatio}\n` + rows.map(r => `[${r.state === 'ok' ? '정상' : r.state === 'warn' ? '다름' : '안 됨'}] ${r.name}${r.note ? ' — ' + r.note : ''}`).join('\n');
  const cb = document.getElementById('copyBtn');
  if (cb) cb.onclick = () => { const t = document.getElementById('copy'), done = ok => { cb.textContent = ok ? '복사했습니다' : '글을 골랐습니다. 길게 눌러 복사하세요'; setTimeout(() => { cb.textContent = '결과 복사'; }, 1800); }, fb = () => { if (cf) put(cf, true); /* 접힌 글은 고를 수 없다 */ t.focus(); t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e) {} done(ok); }; try { navigator.clipboard.writeText(t.value).then(() => done(true), fb); } catch (e) { fb(); } };
  document.querySelector('.dev').classList.remove('wait'); window.__deviceRows = rows;
})();
