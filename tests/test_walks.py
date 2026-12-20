"""Story commands 01 and 10: does a character or Brian move distance x speed pixels in the direction of the 4th value? python test_walks.py EVENT [n]      (plays the scene with test_story.py and measures every walk)"""
import contextlib, io, runpy, sys
import lab
V = {1: (1, 0), 2: (-1, 0), 3: (0, -1), 4: (0, 1)}; going, done, brian, why = {}, [], [], []
class Watched(lab.Lab):
    def __init__(s, *a, **k):
        super().__init__(*a, **k); going.clear(); done.clear(); brian.clear(); why.clear(); at = lambda p: (s.w(p + 9), s.w(p + 11)); slot = lambda n: s.m[0x323 + 2 * n] << 8 | s.m[0x324 + 2 * n]
        def command():
            q = [s.m[s.r.HL + i] for i in range(5)]
            if q[1] and q[3] in V: going[slot(q[0])] = at(slot(q[0])), q
        def brian_command():
            q = [s.m[s.r.HL + i] for i in range(4)]
            if q[0]: going['Brian'] = (s.w(0xc144), s.w(0xc146)), [0, q[0], q[1], q[2] + 1, q[3]]
        def each_frame():
            if 'Brian' in going and s.m[0xc45b] == 0: (x, y), q = going.pop('Brian'); brian.append((q, (s.w(0xc144) - x, s.w(0xc146) - y))); why.append((s.w(0xc142), s.w(0xc144) // 8, s.w(0xc146) // 8))
            for p in [p for p in going if p != 'Brian' and s.m[p + 13] == 0]: (x, y), q = going.pop(p); n = at(p); done.append((q, (n[0] - x, n[1] - y)))
        s.hook(5, 0x4575, command); s.hook(5, 0x4839, brian_command); s.hook(0, 0x0205, each_frame); s.hook(5, 0x453d, lambda: going.pop(slot(s.m[s.r.HL]), None)); s.hook(0, 0x2bc4, going.clear)      # a new character or map ends a walk
lab.Lab = Watched; sys.argv[0] = 'test_story.py'
with contextlib.redirect_stdout(io.StringIO()), contextlib.suppress(SystemExit): runpy.run_path('test_story.py', run_name='__main__')
new = [d == tuple(v * q[1] * q[4] for v in V[q[3]]) for q, d in done]; looks = [q[2] != q[3] for q, _ in done]; fast = [q[4] != 1 for q, _ in done]
print('event %s: %d walks, %d as expected; %d looking another way, %d of them as expected; %d at another speed, %d of them as expected' % (sys.argv[1], len(done), sum(new), sum(looks), sum(a and b for a, b in zip(new, looks)), sum(fast), sum(a and b for a, b in zip(new, fast))), [x for x, ok in zip(done, new) if not ok][:3] or '')
good = [d == tuple(v * q[1] * q[4] for v in V[q[3]]) for q, d in brian]; 
def ahead(m, x, y, d):      # collision values of the two tiles in front of him; 80 and up and people (10-19) stop him
    from walk import grid
    g, w, h = grid(m); dx, dy = V[d]; return ' '.join('%02x' % g[(y + (j if dx else 2 if dy > 0 else -1)) * w + x + (j if dy else 2 if dx > 0 else -1)] for j in (0, 1))
short = [(q[1], 'went %d' % (abs(d[0]) + abs(d[1])), 'in front: ' + ahead(*p, q[3])) for (q, d), p, ok in zip(brian, why, good) if not ok]
print('   Brian: %d walks, %d as expected' % (len(brian), sum(good)), 'cut short: %s' % short if short else '')
