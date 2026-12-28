"""41쪽 B 메인 화면의 전기차에도 이동식 소화수조가 내려앉아 물이 차게(2026-12-28 사용자 요청 「덮었으면 메인 화면도 적용되어야지」). 모형 · 자리는 r50_evops.py 의 덮인 전기차(s-covered2)와 같다.
  EVC=… EVP=… python3 r62_pooled.py [시험 그림] → firstin-s-pooled2.webp(한 번 움직이고 멈춤) · firstin-s-covered3.webp(같은 크기의 덮인 전기차)"""
import os, sys
S_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r50_evops.py'), encoding='utf-8').read(); av = sys.argv; sys.argv = ['x']; exec(compile(S_[:S_.index("\nif __name__ == '__main__':")], 'r50', 'exec')); sys.argv = av
X = (np.arange(660) + BX0) / K - OX; po = np.clip(np.minimum(X - PO[0], PO[1] - X) * K + .5, 0, 1); O = []
F_ = np.float32([[.84, 0, 640 * .16 + 6], [0, .84, 300 * .16 + 8]]); wp = lambda q: cv2.warpAffine(q.astype(np.float32), F_, (q.shape[1], q.shape[0]), flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)      # 왼쪽 끝이 담장을 밟지 않게 골목 안으로 줄여 옮긴다(전봇대는 그대로)
def lay(c, al, sh, m=1.): c, al, sh = wp(c), wp(al), wp(sh); a = np.maximum(al, sh * .8) * (1 - po) * m; return np.where(al[..., None] > .02, c * TONE * .92, 12).clip(0, 255), a
c0, a0, s0 = split(CV[-1]); c0, a0 = seal(c0, a0, 1, foot); c0 = stain(c0, 1); C0, A0 = lay(c0, a0, s0)
R_ = np.zeros((540, 660, 4), np.float32); y0_, x0_ = max(BY0, 0), max(BX0, 0); y1_, x1_ = min(BY0 + 540, H), min(BX0 + 660, W); s_ = (slice(y0_ - BY0, y1_ - BY0), slice(x0_ - BX0, x1_ - BX0))      # 배경 속 전기차 자리를 차 없는 길바닥으로 메우는 판
_c = np.zeros((540, 660), np.uint8); _c[s_] = (CA[y0_:y1_, x0_:x1_] > .05) * 255; _c = cv2.dilate(_c, np.ones((25, 25), np.uint8)); _b = np.array(Image.open(M + 'g-entry-nw-h-c9h.jpg').convert('RGB')).astype(np.float32); _k = 2316 / _b.shape[1]; _q = 199 / 660      # 슬라이드에서 이 조각의 자리 = 215,505 199×163, 배경 = -81,-41 폭 2316
_p = cv2.warpAffine(_b, np.float32([[_k / _q, 0, (-81 - 215) / _q], [0, _k / _q, (-41 - 505) / _q]]), (660, 540), flags=cv2.INTER_LINEAR); _m = _c.copy(); _m[:, po > .02] = 255; _r = cv2.inpaint(_p.clip(0, 255).astype(np.uint8), _m, 9, cv2.INPAINT_TELEA).astype(np.float32); _g = np.random.default_rng(1).normal(0, 3, (540, 660, 1)).astype(np.float32); R_[..., :3] = _r + cv2.GaussianBlur(_g, (0, 0), 1.2)[..., None] * 2; R_[..., 3] = cv2.GaussianBlur(_c.astype(np.float32) / 255, (0, 0), 3)
R_[..., 3] *= (1 - po)
for j, k in enumerate(PK):
    c, al, sh = split(PL[j], 99, 3., 4.); c = stain(c, 1); c, a = lay(c, al, sh); w = A0 * (1 - ez(k / 9)); t = a + w * (1 - a); g = (c * a[..., None] + C0 * (w * (1 - a))[..., None]) / np.maximum(t, 1e-4)[..., None]
    rt = R_[..., 3]; g = (g * t[..., None] + R_[..., :3] * (rt * (1 - t))[..., None]); t = t + rt * (1 - t); g = g / np.maximum(t, 1e-4)[..., None]
    O.append(Image.fromarray(np.dstack([g, t * 255]).clip(0, 255).astype(np.uint8), 'RGBA').resize((484, 396), Image.LANCZOS))
rt = R_[..., 3]; t = A0 + rt * (1 - A0); g = (C0 * A0[..., None] + R_[..., :3] * (rt * (1 - A0))[..., None]) / np.maximum(t, 1e-4)[..., None]; Image.fromarray(np.dstack([g, t * 255]).clip(0, 255).astype(np.uint8), 'RGBA').save(M + 's-covered3.webp', quality=92); D_ = [60] * (len(O) - 1) + [60000]; O[0].save(M + 's-pooled2.webp', save_all=True, append_images=O[1:], duration=D_, loop=1, quality=82, method=4); print(len(O), O[0].size, os.path.getsize(M + 's-pooled2.webp') // 1024, 'KB', PK[-1])
if len(sys.argv) > 1:
    z = Image.new('RGB', (1500, 400), (96, 90, 120))
    for i, q in enumerate((0, len(O) // 3, -1)): z.paste(O[q], (i * 500, 0), O[q])
    z.save(sys.argv[1])
