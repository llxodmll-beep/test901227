/* hwpx-report.js — 보고서 원고(글) → 학교장 보고서 양식 hwpx, 브라우저 안에서 만든다.
   tools/report/make_report.py 를 그대로 옮긴 것(같은 원고면 같은 section0.xml · header.xml 이 나온다).
   원고 문법: .claude/skills/report/SKILL.md 4절. 여기서 더한 것 하나:
     [이미지] 이름 | 폭mm | 설명     ← images[이름] = { bytes: Uint8Array, ext: 'png'|'jpg', w: 픽셀, h: 픽셀 } 을 넣는다
   쓰는 법: const u8 = await HwpxReport.make(원고, { images });  → Blob 으로 내려받기
   자료는 브라우저 밖으로 나가지 않는다(서버로 보내지 않음). */
(function (root) {
  const XML_HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes" ?>';
  const NS = 'xmlns:ha="http://www.hancom.co.kr/hwpml/2011/app" xmlns:hp="http://www.hancom.co.kr/hwpml/2011/paragraph" '
    + 'xmlns:hp10="http://www.hancom.co.kr/hwpml/2016/paragraph" xmlns:hs="http://www.hancom.co.kr/hwpml/2011/section" '
    + 'xmlns:hc="http://www.hancom.co.kr/hwpml/2011/core" xmlns:hh="http://www.hancom.co.kr/hwpml/2011/head" '
    + 'xmlns:hhs="http://www.hancom.co.kr/hwpml/2011/history" xmlns:hm="http://www.hancom.co.kr/hwpml/2011/master-page" '
    + 'xmlns:hpf="http://www.hancom.co.kr/schema/2011/hpf" xmlns:dc="http://purl.org/dc/elements/1.1/" '
    + 'xmlns:opf="http://www.idpf.org/2007/opf/" xmlns:ooxmlchart="http://www.hancom.co.kr/hwpml/2016/ooxmlchart" '
    + 'xmlns:hwpunitchar="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar" xmlns:epub="http://www.idpf.org/2007/ops" '
    + 'xmlns:config="urn:oasis:names:tc:opendocument:xmlns:config:1.0"';
  const LANGS = ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user'];
  const FONTS = ['함초롬돋움', '함초롬바탕', 'HY헤드라인M', '휴먼명조', '맑은 고딕'];
  const [F_DOT, F_BAT, F_HEAD, F_BODY, F_GOTHIC] = [0, 1, 2, 3, 4];
  const MM = 7200 / 25.4, PAGE_W = 59528, PAGE_H = 84188, MARGIN_LR = Math.round(20 * MM), TEXT_W = PAGE_W - 2 * MARGIN_LR - 300;
  const NAVY = '#1f3864', BLUE = '#0000ff', RED = '#c00000', GRAY = '#7f7f7f';
  const FILL_TITLE = '#dbe5f1', FILL_HEAD = '#dfe6f7', FILL_BOX = '#f2f2f2', FILL_FIG = '#fafafa', YELLOW = '#ffff00';
  const ROMAN = 'ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ';
  const pyRound = x => { const f = Math.floor(x), d = x - f; return d > .5 ? f + 1 : d < .5 ? f : (f % 2 ? f + 1 : f); };   // 파이썬 round(반올림 짝수)
  const escape = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const allv = v => LANGS.map(l => `${l}="${v}"`).join(' ');
  const HWP_WIDTHS = ['0.1 mm', '0.12 mm', '0.15 mm', '0.2 mm', '0.25 mm', '0.3 mm', '0.4 mm', '0.5 mm', '0.6 mm', '0.7 mm', '1.0 mm', '1.5 mm', '2.0 mm', '3.0 mm', '4.0 mm', '5.0 mm'];
  function hwpWidth(w){
    if (HWP_WIDTHS.includes(w)) return w;
    const v = parseFloat(String(w).replace('mm', '').trim());
    return HWP_WIDTHS.slice().sort((a, b) => (Math.abs(parseFloat(a) - v) - Math.abs(parseFloat(b) - v)) || (parseFloat(a) - parseFloat(b)))[0];
  }
  class Registry {
    constructor(start = 0){ this.items = new Map(); this.start = start; }
    get(key){ const k = JSON.stringify(key); if (!this.items.has(k)) this.items.set(k, { id: this.start + this.items.size, key }); return this.items.get(k).id; }
  }
  const len = s => [...s].length;

  class Doc {
    constructor(){
      this.cp = new Registry(); this.pp = new Registry(); this.bf = new Registry(1);
      this.bf.get([...Array(4)].flatMap(() => ['NONE', '0.1 mm', '#000000']).concat([null]));
      this.bf.get([...Array(4)].flatMap(() => ['NONE', '0.1 mm', '#000000']).concat(['none']));
      this.char(); this.para();
      this.plain = []; this.pid = 0; this.images = []; this.oid = 0;
    }
    char(size = 10, font = F_BAT, bold = false, under = false, color = '#000000', shade = 'none'){ return this.cp.get([Math.trunc(size * 100), font, bold, under, color, shade]); }
    para(align = 'JUSTIFY', left = 0, indent = 0, prev = 0, nxt = 0, ls = 160, keep = false){ return this.pp.get([align, left, indent, prev, nxt, ls, keep]); }
    P(o = {}){ return this.para(o.align ?? 'JUSTIFY', o.left ?? 0, o.indent ?? 0, o.prev ?? 0, o.nxt ?? 0, o.ls ?? 160, o.keep ?? false); }
    border(l = 'SOLID', r = 'SOLID', t = 'SOLID', b = 'SOLID', o = {}){
      const w = o.w || '0.12 mm', color = o.color || '#000000';
      const side = (ty, wd) => [ty, wd || w, color];
      return this.bf.get([...side(l), ...side(r), ...side(t, o.wt), ...side(b, o.wb), o.fill ?? null]);
    }
    runs(text, size, font, color = '#000000', bold = false){
      const out = [], plain = [];
      for (let tok of text.split(/(\*\*.+?\*\*|__.+?__|==.+?==|\{\{.+?\}\})/)) {
        if (!tok) continue;
        const kw = { size, font, color, bold, under: false, shade: 'none' };
        if (tok.startsWith('**') && tok.endsWith('**') && len(tok) > 4) { tok = tok.slice(2, -2); kw.bold = true; }
        else if (tok.startsWith('__') && tok.endsWith('__') && len(tok) > 4) { tok = tok.slice(2, -2); kw.under = true; kw.bold = true; }
        else if (tok.startsWith('==') && tok.endsWith('==') && len(tok) > 4) { tok = tok.slice(2, -2); kw.shade = YELLOW; kw.bold = true; }
        else if (tok.startsWith('{{') && tok.endsWith('}}')) { tok = tok.slice(2, -2); kw.color = BLUE; kw.bold = true; }
        for (const part of tok.split(/(확인 필요)/)) {
          if (!part) continue;
          const k2 = part === '확인 필요' ? { ...kw, shade: YELLOW, color: RED } : kw;
          out.push(`<hp:run charPrIDRef="${this.char(k2.size, k2.font, k2.bold, k2.under, k2.color, k2.shade)}"><hp:t>${escape(part)}</hp:t></hp:run>`);
          plain.push(part);
        }
      }
      return [out.join('') || `<hp:run charPrIDRef="${this.char(size, font)}"><hp:t/></hp:run>`, plain.join('')];
    }
    p(inner, pp = 0, pageBreak = false){
      this.pid += 1;
      return `<hp:p id="${this.pid}" paraPrIDRef="${pp}" styleIDRef="0" pageBreak="${pageBreak ? 1 : 0}" columnBreak="0" merged="0">${inner}</hp:p>`;
    }
    textP(text, size, font, pp, color = '#000000', bold = false){ const [r, plain] = this.runs(text, size, font, color, bold); this.plain.push(plain); return this.p(r, pp); }
    cell(paras, col, row, w, h, bf, o = {}){
      const [ml, mr, mt, mb] = o.margin || [510, 510, 141, 141];
      return `<hp:tc name="" header="${o.header ? 1 : 0}" hasMargin="1" protect="0" editable="0" dirty="0" borderFillIDRef="${bf}">`
        + `<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="${o.valign || 'CENTER'}" linkListIDRef="0" `
        + `linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">${paras}</hp:subList>`
        + `<hp:cellAddr colAddr="${col}" rowAddr="${row}"/><hp:cellSpan colSpan="${o.colspan || 1}" rowSpan="${o.rowspan || 1}"/>`
        + `<hp:cellSz width="${w}" height="${h}"/><hp:cellMargin left="${ml}" right="${mr}" top="${mt}" bottom="${mb}"/></hp:tc>`;
    }
    table(rowsXml, nrow, ncol, width, height, bf, align = 'LEFT', repeat = 1){
      this.pid += 1;
      const tbl = `<hp:tbl id="${1000000 + this.pid}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" `
        + `lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="${repeat}" rowCnt="${nrow}" colCnt="${ncol}" cellSpacing="0" `
        + `borderFillIDRef="${bf}" noAdjust="0"><hp:sz width="${width}" widthRelTo="ABSOLUTE" height="${height}" `
        + `heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" `
        + `holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="${align}" vertOffset="0" horzOffset="0"/>`
        + `<hp:outMargin left="0" right="0" top="141" bottom="141"/><hp:inMargin left="510" right="510" top="141" bottom="141"/>`
        + rowsXml.map(r => `<hp:tr>${r}</hp:tr>`).join('') + '</hp:tbl>';
      const pp = this.P({ align: align === 'CENTER' ? 'CENTER' : 'LEFT', ls: 100, prev: 200, nxt: 200 });
      return this.p(`<hp:run charPrIDRef="0">${tbl}<hp:t/></hp:run>`, pp);
    }
    dataTable(rows, widths){
      const ncol = Math.max(...rows.map(r => r.length));
      rows = rows.map(r => r.concat(Array(ncol - r.length).fill('')));
      const bare0 = t => t.replace(/[*_={}]/g, '');
      if (!widths) {
        let lens = [...Array(ncol).keys()].map(c => Math.max(...rows.map(r => [...bare0(r[c])].reduce((a, ch) => a + (ch.codePointAt(0) > 0x2e80 ? 2 : 1), 0))) + 4);
        lens = lens.map(x => Math.min(Math.max(x, 8), 60));
        const sum = lens.reduce((a, b) => a + b, 0); widths = lens.map(x => Math.floor(TEXT_W * x / sum));
      } else { const sum = widths.reduce((a, b) => a + b, 0); widths = widths.map(x => Math.floor(TEXT_W * x / sum)); }
      widths[widths.length - 1] += TEXT_W - widths.reduce((a, b) => a + b, 0);
      const bfH = this.border('SOLID', 'SOLID', 'SOLID', 'SOLID', { fill: FILL_HEAD }), bfC = this.border();
      const pc = this.P({ align: 'CENTER', ls: 130 }), pl = this.P({ align: 'LEFT', ls: 130 }), pr = this.P({ align: 'RIGHT', ls: 130 });
      const out = [], mark = this.plain.length;
      rows.forEach((r, ri) => {
        const cells = [];
        r.forEach((t0, ci) => {
          const txt = t0.trim(), head = ri === 0, bare = bare0(txt);
          const color = bare.startsWith('▲') ? RED : bare.startsWith('▼') ? BLUE : '#000000';
          const num = /^[▲▼△▽+\-]?\s?[\d,.]+\s?(%|%p|명|건|회|개|대|원|천원|백만원|억원|억|㎡|시간|일|점)?$/.test(bare);
          let pp = head || len(bare) <= 14 ? pc : pl;
          if (num && !head) pp = rows.length > 3 && /\d,\d{3}/.test(bare) ? pr : pc;
          const paras = this.textP(txt, 11, F_GOTHIC, pp, color, head);
          cells.push(this.cell(paras, ci, ri, widths[ci], 2100, head ? bfH : bfC, { header: head }));
        });
        out.push(cells.join(''));
      });
      this.plain.splice(mark);
      rows.forEach(r => this.plain.push(r.map(c => bare0(c).trim()).join(' | ')));
      return this.table(out, rows.length, ncol, TEXT_W, 2100 * rows.length, bfC);
    }
    oneCell(paras, bf, o = {}){
      const width = o.width || TEXT_W, height = o.height || 2000;
      return this.table([this.cell(paras, 0, 0, width, height, bf, { valign: o.valign || 'CENTER', margin: o.margin || [700, 700, 400, 400] })], 1, 1, width, height, bf, o.align || 'LEFT', 0);
    }
    pic(img, wmm, alt){
      const item = 'image' + (this.images.length + 1); this.images.push({ item, img });
      const W = Math.round(wmm * MM), H = Math.round(wmm * img.h / img.w * MM), dw = img.w * 75, dh = img.h * 75, oid = 1900000 + (++this.oid);
      const pos = '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>';
      const x = `<hp:pic id="${oid}" zOrder="${oid}" numberingType="PICTURE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" `
        + `lock="0" dropcapstyle="None" href="" groupLevel="0" instid="${oid + 500000}" reverse="0">`
        + `<hp:offset x="0" y="0"/><hp:orgSz width="${W}" height="${H}"/><hp:curSz width="${W}" height="${H}"/>`
        + `<hp:flip horizontal="0" vertical="0"/><hp:rotationInfo angle="0" centerX="${W >> 1}" centerY="${H >> 1}" rotateimage="1"/>`
        + `<hp:renderingInfo><hc:transMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>`
        + `<hc:scaMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/><hc:rotMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>`
        + `</hp:renderingInfo><hc:img binaryItemIDRef="${item}" bright="0" contrast="0" effect="REAL_PIC" alpha="0"/>`
        + `<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="${W}" y="0"/><hc:pt2 x="${W}" y="${H}"/><hc:pt3 x="0" y="${H}"/></hp:imgRect>`
        + `<hp:imgClip left="0" right="${dw}" top="0" bottom="${dh}"/><hp:inMargin left="0" right="0" top="0" bottom="0"/>`
        + `<hp:imgDim dimwidth="${dw}" dimheight="${dh}"/><hp:effects/>`
        + `<hp:sz width="${W}" widthRelTo="ABSOLUTE" height="${H}" heightRelTo="ABSOLUTE" protect="0"/>${pos}`
        + `<hp:outMargin left="0" right="0" top="0" bottom="0"/><hp:shapeComment>${escape(alt || '그림입니다.')}</hp:shapeComment></hp:pic>`;
      return this.p(`<hp:run charPrIDRef="0">${x}<hp:t/></hp:run>`, this.P({ align: 'CENTER', ls: 100, prev: 300, nxt: 100 }));
    }
  }

  const BULLETS = [['○', 15, F_BODY, 500, -2050, 900], ['-', 14, F_BODY, 2500, -900, 300], ['↳', 14, F_BODY, 3000, -1800, 200], ['▪', 13, F_BODY, 3000, -1500, 200],
    ['※', 12, F_GOTHIC, 2600, -1650, 200], ['*', 12, F_GOTHIC, 2600, -900, 200], ['☑', 12, F_GOTHIC, 500, -1500, 100]];

  function build(src, images = {}){
    const d = new Doc();
    const meta = { 부서: '', 날짜: '', 부제: '', 제목: '', 표지: '', 기관: '', 수신: '' };
    const lines = src.replace(/\r\n/g, '\n').split('\n'), body = [];
    for (const ln of lines) { const m = /^@(부서|날짜|부제|제목|표지|기관|수신)\s*(.*)$/.exec(ln.trim()); if (m && !body.length) meta[m[1]] = m[2].trim() || 'Y'; else body.push(ln); }
    if (!meta.제목) throw new Error('원고에 @제목 이 없습니다.');
    const sub = meta.부제 && '- ' + meta.부제.replace(/^[-– ]+|[-– ]+$/g, '').trim() + ' -';
    const headerBox = () => {
      if (!(meta.부서 || meta.날짜)) return '';
      const w = Math.min(Math.max(len(meta.부서) * 1150 + 1600, 16000), TEXT_W), bf = d.border(), pc = d.P({ align: 'CENTER', ls: 130 });
      const rows = [meta.부서, meta.날짜].map((t, i) => [t, i]).filter(([t]) => t).map(([t, i]) => d.cell(d.textP(t, 10, F_GOTHIC, pc, '#000000', i === 0), 0, i, w, 1500, bf));
      return d.table(rows, rows.length, 1, w, 1500 * rows.length, bf, 'LEFT', 0);
    };
    const titleBox = cover => {
      const pc = d.P({ align: 'CENTER', ls: 130 });
      const paras = (sub ? d.textP(sub, cover ? 17 : 16, F_HEAD, pc) : '') + d.textP(meta.제목, cover ? 26 : 23, F_HEAD, pc);
      const bf = cover ? d.border('NONE', 'NONE', 'SOLID', 'SOLID', { color: '#6fa0c8', w: '1.5 mm' }) : d.border('NONE', 'NONE', 'SOLID', 'SOLID', { fill: FILL_TITLE, wt: '0.4 mm', wb: '0.7 mm' });
      return d.oneCell(paras, bf, { height: sub ? 4600 : 3000, margin: [300, 300, 350, 350] });
    };
    let out = [];
    const blank = (size = 10) => d.textP('', size, F_BODY, d.P({ ls: 100 }));
    let pendingBreak = false;
    if (meta.표지) {
      out.push(headerBox()); for (let k = 0; k < 7; k++) out.push(blank(20)); out.push(titleBox(true)); for (let k = 0; k < 5; k++) out.push(blank(20));
      const cd = meta.표지 !== 'Y' ? meta.표지 : meta.날짜.replace(/^(\D*\d{2,4})\.\s*(\d{1,2})\..*$/, '$1. $2.');
      out.push(d.textP(cd, 22, F_BODY, d.P({ align: 'CENTER' }), '#000000', true));
      for (let k = 0; k < 6; k++) out.push(blank(20));
      if (meta.기관) out.push(d.textP(meta.기관, 24, F_HEAD, d.P({ align: 'CENTER' })));
      pendingBreak = true;
    }
    out.push(headerBox());
    if (pendingBreak) { if (out[out.length - 1]) { out[out.length - 1] = out[out.length - 1].replace('pageBreak="0"', 'pageBreak="1"'); pendingBreak = false; } }
    out.push(titleBox(false));
    let sec = 0, i = 0; const n = body.length;
    const ppH1 = d.P({ align: 'LEFT', prev: 1800, nxt: 300, keep: true }), ppH2 = d.P({ align: 'LEFT', left: 600, prev: 1000, nxt: 100, keep: true });
    const ppCap = d.P({ align: 'LEFT', left: 600, prev: 600, nxt: 0, ls: 130, keep: true }), ppUnit = d.P({ align: 'RIGHT', prev: 0, nxt: 0, ls: 120, keep: true });
    const ppPlain = d.P({ left: 500, prev: 300 });
    let brk = pendingBreak;
    const add = xml => { if (brk && xml) { xml = xml.replace('pageBreak="0"', 'pageBreak="1"'); brk = false; } out.push(xml); };
    while (i < n) {
      const s = body[i].trim(); i++;
      if (!s) continue;
      if (/^-{3,}\s*쪽?\s*-*$/.test(s)) { brk = true; continue; }
      let m;
      if ((m = /^#\s+(.*)/.exec(s))) { sec++; const num = sec <= ROMAN.length ? ROMAN[sec - 1] : String(sec); add(d.textP(`${num}. ${m[1]}`, 17, F_HEAD, ppH1)); continue; }
      if ((m = /^##\s+(.*)/.exec(s))) { add(d.textP('□ ' + m[1], 15, F_HEAD, ppH2)); continue; }
      if ((m = /^@붙임\s*(\d*)\s*(.*)/.exec(s))) {
        brk = true;
        const lab = '붙임' + (m[1] ? ' ' + m[1] : ''), w1 = 6800;
        const c1 = d.cell(d.textP(lab, 16, F_HEAD, d.P({ align: 'CENTER', ls: 130 }), '#ffffff'), 0, 0, w1, 2600, d.border('SOLID', 'SOLID', 'SOLID', 'SOLID', { fill: NAVY }));
        const c0 = d.cell(d.textP('', 8, F_BODY, d.P({ ls: 100 })), 1, 0, 500, 2600, d.border('NONE', 'NONE', 'NONE', 'NONE'));
        const c2 = d.cell(d.textP(m[2], 16, F_HEAD, d.P({ align: 'LEFT', ls: 130 })), 2, 0, TEXT_W - w1 - 500, 2600, d.border());
        add(d.table([c1 + c0 + c2], 1, 3, TEXT_W, 2600, d.border('NONE', 'NONE', 'NONE', 'NONE'), 'LEFT', 0));
        continue;
      }
      if ((m = /^\[표\]\s*(.*)/.exec(s))) {
        const k = m[1].indexOf('|'); const cap = k < 0 ? m[1] : m[1].slice(0, k); let unit = k < 0 ? '' : m[1].slice(k + 1);
        let widths = null; const rows = [];
        while (i < n && body[i].trim().startsWith('|')) {
          const r = body[i].trim().replace(/^\|+|\|+$/g, '').split('|'); i++;
          if (r.every(c => /^\s*:?-{2,}:?\s*$/.test(c))) continue;
          rows.push(r);
        }
        const mw = /폭\s*[:=]\s*([\d\s:]+)/.exec(unit);
        if (mw) { widths = mw[1].trim().split(/[:\s]+/).filter(Boolean).map(Number); unit = unit.slice(0, mw.index).trim(); }
        if (cap.trim()) add(d.textP(`〈 ${cap.trim()} 〉`, 13, F_HEAD, ppCap));
        if (unit.trim()) add(d.textP(`(${unit.trim()})`, 10, F_GOTHIC, ppUnit));
        if (rows.length) { if (widths && widths.length !== Math.max(...rows.map(r => r.length))) widths = null; add(d.dataTable(rows, widths)); }
        continue;
      }
      if ((m = /^\[이미지\]\s*(.*)/.exec(s))) {
        const [key, wmm, alt] = m[1].split('|').map(x => x.trim()); const img = images[key];
        if (img) add(d.pic(img, +(wmm || '').replace(/\D/g, '') || 160, alt));
        continue;
      }
      if ((m = /^\[(그림|도표|사진)\]\s*(.*)/.exec(s))) {
        const k = m[2].indexOf('|'), desc = k < 0 ? m[2] : m[2].slice(0, k), h = k < 0 ? '' : m[2].slice(k + 1);
        const hmm = parseInt(h.replace(/\D/g, '') || '55', 10);
        const bf = d.border('DASH', 'DASH', 'DASH', 'DASH', { fill: FILL_FIG, color: GRAY }), pc = d.P({ align: 'CENTER', ls: 140 });
        const paras = d.textP(`〔 ${m[1]} 자리 〕`, 12, F_GOTHIC, pc, GRAY, true) + d.textP(desc.trim(), 11, F_GOTHIC, pc, GRAY);
        add(d.oneCell(paras, bf, { height: pyRound(hmm * MM) }));
        continue;
      }
      if ((m = /^\[박스\]\s*(.*)/.exec(s))) {
        const inner = [];
        if (m[1].trim()) inner.push(d.textP(`< ${m[1].trim()} >`, 12, F_GOTHIC, d.P({ align: 'LEFT', ls: 140 }), NAVY, true));
        while (i < n && body[i].trim() !== '[/박스]') {
          const t = body[i].trim(); i++;
          if (!t) continue;
          const deep = /^[-↳*※]/.test(t);
          inner.push(d.textP(t, deep ? 11 : 12, F_GOTHIC, d.P({ align: 'LEFT', left: deep ? 1700 : 200, indent: deep ? -800 : -1500, ls: 140 })));
        }
        i++;
        add(d.oneCell(inner.join(''), d.border('SOLID', 'SOLID', 'SOLID', 'SOLID', { fill: FILL_BOX, color: GRAY }), { valign: 'TOP', margin: [700, 700, 450, 450] }));
        continue;
      }
      const b = BULLETS.find(([mk]) => s.startsWith(mk + ' '));
      if (b) add(d.textP(s, b[1], b[2], d.P({ left: b[3], indent: b[4], prev: b[5] })));
      else add(d.textP(s, 14, F_BODY, ppPlain));
    }
    out = out.filter(Boolean);
    const note = (tag, place, ln) => `<hp:${tag}><hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar=")" supscript="0"/>`
      + `<hp:noteLine length="${ln}" type="SOLID" width="0.12 mm" color="#000000"/>`
      + `<hp:noteSpacing betweenNotes="283" belowLine="567" aboveLine="850"/>`
      + `<hp:numbering type="CONTINUOUS" newNum="1"/><hp:placement place="${place}" beneathText="0"/></hp:${tag}>`;
    const pbf = t => `<hp:pageBorderFill type="${t}" borderFillIDRef="1" textBorder="PAPER" headerInside="0" footerInside="0" `
      + `fillArea="PAPER"><hp:offset left="1417" right="1417" top="1417" bottom="1417"/></hp:pageBorderFill>`;
    const secPr = `<hp:secPr id="" textDirection="HORIZONTAL" spaceColumns="1134" tabStop="8000" tabStopVal="4000" tabStopUnit="HWPUNIT" `
      + `outlineShapeIDRef="1" memoShapeIDRef="0" textVerticalWidthHead="0" masterPageCnt="0"><hp:grid lineGrid="0" charGrid="0" `
      + `wonggojiFormat="0"/><hp:startNum pageStartsOn="BOTH" page="0" pic="0" tbl="0" equation="0"/>`
      + `<hp:visibility hideFirstHeader="0" hideFirstFooter="0" hideFirstMasterPage="0" border="SHOW_ALL" fill="SHOW_ALL" `
      + `hideFirstPageNum="${meta.표지 ? 1 : 0}" hideFirstEmptyLine="0" showLineNumber="0"/>`
      + `<hp:lineNumberShape restartType="0" countBy="0" distance="0" startNumber="0"/>`
      + `<hp:pagePr landscape="WIDELY" width="${PAGE_W}" height="${PAGE_H}" gutterType="LEFT_ONLY">`
      + `<hp:margin header="${pyRound(10 * MM)}" footer="${pyRound(10 * MM)}" gutter="0" left="${MARGIN_LR}" right="${MARGIN_LR}" `
      + `top="${pyRound(15 * MM)}" bottom="${pyRound(15 * MM)}"/></hp:pagePr>`
      + note('footNotePr', 'EACH_COLUMN', -1) + note('endNotePr', 'END_OF_DOCUMENT', 14692344) + pbf('BOTH') + pbf('EVEN') + pbf('ODD') + '</hp:secPr>';
    const lead = `<hp:run charPrIDRef="0">${secPr}<hp:ctrl><hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="1" sameSz="1" sameGap="0"/></hp:ctrl>`
      + `<hp:ctrl><hp:pageNum pos="BOTTOM_CENTER" formatType="DIGIT" sideChar="-"/></hp:ctrl>`
      + (meta.표지 ? '<hp:ctrl><hp:pageHiding hideHeader="0" hideFooter="0" hideMasterPage="0" hideBorder="0" hideFill="0" hidePageNum="1"/></hp:ctrl>' : '')
      + '</hp:run>';
    out[0] = out[0].replace(/(<hp:p [^>]*>)/, (m0) => m0 + lead);
    return { d, section: XML_HEAD + `<hs:sec ${NS}>` + out.join('') + '</hs:sec>', meta };
  }

  function headerXml(d){
    const ti = '<hh:typeInfo familyType="FCAT_GOTHIC" weight="6" proportion="4" contrast="0" strokeVariation="1" armStyle="1" letterform="1" midline="1" xHeight="1"/>';
    const faces = LANGS.map(l => `<hh:fontface lang="${l.toUpperCase()}" fontCnt="${FONTS.length}">` + FONTS.map((f, i) => `<hh:font id="${i}" face="${f}" type="TTF" isEmbedded="0">${ti}</hh:font>`).join('') + '</hh:fontface>').join('');
    const bfs = [...d.bf.items.values()].map(({ id, key }) => {
      const sides = ['left', 'right', 'top', 'bottom'].map((nm, k) => `<hh:${nm}Border type="${key[k * 3]}" width="${hwpWidth(key[k * 3 + 1])}" color="${key[k * 3 + 2]}"/>`).join('');
      const fill = key[12], fx = fill ? `<hc:fillBrush><hc:winBrush faceColor="${fill}" hatchColor="#999999" alpha="0"/></hc:fillBrush>` : '';
      return `<hh:borderFill id="${id}" threeD="0" shadow="0" centerLine="NONE" breakCellSeparateLine="0">`
        + `<hh:slash type="NONE" Crooked="0" isCounter="0"/><hh:backSlash type="NONE" Crooked="0" isCounter="0"/>${sides}`
        + `<hh:diagonal type="SOLID" width="0.1 mm" color="#000000"/>${fx}</hh:borderFill>`;
    });
    const cps = [...d.cp.items.values()].map(({ id, key: [h, font, bold, under, color, shade] }) =>
      `<hh:charPr id="${id}" height="${h}" textColor="${color}" shadeColor="${shade}" useFontSpace="0" useKerning="0" symMark="NONE" borderFillIDRef="2">`
      + `<hh:fontRef ${allv(font)}/><hh:ratio ${allv(100)}/><hh:spacing ${allv(0)}/><hh:relSz ${allv(100)}/><hh:offset ${allv(0)}/>`
      + (bold ? '<hh:bold/>' : '')
      + `<hh:underline type="${under ? 'BOTTOM' : 'NONE'}" shape="SOLID" color="#000000"/><hh:strikeout shape="NONE" color="#000000"/>`
      + `<hh:outline type="NONE"/><hh:shadow type="NONE" color="#B2B2B2" offsetX="10" offsetY="10"/></hh:charPr>`);
    const pps = [...d.pp.items.values()].map(({ id, key: [align, left, indent, prev, nxt, ls, keep] }) => {
      const mg = mul => [['intent', indent], ['left', left], ['right', 0], ['prev', prev], ['next', nxt]].map(([k, v]) => `<hc:${k} value="${v * mul}" unit="HWPUNIT"/>`).join('');
      return `<hh:paraPr id="${id}" tabPrIDRef="0" condense="0" fontLineHeight="0" snapToGrid="1" suppressLineNumbers="0" checked="0">`
        + `<hh:align horizontal="${align}" vertical="BASELINE"/><hh:heading type="NONE" idRef="0" level="0"/>`
        + `<hh:breakSetting breakLatinWord="KEEP_WORD" breakNonLatinWord="KEEP_WORD" widowOrphan="0" keepWithNext="${keep ? 1 : 0}" keepLines="0" pageBreakBefore="0" lineWrap="BREAK"/>`
        + `<hh:autoSpacing eAsianEng="0" eAsianNum="0"/><hp:switch><hp:case hp:required-namespace="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar">`
        + `<hh:margin>${mg(1)}</hh:margin><hh:lineSpacing type="PERCENT" value="${ls}" unit="HWPUNIT"/></hp:case><hp:default>`
        + `<hh:margin>${mg(2)}</hh:margin><hh:lineSpacing type="PERCENT" value="${ls}" unit="HWPUNIT"/></hp:default></hp:switch>`
        + `<hh:border borderFillIDRef="2" offsetLeft="0" offsetRight="0" offsetTop="0" offsetBottom="0" connect="0" ignoreMargin="0"/></hh:paraPr>`;
    });
    const fmts = [['DIGIT', '^1.'], ['HANGUL_SYLLABLE', '^2.'], ['DIGIT', '^3)'], ['HANGUL_SYLLABLE', '^4)'], ['DIGIT', '(^5)'], ['HANGUL_SYLLABLE', '(^6)'], ['CIRCLED_DIGIT', '^7']];
    const heads = fmts.map(([f, t], i) => `<hh:paraHead start="1" level="${i + 1}" align="LEFT" useInstWidth="1" autoIndent="1" widthAdjust="0" textOffsetType="PERCENT" textOffset="50" numFormat="${f}" charPrIDRef="4294967295" checkable="0">${t}</hh:paraHead>`).join('');
    return XML_HEAD + `<hh:head ${NS} version="1.4" secCnt="1"><hh:beginNum page="1" footnote="1" endnote="1" pic="1" tbl="1" equation="1"/><hh:refList>`
      + `<hh:fontfaces itemCnt="7">${faces}</hh:fontfaces><hh:borderFills itemCnt="${bfs.length}">${bfs.join('')}</hh:borderFills>`
      + `<hh:charProperties itemCnt="${cps.length}">${cps.join('')}</hh:charProperties>`
      + `<hh:tabProperties itemCnt="1"><hh:tabPr id="0" autoTabLeft="0" autoTabRight="0"/></hh:tabProperties>`
      + `<hh:numberings itemCnt="1"><hh:numbering id="1" start="0">${heads}</hh:numbering></hh:numberings>`
      + `<hh:paraProperties itemCnt="${pps.length}">${pps.join('')}</hh:paraProperties>`
      + `<hh:styles itemCnt="1"><hh:style id="0" type="PARA" name="바탕글" engName="Normal" paraPrIDRef="0" charPrIDRef="0" nextStyleIDRef="0" langID="1042" lockForm="0"/></hh:styles>`
      + `</hh:refList><hh:compatibleDocument targetProgram="HWP201X"><hh:layoutCompatibility/></hh:compatibleDocument>`
      + `<hh:docOption><hh:linkinfo path="" pageInherit="0" footnoteInherit="0"/></hh:docOption><hh:trackchageConfig flags="56"/></hh:head>`;
  }

  /* ---- zip(외부 묶음 없이): mimetype 은 압축하지 않고 맨 앞에 ---- */
  const CRCT = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = u => { let c = -1; for (let i = 0; i < u.length; i++) c = CRCT[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0; };
  async function deflate(u8){
    if (typeof CompressionStream === 'undefined') return null;
    try { return new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer()); } catch (e) { return null; }
  }
  async function zip(files){
    const enc = new TextEncoder(), parts = [], cen = []; let off = 0;
    const now = new Date(), dt = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate(), tm = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    for (const f of files) {
      const nb = enc.encode(f.name), raw = typeof f.data === 'string' ? enc.encode(f.data) : f.data, crc = crc32(raw);
      let body = raw, method = 0;
      if (!f.store) { const z = await deflate(raw); if (z && z.length < raw.length) { body = z; method = 8; } }
      const h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, method, true); h.setUint16(10, tm, true); h.setUint16(12, dt, true);
      h.setUint32(14, crc, true); h.setUint32(18, body.length, true); h.setUint32(22, raw.length, true); h.setUint16(26, nb.length, true); h.setUint16(28, 0, true);
      const c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(10, method, true); c.setUint16(12, tm, true); c.setUint16(14, dt, true);
      c.setUint32(16, crc, true); c.setUint32(20, body.length, true); c.setUint32(24, raw.length, true); c.setUint16(28, nb.length, true); c.setUint32(42, off, true);
      parts.push(new Uint8Array(h.buffer), nb, body); cen.push(new Uint8Array(c.buffer), nb);
      off += 30 + nb.length + body.length;
    }
    const cl = cen.reduce((a, b) => a + b.length, 0), e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cl, true); e.setUint32(16, off, true);
    const all = [...parts, ...cen, new Uint8Array(e.buffer)], outU = new Uint8Array(all.reduce((a, b) => a + b.length, 0)); let p = 0;
    for (const a of all) { outU.set(a, p); p += a.length; }
    return outU;
  }

  async function make(src, opt = {}){
    const { d, section, meta } = build(src, opt.images || {});
    const now = new Date().toISOString().replace(/\.\d+Z$/, 'Z');
    const preview = d.plain.filter(t => t.trim()).join('\n');
    const items = d.images.map(({ item, img }) => `<opf:item id="${item}" href="BinData/${item}.${img.ext}" media-type="image/${img.ext === 'jpg' ? 'jpeg' : img.ext}" isEmbeded="1"/>`).join('');
    const files = [
      { name: 'mimetype', data: 'application/hwp+zip', store: true },
      { name: 'version.xml', data: XML_HEAD + '<hv:HCFVersion xmlns:hv="http://www.hancom.co.kr/hwpml/2011/version" tagetApplication="WORDPROCESSOR" major="5" minor="1" micro="0" buildNumber="1" os="1" xmlVersion="1.4" application="Hancom Office Hangul" appVersion="9, 1, 1, 5656 WIN32LEWindows_10"/>', store: true },
      { name: 'Contents/header.xml', data: headerXml(d) },
      { name: 'Contents/section0.xml', data: section },
      { name: 'Preview/PrvText.txt', data: [...preview].slice(0, 2000).join('') },
      { name: 'settings.xml', data: XML_HEAD + '<ha:HWPApplicationSetting xmlns:ha="http://www.hancom.co.kr/hwpml/2011/app" xmlns:config="urn:oasis:names:tc:opendocument:xmlns:config:1.0"><ha:CaretPosition listIDRef="0" paraIDRef="0" pos="0"/></ha:HWPApplicationSetting>' },
      { name: 'META-INF/container.rdf', data: XML_HEAD + '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about=""><ns0:hasPart xmlns:ns0="http://www.hancom.co.kr/hwpml/2016/meta/pkg#" rdf:resource="Contents/header.xml"/></rdf:Description><rdf:Description rdf:about="Contents/header.xml"><rdf:type rdf:resource="http://www.hancom.co.kr/hwpml/2016/meta/pkg#HeaderFile"/></rdf:Description><rdf:Description rdf:about=""><ns0:hasPart xmlns:ns0="http://www.hancom.co.kr/hwpml/2016/meta/pkg#" rdf:resource="Contents/section0.xml"/></rdf:Description><rdf:Description rdf:about="Contents/section0.xml"><rdf:type rdf:resource="http://www.hancom.co.kr/hwpml/2016/meta/pkg#SectionFile"/></rdf:Description><rdf:Description rdf:about=""><rdf:type rdf:resource="http://www.hancom.co.kr/hwpml/2016/meta/pkg#Document"/></rdf:Description></rdf:RDF>' },
      { name: 'Contents/content.hpf', data: XML_HEAD + `<opf:package ${NS} version="" unique-identifier="" id=""><opf:metadata><opf:title>${escape(meta.제목)}</opf:title><opf:language>ko</opf:language><opf:meta name="creator" content="text">TAESTEP</opf:meta><opf:meta name="subject" content="text"/><opf:meta name="description" content="text"/><opf:meta name="lastsaveby" content="text">TAESTEP</opf:meta><opf:meta name="CreatedDate" content="text">${now}</opf:meta><opf:meta name="ModifiedDate" content="text">${now}</opf:meta><opf:meta name="date" content="text"/><opf:meta name="keyword" content="text"/></opf:metadata><opf:manifest><opf:item id="header" href="Contents/header.xml" media-type="application/xml"/><opf:item id="section0" href="Contents/section0.xml" media-type="application/xml"/><opf:item id="settings" href="settings.xml" media-type="application/xml"/>${items}</opf:manifest><opf:spine><opf:itemref idref="header" linear="yes"/><opf:itemref idref="section0" linear="yes"/></opf:spine></opf:package>` },
      { name: 'META-INF/container.xml', data: XML_HEAD + '<ocf:container xmlns:ocf="urn:oasis:names:tc:opendocument:xmlns:container" xmlns:hpf="http://www.hancom.co.kr/schema/2011/hpf"><ocf:rootfiles><ocf:rootfile full-path="Contents/content.hpf" media-type="application/hwpml-package+xml"/><ocf:rootfile full-path="Preview/PrvText.txt" media-type="text/plain"/><ocf:rootfile full-path="META-INF/container.rdf" media-type="application/rdf+xml"/></ocf:rootfiles></ocf:container>' },
      { name: 'META-INF/manifest.xml', data: XML_HEAD + '<odf:manifest xmlns:odf="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"/>' },
      ...d.images.map(({ item, img }) => ({ name: `BinData/${item}.${img.ext}`, data: img.bytes, store: true })),
    ];
    return zip(files);
  }

  const api = { make, build, headerXml, zip };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.HwpxReport = api;
})(typeof self !== 'undefined' ? self : this);
