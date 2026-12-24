"""Lines of «Егер сен байдың баласы болсаң ше?», parsed from scripts/eger-baidyn-balasy.md.
who = voice (nur = ElevenLabs voice; others = free pitch-shifted copies), role = on-screen speaker."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAP = {'Айбек': ('nur', 'aibek'), 'Диктор': ('nur', None), 'Әке': ('ake', 'ake'), 'Бай әке': ('bai', 'bai'), 'Көмекші': ('butler', 'butler'),
       'Дәурен': ('dauren', 'dauren'), 'Ерлан': ('erlan', 'erlan'), 'Сәуле апай': ('saule', 'saule'), 'Сатушы': ('seller', 'seller'),
       'Хатшы': ('sec', 'sec'), 'Аспаздар': ('kids', 'chefs'), 'Мама': ('mama', 'mama')}
S = []
for ln in open(D + '../../scripts/eger-baidyn-balasy.md'):
    if ln.startswith('## '): S.append([]); continue
    m = re.match(r'\*\*(.+?):\*\*\s*(.+)', ln.strip())
    if m and S and m.group(1) in MAP:
        who, role = MAP[m.group(1)]
        S[-1].append((who, role, m.group(2).strip()))
L = []
for i, sc in enumerate(S):
    for k, (who, role, text) in enumerate(sc):
        L.append(dict(scene=i, idx=k + 1, who=who, role=role, text=text))
    open(D + f'tts/n{i}.txt', 'w').write('\n\n'.join(t for w, _, t in sc if w != 'mama') + '\n')
json.dump(L, open(D + 'lines.json', 'w'), ensure_ascii=False, indent=0)
print(len(L), [len(open(D + f'tts/n{i}.txt').read()) for i in range(len(S))], sum(len(open(D + f'tts/n{i}.txt').read()) for i in range(len(S))))
