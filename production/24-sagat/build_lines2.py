"""stories/24-sagat-v2.md -> lines2.json (сөйлемдер, кадр, кейіпкер, дауыс, тег)."""
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, '..', '..', 'stories', '24-sagat-v2.md')).read()
body = t.split('# IV. СЦЕНАРИЙ')[1].split('# V. БҰЙРЫҚ')[0]
VOICE = {'Диктор': 'nur', 'Айбек': 'bau', 'Шағылыстағы Айбек': 'bau', 'Мама': 'azh', 'Ата': 'erk',
         'Ерлан': 'yer', 'Дана': 'bibi', 'Сәуле апай': 'aru', 'Әже': 'aru', 'Көрші Айгүл': 'azh',
         'Жүргізуші': 'myr', 'Жолаушы': 'adi', 'Жаңалық жүргізушісі': 'myr', 'Фельдшер': 'adi'}
EMO = [('жылап-күліп', '[emotional]'), ('дірілдеп', '[scared]'), ('ұйқылы', '[sleepy]'), ('сыбырлап', '[whispers]'),
       ('күбірлеп', '[muttering]'), ('ашуланып', '[angry]'), ('айғайлап', '[shouting]'), ('мақтанып', '[proud]'),
       ('ентігіп', '[breathless]'), ('жансыз', '[flat monotone voice]'), ('бір қалыпты', '[flat monotone voice]'),
       ('баяу', '[slowly]'), ('жаңғырып', '[mischievously]'), ('ақырын', '[softly]'), ('таңғалып', '[surprised]'),
       ('алаңдап', '[worried]'), ('күмәнмен', '[cautiously]'), ('қулана', '[mischievously]'), ('жымиып', '[playfully]'),
       ('сынап', '[curious]'), ('қабағын', '[annoyed]'), ('көзі жанып', '[excited]'), ('шын көңілмен', '[laughs]'),
       ('төмен қарап', '[sad]'), ('сабырлы', '[calm]'), ('басын шайқап', '[softly]'), ('күліп', '[warmly]')]
out, sid, scene = [], None, None
for ln in body.split('\n'):
    m = re.match(r'## (\d+)-САХНА|## CTA', ln)
    if m: scene = m.group(1) or 'CTA'; sid = 'CTA' if scene == 'CTA' else None
    m = re.match(r'🎬 \*\*([\d.]+)\*\*', ln)
    if m: sid = m.group(1)
    if ln.startswith('🎙'):
        who, emo = 'Диктор', ''
    elif ln.startswith('💬'):
        m = re.match(r'💬 \*\*(.+?):?\*\*\s*(?:\((.+?)\))?:?', ln)
        who, emo = m.group(1), (m.group(2) or '')
    else:
        continue
    q = re.search(r'«(.*)»', ln)
    if not q: continue
    text = q.group(1)
    tags = [tg for k, tg in EMO if k in emo][:2]
    if who in ('Ата', 'Әже'): tags = ['[elderly voice]'] + tags
    if who == 'Шағылыстағы Айбек': tags = ['[deep voice]'] + tags
    out.append({'id': len(out), 'scene': scene, 'shot': sid, 'who': who, 'emo': emo, 'text': text,
                'voice': VOICE[who], 'tagged': (' '.join(tags) + ' ' + text).strip()})
json.dump(out, open(os.path.join(HERE, 'lines2.json'), 'w'), ensure_ascii=False, indent=1)
from collections import Counter
c = Counter(); n = Counter()
for l in out: c[l['voice']] += len(l['tagged']); n[l['voice']] += 1
print(len(out), 'lines'); print(dict(n)); print(dict(c), sum(c.values()))
