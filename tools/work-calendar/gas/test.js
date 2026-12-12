// Code.gs 를 가짜 구글 캘린더로 돌려 보는 시험 (node tools/work-calendar/gas/test.js)
const vm = require('vm'), fs = require('fs'), path = require('path');
const KST = 9 * 3600000, DAY = 86400000;
let nid = 1;
function mkEvent(cal, o) {
  const e = Object.assign({ id: 'e' + (nid++), loc: '', desc: '', color: '', series: null }, o);
  return {
    _o: e,
    getId: () => e.id, getTitle: () => e.title, getLocation: () => e.loc, getDescription: () => e.desc, getColor: () => e.color,
    isAllDayEvent: () => !!e.all, isRecurringEvent: () => !!e.series,
    getStartTime: () => new Date(e.s), getEndTime: () => new Date(e.e),
    getAllDayStartDate: () => new Date(e.s), getAllDayEndDate: () => new Date(e.e),
    setTitle: v => { e.title = v; }, setLocation: v => { e.loc = v; }, setDescription: v => { e.desc = v; }, setColor: v => { e.color = v; },
    setTime: (a, b) => { e.s = +a; e.e = +b; e.all = false; }, setAllDayDates: (a, b) => { e.s = +a; e.e = +b; e.all = true; },
    deleteEvent: () => { cal._ev = cal._ev.filter(x => x._o !== e); },
    getEventSeries: () => ({ deleteEventSeries: () => { cal._ev = cal._ev.filter(x => x._o.id !== e.id); } }),
  };
}
function mkCal(id, name, owned) {
  const c = {
    _ev: [], getId: () => id, getName: () => name, getColor: () => '#039BE5', isOwnedByMe: () => owned, isHidden: () => false, isSelected: () => true,
    getTimeZone: () => 'Asia/Seoul',
    getEvents: (a, b) => c._ev.filter(x => x._o.s < +b && x._o.e > +a).sort((x, y) => x._o.s - y._o.s),
    getEventById: id2 => c._ev.find(x => x._o.id === id2) || null,
    createEvent: (t, a, b, o) => { const ev = mkEvent(c, { title: t, s: +a, e: +b, loc: o.location, desc: o.description }); c._ev.push(ev); return ev; },
    createAllDayEvent: (t, a, b, o) => { const ev = mkEvent(c, { title: t, s: +a, e: +b, all: true, loc: o.location, desc: o.description }); c._ev.push(ev); return ev; },
    createEventSeries: (t, a, b, r, o) => series(c, t, +a, +b, r, false),
    createAllDayEventSeries: (t, a, r, o) => series(c, t, +a, +a + DAY, r, true),
  };
  return c;
}
function series(c, t, a, b, r, all) {
  const id = 's' + (nid++); const step = r.k === 'w' ? 7 * DAY : 30 * DAY;
  for (let i = 0; i < 5; i++) c._ev.push(mkEvent(c, { id, title: t, s: a + i * step, e: b + i * step, all, series: true }));
  return { getId: () => id, setColor: v => c._ev.filter(x => x._o.id === id).forEach(x => x._o.color = v) };
}
const main = mkCal('me@gmail.com', '내 캘린더', true);
const hol = mkCal('ko.south_korea#holiday@group.v.calendar.google.com', '대한민국의 휴일', false);
hol._ev.push(mkEvent(hol, { title: '성탄절', s: Date.parse('2026-12-25T00:00:00+09:00'), e: Date.parse('2026-12-26T00:00:00+09:00'), all: true }));
const ctx = {
  CalendarApp: {
    getDefaultCalendar: () => main, getAllCalendars: () => [main],
    getCalendarById: id => (id === main.getId() ? main : id === hol.getId() ? hol : null),
    newRecurrence: () => { const r = { addWeeklyRule() { r.k = 'w'; return r; }, addMonthlyRule() { r.k = 'm'; return r; }, until(d) { r.u = d; return r; } }; return r; },
  },
  Utilities: {
    parseDate: s => new Date(s + 'T00:00:00+09:00'),
    formatDate: d => new Date(+d + KST).toISOString().slice(0, 10),
  },
  ContentService: { MimeType: { JSON: 'json' }, createTextOutput: s => ({ s, setMimeType() { return this; } }) },
};
vm.createContext(ctx);
const code = fs.readFileSync(path.join(__dirname, 'Code.gs'), 'utf8').replace('__TOKEN__', 'T');
vm.runInContext(code, ctx);
const call = p => JSON.parse(ctx.handle({ parameter: Object.assign({ token: 'T' }, p)}).s);
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };

ok(call({ action: 'ping', token: 'x' }).error === 'token', '틀린 암호 막음');
ok(call({ action: 'ping' }).data.tz === 'Asia/Seoul', 'ping');
const t1 = Date.parse('2026-12-15T14:00:00+09:00');
let r = call({ action: 'save', data: JSON.stringify({ title: '드론 TF 회의', start: t1, end: t1 + 3600000, loc: '3층', color: '9' }) });
ok(r.ok && r.data.title === '드론 TF 회의' && r.data.color === '9' && r.data.start === t1, '시간 일정 만들기');
const created = r.data;
r = call({ action: 'save', data: JSON.stringify({ title: '운영계획 보고', all: true, start: '2026-12-18', end: '2026-12-19', color: '11' }) });
ok(r.ok && r.data.start === '2026-12-18' && r.data.end === '2026-12-19' && r.data.all, '하루 종일 일정 만들기');
r = call({ action: 'list', from: '2026-12-01', to: '2027-01-01' });
ok(r.ok && r.data.length === 3, '목록 3건(휴일 포함) — ' + (r.data && r.data.length));
ok(r.data.some(e => e.hol && e.title === '성탄절' && !e.edit), '휴일은 고칠 수 없음 표시');
r = call({ action: 'save', data: JSON.stringify(Object.assign({}, created, { title: '드론 TF 회의(변경)', start: t1 + DAY, end: t1 + DAY + 7200000 })) });
ok(r.ok && r.data.title === '드론 TF 회의(변경)' && r.data.start === t1 + DAY, '일정 고치기 · 날짜 옮기기');
r = call({ action: 'save', data: JSON.stringify({ title: '주간 회의', start: t1, end: t1 + 3600000, repeat: 'weekly', color: '9' }) });
ok(r.ok && r.data.series, '매주 반복 만들기');
const ser = r.data;
let n = call({ action: 'list', from: '2026-12-01', to: '2027-02-01' }).data.filter(e => e.title === '주간 회의').length;
ok(n === 5, '반복 5회 보임');
const second = call({ action: 'list', from: '2026-12-01', to: '2027-02-01' }).data.filter(e => e.title === '주간 회의')[1];
call({ action: 'remove', data: JSON.stringify(second) });
n = call({ action: 'list', from: '2026-12-01', to: '2027-02-01' }).data.filter(e => e.title === '주간 회의').length;
ok(n === 4, '반복 중 한 회차만 지움');
call({ action: 'remove', data: JSON.stringify(Object.assign({}, ser, { whole: true })) });
n = call({ action: 'list', from: '2026-12-01', to: '2027-02-01' }).data.filter(e => e.title === '주간 회의').length;
ok(n === 0, '반복 전체 지움');
ok(call({ action: 'nope' }).ok === false, '모르는 요청은 오류');
console.log(fails ? 'FAILS ' + fails : 'ALL PASS');
process.exit(fails ? 1 : 0);
