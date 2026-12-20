"""Run many monster groups; log every monster turn and every hit as JSON lines: python test_monsters.py PART PARTS FRAMES all|low|stick"""
import csv, json, random, sys
from battle import Battle
part, parts, frames = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
from lab import DATA, WORK
G = list(csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8'))); seen = {}; 
for g in G: seen.setdefault(g['address'], g)
jobs = [g for i, g in enumerate(seen.values()) if i % parts == part]
mode = sys.argv[4] if len(sys.argv) > 4 else 'all'; low, stick = mode == 'low', mode == 'stick'; LOW = {68: 90, 73: 250}
if low: jobs = [g for g in seen.values() if g['kind'] == 'scripted' and g['slot'] in ('5', '14')] * 6
if stick: jobs = [g for g in seen.values() if 'marionasty' in g['monsters'] or 'judgment' in g['monsters']]
jobs = jobs if mode == 'all' else [g for i, g in enumerate(jobs) if i % parts == part]
out = open(WORK + '/mon_%s_%d.jsonl' % (mode, part), 'w')
for g in jobs:
    rnd = random.Random((int(g['address'][3:], 16), part, jobs.index(g), len(mode), out.tell()).__hash__()); n = int(g['slot']) if g['kind'] == 'scripted' else 0
    def setup(s):
        if n: s.m[0xd318] = n
        s.setw(0xc10a, rnd.choice((15, 15, 40, 120)))
    try:
        b = Battle(int(g['address'][3:], 16), setup=setup)
        if not b.ready: out.write(json.dumps(dict(group=g['address'], error='not ready', info=b.info())) + '\n'); b.p.stop(save=False); continue
        turns = []; cur = {}
        def start():
            a = b.w(0xc568); cur.clear(); s = b.slot(a); cur.update(id=(s['rec'] - 0x5006) // 38, a=a, y0=s['y'], x0=s['x'], agi=s['agi'], hp=s['hp'], by=b.m[0xc45c], bx=b.m[0xc45d], act=None)
        def act(kind):
            if not cur or cur['act']: return
            s = b.slot(cur['a']); cur.update(act=kind, y1=s['y'], x1=s['x'], w=b.m[cur['a'] + 0x15], h=b.m[cur['a'] + 0x16], by1=b.m[0xc45c], bx1=b.m[0xc45d])
        def cast():
            if b.m[0xc566] == 1: act('%04x' % b.r.HL)
        def hit():
            if b.m[0xc566] == 1 and b.r.B == 0: act('touch')
        def end():
            if cur: act('none'); turns.append(dict(cur)); cur.clear()
        b.hook(8, 0x41bb, lambda: None) if False else None
        b.p.hook_deregister(8, 0x41bb); b.p.hook_register(8, 0x41bb, lambda _: start(), None)
        b.p.hook_deregister(0, 0x359c); b.p.hook_register(0, 0x359c, lambda _: cast(), None)
        b.p.hook_deregister(0, 0x3636); b.p.hook_register(0, 0x3636, lambda _: end(), None)
        b.hook(0, 0x357b, hit)
        f = 0
        while f < frames and b.m[0xd586] == 3:
            for a in (0xc106, 0xc5f0): b.setw(a, 900)
            for a in b.monsters():
                if b.m[a]: b.setw(a + 0x19, LOW.get((b.w(a + 1) - 0x5006) // 38, b.w(a + 0x17)) if low else b.w(a + 0x17))
            if b.m[0xc566] == 0 and b.m[0xd58b] & 127 == 1 and rnd.random() < 1 / 13:
                if rnd.random() < .45: b.p.button(rnd.choice(('up', 'down', 'left', 'right')), rnd.randint(4, 30))
                else:
                    if stick:
                        q = b.slot(b.monsters()[rnd.randrange(b.m[0xc588])]); b.m[0xc45c] = q['y']; b.m[0xc45d] = max(8, q['x'] - 17)
                    b.p.button('a', 4)
            b.tick(1); b.frames += 1; f += 1
        out.write(json.dumps(dict(group=g['address'], kind=g['kind'], slot=g['slot'], frames=f, turns=turns, hits=[(k, dict(atk=x['atk'], rec=x['rec']), dict(df=y['df'], rec=y['rec'], el=y['el']), d, e) for k, x, y, d, e in b.hits])) + '\n')
        b.p.stop(save=False)
    except Exception as e:
        out.write(json.dumps(dict(group=g['address'], error=repr(e))) + '\n')
out.close(); print('part', part, 'done', len(jobs))
