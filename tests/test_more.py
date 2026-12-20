"""python test_more.py gear|wings|group5|percent|encounters|choice|undo|mp"""
import sys, collections
test = sys.argv[1]
if test == 'gear':
    from battle import *
    for name, flag in (('nothing', None), ("warrior's staff", 0xc134), ("warrior's cape", 0xc135)):
        b = Battle(0x46b5, setup=lambda s: (strong(s), flag and s.m.__setitem__(flag, 1))); ready(b); q = b.slot(0xc5d7); print('%-16s attack %d, defence %d' % (name, q['atk'], q['df'])); b.p.stop(save=False)
elif test == 'group5':
    import csv
    from battle import *
    from lab import DATA
    for g in csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8')):
        if len(g['ids'].split()) >= 5:
            b = Battle(int(g['address'][3:], 16), setup=strong); print(g['address'], g['monsters'], [(hex(a), b.w(a + 0x17), b.w(a + 0x19)) for a in b.monsters()], '| c588 %d c589 %d' % (b.m[0xc588], b.m[0xc589]), '| HP in each slot', [b.w(a + 0x19) for a in (0xc615, 0xc653, 0xc691, 0xc6cf)]); b.shot('group5.png'); b.p.stop(save=False); break
elif test == 'percent':
    from lab import Lab
    l = Lab('field.state')
    for a, v in ((0xc13a, 11), (0xc13b, 22), (0xc13c, 33), (0xc13d, 44)): l.m[a] = v
    l.setw(0xc13f, 5); l.press('start', 6, 80); l.shot('percent.png'); l.p.stop(save=False)
elif test == 'wings':
    from walk import *
    MOVE = sys.argv[2].split(',') if len(sys.argv) > 2 else ['right'] * 5
    for n in range(6):
        l = Walk(); g, w, h = grid(26); x, y = next((x, y) for y in range(40, h) for x in range(30, w - 3) if all(g[(y + j) * w + x + k] == 0 for j in (0, 1, 2) for k in (0, 1, 2))); l.goto(26, x, y, 'down'); log = []
        for k in range(6): l.m[0xc127 + k] = 1
        l.press('start', 6, 80); l.press('right', 6, 40); l.press('a', 6, 70)
        if n == 5: l.shot('wings.png')
        for k in range(n): l.press(MOVE[k], 6, 40)
        for k in range(4):
            l.press('a', 6, 60)
            if l.m[0xd586] != 4: break
        l.tick(900); print('wing %d -> map, x, y: %s, still owned: %d' % (n, l.where(), l.m[0xc127 + n])); l.p.stop(save=False)
