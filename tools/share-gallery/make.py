"""교안에 쓰인 그림 · 영상을 직원과 나눌 공유 화면(taestep/share/<key>.html)과 한 번에 받는 ZIP 을 만든다.
쓰는 법: python3 tools/share-gallery/make.py "<교안 이름>" <key> "<화면 제목>"
교안이 잠근 폴더(암호화)이면 만들지 않는다."""
import json, re, sys, os, zipfile, html
deck_id, key, title = sys.argv[1], sys.argv[2], sys.argv[3]
R = os.path.join(os.path.dirname(__file__), '..', '..', 'taestep')
d = json.load(open(os.path.join(R, 'decks', deck_id + '.json'), encoding='utf-8'))
assert not d.get('enc'), '잠근 교안은 공유 화면을 만들지 않음'
names = {x['src']: x.get('name', '') for x in json.load(open(os.path.join(R, 'media', 'index.json'), encoding='utf-8'))['items']}
used = {}
for i, s in enumerate(d['slides'], 1):
    for m in re.findall(r'media/[\w\-.]+\.(?:jpg|jpeg|png|webp|mp4)', json.dumps(s, ensure_ascii=False)):
        used.setdefault(m, []).append(i)
def label(src):
    n = names.get(src, '')
    if not n and src.endswith('-v.mp4'):
        n = (names.get(src[:-6] + '.jpg', '') or src) + ' — 움직이는 판'
    n = re.sub(r'^통제단( 교안)?\s*[·—-]?\s*', '', n).replace(' (임시)', '')
    return n or os.path.basename(src)
def pages(ns):
    ns = sorted(set(ns)); out = []; a = p = ns[0]
    for n in ns[1:] + [None]:
        if n == p + 1 if n else False: p = n; continue
        out.append(f'{a}' if a == p else f'{a}~{p}'); 
        if n: a = p = n
    return ', '.join(out) + '장'
imgs = sorted([s for s in used if not s.endswith('.mp4')], key=lambda s: min(used[s]))
vids = sorted([s for s in used if s.endswith('.mp4')], key=lambda s: min(used[s]))
os.makedirs(os.path.join(R, 'share'), exist_ok=True)
zname = f'{key}-media.zip'
with zipfile.ZipFile(os.path.join(R, 'share', zname), 'w', zipfile.ZIP_STORED) as z:
    for s in imgs + vids:
        z.write(os.path.join(R, s), arcname=('그림/' if s in imgs else '영상/') + os.path.basename(s))
zsize = os.path.getsize(os.path.join(R, 'share', zname)) / 1e6
def card(s, vid):
    nm = html.escape(label(s)); fn = os.path.basename(s); pg = pages(used[s])
    poster = s[:-6] + '.jpg' if s.endswith('-v.mp4') else s.replace('/tongje-v-', '/tongje-').replace('.mp4', '')
    media = (f'<video src="../{s}" muted loop playsinline preload="metadata" onmouseenter="this.play()" onmouseleave="this.pause()" onclick="this.paused?this.play():this.pause()"></video>' if vid
             else f'<a href="../{s}" target="_blank" rel="noopener"><img src="../{s}" loading="lazy" alt="{nm}"></a>')
    return f'<figure>{media}<figcaption><b>{nm}</b><span>{pg} · {fn}</span><a class="dl" href="../{s}" download="{fn}">받기</a></figcaption></figure>'
page = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><meta name="referrer" content="no-referrer">
<link rel="icon" href="../icon-gate.svg" type="image/svg+xml">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="../ts/fonts.css">
<style>
/* 교안 자료 공유 화면 — 교안에 쓰인 그림 · 영상만 보여 준다(교안 글 · 노트 없음). tools/share-gallery/make.py 로 만듦 */
:root{{--bg:#0b1b33;--s1:#12284a;--ink:#f4f6fa;--muted:#a9b6cc;--line:#24406b;--acc:#ff8a3d}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.6 Pretendard,"Noto Sans KR","Malgun Gothic",system-ui,sans-serif}}
header{{padding:28px max(20px,env(safe-area-inset-left)) 22px;border-top:4px solid var(--acc);background:#081426}}
header small{{color:var(--muted);letter-spacing:.06em}}header h1{{margin:6px 0 6px;font-size:28px;font-weight:800}}
header p{{margin:0;color:var(--muted)}}.all{{display:inline-block;margin-top:14px;padding:12px 20px;border-radius:12px;background:var(--acc);color:#0b1b33;font-weight:800;text-decoration:none}}
main{{max-width:1240px;margin:0 auto;padding:10px max(20px,env(safe-area-inset-right)) 60px max(20px,env(safe-area-inset-left))}}
h2{{font-size:21px;margin:30px 0 4px}}h2+p{{margin:0 0 14px;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}}
figure{{margin:0;background:var(--s1);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}}
figure img,figure video{{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#000}}
figcaption{{padding:12px 14px 14px;display:flex;flex-direction:column;gap:4px;flex:1}}figcaption b{{font-weight:700;line-height:1.45}}
figcaption span{{color:var(--muted);font-size:14px;word-break:break-all}}
.dl{{align-self:flex-start;margin-top:auto;padding:7px 14px;border-radius:10px;border:1px solid var(--acc);color:var(--acc);text-decoration:none;font-weight:700;font-size:15px}}
.note{{margin-top:34px;padding:16px 18px;border-radius:12px;background:var(--s1);color:var(--muted);font-size:15px}}
</style></head><body>
<header><small>TAESTEP · 교안 자료 공유</small><h1>{html.escape(title)}</h1>
<p>교안 「{html.escape(d.get("title", deck_id))}」에 쓰인 그림 {len(imgs)}장 · 영상 {len(vids)}개 — 눌러서 크게 보고, [받기]로 내려받습니다.</p>
<a class="all" href="{zname}" download>전체 한 번에 받기 (ZIP · {zsize:.0f}MB)</a></header>
<main>
<h2>그림 {len(imgs)}장</h2><p>장면 그림(표지 · 장 구분 · 질문)과 내용 장 배경입니다. 그림을 누르면 원본 크기로 열립니다.</p>
<div class="grid">{"".join(card(s, False) for s in imgs)}</div>
<h2>영상 {len(vids)}개</h2><p>장 배경에 쓰인 짧은 반복 영상입니다(소리 없음). 마우스를 올리거나 누르면 재생됩니다.</p>
<div class="grid">{"".join(card(s, True) for s in vids)}</div>
<div class="note">이 그림 · 영상은 교안을 위해 만든 설명용 장면(생성 그림 · 영상)이며, 실제 현장 · 인물 사진이 아닙니다. 다른 교육 자료에 쓸 때는 그렇게 밝혀 주세요.</div>
</main></body></html>'''
open(os.path.join(R, 'share', key + '.html'), 'w', encoding='utf-8').write(page)
print(len(imgs), len(vids), f'{zsize:.1f}MB')
