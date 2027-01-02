/* TAESTEP 서비스 워커 — 인터넷이 될 때는 늘 최신 화면, 끊겼을 때만 받아 둔 사본으로 연다 (교안·그림·GitHub 요청은 건드리지 않음) */
const CACHE = 'taestep-v496';
/* 받아 둔 사본은 이 앱의 지금 저장함에서만 꺼낸다(2027-01-01). caches.match 는 같은 주소의 모든 저장함을 만든 차례로 뒤져서, 예전 앱(DPV)이 11월에 담아 둔 옛 TAESTEP 화면(흰 바탕)이 먼저 나왔다 */
const mine = q => caches.open(CACHE).then(c => c.match(q, { ignoreSearch: true }));
/* 지난 판의 저장함에서(가장 최근 것부터) — 새 판을 담다가 못 받은 파일을 채울 때만 */
const past = q => caches.keys().then(ks => ks.filter(k => /^taestep-v\d+$/.test(k) && k !== CACHE).sort((a, b) => b.slice(9) - a.slice(9)).reduce((p, k) => p.then(m => m || caches.open(k).then(c => c.match(q, { ignoreSearch: true }))), Promise.resolve()));
/* 예전 앱의 저장함에 남은 TAESTEP 화면 사본을 치운다(그 앱 자신의 파일은 건드리지 않는다) */
const sweep = () => caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ws-app-')).map(k => caches.open(k).then(c => c.keys().then(qs => Promise.all(qs.filter(q => q.url.startsWith(self.registration.scope)).map(q => c.delete(q)))))))).catch(() => null);
const safe = p => { try { return decodeURIComponent(p); } catch (e) { return p; } };
const DCACHE = 'tsdata-v1'; // 교안 · 그림 보관 (앱 판이 바뀌어도 지우지 않는다)
const DATA = /\/taestep\/(decks\/[^/]+\.json|decks-thumb\/index\.json|media\/.+\.(json|png|jpe?g|webp|gif|svg))$|\/assets\/.+\.(png|jpe?g|webp|gif|svg)$/i;
const CORE = ['./', 'index.html', 'studio.html', 'play.html', 'doc.html', 'drone.html', 'drone-share.html', 'ictc.html', 'ts/ictc-parse.js', 'ts/ictc-rule.js', 'ts/ictc-rule.css', 'ts/ictc-sys.js', 'ts/ictc-pics.js', 'ts/ictc-sys.css','ts/ictc-year.js','ts/ictc-year.css','ts/people-viz.js','ts/people-viz.css','ts/dialogs.css', 'ts/ask.js', 'send.html', 'library.html', 'manual.html', 'ts/art/mini-manual-a.webp', 'skins.html', 'ts/skins.js', 'indoor.html', 'device.html', 'ts/device.js', 'ts/floor3d.js', 'ts/indoor-sync.js', 'ts/indoor-touch.js', 'ts/vendor/qrcode/qrcode.js', 'ts/menu.js', 'ts/find.js', 'ts/holo.js', 'ts/drone-album.js', 'ts/jarvis-day.js', 'ts/jarvis-focus.js', 'ts/jarvis-heat.js', 'ts/jarvis-mist.js', 'ts/jarvis-holo.js', 'ts/jarvis-eye.js', 'ts/jarvis-ai.js', 'ts/jarvis.js', 'ts/jarvis-core.js', 'ts/jarvis.css', 'ts/compat.js', 'ts/send-preview.js', 'ts/engine.css', 'ts/app.css', 'ts/art/hub-f1.webp', 'ts/art/hub-f2.webp', 'ts/art/hub-f3.webp', 'ts/art/mini-home-t.webp', 'ts/art/mini-deck-t.webp', 'ts/art/mini-drone-t.webp', 'ts/art/mini-library-t.webp', 'ts/art/mini-skins-t.webp', 'ts/art/mini-indoor-t.webp', 'ts/art/mini-ictc-t.webp', 'ts/art/mini-doc-t.webp', 'ts/art/mini-send-t.webp', 'ts/art/mini-note-t.webp', 'ts/art/hub-bg1.jpg', 'ts/art/emblem.webp', 'ts/art/epaulette.webp', 'ts/art/gate-hero2.jpg', 'ts/art/gate-hero3c.jpg', 'ts/art/emblem-ifa.png', 'ts/art/emblem-center.png', 'ts/fonts.css', 'ts/icons.js', 'ts/engine.js', 'ts/store.js', 'ts/access.js', 'ts/hwpx-report.js', 'ts/edit.js', 'ts/export.js', 'ts/outline.js', 'ts/check.js', 'ts/pptx.js', 'ts/home.js', 'ts/studio.js', 'ts/play.js', 'icon-gate.svg', 'icon-gate-96.webp', 'manifest.webmanifest', 'ts/fonts-serif.css', 'ts/vendor/katex/katex.min.css'];
/* 명조 글꼴 조각(3MB 남짓): 판이 바뀌어도 다시 받지 않게 따로 담고, 화면이 뜬 뒤 천천히 받는다.
   activate 의 waitUntil 에 넣지 않는다 — 그 일이 끝날 때까지 브라우저가 모든 화면 이동을 붙들어, 새 판이 나올 때마다 메뉴를 눌러도 안 넘어갔다(2026-12-27) */
