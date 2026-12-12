/* 찾아라! 드론 판독 훈련
 * 서버 없이 도는 한 페이지 앱. 기본 문제는 problems.json, 내가 만든 문제와 최고 점수는 이 브라우저(localStorage)에만 저장.
 * 좌표 x · y 는 그림 가로 · 세로를 1 로 본 비율, 반지름 r 은 그림 가로 비율. */
(function () {
  'use strict';

  var TYPES = {
    hazard: { name: '위험요소', color: '#ff4d4d' },
    access: { name: '진입·부서', color: '#3da5ff' },
    water: { name: '소방용수', color: '#22d3c5' },
    victim: { name: '요구조자', color: '#ffc21a' }
  };
  var TYPE_KEYS = Object.keys(TYPES);

  /* ---------- 드론 스피커 방송 ----------
   * 정답(요구조자)에 speaker: true 가 있으면, 교육생이 [📢 스피커] 도구로 그 사람 위에서 방송할 문장을 골라 보냄.
   * 문장 꾸러미: 문제에 speakerPool 이 있으면 그것, 없으면 아래 옥상 기본 꾸러미. good = 넣어야 할 말, must = 꼭 넣어야 할 말. */
  var ROOF_POOL = [
    { id: 's1', good: true, must: true, text: '여기는 119 소방대입니다. 구조대가 지금 가고 있습니다.', why: '누가 말하는지 밝히고 안심시키는 첫마디. 낯선 기계 소리에 대한 불안을 줄임.' },
    { id: 's2', good: true, text: '연기 반대쪽, 바람이 불어오는 쪽 난간으로 옮기세요.', why: '옥상에서는 연기를 피해 바람이 불어오는 쪽에서 기다리게 함.' },
    { id: 's3', good: true, text: '연기가 찬 계단이나 엘리베이터로 내려오지 마세요.', why: '스스로 탈출하려다 연기 속에서 쓰러지는 일을 막음.' },
    { id: 's4', good: true, text: '젖은 천이나 옷으로 코와 입을 막으세요.', why: '연기를 덜 마시게 함.' },
    { id: 's5', good: true, must: true, confirm: true, text: '제 말이 들리면 두 팔을 크게 흔드세요.', why: '드론 방송은 한쪽으로만 전달됨. 들었는지 확인할 신호를 정해 줘야 다음 판단을 할 수 있음.' },
    { id: 'b1', good: false, text: '옆 건물 옥상으로 건너가세요.', why: '추락 위험. 대원이 확인하지 않은 길로 이동시키지 않음.' },
    { id: 'b2', good: false, text: '불이 곧 꺼지니 걱정하지 마세요.', why: '확인되지 않은 안심은 상황이 바뀌면 신뢰를 잃게 함.' },
    { id: 'b3', good: false, text: '대응 1단계 발령, 펌프차 2대 부서 완료.', why: '요구조자에게 필요 없는 내부 정보. 짧은 방송 시간을 낭비함.' },
    { id: 'b4', good: false, text: '빨리 계단으로 내려오세요.', why: '연기가 찬 계단으로 내몰 수 있음.' }
  ];
  // 대피 안내 꾸러미 — 마당 · 주변 주택 사람을 화점에서 멀리 보낼 때
  var EVAC_POOL = [
    { id: 'e1', good: true, must: true, text: '여기는 119 소방대입니다. 이 방송을 잘 들어 주세요.', why: '누가 말하는지 밝혀야 사람들이 방송을 믿고 따름.' },
    { id: 'e2', good: true, text: '불이 번지고 있습니다. 지금 바로 집 밖으로 나오세요.', why: '무엇이 위험한지와 할 일을 한 문장으로 알려 줌.' },
    { id: 'e3', good: true, text: '연기 반대쪽, 마을 아래쪽 길로 이동하세요.', why: '어디로 갈지 방향을 정해 줘야 연기 쪽으로 가지 않음.' },
    { id: 'e4', good: true, text: '코와 입을 막고 자세를 낮춰 이동하세요.', why: '연기를 덜 마시게 함.' },
    { id: 'e5', good: true, must: true, confirm: true, text: '제 말이 들리면 한 손을 크게 흔드세요.', why: '방송은 한쪽으로만 전달됨. 들었는지 확인할 신호를 정해 줘야 함.' },
    { id: 'x1', good: false, text: '물건과 차를 챙겨서 나오세요.', why: '대피가 늦어지고, 차가 진입로를 막을 수 있음.' },
    { id: 'x2', good: false, text: '집에 있는 소화기로 불을 꺼 주세요.', why: '주민을 위험한 곳으로 보냄. 대피가 먼저임.' },
    { id: 'x3', good: false, text: '현재 대응 1단계 발령, 펌프차 5대 출동 중입니다.', why: '주민에게 필요 없는 내부 정보. 짧은 방송 시간을 낭비함.' },
    { id: 'x4', good: false, text: '불이 크지 않으니 집 안에서 기다리세요.', why: '확인되지 않은 판단. 연기 영향권에서는 대피가 원칙.' }
  ];
  var POOLS = { roof: ROOF_POOL, evac: EVAC_POOL };
  function poolOf(p) { return Array.isArray(p.speakerPool) ? p.speakerPool : POOLS[p.speakerPool] || ROOF_POOL; }
  function lineOf(p, id) { return poolOf(p).filter(function (l) { return l.id === id; })[0]; }
  // 방송 채점: 넣어야 할 말을 넣은 만큼 점수, 하면 안 될 말 -25, 첫마디가 신원 밝히기가 아니면 -5, 6줄 이상이면 -10(소음 속에서 길면 안 들림)
  function gradeSpeech(p, lines) {
    var pool = poolOf(p), goods = pool.filter(function (l) { return l.good; });
    var got = lines.filter(function (id) { var l = lineOf(p, id); return l && l.good; }).length;
    var bad = lines.filter(function (id) { var l = lineOf(p, id); return l && !l.good; }).length;
    var notes = [];
    var sc = goods.length ? got / goods.length * 100 : 0;
    sc -= bad * 25;
    var first = pool.filter(function (l) { return l.must; })[0];
    if (lines.length && first && lines[0] !== first.id) { sc -= 5; notes.push('첫마디는 「' + first.text.split('.')[0] + '」처럼 누가 말하는지부터 밝히는 것이 좋음.'); }
    if (lines.length > 5) { sc -= 10; notes.push('프로펠러 소음 속에서는 긴 방송이 안 들림. 5줄 이하로 줄이고 2번 반복하는 편이 나음.'); }
    var missed = goods.filter(function (l) { return lines.indexOf(l.id) < 0; });
    return { score: Math.max(0, Math.round(sc)), missed: missed, notes: notes, heard: lines.some(function (id) { var l = lineOf(p, id); return l && l.confirm; }) };
  }
  // 이 기기의 음성으로 방송 흉내(지원 안 하면 글로만)
  function speak(text, times, onEnd) {
    if (!('speechSynthesis' in window)) { toast('이 기기는 음성 재생을 지원하지 않아 글로만 보여 줍니다.'); if (onEnd) onEnd(); return; }
    speechSynthesis.cancel();
    var n = 0;
    (function one() {
      var u = new SpeechSynthesisUtterance(text);
      u.lang = 'ko-KR'; u.rate = 0.92; u.volume = 1;
      var ko = speechSynthesis.getVoices().filter(function (v) { return /^ko/i.test(v.lang); })[0];
      if (ko) u.voice = ko;
      u.onend = u.onerror = function () { n++; if (n < times) setTimeout(one, 600); else if (onEnd) onEnd(); };
      speechSynthesis.speak(u);
    })();
  }
  function stopSpeak() { if ('speechSynthesis' in window) speechSynthesis.cancel(); }
  var KEY_MINE = 'dfind:mine', KEY_BEST = 'dfind:best', KEY_PROF = 'dfind:profile';
  var prof = load(KEY_PROF, { name: '', mute: false });
  var RM = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  /* ---------- 효과음 · 진동(소리 파일 없이 WebAudio 로 그 자리에서 만듦) ---------- */
  var actx = null;
  function ac() {
    if (prof.mute) return null;
    try { actx = actx || new (window.AudioContext || window.webkitAudioContext)(); if (actx.state === 'suspended') actx.resume(); } catch (e) { return null; }
    return actx;
  }
  function tone(f, dur, type, vol, when, slide) {
    var a = ac(); if (!a) return;
    var t = a.currentTime + (when || 0), o = a.createOscillator(), g = a.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(f, t);
    if (slide) o.frequency.exponentialRampToValueAtTime(slide, t + dur);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.12, t + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(a.destination); o.start(t); o.stop(t + dur + 0.03);
  }
  var SFX = {
    tap: function () { tone(880, .07, 'square', .045); },
    erase: function () { tone(520, .09, 'square', .04, 0, 300); },
    tool: function () { tone(1250, .045, 'sine', .06); },
    tick: function () { tone(1560, .05, 'square', .05); },
    count: function () { tone(660, .14, 'triangle', .13); },
    go: function () { tone(880, .1, 'triangle', .13); tone(1320, .3, 'triangle', .13, .1); },
    ok: function () { tone(988, .09, 'triangle', .12); tone(1319, .18, 'triangle', .12, .08); },
    half: function () { tone(740, .16, 'triangle', .1); },
    miss: function () { tone(200, .24, 'sawtooth', .05, 0, 130); },
    star: function (i) { tone(1047 * Math.pow(1.26, i), .24, 'triangle', .13); },
    scan: function () { tone(260, .75, 'sine', .05, 0, 1300); },
    fanfare: function () { [523, 659, 784, 1047].forEach(function (f, i) { tone(f, .2, 'triangle', .12, i * .11); }); tone(1047, .7, 'triangle', .1, .44); tone(1319, .7, 'triangle', .07, .44); }
  };
  function buzz(ms) { if (!prof.mute && navigator.vibrate) try { navigator.vibrate(ms); } catch (e) { /* 진동 없음 */ } }
  function muteBtn() { return '<button class="ghost snd" data-mute aria-label="소리 켜고 끄기">' + (prof.mute ? '🔇' : '🔊') + '</button>'; }
  function toggleMute() { prof.mute = !prof.mute; save(KEY_PROF, prof); document.querySelectorAll('[data-mute]').forEach(function (b) { b.textContent = prof.mute ? '🔇' : '🔊'; }); if (!prof.mute) SFX.tool(); }

  /* ---------- 별 · 판독관 등급 · 훈장(모두 이 기기의 최고 기록에서 계산) ---------- */
  function starsOf(sc) { return sc >= 95 ? 3 : sc >= 80 ? 2 : sc >= 60 ? 1 : 0; }
  function starsHtml(n, cls) { var h = ''; for (var i = 0; i < 3; i++) h += '<i class="' + (i < n ? 'on' : '') + '" style="--i:' + i + '">★</i>'; return '<span class="stars ' + (cls || '') + '">' + h + '</span>'; }
  var RANKS = [{ n: '수습 판독관', s: 0 }, { n: '판독관', s: 3 }, { n: '선임 판독관', s: 6 }, { n: '수석 판독관', s: 10 }, { n: '마스터 판독관', s: 14 }];
  function totalStars() { var b = load(KEY_BEST, {}); return allProblems().reduce(function (n, p) { return n + (b[p.id] ? starsOf(b[p.id].score) : 0); }, 0); }
  function rankOf(n) { var r = 0; RANKS.forEach(function (x, i) { if (n >= x.s) r = i; }); return r; }
  function rankIco(r) { var h = ''; for (var i = 0; i < 5; i++) h += '<i class="' + (i <= r ? 'on' : '') + '"></i>'; return '<span class="chev">' + h + '</span>'; }
  var BADGES = [
    { id: 'first', ico: '🛫', n: '첫 비행', d: '임무 1개 통과(60점 이상)', t: function (b, ps) { return ps.some(function (p) { return b[p.id] && b[p.id].score >= 60; }); } },
    { id: 's', ico: '🎯', n: '명사수', d: 'S등급(95점 이상)', t: function (b, ps) { return ps.some(function (p) { return b[p.id] && b[p.id].score >= 95; }); } },
    { id: 'fast', ico: '⚡', n: '번개 판독', d: '제한시간 절반 안에 80점', t: function (b, ps) { return ps.some(function (p) { return b[p.id] && b[p.id].fast; }); } },
    { id: 'voice', ico: '📢', n: '하늘의 목소리', d: '스피커 방송 100점', t: function (b, ps) { return ps.some(function (p) { return b[p.id] && b[p.id].speech >= 100; }); } },
    { id: 'all', ico: '🗺️', n: '전 지역 정찰', d: '기본 임무 모두 ★1 이상', t: function (b) { return official.length > 0 && official.every(function (p) { return b[p.id] && b[p.id].score >= 60; }); } },
    { id: 'ace', ico: '🏆', n: '에이스', d: '기본 임무 모두 ★3', t: function (b) { return official.length > 0 && official.every(function (p) { return b[p.id] && b[p.id].score >= 95; }); } }
  ];
  /* ---------- 반 순위판(Firebase 실시간 데이터베이스를 REST 로 씀 — 따로 묶음 파일 없음) ----------
   * rooms/<반 번호 6자리>/<교육생 id> = { name, total, n, t, m: { <문제 id>: { s 점수, sp 방송, sec 걸린 초 } } }
   * 데이터베이스 주소는 config.json 의 rtdb. 비어 있으면 순위판은 설정 안내만 보여 줌. */
  var CFG = { rtdb: '' }, KEY_ROOM = 'dfind:room', KEY_BOARD = 'dfind:board';
  function rtdb() { return String(CFG.rtdb || '').trim().replace(/\/+$/, ''); }
  function roomUrl(code, id) { return rtdb() + '/rooms/' + code + (id ? '/' + id : '') + '.json'; }
  function myRoom() { return load(KEY_ROOM, null); }
  function myId() { if (!prof.pid) { prof.pid = 'u' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8); save(KEY_PROF, prof); } return prof.pid; }
  function newCode() { return String(100000 + Math.floor(Math.random() * 900000)); }
  function shortName(n) { return String(n || '').trim().slice(0, 12); }
  function joinRoom(code) {
    code = String(code || '').replace(/\D/g, '');
    if (!/^\d{6}$/.test(code)) { toast('반 번호 6자리를 넣어 주세요.'); return false; }
    save(KEY_ROOM, { code: code, at: Date.now() });
    toast('반 ' + code + ' 에 참여했습니다. 임무 결과가 순위판에 올라갑니다.');
    return true;
  }
  function rankList(all, mid) {
    return Object.keys(all || {}).map(function (id) {
      var v = all[id] || {}, m = v.m || {};
      var sc = mid === 'all' ? (v.total || 0) : (m[mid] ? m[mid].s : -1);
      var sec = mid === 'all' ? Object.keys(m).reduce(function (a, k) { return a + (m[k].sec || 0); }, 0) : (m[mid] ? m[mid].sec || 0 : 0);
      return { id: id, name: v.name || '?', score: sc, sec: sec, m: m, t: v.t || 0, n: Object.keys(m).length };
    }).filter(function (x) { return x.score >= 0; })
      .sort(function (a, b) { return b.score - a.score || a.sec - b.sec || a.t - b.t; });
  }
  // 임무 결과를 반 순위판에 보냄(그 반에서의 문제별 최고 기록을 통째로 덮어씀) → 내 순위
  function sendResult(pr, score, speech, sec) {
    var room = myRoom(); if (!room || !rtdb()) return Promise.resolve(null);
    var key = 'dfind:rbest:' + room.code, rb = load(key, {}), prev = rb[pr.id];
    if (!prev || score > prev.s || (score === prev.s && sec < prev.sec)) rb[pr.id] = { s: score, sp: speech || 0, sec: Math.round(sec) };
    save(key, rb);
    var total = Object.keys(rb).reduce(function (a, k) { return a + rb[k].s; }, 0);
    var body = { name: shortName(prof.name) || '이름 없음', total: total, n: Object.keys(rb).length, t: Date.now(), m: rb };
    return fetch(roomUrl(room.code, myId()), { method: 'PUT', body: JSON.stringify(body) })
      .then(function (r) { if (!r.ok) throw new Error('put ' + r.status); return fetch(roomUrl(room.code)); })
      .then(function (r) { if (!r.ok) throw new Error('get ' + r.status); return r.json(); })
      .then(function (all) { var list = rankList(all, 'all'), i = list.findIndex(function (x) { return x.id === myId(); }); return { code: room.code, rank: i + 1, n: list.length }; });
  }

  function badgesGot() { var b = load(KEY_BEST, {}), ps = allProblems(); return BADGES.filter(function (x) { return x.t(b, ps); }).map(function (x) { return x.id; }); }

  var app = document.getElementById('app');
  var official = [];
  var view = null; // 지금 화면이 쓰는 정리 함수(타이머 · 이벤트)

  /* ---------- 작은 도구 ---------- */
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function load(key, def) { try { var v = JSON.parse(localStorage.getItem(key)); return v == null ? def : v; } catch (e) { return def; } }
  function save(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); return true; }
    catch (e) { toast('저장 공간이 꽉 찼습니다. 안 쓰는 문제를 지우거나 파일로 내보낸 뒤 지워 주세요.'); return false; }
  }
  var toastT;
  function toast(msg) { var t = $('#toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('on'); }, 3200); }
  function mine() { return load(KEY_MINE, []); }
  function allProblems() { return official.concat(mine()); }
  function findProblem(id) { return allProblems().filter(function (p) { return p.id === id; })[0]; }
  function isMine(id) { return mine().some(function (p) { return p.id === id; }); }
  function newId() { return 'm' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  function fmtTime(s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function download(name, text) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([text], { type: 'application/json' }));
    a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function setView(cleanup) { if (view) view(); view = cleanup || null; }

  /* ---------- 그림 판(훈련 · 만들기 공용) ---------- */
  // stage 안에 그림을 '잘리지 않게' 맞추고, 확대 단추로 키움. 누르면 onTap(x, y) — 그림 비율 좌표.
  function makeStage(stage, src, onTap, onReady, feedHtml) {
    stage.innerHTML = '<div class="feed">' + (feedHtml || '') + '</div><div class="view"><div class="scroller"><div class="pic"><img alt=""><div class="xh"></div><div class="layer"></div><div class="fx"></div></div></div><div class="scanbar"></div>' +
      '<div class="hudc"></div><div class="zoom"><button data-z="-" aria-label="작게">−</button><span>100%</span><button data-z="+" aria-label="크게">+</button></div></div>';
    var scroller = $('.scroller', stage), pic = $('.pic', stage), img = $('img', pic), label = $('.zoom span', stage);
    var zoom = 1, aspect = 1.6;
    function fit() {
      var w = scroller.clientWidth - 8, h = scroller.clientHeight - 8;
      var base = Math.max(50, Math.min(w, h * aspect));
      pic.style.width = Math.round(base * zoom) + 'px';
      label.textContent = Math.round(zoom * 100) + '%';
    }
    img.onload = function () { aspect = img.naturalWidth / img.naturalHeight || 1.6; fit(); if (onReady) onReady(); };
    img.src = src;
    stage.querySelector('.zoom').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var old = zoom;
      zoom = b.dataset.z === '+' ? Math.min(4, zoom + 0.5) : Math.max(1, zoom - 0.5);
      if (zoom === old) return;
      // 화면 가운데를 기준으로 확대
      var cx = (scroller.scrollLeft + scroller.clientWidth / 2) / pic.offsetWidth;
      var cy = (scroller.scrollTop + scroller.clientHeight / 2) / pic.offsetHeight;
      fit();
      scroller.scrollLeft = cx * pic.offsetWidth - scroller.clientWidth / 2;
      scroller.scrollTop = cy * pic.offsetHeight - scroller.clientHeight / 2;
    });
    pic.addEventListener('click', function (e) {
      var r = pic.getBoundingClientRect();
      onTap((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height, r);
    });
    window.addEventListener('resize', fit);
    return {
      layer: $('.layer', pic), fx: $('.fx', pic), pic: pic, feed: $('.feed', stage),
      aspect: function () { return aspect; },
      destroy: function () { window.removeEventListener('resize', fit); }
    };
  }
  // 두 점 사이 거리(그림 가로 비율 단위)
  function dist(ax, ay, bx, by, aspect) { var dx = ax - bx, dy = (ay - by) / aspect; return Math.sqrt(dx * dx + dy * dy); }
  function missionNo(p) { var i = allProblems().findIndex(function (x) { return x.id === p.id; }); return 'MISSION ' + ('0' + (i + 1)).slice(-2); }
  function chipsOf(p) {
    return '<div class="chips"><span>🎯 ' + p.targets.length + '곳</span><span>⏱ ' + p.time + '초</span>' + (p.alt ? '<span>▲ ' + p.alt + 'm</span>' : '') +
      (p.targets.some(function (t) { return t.speaker; }) ? '<span class="spkc">📢 스피커</span>' : '') + '</div>';
  }
  function legendHtml() { return '<div class="legend">' + TYPE_KEYS.map(function (k) { return '<span><i class="dot" style="background:' + TYPES[k].color + ';color:' + TYPES[k].color + '"></i>' + TYPES[k].name + '</span>'; }).join('') + '</div>'; }
  function tgStyle(t) { return 'left:' + (t.x * 100) + '%;top:' + (t.y * 100) + '%;width:' + (t.r * 200) + '%;aspect-ratio:1;border-color:' + TYPES[t.type].color; }

  /* ---------- 첫 화면 ---------- */
  function renderHome() {
    var best = load(KEY_BEST, {});
    function card(p, own) {
      var b = best[p.id];
      return '<div class="card' + (b ? ' done' : '') + '"><div class="thumb" data-play="' + esc(p.id) + '" style="background-image:url(\'' + esc(p.img) + '\')"><div class="hudc"></div><span class="playi">▶</span></div>' +
        '<span class="tag">' + missionNo(p) + '</span>' + (b ? '<span class="bestb">최고 ' + b.score + '</span>' : '<span class="bestb new">NEW</span>') +
        '<div class="body"><div class="t"><h3>' + esc(p.title) + '</h3>' + starsHtml(b ? starsOf(b.score) : 0) + '</div>' + chipsOf(p) +
        '<div class="row"><button class="main" data-play="' + esc(p.id) + '">▶ 훈련 시작</button>' +
        (own ? '<button data-edit="' + esc(p.id) + '">고치기</button><button data-export="' + esc(p.id) + '">파일로</button><button class="danger" data-del="' + esc(p.id) + '">지우기</button>' : '') +
        '</div></div></div>';
    }
    var m = mine(), all = allProblems();
    var tried = all.filter(function (p) { return best[p.id]; });
    var avg = tried.length ? Math.round(tried.reduce(function (s, p) { return s + best[p.id].score; }, 0) / tried.length) : null;
    var room = myRoom();
    var stars = totalStars(), maxStars = all.length * 3, rk = rankOf(stars), nextR = RANKS[rk + 1], got = badgesGot();
    var nextP = all.filter(function (p) { return !best[p.id] || starsOf(best[p.id].score) < 3; })[0] || all[0];
    var slides = official.map(function (p, i) { return '<div class="' + (i === 0 ? 'on' : '') + '" style="background-image:url(\'' + esc(p.img) + '\')"></div>'; }).join('');
    app.innerHTML =
      '<div class="home">' +
      '<div class="hero"><div class="slides">' + slides + '</div><div class="scanl"></div>' +
      '<div class="ht"><div class="eyebrow">DRONE RECON TRAINING · 지휘역량강화센터</div>' +
      '<h1 class="logo">찾아라!<br><b>드론 판독 훈련</b></h1>' +
      '<p>드론이 보내온 현장 화면에서 지휘관이 먼저 알아야 할 것을 찾아 누르세요. 제출하면 정답 위치와 해설이 바로 나옵니다.</p>' +
      '<div class="cta">' + (nextP ? '<button class="main big" data-play="' + esc(nextP.id) + '">▶ 작전 개시 <small>' + esc(missionNo(nextP)) + '</small></button>' : '') + muteBtn() + '<button class="ghost brd" data-board>📡 반 순위판<small>교관용</small></button></div>' +
      legendHtml() + '</div>' +
      '<div class="pilot"><div class="ph"><span class="eyebrow">PILOT</span>' + rankIco(rk) + '</div>' +
      '<input class="callsign" data-name maxlength="12" placeholder="콜사인(별명) 입력" value="' + esc(prof.name) + '" aria-label="콜사인">' +
      '<div class="rank">' + RANKS[rk].n + '</div>' +
      '<div class="xp"><i style="width:' + (maxStars ? Math.round(stars / maxStars * 100) : 0) + '%"></i></div>' +
      '<div class="xpt"><span>★ ' + stars + ' / ' + maxStars + '</span><span>' + (nextR ? '다음 등급까지 ★' + (nextR.s - stars) : '최고 등급') + '</span></div>' +
      '<div class="pk"><div><b>' + tried.length + '</b><span>완료 임무</span></div><div><b>' + (avg == null ? '—' : avg) + '</b><span>평균 최고점</span></div><div><b>' + got.length + '</b><span>훈장</span></div></div>' +
      (room ? '<div class="roomst"><span>📡 반 <b>' + esc(room.code) + '</b> 참여 중</span><button data-leave>나가기</button></div>' + (prof.name ? '' : '<div class="warnn">콜사인을 넣어야 순위판에 이름이 나옵니다.</div>')
        : '<div class="join"><input data-code inputmode="numeric" maxlength="6" placeholder="반 번호 6자리" aria-label="반 번호"><button data-join>반 참여</button></div>') +
      '</div></div>' +
      '<div class="sec"><div class="sec-h"><h2>임무 선택</h2><span class="grow"></span></div><div class="cards">' + official.map(function (p) { return card(p, false); }).join('') + '</div>' +
      '<div class="sec-h"><h2>훈장</h2><span class="grow"></span><span class="hint">' + got.length + ' / ' + BADGES.length + '</span></div>' +
      '<div class="badges">' + BADGES.map(function (x) { var on = got.indexOf(x.id) >= 0; return '<div class="badge' + (on ? ' on' : '') + '"><span class="bi">' + (on ? x.ico : '🔒') + '</span><div><b>' + x.n + '</b><span>' + x.d + '</span></div></div>'; }).join('') + '</div>' +
      '<div class="sec-h"><h2>내가 만든 문제</h2><span class="grow"></span><button class="main" data-new>＋ 문제 만들기</button><button data-import>파일 가져오기</button></div>' +
      (m.length ? '<div class="cards">' + m.map(function (p) { return card(p, true); }).join('') + '</div>'
        : '<div class="empty">아직 없습니다. [＋ 문제 만들기]에서 드론 사진을 올리고 정답 위치를 찍으면 됩니다.</div>') +
      '<p class="foot">· 문제마다 그림 출처(교안 사진 · 생성 그림)를 표시했습니다. 별 · 등급 · 훈장은 이 기기의 최고 기록으로 계산합니다.<br>· 내가 만든 문제와 점수는 <b>이 기기의 이 브라우저에만</b> 저장됩니다. 다른 기기에서 쓰려면 [파일로] 내보낸 뒤 그 기기에서 [파일 가져오기] 하세요.<br>· 사진에 사람 얼굴 · 차량 번호판이 보이면 가린 뒤 올려 주세요.</p>' +
      '</div></div>';
    // 배경 장면이 천천히 바뀜
    var sl = app.querySelectorAll('.hero .slides div'), si = 0;
    var slideT = sl.length > 1 ? setInterval(function () { sl[si].classList.remove('on'); si = (si + 1) % sl.length; sl[si].classList.add('on'); }, 6000) : null;
    setView(function () { clearInterval(slideT); });
    var nm = $('[data-name]');
    nm.onchange = nm.onblur = function () { prof.name = nm.value.trim(); save(KEY_PROF, prof); };
    app.onclick = function (e) {
      var b = e.target.closest('[data-play],[data-edit],[data-export],[data-del],[data-new],[data-import],[data-mute],[data-board],[data-join],[data-leave]'); if (!b) return;
      if (b.hasAttribute('data-mute')) { toggleMute(); return; }
      if (b.hasAttribute('data-board')) { location.hash = '#/board'; return; }
      if (b.hasAttribute('data-leave')) { if (confirm('반 순위판에서 나갈까요? 이미 올라간 기록은 순위판에 남습니다.')) { localStorage.removeItem(KEY_ROOM); renderHome(); } return; }
      if (b.hasAttribute('data-join')) {
        prof.name = nm.value.trim(); save(KEY_PROF, prof);
        if (!prof.name) { toast('먼저 콜사인(별명)을 넣어 주세요. 실명 대신 별명이나 조 번호를 쓰세요.'); nm.focus(); return; }
        if (joinRoom($('[data-code]').value)) renderHome();
        return;
      }
      SFX.tool();
      if (b.dataset.play) location.hash = '#/play/' + b.dataset.play;
      else if (b.dataset.edit) location.hash = '#/edit/' + b.dataset.edit;
      else if (b.hasAttribute('data-new')) location.hash = '#/edit/new';
      else if (b.dataset.export) { var p = findProblem(b.dataset.export); download('드론판독-' + p.title + '.json', JSON.stringify({ kind: 'drone-find', v: 1, problems: [p] })); }
      else if (b.dataset.del) {
        var q = findProblem(b.dataset.del);
        if (confirm('「' + q.title + '」 문제를 지울까요? 되살릴 수 없습니다.')) { save(KEY_MINE, mine().filter(function (x) { return x.id !== q.id; })); renderHome(); }
      } else if (b.hasAttribute('data-import')) importFile();
    };
  }
  function importFile() {
    var inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json';
    inp.onchange = function () {
      var f = inp.files[0]; if (!f) return;
      f.text().then(function (txt) {
        var d = JSON.parse(txt);
        if (!d || d.kind !== 'drone-find' || !Array.isArray(d.problems)) throw new Error('kind');
        var list = mine();
        d.problems.forEach(function (p) {
          if (!p.img || !Array.isArray(p.targets)) return;
          p.id = newId(); list.push(p);
        });
        if (save(KEY_MINE, list)) { toast(d.problems.length + '개 문제를 가져왔습니다.'); renderHome(); }
      }).catch(function () { toast('이 앱에서 내보낸 문제 파일(.json)이 아닙니다.'); });
    };
    inp.click();
  }

  /* ---------- 훈련 ---------- */
  function renderPlay(id) {
    var p = findProblem(id);
    if (!p) { location.hash = '#/'; return; }
    var marks = [], cur = 'hazard', left = p.time, started = false, done = false, timerId = null, t0 = 0, used = 0;
    var casts = [], hasSpeaker = p.targets.some(function (t) { return t.speaker; }); // casts: 드론 스피커 방송 {x, y, lines, rep}
    app.innerHTML =
      '<div class="bar"><button class="ghost" data-home aria-label="목록">← 목록</button><div class="ttl"><span class="eyebrow">' + missionNo(p) + '</span><h1>' + esc(p.title) + '</h1></div>' +
      muteBtn() + '<div class="timer">' + fmtTime(left) + '</div><div class="tline" style="width:100%"></div></div>' +
      '<div class="work"><div class="stage"></div><div class="side"><div class="scroll"></div><div class="act"></div></div></div>';
    var stageEl = $('.stage'), sideScroll = $('.side .scroll'), act = $('.side .act'), timerEl = $('.timer'), tline = $('.tline');
    var st = makeStage(stageEl, p.img, tap, null,
      '<span class="rec">REC <span data-rec>0:00</span></span>' + (p.alt ? '<span>ALT <b>' + p.alt + '</b>m</span>' : '') + '<span class="opt dim">CAM 1 · 광각 · 정지 비행</span><span class="fill"></span><span>BAT <b data-bat>98</b>%</span>');
    var recEl = $('[data-rec]', st.feed), batEl = $('[data-bat]', st.feed);

    function cover() {
      var c = document.createElement('div'); c.className = 'cover';
      c.innerHTML = '<div class="brief"><div class="eyebrow">' + missionNo(p) + ' · BRIEFING</div><h2>' + esc(p.title) + '</h2>' +
        '<div class="shot" style="background-image:url(\'' + esc(p.img) + '\')"><div class="hudc"></div></div>' +
        '<div>' + esc(p.situation) + '</div>' +
        '<div class="metas"><div><b>' + p.targets.length + '곳</b><span>찾을 곳</span></div><div><b>' + p.time + '초</b><span>제한시간</span></div>' + (p.alt ? '<div><b>' + p.alt + 'm</b><span>촬영 고도</span></div>' : '<div><b>' + (hasSpeaker ? '가능' : '없음') + '</b><span>📢 스피커</span></div>') + '</div>' +
        '<div class="hint">종류를 고르고 사진을 눌러 표시하세요. 표시를 다시 누르면 지워지고, 엉뚱한 곳을 표시하면 감점입니다.</div>' +
        (hasSpeaker ? '<div class="hint spkhint">📢 이 현장에서는 <b>드론 스피커</b>를 쓸 수 있습니다. [📢 스피커 방송]을 고르고 방송할 사람 위를 누르면, 보낼 말을 골라 방송합니다.</div>' : '') +
        '<button class="main">▶ 작전 시작</button></div>';
      $('.work').appendChild(c);
      $('button', c).onclick = function () { c.remove(); launch(); };
    }
    // 이륙: 3 · 2 · 1 → 카메라가 초점을 잡으며 내려옴 → 시작
    var later = [];
    function after(ms, fn) { later.push(setTimeout(fn, ms)); }
    function launch() {
      var v = $('.view', stageEl), o = document.createElement('div'); o.className = 'launch';
      v.appendChild(o); stageEl.classList.add('boot');
      var seq = ['3', '2', '1', 'TAKE OFF'], step = RM ? 250 : 650;
      seq.forEach(function (t, i) {
        after(i * step, function () {
          o.innerHTML = '<b class="' + (i === 3 ? 'go' : '') + '">' + t + '</b><span>' + (i === 3 ? '드론 이륙 · 영상 수신' : '이륙 준비') + '</span>';
          if (i === 3) { SFX.go(); buzz(40); stageEl.classList.remove('boot'); } else SFX.count();
        });
      });
      after(seq.length * step + 150, function () { o.remove(); start(); });
    }
    var lastSec = 99;
    function ripple(x, y, color) {
      if (RM) return;
      var r = document.createElement('div'); r.className = 'rip'; r.style.cssText = 'left:' + (x * 100) + '%;top:' + (y * 100) + '%;--c:' + color;
      st.fx.appendChild(r); setTimeout(function () { r.remove(); }, 650);
    }
    function start() {
      started = true; t0 = Date.now();
      timerId = setInterval(function () {
        left = p.time - (Date.now() - t0) / 1000;
        timerEl.textContent = fmtTime(left);
        timerEl.classList.toggle('low', left <= 10);
        tline.style.width = Math.max(0, left / p.time * 100) + '%';
        var el = (Date.now() - t0) / 1000;
        recEl.textContent = fmtTime(el); batEl.textContent = Math.max(5, Math.round(98 - 24 * el / p.time));
        var sec = Math.ceil(left);
        if (left > 0 && sec <= 10 && sec !== lastSec) { lastSec = sec; SFX.tick(); }
        stageEl.classList.toggle('warn', left > 0 && left <= 10);
        if (left <= 0) { toast('시간이 끝났습니다.'); submit(); }
      }, 250);
    }
    function tap(x, y, rect) {
      if (!started || done) return;
      var hitR = 22 / rect.width; // 손가락 기준 22px 안이면 '그 표시를 누른 것'
      if (cur === 'speaker') {
        for (var j = casts.length - 1; j >= 0; j--) {
          if (dist(x, y, casts[j].x, casts[j].y, st.aspect()) < hitR * 1.4) { composer(j); return; }
        }
        casts.push({ x: x, y: y, lines: [], rep: true }); SFX.tap(); buzz(12); ripple(x, y, '#ff8a1f'); drawMarks(); side(); composer(casts.length - 1); return;
      }
      for (var i = marks.length - 1; i >= 0; i--) {
        if (dist(x, y, marks[i].x, marks[i].y, st.aspect()) < hitR) { marks.splice(i, 1); SFX.erase(); drawMarks(); side(); return; }
      }
      marks.push({ x: x, y: y, type: cur }); SFX.tap(); buzz(12); ripple(x, y, TYPES[cur].color); drawMarks(); side();
    }
    function drawMarks(res) {
      var h = '';
      var rv = res && res.reveal, D0 = 0.8, DS = RM ? 0.05 : 0.32;
      if (res) res.targets.forEach(function (t, i) {
        h += '<div class="tg' + (t.st === 'no' ? ' miss' : '') + (rv ? ' rv' : '') + '" data-i="' + i + '" style="' + tgStyle(t.t) + (rv ? ';animation-delay:' + (D0 + i * DS) + 's' : '') + '"><i>' + (i + 1) + '</i></div>';
      });
      marks.forEach(function (m, i) {
        var c = res ? ' res-' + res.marks[i] : '';
        h += '<div class="mk' + c + '" style="left:' + (m.x * 100) + '%;top:' + (m.y * 100) + '%;--c:' + TYPES[m.type].color + (rv ? ';--d:' + (D0 + res.targets.length * DS) + 's' : '') + '"></div>';
      });
      casts.forEach(function (c, i) {
        var rc = res && res.casts ? ' spk-' + res.casts[i] : '';
        h += '<div class="spk' + rc + '" data-cast="' + i + '" style="left:' + (c.x * 100) + '%;top:' + (c.y * 100) + '%">📢</div>';
      });
      st.layer.innerHTML = h;
    }
    // 방송 창: 문장 꾸러미에서 골라 순서대로 쌓고 [방송하기]
    var poolOrder = poolOf(p).slice().sort(function () { return Math.random() - 0.5; });
    function composer(i) {
      var c = casts[i];
      var box = document.createElement('div'); box.className = 'cover';
      $('.work').appendChild(box);
      function draw() {
        box.innerHTML = '<div class="brief spkbox"><h2>📢 드론 스피커 방송</h2>' +
          '<div class="hint">보낼 말을 눌러 순서대로 쌓으세요(다시 누르면 뺌). 프로펠러 소음 때문에 <b>짧게</b>, 꼭 필요한 말만.</div>' +
          '<div class="pool">' + poolOrder.map(function (l) {
            var k = c.lines.indexOf(l.id);
            return '<button data-line="' + l.id + '" class="' + (k >= 0 ? 'on' : '') + '">' + (k >= 0 ? '<b>' + (k + 1) + '</b>' : '<b>＋</b>') + esc(l.text) + '</button>';
          }).join('') + '</div>' +
          '<div class="script"><div class="hint">방송 순서 · ' + c.lines.length + '줄</div>' +
          (c.lines.length ? '<ol>' + c.lines.map(function (id) { return '<li>' + esc(lineOf(p, id).text) + '</li>'; }).join('') + '</ol>' : '<div class="hint">아직 고른 말이 없습니다.</div>') + '</div>' +
          '<label class="rep"><input type="checkbox" data-rep' + (c.rep ? ' checked' : '') + '> 같은 내용 2번 반복(소음 속에서 잘 들리게)</label>' +
          '<div class="row2"><button class="danger" data-castdel>방송 지우기</button><button data-close>닫기</button><button class="main" data-air' + (c.lines.length ? '' : ' disabled') + '>▶ 방송하기</button></div></div>';
      }
      box.onclick = function (e) {
        e.stopPropagation();
        var b = e.target.closest('[data-line],[data-close],[data-air],[data-castdel]'); if (!b) return;
        SFX.tool();
        if (b.dataset.line) {
          var k = c.lines.indexOf(b.dataset.line);
          if (k >= 0) c.lines.splice(k, 1); else c.lines.push(b.dataset.line);
          draw();
        } else if (b.hasAttribute('data-close')) { stopSpeak(); box.remove(); side(); }
        else if (b.hasAttribute('data-castdel')) { stopSpeak(); casts.splice(i, 1); box.remove(); drawMarks(); side(); }
        else if (b.hasAttribute('data-air')) {
          var el = st.layer.querySelector('.spk[data-cast="' + i + '"]');
          c.aired = true; box.remove(); side();
          if (el) el.classList.add('air'); SFX.go(); buzz(30);
          speak(c.lines.map(function (id) { return lineOf(p, id).text; }).join(' '), c.rep ? 2 : 1, function () {
            var e2 = st.layer.querySelector('.spk[data-cast="' + i + '"]'); if (e2) e2.classList.remove('air');
          });
        }
      };
      box.onchange = function (e) { if (e.target.hasAttribute('data-rep')) c.rep = e.target.checked; };
      draw();
    }
    function side() {
      if (done) return;
      var cnt = {}; marks.forEach(function (m) { cnt[m.type] = (cnt[m.type] || 0) + 1; });
      var segs = '';
      for (var i = 0; i < Math.max(p.targets.length, marks.length); i++) segs += '<i class="' + (i < marks.length ? (i < p.targets.length ? 'on' : 'over') : '') + '"></i>';
      sideScroll.innerHTML = '<div class="lbl sitl">상황</div><div class="sit">' + esc(p.situation) + '</div>' +
        '<div class="lbl">표시 도구<span class="opt">키보드 1~' + (TYPE_KEYS.length + (hasSpeaker ? 1 : 0)) + '</span></div>' +
        '<div class="types">' + TYPE_KEYS.map(function (k) {
          return '<button data-type="' + k + '" class="' + (k === cur ? 'on' : '') + '" style="--c:' + TYPES[k].color + '"><i class="dot" style="background:' + TYPES[k].color + ';color:' + TYPES[k].color + '"></i>' + TYPES[k].name + '<b>' + (cnt[k] || 0) + '</b></button>';
        }).join('') +
        (hasSpeaker ? '<button data-type="speaker" class="spkbtn' + (cur === 'speaker' ? ' on' : '') + '">📢 드론 스피커 방송<b>' + casts.length + '</b></button>' : '') + '</div>' +
        '<div class="lbl">진행<span class="num">' + marks.length + ' / ' + p.targets.length + '</span></div><div class="prog">' + segs + '</div>' +
        '<div class="hint">표시를 다시 누르면 지워집니다. ＋ 단추로 확대할 수 있습니다.</div>';
      act.innerHTML = '<button class="main" data-submit>제출</button>';
    }
    function submit() {
      if (done) return;
      done = true; clearInterval(timerId);
      used = Math.min(p.time, (Date.now() - t0) / 1000);
      stopSpeak();
      document.querySelectorAll('.work .cover').forEach(function (c) { c.remove(); });
      var res = grade(p, marks, st.aspect());
      var starsBefore = totalStars(), rankBefore = rankOf(starsBefore), badgesBefore = badgesGot();
      // 방송 채점: 스피커 대상 정답마다 그 근처(반지름의 1.5배 안)에서 한 방송 중 가장 가까운 것을 봄
      res.casts = casts.map(function () { return 'no'; });
      res.speech = p.targets.filter(function (t) { return t.speaker; }).map(function (t) {
        var bi = -1, bd = 1e9;
        casts.forEach(function (c, ci) { var d = dist(c.x, c.y, t.x, t.y, st.aspect()); if (d <= t.r * 1.5 && d < bd && c.lines.length) { bd = d; bi = ci; } });
        if (bi < 0) return { t: t, none: true };
        res.casts[bi] = 'ok';
        return { t: t, c: casts[bi], g: gradeSpeech(p, casts[bi].lines) };
      });
      res.reveal = true; drawMarks(res); res.reveal = false; lastRes = res;
      var best = load(KEY_BEST, {});
      var prev = best[p.id];
      var spBest = res.speech.reduce(function (m, s) { return Math.max(m, s.g ? s.g.score : 0); }, 0);
      var nb = { score: Math.max(res.score, prev ? prev.score : 0), found: prev && prev.score > res.score ? prev.found : res.found,
        speech: Math.max(spBest, prev && prev.speech || 0), fast: !!(prev && prev.fast) || (res.score >= 80 && used <= p.time / 2) };
      best[p.id] = nb; save(KEY_BEST, best);
      var newStars = starsOf(res.score), rankAfter = rankOf(totalStars());
      var newBadges = badgesGot().filter(function (x) { return badgesBefore.indexOf(x) < 0; });
      // 정답 하나씩 공개(소리) → 점수 올라감 → 별 → 등급 · 훈장
      var D0 = 0.8, DS = RM ? 0.05 : 0.32, tEnd = (D0 + res.targets.length * DS) * 1000;
      stageEl.classList.add('scanning'); SFX.scan();
      after(D0 * 1000, function () { stageEl.classList.remove('scanning'); });
      res.targets.forEach(function (r, i) { after((D0 + i * DS) * 1000 + 60, function () { SFX[r.st === 'ok' ? 'ok' : r.st === 'half' ? 'half' : 'miss'](); }); });
      after(tEnd, function () {
        var ring = $('.ring', sideScroll), num = ring && $('b', ring), t1 = performance.now(), dur = RM ? 50 : 900;
        if (!ring) return;
        (function upd(now) {
          var k = Math.min(1, (now - t1) / dur), v = Math.round(res.score * (1 - Math.pow(1 - k, 3)));
          num.textContent = v; ring.style.setProperty('--p', v);
          if (k < 1) requestAnimationFrame(upd);
          else {
            $('.score', sideScroll).classList.add('fin');
            for (var j = 0; j < newStars; j++) (function (j) { after(j * 260, function () { SFX.star(j); buzz(20); }); })(j);
            after(newStars * 260 + 400, function () { celebrate(rankAfter > rankBefore ? rankAfter : -1, newBadges); });
          }
        })(t1);
      });
      var stName = { ok: '찾음', half: '위치만 맞음', no: '놓침' };
      var g = res.score >= 95 ? 'S' : res.score >= 80 ? 'A' : res.score >= 60 ? 'B' : res.score >= 40 ? 'C' : 'D';
      var rc = res.score >= 80 ? 'var(--ok)' : res.score >= 50 ? 'var(--half)' : 'var(--bad)';
      sideScroll.innerHTML =
        '<div class="mc"><span class="eyebrow">MISSION ' + (res.score >= 60 ? 'COMPLETE' : 'FAILED') + '</span>' + (prof.name ? '<span>' + esc(prof.name) + ' 판독관</span>' : '') + '</div>' +
        '<div class="score"><div class="ring" style="--p:0;--rc:' + rc + '"><span><b>0</b>점</span></div>' +
        '<div><div class="grade">판독 등급<b class="g' + g + '">' + g + '</b></div>' + starsHtml(newStars, 'big') + (prev && res.score > prev.score ? '<div class="newbest">최고 점수 갱신!</div>' : '') + '</div></div>' +
        '<div class="stats"><div><b>' + res.found + '/' + p.targets.length + '</b><span>찾음</span></div><div><b>' + res.wrong + '</b><span>오표시</span></div><div><b>' + fmtTime(used) + '</b><span>걸린 시간</span></div></div>' +
        (myRoom() ? '<div class="rsend" data-rsend>📡 반 순위판에 보내는 중…</div>' : '') +
        '<div class="lbl">정답 해설</div>' +
        '<div class="items">' + res.targets.map(function (r, i) {
          var t = r.t;
          return '<div class="item" data-i="' + i + '" style="border-left-color:' + TYPES[t.type].color + '"><div class="h">' + (i + 1) + '. ' + esc(t.label) +
            '<span class="st ' + r.st + '">' + stName[r.st] + '</span></div><p>[' + TYPES[t.type].name + '] ' + esc(t.why || '') + '</p></div>';
        }).join('') + '</div>' +
        speechHtml(res) +
        '<div class="hint">목록을 누르면 사진에서 그 위치가 깜빡입니다. ✓ 맞음 · △ 위치는 맞고 종류가 다름 · ✕ 정답 아님</div>';
      function push() {
        var el = $('[data-rsend]', sideScroll); if (!el) return;
        el.className = 'rsend'; el.textContent = '📡 반 순위판에 보내는 중…';
        sendResult(p, res.score, spBest, used).then(function (r) {
          if (!r) { el.textContent = rtdb() ? '' : '📡 순위판이 아직 설정되지 않았습니다(교관에게 알려 주세요).'; return; }
          el.className = 'rsend ok'; el.innerHTML = '📡 반 ' + esc(r.code) + ' 순위 <b>' + r.rank + '위</b> / ' + r.n + '명';
        }).catch(function () {
          el.className = 'rsend bad'; el.innerHTML = '📡 순위판에 보내지 못했습니다. 인터넷 연결을 확인하세요. <button data-resend>다시 보내기</button>';
        });
      }
      push(); resend = push;
      var list = allProblems(), idx = list.findIndex(function (x) { return x.id === p.id; }), next = list[idx + 1];
      act.innerHTML = '<button data-retry>다시 풀기</button>' + (next ? '<button class="main" data-next="' + esc(next.id) + '">다음 문제</button>' : '<button class="main" data-home>목록으로</button>');
    }
    // 등급 상승 · 새 훈장 알림
    function celebrate(rank, badges) {
      if (rank < 0 && !badges.length) return;
      var o = document.createElement('div'); o.className = 'cover celeb';
      o.innerHTML = '<div class="cbox">' + (rank >= 0 ? '<div class="eyebrow">RANK UP</div>' + rankIco(rank) + '<h2>' + RANKS[rank].n + '</h2><p>등급이 올랐습니다!</p>' : '<div class="eyebrow">NEW MEDAL</div>') +
        (badges.length ? '<div class="badges">' + badges.map(function (id) { var x = BADGES.filter(function (b) { return b.id === id; })[0];
          return '<div class="badge on"><span class="bi">' + x.ico + '</span><div><b>' + x.n + '</b><span>' + x.d + '</span></div></div>'; }).join('') + '</div>' : '') +
        '<button class="main">확인</button></div>';
      $('.work').appendChild(o); SFX.fanfare(); buzz([30, 60, 30]);
      o.onclick = function (e) { if (e.target.closest('button') || e.target === o) o.remove(); };
    }
    function speechHtml(res) {
      if (!res.speech.length) return '';
      var wrongCasts = res.casts.filter(function (r) { return r === 'no'; }).length;
      return '<div class="spkres"><h3>📢 드론 스피커 방송</h3>' + res.speech.map(function (s, k) {
        if (s.none) return '<div class="sp"><div class="h">' + esc(s.t.label) + '<span class="st no">방송 안 함</span></div>' +
          '<p>이 사람에게는 드론 스피커로 행동 요령을 알려 줄 수 있었음. 구조대가 닿기 전까지 할 일을 알려 주면 생존 가능성이 높아짐.</p></div>';
        var g = s.g;
        return '<div class="sp"><div class="h">' + esc(s.t.label) + '<span class="st ' + (g.score >= 80 ? 'ok' : g.score >= 50 ? 'half' : 'no') + '">방송 ' + g.score + '점</span></div>' +
          '<ol class="lines">' + s.c.lines.map(function (id) { var l = lineOf(p, id);
            return '<li class="' + (l.good ? 'good' : 'bad') + '"><b>' + (l.good ? '✓' : '✕') + '</b> ' + esc(l.text) + '<small>' + esc(l.why) + '</small></li>'; }).join('') + '</ol>' +
          (g.missed.length ? '<p><b>빠진 말</b></p><ul class="lines">' + g.missed.map(function (l) { return '<li class="miss">' + esc(l.text) + '<small>' + esc(l.why) + '</small></li>'; }).join('') + '</ul>' : '') +
          g.notes.map(function (n) { return '<p>· ' + esc(n) + '</p>'; }).join('') +
          '<p class="resp">' + (g.heard ? '🙌 대상자가 손을 흔들어 응답함 → 방송이 들린 것을 확인함.' : '❔ 들었는지 확인할 신호를 정하지 않아, 방송이 들렸는지 알 수 없음.') + '</p>' +
          '<button data-replay="' + k + '">▶ 다시 들어 보기</button></div>';
      }).join('') +
      (wrongCasts ? '<p class="hint">스피커 대상이 아닌 곳에서 한 방송 ' + wrongCasts + '건(사진에 ✕).</p>' : '') + '</div>';
    }
    var lastRes = null, resend = null;
    app.onclick = function (e) {
      var b = e.target.closest('[data-type],[data-submit],[data-retry],[data-next],[data-home],[data-replay],[data-mute],[data-resend],.item,.spk'); if (!b) return;
      if (b.hasAttribute('data-mute')) { toggleMute(); return; }
      if (b.hasAttribute('data-resend')) { if (resend) resend(); return; }
      if (b.dataset.type) { cur = b.dataset.type; SFX.tool(); side(); }
      else if (b.dataset.replay) { var sp = lastRes && lastRes.speech[+b.dataset.replay]; if (sp && sp.c) speak(sp.c.lines.map(function (id) { return lineOf(p, id).text; }).join(' '), 1); }
      else if (b.classList.contains('spk')) { if (!done) composer(+b.dataset.cast); }
      else if (b.hasAttribute('data-submit')) {
        if (marks.length === 0 && !confirm('아직 표시한 곳이 없습니다. 그래도 제출할까요?')) return;
        submit();
      }
      else if (b.hasAttribute('data-retry')) renderPlay(id);
      else if (b.dataset.next) location.hash = '#/play/' + b.dataset.next;
      else if (b.hasAttribute('data-home')) location.hash = '#/';
      else if (b.classList.contains('item')) {
        var tg = st.layer.querySelector('.tg[data-i="' + b.dataset.i + '"]');
        if (tg) { tg.classList.remove('flash'); void tg.offsetWidth; tg.classList.add('flash'); tg.scrollIntoView({ block: 'center', inline: 'center', behavior: 'smooth' }); }
      }
    };
    function onKey(e) {
      if (!started || done || document.querySelector('.work .cover') || /input|textarea|select/i.test(e.target.tagName)) return;
      var keys = TYPE_KEYS.concat(hasSpeaker ? ['speaker'] : []), n = +e.key;
      if (n >= 1 && n <= keys.length) { cur = keys[n - 1]; SFX.tool(); side(); }
    }
    document.addEventListener('keydown', onKey);
    side(); cover();
    setView(function () { clearInterval(timerId); later.forEach(clearTimeout); stopSpeak(); st.destroy(); document.removeEventListener('keydown', onKey); });
  }

  // 채점: 정답마다 반지름 안의 표시 하나를 짝지음(같은 종류 우선, 가까운 것 우선).
  // 찾음 2점 · 위치만 맞음 1점 · 정답 아닌 표시 -1점 → 100점 만점으로 환산(0점 아래로는 안 내려감).
  function grade(p, marks, aspect) {
    var used = marks.map(function () { return null; });
    var out = p.targets.map(function (t) { return { t: t, st: 'no' }; });
    function okType(t, type) { return type === t.type || (t.ok || []).indexOf(type) >= 0; }
    [true, false].forEach(function (needType) {
      p.targets.forEach(function (t, ti) {
        if (out[ti].st !== 'no') return;
        var bi = -1, bd = 1e9;
        marks.forEach(function (m, mi) {
          if (used[mi] !== null) return;
          if (needType && !okType(t, m.type)) return;
          var d = dist(m.x, m.y, t.x, t.y, aspect);
          if (d <= t.r && d < bd) { bd = d; bi = mi; }
        });
        if (bi >= 0) { used[bi] = needType ? 'ok' : 'half'; out[ti].st = used[bi]; }
      });
    });
    var pts = 0, found = 0, wrong = 0;
    out.forEach(function (r) { if (r.st === 'ok') { pts += 2; found++; } else if (r.st === 'half') { pts += 1; found++; } });
    used.forEach(function (u) { if (u === null) { pts -= 1; wrong++; } });
    return {
      targets: out, marks: used.map(function (u) { return u || 'no'; }),
      found: found, wrong: wrong, score: Math.max(0, Math.round(pts / (2 * p.targets.length) * 100))
    };
  }

  /* ---------- 문제 만들기(교관) ---------- */
  function renderEdit(id) {
    var src = id !== 'new' && findProblem(id);
    if (id !== 'new' && (!src || !isMine(id))) { toast('기본 문제는 고칠 수 없습니다. 내가 만든 문제만 고칠 수 있습니다.'); location.hash = '#/'; return; }
    var p = src ? JSON.parse(JSON.stringify(src)) : { id: newId(), title: '', situation: '', time: 90, img: '', targets: [] };
    var cur = 'hazard', sel = -1, st = null, dirty = false;
    app.innerHTML =
      '<div class="bar"><button class="ghost" data-home>← 목록</button><div class="ttl"><span class="eyebrow">EDITOR</span><h1>' + (src ? '문제 고치기' : '문제 만들기') + '</h1></div>' +
      '<button data-test>풀어 보기</button><button class="main" data-save>저장</button></div>' +
      '<div class="work"><div class="stage"></div><div class="side"><div class="scroll"></div></div></div>';
    var stageEl = $('.stage'), sideScroll = $('.side .scroll');

    function pickPhoto() {
      var inp = document.createElement('input'); inp.type = 'file'; inp.accept = 'image/*';
      inp.onchange = function () {
        var f = inp.files[0]; if (!f) return;
        shrink(f).then(function (url) { p.img = url; dirty = true; mountStage(); if (!p.title) { p.title = f.name.replace(/\.[^.]+$/, ''); } side(); })
          .catch(function () { toast('사진을 열지 못했습니다. jpg · png 사진을 골라 주세요.'); });
      };
      inp.click();
    }
    function mountStage() {
      if (st) st.destroy();
      if (!p.img) {
        stageEl.innerHTML = '<div class="pick"><div>드론으로 찍은 현장 사진을 고르세요.<br>사람 얼굴 · 차량 번호판은 가린 사진을 써 주세요.<br><button class="main" data-photo>사진 고르기</button></div></div>';
        st = null; return;
      }
      st = makeStage(stageEl, p.img, tap, draw, '<span>● 편집</span><span class="dim">사진을 눌러 정답 위치를 찍으세요</span>');
    }
    function tap(x, y) {
      // 이미 있는 정답 원 안을 누르면 그 정답을 고름, 아니면 새 정답을 추가
      for (var i = p.targets.length - 1; i >= 0; i--) {
        var t = p.targets[i];
        if (dist(x, y, t.x, t.y, st.aspect()) < t.r) { sel = i; draw(); side(); return; }
      }
      p.targets.push({ x: +x.toFixed(4), y: +y.toFixed(4), r: 0.045, type: cur, label: '', why: '' });
      sel = p.targets.length - 1; dirty = true; draw(); side();
      var inp = sideScroll.querySelector('.titem.sel input[data-k="label"]'); if (inp) { inp.focus(); inp.scrollIntoView({ block: 'nearest' }); }
    }
    function draw() {
      if (!st) return;
      st.layer.innerHTML = p.targets.map(function (t, i) {
        return '<div class="tg' + (i === sel ? ' sel' : '') + '" style="' + tgStyle(t) + '"><i>' + (i + 1) + '</i></div>';
      }).join('');
    }
    function side() {
      sideScroll.innerHTML =
        '<div class="field"><label>문제 이름</label><input data-f="title" value="' + esc(p.title) + '" placeholder="예: 물류창고 화재"></div>' +
        '<div class="field"><label>상황 설명(브리핑)</label><textarea data-f="situation" placeholder="예: 드론이 상공 60m 에서 비추고 있다. 선착대 도착 전 알아야 할 것을 찾아라.">' + esc(p.situation) + '</textarea></div>' +
        '<div class="field"><label>제한시간</label><select data-f="time">' + [30, 60, 90, 120, 180, 300].map(function (s) { return '<option value="' + s + '"' + (s === +p.time ? ' selected' : '') + '>' + s + '초</option>'; }).join('') + '</select></div>' +
        (p.targets.some(function (t) { return t.speaker; }) ? '<div class="field"><label>📢 스피커 방송 문장 묶음</label><select data-f="speakerPool"><option value="roof"' + (p.speakerPool !== 'evac' ? ' selected' : '') + '>옥상 고립 요구조자</option><option value="evac"' + (p.speakerPool === 'evac' ? ' selected' : '') + '>주민 · 관계자 대피 안내</option></select></div>' : '') +
        (p.img ? '<button class="ghost" data-photo>사진 바꾸기</button>' : '') +
        '<div class="hint">사진을 누르면 아래 고른 종류로 정답이 생깁니다. 정답 원을 누르면 그 정답을 고칩니다.</div>' +
        '<div class="types">' + TYPE_KEYS.map(function (k) {
          return '<button data-type="' + k + '" class="' + (k === cur ? 'on' : '') + '"><i class="dot" style="background:' + TYPES[k].color + '"></i>' + TYPES[k].name + '</button>';
        }).join('') + '</div>' +
        '<div class="tlist">' + p.targets.map(function (t, i) {
          return '<div class="titem' + (i === sel ? ' sel' : '') + '" data-i="' + i + '" style="border-left-color:' + TYPES[t.type].color + '">' +
            '<div class="h"><b>' + (i + 1) + '</b><select data-k="type">' + TYPE_KEYS.map(function (k) { return '<option value="' + k + '"' + (k === t.type ? ' selected' : '') + '>' + TYPES[k].name + '</option>'; }).join('') + '</select>' +
            '<button class="danger" data-delt="' + i + '">지우기</button></div>' +
            '<input data-k="label" value="' + esc(t.label) + '" placeholder="이름 (예: LPG 용기)">' +
            '<textarea data-k="why" placeholder="해설 (왜 중요한지, 어떻게 조치하는지)">' + esc(t.why) + '</textarea>' +
            (t.type === 'victim' ? '<label class="chk"><input type="checkbox" data-k="speaker"' + (t.speaker ? ' checked' : '') + '> 📢 드론 스피커 방송 대상(옥상 고립 등)</label>' : '') +
            '<label class="hint">정답으로 인정하는 범위(원 크기)<input type="range" data-k="r" min="0.02" max="0.12" step="0.005" value="' + t.r + '"></label></div>';
        }).join('') + '</div>';
    }
    sideScroll.addEventListener('input', function (e) {
      var el = e.target; dirty = true;
      if (el.dataset.f) { p[el.dataset.f] = el.dataset.f === 'time' ? +el.value : el.value; return; }
      var box = el.closest('.titem'); if (!box) return;
      var t = p.targets[+box.dataset.i], k = el.dataset.k;
      if (k === 'r') { t.r = +el.value; sel = +box.dataset.i; draw(); }
      else if (k === 'speaker') { if (el.checked) t.speaker = true; else delete t.speaker; side(); }
      else if (k === 'type') { t.type = el.value; if (t.type !== 'victim') delete t.speaker; box.style.borderLeftColor = TYPES[t.type].color; draw(); side(); }
      else t[k] = el.value;
    });
    sideScroll.addEventListener('focusin', function (e) {
      var box = e.target.closest('.titem'); if (!box || +box.dataset.i === sel) return;
      sel = +box.dataset.i; draw();
      sideScroll.querySelectorAll('.titem').forEach(function (b) { b.classList.toggle('sel', +b.dataset.i === sel); });
    });
    function check() {
      if (!p.img) return '사진을 먼저 골라 주세요.';
      if (!p.title.trim()) return '문제 이름을 적어 주세요.';
      if (!p.targets.length) return '사진을 눌러 정답을 하나 이상 찍어 주세요.';
      var bad = p.targets.findIndex(function (t) { return !t.label.trim(); });
      if (bad >= 0) return (bad + 1) + '번 정답의 이름을 적어 주세요.';
      return '';
    }
    function store() {
      var msg = check(); if (msg) { toast(msg); return false; }
      p.credit = p.credit || '';
      var list = mine(), i = list.findIndex(function (x) { return x.id === p.id; });
      if (i >= 0) list[i] = p; else list.push(p);
      if (!save(KEY_MINE, list)) return false;
      dirty = false; return true;
    }
    app.onclick = function (e) {
      var b = e.target.closest('[data-type],[data-photo],[data-delt],[data-save],[data-test],[data-home]'); if (!b) return;
      if (b.dataset.type) { cur = b.dataset.type; sideScroll.querySelectorAll('.types button').forEach(function (x) { x.classList.toggle('on', x.dataset.type === cur); }); }
      else if (b.hasAttribute('data-photo')) pickPhoto();
      else if (b.dataset.delt) { p.targets.splice(+b.dataset.delt, 1); sel = -1; dirty = true; draw(); side(); }
      else if (b.hasAttribute('data-save')) { if (store()) { toast('이 기기에 저장했습니다.'); history.replaceState(null, '', '#/edit/' + p.id); } }
      else if (b.hasAttribute('data-test')) { if (store()) location.hash = '#/play/' + p.id; }
      else if (b.hasAttribute('data-home')) { if (!dirty || confirm('저장하지 않은 내용이 있습니다. 그래도 목록으로 갈까요?')) { dirty = false; location.hash = '#/'; } }
    };
    function beforeUnload(e) { if (dirty) { e.preventDefault(); e.returnValue = ''; } }
    window.addEventListener('beforeunload', beforeUnload);
    mountStage(); side();
    setView(function () { if (st) st.destroy(); window.removeEventListener('beforeunload', beforeUnload); });
  }
  // 사진을 긴 변 1600px · JPEG 로 줄임(이 기기 저장 공간을 아끼려고)
  function shrink(file) {
    return new Promise(function (ok, no) {
      var url = URL.createObjectURL(file), im = new Image();
      im.onload = function () {
        var s = Math.min(1, 1600 / Math.max(im.naturalWidth, im.naturalHeight));
        var c = document.createElement('canvas'); c.width = Math.round(im.naturalWidth * s); c.height = Math.round(im.naturalHeight * s);
        c.getContext('2d').drawImage(im, 0, 0, c.width, c.height);
        URL.revokeObjectURL(url); ok(c.toDataURL('image/jpeg', 0.8));
      };
      im.onerror = function () { URL.revokeObjectURL(url); no(); };
      im.src = url;
    });
  }

  /* ---------- 반 순위판(교관 화면 · 빔으로 띄움) ---------- */
  function renderBoard() {
    var bd = load(KEY_BOARD, null);
    if (!bd) { bd = { code: newCode(), at: Date.now() }; save(KEY_BOARD, bd); }
    var url = location.origin + location.pathname + '?room=' + bd.code;
    var tab = 'all', data = {}, es = null, poll = null, seen = {}, first = true;
    var qr = '';
    try { var q = qrcode(0, 'M'); q.addData(url); q.make(); qr = q.createSvgTag({ cellSize: 6, margin: 2, scalable: true }); } catch (e) { qr = ''; }
    app.innerHTML =
      '<div class="bar"><button class="ghost" data-home>← 목록</button><div class="ttl"><span class="eyebrow">LIVE LEADERBOARD</span><h1>반 순위판</h1></div>' + muteBtn() +
      '<button class="ghost" data-fs>⛶ 전체 화면</button></div>' +
      '<div class="board"><div class="bleft">' +
      '<div class="eyebrow">반 번호</div><div class="code">' + bd.code.slice(0, 3) + ' ' + bd.code.slice(3) + '</div>' +
      (qr ? '<div class="qr">' + qr + '</div>' : '') +
      '<ol class="howto"><li>휴대폰 카메라로 QR 찍기</li><li>콜사인(별명) 넣고 [반 참여]</li><li>임무를 풀면 여기에 바로 뜸</li></ol>' +
      '<div class="url">' + esc(url) + '</div>' +
      '<div class="live"><span class="dotl"></span><span data-st>연결하는 중…</span></div>' +
      '<div class="brow"><button data-newroom>새 반 만들기</button><button data-copy>주소 복사</button></div></div>' +
      '<div class="bright"><div class="tabs"></div><div class="lb"></div></div></div>';
    var lb = $('.lb'), tabsEl = $('.tabs'), stEl = $('[data-st]');
    function tabsHtml() {
      return '<button data-tab="all" class="' + (tab === 'all' ? 'on' : '') + '">종합</button>' + allProblems().map(function (p) {
        return '<button data-tab="' + esc(p.id) + '" class="' + (tab === p.id ? 'on' : '') + '">' + esc(missionNo(p).replace('MISSION ', 'M')) + '</button>';
      }).join('');
    }
    function draw() {
      tabsEl.innerHTML = tabsHtml();
      var list = rankList(data, tab), probs = allProblems();
      var old = {}; lb.querySelectorAll('.lrow').forEach(function (r) { old[r.dataset.id] = r.getBoundingClientRect().top; });
      if (!rtdb()) {
        lb.innerHTML = '<div class="empty">순위판 서버가 아직 연결되지 않았습니다. 관리자가 Firebase 주소를 <b>config.json</b> 에 넣으면 바로 켜집니다.</div>'; return;
      }
      if (!list.length) { lb.innerHTML = '<div class="empty">아직 올라온 기록이 없습니다. 교육생이 QR로 참여해 임무를 마치면 여기에 바로 나옵니다.</div>'; return; }
      lb.innerHTML = list.map(function (x, i) {
        var medal = i < 3 ? ['🥇', '🥈', '🥉'][i] : (i + 1);
        var fresh = !first && seen[x.id] !== x.t;
        var sub = tab === 'all'
          ? '<span class="ms">' + probs.map(function (p) { var r = x.m[p.id]; return '<i class="' + (r ? 's' + starsOf(r.s) : '') + '" title="' + esc(p.title) + '">' + (r ? r.s : '·') + '</i>'; }).join('') + '</span>'
          : '<span class="ms">' + fmtTime(x.sec) + ' · ' + starsHtml(starsOf(x.score)) + (x.m[tab] && x.m[tab].sp ? ' · 📢 ' + x.m[tab].sp : '') + '</span>';
        return '<div class="lrow' + (i < 3 ? ' top top' + (i + 1) : '') + (fresh ? ' fresh' : '') + '" data-id="' + esc(x.id) + '"><span class="rk">' + medal + '</span>' +
          '<span class="nm"><b>' + esc(x.name) + '</b>' + sub + '</span><span class="sc">' + x.score + '<small>' + (tab === 'all' ? '점 · ' + x.n + '임무' : '점') + '</small></span></div>';
      }).join('');
      // 자리가 바뀐 줄은 부드럽게 옮겨 감
      lb.querySelectorAll('.lrow').forEach(function (r) {
        var o = old[r.dataset.id]; if (o == null || RM) return;
        var d = o - r.getBoundingClientRect().top; if (!d) return;
        r.style.transform = 'translateY(' + d + 'px)'; r.style.transition = 'none';
        requestAnimationFrame(function () { r.style.transition = 'transform .6s cubic-bezier(.2,.8,.2,1)'; r.style.transform = ''; });
      });
      var fresh = list.filter(function (x) { return !first && seen[x.id] !== x.t; });
      if (fresh.length) { SFX.ok(); }
      list.forEach(function (x) { seen[x.id] = x.t; });
      Object.keys(data).forEach(function (id) { seen[id] = (data[id] || {}).t; });
      first = false;
      stEl.textContent = '실시간 · ' + Object.keys(data).length + '명 참여';
    }
    // 실시간 받기: 서버가 보내 주는 변경(put · patch)을 그대로 반영
    function setAt(path, val, merge) {
      var keys = path.split('/').filter(Boolean);
      if (!keys.length) { data = merge ? Object.assign({}, data, val || {}) : (val || {}); return; }
      var o = data; for (var i = 0; i < keys.length - 1; i++) { if (!o[keys[i]] || typeof o[keys[i]] !== 'object') o[keys[i]] = {}; o = o[keys[i]]; }
      var k = keys[keys.length - 1];
      if (merge) { o[k] = Object.assign({}, o[k] || {}, val || {}); Object.keys(val || {}).forEach(function (kk) { if (val[kk] === null) delete o[k][kk]; }); }
      else if (val === null) delete o[k]; else o[k] = val;
    }
    function startPoll() {
      if (poll) return;
      function once() { fetch(roomUrl(bd.code)).then(function (r) { return r.json(); }).then(function (d) { data = d || {}; draw(); }).catch(function () { stEl.textContent = '연결 끊김 · 다시 시도 중'; }); }
      once(); poll = setInterval(once, 4000);
    }
    function connect() {
      if (!rtdb()) { draw(); stEl.textContent = '서버 설정 필요'; return; }
      try {
        es = new EventSource(roomUrl(bd.code));
        function on(ev, merge) { try { var m = JSON.parse(ev.data); if (!m) return; setAt(m.path, m.data, merge); draw(); } catch (e) { /* 무시 */ } }
        es.addEventListener('put', function (ev) { on(ev, false); });
        es.addEventListener('patch', function (ev) { on(ev, true); });
        es.onerror = function () { stEl.textContent = '다시 연결하는 중…'; if (es && es.readyState === 2) { es = null; startPoll(); } };
      } catch (e) { startPoll(); }
    }
    connect(); draw();
    setView(function () { if (es) es.close(); clearInterval(poll); });
    app.onclick = function (e) {
      var b = e.target.closest('[data-home],[data-tab],[data-newroom],[data-copy],[data-fs],[data-mute]'); if (!b) return;
      if (b.hasAttribute('data-mute')) toggleMute();
      else if (b.hasAttribute('data-home')) location.hash = '#/';
      else if (b.dataset.tab) { tab = b.dataset.tab; SFX.tool(); draw(); }
      else if (b.hasAttribute('data-newroom')) { if (confirm('새 반 번호를 만들까요? 지금 순위판은 화면에서 사라집니다(기록은 서버에 남음).')) { localStorage.removeItem(KEY_BOARD); renderBoard(); } }
      else if (b.hasAttribute('data-copy')) { (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () { toast('주소를 복사했습니다.'); }, function () { toast(url); }); }
      else if (b.hasAttribute('data-fs')) { var d = document.documentElement; if (document.fullscreenElement) document.exitFullscreen(); else if (d.requestFullscreen) d.requestFullscreen(); }
    };
  }

  /* ---------- 길 찾기 ---------- */
  function route() {
    app.onclick = null;
    var h = location.hash.replace(/^#\/?/, '').split('/');
    if (h[0] === 'play' && h[1]) renderPlay(decodeURIComponent(h[1]));
    else if (h[0] === 'edit' && h[1]) renderEdit(decodeURIComponent(h[1]));
    else if (h[0] === 'board') renderBoard();
    else renderHome();
  }
  window.addEventListener('hashchange', route);
  // QR 로 들어온 교육생: ?room=123456 → 그 반에 참여
  var qRoom = new URLSearchParams(location.search).get('room');
  if (qRoom) {
    history.replaceState(null, '', location.pathname + location.hash);
    if (joinRoom(qRoom) && !prof.name) setTimeout(function () { toast('콜사인(별명)을 넣어 주세요. 순위판에 그 이름으로 나옵니다.'); var n = $('[data-name]'); if (n) n.focus(); }, 3400);
  }
  Promise.all([
    fetch('problems.json', { cache: 'no-cache' }).then(function (r) { return r.json(); })
      .then(function (d) { official = d.problems || []; })
      .catch(function () { official = []; toast('기본 문제를 불러오지 못했습니다.'); }),
    fetch('config.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) { CFG = d || CFG; }).catch(function () { /* 순위판 없이 */ })
  ]).then(route);
})();
