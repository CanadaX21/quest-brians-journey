"""Take a picture of every monster in battle: python photograph_monsters.py [PART PARTS]   (writes data/monsters/, needs make_state.py first)"""
import csv, sys
from battle import *
from lab import DATA, png
part, parts = (int(v) for v in sys.argv[1:3]) if len(sys.argv) > 2 else (0, 1)
G = list(csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8'))); NAME = {m['id']: m['name'] for m in csv.DictReader(open(DATA / 'monsters.csv', encoding='utf-8'))}; seen = set(); jobs = []
for g in sorted(G, key=lambda g: (g['kind'] != 'scripted', len(g['ids'].split()))):
    new = [i for i in dict.fromkeys(g['ids'].split()) if i not in seen]
    if new: jobs.append((g, new)); seen.update(new)
(DATA / 'monsters').mkdir(exist_ok=True); done = 0
for n, (g, new) in enumerate(jobs):
    if n % parts != part: continue
    b = Battle(int(g['address'][3:], 16), setup=lambda s: (strong(s), s.m.__setitem__(0xd318, int(g['slot']) if g['kind'] == 'scripted' else 0))); ready(b); b.m[0xc45c] = 120; b.m[0xc45d] = 20; b.run(40); b.tick(1, True); a = b.p.screen.ndarray[:136, :160, :3].copy()
    for i, q in zip(g['ids'].split(), b.monsters()):
        if i not in new or i in ('70', '71', '76', '77'): continue      # the last four are only body parts
        new.remove(i); x, y, w, h = b.m[q + 4] - 8, b.m[q + 3] - 16, b.m[q + 0x15], b.m[q + 0x16]; r = 24 if max(w, h) <= 40 else 32; x0, y0, s = int(x + w / 2 - r), int(y + h / 2 - r), 2 * r
        if NAME[i] == 'mammon': x0, y0, s = 0, 14, 96
        if NAME[i] == 'dragon': x0, y0, s = x - 24, y - 16, 96
        x0, y0 = min(max(0, x0), 160 - s), min(max(0, y0), 136 - s); (DATA / 'monsters' / ('monster_%02d.png' % int(i))).write_bytes(png(a[y0:y0 + s, x0:x0 + s])); done += 1
    b.p.stop(save=False)
print(done, 'pictures')
