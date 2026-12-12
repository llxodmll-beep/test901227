/**
 * TAE PLAN 업무 달력 ↔ 구글 캘린더 연결 다리
 * - 이 코드는 내 구글 계정 안(Apps Script)에서만 돌고, 내 캘린더만 읽고 씁니다.
 * - 아래 TOKEN(연결 암호)을 아는 프로그램만 쓸 수 있습니다. 다른 사람에게 보여 주지 마세요.
 */
var TOKEN = '__TOKEN__';
var HOLIDAY = 'ko.south_korea#holiday@group.v.calendar.google.com';
var DAY = 86400000;

function doGet(e) { return handle(e); }
function doPost(e) { return handle(e); }

function handle(e) {
  var p = (e && e.parameter) || {};
  if (p.token !== TOKEN) return out({ ok: false, error: 'token' });
  try {
    var data;
    if (p.action === 'ping') data = { v: 1, tz: CalendarApp.getDefaultCalendar().getTimeZone(), cal: CalendarApp.getDefaultCalendar().getName() };
    else if (p.action === 'calendars') data = calendars();
    else if (p.action === 'list') data = list(p.from, p.to, p.cals);
    else if (p.action === 'save') data = save(JSON.parse(p.data));
    else if (p.action === 'remove') data = remove(JSON.parse(p.data));
    else throw new Error('unknown action: ' + p.action);
    return out({ ok: true, data: data });
  } catch (err) {
    return out({ ok: false, error: String((err && err.message) || err) });
  }
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function tzOf(c) { return (c && c.getTimeZone()) || CalendarApp.getDefaultCalendar().getTimeZone(); }
function day(s, c) { return Utilities.parseDate(s, tzOf(c), 'yyyy-MM-dd'); }
function fmtDay(d, c) { return Utilities.formatDate(d, tzOf(c), 'yyyy-MM-dd'); }

function calendars() {
  var def = CalendarApp.getDefaultCalendar().getId();
  return CalendarApp.getAllCalendars().map(function (c) {
    return { id: c.getId(), name: c.getName(), color: c.getColor(), owned: c.isOwnedByMe(), primary: c.getId() === def, hidden: c.isHidden(), selected: c.isSelected() };
  });
}

function pickCalendars(ids) {
  var res = [];
  if (ids) ids.split(',').forEach(function (id) { var c = CalendarApp.getCalendarById(id); if (c) res.push(c); });
  else CalendarApp.getAllCalendars().forEach(function (c) { if (!c.isHidden() && c.isSelected()) res.push(c); });
  if (!res.length) res.push(CalendarApp.getDefaultCalendar());
  var hasHoliday = res.some(function (c) { return c.getId() === HOLIDAY; });
  if (!hasHoliday) { try { var h = CalendarApp.getCalendarById(HOLIDAY); if (h) res.push(h); } catch (x) { } }
  return res;
}

function list(from, to, ids) {
  var res = [];
  pickCalendars(ids).forEach(function (c) {
    var owned = c.isOwnedByMe(), hol = c.getId().indexOf('#holiday@') >= 0;
    c.getEvents(day(from, c), day(to, c)).forEach(function (ev) { res.push(pack(ev, c, owned, hol)); });
  });
  return res;
}

function pack(ev, c, owned, hol) {
  var all = ev.isAllDayEvent();
  var o = {
    id: ev.getId(), cal: c.getId(), calName: c.getName(), calColor: c.getColor(),
    title: ev.getTitle(), loc: ev.getLocation(), desc: ev.getDescription(), color: ev.getColor(),
    all: all, series: ev.isRecurringEvent(), hol: hol, edit: owned && !hol,
    orig: ev.getStartTime().getTime()
  };
  if (all) { o.start = fmtDay(ev.getAllDayStartDate(), c); o.end = fmtDay(ev.getAllDayEndDate(), c); }
  else { o.start = ev.getStartTime().getTime(); o.end = ev.getEndTime().getTime(); }
  return o;
}

/** 반복 일정은 같은 id 가 여러 개라서, 원래 시작 시각(orig)으로 그 회차를 찾는다 */
function find(d) {
  var c = CalendarApp.getCalendarById(d.cal) || CalendarApp.getDefaultCalendar();
  var t = Number(d.orig);
  var exact = null, any = null;
  c.getEvents(new Date(t - DAY), new Date(t + DAY)).forEach(function (ev) {
    if (ev.getId() !== d.id) return;
    if (ev.getStartTime().getTime() === t) exact = ev; else if (!any) any = ev;
  });
  var hit = exact || any || c.getEventById(d.id);
  if (!hit) throw new Error('일정을 찾지 못했습니다(다른 곳에서 지웠을 수 있음)');
  return { c: c, ev: hit };
}

function save(d) {
  var opts = { location: d.loc || '', description: d.desc || '' };
  var c, ev;
  if (d.id) {
    var f = find(d); c = f.c; ev = f.ev;
    ev.setTitle(d.title);
    ev.setLocation(d.loc || '');
    ev.setDescription(d.desc || '');
    if (d.all) ev.setAllDayDates(day(d.start, c), day(d.end, c));
    else ev.setTime(new Date(Number(d.start)), new Date(Number(d.end)));
  } else {
    c = (d.cal && CalendarApp.getCalendarById(d.cal)) || CalendarApp.getDefaultCalendar();
    var rec = null;
    if (d.repeat === 'weekly') rec = CalendarApp.newRecurrence().addWeeklyRule();
    else if (d.repeat === 'monthly') rec = CalendarApp.newRecurrence().addMonthlyRule();
    if (rec && d.until) rec = rec.until(day(d.until, c));
    if (rec) {
      var s = d.all ? c.createAllDayEventSeries(d.title, day(d.start, c), rec, opts)
                    : c.createEventSeries(d.title, new Date(Number(d.start)), new Date(Number(d.end)), rec, opts);
      if (d.color) s.setColor(d.color);
      var t0 = d.all ? day(d.start, c).getTime() : Number(d.start);
      var first = c.getEvents(new Date(t0 - DAY), new Date(t0 + 2 * DAY)).filter(function (x) { return x.getId() === s.getId(); })[0];
      return first ? pack(first, c, true, false) : { id: s.getId() };
    }
    ev = d.all ? c.createAllDayEvent(d.title, day(d.start, c), day(d.end, c), opts)
               : c.createEvent(d.title, new Date(Number(d.start)), new Date(Number(d.end)), opts);
  }
  if (d.color) ev.setColor(d.color);
  return pack(ev, c, true, false);
}

function remove(d) {
  var f = find(d);
  if (d.whole && f.ev.isRecurringEvent()) f.ev.getEventSeries().deleteEventSeries();
  else f.ev.deleteEvent();
  return true;
}
