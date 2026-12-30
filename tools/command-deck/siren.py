"""15쪽 출동 사이렌 약 4초(직접 합성한 소리 — 남의 녹음을 쓰지 않는다) → med/command-snd-siren-a.m4a"""
import numpy as np, subprocess, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; T = 4.3; t = np.arange(int(SR * T)) / SR; R = np.random.RandomState(4)
def horn(x): lo = sosfilt(butter(2, [520, 3300], 'band', fs=SR, output='sos'), x); return np.tanh(1.7 * lo / np.abs(lo).max())
def wail(per, ph, f0, f1):      # 오르내리는 소리: 빨리 오르고 천천히 내린다
    q = (t / per + ph) % 1; s = np.where(q < .42, .5 - .5 * np.cos(np.pi * q / .42), .5 + .5 * np.cos(np.pi * (q - .42) / .58)); f = f0 * (f1 / f0) ** s; p = 2 * np.pi * np.cumsum(f) / SR; return sum(np.sin(k * p + .3 * k) / k ** 1.1 for k in range(1, 9))
a = horn(wail(2.1, .06, 560, 1350)); b = horn(wail(1.9, .55, 540, 1240))      # 앞차 · 뒤차
eng = sosfilt(butter(2, [38, 190], 'band', fs=SR, output='sos'), R.randn(len(t))); eng /= np.abs(eng).max(); eng *= .8 + .2 * np.sin(2 * np.pi * 27 * t)
air = sosfilt(butter(2, [500, 2600], 'band', fs=SR, output='sos'), R.randn(len(t))); air /= np.abs(air).max()
ir = R.randn(int(.9 * SR), 2) * np.exp(-np.arange(int(.9 * SR)) / SR / .20)[:, None]; ir[:int(.018 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0))      # 공장 벽에 되울림
out = []
for c, (ga, gb) in enumerate(((.62, .26), (.50, .38))): d = ga * a + gb * np.roll(b, 130 * (c + 1)); out.append(d * .8 + .30 * fftconvolve(d, ir[:, c])[:len(t)] + .34 * eng + .07 * air)
x = np.stack(out, 1); env = np.interp(t, [0, .35, 2.7, 4.0, T], [0, 1, .9, .12, 0]); x *= env[:, None]; x *= .72 / np.abs(x).max()
w = wave.open('/tmp/claude-0/s/181949613437/scratchpad/siren.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
subprocess.run('ffmpeg -y -v error -i siren.wav -c:a aac -b:a 128k -movflags +faststart med/command-snd-siren-a.m4a', shell=True, cwd='/tmp/claude-0/s/181949613437/scratchpad', check=True)
