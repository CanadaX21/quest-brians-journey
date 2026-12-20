"""Check claims from players' guides: python test_guides.py hut | hits | staff | levels | bomb [part parts]"""
import collections, csv, sys
test = sys.argv[1]
if test == 'hut':        # a spirit in Bart's hut that has no entry in the game's own table
    from walk import *
    l = Walk(); done = False
    for x, y, d, n in sorted(starts(11, 0x60, (0x80,)), key=lambda q: q[3])[:8]:
        for extra in (-2, 6):
            l.goto(11, x, y, d); before = [l.m[0xc100 + i] for i in range(0x356)]; e0 = sum(l.m[0xc10e + k] for k in range(4)); l.p.button(d, 8 * n + extra); l.tick(8 * n + extra + 10)
            for _ in range(40): l.press('a', 4, 26)
            if sum(l.m[0xc10e + k] for k in range(4)) == e0 + 1: done = True; break
        if done: break
    print('spirit in the hut collected:', done, '| saved bytes that changed:', ['%04x: %02x>%02x' % (0xc100 + i, b, l.m[0xc100 + i]) for i, b in enumerate(before) if b != l.m[0xc100 + i]]); l.p.stop(save=False)
elif test == 'hits':     # does being hit by a monster raise max HP?
    from battle import *
    c = collections.defaultdict(collections.Counter)
    for grp in (0x4645, 0x46cd, 0x46b5):
        b = Battle(grp, setup=lambda s: [s.setw(a, 320) for a in (0xc104, 0xc106, 0xc100)] + [s.setw(0xc102, 50), s.setw(0xc10a, 15)])
        for t in range(40):
            if not ready(b): break
            for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
            b.setw(0xc106, 320); b.setw(0xc5f0, 320); q = b.slot(b.monsters()[t % b.m[0xc588]]); b.m[0xc45c] = max(30, min(110, q['y'])); b.m[0xc45d] = min(130, q['x'] + 24); b.run(3); b.m[0xc13a] = 0; b.p.button('a', 6); b.run(60); b.m[0xc13a] = 0; h0 = len(b.hits); ready(b)
            got = [h for h in b.hits[h0:] if h[2]['el'] == 5]
            if got: c[' + '.join(sorted('physical' if h[0] == 'staff' else 'spell' for h in got))[:60]][b.m[0xc13a]] += 1
        b.p.stop(save=False)
    for k, v in c.items(): print('monster hits Brian (%s): HP counter moved by %s' % (k, dict(v)))
elif test == 'bomb':     # wind bomb from many places around one large enemy
    import random
    from battle import *
    from lab import DATA
    part, parts = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1); els = tuple({r['name']: r for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}['wind bomb']['presses'].split(' or ')[0].split(' + '))
    b = Battle(0x45ad, setup=lambda s: (strong(s), s.m.__setitem__(0xd318, 10))); ready(b); a = b.monsters()[0]; q = b.slot(a); o = snap(b); rnd = random.Random(1); spots = [(y, x) for y in range(26, 126, 10) for x in range(18, 142, 8)]
    for n, (y, x) in enumerate(spots):
        if n % parts != part: continue
        back(b, o, rnd); b.setw(a + 0x17, 9000); b.setw(a + 0x19, 9000); b.m[0xc45c] = y; b.m[0xc45d] = x; b.run(2); h0 = len(b.hits); cast(b, *els); got = [h[3] for h in b.hits[h0:] if h[0] == 'spell']; print('bomb', y - q['y'], x - q['x'], len(got), sum(got))
    print('enemy at', q['y'], q['x'], 'size', b.m[a + 0x15], b.m[a + 0x16]); b.p.stop(save=False)
elif test == 'staff':    # what a staff hit by Brian gives back
    from battle import *
    b = Battle(0x46b5, setup=lambda s: [s.setw(a, 320) for a in (0xc104, 0xc106, 0xc100)] + [s.setw(0xc102, 50)]); c = collections.Counter()
    for t in range(12):
        ready(b); a = b.monsters()[t % b.m[0xc588]]
        for m in b.monsters(): b.setw(m + 0x17, 900); b.setw(m + 0x19, 900)
        g = b.slot(a); b.m[0xc45c] = g['y']; b.m[0xc45d] = g['x'] + b.m[a + 0x15] + 1; b.m[0xc460] = 2; b.run(4); b.p.button('left', 3); b.run(12); mp = b.w(0xc102); hp = b.m[0xc13a]; h0 = len(b.hits); b.p.button('a', 6); n = 0
        while b.m[0xc566] == 0 and n < 90: b.run(1); n += 1
        c['%d staff hit: MP %+d, HP counter %+d' % (sum(h[0] == 'staff' and h[1]['el'] == 5 for h in b.hits[h0:]), b.w(0xc102) - mp, (b.m[0xc13a] - hp) % 100)] += 1
    print(dict(c)); b.p.stop(save=False)
elif test == 'levels':   # press each spell with exactly the levels in spells.csv, then with each of them one lower. Every accepted press costs 1 MP
    import random
    from battle import *
    from lab import DATA
    b = Battle(0x46b5, setup=strong); ready(b); o = snap(b); rnd = random.Random(1); ok = 0; bad = []; some = []; EL = ('fire', 'wind', 'water', 'earth')
    def accepted(levels, els):
        back(b, o, rnd); mp = b.w(0xc102)
        for i, v in enumerate(levels): b.m[0xc10e + i] = v
        b.press('b', 6, 34); [b.press(KEY[e], 6, 34) for e in els]; b.p.button('a', 6); b.run(40); return mp - b.w(0xc102)
    for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8')):
        if r['use'] == 'outside battle': continue
        need = [int(r[e + '_level'] or 0) for e in EL]; orders = [o.split(' + ') for o in r['presses'].split(' or ')]; full = [accepted(need, els) == len(els) for els in orders]; short = [accepted([v - (i == k) for i, v in enumerate(need)], els) == len(els) for els in orders for k in range(4) if need[k] > 0]
        if any(full) and not any(short): ok += 1
        else: bad.append((r['name'], need, full, short))
        if not all(full): some.append((r['name'], [' + '.join(e) for e, f in zip(orders, full) if not f]))
    print('spells accepted at exactly the listed levels and refused one level below:', ok, 'of', ok + len(bad), bad, '| orders that need more:', some); b.p.stop(save=False)
