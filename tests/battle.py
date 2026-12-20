"""Battle tools: start a chosen monster group from the saved field position, log turns and hits."""
import io
from lab import Lab
KEY = dict(fire='up', wind='right', water='down', earth='left')
class Battle(Lab):
    def __init__(s, group, state='field.state', setup=None, seed=None):
        super().__init__(state); s.group = group; s.hits = []; s.turns = []; s.casts = []; s.frames = 0; s.walks = []
        if setup: setup(s)
        s.hook(0, 0x3047, lambda: setattr(s.r, 'HL', s.group))
        s.hook(0xf, 0x54af, s._staff); s.hook(0xf, 0x55f1, s._spell); s.hook(0, 0x359c, s._cast); s.hook(0, 0x3636, lambda: s.turns.append(('end', s.frames)))
        s.hook(8, 0x41bb, lambda: s.turns.append(('monster', s.m[s.w(0xc568) + 1] << 8 | s.m[s.w(0xc568) + 2], s.frames)))
        s.hook(0, 0x374f, lambda: s.turns.append(('brian', s.frames)))
        s.m[0xd590] = 1; s.m[0xd591] = 0; s.m[0xd82f] = 1
        for k in range(40):
            s.press(('down', 'up')[k & 1], 6, 4)
            if s.m[0xd586] in (2, 3): break
        for k in range(600):
            s.tick(1)
            if s.m[0xd586] == 3 and s.m[0xd58b] & 127 == 1: break
        s.ready = s.m[0xd586] == 3
    def slot(s, a): return dict(hpmax=s.w(a + 0x17), hp=s.w(a + 0x19), agi=s.w(a + 0x1b), df=s.w(a + 0x1d), atk=s.w(a + 0x1f), el=s.m[a + 0x21], y=s.m[a + 3], x=s.m[a + 4], rec=s.w(a + 1))
    def bc(s): return s.r.B << 8 | s.r.C
    def _staff(s): a, t = s.w(0xcb23), s.w(0xcb25); s.hits.append(('staff', s.slot(a), s.slot(t), s.bc(), None))
    def _spell(s):
        a, t = s.w(0xcb23), s.w(0xcb25)
        s.hits.append(('monster spell' if s.m[0xcb27] else 'spell', s.slot(a), s.slot(t), s.bc(), dict(el=s.m[0xcb02], power=s.m[0xcb0a], levels=[s.m[0xc10e + i] for i in range(4)], block=s.m[0xc612])))
    def _cast(s): s.casts.append((s.r.HL, s.frames, s.w(0xc568), s.slot(s.w(0xc568)), (s.m[0xc45c], s.m[0xc45d])))
    def run(s, n):
        for _ in range(n): s.tick(1); s.frames += 1
    def monsters(s): return [(0xc615 + 62 * i if i == 0 else s.m[0x33d + 2 * i] << 8 | s.m[0x33e + 2 * i]) for i in range(s.m[0xc588])]
def strong(s):
    for i in range(4): s.m[0xc10e + i] = 45
    for a in (0xc100, 0xc102, 0xc104, 0xc106): s.setw(a, 300)
    s.setw(0xc108, 100); s.setw(0xc10a, 100)
def ready(b):
    """Wait until Brian can act (or give up after 3000 frames)."""
    n = 0
    for _ in range(3000):
        n = n + 1 if b.m[0xc566] == 0 and b.m[0xd58b] & 127 == 1 and b.m[0xcb27] == 2 and b.m[0xc574] == 0 and b.m[0xcc22] == 0 else 0; b.run(1)
        if n >= 25: return True
def cast(b, *els):
    b.press('b', 6, 34)
    for e in els: b.press(KEY[e], 6, 34)
    b.p.button('a', 6); f = 0
    while b.m[0xcb27] != 0 and f < 60: b.run(1); f += 1
    f = 0
    while b.m[0xcb27] == 0 and b.m[0xd586] == 3 and f < 1500: b.run(1); f += 1
def place(b, y, x):
    """Put Brian somewhere: on the screen (c45c, c45d) and in his battle record (c5da, c5db), which attacks aim at."""
    b.m[0xc45c] = b.m[0xc5da] = y; b.m[0xc45d] = b.m[0xc5db] = x
def snap(b): o = io.BytesIO(); b.p.save_state(o); return o
def back(b, o, rnd): o.seek(0); b.p.load_state(o); b.m[0xd82c] = rnd.randrange(256); b.m[0xd522] = rnd.randrange(256)
