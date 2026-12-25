"""nur.mp3 (one ElevenLabs take, voice nur-kazakh, eleven_v3) -> one wav per line + words.json. Lines are cut in the quietest spot between them.
The ending «Комментке жаз!» is the same voice, taken from the last line of «Байдың баласы»; the cooks (15) stay with the free voice."""
import json, os, subprocess, wave, numpy as np
from lines import LINES
D = os.path.dirname(os.path.abspath(__file__)) + '/'; A = os.path.abspath(D + '../../public/audio') + '/'; SR = 44100
T = '''0 .4|.44 .8|.827 .96|1.08 1.44|1.48 1.84|1.88 2.24|2.28 2.64|2.72 2.933|2.947 3.2|3.24 3.52|3.56 3.68|3.72 4.24|4.293 4.8|4.84 5.04|5.12 5.28|5.32 5.96|6.02 6.52|6.54 6.72|6.84 7.36|7.4 7.8|7.813 8.08|8.1 8.64|8.68 8.8|8.88 9.08|9.1 9.36|9.44 9.76|9.84 10|10.06 10.24|10.28 10.8|10.88 11.2|11.24 11.44|11.68 12.16|12.2 12.4|12.44 12.72|12.8 13.2|13.28 13.813|13.867 14.16|14.2 14.48|14.533 14.64|14.66 15.12|15.2 15.6|15.648 16|16.04 16.36|16.42 16.8|16.827 17.28|17.3 17.88|17.93 18.56|18.58 18.96|19.039 19.24|19.28 19.8|19.86 20.16|20.187 20.56|20.6 21.2|21.253 21.76|21.82 22|22.08 22.4|22.453 22.72|22.747 22.8|22.84 22.96|23 23.12|23.16 23.52|23.56 23.88|23.98 24.16|24.2 24.4|24.48 24.64|24.693 24.88|24.92 25.12|25.2 25.52|25.56 25.68|25.74 26.56|26.853 27.44|27.52 27.68|27.76 28.08|28.107 28.4|28.44 28.8|28.84 29.2|29.24 29.52|29.573 29.76|29.84 30.24|30.32 30.56|30.6 31.12'''
T = [tuple(map(float, q.split())) for q in T.split('|')]
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def quiet(x, a, b):
    """middle of the quietest 50 ms in [a, b], and its level against the speech, dB"""
    n = int(.05 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same')); i, j = max(0, int(a * SR)), min(len(x), int(b * SR)); k = i + int(np.argmin(e[i:j])); return k / SR, 20 * np.log10(e[k] / np.percentile(e, 85) + 1e-9)
x = load(A + 'orta/nur.mp3'); own = [i for i in range(len(LINES)) if i != 15]; n = {i: len(LINES[i][2].split()) for i in own}; n[16] -= 2; assert sum(n.values()) == len(T), (sum(n.values()), len(T))
sp = {}; q = 0
for i in own: sp[i] = T[q:q + n[i]]; q += n[i]
cuts = {}
for i, j in zip(own, own[1:]): cuts[i], db = quiet(x, sp[i][-1][1] - .22, sp[j][0][0] + .22); print(i, 'cut', round(cuts[i], 2), 'level %.0f dB' % db)
W = {}
for k, i in enumerate(own):
    a = 0. if k == 0 else cuts[own[k - 1]]; b = len(x) / SR if k == len(own) - 1 else cuts[i]; y = x[int(a * SR):int(b * SR)].copy(); w = [[max(0, u - a), min(b - a, v - a)] for u, v in sp[i]]
    if i == 16:
        z = load(A + 'bai/7.mp3'); a2, d1 = quiet(z, 69.65, 70.0); b2, d2 = quiet(z, 70.75, 71.05); print('ending', round(a2, 2), round(b2, 2), 'levels %.0f %.0f dB' % (d1, d2)); z = z[int(a2 * SR):int(b2 * SR)].copy(); f = lambda v: np.sqrt(np.mean(v[np.abs(v) > .05 * np.abs(v).max()] ** 2)); z *= f(y) / f(z); o = len(y) / SR + .16; w += [[o + 69.88 - a2, o + 70.32 - a2], [o + 70.427 - a2, o + min(70.88, b2) - a2]]; h = 300; z[:h] *= np.linspace(0, 1, h); z[-h:] *= np.linspace(1, 0, h); y = np.concatenate([y, np.zeros(int(.16 * SR), np.float32), z])
    W[i] = w; f = wave.open(f'{A}orta/{i:02d}.wav', 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(y, -1, 1) * 32700).astype('<i2').tobytes())
json.dump(W, open(D + 'words.json', 'w'))
