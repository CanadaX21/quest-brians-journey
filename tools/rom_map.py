"""Account for every byte of the ROM: python tools/rom_map.py   (writes data/rom_map.csv; needs data/ and, for text and sprites, labels/quest.sym from regenerate.py)

Order matters: the first claim on a byte wins. Code comes from trace_code.py, most data from tables that are followed here, the rest from a list of blocks found by reading the code.
"""
import collections, csv, re, sys

import trace_code as T
from rom import ROOT

rom = T.rom; BANK = 0x4000; N = len(rom); R = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
kind, what = [None] * N, [None] * N
off, big = T.off, T.big
name = lambda o: '%02x:%04x' % (o // BANK, o if o < BANK else o % BANK + BANK)
clash = collections.Counter()


def claim(b, a, n, k, w):
    o = off(b, a); assert o + n <= N and (a >= BANK or b == 0), (name(o), n, w)
    for i in range(o, o + n):
        if kind[i] is None: kind[i], what[i] = k, w
        elif kind[i] != k: clash[kind[i], k, w] += 1


def animation(b, table, w, limit=64):
    """A table of animations: addresses, then steps of 4 bytes (ticks or code, sprites, address), then frames of 4 bytes per sprite."""
    first, i = 0x8000, 0; starts = []
    while table + 2 * i < first and i < limit:
        v = big(b, table + 2 * i)
        if not BANK <= v < 0x8000: break
        starts.append(v); first = min(first, v) if v > table else first; i += 1
    claim(b, table, 2 * len(starts), 'animation', w); seen = set(); todo = list(starts)
    while todo:
        a = todo.pop()
        while a not in seen and BANK <= a < 0x7ffd:
            seen.add(a); o = off(b, a); c, n, v = rom[o], rom[o + 1], big(b, a + 2); claim(b, a, 4, 'animation', w)
            if c >= 0xfb:
                if BANK <= v < 0x8000: todo.append(v)
                break
            if BANK <= v < 0x8000 and 0 < n <= 40: claim(b, v, 4 * n, 'animation', w)
            a += 4
    return len(starts)


def build():
    names, data, recs = T.everything()
    for b, a, n, k, w in BLOCKS:
        if k == CODE: claim(b, a, n, k, w)
    for o, x in enumerate(T.mark):
        if x and kind[o] is None: kind[o], what[o] = 'code', 'program'
    claim(0, 0x104, 0x4c, 'header', 'cartridge header')
    # text and sprites, as regenerate.py found them
    pic = {}
    for l in open(ROOT / 'labels' / 'quest.sym', encoding='utf-8'):
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\S+)', l)
        if not m: continue
        b, a = int(m[1], 16), int(m[2], 16); x = re.match(r'\.(text|image|data):([0-9a-f]+)', m[3])
        if not x: pic[b, a] = m[3]; continue
        n = int(x[2], 16); label = pic.get((b, a), '')
        if x[1] == 'text': claim(b, a, n, 'text', 'dialogue and messages' if b >= 0x14 else 'names and menu text')
        elif x[1] == 'image': claim(b, a, n, 'graphics', 'font' if b == 0x22 else 'characters on maps' if b == 0x19 else 'numbers and spell effects' if b == 0x13 else 'monsters')
        elif label.startswith('Palette'): claim(b, a, n, 'palette', 'monsters')
    # maps
    for m in R('maps'):
        f = lambda k: [int(v, 16) for v in m[k].split(':')]; w = int(m['width']) * int(m['height'])
        for k, n, kd in (('tiles', 178 * 16, 'graphics'), ('palette', 64, 'palette'), ('layout', w, 'map'), ('colours_layout', w, 'map'), ('collision', w, 'map')): claim(*f(k), n, kd, {'tiles': 'map tiles', 'palette': 'maps', 'layout': 'layouts', 'colours_layout': 'colour layouts', 'collision': 'collision'}[k])
    # battle backgrounds: 18 records of 15 bytes
    for i in range(18):
        r = big(8, 0x4010 + 2 * i); o = off(8, r); b = rom[o + 14]; claim(8, r, 15, 'table', 'battle backgrounds'); t, l, c, p = (big(8, r + 2 * k) for k in range(4))
        claim(b, t, 0x400, 'graphics', 'battle backgrounds'); claim(b, l, 0x168, 'map', 'battle background layouts'); claim(b, c, 0x168, 'map', 'battle background layouts'); claim(b, p, 0x40, 'palette', 'battle backgrounds')
    claim(8, 0x4010, 36, 'table', 'battle backgrounds')
    # animations: people, monsters, spells
    for i in range(0x3a):
        r = big(3, 0x7b15 + 2 * i); o = off(3, r); animation(0x1a, big(3, r + 1), 'people'); claim(rom[o + 9], big(3, r + 10), 8, 'palette', 'people'); claim(3, r, 12, 'table', 'looks')
    for i in range(86): r = 0x5006 + 38 * i; animation(rom[off(8, r + 13)], big(8, r + 14), 'monsters')
    for b, a in sorted(recs):
        o = off(b, a); claim(b, a, 25, 'table', 'spell records'); animation(0x13, big(b, a + 15), 'spells')
        if BANK <= big(b, a + 21) < 0x8000: claim(0x13, big(b, a + 21), 8, 'palette', 'spells')
    for b, a, w in ((0x1a, 0x5c34, 'Brian in battle'), (0x13, 0x4000, 'spells')): animation(b, a, w)
    for b, a, n, k, w in BLOCKS: claim(b, a, n, k, w)
    for l in open(ROOT / 'labels' / 'quest.sym', encoding='utf-8'):
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) \.data:([0-9a-f]+)', l)
        if m: claim(int(m[1], 16), int(m[2], 16), int(m[3], 16), 'table', TABLES.get(int(m[1], 16), 'tables'))


