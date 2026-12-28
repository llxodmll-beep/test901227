"""36쪽 3단계 배치 그림의 번호 표시(8회차, 2026-12-28): 큰 「위험구역」 그림에서 ①이 왼쪽 끝에 걸려 잘리고, 요약 줄에는 ③만 있고 ①·②가 없던 것.
SHOT = r58_exscene.mjs 로 뽑은 폴더(sc-deploy 클릭 1 = 표시 없는 문 앞). 결과: s-dx-door-ib(큰 그림) · s-dx-door-tb · s-dx-near-tb(요약)"""
import os, sys, io, glob, subprocess
from PIL import Image, ImageEnhance
M = 'taestep/media/firstin-s-'; SH = os.environ['SHOT']
def pin(n, h):
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:%d,height:%d}});await p.setContent('<style>*{margin:0;background:transparent}</style>'+require('fs').readFileSync('%spin-n%d.svg','utf8').replace(/<svg /,'<svg style=\"display:block;width:100vw;height:100vh\" '));process.stdout.write(await p.screenshot({omitBackground:true}));await b.close()})()" % (h, h, M, n)
    a = Image.open(io.BytesIO(subprocess.check_output(['node', '-e', js]))).convert('RGBA'); return a.crop(a.getbbox())
def put(a, n, cx, tip, h):      # cx = 핀 가운데, tip = 핀 끝(아래)
    p = pin(n, h * 2); p = p.resize((round(p.width * h / p.height), h), Image.LANCZOS); a.paste(p, (round(cx - p.width / 2), round(tip - h)), p); return a
a = Image.open(glob.glob(SH + '/sc-deploy-1*')[0]).convert('RGB'); k = a.width / 1920; w = 340; h = w / 1.95; x, y = 628 - w / 2, 588 - h / 2
b = ImageEnhance.Color(a.crop([round(v * k) for v in (x, y, x + w, y + h)]).resize((1100, 564), Image.LANCZOS)).enhance(1.08)
put(b, 1, 432, 300, 262).save(M + 'dx-door-ib.webp', quality=86, method=6)
for n, q, cx, tip in ((1, 'door', 150, 178), (2, 'near', 405, 170)): put(Image.open(M + 'dx-%s-ta.webp' % q).convert('RGB'), n, cx, tip, 150).save(M + 'dx-%s-tb.webp' % q, quality=90, method=6)