const FCACHE = 'tsfont-v1';
/* 배포 묶음에서 뺀 옛 그림(tools/site-trim): 사이트에 없으면 저장소에서 대신 받는다 */
const spare = (u, r) => { const m = /\/((?:taestep\/media|assets)\/.+\.(png|jpe?g|webp|gif))$/i.exec(u.pathname); return m ? fetch('https://raw.githubusercontent.com/llxodmll-beep/test901227/main/' + m[1]).then(x => x.ok ? x : r, () => r) : r; };
const extras = () => fetch('ts/fonts/serif700/index.json').then(r => r.ok ? r.json() : []).then(l => caches.open(FCACHE).then(c => l.reduce((p, u) => p.then(() => c.match(u)).then(m => m || fetch(u).then(r => r.ok ? c.put(u, r) : null)).catch(() => null), Promise.resolve()))).catch(() => null);
let fontJob = null;
self.addEventListener('fetch', e => { if (!fontJob && self.registration.active && self.registration.active.state === 'activated') { fontJob = new Promise(r => setTimeout(r, 8000)).then(extras); e.waitUntil(fontJob); } });
/* 뺀 영상: 사이트에 없으면 저장소에서 통째로 받아 요청한 구간만 잘라 보낸다(재생기는 구간으로 나눠 부른다) */
try { importScripts('ts/gone.js'); } catch (err) { }
const quick = new Set(); /* 받아 둔 것으로 바로 연 화면들 */
const goneVid = {}; const spareVid = (u, req) => { const p = safe(u.pathname).replace(/^.*?(?=taestep\/media\/)/, '');
  const job = goneVid[p] || (goneVid[p] = fetch('https://raw.githubusercontent.com/llxodmll-beep/test901227/main/' + encodeURI(p)).then(x => { if (!x.ok) throw new Error('none'); return x.blob(); }));
  return job.then(b => { const m = /^bytes=(\d+)-(\d*)$/.exec(req.headers.get('range') || ''), h = { 'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes' }; if (!m) return new Response(b, { headers: h });
    const a = +m[1], z = Math.min(b.size - 1, m[2] ? +m[2] : b.size - 1); return new Response(b.slice(a, z + 1), { status: 206, headers: Object.assign({ 'Content-Range': `bytes ${a}-${z}/${b.size}`, 'Content-Length': String(z - a + 1) }, h) }); }).catch(() => { delete goneVid[p]; return new Response('', { status: 404 }); }); };