TABLES = {0: 'small tables', 1: 'music and sound effects', 2: 'music', 3: 'map tables', 5: 'story events', 8: 'monster records and battle groups', 0xf: 'experience', 0x10: 'spell records'}
CODE, OLD = 'uncalled code', 'leftovers'
# Found by reading the code that uses them. (bank, first, last, kind, what)
SEEN = [
    (0x00, 0x035d, 0x037c, 'table', 'screen shaking'), (0x00, 0x037d, 0x038a, 'table', 'screen line routines'), (0x00, 0x040f, 0x0418, 'code', 'program'), (0x00, 0x0509, 0x052c, CODE, 'back to normal speed'), (0x00, 0x059d, 0x05b9, CODE, 'copies a column'), (0x00, 0x065a, 0x0672, CODE, 'a second random number routine'),
    (0x00, 0x0769, 0x0778, 'table', 'walking offsets'), (0x00, 0x0cdd, 0x0cec, 'table', 'directions for wandering people'), (0x00, 0x11ba, 0x11c8, CODE, 'stops all sound'), (0x00, 0x19c2, 0x1a55, CODE, 'scrolls tiles by one pixel'), (0x00, 0x2591, 0x2594, 'table', 'small tables'),
    (0x00, 0x36ff, 0x371f, 'code', 'program'), (0x00, 0x3743, 0x374e, 'code', 'program'), (0x00, 0x37ee, 0x37ee, CODE, 'a single return'), (0x00, 0x3bda, 0x3bda, CODE, 'a single return'), (0x00, 0x3cd5, 0x3d2f, 'code', 'program'), (0x00, 0x3d30, 0x3d4f, 'table', 'title screen colours and lines'),
    (0x00, 0x3d50, 0x3fff, OLD, 'end of bank 00 in an older build'), (0x01, 0x4502, 0x4554, CODE, 'a sound command'),
    (0x04, 0x475e, 0x499d, 'graphics', 'small letters and numbers'), (0x04, 0x499e, 0x4a31, 'table', 'element menu'), (0x04, 0x4c37, 0x4c42, 'table', 'battle transitions'), (0x04, 0x4d47, 0x567e, 'table', 'battle transitions'), (0x04, 0x5a0f, 0x60a6, 'graphics', 'battle display'),
    (0x04, 0x628d, 0x690c, 'graphics', 'battle display'), (0x04, 0x690d, 0x6971, 'table', 'battle display'), (0x04, 0x6b70, 0x6c14, CODE, 'checks whether monsters overlap'), (0x04, 0x6d31, 0x6dff, CODE, 'checks whether monsters overlap'), (0x04, 0x6e00, 0x707f, OLD, 'older code'),
    (0x05, 0x7b86, 0x7fff, 'table', 'sprites of the last credits picture'), (0x06, 0x41f9, 0x41f9, CODE, 'a single return'), (0x06, 0x49b2, 0x49b2, CODE, 'a single return'), (0x06, 0x4657, 0x46b5, CODE, 'erases all three saves'), (0x06, 0x46b6, 0x4803, CODE, 'an older valuables page'), (0x06, 0x4e77, 0x4ef2, CODE, 'an older valuables page'), (0x06, 0x5433, 0x5547, CODE, 'an older valuables page'),
    (0x06, 0x5917, 0x592a, 'table', 'menu cursor'), (0x06, 0x595b, 0x5a15, 'table', 'menus'), (0x06, 0x5a16, 0x6ad5, 'graphics', 'menus'), (0x06, 0x6ad6, 0x78e5, 'map', 'menu screens'), (0x06, 0x78e6, 0x7955, 'map', 'menu screens'), (0x06, 0x7956, 0x7995, 'palette', 'menus'),
    (0x07, 0x4007, 0x4020, 'table', 'title screen steps'), (0x07, 0x474e, 0x476d, 'table', 'fades'), (0x07, 0x47c0, 0x47df, 'table', 'fades'), (0x07, 0x48d9, 0x48fc, 'table', 'title screen'), (0x07, 0x48fd, 0x4fbc, 'graphics', 'company logos'), (0x07, 0x4fbd, 0x4ffc, 'palette', 'title screen'), (0x07, 0x4ffd, 0x559c, 'map', 'company logos'),
    (0x07, 0x559d, 0x699c, 'graphics', 'title screen'), (0x07, 0x699d, 0x6a1c, 'palette', 'title screen'), (0x07, 0x6a1d, 0x6fbc, 'map', 'title screen'), (0x07, 0x6fbd, 0x6ff0, 'map', 'LOAD and START'), (0x07, 0x6ff1, 0x705c, 'table', 'title screen sprites'), (0x07, 0x705d, 0x732c, 'table', 'order in which the screen is wiped'), (0x07, 0x732d, 0x7e61, 'text', 'opening story'),
    (0x08, 0x44db, 0x4526, CODE, 'plans a walk'), (0x08, 0x4000, 0x400f, 'palette', 'battle'), (0x08, 0x5cca, 0x7e84, 'animation', 'monsters'),
    (0x0f, 0x40cc, 0x4193, 'table', 'experience'), (0x0f, 0x4194, 0x4213, 'graphics', 'battle display'), (0x0f, 0x42c4, 0x430a, CODE, 'a monster behaviour'), (0x0f, 0x489a, 0x489c, CODE, 'a jump'), (0x0f, 0x48b0, 0x48b2, CODE, 'a jump'), (0x0f, 0x49ad, 0x49b0, 'table', 'battle display'), (0x0f, 0x4d42, 0x4d45, 'table', 'battle display'), (0x0f, 0x53d3, 0x540d, 'table', "Brian's battle object"), (0x0f, 0x5722, 0x5732, OLD, 'the end of an older routine'),
    (0x10, 0x4000, 0x40ad, 'table', 'spell paths'), (0x10, 0x40ae, 0x40b9, 'table', 'spell menu'), (0x10, 0x40ba, 0x40f9, 'table', 'spell paths'), (0x10, 0x40fa, 0x43b5, 'table', 'spell paths and names'), (0x10, 0x4b9c, 0x4bb6, CODE, 'compares positions'), (0x10, 0x58fc, 0x590f, 'table', 'spell paths'), (0x10, 0x5c1c, 0x5c27, 'table', 'spell paths'), (0x10, 0x5e39, 0x5e3b, 'table', 'spell paths'),
    (0x10, 0x6bf4, 0x6ccc, 'code', 'program'), (0x10, 0x77f8, 0x79c1, OLD, 'boss attacks from an older build'),
    (0x11, 0x40f3, 0x4286, 'animation', 'boss attacks'), (0x11, 0x4487, 0x44f2, 'animation', 'boss attacks'), (0x11, 0x53ab, 0x53b2, 'table', 'boss attacks'), (0x11, 0x45e2, 0x45f9, 'table', 'boss attacks'), (0x11, 0x46da, 0x4789, 'animation', 'boss attacks'), (0x11, 0x4b00, 0x4eb1, 'animation', 'boss attacks'), (0x11, 0x5040, 0x50b8, 'animation', 'boss attacks'), (0x11, 0x5236, 0x5253, 'animation', 'boss attacks'), (0x11, 0x5373, 0x5392, 'animation', 'boss attacks'),
    (0x11, 0x54e5, 0x54f2, CODE, 'a division'), (0x11, 0x55e8, 0x56d3, CODE, 'another way of flying'), (0x11, 0x57a6, 0x59a5, 'table', 'sine'), (0x11, 0x5fa7, 0x60ca, 'graphics', 'lottery'), (0x11, 0x60cb, 0x6146, 'table', 'lottery'), (0x11, 0x618f, 0x61ce, 'palette', 'lottery'), (0x11, 0x61cf, 0x6cf6, OLD, 'a copy of the menu graphics'), (0x11, 0x6cf7, 0x6d0e, OLD, 'a copy of the menu graphics'), (0x11, 0x6d16, 0x6d23, 'table', 'GAME OVER steps'), (0x11, 0x6f74, 0x6f93, 'table', 'fades'), (0x11, 0x6ff9, 0x7018, 'table', 'fades'),
    (0x11, 0x7058, 0x77d7, 'graphics', 'GAME OVER'), (0x11, 0x77d8, 0x7c57, 'map', 'GAME OVER'), (0x11, 0x7c58, 0x7c97, 'palette', 'GAME OVER'), (0x12, 0x4000, 0x431b, 'table', 'spell paths'), (0x12, 0x46f3, 0x475d, 'table', 'spell records'), (0x12, 0x475e, 0x4ad3, 'table', 'boss attacks'), (0x12, 0x4b60, 0x4b67, 'table', 'boss attacks'), (0x12, 0x4e93, 0x4ea2, 'table', 'boss attacks'), (0x12, 0x52a1, 0x5360, 'table', 'boss attacks'),
    (0x18, 0x5f0e, 0x5fd0, 'text', 'item names in battle'), (0x18, 0x631e, 0x63bd, 'graphics', 'item window'), (0x18, 0x63be, 0x6431, 'table', 'item window'), (0x18, 0x6432, 0x675a, OLD, 'older code and graphics'),
    (0x1a, 0x4000, 0x4cff, 'graphics', 'characters on maps'), (0x1a, 0x4d00, 0x5423, 'palette', 'people'), (0x1a, 0x5424, 0x5c4d, 'animation', 'people'), (0x1a, 0x5c4e, 0x5c5f, 'table', 'spell menu'), (0x1a, 0x5c60, 0x5e5f, 'graphics', 'spell menu'), (0x1a, 0x5e60, 0x5eff, 'map', 'spell menu'),
    (0x1e, 0x76c0, 0x7fff, OLD, 'older palettes and rooms'), (0x23, 0x408c, 0x4342, 'table', 'moving map tiles'), (0x23, 0x4343, 0x43a8, 'graphics', 'moving map tiles'), (0x24, 0x4000, 0x4232, CODE, 'Super Game Boy support'), (0x24, 0x4233, 0x43bf, CODE, 'Super Game Boy commands'), (0x24, 0x43c0, 0x63bf, OLD, 'Super Game Boy border'), (0x24, 0x63c0, 0x6c1f, OLD, 'Super Game Boy border'),
    (0x24, 0x6d9c, 0x712d, 'table', 'battle effects'), (0x24, 0x71eb, 0x71f4, 'table', 'battle effects'), (0x24, 0x7206, 0x720d, CODE, 'a small copy loop'), (0x5b, 0x4ca0, 0x57ff, OLD, 'an older tile set'), (0x7f, 0x461b, 0x47c2, CODE, 'an older dissolve effect'), (0x7f, 0x4c77, 0x5006, 'table', 'credits and dissolving'), (0x7f, 0x7407, 0x7fff, 'graphics', 'last credits picture')]
