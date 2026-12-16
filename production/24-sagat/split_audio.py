"""Cut a batch mp3 into per-line wav clips using word timestamps.
usage: python3 split_audio.py <batch> <mp3> <words.json>
words.json: [[text,start,end],...] (tags like [flat ...] may be present; they are dropped)."""
import sys, json, os, re, subprocess
import numpy as np, wave

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
batch, mp3, wj = sys.argv[1:4]
B = json.load(open(os.path.join(HERE, 'batches.json')))[batch]['items']
words = json.load(open(wj))
if words and isinstance(words[0], dict):
    words = [[w['text'], w['start'], w['end']] for w in words if w.get('type', 'word') == 'word']
# drop audio tags
clean, inside = [], False
for w, a, b in words:
    if w.startswith('['): inside = True
    if not inside: clean.append([w, a, b])
    if inside and w.endswith(']'): inside = False
words = clean
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp3, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
audio = np.frombuffer(raw, np.int16)

def toks(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t)
    return t.split()

need = sum(len(toks(t)) for _, t in B)
print('tokens text', need, 'audio', len(words))
os.makedirs(os.path.join(HERE, 'audio', 'lines'), exist_ok=True)
k = 0
for n_, (lid, text) in enumerate(B):
    n = len(toks(text))
    ws = words[k:k + n]; k += n
    if not ws: print('MISSING', lid); continue
    a = max(0, ws[0][1] - 0.08)
    nxt = words[k][1] if k < len(words) else ws[-1][2] + 0.5
    b = min(ws[-1][2] + 0.2, (ws[-1][2] + nxt) / 2 if k < len(words) else ws[-1][2] + 0.3)
    seg = audio[int(a * SR):int(b * SR)].astype(np.float32)
    fade = min(len(seg), int(0.02 * SR))
    if fade:
        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    p = os.path.join(HERE, 'audio', 'lines', f'{lid}.wav')
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(seg.astype(np.int16).tobytes()); w.close()
    json.dump({'dur': b - a, 'words': [[x[0], x[1] - a, x[2] - a] for x in ws]},
              open(os.path.join(HERE, 'audio', 'lines', f'{lid}.json'), 'w'), ensure_ascii=False)
    print(lid, round(b - a, 2), ' '.join(x[0] for x in ws)[:60])
if k != len(words): print('WARNING leftover words', len(words) - k)
