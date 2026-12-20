"""python test_rest.py lottery | mailbox | limits | enemyspells [part parts]"""
import collections, csv, random, sys
test = sys.argv[1]; part, parts = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1)
if test == 'lottery':      # let the pigeon come at random moments, 60 times for each prize
    from walk import *
    l = Walk(); g, w, h = grid(26); x, y = next((x, y) for y in range(20, h) for x in range(20, w - 14) if all(g[(y + j) * w + x + k] == 0 for j in (0, 1) for k in range(6))); rnd = random.Random(part); PRIZE = [r['prize'] for r in R('lottery')]; wrong = []
    l.hook(0x11, 0x5b6c, lambda: seen.append(l.m[0xd522]))
    for k in range(10):
        if k % parts != part: continue
        won = 0
        for t in range(60):
            l.goto(26, x, y, 'right'); l.m[0xd590] = 0; l.m[0xc137] = 1; l.m[0xc139] = 1; l.m[0xc455] = k; l.m[0xc112] = 0; seen = []
            for i in range(10): l.m[0xc12d + i] = 0
            l.m[0xd522] = rnd.randrange(256); l.p.button('right', 20); n = 0
            while l.m[0xc137] == 1 and n < 900: l.tick(1); n += 1
            r = l.m[0xc137] == 3; won += r
            if not seen or r != (seen[0] > 0 and seen[0] % (k + 1) == 0): wrong.append((k, seen, l.m[0xc137]))
        print('%-16s won %2d of 60, expected %.0f' % (PRIZE[k], won, 60 * sum(1 for v in range(1, 256) if v % (k + 1) == 0) / 256))
    print('draws that do not follow "counter is a multiple of the odds, and not 0":', wrong[:4], len(wrong)); l.p.stop(save=False)
