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
