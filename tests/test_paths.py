"""Where spells and boss attacks go, frame by frame, and two things outside battle: python test_paths.py spells [PART PARTS] | walk | bosses [PART PARTS] | vibrato | title"""
import collections, csv, io, sys
from battle import *
from lab import COPY, DATA
test = sys.argv[1]; part, parts = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1)
TWO, BRIAN = 0x46b5, 0xc5d7; SLOT = [0xcb32 + 20 * i for i in range(12)]; SP = list(csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8')))
def top_up(b):
    for a in b.monsters(): b.setw(a + 0x17, 999); b.setw(a + 0x19, 999); b.setw(a + 0x1d, 1)
    b.setw(0xc104, 400); b.setw(0xc106, 400); b.setw(0xc5ee, 400); b.setw(0xc5f0, 400); b.setw(0xc102, 200)
def brian(b, y, x): place(b, y, x); b.run(2)
if test == 'spells':         # Brian at (80, 80), one monster at the left and one at the right
    rows = [s for s in SP if s['power']]
    for k, s in enumerate(rows):
        if k % parts != part: continue
        b = Battle(TWO, setup=strong); ready(b); top_up(b); one, two = b.monsters()[:2]
        for a, (y, x) in ((one, (80, 24)), (two, (80, 136))): b.m[a + 3] = y; b.m[a + 4] = x
        brian(b, 80, 80); log = collections.defaultdict(list); hits = []; n = [0]
        def step(): n[0] += 1; [log[i].append((n[0], b.m[a + 8], b.m[a + 9])) for i, a in enumerate(SLOT) if b.m[a] > 1]
        b.hook(0x10, 0x4fd4, step); b.hook(0, 0x357b, lambda: hits.append((n[0], {one: 'left', two: 'right', BRIAN: 'Brian'}.get(b.w(0xcb25), '?')))); cast(b, *s['presses'].split(' or ')[0].split(' + '))
        speed = max((max(abs(q[1] - p[1]), abs(q[2] - p[2])) for v in log.values() for p, q in zip(v, v[1:]) if q[0] == p[0] + 1 and abs(q[2] - p[2]) < 40 and abs(q[1] - p[1]) < 40), default=0)
        print('%-18s projectiles %2d, frames %3d, fastest step %2d, first seen at (y, x) %s, hits %s' % (s['name'], len(log), n[0], speed, [v[0][1:] for v in list(log.values())[:4]], dict(collections.Counter(h[1] for h in hits)))); b.p.stop(save=False)
elif test == 'walk':         # can Brian walk while a monster's spell is under way?
    for name in ('fire ball lv1', 'cyclone', 'large cutter', 'water pillar lv1', 'walking water', 'rolling rock lv1', 'ice knife', 'rock shower', 'magnet rock', 'ultimate wind', 'magma ball', 'ice wall'):
        rec = int(next(s for s in SP if s['name'] == name)['record'][3:], 16); out = []
        for go in (None, 'down'):
            b = Battle(TWO, setup=strong); ready(b); top_up(b)
            for a, (y, x) in zip(b.monsters(), ((64, 24), (64, 136))): b.setw(a + 0x13, 0x430b); b.setw(a + 0x25, rec); b.setw(a + 0x27, rec); b.m[a + 3] = y; b.m[a + 4] = x
            brian(b, 64, 88); h = []; b.hook(0, 0x357b, lambda: h.append(b.w(0xcb25) == BRIAN)); b.p.button('a', 4); f = 0
            while b.m[0xcb27] != 1 and f < 500: b.run(1); f += 1
            y0 = b.m[0xc45c]; moved = None; f = 0
            if go: b.p.button_press(go)
            while b.m[0xcb27] == 1 and f < 900:
                b.run(1); f += 1
                if moved is None and b.m[0xc45c] != y0: moved = f
            out.append((sum(h), moved, f)); b.p.stop(save=False)
        print('%-18s standing still: %d hits | holding down: %d hits, first step after %s of %d frames' % (name, out[0][0], out[1][0], out[1][1], out[1][2]))
elif test == 'bosses':       # the attacks of the dragon, Leonardo, Kiliac, Shilf and Mammon, given to another monster
    J = [('dragon, fire', 0x752f), ('dragon, water shot', 0x754e), ('dragon, wave', 0x756d), ('leonardo', 0x75ab), ('kiliac', 0x75ca), ('kiliac, strong', 0x75e9), ('shilf', 0x7627), ('mammon, beam', 0x7665), ('mammon, darts', 0x7684), ('mammon, bolts', 0x76a3)]
    for k, (name, rec) in enumerate(J):
        if k % parts != part: continue
        out = {}
        for go in (None, 'up', 'down', 'left', 'right'):
            out[go or 'still'] = []
            for y, x in ((56, 104), (80, 72), (104, 112)):      # three places to start from, two random seeds
                for seed in (3, 171):
                    b = Battle(TWO, setup=strong); ready(b); top_up(b); h = []
                    for a, (my, mx) in zip(b.monsters(), ((48, 16), (120, 8))): b.setw(a + 0x13, 0x430b); b.setw(a + 0x25, rec); b.setw(a + 0x27, rec); b.m[a + 3] = my; b.m[a + 4] = mx
                    brian(b, y, x); b.hook(0, 0x357b, lambda: h.append(b.w(0xcb25) == BRIAN)); b.m[0xd82c] = seed; b.p.button('a', 4); f = 0
                    while b.m[0xcb27] != 1 and f < 500: b.run(1); f += 1
                    if go: b.p.button_press(go)
                    f = 0
                    while b.m[0xcb27] == 1 and f < 1500: b.setw(0xc5f0, 400); b.setw(0xc106, 400); b.run(1); f += 1
                    out[go or 'still'].append(sum(h)); b.p.stop(save=False)
        print('%-20s hits from three places, twice each: %s' % (name, '  '.join('%s %s' % (k, v) for k, v in out.items())))
elif test == 'vibrato':      # 01:479c should look at bit 6 of the channel's flag byte (in E), but tests A
    for song in (0x83, 0x8a, 0x86, 0x8c):
        l = Lab('field.state'); c = collections.Counter(); first = []
        def swap():
            if not first: first.append(1); l.r.A = song
        l.hook(0, 0x11a8, swap); l.hook(1, 0x47a5, lambda: c.update([('flag on' if l.r.E & 0x40 else 'flag off', 'pitch moves' if l.r.A & 0x40 else 'pitch stays')])); l.press('start', 4, 60); l.press('down', 4, 10); l.tick(20); c.clear(); l.tick(3000); print('song %02x playing, 3000 frames:' % l.m[0xd2b9], dict(c)); l.p.stop(save=False)
elif test == 'title':        # how long each step of the title screen takes
    for how in ('nothing pressed', 'A held in the story'):
        l = Lab(); log = []; f = 0; last = None
        def note():
            global last
            if l.m[0xd586] == 5 and l.m[0xd51a] != last: last = l.m[0xd51a]; log.append((f, last))
        while f < 9000:
            l.tick(1); f += 1; note()
            if last == 10: break
        for _ in range(150): l.tick(1); f += 1
        if l.m[0xd51c]: l.press('left'); l.tick(40); f += 52
        l.p.button('start', 4); t0 = f
        while f - t0 < 9000 and l.m[0xd586] == 5:
            if last == 12 and how != 'nothing pressed': l.p.button('a', 2)
            l.tick(1); f += 1; note()
        print(how, '(frame, step):', log, '| left the title at', f, '| story ran for', f - log[-1][0], 'frames'); l.p.stop(save=False)
