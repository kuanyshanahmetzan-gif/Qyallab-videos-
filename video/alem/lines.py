"""Lines of «Егер бүкіл әлем сені ұмытса ше?», parsed from scripts/eger-alem-umytsa.md.
who = voice (nur = ElevenLabs voice; others = free pitch-shifted copies), role = on-screen speaker."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAP = {'Айбек': ('nur', 'aibek'), 'Диктор': ('nur', None), 'Айша': ('aisha', 'aisha'), 'Мама': ('mama', 'mama'),
       'Әке': ('ake', 'ake'), 'Дәурен': ('dauren', 'dauren'), 'Ерлан': ('erlan', 'erlan'), 'Сәуле апай': ('saule', 'saule'),
       'Сатушы': ('seller', 'seller'), 'Тележүргізуші': ('tv', 'tv'), 'Күзетші': ('guard', 'guard')}
S = []
for ln in open(D + '../../scripts/eger-alem-umytsa.md'):
    if ln.startswith('## '): S.append([]); continue
    m = re.match(r'\*\*(.+?):\*\*\s*(.+)', ln.strip())
    if m and S and m.group(1) in MAP:
        who, role = MAP[m.group(1)]
        S[-1].append((who, role, m.group(2).strip()))
L = []
for i, sc in enumerate(S):
    for k, (who, role, text) in enumerate(sc):
        L.append(dict(scene=i, idx=k + 1, who=who, role=role, text=text))
    open(D + f'tts/n{i}.txt', 'w').write('\n\n'.join(t for _, _, t in sc) + '\n')
json.dump(L, open(D + 'lines.json', 'w'), ensure_ascii=False, indent=0)
print(len(L), [len(open(D + f'tts/n{i}.txt').read()) for i in range(len(S))], sum(len(open(D + f'tts/n{i}.txt').read()) for i in range(len(S))))