elif test == 'encounters':
    from walk import *
    g, w, h = grid(26); x, y = next((x, y) for y in range(20, h) for x in range(20, w - 14) if all(g[(y + j) * w + x + k] == 0 for j in (0, 1) for k in range(12)))
    for badge in (0, 1):
        l = Walk(); began = []; new = []; l.hook(0, 0x12b9, lambda: began.append(1))
        for t in range(40):       # one tile before a battle: let it start and read the next countdown
            l.goto(26, x, y, 'right'); l.m[0xc133] = badge; l.m[0xd590] = 1; l.m[0xd82c] = t * 37 & 255; l.m[0xd82f] = 1; began.clear(); l.p.button('right', 10); l.tick(16); new += [l.m[0xd82f]] if began else []
        l.goto(26, x, y, 'right'); l.m[0xd590] = 1; l.m[0xd82f] = 200; l.p.button('right', 60); l.tick(80); print("with the warrior's badge:" if badge else 'without the badge:', 'next countdown', min(new), 'to', max(new), 'in', len(new), 'battles |', l.w(0xc144) // 8 - x, 'tiles walked, countdown down by', 200 - l.m[0xd82f]); l.p.stop(save=False)
elif test == 'choice':
    import random
    from battle import *
    c = collections.Counter()
    for seed in range(4):      # a monster that picks between two attacks; Brian waits a random time before each turn
        rnd = random.Random(seed); b = Battle(0x46b5, setup=strong); b.hook(0xf, 0x4387, lambda: c.update([b.r.A]))
        for t in range(60):
            if b.m[0xd586] != 3 or not ready(b): break
            for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
            b.setw(0xc106, 300); b.setw(0xc5f0, 300); b.m[0xc45c] = 100; b.m[0xc45d] = 120; b.run(rnd.randrange(300)); b.p.button('a', 6); b.run(60)
        b.p.stop(save=False)
    print('first attack chosen', c[1], 'times, second', c[2])
elif test == 'undo':
    from battle import *
    # cast a spell on Brian, then let it run out: does the stat come back to what it was?
    STAT = dict(attack=(0x1f, 0x37), defence=(0x1d, 0x36), agility=(0x1b, 0x35))
    import csv
    from lab import DATA
    rows = {r['name']: r for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}; presses = lambda n: tuple(rows[n]['presses'].split(' or ')[0].split(' + '))
    for name, stat, stop in [(n + lv, st, stop) for stop in (False, True) for n, st in (('power staff', 'attack'), ('spirit armor', 'defence'), ('evade', 'agility')) for lv in (' lv1', ' lv2')]:
        els = presses(name)
        off, timer = STAT[stat]; b = Battle(0x46b5, setup=strong); ready(b); base = b.w(0xc5d7 + off); seen = [base]; field = [b.w(a) for a in (0xc10c, 0xc10a, 0xc108)]
        for t in range(50):
            if b.m[0xd586] != 3: break
            for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
            b.setw(0xc106, 300); b.setw(0xc5f0, 300); b.setw(0xc102, 300); b.m[0xc45c] = 100; b.m[0xc45d] = 120; b.run(3)
            if len(seen) < 6 and b.m[0xc5d7 + timer] == 0: cast(b, *els)
            elif stop: cast(b, *presses('invalidity'))      # end it early instead of waiting
            else: b.p.button('a', 6); b.run(40)
            if not ready(b): break
            v = b.w(0xc5d7 + off)
            if v != seen[-1]: seen.append(v)
            if len(seen) >= 5: break
        after = [b.w(a) for a in (0xc10c, 0xc10a, 0xc108)]; print('%-17s %-18s %s over time: %s | saved stats changed: %s' % (name, 'ended early' if stop else 'left to run out', stat, seen, 'no' if after == field else (field, after))); b.p.stop(save=False)
elif test == 'mp':
    import io
    from battle import *
    SP = {'fire ball lv1': ('fire',), 'fire ball lv2': ('fire', 'fire'), 'wind cutter lv3': ('wind',) * 3, 'healing lv1': ('water', 'earth'), 'drain magic': None, 'extinction': None, 'compression': None, 'silence lv2': None, 'restriction lv2': None, 'slow enemy': None, 'power staff lv1': ('fire', 'earth'), 'magic barrier': None, 'soul searcher lv2': None, 'escape': None}
    import csv
    from lab import DATA
    rows = {r['name']: r for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}
    b = Battle(0x46b5, setup=strong); ready(b); b.m[0xc13b] = 0; o = snap(b); rnd = random.Random(3) if 'random' in globals() else __import__('random').Random(3); M = b.monsters(); CT = [0xc5d7] + M
    look = lambda: tuple(tuple(b.m[a + 0x30 + i] for i in range(13)) for a in CT)
    for name in SP:
        els = SP[name] or tuple(rows[name]['presses'].split(' or ')[0].split(' + ')); c = collections.Counter()
        for t in range(int(sys.argv[2]) if len(sys.argv) > 2 else 40):
            back(b, o, rnd); t0 = look(); h0 = len(b.hits); hp0 = [b.m[a] for a in M]; me = (b.w(0xc106), b.w(0xc102)); b.setw(0xc106, 100); b.setw(0xc5f0, 100); cast(b, *els)
            hits = sum(h[0] == 'spell' for h in b.hits[h0:]); marks = sum(x != y for x, y in zip(t0, look())); gone = sum(b.m[a] == 0 for a in M); c[('hits %d' % hits if hits else 'effects set %d' % marks if marks else 'monsters gone %d' % gone if gone else 'nothing seen', '%+d' % b.m[0xc13b])] += 1
        print('%-17s' % name, ', '.join('%s: counter %s (%d times)' % (k[0], k[1], v) for k, v in sorted(c.items())))
    b.p.stop(save=False)
