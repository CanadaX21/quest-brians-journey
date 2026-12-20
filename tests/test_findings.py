"""Rules that were read in the code, tried in the game: python test_findings.py drops | vampire | zero | compression | agility | confusion | extinction | frozen | bosses | rock3 | avalanche | first_left | reset | empty_saves"""
import collections, random, sys
from battle import *
BRIAN = 0xc5d7; HARES, BATS, TWO = 0x4669, 0x46cd, 0x46b5; rnd = random.Random(1); test = sys.argv[1]
def top_up(b, mhp=900):
    for a in b.monsters(): b.setw(a + 0x17, 999); b.setw(a + 0x19, mhp)
    b.setw(0xc106, 300); b.setw(0xc5f0, 300); b.setw(0xc102, 200)
def staff(b, k=0):
    q = b.slot(b.monsters()[k]); place(b, q['y'], q['x'] + 17); b.m[0xc460] = 2; b.run(4); b.p.button('left', 3); b.run(12); b.p.button('a', 6)
if test == 'drops':          # which monster's item drops, by the size of the group
    for group, n in ((TWO, None), (HARES, 3), (0x47a9, 3)):
        seen = collections.Counter(); b = Battle(group, setup=strong); ready(b); o = snap(b); rolls = [0]
        b.hook(0xf, 0x56cc, lambda: rolls.__setitem__(0, rolls[0] + 1)); b.hook(0xf, 0x56e0, lambda: seen.update([b.r.C]))
        for t in range(160):
            back(b, o, rnd)
            for a in b.monsters(): b.setw(a + 0x19, 1); b.setw(a + 0x1d, 1)
            cast(b, 'fire'); b.run(20)
        print('group of %d: %d kills that could drop, item taken from monster number %s (0 = first)' % (b.m[0xc588], rolls[0], dict(sorted(seen.items())))); b.p.stop(save=False)
