---
name: taestep
description: TAESTEP(김태의 전용 교안 앱)으로 교안(슬라이드)을 만들거나 고친다. 사용자가 "TAESTEP 으로 ○○ 교안 만들어 줘", "새 교안/교육안/슬라이드 만들어 줘", "시네마틱 표지", "드론 표지처럼", "TAESTEP 교안 고쳐 줘", "TAESTEP 에 기능 넣어 줘"라고 할 때 사용. 기존 DPV 교안(decks/*.json · gyoan.html)을 고치는 일에는 쓰지 않는다.
---

# TAESTEP — 교안 만들기

앱: `taestep/` (첫 화면 `index.html` · 편집 `studio.html` · 발표 `play.html`). 배포 주소 `https://llxodmll-beep.github.io/test901227/taestep/`.
DPV(`app/` · `decks/`)와는 따로 만든 앱이다. 코드를 서로 섞지 않는다.

## 1. 교안 파일
- `taestep/decks/<이름>.json` + `taestep/decks/index.json` 의 `items` 에 { id(=파일 이름), title, subtitle, audience, minutes, slides(장 수), theme, modified } 를 넣는다.
- 그림은 `taestep/media/` 에 두고 `taestep/media/index.json` 의 `items` 에 { src, name } 을 더한다(편집 화면의 그림 고르기에 나옴).
- 웹 편집기에서도 저장된다(`TAESTEP 교안 저장: …` 커밋). 고치기 전에 반드시 최신 `main` 에서 시작한다.

```json
{ "app": "taestep", "v": 1, "id": "파일 이름", "title": "", "audience": "", "minutes": 60,
  "theme": "paper(기본 · 밝음) | midnight | ember", "transition": "fade | slide | zoom | none", "accent": "#색(선택)",
  "org": "표지 왼쪽 위 기관 이름", "footer": "아래 줄 문구(선택)",
  "bg": { "src": "media/….jpg", "motion": "zoom-in", "dim": 0.86 },
  "slides": [ { "id": "", "layout": "", "kicker": "", "title": "", "subtitle": "", "body": "", "items": [], "image": {}, "bg": {}, "source": "", "notes": "", "time": "", "build": true } ] }
```
- 글 안의 `*강조*` 는 강조색, `**굵게**`, `==형광==`, 줄바꿈(`\n`)은 그대로 줄바꿈. HTML 은 쓰지 않는다.
- `deck.bg` = 그림을 고르지 않은 장 전체에 어둡게 깔리는 기본 배경. 장의 `bg.off: true` 면 그 장에는 깔지 않는다.
- 장의 `bg`: { src, motion(zoom-in · zoom-out · pan-left · pan-right · rise · none), tone(left · right · bottom · full · none), dim(0~0.95), pos }. src 가 `.mp4/.webm` 이면 영상 배경.

## 2. 장 유형 (layout) — `taestep/ts/engine.js` 의 `LAYOUTS` 가 기준
| layout | 쓰임 | 칸 |
|---|---|---|
| cover | 표지 | kicker, title, subtitle, meta(한 줄에 하나 · `라벨: 값`) |
| section | 장 구분 | k(번호), kicker, title, subtitle, deco(false = 오른쪽 아래 계단 상자 장식 끄기 — 오른쪽에 그림을 둘 때) |
| statement | 한 문장(질문 · 핵심 메시지) | kicker, title, subtitle |
| bullets | 항목 최대 5 | items[{t,d}] |
| stat | 숫자 최대 4 (0에서 올라감) | items[{k,v,u,t,d}] — v 는 숫자만 |
| cards | 카드 최대 4 | items[{k,t,d}] |
| split | 글 + 그림 | body, items[{t,d}], image{src,caption(그림 아래에 보이는 글),alt(그림 설명 글)}, side(left·right) |
| steps | 단계(계단) 최대 5 | items[{t,d}] |
| compare | 비교 2개 | items[{k,t,d}] — d 는 한 줄에 하나 |
| agenda | 진행 순서 최대 6 | items[{k(시간·번호),t,d}] |
| table | 표 | body — 첫 줄 머리글, 칸은 `|` |
| quote | 인용 | title, subtitle(출처) |
| photo | 사진 전면 | kicker, title, subtitle |
| closing | 마무리 | kicker, title, subtitle, items[{t}] 최대 4, meta |
- bullets · stat · cards · steps 는 클릭마다 하나씩 나온다(`build: false` 면 한 번에).
- 내용이 넘치면 엔진이 본문을 줄인다. 줄어들지 않게 한 장에는 한 가지 메시지만, 항목 설명은 한두 줄로.

## 2-1. 자유 요소 (els) — 어느 장에나 얹는 글상자 · 그림 · 도형 · 선 · 아이콘 · 표 · 차트
- 장의 `els: [ … ]` 에 넣는다. 좌표는 1920×1080 기준 { id, type, x, y, w, h, rot?, lock?, hide?, g?(묶음) }. `layout: "free"` 는 요소만 있는 빈 장.
- 색은 테마 이름표(`title · fg · muted · accent · ink · bg2 · card · line`)를 쓴다(테마를 바꾸면 함께 바뀜). 꼭 필요할 때만 `#색`.
- text: { html, fs, color, align, lh, weight, valign, font(body·mono·serif — serif 는 교안 `fonts` 에 'Noto Serif KR' 을 넣어야 굵은 명조로 보임 · 또는 Google Fonts 글꼴 이름 그대로(예: `"Black Han Sans"` — 2026-12-25, 엔진이 저절로 불러옴 · 굵기가 하나뿐인 글꼴은 `weight: 400` · 편집 화면 「글꼴」 목록 = `TS.FONTS` 23종 · 조합은 교안 「레퍼런스 011 · 한글 글꼴 짝짓기」의 번호 01~24 · 인터넷이 없으면 기본 글꼴로 보임 · PPT 내보내기에는 안 따라감)), wrap?(balance = 줄 길이 고르게 · word = 낱말 단위만 · char = 글자 단위, 없으면 기본 낱말 단위 — 2026-12-25), tnum?(true = 고정폭 숫자) — wrap · tnum 은 shape 안의 글에도 같게, metal?(gold·silver — 금속 질감 글자, 발표 화면에서 빛이 천천히 흐름), fill?, pad?, radius? } — html 은 b · i · u · mark · span(style) · br · ul/ol/li 만.
- 배경 `bg.alt`(배경 설명 글) · 살아 있는 장치 widget 의 `alt`(도식 설명 글) — 2026-12-27. 그림의 alt 와 같은 뜻(화면에는 안 보이고 소리로 읽어 줄 때 나옴). 배경은 그 장이 직접 고른 그림 · 영상에만 붙고, 교안 기본 배경 · 흐린 바탕은 비운다. PPTX 에는 나가지 않는다.
- image: { src, alt(그림 설명 글 — 2026-12-27. 화면에는 안 보이고 소리로 읽어 줄 때 나옴. 뜻이 있는 그림은 알려 주는 내용을 한 문장으로, 꾸밈 그림은 비움. PPTX 의 그림 설명으로도 나감), zoom(1~), px, py(보여 줄 곳 0~100), mask(none·round·circle·hexagon·arch·diamond), radius, br, ct, sat, gray, stroke, sw, shadow, shine?(true — 발표 화면에서 사진 위를 11초마다 빛줄기가 지나감) }
- shape: { shape(rect·round·ellipse·card·triangle·diamond·hexagon·pentagon·star·arrow·chevron·speech·block·penO·penX·penV·penArrow — block 은 입체 블록: 앞면 + 밝은 윗면 + 어두운 옆면, `depth` = 두께 px, 막대 · 계단 · 받침에), fill, stroke, sw, radius, dash, op, html(도형 안 글), fs, color }
- line: { stroke, sw, arrow(none·end·both), dash, flip, rev } · icon: { name(`ts/icons.js` 의 이름), color, sw }
- table: { rows[[칸]], head, stripe, plain, fs } · chart: { kind(bar·hbar·line·pie·donut), data[[항목, 값]], unit, values, pct, fs, color, hi(강조할 항목 번호 — 1부터, 여러 개는 "2, 5"), hiColor(강조 색 · 기본 강조색) } — hi 를 주고 color 를 안 정하면 나머지는 회색
- embed(영상 · 웹): { url(mp4 · YouTube · Vimeo · 웹 주소 · `../bigvideo/…` 큰 영상), poster, start, end, autoplay, muted, loop, radius } — 발표 화면에서 누르면 재생, `autoplay` 면 장이 열릴 때.
- dpv(다른 앱에서 옮겨 온 요소): { kind, html(꾸밈이 글에 박힌 모습 그대로), bw, bh(원래 크기), pg?(쪽 번호 `⟦n⟧ · ⟦N⟧`) } — 크기를 바꾸면 통째로 늘고 준다. 글은 `[data-edit]` 안을 고친다. 새로 만드는 장에는 쓰지 않는다.
- widget(살아 있는 장치 · 장면): { kind } — `engine.js` 의 `WG`. `countdown` = 초시계(sec 초부터 0까지 · 둘레 띠가 줄고 마지막 3초 붉게 · unit · snd 소리 · 230×230 정도). 요소가 나타나는 클릭(step)에 시작하므로 「생각해 보기」 장은 step 1 · exit 2 로 두고 2에 정답을 낸다. 편집 화면 도구 막대의 [초시계] 로도 넣는다. 숫자 세어 올라가기는 글 안의 `<span data-count="880">880</span>`(숫자 장은 자동), 다음 클릭에 사라짐은 요소의 exit, 반투명 카드는 도형 card. `mciflow` = 다수사상자 흐름 시뮬레이션(캔버스 · 장 전체 크기로 맨 아래에 깔고, 클릭 1~4 = 새는 곳, 5 = 바로잡음. 숫자는 교안의 가상 예시 그대로). `mciplace` = 임시의료소 배치(클릭 1 집결지 · 2 의료소 세 반 · 3 구급차 · 대기구역 · 영안소와 두 동선), `mcifirst5` = 첫 5분 지휘 화면(클릭 1~5 = C · R · A · P · T). `tjladder` = 지휘권(지휘관이 한 명씩 도착, 3번은 「지휘권 선언」 뒤에 표식이 넘어감 · 6 = 생략 · 우회), `scbalanes` = 공기호흡기 실습 6레인(착용 → 확인 → 다음 조 교대 · 코치), `tjlines` = 통제선(처음엔 선이 없고, 클릭 1 제2통제선 · 2 제1통제선 · 3 두 선 사이 시설 · 4 출입증). 새 장면은 `WG.<이름> = WGS.kind((K, t, step, since) => { … }, 마지막 클릭 수)` 로 더한다(K = 그리기 도구 glow · flow · box · dot · amb · fire · text, since(k) = k번째 클릭 뒤 흐른 초)(발표 화면에서만 움직이고, 그 장이 열려 있을 때만 그린다).
- 손글씨 표시(2026-12-31): shape `penO`(동그라미) · `penX`(가위표) · `penV`(체크) · `penArrow`(화살표, 방향은 rot) — 색 stroke · 굵기 sw, 나타날 때 한 획씩 그어진다. 등장은 `none`/`fade`, 한 장에 한두 곳.
- 사진 비교 밀기(2026-12-31): widget `kind: "compare"` — a(왼쪽 · 전) · b(오른쪽 · 후) · la · lb · pos · posAt({ 클릭: 자리 }) · focus. 구도가 같은 두 그림에만 쓴다.
- 전체 지도에서 그 단계로 들어가기(2027-01-02): widget `kind: "dive"` — 장의 맨 위에 전체 크기로 얹는다. src(지도 그림) · img(들어갈 그림) · r:[x,y,w,h](지도 속 자리) · done · rest = 마친 · 남은 단계 네모들. 장의 다른 요소는 `delay` 를 1.5초 늦추고 장 넘김은 fade. 예: 지휘대장 17쪽(생성기 `dive()`).
- 누르면 펼쳐지는 칸(2027-01-02): widget `kind: "pickcard"` — 이미 그린 칸 위에 얹는다(x0 · y0 · 1920×1080, 나오는 클릭 `step`). cells = { b:[x,y,w,h], no, t, tag, hot, L:[글…], p:[x,y,w](목록 자리), up(1 = y 가 아래끝) } · head. 누른 칸만 밝게 남고 목록이 펼쳐지며 장은 넘어가지 않는다. 휴대폰 세로에서는 접었다 펴는 목록. 예: 지휘대장 13쪽.
- 누르면 그 자리만 밝게(2027-01-02): widget `kind: "spot"` — 큰 현장 그림 + 옆 설명 판에 얹는다(x0 · y0 · 1920×1080, `step`). cells = { b:[x,y,w,h](판의 줄), t(이름), s:[[x,y,w,h]…](밝게 남길 자리) } · keep:[x,y,w,h](늘 밝게 둘 판). 같은 줄 · 바깥 · Esc · 다음 단계에서 되돌아온다. 이름표보다 뒤(els 의 끝)에 둔다.
- 빈칸 채우기(2027-01-01): widget `kind: "fill"` — q(글. 줄바꿈 = 한 줄, 정답은 `[25.5]` · 여러 정답은 `[심장충격기|AED]`) · fs(기본 48) · align(left · center) · ans(이 클릭에 정답이 모두 나옴, 0 = 없음) · snd · noui(아래 단추 숨기기 — 표의 칸처럼 작게 놓을 때) · lab(휴대전화 세로의 읽는 글에서 앞에 붙는 이름 — 칸만 따로 놓으면 꼭 적는다). 표 모양 예: 레퍼런스 076 4장. 편집 화면 [넣기 → 빈칸 채우기]. 발표 중 칸에 써 넣고 Enter → 맞음 ✓ · 틀림 ✕. 띄어쓰기 · 쉼표 · 대소문자는 안 따지고 숫자는 값으로 견준다(바로 뒤에 적힌 단위까지 써도 맞음, 다른 단위는 틀림). 쓰는 동안 단축키는 막히고 PageDown · PageUp(리모컨)만 장을 넘긴다. 쓴 글은 저장하지 않는다. 휴대전화 세로는 읽는 글에 같은 칸, PPTX 는 괄호 빈칸. 글 안에 대괄호 글자를 그대로 쓸 수는 없다.
- 요소 공통: `alpha`(0~1 투명도), `link`(`slide:<장 id>` · next · prev · first · last · `url:<주소>` — 발표 화면에서 누르면 이동). image 는 `fit`(cover · contain · fill) · `flip` · `flipV` · `sepia` · `blur` 도 받는다.
- 장의 `bare: true` = 아래 띠 · 쪽 번호 · 진행 막대를 그리지 않는 빈 장(옮겨 온 장). `bg.fill`(바탕색 · 그라데이션) · `bg.shade`("r,g,b") · `bg.fit`("contain"). 교안의 `fonts`(Google Fonts 이름 목록)는 엔진이 불러온다.
- 긴 사이렌: 요소에 `sfx: 'siren'` + `sfxDur`(초, 12까지) + `sfxDir`('out' = 멀어짐, 없으면 다가옴)를 주면 차가 움직이는 동안 계속 운다. 장을 넘기면 멈춘다(2026-12-25).
- 모션(요소마다): { step(0 = 장이 열릴 때, 1~ = 그 클릭에 등장), anim(rise · fade · drop · left · right · zoom · pop · wipe · blur · flip · chars · type · scramble · mask · path(+ path · pathTrail · pathRot) · turn · pin · none), dur(초), delay(초), ease(가속 곡선 linear · in · out · inout · back — 없으면 효과 기본, 글자마다 · 타자기 · 해독에는 안 먹음), exitEase(사라질 때의 가속 곡선 — 같은 값), emphEase(강조할 때의 가속 곡선 — 같은 값). 장 넘김의 가속 곡선은 장의 trEase(없으면 교안의 transitionEase, linear · in · out · inout), 장 유형 항목의 가속 곡선은 장의 itemEase(다섯 값), chSpd(타자기 · 글자마다 · 돌아서 서기 · 해독의 글자 빠르기 slow2 · slow · fast · fast2 — 없으면 기본), emph(pulse · shake · glow · blink), emphAt(강조할 클릭 · 없으면 등장 직후), exit(사라질 클릭), exitAnim(fade · fall · zoom · none), sfx(효과음 siren · radio · ding · buzz · whoosh · tick · drum, sfxAt "emph", sfxVol) } — 값의 뜻은 `docs/TAESTEP-모션-레퍼런스.md`. 클릭 번호는 1부터 빈 번호 없이.
- 3D 등장(2026-12-25): anim `swing`(문처럼 돌아 들어옴) · `swingr`(오른쪽 모서리를 축으로) · `fold`(위에서 접혀 내려옴) · `flap`(글자가 한 자씩 돌아서 섬 — 제목용, 글 안에 태그가 없을 때). 요소의 `ao: [x, y]`(장 좌표) = 회전축 — 한 카드를 이루는 요소(판 · 띠 · 제목 · 본문)에 같은 `ao` 와 같은 `step` · `dur` 을 주면 한 장의 판처럼 함께 돈다.
- 3D 현장을 배경으로 두는 해설 장: 위젯 `firstin3d` 에 `view: "talk"`(+ `tcx` · `tcy` = 현장이 자리 잡을 화면 좌표, `gl` = 바닥에 눕는 글자) — 앞 장면의 끝 상태에서 카메라가 물러나며 돌아 왼쪽에 자리 잡고, 클릭 1~3 마다 조금씩 돌며 당기고 4 에 다시 물러난다. 오른쪽은 가림막이 덮어 카드 자리가 된다(`tools/firstin-deck/gen.py` 의 `explain_slide`).
- 숫자 카운트: 글 안의 숫자를 `<span data-count="46">46</span>` 로 감싸면 그 요소가 나타날 때 0 → 46 으로 빠르게 센다(쉼표 · 소수 그대로). 업무보고의 핵심 숫자(인원 · 조문 · 시간 · 면적)에 쓴다. 연도 · 날짜 · 문서번호에는 쓰지 않는다.
- 교안 `stagger`(ms): 장이 열릴 때 요소 순서마다 저절로 늦추는 시간(기본 95). 요소가 많은 장(표를 요소로 그린 장 등)은 끝 요소가 몇 초 늦게 나오므로, 생성기로 만드는 교안은 `stagger: 0` 으로 두고 요소의 `delay` 를 직접 짧게(최대 1.5초 안팎) 잇는다.
- 장 넘김: 교안 `transition` 이 기본, 장의 `tr` 이 그 장으로 넘어올 때의 효과(fade · slide · up · cover · wipe · zoom · blur · morph · none). morph 는 앞 장과 id 가 같은 요소를 이어 움직인다(장을 복제해서 만들면 id 가 같다).
- 배경 움직임: 장의 `bg.motion`(zoom-in · zoom-out · pan-left · pan-right · rise · fall · none) + `bg.speed`(1 = 기본, 2 = 두 배 빠르게) + `bg.amt`(움직임 크기).
- 그림 위 살아 있는 효과: 장의 `bg.fx: [ { t, x, y, r, c, d, s, a, n } ]` — t = beacon(경광등 깜빡임) · glow(불빛 일렁임) · smoke(연기) · embers(불티 · 먼지, n = 개수) · rain(비) · sweep(빛줄기 한 번). x · y · r 은 장 기준 %(그림과 함께 움직임), c = red · blue · amber · fire · white, d = 늦춤(초), s = 빠르기, a = 세기(0~1). 발표 화면에서만 움직인다. 그림 속 실제 불빛 · 연기 자리에 맞춰 놓고, 한 장에 12개 안팎까지만. 밝은 장용: aura(은은한 색 번짐) · ring(퍼지는 가는 고리) · dots(점 격자, x · y · r) · flow(천천히 흐르는 등고선 띠, y = 띠 윗변 %, r = 띠 높이 %) · orbit(천천히 도는 계측 고리) · dust(떠다니는 미세 입자, n) · shine(가끔 지나가는 옅은 빛 띠), 색 navy · orange · sky. 표지급: layer(그림에서 오려 낸 투명 PNG 층 — `src: media/….png`, x · y = 가운데 %, r = 너비 %, ar = 가로세로비, ax · ay · az = 날아 들어올 출발 자리 · 크기, 안의 `fx` 는 층 기준 % — 날아 들어와 제자리 비행) · beam(흔들리는 탐색등, h = 길이 %) · glint(물결 반짝임 · 도시 불빛, k = line · dot, n, h) · scan(위→아래 조준선, h) — 오린 층 아래 배경은 그 물체를 지운 판을 따로 만든다(예: dronecenter-cover-d.jpg + dronecenter-drone-d.png) — 밝은 장은 옅게 씻은 배경 그림(`tone: "none"`, `dim: 0`)에 얹는다.
- **효과 코드(A1 · E3 · T8 · F1 · N1 · C2 …)**: 사용자가 코드로 지시하면 `docs/TAESTEP-모션-레퍼런스.md` 의 표대로 넣는다(지시어로 말해도 같다 — 「글자 해독」 = S8). 견본 교안 「슬라이드 모션 · 효과 레퍼런스 — 등장 · 글자 · 숫자 · 그래프 · 배경 · 장 넘김」(76장, 생성기 `tools/motion-dict/gen.py`, 2026-12-14 두 레퍼런스를 합침). 효과를 새로 만들면 표 · 생성기 · 교안에 코드를 붙인다(번호는 바꾸지 않고 뒤에).
- `titleScale`(0.5~1): 긴 제목의 글자 크기 배율. 디자인 점검이 3줄 안에 들어가게 정해 준다.
- `itemAnim`: 장 유형 항목(클릭마다 나오는 카드 · 항목)의 등장 효과(요소의 anim 과 같은 이름).
- 장에 붙는 표시: `hidden`(발표 · 인쇄에서 건너뜀), `section`(이 장에서 시작하는 구역 이름), `memo`(작성자만 보는 메모 — 발표 화면 · 유인물에 안 나옴).
- 장 유형으로 만든 장을 요소로 풀 때는 `TS.explode(deck, slide, i, total)` (편집 화면의 [요소로 풀기], PPTX 내보내기가 같이 씀).
- 배경 · 글+그림 장의 그림도 `zoom · px · py` 로 자른다.

## 3. 품질 규칙 (어떤 주제든 같은 수준이 나오게)
- **시네마틱 표지** — 새 교안과 표지 재디자인은 [제작 매뉴얼](cinematic-cover.md)을 먼저 읽고 기본 적용한다. 첫 장에 주제별 무음 영상과 정지 표지를 함께 넣고 제목과 로고는 따로 편집할 수 있게 한다. 이 표지에는 아래 일반 모션 기준의 장식 효과를 겹치지 않는다. 정지 표지 요청과 기존 표지 유지 요청을 우선한다.
- 흐름: 표지 → 첫 질문(statement) → 순서(agenda) → [장 구분(section) → 내용 3~6장] 반복 → 핵심 정리(closing) → 마무리. 같은 유형을 세 장 넘게 잇지 않는다.
- 기본 테마는 밝은 `paper` 다(사용자 결정, 2026-11). 글자 쪽은 흰 면으로 덮이고 반대쪽에서 사진이 드러나므로, 사진의 주제는 오른쪽(또는 글 반대쪽)에 오게 고른다.
- 표지 · 장 구분 · 한 문장 · 사진 장에는 장마다 다른 전면 배경을 넣는다. 내용 장은 `deck.bg` 기본 배경으로 통일한다.
- 배경 그림: `gpt-image` 스킬로 만든다(가로 1536x1024, `--jpg`, 글자 · 로고 없이, 글자 놓을 어두운 여백을 두라고 적는다). 크레딧이 없으면(429) 사용자에게 알리고 기존 그림 · 사용자 사진을 쓴다. 가로 1400 미만 그림은 전면 배경으로 쓰지 않는다.
- 정확해야 하는 도식(응급처치 손 위치 등)은 생성 그림으로 그리지 않는다.
- 숫자 · 법령 · 통계는 출처를 확인해 `source` 에 적고, 확인 못 한 것은 넣지 않거나 `확인 필요` 로 적는다. 없는 수치를 만들지 않는다.
- `notes` 에는 [시간], 말할 내용, 클릭 순서, [출처] 를 적는다.
- 기기별 시인성(CLAUDE.md 「기기별 시인성 점검」): 1920×1080 · 1366×768 · 휴대폰 가로 844×390 · 세로 390×844 로 띄워 본다. 글자 크기는 24 이상, 전면 그림 장의 글자는 그림의 어두운 면 안에만.
- 만든 뒤에는 화면을 실제로 띄워 장마다 확인한다: `python3 -m http.server` 로 저장소를 열고 `taestep/play.html?deck=<이름>` 을 Playwright 로 캡처(글자 넘침 · 그림 위 글자 가독성 · 오탈자).

- **도식 장(절차 · 조직 · 비교 · 원인 · 일정 · 배치)**: 카드 3칸으로 그리기 전에 `diagram.md`(이 폴더)를 읽고 내용에 맞는 도식을 고른다 — 덜어내기, 한 장에 강조 1~2곳, 가는 선 · 평평한 면. 살아 있는 장면(widget)은 교안마다 3~5장만.

## 3-1. 업무보고 교안 (보고서 PDF · 한 장 보고 → 발표 화면) — 2026-12-05 사용자 결정
사용자가 업무보고 · 결재 문서(PDF 등)를 주고 "교안/슬라이드로 만들어 줘"라고 하면 다시 묻지 않고 이 기준으로 만든다.
견본: `taestep/decks/드론 전문교육기관 지정 및 드론교육팀 신설(안) 보고.json`(생성기 패턴: 장마다 `layout: "free"` · `bare: true` + 요소).
- **먼저 물을 것(한 번에, 모르면만)**: 보고 대상 · 시간(기본 = 학교장 대면 7~10분), 원문에 없는 숫자를 넣을지(기본 = 넣지 않고 원문 표현 그대로, 노트에 `확인 필요`).
- **구성(본문 9~11장 + 부록)**: 표지(어두운 사진) → 결론부터(건의 · 요청 결정을 첫 내용 장에) → 배경(지시 · 근거) → 현황 · 필요성 → 핵심 안(조직도 · 구조도는 도형으로 직접 그림) → 비교(현재 ↔ 바뀐 뒤) → 추진절차(단계 길) → 요건 · 근거(법령은 `taestep/drone/criteria.json` 등 확인한 원문) → 기대효과 → 건의(어두운 장, 향후계획 한 줄) → 부록(목차 링크 · 근거 표 · 예상 질의 4개 · 원문 그림).
- **모양**: 내용 장은 밝은 바탕(`media/drone2nd-white-bg.jpg` 또는 주제별 옅은 배경) + 위 띠(주황 짧은 선 · 작은 머리말 · 제목 60) + 아래 띠(꼬리말 · `n / 전체` · 진행 막대). 표지 · 지시 · 건의는 어두운 장(전면 사진은 글 반대쪽에 주제, 또는 어두운 그라데이션 + 오른쪽 사진 카드). 강조색은 주황 한 가지 + 의미가 있을 때만 두 번째 색(예: 출동 = 파랑, 교육 = 주황).
- **글**: 제목은 판단이 담긴 한 문장("근거는 있고, 인천만 비어 있습니다"), 숫자 · 결론은 크게(64~150), 설명은 24~30. 원문 용어 · 수치 · 연도를 그대로 쓰고, 보고자 판단 · 연결(안)은 노트에 `[판단]` · `[검토안]` 으로 밝힌다.
- **클릭**: 장마다 1~4번, 한 클릭 = 한 메시지(칸 · 단계 · 건의 하나씩). 마지막 클릭에 그 장의 결론 띠.
- **노트**: `[시간] … · 클릭 n번` → 입으로 읽는 멘트(줄 맨 앞에 `▶ [클릭 1]` · `(클릭 1)` · `▶ [클릭 2~4]` — 발표자 화면의 노트가 그 대목으로 자동으로 내려감. `클릭 3번`은 횟수로 봄) → `[출처]` · `[확인 필요]` · `[그림]`.
- **공개 주의**: 저장소가 공개이므로 보고자 성명 · 내선번호 · 개인정보는 화면 · 원문 그림에서 뺀다.
- **점검**: 1920 · 1366 · 844×390 · 390×844 에서 모든 클릭을 띄워 넘침 · 겹침 · 24 미만 글자를 확인하고, 배포 주소에서 다시 캡처한 뒤 보고한다.

- **살아 있는 요소(2026-12-06)**: 그림 요소 `kb`(zoom-in · zoom-out · pan-left · pan-right · rise · fall, `kbSpeed` · `kbAmt`)로 계속 천천히 움직이고, 그림 요소 `fx`(장 배경 fx 와 같은 목록, 그림 기준 %)로 불빛 · 연기 · 조준선을 얹는다. 문서 · 표 그림은 kb 를 쓰지 않는다(가장자리가 잘림). 아무 요소나 `idle`: tilt(천천히 입체로 기울어짐) · shine(빛 띠가 주기적으로 지나감) · ripple(테두리 물결) · glow(빛 숨쉬기) · travel(가는 선 · 화살 위로 빛 점이 흐름, `idleRev` 면 반대 방향) — `idleC`(r,g,b) · `idleA`(세기) · `idleP`(주기 초) · `idleAt`(시작 초) · `idleR`(모서리). 그림 요소 `vsrc`(무음 mp4, 기본 반복 · `loop: false` 면 한 번 재생, `src` 는 포스터 · 썸네일)와 장 배경 `src`=mp4 + `poster` + `vkb: true`(그림 배경처럼 kb 움직임 · fx 를 영상과 함께 얹음. vkb 가 없으면 기존 영상 배경 방식)로 움직이는 영상도 쓴다 — 발표 화면에서 그 장이 열릴 때만 재생.
- **걷는 인물(2026-12-25)**: (`walkAmp` 0.5~2.5 = 다리 드는 크기 · 몸 흔들림 배율, 기본 1 — 계단을 오를 때 1.8 안팎) 그림 요소 `walk: true`(+ `walkHip` 골반 높이 % 기본 53 · `walkC` 다리 가르는 가로 % 기본 50 · `walkT` 한 걸음 초 기본 .5) — 한 장짜리 정면 인물을 윗몸 · 두 다리로 나눠, `anim: "path"` 로 움직이는 동안만 다리를 번갈아 든다(`walk: "always"` 는 제자리걸음). 오려 둔 미니어처 인물 8종 = `media/iso/fig-{cmdr,crew,rescue,ems,mobile,active,duty,dress}.png`(소방 레퍼런스 `obj-p-*` 에서 받침을 지운 것). 다리 관절까지 굽는 진짜 걸음은 아니다 — 옆모습 · 뒷모습 그림에는 어색하다.
  - `vanish: true`(2026-12-26, `walk` + `anim: 'path'` 에만) = 다 걸어온 순간 그 조각이 사라진다. 같은 자리에 선 자세 · 작업 자세 조각을 `delay` 로 겹쳐 띄우면 「걸어와서 → 그 자세로」가 된다(「실기평가표 해설」 33 · 35 · 41장).
- **모션 기준(2026-12-05 사용자 지시 — 고급 모션)**: 밝은 장 = 옅은 배경 그림 + `aura`(주황 · 하늘) 2개 + `dots` + `flow`(아래 띠, 제목 뒤 금지) + `orbit` + `dust` + `shine` 을 장마다 자리를 바꿔 얹고(글 뒤에서 아주 옅게), 장 넘김은 `tr: "morph"`(머리 줄 · 바닥 줄 · 진행 막대 id 를 장끼리 같게 → 진행 막대가 늘어나며 이어짐, 제목 id 는 장마다 다르게). 어두운 장 = `embers`(약하게) + `sweep`. 핵심 숫자는 카운트. 근거 표는 법 · 규칙 · 고시 · 공단 안내를 색 꼬리표로 구분하고 조문을 「제307조 제2항 제1호 가목」처럼 풀어 쓴다.
## 4. 앱을 고칠 때
- 슬라이드 디자인 = `ts/engine.css`, 그리기 = `ts/engine.js`, 저장 = `ts/store.js`, 화면 = `ts/home.js · studio.js · play.js`, 앱 화면 꾸밈 = `ts/app.css`.
- 화면 위 직접 편집 = `ts/edit.js`(고르기 · 옮기기 · 크기 · 회전 · 자석 · 자르기 · 복사 · 경로 그리기 `pathMode` — 모션 탭 「마우스로 경로 그리기」, 끌기 = 곡선(RDP 줄임 + 부드럽게) · 점 찍기 = 꺾은 선, 요소를 옮기면 `path` 도 함께 옮김), PPTX 내보내기 = `ts/pptx.js`(+ `ts/vendor/pptxgen.bundle.js`), 아이콘 = `ts/icons.js`.
- 저장 · 작업본 · 보관함(30일) · 덮어쓰기 확인 · 저장 이력 = `ts/store.js`, 내보내기(PPTX · PDF · 유인물 · 단독 HTML · 교안 파일) = `ts/export.js`. 사용자가 고르지 않은 내용은 지우지 않는다(보관함으로).
- 교안 파일에는 `_base` · `_synced` 를 넣지 않는다(이 기기의 작업본에만 쓰는 표시).
- 디자인 점검 = `ts/check.js`(넘침 · 대비 · 작은 글자 · 여백, 고칠 수 있는 것은 fix), 개요 → 장 = `ts/outline.js`. 교안을 만든 뒤에는 편집 화면의 [디자인 점검]을 돌려 0건인지 본다.
- 편집 모듈에서 교안을 읽기만 하는 함수가 교안을 바꾸면 안 된다(되돌리기 기록이 어긋난다).
- PPTX 의 모션 · 장 넘김은 `ts/pptx.js` 의 `finish` 가 만든 파일을 다시 열어 `<p:transition>` · `<p:timing>` 을 적어 넣는다(강조 효과는 옮기지 않음).
- 실제 휴대폰 · 사파리는 검사 환경에 없다. `taestep/device.html`(기기 점검)이 사용자의 기기에서 주요 동작을 돌려 보므로, 기기 문제는 그 결과를 받아서 고친다.
- 고친 뒤에는 편집 화면을 실제로 띄워 넣기 · 옮기기 · 되돌리기 · 발표 화면 · PPTX 까지 확인한다.
- 장 유형을 더할 때: `LAYOUTS` 에 칸 정의 → `R` 에 그리는 함수 → `engine.css` 에 `.L-<이름>` → 이 표에 한 줄.
- 화면 파일을 더하면 `taestep/sw.js` 의 `CORE` 와 `CACHE` 번호를 함께 고친다.
- 첫 화면(A안, 2026-11 사용자 확정): 왼쪽 메뉴(전체 · 최근 연 교안 · 저장 안 한 작업본 · 폴더) + 검색 · 정렬 · 카드/표 보기(기본 카드). 흰 바탕 · 남색(`--hm-navy`) 한 가지 강조 · 회색 단계, 이모지 대신 선 아이콘(`.hi`). 카드에는 [발표] · [편집] 만 두고 나머지는 [⋯](`data-more` → `.hm-pop` 의 `data-act`)에 넣는다. 스타일은 `app.css` 맨 아래 `body.home` 구획.
- 앱 설치: `manifest.webmanifest` + `sw.js`. [앱 설치] 단추는 설치 창이 있으면 그것을, 없으면 기기별 방법(아이폰 = 사파리 공유 → 홈 화면에 추가)을 보여 준다. 이미 앱으로 열었으면 감춘다.
- 인터넷 없이 발표: 서비스 워커가 교안(`decks/*.json`) · 그림(`media/` · `../assets/`)을 받을 때마다 `tsdata-v1` 에 보관하고 끊겼을 때만 꺼낸다. 카드의 [⋯ → 이 기기에 담기] 가 한 교안의 파일을 미리 모두 받는다. 영상(mp4 · 큰 영상 · 유튜브)은 담지 않는다.
- 관리자 모드 = `ts/access.js`(`TSAccess`: ready · state(unset · guest · admin) · login · lock · setPassword · setLocked · gate). 설정은 저장소의 `taestep/admin.json`{ salt, iter, hash, locked[] }. 관리자만 쓰는 단추에는 `data-admin` 을 붙이고(게스트에서 CSS 로 감춤), 관리자만 쓰는 화면은 맨 앞에서 `await TSAccess.gate()` 로 막고, 저장은 `store.js` 의 `guard()` 가 한 번 더 막는다. 새 화면 · 새 단추를 만들 때 이 세 가지를 지킨다.
- 잠근 폴더 교안의 암호화: 자료 열쇠(DK)는 비밀번호에서 나온 열쇠로 감싸 `admin.json` 의 `dk` 에(확인값 `dkCheck`), 교안은 `store.js` 의 `save` 가 암호화 · `unwrap` 이 풀기(열쇠 없으면 `locked: true` 껍데기). 폴더 잠금을 바꾸면 `TSStore.recrypt` 로 그 폴더 교안을 다시 올린다. 비밀번호를 바꿔도 DK 는 그대로, 잊었을 때는 복구 키(DK)가 있어야 이어서 열린다.
- 로컬 검사 서버는 실제 `taestep/admin.json` 을 없는 것처럼 줘야 한다(그 파일이 보이면 검사 화면이 게스트로 막힌다).
- 검사할 때는 `admin.json` 요청과 GitHub API 를 흉내 내어 본다(실제 저장소에 비밀번호 파일을 만들지 않는다). 설정 파일을 읽지 못하면 열어 주지 않고 게스트로 둔다.
- 교안의 `folder`(이름) = 첫 화면의 폴더 묶음(목록 `index.json` 의 items 에도 같은 값). 편집 화면 [교안 설정] 에서 바꾼다.
- 옮겨 온 요소 안의 표시: `data-ca`(차트 조각이 자라나는 움직임 y · x · draw · fade · pop, `data-cd` 늦춤), `li[data-step]`(목록 한 줄씩). 발표 화면에서만 움직인다(`engine.css` 맨 아래).
- 글꼴: Pretendard · Noto Serif KR 굵게(전체, `ts/fonts/serif700/` 조각 + `ts/fonts-serif.css` — `deck.fonts` 에 있을 때만 불러옴) · KaTeX 글꼴은 앱에 들어 있다(`ts/vendor/katex/`). 그 밖의 `deck.fonts` 는 Google Fonts 에서 받는다.
- 옮기는 곳에서 수식 도구(jsdelivr)를 못 받으면 `--katex <katex/dist 폴더>` 를 준다(없으면 수식이 원문 글자로 굳는다).
- DPV 교안 옮기기 = `tools/taestep-import/`(`python3 -m http.server 8765` 를 띄우고 `node tools/taestep-import/import.js [--force] [--out 폴더] [교안 이름…]`). DPV 로 그린 화면을 요소마다 굳혀 옮기고, 장마다 두 화면을 대조해 `report.json` 에 차이를 적는다. 이미 옮긴 교안은 `--force` 없이는 덮어쓰지 않는다(TAESTEP 에서 고친 내용 보호). DPV 파일은 읽기만 한다.
- 옮겨 온 장의 밝기 맞추기 = `studio.js` 의 `flipTone(light|dark)`(바꿀 쪽과 다른 밝기의 장만, 무채색만 뒤집음). PPTX 에서 차트는 닦아내기(클릭 없는 차트는 장이 열릴 때 저절로 = `onBegin`), 목록 한 줄씩은 줄마다 클릭 효과로 들어간다. 실제 PowerPoint 프로그램에서는 확인하지 못했다(LibreOffice 로만 확인).
- 옮겨 온 요소(dpv)의 PPTX: 꾸밈은 그림으로, 글은 그 위에 고칠 수 있는 글상자로(`pptx.js` 의 `addDpv`). 둥근 사진은 JPEG + PowerPoint 그림 도형으로 자른다.
- 작업 규칙(CLAUDE.md): 최신 main 에서 worktree → 커밋 → `--no-ff` 병합 → 푸시 → Pages 배포 확인.
- 모핑(`tr: "morph"` · 2026-12-25~): id 가 같은 요소의 자리 · 크기 · 기울기에 더해 **색(글 · 바탕 · 테두리) · 모서리 둥글기 · 글자 크기**도 이어 변한다. 네모 · 둥근 네모 · 원은 실제 크기를 바꿔 모서리가 일그러지지 않는다. 글 내용은 넘기는 순간 바뀐다. 장의 `trLate: true` = 짝이 없는 새 요소(클릭 0)는 이어 움직임 길이의 1/4 만큼 늦게 나온다(편집 화면 [모션] 탭 「새로 나오는 것은 조금 늦게」).
