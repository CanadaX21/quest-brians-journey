"""python test_story.py EVENT [n]   (event in hex; n picks another starting spot)
Play one story event: check its gate, start it on its marker (or by talking), auto-win battles, log what happens."""
import csv, json, sys
from lab import Lab, DATA, ROM
R = lambda n: list(csv.DictReader(open(DATA / (n + '.csv'), encoding='utf-8')))
rom = ROM.read_bytes(); MAPS = {int(m['id']): m for m in R('maps')}; e = int(sys.argv[1], 16)
KEY = dict(fire='up', wind='right', water='down', earth='left')
def walls(i):
    b, a = (int(v, 16) for v in MAPS[i]['collision'].split(':')); w, h = int(MAPS[i]['width']), int(MAPS[i]['height']); o = b*0x4000 + a - 0x4000; return rom[o:o + w*h], w, h
def goto(l, m, x, y, facing=4):
    l.setw(0xc142, m); l.setw(0xc144, x); l.setw(0xc146, y); l.m[0xc148] = facing; l.m[0xc45b] = 0; l.m[0xd5c4] = 0; l.m[0xd58c] = 0; l.m[0xd58b] = 0; l.m[0xd5d2] = 0x8f
    for _ in range(400):
        l.tick(1)
        if l.m[0xd586] == 1 and l.m[0xd58b] & 127 == 1 and l.w(0xc144) == x: break
    l.tick(20)
mk = [m for m in R('map_events') if int(m['event'], 16) == e]; res = dict(event='%02x' % e)
TALK = {0x05: (60, 'morague', [4]), 0x06: (90, 'leila', []), 0x07: (90, 'leila', [6]), 0x0a: (78, 'leonardo', []), 0x0d: (181, 'nepty', []), 0x1a: (60, 'morague', [5]), 0x1b: (64, 'morague', []), 0x1c: (160, 'morague', [])}
talk = e in TALK
if talk:
    mp, who, need = TALK[e]; c = [x for x in R('map_characters') if int(x['map']) == mp and x['name'] == who][0]; g, w, h = walls(mp); val = 0x10 + int(c['slot'])
else:
    mk = mk[0]; mp, mx, my = int(mk['map']), int(mk['x']), int(mk['y']); g, w, h = walls(mp); val = 0x40 + int(mk['trigger'])
cells = [(i % w, i // w) for i, v in enumerate(g) if v == val]; spots = []
for cx, cy in cells:
    for d, (dx, dy) in dict(up=(0, 1), down=(0, -1), left=(1, 0), right=(-1, 0)).items():
        for n in ((2, 3, 4, 5) if talk else (2, 3, 4)):
            bx, by = cx + dx * n, cy + dy * n
            if not (1 <= bx < w - 2 and 1 <= by < h - 2): break
            q = [g[(by + j) * w + bx + i] for j in (0, 1) for i in (0, 1)]; path = [g[(cy + dy * k + j) * w + cx + dx * k + i] for k in range(1, n) for j in (0, 1) for i in (0, 1) if 0 <= cx + dx * k + i < w and 0 <= cy + dy * k + j < h]
            if all(v < 0x10 or 0x40 <= v < 0x47 and v != val for v in q) and all(v < 0x10 or 0x40 <= v < 0x47 or talk and (v == val or v == 0x81 or v == 0x80) for v in path): spots.append((bx, by, d))
pick = int(sys.argv[2]) if len(sys.argv) > 2 else 0; best = spots[pick] if pick < len(spots) else None; res.update(start=best, spots=len(spots))
if not best: print(json.dumps(dict(res, with_flag='no spot'))); sys.exit()
def setup(gate):
    l = Lab('field.state')
    for i in range(0x1f): l.m[0xc155 + i] = 1 if i < e else 0
    if talk and not gate:
        for i in need: l.m[0xc155 + i] = 0
    elif not gate: l.m[0xc155 + e - 1] = 0
    if e >= 0x1a:
        for i in range(0x1f): l.m[0xc155 + i] = 1 if i < 0x10 else 0
    for i in range(4): l.m[0xc10e + i] = 45
    for a in (0xc100, 0xc102, 0xc104, 0xc106, 0xc108, 0xc10a): l.setw(a, 250)
    bx, by, d = best; l.log = dict(maps=[], battles=[], items=[], music=[])
    goto(l, mp, bx * 8, by * 8, dict(right=1, left=2, up=3, down=4)[d]); return l, d
def press(l, d):
    if not talk: l.p.button(d, 60); l.tick(120); return
    l.p.button(d, 12); l.tick(30)
    for _ in range(24):
        l.press('a', 4, 20)
        if l.m[0xc155 + e] and e < 0x1a or l.m[0xd2c3] == e: break
l, d = setup(False); res['loaded_map'] = l.w(0xc142); press(l, d); res['without_previous_flag'] = 'starts' if l.m[0xc155 + e] else 'nothing'; l.p.stop(save=False)
l, d = setup(True); it0 = [l.m[0xc12d + i] for i in range(10)]; l.hook(0, 0x11a8, lambda: l.log['music'].append('%02x' % l.r.A) if l.r.A >= 0x80 else None); seen = []; l.hook(0, 0x1301, lambda: seen.append(l.r.A)); press(l, d)
res['with_flag'] = 'starts' if e in seen else 'nothing'; res['started'] = ['%02x' % x for x in seen]; calm = f = 0; last = None; have = it0
while res['with_flag'] == 'starts' and f < 60 * 900 and calm < 90:
    if l.m[0xd586] == 5: calm = 90; res['restarted'] = True; break      # the ending goes back to the title screen
    if l.m[0xc155 + e]: have = [l.m[0xc12d + i] for i in range(10)]
    m = l.w(0xc142)
    if not l.log['maps'] or l.log['maps'][-1] != m: l.log['maps'].append(m)
    if l.m[0xd586] == 3:
        calm = 0
        if l.m[0xd318] and last != l.m[0xd318]: last = l.m[0xd318]; l.log['battles'].append(last)
        for i in range(l.m[0xc588]):
            a = l.m[0x33d + 2*i] << 8 | l.m[0x33e + 2*i]
            if l.m[a] and l.w(a + 0x19) > 1: l.setw(a + 0x19, 1)
        l.setw(0xc106, 250); l.setw(0xc5f0, 250); l.setw(0xc102, 250)
        if l.m[0xc566] == 0 and l.m[0xd58b] & 127 == 1 and l.m[0xcb27] == 2 and l.m[0xc574] == 0:
            for b in ('b', 'up', 'right', 'left', 'a'): l.press(b, 6, 30); f += 36
            for _ in range(240): l.tick(1); f += 1
        else: l.tick(1); f += 1
        if f % 40 == 0: l.p.button('a', 4)
        continue
    last = None if l.m[0xd586] != 2 else last
    calm = calm + 10 if l.m[0xd586] == 1 and l.m[0xd58b] & 127 == 1 else 0
    if calm == 0: l.press('a', 4, 6)
    else: l.tick(10)
    f += 10
res.update(finished=calm >= 90, seconds=f // 60, log=l.log, items=[i for i in range(10) if have[i] and not it0[i]], end=l.info()); l.shot('story_%02x.png' % e); l.p.stop(save=False)
print(json.dumps(res))
