"""Бір кейіпкердің бүкіл мәтіні жазылған бір файлды үнсіздік бойынша жолдарға бөледі.
usage: python3 import_voice.py <voice> <file> [--out DIR]
voice: nur, bau, azh, erk, yer, myr, adi, crowd, bibi (lines.json ішіндегі ретпен, dauys-matin.txt-пен бірдей).
Әр жол audio/lines/<id>.wav және <id>.json болып сақталады (render.py осыны оқиды)."""
import sys, os, json, re, subprocess, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
args = sys.argv[1:]
out_dir = os.path.join(HERE, 'audio', 'lines')
if '--out' in args:
    i = args.index('--out'); out_dir = args[i + 1]; del args[i:i + 2]
voice, src = args[:2]
if os.environ.get('BATCHES'):
    _L = {l['id']: l for l in json.load(open(os.path.join(HERE, os.environ.get('LINES_FILE', 'lines.json'))))}
    LINES = [_L[i] for i, _ in json.load(open(os.path.join(HERE, os.environ['BATCHES'])))[voice]['items']]
else:
    LINES = [l for l in json.load(open(os.path.join(HERE, 'lines.json'))) if l['voice'] == voice]
N = len(LINES)

raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32)

# 20 ms энергия, үнсіздік шегі динамикалық
hop = int(0.02 * SR)
nfr = len(a) // hop
rms = np.sqrt(np.mean(a[:nfr * hop].reshape(nfr, hop) ** 2, axis=1) + 1e-9)
db = 20 * np.log10(rms / 32768)
thr = max(np.percentile(db, 95) - 35, -60)
voiced = db > thr
idx = np.nonzero(voiced)[0]
if len(idx) == 0: sys.exit('дыбыс табылмады')
first, last = idx[0], idx[-1]

# үнсіз аралықтар (басы, ұзындығы) сөйлеу ішінде
gaps, k = [], first
while k <= last:
    if not voiced[k]:
        s = k
        while k <= last and not voiced[k]: k += 1
        gaps.append((s, k - s))
    else:
        k += 1
cuts = sorted(sorted(gaps, key=lambda g: -g[1])[:N - 1])
if len(cuts) < N - 1:
    sys.exit(f'{voice}: {N} жол керек, бірақ тек {len(cuts) + 1} бөлік табылды')
shortest = min((g[1] for g in cuts), default=0) * 0.02
nextgap = sorted(gaps, key=lambda g: -g[1])[N - 1][1] * 0.02 if len(gaps) >= N else 0
print(f'{voice}: {N} жол, ең қысқа бөлгіш үзіліс {shortest:.2f} с, келесі (бөлінбеген) {nextgap:.2f} с')
if nextgap > shortest * 0.8:
    print('  ЕСКЕРТУ: бөлгіш үзілістер сөйлем ішіндегі үзілістерге ұқсас, нәтижені тыңдап тексер')

bounds, s = [], first
for g0, gl in cuts:
    bounds.append((s, g0)); s = g0 + gl
bounds.append((s, last + 1))

os.makedirs(out_dir, exist_ok=True)
for l, (s, e) in zip(LINES, bounds):
    t0 = max(0, s * hop / SR - 0.08); t1 = min(len(a) / SR, e * hop / SR + 0.15)
    seg = a[int(t0 * SR):int(t1 * SR)].copy()
    f = min(len(seg), int(0.02 * SR))
    seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    lid = str(l['id'])
    w = wave.open(os.path.join(out_dir, lid + '.wav'), 'wb')
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.clip(seg, -32768, 32767).astype(np.int16).tobytes()); w.close()
    # субтитр үшін сөз уақыттары: әріп санына қарай бөлінеді
    words = l['text'].split(); sp0, sp1 = 0.08, t1 - t0 - 0.15
    tot = sum(len(x) + 1 for x in words); c, ws = sp0, []
    for x in words:
        d = (len(x) + 1) / tot * (sp1 - sp0); ws.append([x, c, c + d]); c += d
    json.dump({'dur': t1 - t0, 'words': ws}, open(os.path.join(out_dir, lid + '.json'), 'w'), ensure_ascii=False)
    print(f'  {lid:>3} {t1 - t0:5.2f}с  {l["text"][:55]}')
