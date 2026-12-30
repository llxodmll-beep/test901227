import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + process.cwd() + '/card.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const ov = await p.evaluate(() => { const f = document.querySelector('.f').getBoundingClientRect(); const c = [...document.querySelectorAll('.c')].pop().getBoundingClientRect(); return { lastCard: c.bottom, foot: f.top, scroll: document.body.scrollHeight }; });
console.log(JSON.stringify(ov));
await p.screenshot({ path: 'card.png' }); await b.close();
