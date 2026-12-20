"""python test_battle.py escape|invalidity|rewards|kills|levelup|growth|defence|run|items"""
import collections, random, sys
from battle import *
test = sys.argv[1]
rnd = random.Random(7)
if test == 'escape':
    b = Battle(0x46b5, setup=strong); ready(b); o = snap(b); c = collections.Counter()
    for t in range(60):
        back(b, o, rnd); cast(b, 'water', 'wind', 'earth'); b.run(150); c[b.m[0xd586]] += 1
    print('escape, normal battle: state afterwards (1 = field, 3 = battle)', dict(c))
    b.p.stop(save=False); b = Battle(0x4575, setup=lambda s: (strong(s), s.m.__setitem__(0xd318, 5))); ready(b); o = snap(b); c = collections.Counter()
    for t in range(30): back(b, o, rnd); cast(b, 'water', 'wind', 'earth'); b.run(150); c[b.m[0xd586]] += 1
    print('escape, scripted battle 5:', dict(c))
elif test == 'invalidity':
    b = Battle(0x46b5, setup=strong); ready(b); cast(b, 'fire', 'earth'); ready(b); cast(b, 'earth', 'water'); ready(b); o = snap(b); T = lambda: [b.m[0xc5d7 + 0x30 + i] for i in range(13)]; c = collections.Counter(); print('timers before', T(), 'attack, defence', b.w(0xc5f6), b.w(0xc5f4))
    for t in range(40): back(b, o, rnd); cast(b, 'water', 'fire', 'wind'); c[tuple(T())] += 1
    print('after invalidity', dict(c)); b.run(400); print('after the next turns', T(), b.w(0xc5f6), b.w(0xc5f4))
elif test == 'rewards':
    b = Battle(0x46b5, setup=lambda s: (strong(s), s.m.__setitem__(0xc141, 60))); ready(b); M = b.monsters(); rec = [(b.w(a + 0x22), b.m[a + 0x24]) for a in M]; o = snap(b); c = collections.Counter(); ex = collections.Counter()
    for t in range(160):
        back(b, o, rnd)
        for a in M: b.setw(a + 0x19, 1)
        e0 = b.w(0xc13f); n0 = b.m[0xc112]; cast(b, 'fire', 'wind', 'earth'); b.run(200); ex[b.w(0xc13f) - e0] += 1; c[tuple(b.m[0xc113 + i] for i in range(n0, b.m[0xc112]))] += 1
    print('monsters (exp, item)', rec, '| exp gained', dict(ex), '| items gained', dict(c))
elif test == 'levelup':
    b = Battle(0x46b5, setup=lambda s: (strong(s), s.m.__setitem__(0xc141, 0))); ready(b); M = b.monsters(); o = snap(b)
    for a in M: b.setw(a + 0x19, 1); b.setw(a + 0x22, 40)
    print('level', b.m[0xc141], 'exp', b.w(0xc13f), 'elements', [b.m[0xc10e + i] for i in range(4)]); cast(b, 'fire', 'wind', 'earth'); b.run(60); print('level', b.m[0xc141], 'exp', b.w(0xc13f), 'reward flag c585', b.m[0xc585])
    for k in range(40): b.run(30); b.press('a', 4, 10)
    print('after choosing', [b.m[0xc10e + i] for i in range(4)], b.info())
