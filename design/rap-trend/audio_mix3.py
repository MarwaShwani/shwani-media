"""الريل الثالث «عربي لو كوردي؟»: يقطع مزيجي النسختين الطويلتين على حدود البار ويكتب rap-mix-m.wav و segs-m.json"""
import json, numpy as np, soundfile as sf
BAR = 240 / 74.44
l, sr = sf.read('rap-mix-l.wav'); k, _ = sf.read('rap-mix-kl.wav')
T = json.load(open('timing-l.json')); rb, lb, total = T['rb'], T['lb'], T['total']
# (النسخة، بداية المصدر، الطول): سؤال بالعربي، سؤال بالكوردي، ثمانية أبيات بالتناوب، ثم القفلة بلا هتاف
segs = [('l', 0, BAR), ('kl', 0, BAR)] + [('kl' if i % 2 else 'l', rb + i * BAR, BAR) for i in range(8)] + [('end', lb, total - lb)]
F = int(.012 * sr); out = np.zeros((round(sum(s[2] for s in segs) * sr) + F, 2)); t = 0
for i, (v, s, d) in enumerate(segs):
    a, n, src = round(t * sr), round(d * sr), (l if v == 'l' else k)
    x = src[max(0, round(s * sr) - (F if s else 0)):round(s * sr) + n].copy()   # تداخل 12 مللي ثانية قبل الحد
    pre = F if s else 0
    if i: x[:F] *= np.linspace(0, 1, F)[:, None]
    if i < len(segs) - 1: x[-F:] *= np.linspace(1, 0, F)[:, None]
    p = max(0, a - pre); x = x[:len(out) - p]; out[p:p + len(x)] += x; t += d
sf.write('rap-mix-m.wav', out[:round(t * sr)], sr)
json.dump({'segs': segs, 'total': t}, open('segs-m.json', 'w'))
i0, i1 = round((rb - 1) * sr), round((rb - .3) * sr)
print(t, sr, np.abs(out).max(), 'inst corr', np.corrcoef(l[round(68*sr):round(71*sr), 0], k[round(68*sr):round(71*sr), 0])[0, 1])
