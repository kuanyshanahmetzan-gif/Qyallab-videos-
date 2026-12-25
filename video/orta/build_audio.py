"""One file per line -> voice track, timeline.json, mouth.json."""
import json, os, subprocess, numpy as np
from lines import LINES
D = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = os.path.abspath(D + '../..') + '/'; A = ROOT + 'public/audio/orta/'; SR = 44100
def ff(args, x=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *args, '-f', 'f32le', '-'], input=None if x is None else x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32)
def shift(x, st, t=1.0): return ff(['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=pitch={2 ** (st / 12):.5f}:tempo={t}:pitchq=quality:formant=shifted,aresample={SR}'], x)
WT = json.load(open(D + 'words.json')) if os.path.exists(D + 'words.json') else {}
off = .15; parts = [np.zeros(int(off * SR), np.float32)]; tl = []; draft = False
for i, (who, role, text, gap) in enumerate(LINES):
    f = A + f'{i:02d}.wav'; tm = WT.get(str(i)); draft |= not tm
    x = ff(['-i', f, '-ac', '1', '-ar', str(SR)]); e = np.abs(x) > .02 * np.abs(x).max(); k = np.flatnonzero(e); c0 = max(0, k[0] - 1300); x = x[c0:k[-1] + 2600].copy(); tm = tm and [[a - c0 / SR, b - c0 / SR] for a, b in tm]
    if who == 'butler' and tm: x = shift(x, -4.2, .98); tm = [[a / .98, b / .98] for a, b in tm]      # the ElevenLabs line is the narrator's voice, lowered as in «Байдың баласы»
    if who == 'chefs':
        g = [shift(x, s) for s in (-3, .5, 3)]; x = np.zeros(max(map(len, g)) + 2600, np.float32)
        for j, z in enumerate(g): x[j * 1100:j * 1100 + len(z)] += z * .5
    h = SR // 50; r = x[:len(x) // h * h].reshape(-1, h).std(1); x = x * min(10 ** (-17.5 / 20) / np.sqrt(np.mean(r[r > .12 * np.percentile(r, 95)] ** 2)), .95 / np.abs(x).max()); n = 260; x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    d = len(x) / SR; tl.append(dict(i=i, who=who, role=role, text=text, start=round(off, 3), end=round(off + d, 3), bubble=False))
    if tm: tl[-1]['words'] = [[round(off + max(0, a), 3), round(off + min(d, b), 3)] for a, b in tm]
    parts += [x, np.zeros(int(gap * SR), np.float32)]; off += (len(x) + int(gap * SR)) / SR
v = np.concatenate(parts); total = len(v) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', ROOT + 'out/orta-voice.wav'], input=v.astype(np.float32).tobytes(), check=True)
hop = SR // 30; m = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2) + 1e-12) for k in range(int(total * 30))]); m /= np.percentile(m, 95)
json.dump([round(float(min(1.5, q)), 3) for q in m], open(D + 'mouth.json', 'w')); json.dump(dict(lines=tl, total=round(total, 3), draft=bool(draft)), open(D + 'timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total', round(total, 2), 'draft' if draft else 'final'); [print(l['i'], l['start'], l['end'], l['text']) for l in tl]