elif test == 'defence':
    tot = turns = passed = plus = 0
    b = Battle(0x46b5, setup=lambda s: [s.setw(a, 320) for a in (0xc104, 0xc106, 0xc100)] + [s.setw(0xc102, 50), s.setw(0xc10a, 15)])
    ready(b); d0 = b.w(0xc10a); c0 = b.m[0xc13d]; carry = b.m[0xd56d]; res = []
    for t in range(60):
        for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
        b.setw(0xc106, 320); b.setw(0xc5f0, 320); q = b.slot(b.monsters()[t % b.m[0xc588]]); b.m[0xc45c] = max(30, min(110, q['y'])); b.m[0xc45d] = min(130, q['x'] + 40); b.run(3)
        h0 = len(b.hits); mp = b.w(0xc102); b.p.button('a', 6); n = 0
        while b.m[0xc566] == 0 and n < 90: b.run(1); n += 1
        passed += b.m[0xc566] == 1; plus += b.w(0xc102) - mp == 1; ready(b); turns += 1
        dm = sum(h[3] for h in b.hits[h0:] if h[2]['el'] == 5); tot += dm
        if dm: res.append((dm, (b.w(0xc10a) - d0) * 100 + b.m[0xc13d] - c0, 3 * ((tot + carry) // 20)))
    print('turns', turns, 'A passed the turn', passed, 'A gave exactly 1 MP', plus, '| damage', tot, 'defence', d0, '->', b.w(0xc10a), 'counter', b.m[0xc13d]); print('(damage, defence points gained so far, predicted):', res[:40]); print('all equal:', all(x[1] == x[2] for x in res))
elif test == 'run':
    for name, grp, num in (('random', 0x46b5, 0), ('scripted 5', 0x4575, 5)):
        for d in ('left', 'right', 'up', 'down'):
            b = Battle(grp, setup=lambda s: (strong(s), s.setw(0xc108, 250), s.m.__setitem__(0xd318, num))); ready(b)
            y0, x0 = b.m[0xc45c], b.m[0xc45d]; b.p.button(d, 240); b.run(250); ab = b.m[0xc5ab]
            if (name, d) == ('random', 'right'):
                for _ in range(70):
                    b.run(1)
                    if b.m[0xc001]: break
                b.shot('flee.png')
            pos = (b.m[0xc45c], b.m[0xc45d]); mp = b.w(0xc102); b.p.button('a', 6); b.run(200)
            print(name, d, 'from', (y0, x0), 'to', pos, 'c5ab', ab, '->', {0: 'loading map', 1: 'back on the map', 3: 'still in battle'}.get(b.m[0xd586], b.m[0xd586]), 'map', b.w(0xc142), 'MP change', b.w(0xc102) - mp); b.p.stop(save=False)
    sys.exit()
elif test == 'items':
    N = {1: 'spirit light', 2: 'fresh bread', 3: 'honey bread', 4: 'healing potion', 5: "dragon's potion", 6: 'dew drop', 7: 'mint leaves', 8: 'heroes drink', 9: 'secret potion', 10: 'silent flute', 11: "celine's bell", 12: 'replica', 13: "giant's shoes", 14: 'silver amulet', 15: 'golden amulet'}
    b = Battle(0x46b5, setup=lambda s: (strong(s), [s.setw(a, 450) for a in (0xc100, 0xc104)], [s.setw(a, 20) for a in (0xc102, 0xc106)], [s.m.__setitem__(0xc113 + i, 2) for i in range(3)], s.m.__setitem__(0xc112, 3)))
    ready(b); o = snap(b); T = lambda a: [b.m[a + 0x30 + i] for i in range(13)]; M = b.monsters()
    for it in N:
        res = collections.Counter()
        for t in range(2 if it < 10 else 14):
            back(b, o, rnd); b.m[0xc113] = it; b.m[0xc112] = 1; b.m[0xc114] = b.m[0xc115] = 0; h0, m0 = b.w(0xc106), b.w(0xc102); t0 = [T(a) for a in [0xc5d7] + M]; b.press('start', 6, 60); b.press('a', 6, 30); b.run(30); f = 0
            while (b.m[0xcb27] == 0 or f < 150) and b.m[0xd586] == 3 and f < 900: b.run(1); f += 1
            ch = ['%s%02x' % ('you ' if i == 0 else 'enemy ', 0x30 + k) for i, a in enumerate([0xc5d7] + M) for k, (x, y) in enumerate(zip(t0[i], T(a))) if x != y]
            res[(b.w(0xc106) - h0 if it < 10 else 0, b.w(0xc102) - m0 if it < 10 else 0, tuple(sorted(set(ch))), 'left battle' if b.m[0xd586] != 3 else '', 'bag %d' % b.m[0xc112])] += 1
        print('%-15s (HP, MP, effects): %s' % (N[it], dict(res)))
elif test == 'kills':
    for grp in (0x4645, 0x46b5, 0x46cd):
        b = Battle(grp, setup=lambda s: (strong(s), s.m.__setitem__(0xc141, 60))); rolls = []; b.hook(0xf, 0x56c6, lambda: rolls.append(1)); ready(b); M = b.monsters(); ex = [b.w(a + 0x22) for a in M]; log = []
        for a in M:
            if b.m[0xd586] != 3: break
            ready(b)
            for q in M: b.setw(q + 0x19, 1 if q == a else 900)
            e0 = b.w(0xc13f); r0 = len(rolls); cast(b, 'fire', 'wind', 'earth'); b.run(90); log.append((b.w(0xc13f) - e0, len(rolls) - r0)); 
        print('group %04x exp values' % grp, ex, '| (exp gained, item rolls) at each single kill', log); b.p.stop(save=False)
    sys.exit()
elif test == 'growth':
    b = Battle(0x46b5, setup=lambda s: [s.setw(a, 320) for a in (0xc104, 0xc106, 0xc100)] + [s.setw(0xc102, 100)] + [s.m.__setitem__(0xc10e + i, 30) for i in range(4)]); C = lambda: dict(zip(('hp', 'mp', 'agi', 'def'), [b.m[0xc13a + i] for i in range(4)])); ready(b)
    def heal():
        for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
        b.setw(0xc106, 320); b.setw(0xc5f0, 320)
    heal(); c0 = C(); cast(b, 'fire'); print('damage spell that hits', c0, '->', C()); ready(b); heal(); c0 = C(); cast(b, 'fire', 'fire', 'fire'); print('3 fire balls', c0, '->', C()); ready(b); heal(); c0 = C(); cast(b, 'water', 'earth'); print('healing', c0, '->', C()); ready(b); heal(); c0 = C(); cast(b, 'fire', 'earth'); print('power staff', c0, '->', C()); ready(b); heal(); c0 = C(); cast(b, 'earth'); print('rock', c0, '->', C(), [(h[0], h[3]) for h in b.hits[-2:]])
    for k in range(3):
        ready(b); heal(); a = b.monsters()[0]; g = b.slot(a); b.m[0xc45c] = g['y']; b.m[0xc45d] = g['x'] + b.m[a + 0x15] + 1; b.m[0xc460] = 2; b.run(4); b.p.button('left', 3); b.run(12); c0 = C(); h0 = len(b.hits); b.p.button('a', 6); b.run(90); print('staff try', c0, '->', C(), [(h[0], h[1]['el'], h[3]) for h in b.hits[h0:]])
    ready(b); heal(); b.m[0xc45c] = 80; b.m[0xc45d] = 150; mp = b.w(0xc102); b.p.button('a', 6); b.run(30); print('A with nothing in reach: MP', mp, '->', b.w(0xc102))
b.p.stop(save=False)