self.addEventListener('fetch', e => { const u = new URL(e.request.url), m = u.origin === location.origin && /\/taestep\/media\/(?:.*\/)?([^\/]+\.(?:mp4|webm))$/.exec(safe(u.pathname)); if (m && e.request.method === 'GET' && self.TS_GONE && self.TS_GONE.has(m[1])) e.respondWith(fetch(e.request).then(r => r.status === 404 ? spareVid(u, e.request) : r, () => spareVid(u, e.request))); });
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(sweep()); /* 옛 사본은 새 판이 켜지기를 기다리지 않고 바로 치운다 — 지난 판이 하던 일을 마칠 때까지 몇 초씩 옛 화면이 더 나왔다 */ /* 새 판을 담다가 한 파일이라도 못 받으면 한 번 더 받고, 그래도 안 되면 지난 판의 것을 옮겨 둔다(2027-01-01). 전에는 빠진 채 지난 판을 지워, 회선이 흔들리면 꾸밈 파일이 없어 화면이 하얗게 나왔다 */
  const put = (c, u) => fetch(u, { cache: 'reload' }).then(r => { if (!r.ok) throw new Error(r.status); return c.put(u, r); });
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(CORE.map(u => put(c, u).catch(() => put(c, u)).catch(() => past(u).then(m => m ? c.put(u, m) : null)).catch(() => null))))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('taestep-') && k !== CACHE).map(k => caches.delete(k)))).then(sweep).then(() => self.clients.claim())); });
/* 휴대폰 [공유] → TAESTEP: 공유한 파일 · 글을 이 기기(IndexedDB 'taestep-share')에 잠깐 담고 전송함을 연다 — 전송함이 꺼내서 암호화해 보낸 뒤 지운다 */
const shareDb = () => new Promise((res, rej) => { const r = indexedDB.open('taestep-share', 1); r.onupgradeneeded = () => r.result.createObjectStore('q', { keyPath: 'k', autoIncrement: true }); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
async function shareIn(req) {
  try { const fd = await req.formData(); const files = fd.getAll('files').filter(f => f && typeof f === 'object' && f.size > 0).map(f => ({ name: f.name, type: f.type, blob: f }));
    const text = ['title', 'text', 'url'].map(k => fd.get(k)).filter(v => typeof v === 'string' && v.trim()).join('\n');
    if (files.length || text) { const db = await shareDb(); await new Promise((res, rej) => { const t = db.transaction('q', 'readwrite'); t.objectStore('q').add({ at: Date.now(), files, text }); t.oncomplete = res; t.onerror = () => rej(t.error); }); } } catch (e) { }
  return Response.redirect(new URL('send.html?shared=1', self.registration.scope).href, 303);
}
self.addEventListener('fetch', e => { const u = new URL(e.request.url); if (e.request.method === 'POST' && u.origin === location.origin && /\/send\.html$/.test(u.pathname) && u.searchParams.has('share')) e.respondWith(shareIn(e.request)); });
/* 큰 영상: …/bigvideo/소유자/저장소/꼬리표/조각수-조각크기-전체크기/이름.mp4 → 요청한 구간이 든 조각을 저장소에서 받아 보낸다 (조각 = raw.githubusercontent.com/소유자/저장소/꼬리표/p0000 …) */
const BIG = /\/bigvideo\/([^\/]+)\/([^\/]+)\/([^\/]+)\/(\d+)-(\d+)-(\d+)\/([^\/]+)$/;
function bigVideo(req, m) {
  const n = +m[4], cs = +m[5], total = +m[6]; if (!(n > 0 && cs > 0 && total > 0)) return Promise.resolve(new Response('', { status: 404 }));
  const part = i => `https://raw.githubusercontent.com/${m[1]}/${m[2]}/${m[3].replace(/~/g, '/')}/p${String(i).padStart(4, '0')}`; // 꼬리표 자리의 ~ 는 / (main~bigmedia~이름 = main 의 bigmedia/이름 폴더)
  const head = { 'Content-Type': /\.webm$/i.test(m[7]) ? 'video/webm' : 'video/mp4', 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-store' };
  const r = /^bytes=(\d*)-(\d*)$/.exec((req.headers.get('range') || '').trim());
  if (!r || (r[1] === '' && r[2] === '')) { let i = 0, rd = null; // 통째로: 조각을 차례로 흘려보냄
    const body = new ReadableStream({ async pull(c) { for (;;) { if (!rd) { if (i >= n) { c.close(); return; } const x = await fetch(part(i++)); if (!x.ok) throw new Error('part'); rd = x.body.getReader(); } const { done, value } = await rd.read(); if (done) { rd = null; continue; } c.enqueue(value); return; } }, cancel() { if (rd) rd.cancel().catch(() => { }); } });
    return Promise.resolve(new Response(body, { status: 200, headers: Object.assign({ 'Content-Length': String(total) }, head) })); }
  let start, end = total - 1; if (r[1] === '') start = Math.max(0, total - +r[2]); else { start = +r[1]; if (r[2] !== '') end = Math.min(end, +r[2]); }
  if (start >= total || start > end) return Promise.resolve(new Response('', { status: 416, headers: { 'Content-Range': 'bytes */' + total } }));
  /* 범위 요청: 조각 하나에서 끊지 않고 요청한 끝까지 이어서 흘려보낸다(다음 조각은 미리 연결해 둔다) — 조각 경계마다 영상이 멈칫하던 것을 막는다 */
  const iN = Math.floor(end / cs), want = end - start + 1;
  const get = i => { const a = Math.max(0, start - i * cs), pl = Math.min(cs, total - i * cs), z = Math.min(pl - 1, end - i * cs), whole = a === 0 && z === pl - 1;
    return fetch(part(i), whole ? {} : { headers: { Range: `bytes=${a}-${z}` } }).then(async x => { if (!x.ok) { const er = new Error('part'); er.status = x.status; throw er; } return (whole || x.status === 206 ? x.body : (await x.blob()).slice(a, z + 1).stream()).getReader(); }); };
  let i = Math.floor(start / cs);
  return get(i).then(first => { let rd = first, nx = null; const ahead = () => { if (!nx && i < iN) { nx = get(i + 1); nx.catch(() => { }); } }; ahead();
    const body = new ReadableStream({ async pull(c) { for (;;) { const { done, value } = await rd.read(); if (!done) { c.enqueue(value); return; } if (i >= iN) { c.close(); return; } i++; const p = nx || get(i); nx = null; rd = await p; ahead(); } },
      cancel() { try { rd.cancel().catch(() => { }); } catch (e) { } if (nx) nx.then(r => r.cancel().catch(() => { }), () => { }); } });
    return new Response(body, { status: 206, headers: Object.assign({ 'Content-Range': `bytes ${start}-${end}/${total}`, 'Content-Length': String(want) }, head) });
  }, er => new Response('', { status: er && er.status === 404 ? 404 : 502 }));
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  const big = e.request.method === 'GET' && u.origin === location.origin && BIG.exec(decodeURIComponent(u.pathname)); if (big) { e.respondWith(bigVideo(e.request, big)); return; }
  /* 목록 카드의 작은 그림: 주소에 판(?m=)이 붙어 내용이 바뀌면 주소도 바뀐다 → 받아 둔 것을 바로 쓴다. 옛 판은 새로 받을 때 치운다 */
  if (e.request.method === 'GET' && u.origin === location.origin && /\/taestep\/decks-thumb\/[^/]+\.webp$/.test(u.pathname)) {
    e.respondWith(caches.open(DCACHE).then(k => k.match(u.href).then(m => m || fetch(e.request).then(r => { if (r.ok) { const c = r.clone(); k.delete(u.href, { ignoreSearch: true }).then(() => k.put(u.href, c)).catch(() => { }); } return r; })))); return; }
  /* 입체 평면도 자료: 고치면 이름이 바뀌는 파일이라 받아 둔 것을 바로 쓴다(다시 열 때 기다리지 않게 · 인터넷 없이도) */
  if (e.request.method === 'GET' && u.origin === location.origin && /\/taestep\/media\/firstin-floor3d-[^/]+\.(bin|webp|jpg)$/.test(u.pathname)) { const key = u.origin + u.pathname, net = () => fetch(e.request).then(r => { if (r.ok && r.status === 200) { const c = r.clone(); e.waitUntil(caches.open(DCACHE).then(k => k.put(key, c)).catch(() => { })); } return r.status === 404 ? spare(u, r) : r; });
    e.respondWith(e.request.cache === 'reload' ? net() : caches.open(DCACHE).then(k => k.match(key)).then(m => m || net(), net)); return; }
  /* 교안 · 그림: 인터넷이 되면 늘 새것을 받고(브라우저가 붙들고 있는 사본을 쓰지 않고 서버에 물어본다) 받아 둔다. 끊겼을 때만 받아 둔 것으로 (인터넷 없이 발표) — 영상은 담지 않는다 */
  if (e.request.method === 'GET' && u.origin === location.origin && !e.request.headers.get('range') && DATA.test(safe(u.pathname))) { const key = u.origin + u.pathname;
    e.respondWith(fetch(e.request, { cache: 'no-cache' }).then(r => r.status === 404 ? spare(u, r) : r).then(r => { if (r.status >= 500) throw new Error(r.status); if (r.ok && r.status === 200) { const c = r.clone(); caches.open(DCACHE).then(k => k.put(key, c)).catch(() => { }); } return r; }).catch(() => caches.open(DCACHE).then(k => k.match(key)).then(m => m || Response.error()))); return; }
  if (e.request.method !== 'GET' || u.origin !== location.origin || !/(\/|\.(html|js|css|svg|png|woff2|webmanifest))$/i.test(u.pathname)) return;
  /* 글꼴 · 메뉴 그림: 받아 둔 것을 바로 쓰고 새것은 뒤에서 받아 둔다(새로고침할 때마다 글자와 그림이 늦게 나오던 것) */
  if (/\/taestep\/ts\/(fonts|art)\/.+\.(woff2|png|webp|jpg|svg)$/i.test(u.pathname)) { const fresh = () => fetch(e.request, { cache: 'no-cache' }).then(r => { if (r.ok) { const c = r.clone(); return caches.open(CACHE).then(k => k.put(e.request, c)).then(() => r, () => r); } return r; });
    const job = mine(e.request).then(m => { if (!m) return fresh(); e.waitUntil(new Promise(r => setTimeout(r, 3000)).then(fresh).catch(() => { })); return m; }); e.respondWith(job); return; }
  /* 화면 파일: 새것을 먼저 받되, 회선이 느려 정한 시간 안에 안 오면 이 기기에 받아 둔 것으로 바로 연다(메뉴를 눌러도 몇 초씩 안 넘어가던 것). 늦게 온 새것은 다음을 위해 받아 둔다 */
  const kept = () => mine(e.request);
  /* 앱 안에서 화면을 옮길 때(메뉴 · 발표에서 ESC)는 기다리지 않는다(2026-12-31): 받아 둔 화면을 바로 열고 새것은 잠시 뒤에 받아 둔다. 전에는 서버 답을 1.5초까지 기다려, 누른 뒤 옛 화면이 멈춰 있었다.
     주소를 직접 열거나 새로고침하면 전처럼 새것을 먼저 받는다. 바로 연 화면이 부르는 파일도 같은 판이 되도록 함께 받아 둔 것을 쓴다 */
  const nav = e.request.mode === 'navigate', scope = self.registration.scope, inApp = nav ? e.request.cache === 'default' && (e.request.referrer || '').startsWith(scope) : quick.has(e.clientId);
  if (inApp) { if (nav && e.resultingClientId) { quick.add(e.resultingClientId); if (quick.size > 40) quick.delete(quick.values().next().value); }
    const get = () => fetch(new Request(u.href, { cache: 'no-cache', credentials: 'same-origin' })).then(r => { if (r.ok) { const c = r.clone(); return caches.open(CACHE).then(k => k.put(u.origin + u.pathname, c)).then(() => r, () => r); } return r; });
    const has = kept(); e.waitUntil(has.then(m => m ? new Promise(r => setTimeout(r, 4000)).then(get) : 0).catch(() => { })); e.respondWith(has.then(m => m || get())); return; }
  const net = fetch(e.request, { cache: 'no-cache' }).then(r => { if (r.ok) { const c = r.clone(); e.waitUntil(caches.open(CACHE).then(k => k.put(e.request, c)).catch(() => { })); } return r.ok ? r : kept().then(m => m || r); }); /* 서버가 잠깐 오류를 내면 받아 둔 것으로 */
  const slow = new Promise(res => setTimeout(res, e.request.mode === 'navigate' ? 1500 : 2500)).then(kept).then(m => m || net);
  e.waitUntil(net.catch(() => { }));
  e.respondWith(Promise.race([net, slow]).catch(() => kept().then(m => m || Response.error())));
});
