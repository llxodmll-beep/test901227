/* INDOOR MAP 기기끼리 맞추기 (2026-12-29 사용자 결정)
   컴퓨터 · 폰 · 탭 어디서 넣든 서로 보이게, 도면과 측정 기록을 관리자 열쇠로 암호화해 저장소에 두고 저절로 주고받는다.
   - indoor/data.json      { app, v, modified, secret }  층 · 지점 · 이륙 지점 · 보고서 칸 (그림 자리는 '@번호')
   - indoor/f/<번호>.bin    그림 한 장(암호화). 한 번 올린 것은 바꾸지 않는다
   여러 파일을 커밋 하나로 올린다([skip ci] — 화면 배포를 새로 돌리지 않는다. 읽을 때는 GitHub 에서 바로 읽는다).
   양쪽에서 고쳤으면 지난번 맞춘 상태(base)와 견주어 합친다. 예시(가상) 자료는 올리지 않는다. */
'use strict';
const ISync = (() => {
  const DIR = 'taestep/indoor/', DATA = DIR + 'data.json', IMG = ['img', 'alt', 'iso'], OWN = ['_ar', 'chgAt', 'bkAt', 'syn', 'sample', 'kind'];
  const tag = new Map(), back = new Map(), ratio = new Map(); // 그림 글자 ↔ 번호, 번호 → 세로/가로
  let hs = {}, base = null, etag = '', lastTxt = null, lastR = null, busy = false, again = false, timer = null, poll = null, st = { k: 'off', t: '' }, asked = false, edited = false, fails = 0;
  const cp = o => JSON.parse(JSON.stringify(o));
  const J = v => v === undefined ? 'u' : JSON.stringify(v, (k, x) => x && typeof x === 'object' && !Array.isArray(x) ? Object.keys(x).sort().reduce((a, q) => (a[q] = x[q], a), {}) : x);
  const same = (a, b) => J(a) === J(b);
  const fail = (m, code) => Object.assign(new Error(m), { code });
  const on = () => typeof TSAccess !== 'undefined' && TSAccess.isSet && TSAccess.isAdmin;
  const b64 = u => { let t = ''; for (let i = 0; i < u.length; i += 0x8000) t += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(t); };
  const enc = new TextEncoder(), dec = new TextDecoder();
  const sha = async s => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode(s))), b => b.toString(16).padStart(2, '0')).join('');

  /* ---------- 그림 ↔ 번호 ---------- */
  const slots = (o, f) => o.floors.forEach(x => { IMG.forEach(k => { if (k === 'alt') { if (x.alt && x.alt.img) x.alt.img = f(x.alt.img, x); } else if (x[k]) x[k] = f(x[k], x); }); });
  const strs = o => { const a = new Set(); o.floors.forEach(x => { [x.img, x.alt && x.alt.img, x.iso].forEach(s => { if (s) a.add(s); }); }); return a; };
  const keep = (s, id) => { tag.set(s, id); back.set(id, s); };
  async function tagAll(o) {
    const by = {}; Object.keys(hs).forEach(id => { by[hs[id]] = id; });
    for (const s of strs(o)) { const t = tag.get(s); if (t && hs[t]) continue; const h = await sha(s); if (by[h]) keep(s, by[h]); else { const id = t || Array.from(crypto.getRandomValues(new Uint8Array(9)), b => b.toString(16).padStart(2, '0')).join(''); hs[id] = h; by[h] = id; keep(s, id); } }
  }
  /* 가벼운 꼴: 그림은 번호로, 이 기기에서만 쓰는 값은 뺀다. 아직 번호 없는 그림이 있으면 null */
  function light(o) { let ok = true; const q = Object.assign({}, o); OWN.forEach(k => delete q[k]); q.floors = o.floors.map(f => { const g = Object.assign({}, f, f.alt ? { alt: Object.assign({}, f.alt) } : {}); delete g._ar; if (f._ar && f.img && tag.has(f.img)) ratio.set(tag.get(f.img), f._ar); return g; });
    slots(q, s => { const t = tag.get(s); if (!t) ok = false; return '@' + t; }); return ok ? cp(q) : null; }
  function heavy(m, old) { const q = cp(m); q.floors.forEach(f => { const i = f.img && ratio.get(f.img.slice(1)), o = old.floors.find(x => x.id === f.id); if (i) f._ar = i; else if (o && o._ar && f.img && tag.get(o.img) === f.img.slice(1)) f._ar = o._ar; });
    slots(q, s => back.get(s.slice(1)) || null); q.bkAt = old.sample ? Date.now() : old.bkAt; q.chgAt = old.sample ? 0 : old.chgAt; q.sample = false; q.syn = 1; return q; }
  const pack = s => { const m = /^data:([^;,]+);base64,(.*)$/s.exec(s); if (m) { const bin = atob(m[2]), u = Uint8Array.from(bin, c => c.charCodeAt(0)); if (b64(u) === m[2]) { const h = enc.encode('B' + m[1] + '\n'), o = new Uint8Array(h.length + u.length); o.set(h); o.set(u, h.length); return o; } } return enc.encode('T\n' + s); };
  const unpack = u => { const n = u.indexOf(10), h = dec.decode(u.subarray(0, n)), b = u.subarray(n + 1); return h[0] === 'B' ? `data:${h.slice(1)};base64,${b64(b)}` : dec.decode(b); };
  const measure = s => new Promise(ok => { const i = new Image(); i.onload = () => ok(i.naturalHeight / i.naturalWidth || 0); i.onerror = () => ok(0); i.src = s; });

  /* ---------- 합치기 ---------- */
  const isO = o => o && typeof o === 'object' && !Array.isArray(o);
  function m3(b, l, r) { if (same(l, r)) return l; if (same(l, b)) return r; if (same(r, b)) return l; if (isO(l) && isO(r)) { const o = {}; new Set([...Object.keys(r), ...Object.keys(l)]).forEach(k => { const v = m3(isO(b) ? b[k] : undefined, l[k], r[k]); if (v !== undefined) o[k] = v; }); return o; } return l === undefined ? r : r === undefined ? l : l; }
  function mList(b, l, r) { const M = a => new Map((a || []).map(x => [x.id, x])), B = M(b), L = M(l), R = M(r), ids = a => (a || []).map(x => x.id).join();
    const cut = (a, o) => (a || []).filter(x => o.has(x.id)); const lead = b && ids(cut(l, B)) === ids(cut(b, L)) ? [r, l] : [l, r];
    const out = [], seen = new Set(); lead.forEach(a => a.forEach(x => { if (seen.has(x.id)) return; seen.add(x.id); const v = m3(B.get(x.id), L.get(x.id), R.get(x.id)); if (v !== undefined) out.push(v); })); return out; }
  /* 처음 맞출 때(견줄 지난 상태가 없음): 이름이 같은 층은 한 층으로 본다. 아무것도 지우지 않는다 */
  function join(l, r, mineNew) {
    l = cp(l); const move = (from, to) => { l.points.forEach(p => { if (p.floor === from) p.floor = to; }); if (l.base && l.base.floor === from) l.base.floor = to; };
    const has = (o, id) => o.points.some(p => p.floor === id);
    if (r.floors.some(f => f.img)) l.floors = l.floors.filter(f => f.img || has(l, f.id) || r.floors.some(q => q.name === f.name));
    const used = new Set(), out = r.floors.map(q => { const f = l.floors.find(x => x.id === q.id && !used.has(x)) || l.floors.find(x => x.name === q.name && !used.has(x)); if (!f) return q;
      const differ = f.img && q.img && f.img !== q.img; if (differ && (has(l, f.id) || has(r, q.id))) return q; // 도면이 다르고 기록이 있으면 섞지 않고 따로 둔다
      used.add(f); move(f.id, q.id); const mine = differ ? mineNew : !!f.img && !q.img; const o = mine ? Object.assign({}, q, f) : Object.assign({}, f, q); IMG.forEach(k => { if (!o[k]) { const v = (mine ? q : f)[k]; if (v) o[k] = v; } }); o.id = q.id; return o; });
    l.floors.forEach(f => { if (used.has(f)) return; const g = Object.assign({}, f); while (out.some(q => q.id === g.id)) { const n = Math.random().toString(36).slice(2, 9); move(g.id, n); g.id = n; } if (out.some(q => q.name === g.name)) g.name += ' (다른 기기)'; out.push(g); });
    const pts = r.points.slice(); l.points.forEach(p => { if (!pts.some(q => q.id === p.id)) pts.push(p); });
    return Object.assign({}, l, r, { floors: out, points: pts, base: r.base || l.base || null, report: Object.assign({}, l.report, r.report) }); }
  function merge(b, l, r, mineNew) {
    let m; if (!b) m = join(l, r, mineNew); else { m = {}; new Set([...Object.keys(r), ...Object.keys(l)]).forEach(k => { const v = k === 'floors' || k === 'points' ? mList(b[k], l[k], r[k]) : m3(b[k], l[k], r[k]); if (v !== undefined) m[k] = v; }); }
    m = cp(m); m.points.forEach(p => { if (!m.floors.some(f => f.id === p.floor)) { const f = [l, r, b].filter(Boolean).map(o => o.floors.find(x => x.id === p.floor)).find(Boolean); if (f) m.floors.push(cp(f)); } }); // 한쪽이 지운 층에 다른 쪽이 새 지점을 찍었으면 층을 살린다
    m.points = m.points.filter(p => m.floors.some(f => f.id === p.floor)); if (m.base && !m.floors.some(f => f.id === m.base.floor)) m.base = null;
    if (!m.floors.length) m.floors = cp((r.floors.length ? r : l).floors);
    const seen = new Set(), old = new Set(r.points.map(p => p.id)); let top = m.points.reduce((a, p) => Math.max(a, p.n || 0), 0); m.points.slice().sort((a, c) => old.has(c.id) - old.has(a.id) || (a.c || 0) - (c.c || 0)).forEach(p => { if (seen.has(p.n)) p.n = ++top; seen.add(p.n); });
    return m; }

  /* ---------- GitHub ---------- */
  const root = () => { const c = TSStore.repo(); return `https://api.github.com/repos/${c.owner}/${c.repo}/`; };
  const raw = p => { const c = TSStore.repo(); return `https://raw.githubusercontent.com/${c.owner}/${c.repo}/${encodeURIComponent(c.branch)}/${p}`; };
  async function call(url, o) { const c = TSStore.repo(); o = o || {}; let r; try { r = await fetch(url, { method: o.method, body: o.body, cache: 'no-store', headers: Object.assign({ Accept: o.accept || 'application/vnd.github+json' }, c.token ? { Authorization: 'Bearer ' + c.token } : {}, o.headers) }); } catch (e) { throw fail('인터넷에 연결되지 않았습니다', 'offline'); }
    if (r.status === 401) throw fail('GitHub 연결이 만료되었습니다', 'notoken'); return r; }
  async function post(p, body, method) { const r = await call(root() + p, { method: method || 'POST', body: JSON.stringify(body) }); if (r.ok) return r.json(); if (r.status === 422 && method === 'PATCH') throw fail('먼저 저장된 것이 있습니다', 'race');
    let w = ''; try { w = (await r.json()).message || ''; } catch (e) { } throw fail(r.status === 403 && /rate limit/i.test(w) ? '요청이 많아 잠시 뒤에 다시 합니다' : r.status === 403 || r.status === 404 ? 'GitHub 연결에 저장 권한이 없습니다' : `GitHub 저장 실패(${r.status})`, r.status === 403 && /rate limit/i.test(w) ? 'wait' : r.status === 403 || r.status === 404 ? 'notoken' : 'net'); }
  async function readData(ref) {
    const r = await call(`${root()}contents/${DATA}?ref=${encodeURIComponent(ref || TSStore.repo().branch)}&t=${Date.now()}`, { accept: 'application/vnd.github.raw+json', headers: !ref && etag ? { 'If-None-Match': etag } : {} });
    if (r.status === 304) return lastTxt; if (r.status === 404) { if (!ref) { etag = ''; lastTxt = null; } return null; }
    if (!r.ok) { if (ref) throw fail('GitHub 읽기 실패', 'net'); if (r.status !== 403 && r.status !== 429) throw fail('GitHub 읽기 실패(' + r.status + ')', 'net'); let q; try { q = await fetch(raw(DATA) + '?t=' + Date.now(), { cache: 'no-store' }); } catch (e) { throw fail('인터넷에 연결되지 않았습니다', 'offline'); } if (!q.ok) throw fail('요청이 많아 잠시 뒤에 다시 합니다', 'wait'); const t = await q.text(), at = x => { try { return JSON.parse(x).modified || ''; } catch (e) { return ''; } }; return lastTxt && at(lastTxt) >= at(t) ? lastTxt : t; }
    const t = await r.text(); if (!ref) { etag = r.headers.get('etag') || ''; lastTxt = t; } return t; }
  async function readImg(id) { let r = null; try { r = await fetch(raw(`${DIR}f/${id}.bin`)); } catch (e) { } if (!r || !r.ok) r = await call(`${root()}contents/${DIR}f/${id}.bin?ref=${encodeURIComponent(TSStore.repo().branch)}`, { accept: 'application/vnd.github.raw+json' }); if (!r.ok) throw fail('도면을 받지 못했습니다', 'net');
    const s = unpack(await TSAccess.decryptBytes(new Uint8Array(await r.arrayBuffer()))); const a = await measure(s); if (a) ratio.set(id, a); keep(s, id); }
  async function pool(a, n, f) { let i = 0; await Promise.all(Array.from({ length: Math.min(n, a.length) }, async () => { while (i < a.length) await f(a[i++]); })); }
  const ids = m => { const a = new Set(); m.floors.forEach(f => [f.img, f.alt && f.alt.img, f.iso].forEach(s => { if (s) a.add(s.slice(1)); })); return a; };

  async function push(m, seen, upHave) {
    const need = [...ids(m)].filter(id => !upHave.has(id)), tree = []; let done = 0;
    await pool(need, 3, async id => { const b = await post('git/blobs', { content: b64(await TSAccess.encryptBytes(pack(back.get(id)))), encoding: 'base64' }); tree.push({ path: `${DIR}f/${id}.bin`, mode: '100644', type: 'blob', sha: b.sha }); show('up', `올리는 중 ${++done}/${need.length}`); });
    const keepHs = {}; ids(m).forEach(id => { keepHs[id] = hs[id]; });
    const txt = JSON.stringify({ app: 'taestep-indoor', v: 1, modified: new Date().toISOString(), secret: await TSAccess.encryptJson({ p: m, hs: keepHs }) }) + '\n';
    const br = encodeURIComponent(TSStore.repo().branch);
    for (let i = 0; ; i++) {
      const g = await call(`${root()}git/ref/heads/${br}?t=${Date.now()}`); if (!g.ok) throw fail('GitHub 읽기 실패', 'net'); const head = (await g.json()).object.sha;
      if ((await readData(head)) !== seen) throw fail('다른 기기가 먼저 저장했습니다', 'race');
      const c = await call(`${root()}git/commits/${head}`); if (!c.ok) throw fail('GitHub 읽기 실패', 'net');
      const t = await post('git/trees', { base_tree: (await c.json()).tree.sha, tree: tree.concat({ path: DATA, mode: '100644', type: 'blob', content: txt }) });
      const n = await post('git/commits', { message: 'INDOOR MAP 저장 [skip ci]', tree: t.sha, parents: [head] });
      try { await post('git/refs/heads/' + br, { sha: n.sha, force: false }, 'PATCH'); break; } catch (e) { if (e.code !== 'race' || i > 5) throw e; await new Promise(ok => setTimeout(ok, 300 + Math.random() * 900)); }
    }
    etag = ''; lastTxt = txt; }

  /* ---------- 예시(가상) 자료 걷어내기 ----------
     예전 판에서 예시 지도가 실제 기록처럼 남아 있는 기기가 있었다(2026-12-29: 1~3층 도면 자리를 차지함).
     예시 그림 · 예시 지점만 골라 지우고, 그 층의 진짜 도면은 저장 이력에서 되살린다 */
  const like = new Map(); // 사진 꼴 그림 → 예시 도면과 같은 그림인가
  const fake = s => typeof s === 'string' && (s.startsWith('data:image/svg') ? s.includes(encodeURIComponent('예시 도면(가상)')) : like.get(s) === true);
  /* 예시 도면이 돌리기 등을 거쳐 사진(jpg · png)으로 바뀌면 글로는 알 수 없다(2027-01-01 3층이 그렇게 남아 있었음) → 줄여서 그림끼리 견준다 */
  const gray = s => new Promise(ok => { const i = new Image(); i.onerror = () => ok(null); i.onload = () => { if (Math.abs(i.naturalHeight / i.naturalWidth - .5) > .02) return ok(null); const c = document.createElement('canvas'); c.width = 200; c.height = 100; const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#fff'; x.fillRect(0, 0, 200, 100); x.imageSmoothingQuality = 'high'; x.drawImage(i, 0, 0, 200, 100); const d = x.getImageData(0, 0, 200, 100).data, a = new Float32Array(20000); for (let k = 0; k < 20000; k++) a[k] = 255 - (d[k * 4] * .3 + d[k * 4 + 1] * .59 + d[k * 4 + 2] * .11); ok(a); }; i.src = s; });
  const corr = (a, b) => { const n = a.length; let ma = 0, mb = 0, ab = 0, aa = 0, bb = 0; for (let i = 0; i < n; i++) { ma += a[i] / n; mb += b[i] / n; } for (let i = 0; i < n; i++) { const p = a[i] - ma, q = b[i] - mb; ab += p * q; aa += p * p; bb += q * q; } return aa && bb ? ab / Math.sqrt(aa * bb) : 0; };
  async function look(s) { if (!s || s.startsWith('data:image/svg') || like.has(s)) return; const a = await gray(s); let hit = false; if (a) for (const n of [1, 2, 3]) { const b = await gray(planSvg(n, n + '층')); if (b && corr(a, b) > .85) { hit = true; break; } } like.set(s, hit); }
  const lookAll = async o => { if (o && !o.sample) for (const f of o.floors) if (/^[123]층/.test(f.name || '')) await look(f.img); };
  const dirty = o => !!o && !o.sample && o.floors.some(f => fake(f.img));
  async function clean() {
    const want = P.floors.filter(f => fake(f.img)).map(f => ({ id: f.id, name: f.name })), got = {};
    if (P.syn || base) { const c = TSStore.repo(), r = await call(`${root()}commits?path=${DATA}&sha=${encodeURIComponent(c.branch)}&per_page=20&t=${Date.now()}`); if (!r.ok) throw fail('요청이 많아 잠시 뒤에 다시 합니다', 'wait');
      for (const k of await r.json()) { if (want.every(w => got[w.id])) break; const t = await readData(k.sha); if (!t) continue; const o = await TSAccess.decryptJson(JSON.parse(t).secret); if (!o) continue;
        for (const w of want) { if (got[w.id]) continue; for (const f of o.p.floors.filter(q => q.img && (q.id === w.id || q.name === w.name))) { const id0 = f.img.slice(1); if (!back.has(id0)) await readImg(id0); await look(back.get(id0)); if (fake(back.get(id0))) continue; for (const id of [f.img, f.alt && f.alt.img, f.iso].filter(Boolean).map(x => x.slice(1))) { if (!back.has(id)) await readImg(id); if (!hs[id]) hs[id] = o.hs[id]; } got[w.id] = f; break; } } } }
    if (!calm()) throw fail('작업이 끝나면 맞춥니다', 'wait');
    const key = p => [p.mode, Math.round(p.x * 200), Math.round(p.y * 200), p.video, p.ctrl, p.walls].join(), S = sampleProject(), ex = new Set(S.points.map(key)), bad = new Set(P.floors.filter(f => fake(f.img)).map(f => f.id)), back2 = [];
    P.points = P.points.filter(p => !(bad.has(p.floor) && !p.c && !p.t && ex.has(key(p)))); if (P.base && bad.has(P.base.floor) && P.base.x === S.base.x && P.base.y === S.base.y) P.base = null;
    P.floors = P.floors.map(f => { if (!fake(f.img)) return f; if (got[f.id]) { const q = { floors: [cp(got[f.id])] }; slots(q, x => back.get(x.slice(1)) || null); const g = q.floors[0]; g.id = f.id; g.name = f.name; if (f.iso) g.iso = f.iso; back2.push(f.name); return g; }
      const o = P.floors.find(q => q.name === f.name + ' 원본' && q.img && !fake(q.img)); if (o) { back2.push(f.name); const g = Object.assign({}, f, { img: o.img, wm: o.wm, imgName: '평면도' }); if (o.scale) g.scale = o.scale; else delete g.scale; if (o._ar) g._ar = o._ar; else delete g._ar; return g; } // 이력에 없으면 내가 넣은 「○층 원본」을 쓴다
      const g = Object.assign({}, f, { img: null, wm: null }); delete g.scale; delete g._ar; return g; });
    if (P.name === '예시 자료(가상)') P.name = '실내 드론 실증';
    hist = []; tool.undo = null; if (!P.points.some(p => p.id === ui.sel)) ui.sel = null; await DB.set('project', P).catch(() => { }); renderAll(); if (back2.length) toast(`${back2.join(' · ')} 예시 도면을 빼고 내가 넣은 도면으로 되돌렸습니다`, 6000); }

  /* 지금 화면을 바꿔도 되는 때인가(그리는 중 · 창을 연 때 · 글을 치는 중에는 미룬다) */
  const calm = () => { const a = document.activeElement; return !drag && !/^(scale|crop|warp)$/.test(ui.mode) && !document.querySelector('dialog[open]:not(#dlgTok)') && !($('#demo') && !$('#demo').hidden) && !(a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && a.type !== 'range' && !a.closest('#dlgTok')); };
  const saveMeta = () => DB.set('sync', { base, hs });
  function apply(m) {
    const old = P, nm = (old.floors.find(f => f.id === ui.floor) || {}).name; P = heavy(m, old); if (!same(old.points, P.points) || !same(old.base, P.base)) hist = []; tool.undo = null;
    if (!P.floors.some(f => f.id === ui.floor)) ui.floor = (!old.sample && P.floors.find(f => f.name === nm) || { id: firstFloor() }).id; if (!P.points.some(p => p.id === ui.sel)) ui.sel = null;
    clearTimeout(saveT); DB.set('project', P).catch(() => { }); renderBk(); renderAll(); }
  async function run() {
    if (P.sample && P.pick) { show('sample', '예시를 보는 중 · 내 도면은 그대로 있습니다'); return; }
    if (!TSAccess.hasKey) { show('key', '관리자 비밀번호로 다시 들어가면 다른 기기와 맞춰집니다'); return; }
    if (st.k !== 'ok') show('up', '다른 기기와 맞추는 중');
    await lookAll(P); if (dirty(P)) await clean();
    let stash = P.sample ? null : await DB.get('mine').catch(() => null); await lookAll(stash); if (dirty(stash)) stash = null;
    const txt = await readData(); let R = null, rAt = 0;
    if (txt === lastR && lastR != null && run.R) { R = run.R; rAt = run.at; }
    else if (txt) { const f = JSON.parse(txt), o = await TSAccess.decryptJson(f.secret); if (!o) { show('key', '관리자 비밀번호로 다시 들어가면 다른 기기와 맞춰집니다'); return; } R = o.p; rAt = Date.parse(f.modified) || 0; const mineHs = hs; hs = Object.assign({}, mineHs, o.hs); const inv = {}; Object.keys(o.hs).forEach(id => { inv[o.hs[id]] = id; }); [...tag].forEach(([s, id]) => { const to = inv[hs[id]]; if (to && to !== id) keep(s, to); }); run.R = R; run.have = new Set(Object.keys(o.hs)); run.at = rAt; lastR = txt; }
    else { run.R = null; run.have = new Set(); lastR = null; }
    if (P.sample) { if (!R) { show('ok', '도면을 넣으면 다른 기기에도 나옵니다'); return; } }
    else { await tagAll(P); if (stash) await tagAll(stash); }
    if (R) { const miss = [...ids(R)].filter(id => !back.has(id)); let n = 0; await pool(miss, 4, async id => { await readImg(id); show('up', `받는 중 ${++n}/${miss.length}`); }); }
    /* 여기부터 끊기지 않고 한 번에: 그 사이 바뀐 화면 내용까지 함께 합친다 */
    let L = null, M; if (P.sample) M = R; else {
      L = light(P); if (!L) { again = true; return; }
      let l = L, b = P.syn ? base : null; if (stash) { const s = light(stash); if (s) { l = P.syn ? L : join(L, s, false); if (!P.syn && stash.syn) b = base; } }
      M = R ? merge(b, l, R, (P.chgAt || 0) > rAt) : l; }
    const change = !L || !same(M, L); if (change && !calm()) { later(3000); show('up', '작업이 끝나면 맞춥니다'); return; }
    if (change) { apply(M); await lookAll(P); if (dirty(P)) { base = R; await saveMeta(); again = true; return; } } else if (!P.syn) { P.syn = 1; DB.set('project', P).catch(() => { }); }
    if (stash) DB.set('mine', null).catch(() => { });
    const send = !R || !same(M, R); base = R || (send ? null : M); if (!base) P.syn = 0; await saveMeta();
    if (send) {
      if (!M.floors.some(f => f.img) && !M.points.length && !R) { show('ok', '도면을 넣으면 다른 기기에도 나옵니다'); return; }
      if (!TSStore.repo().token) throw fail('이 기기에서 넣은 것을 올리려면 GitHub 연결이 필요합니다', 'notoken');
      show('up', '올리는 중'); await push(M, txt, run.have || new Set()); base = M; P.syn = 1; run.R = M; run.have = new Set([...(run.have || []), ...ids(M)]); run.at = Date.now(); lastR = lastTxt; await saveMeta(); DB.set('project', P).catch(() => { }); const now = light(P); if (!now || !same(now, M)) again = true; }
    /* 다른 기기에도 있으니 따로 백업하라는 표시는 끈다 */
    if (!again) { P.bkAt = Date.now(); DB.set('project', P).catch(() => { }); renderBk(); renderField(); }
    show('ok', '모든 기기에 저장됨 · ' + new Date().toTimeString().slice(0, 5));
    /* 아직 열어 보지 않은 층의 가로세로 비율을 재 둔다(3D 층 겹쳐 보기가 찌그러지지 않게) */
    const q = P.floors.filter(f => f.img && !f._ar); for (const f of q) { const v = await measure(f.img); if (v) f._ar = v; } if (q.length && ui.view === '3d' && calm()) render3d(); }
  async function sync() {
    if (!on() || !P) return; if (busy) { again = true; return; } busy = true; again = false; clearTimeout(timer); timer = null;
    try { await run(); fails = 0; } catch (e) {
      const c = e && e.code; if (c === 'race') { again = true; await new Promise(ok => setTimeout(ok, 400 + Math.random() * 900)); }
      else if (c === 'notoken') { show('token', e.message); if (!asked && edited && calm()) { asked = true; askToken(); } }
      else { show('wait', c === 'offline' ? '인터넷이 끊겨 이 기기에 보관 중 · 연결되면 올립니다' : (e && e.message || '잠시 뒤에 다시 합니다')); if (!c) console.warn('지도 맞추기', e); later(Math.min(120000, 8000 * 2 ** fails++)); } }
    busy = false; if (again) later(700); }
  function later(ms) { if (!on()) return; clearTimeout(timer); timer = setTimeout(sync, ms); }

  /* ---------- 화면 ---------- */
  function show(k, t) { st = { k, t }; const el = $('#syncLine'); if (!el) return; el.hidden = !on(); el.className = 'syncline ' + k; const b = { token: 'GitHub 연결하기', key: '다시 들어가기', wait: '지금 맞추기', sample: '내 도면으로 돌아가기', ok: TSStore.repo().token ? (matchMedia('(pointer:coarse)').matches ? '' : '폰 · 탭 연결') : '이 기기에서도 넣기' }[k]; el.innerHTML = `<span role="status">${esc(t)}</span>${b ? `<button type="button" class="btn sm" id="bSync">${b}</button>` : ''}`; }
  function askToken() { const d = $('#dlgTok'); if (d.open) return; $('#tokRepo').textContent = TSStore.repo().repo; d.showModal(); }
  /* 폰 · 탭 연결: GitHub 연결 글자를 관리자 열쇠로 암호화해 QR(주소의 # 뒤)로 건넨다. # 뒤는 서버로 가지 않고, 저장소에도 남기지 않는다 */
  const url64 = u => b64(u).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''), un64 = t => Uint8Array.from(atob(t.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  async function linkOut() {
    const d = $('#dlgLink'); if (d.open) return;
    try { if (!window.qrcode) await new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'ts/vendor/qrcode/qrcode.js'; s.onload = ok; s.onerror = () => no(fail('인터넷 연결을 확인해 주세요')); document.head.append(s); });
      const link = location.href.replace(/[?#].*$/, '') + '#link=' + url64(await TSAccess.encryptBytes(enc.encode(Math.ceil((Date.now() + 6e5) / 1000).toString(36) + ' ' + TSStore.repo().token)));
      const q = qrcode(0, 'L'); q.addData(link); q.make(); $('#qrBox').innerHTML = q.createSvgTag({ cellSize: 4, margin: 16, scalable: true });
      $('#bLinkCp').onclick = async () => { try { await navigator.clipboard.writeText(link); toast('링크를 복사했습니다 · 내 폰이나 탭에서 여세요'); } catch (e) { TSAsk.text('아래 주소를 복사하세요', { val: link, ok: '닫기' }); } }; $('#bLinkNo').onclick = () => d.close(); d.onclose = () => { $('#qrBox').innerHTML = ''; }; d.showModal(); $('#bLinkNo').focus();
    } catch (e) { toast(e.message || 'QR 을 만들지 못했습니다'); } }
  async function linkIn() {
    const m = /^#link=([\w-]+)$/.exec(location.hash); if (!m || !TSAccess.hasKey) return; history.replaceState(null, '', location.pathname + location.search);
    try { const [e36, tk] = dec.decode(await TSAccess.decryptBytes(un64(m[1]))).split(' '); if (!(parseInt(e36, 36) * 1000 > Date.now())) { toast('QR 이 만들어진 지 10분이 지났습니다 · 컴퓨터에서 다시 눌러 주세요'); return; } TSStore.setToken(tk); toast('이 기기를 연결했습니다'); } catch (e) { toast('연결하지 못했습니다 · 컴퓨터에서 QR 을 다시 만들어 주세요'); } }
  function start() {
    $('#syncLine').addEventListener('click', e => { if (e.target.id !== 'bSync') return; if (st.k === 'token') askToken(); else if (st.k === 'key') TSAccess.askLogin(() => location.reload()); else if (st.k === 'sample') mineBack(); else if (st.k === 'ok') { if (TSStore.repo().token) linkOut(); else askToken(); } else sync(); });
    $('#bTokNo').onclick = () => $('#dlgTok').close(); $('#bTokOk').onclick = () => { const v = $('#iTok').value.trim(); if (!v) { $('#iTok').focus(); return; } TSStore.setToken(v); $('#iTok').value = ''; $('#dlgTok').close(); sync(); };
    if (!on()) return; show('up', '다른 기기와 맞추는 중');
    (async () => { await linkIn(); const m = await DB.get('sync').catch(() => null); if (m) { base = m.base || null; hs = m.hs || {}; } sync(); })();
    addEventListener('online', () => later(300)); addEventListener('hashchange', async () => { if (/^#link=/.test(location.hash)) { await linkIn(); sync(); } }); document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') later(300); else if (timer) sync(); });
    const tick = () => { poll = setTimeout(() => { if (document.visibilityState === 'visible' && !busy && !timer) sync(); tick(); }, TSStore.repo().token ? 20000 : 120000); }; tick(); }
  /* 예시를 보기 전의 내 도면을 따로 두었다가 되돌린다 */
  async function stash() { if (P && !P.sample) await DB.set('mine', cp(P)).catch(() => { }); }
  async function mineBack() { const m = await DB.get('mine').catch(() => null); if (!m) { P = blank(); } else P = m; await DB.set('project', P).catch(() => { }); hist = []; ui.floor = firstFloor(); ui.sel = null; ui.mode = 'off'; renderAll(); sync(); }
  return { start, sync, later, stash, touch: () => { edited = true; later(st.k === 'token' ? 1500 : 4000); }, _t: { merge, join } };
})();
