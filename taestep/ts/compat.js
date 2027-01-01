/* TAESTEP 브라우저 호환 — 가장 먼저 불러온다. 옛 브라우저에서도 읽히도록 ES5 로만 쓴다.
   ① 꼭 필요한 기능이 없으면 빈 화면 대신 안내를 띄운다 ② 없는 기능 가운데 대신할 수 있는 것은 대신한다. */
(function () {
  var d = document, w = window, miss = [], soft = [];
  function sup(p, v) { try { return !!(w.CSS && CSS.supports && CSS.supports(p, v)); } catch (e) { return false; } }
  function sel(s) { try { return !!(w.CSS && CSS.supports && CSS.supports('selector(' + s + ')')); } catch (e) { return false; } }
  // ── 꼭 필요한 것(없으면 화면이 뜨지 않는다)
  var es = true; try { new Function('async function f(){ const a = { ...{} }; return a?.b ?? 1 }'); } catch (e) { es = false; }
  if (!es) miss.push('최신 자바스크립트');
  if (!w.Promise || !w.fetch) miss.push('fetch');
  if (!sup('display', 'grid') || !sup('color', 'var(--a)')) miss.push('CSS 격자 · 변수');
  // ── 있으면 좋은 것(없으면 일부가 다르게 보인다)
  var has = sel(':has(a)');
  if (!has) soft.push('일부 배치');
  if (!sup('width', '1cqi')) soft.push('글자 크기 맞춤');
  if (!sup('inset', '0')) soft.push('일부 배치');
  if (!(w.crypto && crypto.subtle)) soft.push('관리자 잠금 · 암호화');
  if (!w.DecompressionStream) soft.push('문서 · 엑셀 읽기');
  w.TSCompat = { missing: miss, limited: soft };

  // ── 대신할 수 있는 것
  // :has() 가 없는 브라우저: html 에 화면 이름을 붙여 같은 꾸밈이 먹게 한다(app.css 끝의 html.no-has 규칙).
  function mark() {
    var b = d.body; if (!b) return;
    var h = d.documentElement, c = h.className;
    if (!has && c.indexOf('no-has') < 0) c += ' no-has';
    if (/\bhome\b/.test(b.className) && c.indexOf('pg-home') < 0) c += ' pg-home';
    if (/\bstudio\b/.test(b.className) && c.indexOf('pg-studio') < 0) c += ' pg-studio';
    h.className = c;
  }
  // ── 꾸밈 파일(css)을 못 받았을 때(2027-01-01): 하얀 맨 화면을 보이지 않고 어두운 바탕에서 다시 받는다. 세 번 안 되면 안내 + [다시 열기]
  //    프로그램 파일(js)은 차례가 있어 따로 끼울 수 없다 → 여는 중에 빠지면 화면을 한 번만 새로 연다
  var wait = 0, root = d.documentElement;
  function hold(n) { wait += n; root.style.visibility = wait > 0 ? 'hidden' : ''; root.style.background = wait > 0 ? '#121314' : ''; }
  function again(el, n) {
    setTimeout(function () {
      var l = d.createElement('link'); l.rel = 'stylesheet'; l.setAttribute('data-re', n);
      l.href = el.getAttribute('data-src0') || el.href; l.setAttribute('data-src0', l.href); l.href += (l.href.indexOf('?') < 0 ? '?' : '&') + 're=' + n;
      l.onload = function () { hold(-1); };
      l.onerror = function () { if (n < 3) again(l, n + 1); else { hold(-1); lost(); } };
      el.parentNode.replaceChild(l, el);   // 꾸밈은 순서가 뜻이 있으므로 같은 자리에 끼운다
    }, n === 1 ? 150 : n * 700);
  }
  function lost() { bar('화면 꾸밈을 받지 못했습니다. 인터넷 연결을 확인해 주세요.', true); var x = d.getElementById('ts-compat'); if (!x || x.getAttribute('data-go')) return; x.setAttribute('data-go', '1');
    var c = d.createElement('button'); c.type = 'button'; c.appendChild(d.createTextNode('다시 열기')); c.style.cssText = 'margin-left:12px;min-height:44px;padding:0 16px;border:1px solid #121314;border-radius:8px;background:#121314;color:#fff;font:inherit;cursor:pointer'; c.onclick = function () { location.reload(); }; x.appendChild(c); }
  d.addEventListener('error', function (e) {
    var t = e.target; if (!t || !t.tagName) return;
    if (t.tagName === 'LINK' && /(^|\s)stylesheet(\s|$)/.test(t.rel) && !t.getAttribute('data-re') && t.href.indexOf(location.origin) === 0) { hold(1); again(t, 1); }
    else if (t.tagName === 'SCRIPT' && t.src && t.src.indexOf(location.origin) === 0 && d.readyState !== 'complete' && navigator.onLine !== false) {
      var k = 'ts-reopen', at = 0; try { at = +sessionStorage.getItem(k) || 0; if (Date.now() - at < 60000) return; sessionStorage.setItem(k, String(Date.now())); } catch (x) { return; }
      hold(1); setTimeout(function () { location.reload(); }, 300);
    }
  }, true);
  // ── 예전 앱의 저장함에 남은 TAESTEP 화면 사본을 치운다(2027-01-01) — 가끔 11월의 흰 화면이 나오던 것. 서비스 워커가 새 판으로 바뀌기 전에도 먹게 화면에서도 한다
  try {
    if (w.caches && /\/taestep\//.test(location.pathname)) caches.keys().then(function (ks) {
      var base = location.origin + location.pathname.replace(/\/taestep\/.*$/, '/taestep/');
      ks.forEach(function (k) { if (k.indexOf('ws-app-') === 0) caches.open(k).then(function (c) { return c.keys().then(function (qs) { qs.forEach(function (q) { if (q.url.indexOf(base) === 0) c['delete'](q); }); }); })['catch'](function () { }); });
    })['catch'](function () { });
  } catch (e) { }
  // ── 안내 띠
  function bar(txt, hard) {
    if (d.getElementById('ts-compat')) return;
    try { if (!hard && w.sessionStorage && sessionStorage.getItem('ts-compat-x')) return; } catch (e) { }
    var x = d.createElement('div'); x.id = 'ts-compat'; x.setAttribute('role', 'alert');
    x.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:2147483000;padding:12px 16px;background:#F0863A;color:#121314;font:700 15px/1.5 system-ui,-apple-system,"Malgun Gothic",sans-serif;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,.35)';
    var s = d.createElement('span'); s.appendChild(d.createTextNode(txt)); x.appendChild(s);
    if (!hard) {
      var c = d.createElement('button'); c.type = 'button'; c.appendChild(d.createTextNode('닫기'));
      c.style.cssText = 'margin-left:12px;min-height:32px;padding:0 12px;border:1px solid #121314;border-radius:6px;background:transparent;color:#121314;font:inherit;font-size:14px;cursor:pointer';
      c.onclick = function () { try { sessionStorage.setItem('ts-compat-x', '1'); } catch (e) { } if (x.parentNode) x.parentNode.removeChild(x); };
      x.appendChild(c);
    }
    d.documentElement.appendChild(x);   // body 를 통째로 다시 그리는 화면(발표)에서도 남도록 html 에 붙인다
  }
  function tell() {
    mark();
    if (miss.length) bar('이 브라우저는 오래되어 TAESTEP 화면이 열리지 않습니다. 크롬 · 엣지 · 웨일 · 삼성 인터넷 · 사파리의 최신 버전으로 열어 주세요.', true);
    else if (!has && !(d.body && /\bplay\b/.test(d.body.className)) && !/play\.html/.test(location.pathname)) bar('브라우저가 오래되어 일부 화면이 다르게 보일 수 있습니다. 최신 버전으로 올리면 정상으로 보입니다.', false);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', tell); else tell();
  // 화면이 뜨기 전에 스크립트가 통째로 멈춘 경우(문법을 못 읽는 브라우저)
  w.addEventListener('error', function (e) {
    if (e && e.message && /Unexpected token|Syntax|예기치|구문/.test(e.message)) bar('이 브라우저는 오래되어 TAESTEP 화면이 열리지 않습니다. 크롬 · 엣지 · 웨일 · 삼성 인터넷 · 사파리의 최신 버전으로 열어 주세요.', true);
  });
})();
