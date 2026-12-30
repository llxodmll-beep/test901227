/* 앱 확인 창 — 브라우저 기본 창(confirm · prompt) 대신 쓴다(2026-12-30). 전송함 · 지도 · 교안 목록 · 편집에서 사용.
   await TSAsk.ok('첫 줄은 제목\n나머지는 설명', { ok: '지우기', danger: true }) → true/false
   await TSAsk.text('제목\n설명', { val, ok, type: 'number', min, max }) → 글 또는 null(취소)
   지우는 창은 [취소]에 초점을 둬서 Enter 를 잘못 눌러도 지워지지 않는다. Esc = 취소 */
window.TSAsk = (() => {
  const css = `dialog.ts-ask{box-sizing:border-box;width:min(440px,calc(100vw - 32px));max-width:none;padding:22px;border:1px solid #434343;border-radius:8px;background:#242324;color:#F8F8F6;color-scheme:dark;overscroll-behavior:contain}
html body dialog.ts-ask h3{display:block;margin:0;font-size:20px;font-weight:800;line-height:1.4;letter-spacing:-.01em;word-break:keep-all;overflow-wrap:anywhere;text-wrap:pretty}
dialog.ts-ask p{margin:10px 0 0;font-size:16px;line-height:1.6;color:#D0D0CD;white-space:pre-line;word-break:keep-all;overflow-wrap:anywhere;text-wrap:pretty}
html body dialog.ts-ask input{box-sizing:border-box;width:100%;min-height:44px;margin:16px 0 0;padding:8px 12px;font-size:16px;font-family:inherit;color:#F8F8F6;background:#17181A;border:1px solid #606060;border-radius:8px}
dialog.ts-ask .ta-r{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:8px;margin-top:20px}
dialog.ts-ask button{min-width:84px;min-height:44px;padding:0 18px;font-family:inherit;font-size:16px;font-weight:700;line-height:1.3;color:#F8F8F6;background:transparent;border:1px solid #606060;border-radius:8px;cursor:pointer}
dialog.ts-ask button:hover{background:rgba(221,221,219,.12)}dialog.ts-ask button.go{background:#F8F8F6;border-color:#F8F8F6;color:#121314}dialog.ts-ask button.go:hover{background:#fff}
dialog.ts-ask button.del{background:#C93F34;border-color:#C93F34;color:#fff}dialog.ts-ask button.del:hover{background:#D4473B}
dialog.ts-ask button:focus-visible{outline:2px solid #F8F8F6;outline-offset:2px}
@media (max-width:480px){dialog.ts-ask .ta-r button{flex:1}}`;
  let n = 0;
  const open = (msg, o, input) => new Promise(res => {
    if (!document.getElementById('tsAskCss')) { const s = document.createElement('style'); s.id = 'tsAskCss'; s.textContent = css; document.head.appendChild(s); }
    const [head, ...rest] = String(msg).split('\n'), d = document.createElement('dialog'), id = 'tsAsk' + ++n, back = document.activeElement;
    d.className = 'ts-ask'; d.setAttribute('aria-labelledby', id);
    d.innerHTML = `<form method="dialog"><h3 id="${id}"></h3>${rest.length ? `<p id="${id}p"></p>` : ''}<div class="ta-r"><button type="button" class="no">취소</button><button type="submit" class="${o.danger ? 'del' : 'go'}"></button></div></form>`;
    d.querySelector('h3').textContent = head; if (rest.length) { d.querySelector('p').textContent = rest.join('\n'); d.setAttribute('aria-describedby', id + 'p'); }
    const go = d.querySelector('[type=submit]'), no = d.querySelector('.no'); go.textContent = o.ok || '확인';
    let inp = null, yes = false; if (o.no) no.textContent = o.no; /* 취소가 「그만두기」가 아닐 때 하는 일을 적는다 */
    if (input) { inp = document.createElement('input'); inp.type = o.type || 'text'; inp.value = o.val ?? ''; inp.setAttribute('aria-labelledby', id); if (o.min != null) inp.min = o.min; if (o.max != null) inp.max = o.max; if (o.len) inp.maxLength = o.len; if (inp.type === 'number') inp.inputMode = 'numeric'; d.querySelector('.ta-r').before(inp); }
    no.onclick = () => d.close();
    d.querySelector('form').onsubmit = () => { yes = true; };
    d.addEventListener('keydown', e => e.stopPropagation());
    d.addEventListener('close', () => { d.remove(); if (back && back.isConnected && back !== document.body) back.focus({ preventScroll: true }); res(input ? (yes ? inp.value : null) : yes); }, { once: true });
    document.body.appendChild(d); d.showModal(); const f0 = inp || (o.danger ? no : go); f0.focus(); if (inp) inp.select();
    setTimeout(() => { if (d.open && !d.contains(document.activeElement) || document.activeElement === d) f0.focus(); }, 60); // 지도를 눌러 띄우면 누르는 동작이 초점을 가져간다
  });
  return { ok: (m, o = {}) => open(m, o, false), text: (m, o = {}) => open(m, o, true) };
})();
