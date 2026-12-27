/* ICTC BOARD — 엑셀 명단 읽기 (지휘역량강화센터 대시보드)
   · 수료자 명단 / 응시자 명단 / 합격자 명단 세 가지 양식을 파일 이름과 머리글로 알아본다.
   · 전화번호는 읽지 않는다(대시보드에 쓰지 않는 개인정보는 담지 않는다).
   · 브라우저(ictc.html)와 검사 도구(node)가 같이 쓴다. 엑셀 → 2차원 배열은 SheetJS(ts/vendor/sheetjs, Apache-2.0)가 한다. */
'use strict';
(function (root) {
  const S = v => (v == null ? '' : String(v)).replace(/\s+/g, ' ').trim();
  const K = v => S(v).replace(/[\s\/()（）]/g, '');
  const pad = n => String(n).padStart(2, '0');

  /* 날짜: 엑셀 일련번호 · Date · '1979. 8. 9' · '1980-07-28' · '2026. 3. 3.(화)' → 'YYYY-MM-DD' */
  function day(v) {
    if (v == null || v === '') return '';
    if (v instanceof Date && !isNaN(v)) return `${v.getUTCFullYear()}-${pad(v.getUTCMonth() + 1)}-${pad(v.getUTCDate())}`;
    if (typeof v === 'number' && isFinite(v)) { if (v < 3000 || v > 80000) return ''; const d = new Date(Math.round((v - 25569) * 86400000)); return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`; }
    const s = S(v); if (/^\d{4,5}(\.0+)?$/.test(s)) return day(parseFloat(s));
    const m = s.match(/((?:19|20)\d\d)\s*[-.\/년]\s*(\d{1,2})\s*[-.\/월]\s*(\d{1,2})/); if (m) return `${m[1]}-${pad(m[2])}-${pad(m[3])}`;
    return '';
  }
  const num = v => { if (typeof v === 'number') return v; const m = S(v).replace(/,/g, '').match(/^-?\d+(\.\d+)?$/); return m ? parseFloat(m[0]) : null; };

  const LEVELS = ['초급', '중급', '고급', '선착대장', '지휘대장'];
  const levelOf = t => LEVELS.find(l => t.includes(l)) || '';

  /* 파일 이름 · 제목 줄에서 종류 · 과정 · 기수(회차) · 연월을 읽는다 */
  function meta(name, title) {
    const base = S(name).replace(/\.(xlsx|xls|xlsm|csv)$/i, '').replace(/\s*\(\d+\)\s*$/, '');
    const pick = (re, ...src) => { for (const s of src) { const m = s && s.match(re); if (m) return m; } return null; };
    const both = base + ' ' + S(title);
    const kind = /수료자|수료 ?명단|교육 ?결과/.test(both) ? 'edu' : /합격자|평가 ?결과|인증평가 결과/.test(both) ? 'result' : /응시자|접수/.test(both) ? 'apply' : /보직|근무 ?현황/.test(both) ? 'post' : '';
    const level = levelOf(base) || levelOf(S(title));
    const mNo = kind === 'edu' ? pick(/제\s*(\d+)\s*기/, base, S(title)) : pick(/제\s*(\d+)\s*회/, base, S(title));
    const mY = pick(/((?:19|20)\d\d)\s*년/, base, S(title)); const mM = pick(/(\d{1,2})\s*월/, base);
    return { kind, level, no: mNo ? +mNo[1] : 0, year: mY ? +mY[1] : 0, month: mM ? +mM[1] : 0, base };
  }

  const COLS = [
    ['seq', /^(연번|응시번호|번호|순번)$/], ['org2', /^소속(소방서|관서)$/], ['region', /^소속(지역|시도)$/], ['org', /^소속$|^소속기관$|^기관$/], ['dept', /^부서$|^근무부서$/],
    ['rank', /^계급$/], ['name', /^(성명|이름)$/], ['sex', /^성별$/], ['birth', /^생년월일$/], ['certNo', /^수료번호/], ['memo', /^비고$/],
    ['date', /^(응시일자|평가일|평가일자|응시일)$/], ['applyNo', /^응시번호$/], ['cert', /^인증번호/], ['result', /^(최종결과|결과|합격여부)$/], ['score', /^평가점수$|^점수$/],
    ['post', /^(보직|직위|직책)$/], ['since', /^(발령일|보직일|임용일|근무시작일)$/]
  ];
  function header(rows) {
    for (let i = 0; i < Math.min(rows.length, 15); i++) {
      const r = rows[i] || []; const ks = r.map(K);
      if (!ks.some(k => /^(성명|이름)$/.test(k)) || !ks.some(k => /^소속/.test(k))) continue;
      const map = {}; ks.forEach((k, c) => { if (!k) return; for (const [key, re] of COLS) { if (re.test(k) && map[key] === undefined) { map[key] = c; break; } } });
      /* 첫 칸이 '응시번호'(합격자 명단의 일련번호)이고 진짜 응시번호 칸이 따로 없으면 연번으로 본다 */
      return { at: i, map };
    }
    return null;
  }
  /* 합격자 명단 위쪽의 요약표(접수 · 응시 · 결시 · 합격 · 불합격) */
  function summary(rows, upto) {
    for (let i = 0; i < upto; i++) {
      const ks = (rows[i] || []).map(K); if (!ks.some(k => /접수인원|응시인원/.test(k))) continue;
      const col = {}; ks.forEach((k, c) => { if (/접수/.test(k)) col.applied = c; else if (/응시/.test(k)) col.sat = c; else if (/결시/.test(k)) col.absent = c; else if (/^불합격/.test(k)) col.fail = c; else if (/^합격/.test(k)) col.pass = c; });
      let best = null;
      for (let j = i + 1; j < Math.min(upto, i + 4); j++) { const r = rows[j] || []; const o = {}; let n = 0; for (const k in col) { const v = num(r[col[k]]); if (v != null) { o[k] = v; n++; } } if (n >= 2) { if (!best || (r.map(K).includes('전체'))) best = o; if (r.map(K).includes('전체')) break; } }
      if (best) { if (best.pass == null && best.sat != null && best.fail != null) best.pass = best.sat - best.fail; if (best.fail == null && best.sat != null && best.pass != null) best.fail = best.sat - best.pass; if (best.absent == null && best.applied != null && best.sat != null) best.absent = best.applied - best.sat; return best; }
    }
    return null;
  }
  const ORGFIX = [[/^인천소방본부$|^본부$/, '소방본부'], [/^인천소방학교$/, '소방학교'], [/^국민안전체험관$/, '인천국민안전체험관']];
  function splitOrg(v) { let s = S(v); if (!s) return ['', '']; const m = s.match(/^(\S*(?:소방서|소방본부|소방학교|특수대응단|체험관|상황실))\s+(.+)$/); let o = m ? m[1] : s, d = m ? m[2] : ''; for (const [re, to] of ORGFIX) if (re.test(o)) o = to; return [o, d]; }

  /* 한 시트(2차원 배열) → { kind, level, no, year, month, period, rows, summary, warn[] } */
  function parseSheet(name, rows) {
    rows = (rows || []).map(r => (r || []).map(c => (c == null ? '' : c))).filter(r => r.some(c => S(c) !== ''));
    if (!rows.length) return null;
    const title = S(rows[0].find(c => S(c)) || ''); const mt = meta(name, title); const h = header(rows); const warn = [];
    if (!h) return null;
    const m = h.map; const get = (r, k) => (m[k] === undefined ? '' : r[m[k]]);
    let period = ''; for (const r of rows.slice(0, h.at + 3)) { const c = r.map(S).find(x => /교육기간/.test(x)); if (c) { period = c.replace(/^[^:：]*[:：]\s*/, '').replace(/^◎\s*/, ''); break; } }
    const out = [];
    for (const r of rows.slice(h.at + 1)) {
      const nm = S(get(r, 'name')).replace(/\s+/g, ''); if (!nm || /^(성명|이름|합계|계)$/.test(nm) || /교육기간/.test(r.map(S).join(''))) continue;
      const [o1, d1] = splitOrg(get(r, 'org2') || get(r, 'org')); const dept = S(get(r, 'dept')) || d1;
      const o = { name: nm, org: o1, dept, rank: S(get(r, 'rank')) };
      const b = day(get(r, 'birth')); if (b) o.birth = b;
      const sx = S(get(r, 'sex')); if (sx) o.sex = sx;
      const dt = day(get(r, 'date')); if (dt) o.date = dt;
      const cn = S(get(r, 'certNo')).replace(/\.0+$/, ''); if (cn) o.certNo = cn;
      const an = S(get(r, 'applyNo')); if (an && /[가-힣]/.test(an)) o.applyNo = an;
      const ct = S(get(r, 'cert')); if (ct) o.cert = ct;
      const rs = S(get(r, 'result')); if (rs) o.result = /불합격|미달|탈락/.test(rs) ? '불합격' : /합격/.test(rs) ? '합격' : /결시/.test(rs) ? '결시' : rs;
      const me = S(get(r, 'memo')); if (me) o.memo = me;
      const po = S(get(r, 'post')); if (po) o.post = po; const si = day(get(r, 'since')); if (si) o.since = si;
      out.push(o);
    }
    if (!out.length) return null;
    let kind = mt.kind; if (!kind) kind = m.certNo !== undefined ? 'edu' : m.cert !== undefined ? 'result' : m.post !== undefined ? 'post' : m.date !== undefined ? 'apply' : '';
    let { level, no, year, month } = mt;
    if (kind === 'result') out.forEach(o => { if (!o.result) o.result = '합격'; });
    const dates = out.map(o => o.date).filter(Boolean).sort();
    if (kind !== 'edu' && dates.length) { year = +dates[0].slice(0, 4); month = +dates[0].slice(5, 7); }
    if (!level) { const rk = out[0].rank; level = /소방위/.test(rk) ? '초급' : /소방경/.test(rk) ? '중급' : /소방령/.test(rk) ? '고급' : ''; if (level) warn.push('과정을 계급으로 짐작했습니다'); }
    if (kind === 'edu' && title && levelOf(title) && levelOf(title) !== level) warn.push('파일 이름과 시트 제목의 과정이 다릅니다');
    if (kind === 'edu' && title && !levelOf(title)) warn.push(`시트 제목이 「${title.slice(0, 30)}」로 되어 있습니다(파일 이름 기준으로 읽음)`);
    if (!kind) warn.push('명단 종류를 알아보지 못했습니다'); if (kind !== 'post' && !no) warn.push(kind === 'edu' ? '기수를 알아보지 못했습니다' : '회차를 알아보지 못했습니다');
    const o = { kind, level, no, year, month, period, title, rows: out, warn };
    if (kind === 'result') { const sm = summary(rows, h.at); if (sm) o.summary = sm; }
    return o;
  }

  /* 엑셀 파일(ArrayBuffer) → 명단 목록. XLSX = SheetJS */
  function parseBook(XLSX, name, buf) {
    const wb = XLSX.read(buf, { type: 'array', cellDates: false, cellStyles: false });
    const res = [];
    for (const sn of wb.SheetNames) { const ws = wb.Sheets[sn]; if (!ws) continue; const rows = XLSX.utils.sheet_to_json(ws, { header: 1, raw: true, defval: '' }); const p = parseSheet(name, rows); if (p) { p.file = name; p.sheet = sn; res.push(p); } }
    return res;
  }

  /* ZIP 풀기 (폴더째 묶은 파일을 그대로 넣을 수 있게). 이름은 UTF-8 표시가 없으면 EUC-KR(윈도 압축)로 읽는다 */
  async function unzip(buf) {
    const u = new Uint8Array(buf), dv = new DataView(u.buffer, u.byteOffset, u.byteLength); let e = u.length - 22;
    for (; e >= 0 && e > u.length - 70000; e--) if (dv.getUint32(e, true) === 0x06054b50) break; if (e < 0 || dv.getUint32(e, true) !== 0x06054b50) throw new Error('ZIP 파일이 아닙니다');
    const n = dv.getUint16(e + 10, true); let p = dv.getUint32(e + 16, true); const out = [];
    const dec = (bytes, utf) => { try { return new TextDecoder(utf ? 'utf-8' : 'euc-kr', utf ? { fatal: true } : undefined).decode(bytes); } catch (x) { try { return new TextDecoder('euc-kr').decode(bytes); } catch (y) { return new TextDecoder().decode(bytes); } } };
    for (let i = 0; i < n && dv.getUint32(p, true) === 0x02014b50; i++) {
      const flag = dv.getUint16(p + 8, true), method = dv.getUint16(p + 10, true), csz = dv.getUint32(p + 20, true), nl = dv.getUint16(p + 28, true), el = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true), lo = dv.getUint32(p + 42, true);
      const nb = u.subarray(p + 46, p + 46 + nl); let name = dec(nb, !!(flag & 0x800)); if (!(flag & 0x800)) { try { const t = new TextDecoder('utf-8', { fatal: true }).decode(nb); if (/[가-힣]/.test(t)) name = t; } catch (x) { } }
      p += 46 + nl + el + cl; if (name.endsWith('/') || /(^|\/)(__MACOSX|\.)/.test(name)) continue;
      const ln = dv.getUint16(lo + 26, true), le = dv.getUint16(lo + 28, true); const data = u.subarray(lo + 30 + ln + le, lo + 30 + ln + le + csz);
      let body; if (method === 0) body = data.slice(); else if (method === 8) { const ds = new DecompressionStream('deflate-raw'); const w = ds.writable.getWriter(); w.write(data); w.close(); body = new Uint8Array(await new Response(ds.readable).arrayBuffer()); } else continue;
      out.push({ name: name.split('/').pop(), path: name, data: body });
    }
    return out;
  }

  /* 주차별 운영 계획 표: [주차, 기간, 과정] 줄 → [{ w, s, e, t:[줄], k(edu·exam·special·off·prep) }]. 두 주를 합친 칸은 아랫줄에 과정이 없으므로 앞 주의 것을 잇는다 */
  function weekRows(rows, year) {
    const out = []; for (const r of rows) {
      const w = +(r[0] || '').trim(), d = /^\d{1,2}$/.test((r[0] || '').trim()) && (r[1] || '').match(/^\s*(?:\d{2}\.)?(\d{1,2})\.\s*(\d{1,2})\.\s*~\s*(?:\d{2}\.\s*)?(\d{1,2})\.\s*(\d{1,2})\.\s*$/); if (!d || w < 1 || w > 53 || out.some(x => x.w === w)) continue;
      const sy = w === 1 && +d[1] === 12 ? year - 1 : year, ey = +d[3] < +d[1] ? sy + 1 : sy; const tx = (r[2] || '').replace(/\s+/g, ' ').trim().replace(/^-\s*|\s*-$/g, '').trim();
      const o = { w, s: `${sy}-${pad(d[1])}-${pad(d[2])}`, e: `${ey}-${pad(d[3])}-${pad(d[4])}`, t: tx ? tx.split(/\s+(?=제\s*\d+\s*기)/) : [] };
      if (!tx) { const p = out[out.length - 1]; if (p && p.w === w - 1) { o.t = p.t; o.k = p.k; } } else o.k = /평가/.test(tx) ? 'exam' : /드론|특성화/.test(tx) ? 'special' : /제\s*\d+\s*기/.test(tx) ? 'edu' : /\d{1,2}\.\s*\d{1,2}|휴/.test(tx) ? 'off' : 'prep';
      out.push(o);
    } return out.length >= 10 ? out.sort((a, b) => a.w - b.w) : [];
  }

  /* 운영계획(hwpx)의 「교육 및 평가 일정표」 → [{ kind(edu·special·exam), course, target, no, s, e, n, memo }] */
  async function parsePlan(name, buf) {
    const files = await unzip(buf); const secs = files.filter(f => /^Contents\/section\d+\.xml$/.test(f.path)).sort((a, b) => a.path.localeCompare(b.path, 'en', { numeric: true }));
    if (!secs.length) throw new Error('한글(hwpx) 문서가 아닙니다');
    const xml = secs.map(f => new TextDecoder().decode(f.data)).join('\n');
    const un = t => t.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&amp;/g, '&');
    const rows = []; let row = null; const re = /<hp:tr\b|<\/hp:tr>|<hp:tc\b|<hp:t\b[^>]*>([\s\S]*?)<\/hp:t>/g; let m;
    while ((m = re.exec(xml))) { const t = m[0]; if (t.startsWith('<hp:tr')) row = []; else if (t.startsWith('</hp:tr')) { if (row && row.length) rows.push(row.map(S)); row = null; } else if (t.startsWith('<hp:tc')) { if (row) row.push(''); } else if (row && row.length) row[row.length - 1] += ' ' + un(m[1]); }
    const ym = (S(name) + ' ' + un(xml.slice(0, 400000))).match(/(20\d\d)\s*년도?\s*현장지휘관[^<]{0,30}(일정|운영)/) || S(name).match(/(20\d\d)/); const year = ym ? +ym[1] : new Date().getFullYear();
    const out = [], seen = new Set();
    for (const r of rows) {
      const d = (r[0] || '').match(/^(\d{1,2})\.\s*(\d{1,2})\.\s*~\s*(\d{1,2})\.\s*(\d{1,2})\./); if (!d || r.length < 3) continue;
      const course = r[1] || '', noT = r[2] || ''; if (/~/.test(noT) || !/제\s*\d+\s*(기|회)/.test(noT)) continue;
      const kind = /평가/.test(course) ? 'exam' : /특성화|드론/.test(course + (r[4] || '')) ? 'special' : 'edu';
      if (kind !== 'exam' && /회/.test(noT)) continue; /* 평가 계획표의 '대상 기수' 줄은 일정이 아니다 */
      const tg = (course.match(/대상\s*[:：]\s*([위경령정감])/) || course.match(/\(([위경령정감])\)/) || [])[1] || '';
      const o = { kind, course: course.replace(/\s*\/\s*대상\s*[:：].*$/, '').replace(/\s*\([위경령정감]\)\s*$/, '').trim(), target: tg, no: +(noT.match(/\d+/) || [0])[0], unit: /회/.test(noT) ? '회' : '기',
        s: `${year}-${pad(d[1])}-${pad(d[2])}`, e: `${year}-${pad(d[3])}-${pad(d[4])}`, n: (r[3] || '').replace(/\s/g, ''), memo: r[4] || '' };
      const dd = (r[0].match(/\/\s*(\d+)\s*일/) || [])[1]; if (dd) o.days = +dd;
      const k = [o.kind, o.course, o.target, o.no, o.s].join('|'); if (seen.has(k)) continue; seen.add(k); out.push(o);
    }
    out.sort((a, b) => a.s.localeCompare(b.s));
    const weeks = weekRows(rows, year); return Object.assign({ year, items: out, file: name }, weeks.length ? { weeks } : {});
  }

  const api = { S, K, day, meta, parseSheet, parseBook, parsePlan, weekRows, unzip, LEVELS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ICTCParse = api;
})(typeof self !== 'undefined' ? self : this);
