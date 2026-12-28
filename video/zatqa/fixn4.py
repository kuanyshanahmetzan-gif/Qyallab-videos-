"""n4: sentence times of the wedding part set by hand from the pauses of the recording (align.py had slipped there)."""
import json
from align import size, align, D
X = [("Жоспар", 3, 11.56, 12.51), ("Залда", 3, 12.90, 13.86), ("үш", 4, 14.18, 15.22), ("Айбекті", 4, 15.63, 17.01), ("Ол", 8, 17.38, 20.03), ("Қазір", 5, 20.59, 21.96), ("Ағай,", 1, 22.15, 22.67), ("қытығым", 2, 22.76, 23.57), ("Болды!", 2, 23.98, 25.30), ("Тоқтатыңызшы!", 1, 25.36, 26.19),
     ("Домбыра", 2, 26.62, 27.45), ("Домбыра", 2, 27.86, 28.89), ("Домбыра", 7, 29.25, 31.15), ("Зал", 5, 31.47, 33.50), ("Он?!", 1, 33.85, 34.38), ("Айбекпін!", 1, 34.67, 35.22), ("Айбекпін!", 1, 35.30, 36.41)]
w = align('n4'); q = next(i for i, x in enumerate(w) if x['text'] == 'Жоспар')
for f, n, a, b in X:
    g = w[q:q + n]; assert g[0]['text'] == f, (f, g[0]); z = sum(size(x['text']) for x in g); c = a
    for x in g: d = (b - a) * size(x['text']) / z; x['start'], x['end'] = round(c, 3), round(c + d * .95, 3); c += d
    q += n
assert w[q]['text'] == 'Міне...'
json.dump(dict(words=w), open(D + 'words/n4.json', 'w'), ensure_ascii=False)
