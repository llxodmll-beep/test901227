/* TAESTEP 자비스 — 인공지능 대화(2026-12-31 사용자 요청). 구글 제미나이 실시간 음성(Live API)에 이 기기가 바로 이어진다
   · 규칙(사용자 지시): 절대 돈이 들게 하지 않는다. 결제를 등록하지 않은 무료 열쇠만 쓰고, 한도를 다 쓰면 기본 자비스로 돌아간다. 결제를 권하거나 유료로 넘어가는 길을 만들지 않는다
   · 앱은 열쇠가 무료인지 스스로 가려내지 못한다 → 저장할 때 확인을 받고, 하루 30분 · 한 번 10분 · 말없이 40초의 빗장을 둔다
   · 열쇠는 관리자 열쇠로 암호화해 이 기기에만 둔다(저장소에 올리지 않는다). 게스트는 쓰지 못한다
   · 구글로 나가는 것: 말소리 · 적은 글 · 메뉴 이름 · 찾은 교안 제목(잠근 폴더 빼고). 일정 · 명단 · 도면 같은 잠긴 자료는 보내지 않는다 */
'use strict';
window.TSAi = (() => {
  const KEY = 'taestep:gemini', USE = 'taestep:gemini:use', HOST = 'generativelanguage.googleapis.com', DAY = 1800, ONE = 600, QUIET = 40;
  /* 공식 요금표에 무료 단계가 있는 모델만 적는다. 무료가 아닌 모델을 넣지 않는다 */
  const MODELS = ['gemini-3.8-live', 'gemini-live-1'];
  const get = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, put = (k, v) => { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } };
  const today = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; }, used = () => { const u = get(USE); return u && u.d === today() ? u.s : 0; }, addUse = s => put(USE, { d: today(), s: Math.round(used() + s) });
  const admin = () => !!(window.TSAccess || typeof TSAccess !== 'undefined' && TSAccess) && !TSAccess.isGuest && TSAccess.hasKey;
  const saved = () => !!get(KEY), on = () => admin() && saved() && Date.now() > rest && used() < DAY;
  let rest = 0, S = null;

  const TOOLS = menus => [{ functionDeclarations: [
    { name: 'open_menu', description: '사용자가 메뉴를 열어 달라고 할 때 그 메뉴 화면을 연다.', parameters: { type: 'OBJECT', properties: { menu: { type: 'STRING', enum: menus, description: '열 메뉴 이름' } }, required: ['menu'] } },
    { name: 'find_deck', description: '저장된 교안(슬라이드)을 제목의 낱말로 찾는다. 결과는 화면에도 보인다.', parameters: { type: 'OBJECT', properties: { words: { type: 'STRING', description: '제목에 들어갈 핵심 낱말. 띄어쓰기로 구분. 예: 공기호흡기' } }, required: ['words'] } },
    { name: 'play_deck', description: '교안 하나의 발표 화면을 연다. find_deck 이나 recent_decks 가 알려 준 제목을 그대로 넣는다.', parameters: { type: 'OBJECT', properties: { title: { type: 'STRING' } }, required: ['title'] } },
    { name: 'recent_decks', description: '최근에 고친 교안 세 개를 알려 준다.' },
    { name: 'show_today', description: '오늘 볼 것(일정 · 문서 기한)을 화면에 띄운다. 내용은 비공개라 돌려주지 않는다.' },
    { name: 'scan_scene', description: '메인 화면을 열화상으로 훑는 효과를 보인다.' }
  ] }];
  const SAY = o => `너는 소방 교육 앱 TAESTEP의 음성 비서 「자비스」다. 한국어 존댓말로 답한다. 소리 내어 읽는 답이므로 보통 두세 문장으로 짧고 분명하게 말하고, 목록 기호나 주소는 읽지 않는다. 자세히 알려 달라고 하면 더 길게 답한다.
지금은 ${new Date().toLocaleString('ko-KR', { dateStyle: 'full', timeStyle: 'short' })}이다.
메뉴: ${o.menus.map(m => `${m[0]}(${m[1]})`).join(', ')}.
메뉴를 열거나 교안을 찾고 발표하는 일은 반드시 함수를 불러서 한다. 함수를 부르지 않고 했다고 말하지 않는다. 교안이 여러 개면 어느 것인지 묻는다. 앱의 자료를 고치거나 지우거나 저장하는 일은 할 수 없다고 말한다.
일정, 명단, 평가 결과, 도면은 너에게 보이지 않는다. 물으면 그 메뉴를 열어 보라고 안내한다.
법령, 수치, 날짜처럼 정확해야 하는 것은 검색으로 확인하고, 확인하지 못하면 모른다고 말한다. 지어내지 않는다.`;

  /* 끊긴 까닭 가르기: key 열쇠가 틀림 · quota 무료 한도 · model 이 모델을 못 씀 · etc 설정이 맞지 않음 · net 연결 안 됨 */
  const why = (code, r) => /api[ _]?key|unregistered|unauthenticated|credential|leaked/i.test(r) ? 'key' : /quota|exhausted|rate.?limit|exceeded|billing|prepa|credit|429/i.test(r) ? 'quota' : /not found|not supported for|does not exist|permission|denied|location/i.test(r) ? 'model' : code === 1006 || !code ? 'net' : 'etc';
  const b64 = u8 => { let s = ''; for (let i = 0; i < u8.length; i += 8192) s += String.fromCharCode.apply(null, u8.subarray(i, i + 8192)); return btoa(s); };
  const WORK = `class P extends AudioWorkletProcessor{constructor(){super();this.r=sampleRate/16000;this.p=0;this.s=0;this.n=0;this.o=new Int16Array(800);this.k=0}process(i){const c=i[0][0];if(c)for(let j=0;j<c.length;j++){this.s+=c[j];this.n++;this.p++;if(this.p>=this.r){this.p-=this.r;const v=Math.max(-1,Math.min(1,this.s/this.n));this.s=this.n=0;this.o[this.k++]=v*32767;if(this.k===800){this.port.postMessage(this.o.slice());this.k=0}}}return true}}registerProcessor('ts-mic',P)`;

  const link = (key, model, o, lv) => new Promise((ok, bad) => {
    let done = false; const ws = new WebSocket(`wss://${HOST}/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${encodeURIComponent(key)}`); ws.binaryType = 'arraybuffer';
    const t = setTimeout(() => { fail('net'); }, 12000), fail = w => { if (done) return; done = true; clearTimeout(t); try { ws.close(); } catch (e) { } bad(w); };
    ws.onopen = () => { const setup = { model: 'models/' + model, generationConfig: { responseModalities: ['AUDIO'] }, systemInstruction: { parts: [{ text: SAY(o) }] }, tools: TOOLS(o.menus.map(m => m[0])), inputAudioTranscription: {}, outputAudioTranscription: {} };
      if (lv < 2) setup.generationConfig.speechConfig = { voiceConfig: { prebuiltVoiceConfig: { voiceName: 'Charon' } } }; if (lv < 1) setup.tools.push({ googleSearch: {} }); ws.send(JSON.stringify({ setup })); };
    ws.onmessage = e => { const m = read(e.data); if (m && m.setupComplete && !done) { done = true; clearTimeout(t); ok(ws); } }; ws.onclose = e => fail(why(e.code, e.reason || ''));
  });
  const read = d => { try { return JSON.parse(typeof d === 'string' ? d : new TextDecoder().decode(d)); } catch (e) { return null; } };
  const connect = async (key, o, alive) => { let last = 'net'; for (const m of MODELS) for (let lv = 0; lv < 3; lv++) { if (!alive()) throw 'stop'; try { return await link(key, m, o, lv); } catch (w) { last = w; if (w === 'key' || w === 'net') throw w; if (w !== 'etc') break; } } throw last; };

  /* o: { mic, text, menus, voice(), tool(name, args) → { out, go }, heard(글), said(글), mode(ear|say|idle), level(0~1), links(검색어들), end(까닭) } */
  async function start(o) {
    if (S) stop(); const s = S = { o, t0: 0, src: new Set(), at: 0, last: Date.now(), out: '', in: '', turn: true }, alive = () => S === s;
    const AC = window.AudioContext || window.webkitAudioContext; try { s.ac = new AC(); if (s.ac.state === 'suspended') s.ac.resume().catch(() => { }); } catch (e) { }
    try {
      if (o.mic) await mic(s); if (!alive()) return;
      const k = await TSAccess.decryptJson(get(KEY)); if (!k || !k.k) throw 'lock'; const ws = await connect(k.k, o, alive); if (!alive()) { ws.close(); return; }
      s.ws = ws; s.t0 = s.mark = Date.now(); s.last = Date.now(); ws.onmessage = e => take(s, read(e.data)); ws.onclose = e => { if (alive()) { const w = e.code === 1000 ? 'done' : why(e.code, e.reason || ''); finish(w); } };
      s.iv = setInterval(() => { const n = Date.now(); addUse((n - s.mark) / 1000); s.mark = n; if (used() >= DAY) finish('day'); else if (n - s.t0 > ONE * 1000) finish('long'); else if (n - s.last > QUIET * 1000 && !s.src.size) finish('quiet'); }, 2000);
      o.mode(o.mic ? 'ear' : 'idle'); if (o.ready) o.ready(); if (o.text) say(o.text);
    } catch (w) { if (alive()) finish(typeof w === 'string' ? w : w && w.name === 'NotAllowedError' ? 'mic' : w && w.name === 'NotFoundError' ? 'nomic' : 'net'); }
  }
  async function mic(s) {
    if (!navigator.mediaDevices || !s.ac || !s.ac.audioWorklet) throw 'mic';
    const st = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true, channelCount: 1 } }); if (S !== s) { st.getTracks().forEach(t => t.stop()); return; } s.st = st;
    const u = URL.createObjectURL(new Blob([WORK], { type: 'text/javascript' })); try { await s.ac.audioWorklet.addModule(u); } finally { URL.revokeObjectURL(u); } if (S !== s) return;
    const n = s.node = new AudioWorkletNode(s.ac, 'ts-mic'); s.ac.createMediaStreamSource(st).connect(n); const z = s.ac.createGain(); z.gain.value = 0; n.connect(z); z.connect(s.ac.destination);
    n.port.onmessage = e => { if (!s.ws || s.ws.readyState !== 1 || S !== s) return; const a = e.data; let q = 0; for (let i = 0; i < a.length; i += 8) q += a[i] * a[i]; if (!s.src.size) s.o.level(Math.min(1, Math.sqrt(q / (a.length / 8)) / 6000)); s.ws.send(JSON.stringify({ realtimeInput: { audio: { mimeType: 'audio/pcm;rate=16000', data: b64(new Uint8Array(a.buffer)) } } })); };
  }
  const say = t => { if (!S || !S.ws) return false; S.last = Date.now(); S.turn = true; hush(S); S.ws.send(JSON.stringify({ realtimeInput: { text: t } })); return true; };
  const hush = s => { s.src.forEach(n => { n.onended = null; try { n.stop(); } catch (e) { } }); s.src.clear(); s.at = 0; s.gen = (s.gen || 0) + 1; }, idle = s => { if (S !== s) return; s.o.mode(s.st ? 'ear' : 'idle'); if (s.go && s.end) leave(s); };
  const leave = s => { const go = s.go; s.go = null; if (!go || S !== s) return; finish('go'); go(); };
  function sound(s, d) {
    const raw = atob(d.data), n = raw.length >> 1, rate = +((/rate=(\d+)/.exec(d.mimeType || '') || [])[1] || 24000); if (!n || !s.ac || !s.o.voice()) return; const b = s.ac.createBuffer(1, n, rate), f = b.getChannelData(0); let q = 0; for (let i = 0; i < n; i++) { let v = raw.charCodeAt(i * 2) | raw.charCodeAt(i * 2 + 1) << 8; if (v > 32767) v -= 65536; f[i] = v / 32768; q += f[i] * f[i]; }
    const a = s.ac.createBufferSource(); a.buffer = b; a.connect(s.ac.destination); const now = s.ac.currentTime, t = Math.max(now + .04, s.at); a.start(t); s.cs = t; s.at = t + b.duration; s.src.add(a); s.o.mode('say'); const l = Math.min(1, Math.sqrt(q / n) * 5); setTimeout(() => { if (s.src.has(a)) s.o.level(l); }, Math.max(0, t - now) * 1000); a.onended = () => { s.src.delete(a); s.last = Date.now(); if (!s.src.size) idle(s); };
  }
  function take(s, m) {
    if (!m || S !== s) return; if (m.goAway) { s.bye = true; }
    if (m.toolCall) { s.last = Date.now(); const R = (m.toolCall.functionCalls || []).map(c => { let r; try { r = s.o.tool(c.name, c.args || {}) || {}; } catch (e) { r = { out: { error: '실행하지 못했습니다' } }; } if (r.go) { s.go = r.go; s.end = false; clearTimeout(s.gt); s.gt = setTimeout(() => leave(s), 6000); } return { id: c.id, name: c.name, response: r.out || { ok: true } }; }); s.ws.send(JSON.stringify({ toolResponse: { functionResponses: R } })); }
    const c = m.serverContent; if (!c) return;
    if (c.interrupted) { hush(s); s.out = ''; s.turn = true; s.o.mode('ear'); }
    if (c.inputTranscription && c.inputTranscription.text) { s.last = Date.now(); s.in += c.inputTranscription.text; s.o.heard(s.in.trim()); }
    if (c.modelTurn) (c.modelTurn.parts || []).forEach(p => { if (p.inlineData && /^audio\//.test(p.inlineData.mimeType || 'audio/')) { s.last = Date.now(); sound(s, p.inlineData); } });
    if (c.outputTranscription && c.outputTranscription.text) { s.last = Date.now(); if (s.turn) { s.turn = false; s.out = ''; s.in = ''; } s.out += c.outputTranscription.text; const t = s.out.trim(), n = s.gen; setTimeout(() => { if (S === s && s.gen === n) s.o.said(t); }, s.src.size && s.ac ? Math.max(0, s.cs - s.ac.currentTime) * 1000 : 0); /* 글은 소리보다 먼저 온다 — 그 소리가 날 때 보인다 */ }
    if (c.groundingMetadata && c.groundingMetadata.webSearchQueries) s.o.links(c.groundingMetadata.webSearchQueries);
    if (c.turnComplete) { s.turn = true; s.end = !!s.go; if (!s.src.size) idle(s); }
  }
  function finish(w) { const s = S; if (!s) return; S = null; clearInterval(s.iv); clearTimeout(s.gt); if (s.t0) addUse((Date.now() - s.mark) / 1000); hush(s); if (s.st) s.st.getTracks().forEach(t => t.stop()); if (s.ws) { s.ws.onclose = null; try { s.ws.close(); } catch (e) { } } if (s.ac) s.ac.close().catch(() => { }); if (w === 'quota') rest = Date.now() + 600000; s.o.mode('idle'); s.o.end(w); }
  const stop = () => finish('stop'); addEventListener('pagehide', stop); document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });

  /* ── 연결 창 ── */
  function setup(after) {
    const old = document.getElementById('aiModal'); if (old) old.remove(); const m = document.createElement('div'), back = document.activeElement; m.id = 'aiModal'; m.className = 'modal'; const q = s => m.querySelector(s), shut = r => { m.remove(); if (back && back.focus) back.focus(); if (after) after(r); };
    const min = Math.floor(used() / 60);
    m.innerHTML = saved() ? `<div class="sheet ai-set" role="dialog" aria-modal="true" aria-labelledby="aiT"><h2 id="aiT">AI 대화</h2><p>이 기기에 연결되어 있습니다. 오늘 ${min}분 썼습니다. 이 앱에서는 하루 ${DAY / 60}분까지만 씁니다.</p><p>무료 한도를 다 쓰면 기본 자비스로 돌아갑니다. 무료로 쓰는 동안 대화 내용은 구글의 제품 개선에 쓰일 수 있으니 명단이나 내부 업무 내용은 말하지 마세요.</p><div class="row end"><button type="button" class="btn ghost" id="aiDel" style="margin-right:auto">연결 끊기</button><button type="button" class="btn pri" id="aiNo">닫기</button></div></div>`
      : `<div class="sheet ai-set" role="dialog" aria-modal="true" aria-labelledby="aiT"><h2 id="aiT">AI 대화 연결</h2><ol><li><a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">구글 열쇠 화면 열기</a> 후 구글 계정으로 들어갑니다.</li><li><b>Create API key</b>(열쇠 만들기)를 누르고 <b>새 프로젝트</b>로 만듭니다.</li><li>열쇠를 복사해 아래 칸에 붙여 넣습니다.</li></ol><p class="ai-w"><b>카드는 등록하지 마세요.</b> <b>Set up billing</b>(결제 설정)을 누르지 않으면 무료로만 쓰이고, 요금이 나가지 않습니다.</p><label class="f"><span>구글 열쇠</span><input id="aiK" type="password" autocomplete="off" spellcheck="false" placeholder="여기에 붙여 넣기"></label><label class="ai-ck"><input id="aiC" type="checkbox"><span>결제(카드)를 등록하지 않은 무료 열쇠입니다</span></label><p class="acc-msg" id="aiM" role="alert" hidden></p><p class="ai-s">열쇠는 암호화해 이 기기에만 둡니다. 무료로 쓰는 동안 대화 내용은 구글의 제품 개선에 쓰일 수 있으니 명단이나 내부 업무 내용은 말하지 마세요.</p><div class="row end"><button type="button" class="btn ghost" id="aiNo">취소</button><button type="button" class="btn pri" id="aiOk">연결</button></div></div>`;
    m.addEventListener('keydown', e => { e.stopPropagation(); if (e.key === 'Escape' && !e.isComposing) { e.preventDefault(); shut(); } else if (e.key === 'Enter' && e.target.id === 'aiK' && !e.isComposing) { e.preventDefault(); q('#aiOk').click(); } else if (e.key === 'Tab') { const f = [...m.querySelectorAll('a,button,input')], a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } } });
    document.body.appendChild(m); q('#aiNo').onclick = () => shut(); (q('#aiK') || q('#aiNo')).focus(); if (q('#aiDel')) { q('#aiDel').onclick = () => { stop(); put(KEY, null); shut('off'); }; return; }
    const msg = t => { q('#aiM').textContent = t; q('#aiM').hidden = !t; }, ok = q('#aiOk');
    ok.onclick = async () => { const k = q('#aiK').value.trim(); if (!/^[\w.-]{20,}$/.test(k)) { msg('열쇠를 다시 복사해 붙여 넣어 주세요.'); q('#aiK').focus(); return; } if (!q('#aiC').checked) { msg('결제를 등록하지 않은 열쇠인지 확인하고 표시해 주세요.'); q('#aiC').focus(); return; } msg(''); ok.disabled = true; ok.textContent = '확인 중';
      let bad = ''; try { const r = await fetch(`https://${HOST}/v1beta/models?pageSize=1`, { headers: { 'x-goog-api-key': k } }); if (r.status === 400 || r.status === 401 || r.status === 403) bad = '구글이 이 열쇠를 받아 주지 않습니다. 새로 복사해 붙여 넣어 주세요.'; } catch (e) { bad = '구글에 연결하지 못했습니다. 인터넷이나 기관 보안 설정을 확인해 주세요.'; }
      if (!bad) try { if (!put(KEY, await TSAccess.encryptJson({ k }))) bad = '이 기기에 저장하지 못했습니다.'; } catch (e) { bad = '관리자로 다시 들어온 뒤 연결해 주세요.'; }
      if (!m.isConnected) return; ok.disabled = false; ok.textContent = '연결'; if (bad) { msg(bad); return; } rest = 0; shut('on'); };
  }
  return { on, saved, admin, start, stop, say, setup, addMic: async () => { const s = S; if (!s || s.st) return; await mic(s); if (S === s) s.o.mode('ear'); }, get live() { return !!S; }, get mic() { return !!(S && S.st); }, get full() { return used() >= DAY; } };
})();