for _b, _t in ((0x1f, (0x4b20, 0x5e80)), (0x20, (0x4b20, 0x7680)), (0x21, (0x4b20,)), (0x22, (0x5e80,))): SEEN += [(_b, t, t + 63, OLD, 'older room palettes') for t in _t]
for _b, _t in ((0x1f, (0x4f60, 0x62c0)), (0x20, (0x4f60, 0x5760, 0x5f60)), (0x22, (0x62c0, 0x6ac0))): SEEN += [(_b, t, t + 1023, OLD, 'older room colours') for t in _t]
for _b, _t in ((0x20, 0x7ac0), (0x40, 0x7f60), (0x41, 0x7f60), (0x48, 0x7f20), (0x4a, 0x7f60), (0x50, 0x7ec0), (0x53, 0x7b60), (0x58, 0x7c00), (0x59, 0x7800), (0x5a, 0x77a0), (0x5b, 0x7ec0), (0x5c, 0x7800), (0x5d, 0x7c00), (0x5e, 0x7c00), (0x5f, 0x7940), (0x61, 0x7f40), (0x64, 0x7f60), (0x6b, 0x7b60), (0x6d, 0x7ec0), (0x73, 0x7b60), (0x74, 0x7ac0), (0x76, 0x7fe0), (0x77, 0x7ec0), (0x78, 0x76c0)): SEEN.append((_b, _t, 0x7fff, OLD, 'remains of another bank'))
SEEN.append((0x59, 0x4000, 0x47ff, OLD, 'remains of another bank'))
BLOCKS = [(b, a, e - a + 1, k, w) for b, a, e, k, w in SEEN]
def rows():
    """(start, end, kind, what) for the whole ROM, in order. Filler is a run of 00 or ff that nothing claims."""
    i = 0
    while i < N:
        j = i
        while j < N and kind[j] == kind[i] and what[j] == what[i] and j // BANK == i // BANK: j += 1
        d = rom[i:j]; empty = kind[i] is None and len(set(d)) == 1 and d[0] in (0, 255)
        yield i, j, 'empty' if empty else kind[i] or 'UNKNOWN', 'filler' if empty else what[i] or ''
        i = j


if __name__ == '__main__':
    build(); out = list(rows()); total = collections.Counter(); banks = collections.defaultdict(collections.Counter); unknown = [r for r in out if r[2] == 'UNKNOWN']
    for i, j, k, _ in out: total[k] += j - i; banks[i // BANK][k] += j - i
    with open(ROOT / 'data/rom_map.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['start', 'end', 'bytes', 'kind', 'what'])
        for i, j, k, t in out: w.writerow([name(i), '%04x' % int(name(j - 1)[3:], 16), j - i, k, t])
    print('%d parts in data/rom_map.csv' % len(out))
    for k, v in total.most_common(): print('%-13s %8d  %5.2f%%' % (k, v, 100 * v / N))
    if '-v' in sys.argv:
        for b in range(128): print('%02x' % b, ', '.join('%s %d' % x for x in banks[b].most_common()))
    for i, j, _, _ in unknown: print('UNKNOWN %s-%04x %5d' % (name(i), int(name(j - 1)[3:], 16), j - i), rom[i:j][:20].hex(' '))
    sys.exit(bool(unknown))
