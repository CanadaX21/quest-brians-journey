"""python test_places.py exits|chests|spirits|people|travel|door|save|speed [part parts]   (part/parts splits a long run)"""
import json, sys
from walk import *
mode = sys.argv[1]; part, parts = (int(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1); l = Walk(); ok = 0; bad = []; mine = lambda rows: [r for n, r in enumerate(rows) if n % parts == part]
def walk_in(i, val, through, test, tries=12):
    found = sorted(starts(i, val, through), key=lambda q: q[3])[:tries]
    for x, y, d, n in found:
        for extra in (-2, 6) if mode == 'spirits' else (0,):      # where Brian stops decides whether A finds a spirit
            l.goto(i, x, y, d); l.extra = extra
            if test(d, n): return True
    return 'no way in' if not found else False
def wait_for_map(i):
    for _ in range(300):
        l.tick(1)
        if l.m[0xd58b] & 127 == 0 and l.w(0xc142) != i or l.m[0xd586] == 0: return l.where()
if mode == 'exits':
    for e in mine(R('map_exits')):
        i = int(e['map']); want = (int(e['to_map']), int(e['to_x']), int(e['to_y']))
        r = walk_in(i, 0x20 + int(e['exit']), (), lambda d, n: l.p.button(d, 8 * n + 24) or wait_for_map(i) == want)
        if r is True: ok += 1
        else: bad.append((i, e['exit'], r))
elif mode in ('chests', 'spirits'):
    for c in mine(R(mode)):
        i = int(c['map']); g, w, h = grid(i); val = g[int(c['y']) * w + int(c['x'])]; num = int(c['number'], 16); flag = (0xc255 if mode == 'chests' else 0xc355) + num
        levels = lambda: sum(l.m[0xc10e + k] for k in range(4)); item = None if mode == 'spirits' or c['item'] == 'spirit gemstones' else [int(x['number'], 16) for x in R('items') if x['kind'] == 'item' and x['name'] == c['item']][0]
        def test(d, n):
            l.m[flag] &= 0xfe; n0, g0, e0 = l.m[0xc112], l.m[0xc138], levels(); hold = 8 * n + l.extra; l.p.button(d, hold); l.tick(hold + 10)
            for _ in range(40):
                l.press('a', 4, 26)
                if l.m[flag] & 1 and l.m[0xd58b] & 127 == 1: break
            got = levels() == e0 + 1 if mode == 'spirits' else l.m[0xc138] == g0 + 1 if item is None else l.m[0xc112] == n0 + 1 and l.m[0xc113 + n0] == item
            return bool(l.m[flag] & 1 and got)
        r = walk_in(i, val, (0x80,) if mode == 'chests' else (), test)
        if r is True: ok += 1
        else: bad.append((i, c['number'], r))
elif mode == 'people':
    KEY = {x['name']: int(x['number'], 16) for x in R('items')}
    for c in mine(R('item_givers')):
        i = int(c['map']); q = [x for x in R('map_characters') if x['map'] == c['map'] and x['name'] == c['name']][0]; want = [KEY[c['gives']]] if c['gives'] else []
        def test(d, n):
            l.setw(0xc104, 300); l.setw(0xc100, 200); l.setw(0xc106, 5); l.setw(0xc102, 5); l.p.button(d, 12); l.tick(24); got = []
            for _ in (1, 2):      # talk twice: the second time there must be no item
                n0 = l.m[0xc112]; k0 = [l.m[0xc127 + k] for k in range(6)]
                for _ in range(40): l.press('a', 4, 14)
                l.tick(60); got += [l.m[0xc113 + k] for k in range(n0, l.m[0xc112])] + [0x10 + k for k in range(6) if l.m[0xc127 + k] and not k0[k]]
            return got == want and ((l.w(0xc106), l.w(0xc102)) == (300, 200)) == bool(c['heals'])
        r = walk_in(i, 0x10 + int(q['slot']), (0x80, 0x81), test)
        if r is True: ok += 1
        else: bad.append((i, c['name'], r))
elif mode == 'travel':
    KEY = dict(fire='up', wind='right', water='down', earth='left'); ret, ext = (26, 40, 60), (59, 30, 180)
    def free(i): g, w, h = grid(i); return next((x, y) for y in range(h // 3, h - 3) for x in range(w // 3, w - 3) if all(g[(y + j) * w + x + k] < 5 for j in range(-1, 3) for k in range(-1, 3)))
    for name, i in (('town 29', 29), ('field 26', 26), ('dungeon 120', 120), ('house 37', 37)):
        for spell, presses in (('return', ('water', 'wind', 'wind')), ('exit', ('water', 'wind'))):
            l.goto(i, *free(i), 'down'); l.setw(0xc102, 50)
            for k in range(4): l.m[0xc10e + k] = 40
            for a, (m, x, y) in ((0xc149, ret), (0xc14f, ext)): l.setw(a, m); l.setw(a + 2, x * 8); l.setw(a + 4, y * 8)
            before = l.where(); l.press('b', 6, 40); [l.press(KEY[e], 6, 36) for e in presses]; l.press('a', 6, 430); now = l.where()
            print('%-12s %-6s -> %s, MP used %d' % (name, spell, {ret: 'the return point', ext: 'the exit point', before: 'nothing happens'}.get(now, now), 50 - l.w(0xc102)))
elif mode == 'door':
    g, w, h = grid(165); b, a = address(165)
    for label in ('as it is', 'with the event marker removed'):
        if label != 'as it is': l.m[b, a + 18 * w + 9] = l.m[b, a + 18 * w + 10] = 0
        l.goto(165, 9, 16, 'down'); l.p.button('down', 60); l.tick(220); print('map 165, exit 3,', label, '-> map, x, y:', l.where())
elif mode == 'speed':
    last = l.m[0xd522]; n = 0; c = dict(timer=0, sound=0); l.hook(0, 0x02e3, lambda: c.update(timer=c['timer'] + 1)); l.hook(1, 0x4175, lambda: c.update(sound=c['sound'] + 1))
    for _ in range(600): l.tick(1); v = l.m[0xd522]; n += (v - last) & 255; last = v
    print('in 600 screen frames: %d main loop passes, %d timer interrupts, %d sound updates | double speed: %s | TMA %02x TAC %02x | d1eb %d' % (n, c['timer'], c['sound'], bool(l.m[0xff4d] & 0x80), l.m[0xff06], l.m[0xff07], l.m[0xd1eb]))
elif mode == 'save':
    done = []
    def jump():       # make the main loop call the game's own save routine (00:3c65) for slot 1
        if not done: done.append(1); sp = l.r.SP - 2; l.m[sp] = 0x05; l.m[sp + 1] = 0x02; l.r.SP = sp; l.r.C = 1; l.r.PC = 0x3c65
    l.hook(0, 0x0205, jump); l.tick(6); blk = [l.m[0, 0xa358 + i] for i in range(0x358)]; mem = [l.m[0xc100 + i] for i in range(0x356)]
    print('bytes equal to c100-c455:', sum(x == y for x, y in zip(blk, mem)), 'of 854 | stored sum %04x, real sum %04x' % (blk[0x356] << 8 | blk[0x357], sum(blk[:0x356]) & 0xffff))
l.p.stop(save=False)
if mode in ('exits', 'chests', 'spirits', 'people'): print(json.dumps(dict(test=mode, ok=ok, wrong=bad)))