elif test == 'mailbox':    # collect every prize
    from walk import *
    from route import next_to
    l = Walk(); g, w, h = grid(15); spots = {}; [spots.update(next_to(15, i % w, i // w)) for i, v in enumerate(g) if v == 0x8f]; p, (d, n) = next(iter(spots.items())); print('read it from', spots); KEY = {x['name']: int(x['number'], 16) for x in R('items')}
    for k, r in enumerate(R('lottery')):
        l.goto(15, *p, d); l.m[0xc137] = 3; l.m[0xc455] = k; l.m[0xc112] = 0
        for j in range(10): l.m[0xc12d + j] = 0
        l.press(d, 2, 10)
        for _ in range(12): l.press('a', 4, 20)
        num = KEY[r['prize']]; got = (l.m[0xc112] == 1 and l.m[0xc113] == num) if num < 0x10 else l.m[0xc127 + num - 0x10] == 1; print('%-16s %s, waiting prize now %d' % (r['prize'], 'received' if got else 'NOT received', l.m[0xc137]))
    l.p.stop(save=False)
elif test == 'limits':     # push each stat past its limit
    from battle import *
    for what, addr, top, count in (('max HP', 0xc104, 499, 0xc13a), ('max MP', 0xc100, 499, 0xc13b), ('defence', 0xc10a, 256, 0xc13d)):
        b = Battle(0x46b5, setup=lambda s: (strong(s), s.setw(addr, top - 2), s.m.__setitem__(0xc102, 1))); log = [b.w(addr)]
        for t in range(14):
            if not ready(b): break
            for a in b.monsters(): b.setw(a + 0x17, 900); b.setw(a + 0x19, 900)
            b.m[count] = 99; b.setw(0xc106, 300); b.setw(0xc5f0, 300); b.setw(0xc102, 200); q = b.slot(b.monsters()[t % b.m[0xc588]])
            if what == 'max HP': place(b, q['y'], q['x'] + 17); b.m[0xc460] = 2; b.run(4); b.p.button('left', 3); b.run(12); b.press('a', 6, 60)
            elif what == 'max MP': place(b, 100, 120); b.run(2); cast(b, 'fire')
            else: place(b, q['y'], min(130, q['x'] + 24)); b.run(2); b.m[0xd56d] = 250; b.press('a', 6, 60)
            ready(b); v = b.w(addr)
            if v != log[-1]: log.append(v)
        print('%-8s %s, stays at %d' % (what, log, b.w(addr))); b.p.stop(save=False)
    log = []
    for v in (253, 254, 255):      # one walk of 16 pixels with the counter just below 100
        b = Battle(0x46b5, setup=lambda s: (strong(s), s.setw(0xc108, v))); ready(b); b.m[0xc13c] = 98; b.p.button('up', 16); b.run(30); b.press('a', 6, 30); log.append('%d -> %d' % (v, b.w(0xc108))); b.p.stop(save=False)
    print('agility ', log)
elif test == 'enemyspells':      # what each monster's status spells do to Brian or to itself
    from battle import *
    from lab import DATA
    MON = list(csv.DictReader(open(DATA / 'monsters.csv', encoding='utf-8'))); SP = {r['name']: r for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}; G = list(csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8'))); TIMER = ['restriction', 'silence', 'slow enemy', 'weakness', 'compression', 'evade', 'spirit armor', 'power staff', 'soul searcher', "vampire's touch", 'wind walk', 'magic barrier', 'confusion']
    status = lambda n: n in SP and not SP[n]['effect'].startswith('damage'); jobs = {}
    for m in MON:
        for n in (m['attack_1'], m['attack_2']):
            if status(n) and n not in jobs: g = next((g for g in G if m['id'] in g['ids'].split()), None); jobs[n] = (m, g)
    for k, (n, (m, g)) in enumerate(sorted(jobs.items())):
        if k % parts != part or not g: continue
        b = Battle(int(g['address'][3:], 16), setup=lambda s: (strong(s), s.m.__setitem__(0xd318, int(g['slot']) if g['kind'] == 'scripted' else 0))); seen = collections.Counter(); rec = int(SP[n]['record'][3:], 16) + 6; casts = 0
        T = lambda a: [b.m[a + 0x30 + i] for i in range(13)]; S = lambda a: (b.w(a + 0x1b), b.w(a + 0x1d), b.w(a + 0x1f))
        for t in range(60):
            if b.m[0xd586] != 3 or not ready(b): break
            M = b.monsters(); fit = [0xc5d7] + M
            for a in M: b.setw(a + 0x17, 900); b.setw(a + 0x19, 450)
            b.setw(0xc106, 300); b.setw(0xc5f0, 300); b.setw(0xc102, 200)
            for a in fit:
                for i in range(13): b.m[a + 0x30 + i] = 0
            q = b.slot(M[t % len(M)]); place(b, max(30, min(110, q['y'])), min(130, q['x'] + 24)); b.run(2); before = {a: (T(a), S(a)) for a in fit}; mp, hps = b.w(0xc102), {a: b.w(a + 0x19) for a in M}; c0 = len(b.casts); b.p.button('a', 6); b.run(60); ready(b)
            if not any(c[0] in (rec - 6, rec) for c in b.casts[c0:]): continue
            casts += 1; ch = []
            for a in fit:
                if b.w(a + 0x19) == 0: continue
                who = 'Brian' if a == 0xc5d7 else 'itself'
                for i, (x, y) in enumerate(zip(before[a][0], T(a))):
                    if y and not x: ch.append('%s: %s' % (who, TIMER[i]))
                if a != 0xc5d7 and b.w(a + 0x19) > hps[a]: ch.append('itself: healed')
            if b.w(0xc102) < mp: ch.append('Brian: MP down')
            seen[', '.join(sorted(set(ch))) or 'nothing'] += 1
        print('%-18s cast by %-14s %2d times: %s' % (n, m['name'], casts, dict(seen))); b.p.stop(save=False)
