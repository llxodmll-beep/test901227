"""28쪽 백드래프트 폭발음(2026-12-27 사용자 요청 「폭발소리 넣는거 어때?」): 파일을 받아 쓰지 않고 직접 합성 — 빨려 드는 바람(약 1초) → 낮은 폭발 → 잔향.
    python3 boom.py <나올 .mp3>   (폭발은 1.10초 자리)"""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
R = 44100; rng = np.random.default_rng(5); N = int(R * 4.6); t = np.arange(N) / R; T0 = 1.10; u = np.clip(t - T0, 0, None); on = t >= T0
bp = lambda x, a, b=None: sosfilt(butter(2, b and [a, b] or a, 'bandpass' if b else 'lowpass', fs=R, output='sos'), x)
nz = rng.standard_normal((2, N)); suck = np.stack([bp(q, 180, 900) for q in nz]) * np.clip(t / T0, 0, 1) ** 2.6 * ~on * .55
f0 = 34 + 62 * np.exp(-u * 7); ph = 2 * np.pi * np.cumsum(f0 * on) / R; sub = np.sin(ph) * np.exp(-u * 2.1) * on * 1.05
crack = np.stack([bp(q, 2600) for q in rng.standard_normal((2, N))]) * np.exp(-u * 16) * on * .9
roar = np.stack([bp(q, 260) for q in rng.standard_normal((2, N))]) * np.exp(-u * 1.7) * on * (1 - np.exp(-u * 60)) * 3.6
fl = np.stack([bp(q, 300, 1400) for q in rng.standard_normal((2, N))]) * np.exp(-u * 1.3) * on * (1 - np.exp(-u * 9)) * .22 * (1 + .5 * np.sin(2 * np.pi * 9 * t + 3 * np.sin(7 * t)))
x = suck + sub + crack + roar + fl; ir = rng.standard_normal((2, int(R * 1.1))) * np.exp(-np.arange(int(R * 1.1)) / R * 5.5) * .012; x = x + np.stack([fftconvolve(x[k], ir[k])[:N] for k in (0, 1)])
x = np.tanh(x * 1.25); x *= np.clip((t[-1] - t) / .9, 0, 1); x = x / np.abs(x).max() * .89
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-b:a', '128k', sys.argv[1]], stdin=subprocess.PIPE); p.communicate(x.T.astype(np.float32).tobytes()); print(sys.argv[1], 'RMS 앞', round(float(np.sqrt((x[:, :int(R * T0)] ** 2).mean())), 3), '폭발', round(float(np.sqrt((x[:, int(R * T0):int(R * (T0 + .5))] ** 2).mean())), 3))
