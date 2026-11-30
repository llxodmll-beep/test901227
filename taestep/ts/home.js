/* TAESTEP 첫 화면 — 내 교안 목록 · 새 교안 */
'use strict';
(async () => {
  const $ = id => document.getElementById(id); const E = TS.E;
  const modal = html => { const m = $('modal'); m.innerHTML = `<div class="sheet">${html}</div>`; m.hidden = false; m.onclick = e => { if (e.target === m) close(); }; return m.firstChild; };
  const close = () => { $('modal').hidden = true; $('modal').innerHTML = ''; };
  let toastT = 0; const toast = (t, bad, ms) => { const o = $('toast'); o.textContent = t; o.className = 'toast' + (bad ? ' bad' : ''); o.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { o.hidden = true; }, ms || 3600); };
  const when = iso => { if (!iso) return ''; const d = new Date(iso); return isNaN(d) ? '' : `${d.getFullYear()}.${TS.pad(d.getMonth() + 1)}.${TS.pad(d.getDate())}`; };

  const A = typeof TSAccess !== 'undefined' ? TSAccess : null; if (A) await A.ready; const guest = () => !!(A && A.isGuest);
  /* 관리자 단추 · 안내 줄 */
  function access() {
    if (!A) return; const b = $('btAdmin'), n = $('accNote'); b.hidden = false; b.textContent = A.state === 'guest' ? '관리자' : A.state === 'admin' ? '관리자 ✓' : '관리자 비밀번호 정하기';
    if (A.state === 'unset') { n.hidden = false; n.className = 'acc-note'; n.innerHTML = '<span><b>관리자 비밀번호가 아직 없습니다.</b> 지금은 누구나 편집 화면에 들어올 수 있습니다(저장은 GitHub 토큰이 있어야 됩니다).</span><button class="btn pri" id="anSet">비밀번호 정하기</button>'; n.querySelector('#anSet').onclick = () => A.askSet('first', () => location.reload()); }
    else if (A.state === 'guest') { n.hidden = false; n.className = 'acc-note plain'; n.textContent = '보기 전용입니다 — 교안 보기와 발표만 할 수 있습니다. 편집은 오른쪽 위 [관리자] 로 들어가세요.'; }
    else n.hidden = true;
  }
  if (A) $('btAdmin').onclick = () => {
    if (A.state === 'guest') return A.askLogin(() => location.reload()); if (A.state === 'unset') return A.askSet('first', () => location.reload());
    const sh = modal(`<h3>관리자 모드</h3><p class="muted">이 기기는 관리자로 들어와 있습니다(들어온 날부터 30일 유지).</p><div class="xlist"><button id="amLock"><b>잠그기</b><small>이 기기를 바로 보기 전용으로 되돌립니다</small></button><button id="amPw"><b>비밀번호 바꾸기</b><small>새 비밀번호를 저장소에 저장합니다(GitHub 토큰 필요)</small></button><button id="amFold"><b>폴더 잠금</b><small>잠근 폴더의 교안은 게스트 목록에서 숨기고, 내용을 암호화해서 저장합니다</small></button><button id="amKey"><b>복구 키 보기</b><small>비밀번호를 잊었을 때 암호화된 교안을 다시 여는 열쇠</small></button></div><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
    sh.querySelector('#mClose').onclick = close; sh.querySelector('#amLock').onclick = () => { A.lock(); location.reload(); }; sh.querySelector('#amPw').onclick = () => { close(); A.askSet('change', () => toast('관리자 비밀번호를 바꿨습니다 — 다른 기기에는 1~2분 뒤부터 적용됩니다', false, 7000)); }; sh.querySelector('#amFold').onclick = () => { close(); folderLock(); }; sh.querySelector('#amKey').onclick = () => { close(); if (A.hasKey) A.showKey(); else toast('아직 암호화 열쇠가 없습니다 — 폴더를 처음 잠글 때 만들어집니다', false, 6000); };
  };
  async function folderLock() {
    const names = [...new Set((await TSStore.list()).map(x => x.folder || '').filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ko')); const cur = new Set(A.locked());
    const sh = modal(`<h3>폴더 잠금</h3><p class="muted small">잠근 폴더의 교안은 게스트의 목록에 나오지 않고, <b>내용(글 · 노트 · 구성)을 암호화해서 저장</b>합니다. 파일을 받아도 비밀번호 없이는 읽을 수 없습니다.</p><p class="muted small">숨겨지지 않는 것: 교안 제목(파일 이름) · 장 수, 교안에 넣은 그림 · 영상 파일, <b>잠그기 전에 이미 올라갔던 내용(저장 이력)</b>, DPV 쪽에 남아 있는 같은 교안. 처음부터 숨겨야 하는 교안은 잠근 폴더에서 새로 만드세요.</p>
      ${names.length ? `<div class="lockrows">${names.map(n => `<label><input type="checkbox" value="${E(n)}"${cur.has(n) ? ' checked' : ''}> 🔒 ${E(n)}</label>`).join('')}</div>` : '<p class="muted">폴더가 없습니다. 편집 화면의 [교안 설정 → 폴더] 에서 폴더 이름을 먼저 정해 주세요.</p>'}
      <p class="acc-msg" id="lkMsg" hidden></p><div class="row end"><button class="btn ghost" id="mClose">닫기</button>${names.length ? '<button class="btn pri" id="mOk">저장</button>' : ''}</div>`);
    sh.querySelector('#mClose').onclick = close; const ok = sh.querySelector('#mOk'); if (!ok) return;
    ok.onclick = async () => { const m = sh.querySelector('#lkMsg'); ok.disabled = true; m.hidden = false; m.className = 'acc-msg'; m.textContent = '저장하는 중…';
      try { const next = [...sh.querySelectorAll('input:checked')].map(i => i.value); const diff = names.filter(n => cur.has(n) !== next.includes(n)); await A.setLocked(next);
        /* 잠금이 바뀐 폴더의 교안을 지금 상태에 맞게 다시 올린다(잠금 = 암호화, 풀기 = 원래대로) */
        const ids = (await TSStore.list()).filter(x => diff.includes(x.folder)).map(x => x.id); let bad = 0; for (let i = 0; i < ids.length; i++) { m.textContent = `교안을 ${next.length ? '암호화 · ' : ''}다시 저장하는 중… ${i + 1} / ${ids.length}`; try { if (await TSStore.recrypt(ids[i]) === 'nokey') bad++; } catch (e2) { bad++; } }
        close(); toast(bad ? `폴더 잠금은 저장했지만 교안 ${bad}개는 다시 저장하지 못했습니다 — 인터넷 · GitHub 연결을 확인하고 다시 해 주세요. 암호화 열쇠를 잃은 교안이면 복구 키로 비밀번호를 다시 정해야 열립니다` : `폴더 잠금을 저장했습니다${ids.length ? ` (교안 ${ids.length}개 다시 저장)` : ''} — 다른 기기에는 1~2분 뒤부터 적용됩니다`, !!bad, 9000); if (!cur.size && next.length) A.showKey(); draw(); } catch (e) { ok.disabled = false; m.className = 'acc-msg bad'; m.textContent = e.code === 'notoken' ? 'GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]' : (e.message || String(e)); } };
  }
  async function draw() {
    access();
    let all = await TSStore.list(); const box = $('decks'); if (guest()) all = all.filter(x => x.where === 'repo' && !A.isLocked(x.folder));
    /* 폴더: 교안의 folder 이름으로 묶어 고른 폴더만 보여 준다 (고른 폴더는 이 기기에 기억) */
    const names = [...new Set(all.map(x => x.folder || '').filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ko')); let pick = ''; try { pick = localStorage.getItem('taestep:folder') || ''; } catch (e) { }
    if (pick && pick !== '\u0000' && !names.includes(pick)) pick = ''; const none = all.filter(x => !x.folder).length;
    const fb = $('folders'); if (fb) { fb.hidden = !names.length; fb.innerHTML = names.length ? [['', '전체', all.length], ...names.map(n => [n, n, all.filter(x => x.folder === n).length]), ...(none ? [['\u0000', '폴더 없음', none]] : [])].map(([k, t, c]) => `<button class="chip${pick === k ? ' on' : ''}" data-f="${E(k)}">${A && A.isLocked(k) ? '<span class="lk">🔒</span>' : ''}${E(t)} <small>${c}</small></button>`).join('') : '';
      fb.onclick = e => { const b = e.target.closest('[data-f]'); if (!b) return; try { localStorage.setItem('taestep:folder', b.dataset.f); } catch (err) { } draw(); }; }
    const items = !pick ? all : pick === '\u0000' ? all.filter(x => !x.folder) : all.filter(x => x.folder === pick);
    $('count').textContent = all.length ? (items.length === all.length ? `${all.length}개` : `${items.length}개 / 전체 ${all.length}개`) : '';
    if (!items.length) { box.innerHTML = '<p class="muted">아직 교안이 없습니다. [+ 새 교안] 으로 시작하세요.</p>'; return; }
    box.innerHTML = items.map(x => `<article class="deck" data-id="${E(x.id)}"><a class="pic" href="play.html?deck=${encodeURIComponent(x.id)}" title="발표"></a>
      <div class="info"><h3>${E(x.title)}</h3><p>${[x.audience, x.minutes ? x.minutes + '분' : '', x.slides + '장', when(x.modified), x.folder ? '📁 ' + x.folder : ''].filter(Boolean).map(E).join(' · ')}${x.where !== 'repo' ? ` <span class="tag">${x.where === 'device' ? '저장 안 됨 · 이 기기에만 있음' : '저장 안 한 변경 있음'}</span>` : ''}</p>
      <div class="row"><a class="btn pri" href="play.html?deck=${encodeURIComponent(x.id)}">▶ 발표</a>${guest() ? '' : `<a class="btn ${x.where !== 'repo' ? 'pri' : 'ghost'}" href="studio.html?deck=${encodeURIComponent(x.id)}">${x.where !== 'repo' ? '이어서 편집' : '편집'}</a><button class="btn ghost" data-act="export">내보내기</button><button class="btn ghost" data-act="copy">복제</button>${x.where === 'device' ? '<button class="btn ghost danger" data-act="del">지우기</button>' : ''}`}</div></div></article>`).join('');
    for (const a of box.querySelectorAll('.deck')) { const d = await TSStore.load(a.dataset.id); if (d && d.slides && d.slides[0]) TS.thumb(d, d.slides[0], 0, d.slides.length, a.querySelector('.pic')); }
  }
  $('decks').addEventListener('click', async e => {
    const b = e.target.closest('button[data-act]'); if (!b || guest()) return; const id = b.closest('.deck').dataset.id;
    if (b.dataset.act === 'export') { const d = await TSStore.load(id); if (!d) return;
      const sh = modal(`<h3>내보내기 — ${E(d.title || id)}</h3><div class="xlist">${TSExport.ITEMS.map(([k, t, s]) => `<button data-x="${k}"><b>${t}</b><small>${s}</small></button>`).join('')}</div><div class="xlist" style="margin-top:8px"><button id="xImport"><b>Claude 수정본 가져오기</b><small>Claude 가 돌려준 파일로 이 교안의 내용을 바꿉니다. 편집 화면에서 확인한 뒤 저장합니다(지금 모습은 보관함에 30일).</small></button></div><p class="muted small">이 기기에 저장 안 한 작업본이 있으면 그 내용으로 내보냅니다.</p><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
      sh.querySelector('#mClose').onclick = close;
      sh.querySelector('#xImport').onclick = () => { const inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json'; inp.onchange = async () => { const f = inp.files[0]; if (!f) return;
        try { const r = await TSExport.readFile(f); if (r.handoff && r.handoff.id && r.handoff.id !== id && !confirm(`이 파일은 다른 교안(「${r.handoff.id}」)을 맡겼던 수정본입니다.\n그래도 이 교안의 내용을 바꿀까요?`)) return;
          await TSStore.keepPut(d, 'Claude 수정본을 가져오기 전 모습'); const n = r.deck; n.id = id; if (d.folder && !n.folder) n.folder = d.folder; n._base = d._base !== undefined ? d._base : d.modified; n.modified = new Date().toISOString(); await TSStore.draftPut(n); location.href = 'studio.html?deck=' + encodeURIComponent(id); } catch (err) { toast(err.message || '가져오지 못했습니다', true, 7000); } }; inp.click(); };
      sh.querySelector('.xlist').onclick = async ev => { const x = ev.target.closest('[data-x]'); if (!x) return; close(); const k = x.dataset.x; try { toast(TSExport.ITEMS.find(i => i[0] === k)[1] + ' 만드는 중…', false, 120000); await TSExport.run(k, d, t => toast(t, false, 120000)); toast(TSExport.DONE[k], false, 6000); } catch (err) { toast('내보내지 못했습니다: ' + (err.message || err), true, 9000); } };
      return; }
    if (b.dataset.act === 'copy') { const d = await TSStore.load(id); if (!d) return; const c = JSON.parse(JSON.stringify(d)); c.title = d.title + ' 사본'; c.id = await freeId(c.title); c.modified = new Date().toISOString(); delete c._synced; delete c._base; await TSStore.draftPut(c); location.href = 'studio.html?deck=' + encodeURIComponent(c.id); }
    else if (b.dataset.act === 'del') { if (!confirm('이 기기에만 있는 교안입니다. 지우면 되살릴 수 없습니다. 지울까요?')) return; await TSStore.draftDel(id); draw(); }
  });
  async function freeId(title) { const have = new Set((await TSStore.list()).map(x => x.id)); let id = TSStore.fileId(title), n = 2; while (have.has(id)) id = TSStore.fileId(title) + ' ' + n++; return id; }

  /* 새 교안: 강의 한 편의 기본 뼈대(표지 → 순서 → 장 구분 → 내용 → 정리)를 깔아 준다 */
  function skeleton(title, o) {
    const s = (layout, f) => Object.assign(TS.blank(layout), f);
    return {
      app: 'taestep', v: 1, title, theme: o.theme, transition: 'fade', org: o.org, audience: o.audience, minutes: o.minutes, created: new Date().toISOString(), modified: new Date().toISOString(),
      slides: [
        s('cover', { kicker: 'TRAINING BRIEFING', title, subtitle: '이 교육이 끝나면 무엇이 달라지는지 한 줄로', meta: [o.audience && '대상: ' + o.audience, o.minutes && '시간: ' + o.minutes + '분', o.presenter && '교수요원: ' + o.presenter].filter(Boolean).join('\n') }),
        s('statement', { kicker: 'OPENING', title: '교육생이 스스로 답을 떠올리게 하는 *첫 질문*', subtitle: '30초 동안 생각할 시간을 줍니다' }),
        s('agenda', { kicker: 'TODAY', title: '오늘의 순서', items: [{ k: '01', t: '첫째 주제', d: '' }, { k: '02', t: '둘째 주제', d: '' }, { k: '03', t: '셋째 주제', d: '' }] }),
        s('section', { k: '01', title: '첫째 주제', subtitle: '이 장에서 답할 질문' }),
        s('bullets', { kicker: 'CH.01', title: '핵심 내용 세 가지' }),
        s('stat', { kicker: 'CH.01', title: '숫자로 보는 현황', source: '출처 · (확인 필요)' }),
        s('section', { k: '02', title: '둘째 주제', subtitle: '이 장에서 답할 질문' }),
        s('steps', { kicker: 'CH.02', title: '절차는 이 순서로 진행합니다' }),
        s('compare', { kicker: 'CH.02', title: '무엇이 다른가', items: [{ k: 'BEFORE', t: '기존', d: '첫째\n둘째' }, { k: 'AFTER', t: '개선', d: '첫째\n둘째' }] }),
        s('closing', { kicker: 'KEY TAKEAWAYS', title: '내일 현장에서 *할 일*', subtitle: '오늘 내용을 행동으로 정리', items: [{ t: '첫째 행동' }, { t: '둘째 행동' }, { t: '셋째 행동' }], meta: '감사합니다 · 질의응답' }),
      ],
    };
  }
  $('btNew').onclick = () => {
    const sh = modal(`<h3>새 교안</h3><label class="f"><span>제목</span><input id="nTitle" placeholder="예: 소방 드론 활용 전략" autofocus></label>
      <div class="grid2"><label class="f"><span>대상</span><input id="nAud" placeholder="예: 현장지휘관(소방령)"></label><label class="f"><span>강의 시간(분)</span><input id="nMin" type="number" min="0" placeholder="60"></label>
      <label class="f"><span>교수요원</span><input id="nWho" value="김태의"></label><label class="f"><span>기관 이름</span><input id="nOrg" value="인천소방학교 지휘역량강화센터"></label></div>
      <label class="f"><span>테마</span><select id="nTheme">${Object.entries(TS.THEMES).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select></label>
      <p class="muted small">강의 한 편의 기본 뼈대 10장이 깔립니다. 내용 구성부터 그림·출처 확인까지 맡기려면 Claude 에게 “TAESTEP 으로 ○○ 교안 만들어 줘”라고 요청하세요.</p>
      <div class="row end"><button class="btn ghost" id="mClose">취소</button><button class="btn pri" id="mOk">만들기</button></div>`);
    sh.querySelector('#mClose').onclick = close;
    sh.querySelector('#mOk').onclick = async () => {
      const title = sh.querySelector('#nTitle').value.trim(); if (!title) { sh.querySelector('#nTitle').focus(); return; }
      const d = skeleton(title, { theme: sh.querySelector('#nTheme').value, audience: sh.querySelector('#nAud').value.trim(), minutes: +sh.querySelector('#nMin').value || 0, presenter: sh.querySelector('#nWho').value.trim(), org: sh.querySelector('#nOrg').value.trim() });
      d.id = await freeId(title); await TSStore.draftPut(d); location.href = 'studio.html?deck=' + encodeURIComponent(d.id);
    };
  };
  $('btGh').onclick = () => {
    const c = TSStore.repo();
    const sh = modal(`<h3>GitHub 연결</h3><p class="muted">편집한 교안은 GitHub 저장소 <b>${E(c.owner)}/${E(c.repo)}</b> 에 저장됩니다. ${c.token ? '이 기기는 <b>연결되어 있습니다</b>.' : '이 기기는 아직 연결되지 않았습니다.'}</p>
      <label class="f"><span>토큰 ${c.token ? '<small>바꿀 때만 입력</small>' : ''}</span><input id="tk" type="password" placeholder="github_pat_…" autocomplete="off"></label>
      <p class="muted small">만드는 곳: github.com/settings/personal-access-tokens/new → 저장소 ${E(c.repo)} 선택 → Contents: Read and write. 토큰은 이 기기에만 보관됩니다.</p>
      <div class="row end">${c.token ? '<button class="btn ghost danger" id="mOut">연결 해제</button>' : ''}<button class="btn ghost" id="mClose">닫기</button><button class="btn pri" id="mOk">연결</button></div>`);
    sh.querySelector('#mClose').onclick = close;
    sh.querySelector('#mOk').onclick = () => { const v = sh.querySelector('#tk').value.trim(); if (v) TSStore.setToken(v); close(); mark(); };
    const o = sh.querySelector('#mOut'); if (o) o.onclick = () => { TSStore.setToken(''); close(); mark(); };
  };
  const mark = () => { const on = !!TSStore.repo().token; $('btGh').textContent = on ? 'GitHub 연결됨' : 'GitHub 연결'; $('btGh').classList.toggle('ok', on); };
  mark(); draw();

  /* 앱으로 설치 */
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => { });
  let prompt = null;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); prompt = e; $('btInstall').hidden = false; });
  $('btInstall').onclick = async () => { if (!prompt) return; prompt.prompt(); await prompt.userChoice.catch(() => { }); prompt = null; $('btInstall').hidden = true; };
})();
