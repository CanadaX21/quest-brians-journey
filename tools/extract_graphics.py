"""Draw the game's pictures in their real colours: python tools/extract_graphics.py   (writes data/graphics/, which is not in the repository)

People and monsters are put together from their animation frames, screens from their tile maps.
"""
import csv, pathlib, sys

from PIL import Image

from rom import ROOT, find_rom

rom = find_rom().read_bytes(); BANK = 0x4000; OUT = ROOT / 'data' / 'graphics'; off = lambda b, a: a if a < BANK else b * BANK + a - BANK; big = lambda b, a: rom[off(b, a)] << 8 | rom[off(b, a) + 1]; R = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
CLEAR = (0, 0, 0, 0)


def palette(b, a, n=4):
    """n colours of 15 bits, little-endian."""
    out = []
    for i in range(n): c = rom[off(b, a) + 2 * i] | rom[off(b, a) + 2 * i + 1] << 8; out.append(tuple((c >> s & 31) * 255 // 31 for s in (0, 5, 10)) + (255,))
    return out


def tile(data, n):
    """8 rows of 8 colour numbers."""
    d = data[16 * n:16 * n + 16].ljust(16, b'\0'); return [[(d[2 * r] >> (7 - c) & 1) | (d[2 * r + 1] >> (7 - c) & 1) << 1 for c in range(8)] for r in range(8)]


def put(im, data, n, x, y, pal, fx=0, fy=0, see=False):
    t = tile(data, n)
    for r in range(8):
        for c in range(8):
            v = t[7 - r if fy else r][7 - c if fx else c]
            if (v or not see) and 0 <= x + c < im.width and 0 <= y + r < im.height: im.putpixel((x + c, y + r), pal[v])


def screen(w, h, tiles, layout, colours, pals):
    """tiles(n) gives (data, index); colours as in video memory: bits 0-2 palette, 5 and 6 flips."""
    im = Image.new('RGBA', (8 * w, 8 * h))
    for i in range(w * h):
        a = colours[i] if colours else 0; d, n = tiles(layout[i], a); put(im, d, n, i % w * 8, i // w * 8, pals[a & 7], a >> 5 & 1, a >> 6 & 1)
    return im


def frames(b, table, limit=40):
    """Every frame of every animation in a table: lists of (y, x, tile, attributes)."""
    first, i, starts = 0x8000, 0, []
    while table + 2 * i < first and i < limit:
        v = big(b, table + 2 * i)
        if not BANK <= v < 0x8000: break
        starts.append(v); first = min(first, v) if v > table else first; i += 1
    out = []
    for a in starts:
        row, seen = [], set()
        while a not in seen and BANK <= a < 0x7ffd:
            seen.add(a); o = off(b, a); c, n, v = rom[o], rom[o + 1], big(b, a + 2)
            if c >= 0xfb: break
            if BANK <= v < 0x8000 and 0 < n <= 40: row.append([q for q in (tuple(rom[off(b, v) + 4 * k:off(b, v) + 4 * k + 4]) for k in range(n)) if q[0] != 0x78 and q[3] != 0xff])      # 78: parked off screen, ff: hidden
            a += 4
        out.append(row)
    return out


def sprite_sheet(rows, data, pal, base=0):
    """One row per animation. Sprites are 8 x 16."""
    uniq = [[f for k, f in enumerate(r) if f not in r[:k]] for r in rows]; uniq = [r for k, r in enumerate(uniq) if r and r not in uniq[:k]]
    s8 = lambda v: v - 256 if v > 127 else v
    if not uniq: return None
    ys = [s8(q[0]) for r in uniq for f in r for q in f]; xs = [s8(q[1]) for r in uniq for f in r for q in f]; x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs) + 8, max(ys) - min(ys) + 16
    im = Image.new('RGBA', (max(len(r) for r in uniq) * (w + 2), len(uniq) * (h + 2)))
    for j, r in enumerate(uniq):
        for i, f in enumerate(r):
            for y, x, t, at in reversed(f):
                fx, fy = at >> 5 & 1, at >> 6 & 1; t = (t - base) & 0xfe
                for k in (0, 1): put(im, data, t + (1 - k if fy else k), i * (w + 2) + s8(x) - x0, j * (h + 2) + s8(y) - y0 + 8 * k, pal, fx, fy, True)
    return im


def save(im, *name):
    if im is None: return 0
    p = OUT.joinpath(*name).with_suffix('.png'); p.parent.mkdir(parents=True, exist_ok=True); im.save(p, optimize=True); return 1


if __name__ == '__main__':
    n = 0
    for i in range(18):      # battle backgrounds: tiles 40-7f, 20 x 18
        r = big(8, 0x4010 + 2 * i); b = rom[off(8, r) + 14]; t, l, c, p = (big(8, r + 2 * k) for k in range(4)); d = rom[off(b, t):off(b, t) + 0x400]; L, C = rom[off(b, l):off(b, l) + 360], rom[off(b, c):off(b, c) + 360]
        n += save(screen(20, 18, lambda v, a: (d, v - 0x40 if 0x40 <= v < 0x80 else 99), L, C, [palette(b, p + 8 * k) for k in range(7)] + [[CLEAR] * 4]), 'backgrounds', 'background_%02d' % i)
    for m in R('monsters'):      # monsters
        i = int(m['id']); r = 0x5006 + 38 * i; o = off(8, r); sb, sa, pa, cnt = rom[o + 9], big(8, r + 3), big(8, r + 5), rom[o + 7]
        n += save(sprite_sheet(frames(rom[o + 13], big(8, r + 14)), rom[off(sb, sa):off(sb, sa) + 16 * cnt], palette(sb, pa)), 'monsters', 'monster_%02d_%s' % (i, m['name'].replace(' ', '_').replace("'", '').replace('.', '')))
    for i in range(0x3a):      # people
        r = big(3, 0x7b15 + 2 * i); o = off(3, r); d = rom[off(rom[o + 5], big(3, r + 6)):][:16 * max(rom[o + 3], 24)]
        n += save(sprite_sheet(frames(0x1a, big(3, r + 1)), d, palette(rom[o + 9], big(3, r + 10))), 'people', 'look_%02x' % i)
    # title and logos: tiles 80-ff then 00-7f at 8800, 20 x 18 with colours
    def title(t, size, l, c, p):
        d = rom[off(7, t):off(7, t) + size]; return screen(20, 18, lambda v, a: (d, v - 0x80 if v >= 0x80 else v + 0x80), rom[off(7, l):off(7, l) + 360], rom[off(7, c):off(7, c) + 360], [palette(7, p + 8 * k) for k in range(8)])
    for nm, a in (('logo_1', (0x48fd, 0x6c0, 0x4ffd, 0x5165, 0x4fbd)), ('logo_2', (0x48fd, 0x6c0, 0x52cd, 0x5435, 0x4fbd)), ('title_1', (0x599d, 0x1000, 0x6a1d, 0x6b85, 0x699d)), ('title_2', (0x599d, 0x1000, 0x6ced, 0x6e55, 0x699d))): n += save(title(*a), 'screens', nm)
    # menu pages, GAME OVER, the font
    d = rom[off(6, 0x5ad6):][:0x1000]; pals = [palette(6, 0x7956 + 8 * k) for k in range(8)]
    for i in range(5): l = off(6, 0x6ad6 + 720 * i); n += save(screen(20, 18, lambda v, a: (d, v - 0x80 if v >= 0x80 else v + 0x80), rom[l:l + 360], rom[l + 360:l + 720], pals), 'screens', 'menu_%d' % i)
    g = rom[off(0x11, 0x7058):][:0x780]; l = off(0x11, 0x77d8); n += save(screen(32, 18, lambda v, a: (g, v - 0x80 if v >= 0x80 else v + 0x80), rom[l:l + 576], rom[l + 576:l + 1152], [palette(0x11, 0x7c58 + 8 * k) for k in range(8)]), 'screens', 'game_over')
    grey = [(255, 255, 255, 255), (170, 170, 170, 255), (85, 85, 85, 255), (0, 0, 0, 255)]
    for nm, b, a, c in (('font', 0x22, 0x6ec0, 0xaf), ('small_letters', 4, 0x475e, 36), ('battle_display_1', 4, 0x5a0f, 105), ('battle_display_2', 4, 0x628d, 104), ('item_window', 0x18, 0x631e, 10), ('spell_menu', 0x1a, 0x5c60, 32), ('numbers_and_effects', 0x13, 0x5400, 0x160)):
        n += save(screen(16, (c + 15) // 16, lambda v, _: (rom[off(b, a):][:16 * c], v), list(range(256)) * 2 if c <= 256 else list(range(c)), None, [grey]), 'tiles', nm)
    # spell effects
    for q in R('spells') + R('boss_attacks'):
        o = off(0x10, int((q.get('record') or q['address'])[3:], 16)) + 6; cnt, ta, an, pa = rom[o + 11], rom[o + 12] << 8 | rom[o + 13], rom[o + 15] << 8 | rom[o + 16], rom[o + 21] << 8 | rom[o + 22]
        if BANK <= ta < 0x8000 and BANK <= an < 0x8000 and BANK <= pa < 0x8000: n += save(sprite_sheet(frames(0x13, an), rom[off(0x13, ta):][:16 * max(cnt, 1)], palette(0x13, pa)), 'spells', (q.get('name') or 'boss_attack_' + q['address'][3:]).replace(' ', '_').replace("'", ''))
    # the Super Game Boy border: 4 colours bits per pixel, as on the Super Nintendo
    t, m = rom[off(0x24, 0x43c0):off(0x24, 0x43c0) + 0x2000], rom[off(0x24, 0x63c0):off(0x24, 0x63c0) + 0x860]; pal = palette(0x24, 0x63c0 + 0x800, 16); im = Image.new('RGBA', (256, 224))
    for i in range(32 * 28):
        e = m[2 * i] | m[2 * i + 1] << 8; q = t[32 * (e & 0x3ff):][:32]
        for r in range(8):
            for c in range(8):
                y, k = (7 - r if e >> 15 else r), (c if e >> 14 & 1 else 7 - c); v = sum((q[(2 * y, 2 * y + 1, 16 + 2 * y, 17 + 2 * y)[b]] >> k & 1) << b for b in range(4)); im.putpixel((i % 32 * 8 + c, i // 32 * 8 + r), pal[v] if v else CLEAR)
    n += save(im, 'screens', 'super_game_boy_border'); print(n, 'pictures in', OUT)