elif test == 'vampire':      # how much a staff hit heals
    b = Battle(TWO, setup=strong); out = []
    for t in range(14):
        if not ready(b): break
        top_up(b); b.setw(0xc106, 100); b.setw(0xc5f0, 100); b.m[BRIAN + 0x39] = 9; n = len(b.hits)
        for a in b.monsters(): b.setw(a + 0x1d, rnd.choice((5, 60, 110)))
        staff(b, t % b.m[0xc588]); h0 = b.w(0xc5f0); f = 0
        while (len(b.hits) == n or b.w(0xc5f0) == h0) and f < 90: b.run(1); f += 1
        if len(b.hits) > n and b.hits[n][0] == 'staff': out.append((b.hits[n][3], b.w(0xc5f0) - h0))
    print('staff damage -> HP back:', out); print('always damage // 8, at least 1:', all(h == max(1, d // 8) for d, h in out), len(out)); b.p.stop(save=False)
elif test == 'zero':         # a spell whose damage equals the defence
    b = Battle(TWO, setup=strong); out = collections.Counter(); pre = []; b.hook(0xf, 0x55e2, lambda: pre.append(b.bc())); ready(b); o = snap(b); usual = []
    for t in range(240):
        back(b, o, rnd); top_up(b); n = len(b.hits); k = len(pre); df = usual[t % len(usual)] if t > 9 else 1      # first see what the spell does, then set the defence to that
        for a in b.monsters(): b.setw(a + 0x1d, df)
        hp = [b.w(a + 0x19) for a in b.monsters()]; cast(b, 'fire'); lost = sum(h - b.w(a + 0x19) for h, a in zip(hp, b.monsters()))
        if t < 10: usual += pre[k:]
        elif len(pre) > k: d = pre[k]; out['before %s defence' % ('below' if d < df else 'equal to' if d == df else 'above'), 'lost %s' % (lost if lost < 2 else '2 or more')] += 1
    print(dict(out)); b.p.stop(save=False)
elif test == 'compression':  # does the attack come back when the timer ends?
    b = Battle(TWO, setup=strong); ready(b); o = snap(b); mon = b.monsters()[0]; done = False
    for t in range(150):
        back(b, o, rnd); top_up(b); atk = b.w(mon + 0x1f); cast(b, 'fire', 'fire', 'wind'); hit = [a for a in b.monsters() if b.m[a + 0x34]]
        if hit: mon = hit[0]; break
    else: hit = None
    print('cast', t + 1, 'times; timer', b.m[mon + 0x34], 'attack', atk, '->', b.w(mon + 0x1f)); log = []
    for t in range(14):
        if not ready(b): break
        top_up(b); log.append((b.m[mon + 0x34], b.w(mon + 0x1f))); place(b, 100, 130); b.press('a', 6, 60)
    print('(timer, attack) each turn:', log); b.p.stop(save=False)
elif test == 'agility':      # evade and wind walk together
    for first in ('both', 'evade only', 'wind walk only'):
        b = Battle(TWO, setup=strong); ready(b); log = []; casts = [('wind', 'wind', 'earth')] if first == 'evade only' else []
        import csv
        from lab import DATA
        SP = {r['name']: r['presses'].split(' or ')[0].split(' + ') for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}; todo = dict(both=['evade', 'wind walk'], **{'evade only': ['evade'], 'wind walk only': ['wind walk']})[first]; start = b.w(BRIAN + 0x1b)
        key = lambda n: next(v for k, v in SP.items() if k.startswith(n))
        for n, i in [(n, dict(evade=5, **{'wind walk': 10})[n]) for n in todo]:
            for _ in range(12):
                ready(b); top_up(b); cast(b, *key(n))
                if b.m[BRIAN + 0x30 + i]: break
        for t in range(16):
            if not ready(b): break
            top_up(b); log.append((b.m[BRIAN + 0x35], b.m[BRIAN + 0x3a], b.w(BRIAN + 0x1b))); place(b, 100, 130); b.press('a', 6, 60)
            if len(log) > 2 and not log[-1][0] and not log[-1][1]: break
        print(first, 'normal agility', start, '(evade timer, wind walk timer, agility):', log); b.p.stop(save=False)
elif test == 'confusion':    # MP back from an attack of several hits
    b = Battle(0x475d, setup=strong); out = []      # goblins
    import csv
    from lab import DATA
    G = list(csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8'))); M = {m['id']: m for m in csv.DictReader(open(DATA / 'monsters.csv', encoding='utf-8'))}; b.p.stop(save=False)
    multi = [g for g in G if g['kind'] != 'scripted' and any('lv2' in M[i]['attack_1'] or 'lv3' in M[i]['attack_1'] for i in g['ids'].split())][:4]
    for g in multi:
        b = Battle(int(g['address'][3:], 16), setup=strong)
        for t in range(10):
            if not ready(b): break
            top_up(b); b.setw(0xc102, 10); b.setw(0xc100, 999); b.m[BRIAN + 0x3c] = 9; hp, mp, n = b.w(0xc5f0), b.w(0xc102), len(b.hits); place(b, 100, 110); b.press('a', 6, 30); ready(b); h = [x[3] for x in b.hits[n:] if x[0] == 'monster spell']
            if h: out.append((h, 'HP lost', hp - b.w(0xc5f0), 'MP gained', b.w(0xc102) - mp, 'if every hit added the total so far', sum(sum(h[:i + 1]) for i in range(len(h)))))
        b.p.stop(save=False)
    for x in sorted(out, key=lambda x: -len(x[0]))[:10]: print(*x)
elif test == 'extinction':   # the number shown
    b = Battle(TWO, setup=strong); ready(b); o = snap(b)
    for t in range(200):
        back(b, o, rnd); top_up(b, 99); b.press('b', 6, 34)
        for e in ('fire', 'wind', 'water'): b.press(KEY[e], 6, 34)
        b.p.button('a', 6); gone = False
        for f in range(500):
            b.run(1)
            if len(b.monsters()) < 2 or any(b.m[a] == 0 or b.w(a + 0x19) == 0 for a in b.monsters()): gone = True; break
        if gone: break
    print('worked' if gone else 'never worked', 'after', t + 1, 'tries')
    for f in range(8): b.shot('extinction_%d.png' % f); b.run(5)
    b.p.stop(save=False)
elif test == 'frozen':       # do other timers stand still while a monster is restricted?
    b = Battle(TWO, setup=strong); ready(b); mon = b.monsters()[0]; b.m[mon + 0x30] = 3; b.m[mon + 0x33] = 6; log = []
    for t in range(9):
        if not ready(b): break
        top_up(b); log.append((b.m[mon + 0x30], b.m[mon + 0x33])); place(b, 100, 130); b.press('a', 6, 60)
    print('(restriction, weakness) each turn:', log); b.p.stop(save=False)
elif test == 'bosses':       # how many parts of the dragon and Mammon take part
    import csv
    from lab import DATA
    for g in csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8')):
        if g['kind'] != 'scripted' or len(g['ids'].split()) < 2: continue
        b = Battle(int(g['address'][3:], 16), setup=lambda s: (strong(s), s.m.__setitem__(0xd318, int(g['slot'])))); b.run(5); r = ready(b); a = b.monsters()[0]; print('scripted battle', g['slot'], g['monsters'], '| ready', r, '| monsters counted', b.m[0xc588], '| HP of the first', b.w(a + 0x19)); n = len(b.turns)
        for t in range(3):
            if not ready(b): break
            top_up(b); place(b, 100, 110); b.press('a', 6, 60)
        print('   who acted:', [x[0] + (' %04x' % x[1] if x[0] == 'monster' else '') for x in b.turns[n:]]); b.p.stop(save=False)
elif test == 'rock3':        # rock lv3 ends the turn twice: the distance walked counts double for agility
    for name, els in (('rock lv2', ('earth', 'earth')), ('rock lv3', ('earth', 'earth', 'earth'))):
        b = Battle(TWO, setup=strong); ready(b); top_up(b); b.m[0xc13c] = 0; y = b.m[0xc45c]; b.p.button('up', 16); b.run(30); walked = abs(b.m[0xc45c] - y); cast(b, *els); ready(b); print(name, 'walked', walked, 'pixels, agility counter', b.m[0xc13c], 'turn ended', sum(1 for t in b.turns if t[0] == 'brian'), 'times'); b.p.stop(save=False)
elif test == 'avalanche':    # damage by distance, against other strong spells
    import csv
    from lab import DATA
    SP = {r['name']: r['presses'].split(' or ')[0].split(' + ') for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}; b = Battle(TWO, setup=strong); ready(b); o = snap(b)
    for name in ('avalanche', 'wind cutter lv3', 'fire ball lv3', 'rock shower', 'magma ball'):
        for dist in (24, 48, 80):
            got = []
            for t in range(8):
                back(b, o, rnd); top_up(b, 9000); b.setw(b.monsters()[0] + 0x17, 9999); one, two = b.monsters()[:2]; q = b.slot(one); b.m[two + 3], b.m[two + 4] = 120, 8; place(b, q['y'], q['x'] + dist); b.run(3); n = len(b.hits); cast(b, *SP[name]); h = [h for h in b.hits[n:] if (h[2]['y'], h[2]['x']) == (q['y'], q['x'])]; got.append((len(h), sum(x[3] for x in h)))
            print('%-16s %2d pixels from one monster: hits %s, damage in all %s' % (name, dist, [g[0] for g in got], [g[1] for g in got]))
    b.p.stop(save=False)
elif test == 'first_left':   # the first fire ball flies left whatever way Brian faces
    b = Battle(TWO, setup=strong); ready(b); top_up(b); q = b.slot(b.monsters()[0])
    for x in (12, 80):
        ready(b); top_up(b); n = len(b.hits); place(b, 100, x); b.run(2); b.press('b', 6, 34); b.press(KEY['fire'], 6, 34); b.p.button('a', 6); track = []
        for f in range(90):
            b.run(1)
            if b.m[0xcb27] == 0 and b.m[0xcb32] > 1: track.append(b.m[0xcb32 + 9])
        print('Brian at x', x, '| monster at x', q['x'], '| fire ball x:', track[:14], '| hits', len(b.hits) - n)
    b.p.stop(save=False)
elif test == 'reset':        # A + B + Select + Start restarts the game
    l = Lab('field.state'); print('before: state', l.m[0xd586], 'map', l.w(0xc142)); [l.p.button_press(k) for k in ('a', 'b', 'select', 'start')]; l.tick(10); [l.p.button_release(k) for k in ('a', 'b', 'select', 'start')]; l.tick(60); print('after: state', l.m[0xd586], '(5 is the title screen), step', l.m[0xd51a], 'map', l.w(0xc142)); l.p.stop(save=False)
elif test == 'empty_saves':  # does a save memory full of zeros count as three valid saves?
    import io as _io
    from pyboy import PyBoy
    from lab import COPY
    for fill in (0, 0xff):
        p = PyBoy(COPY, window='null', sound_emulated=False, cgb=True, log_level='ERROR', ram_file=_io.BytesIO(bytes([fill]) * 0x2000)); p.set_emulation_speed(0); p.tick(300, False, False); print('save memory full of %02x: valid slots' % fill, [p.memory[0xc456 + i] for i in range(3)], '| game state', p.memory[0xd586]); p.stop(save=False)
