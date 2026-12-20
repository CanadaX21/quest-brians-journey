"""Helpers for tests on the map: find a spot to walk from, and put Brian there."""
import csv, io
from lab import Lab, DATA, ROM
R = lambda n: list(csv.DictReader(open(DATA / (n + '.csv'), encoding='utf-8')))
rom = ROM.read_bytes(); MAPS = {int(m['id']): m for m in R('maps')}
DIR = dict(up=(0, 1), down=(0, -1), left=(1, 0), right=(-1, 0)); FACE = dict(right=1, left=2, up=3, down=4)
def address(i): b, a = (int(v, 16) for v in MAPS[i]['collision'].split(':')); return b, a
def grid(i): b, a = address(i); w, h = int(MAPS[i]['width']), int(MAPS[i]['height']); o = b * 0x4000 + a - 0x4000; return rom[o:o + w * h], w, h
def starts(i, val, through=()):
    """Places from which Brian (2x2 tiles) can walk straight into a tile with this collision value."""
    g, w, h = grid(i); at = lambda x, y: g[y * w + x] if 0 <= x < w and 0 <= y < h else 0x80; free = lambda v: v < 0x10 or 0x40 <= v < 0x47
    for c, v in enumerate(g):
        if v != val: continue
        cx, cy = c % w, c // w
        for d, (dx, dy) in DIR.items():
            for off in (0, -1):
                for n in range(1, 7):
                    bx, by = (cx + dx * n - (dx < 0), cy + off) if dx else (cx + off, cy + dy * n - (dy < 0)); box = [at(bx + k, by + j) for j in (0, 1) for k in (0, 1)]
                    if all(free(b) for b in box): yield bx, by, d, n
                    elif not all(free(b) or b in through for b in box): break
class Walk(Lab):
    def __init__(s): super().__init__('field.state'); s.start = io.BytesIO(); s.p.save_state(s.start)
    def goto(s, i, x, y, face):
        s.start.seek(0); s.p.load_state(s.start)
        for k in range(0x1f): s.m[0xc155 + k] = 1     # every story flag set: no swapped maps and no events
        s.setw(0xc142, i); s.setw(0xc144, x * 8); s.setw(0xc146, y * 8); s.m[0xc148] = FACE[face]; s.m[0xc45b] = s.m[0xd5c4] = s.m[0xd58c] = s.m[0xd58b] = 0; s.m[0xd5d2] = 0x8f
        for _ in range(400):
            s.tick(1)
            if s.m[0xd586] == 1 and s.m[0xd58b] & 127 == 1 and s.w(0xc142) == i and s.w(0xc144) == x * 8: break
        s.m[0xd590] = 0; s.tick(12)
    def where(s): return s.w(0xc142), s.w(0xc144) // 8, s.w(0xc146) // 8
