/* TAESTEP 메인의 「오늘 볼 것」 자료(2026-12-30 사용자 요청 「메인 화면 업그레이드」) — 화면은 jarvis.js 가 그린다.
   센터 연간 일정 · 문서 기한은 암호화 자료라 관리자 열쇠가 있는 기기에서만, 그 기기 안에서 푼다. 푼 내용은 어디에도 담아 두지 않는다. 게스트 · 열쇠 없는 기기에는 빈 목록 */
'use strict';
window.TSDay = (() => {
  const A = () => window.TSAccess || (typeof TSAccess !== 'undefined' ? TSAccess : null), ok = s => /^\d{4}-\d\d-\d\d/.test(s || '');
  const get = u => fetch(u, { cache: 'no-cache' }).then(r => r.ok ? r.json() : null).catch(() => null), open = f => f && f.secret ? A().decryptJson(f.secret).catch(() => null) : null;
  const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`, left = s => Math.round((new Date(s.slice(0, 10) + 'T00:00') - new Date(iso(new Date()) + 'T00:00')) / 864e5);
  const md = s => { const d = new Date(s.slice(0, 10) + 'T00:00'); return `${d.getMonth() + 1}월 ${d.getDate()}일(${'일월화수목금토'[d.getDay()]})`; }, span = (s, e) => ok(e) && e.slice(0, 10) !== s.slice(0, 10) ? `${md(s)} ~ ${md(e)}` : md(s);
  let raw = null;
  const load = async () => {
    const a = A(); if (!a || a.isGuest || !a.hasKey) { raw = null; return; }
    const [c, d, r] = await Promise.all([get('ictc/data.json'), get('doc/index.json'), get('drone/data.json')]), [C, D] = await Promise.all([open(c), open(d)]);
    raw = a.isGuest ? null : { plan: C && C.plan && C.plan.items || [], docs: D && D.docs || [], dr: Object.values(r && r.courses || {}) };
  };
  /* 일정 두 건(하는 중 → 가까운 차례) + 기한이 가까운 문서 한 줄(문서 화면과 같은 기준: 14일 안 · 지난 것 먼저) */
  const list = () => {
    if (!raw || !A() || A().isGuest) return [];
    const KN = { edu: '교육', exam: '평가', special: '특성화' }, ev = raw.plan.map(x => ({ s: x.s, e: x.e, t: `${x.course}${x.target ? ` (${x.target})` : ''} 제${x.no}${x.unit || '기'}`, k: KN[x.kind] || '일정', u: 'ictc.html#plan' }))
      .concat(raw.dr.map(x => ({ s: x.start, e: x.end, t: `드론 ${x.name || x.title}`, k: '교육', u: 'drone.html' })))
      .filter(x => ok(x.s) && left(ok(x.e) ? x.e : x.s) >= 0).sort((p, q) => p.s < q.s ? -1 : p.s > q.s ? 1 : 0).slice(0, 2)
      .map(x => { const n = left(x.s); return { n, ev: 1, tag: n < 0 ? '진행 중' : n ? 'D-' + n : '오늘', title: /교육|평가/.test(x.t) || x.k === '특성화' ? x.t : `${x.t} ${x.k}`, sub: span(x.s, x.e), url: x.u }; });
    const due = raw.docs.filter(d => ok(d.due) && d.box !== 'arc' && d.stage !== '최종' && left(d.due) <= 14).sort((p, q) => p.due < q.due ? -1 : 1);
    if (due.length) { const d = due[0], n = left(d.due); ev.push({ n, late: due.filter(x => left(x.due) < 0).length, tag: n < 0 ? '지남' : n ? 'D-' + n : '오늘', hot: n <= 0, title: d.title, sub: `문서 기한 ${md(d.due)}${due.length > 1 ? ` · 외 ${due.length - 1}건` : ''}`, url: due.length > 1 ? 'doc.html' : 'doc.html#d-' + d.id }); }
    return ev.sort((p, q) => p.n - q.n);
  };
  /* 첫 인사에 붙이는 한 문장 */
  const line = l => { const e = l.find(x => x.ev), d = l.find(x => !x.ev); return e && e.n < 0 ? `${e.title} 진행 중입니다.` : e && !e.n ? `오늘 ${e.title} 있습니다.` : d && d.late ? `기한이 지난 문서가 ${d.late}건 있습니다.` : d && !d.n ? '오늘이 기한인 문서가 있습니다.' : e && e.n <= 60 ? `다음 일정은 ${e.n}일 뒤입니다.` : ''; };
  return { load, list, line };
})();
