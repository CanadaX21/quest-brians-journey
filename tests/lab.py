"""Small lab around PyBoy for testing Quest: Brian's Journey. Works on a scratch copy of the ROM."""
import io, json, os, pathlib, shutil, struct, sys, zlib
import numpy as np
from pyboy import PyBoy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = pathlib.Path(HERE).parent; DATA = ROOT / 'data'; sys.path.insert(0, str(ROOT / 'tools')); WORK = os.path.join(HERE, 'work')
from rom import find_rom
ROM = find_rom(); COPY = os.path.join(WORK, 'game.gbc'); os.makedirs(os.path.join(WORK, 'states'), exist_ok=True)
if not os.path.exists(COPY): shutil.copyfile(ROM, COPY)
def png(a):
    """A picture (height x width x 3) as PNG data."""
    a = a.astype(np.uint8); h, w, _ = a.shape; raw = b''.join(b'\0' + a[y].tobytes() for y in range(h)); ch = lambda t, c: struct.pack('>I', len(c)) + t + c + struct.pack('>I', zlib.crc32(t + c))
    return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')
class Lab:
    def __init__(s, state=None, rom=COPY):
        s.p = PyBoy(rom, window='null', sound_emulated=False, cgb=True, log_level='ERROR'); s.p.set_emulation_speed(0); s.m = s.p.memory; s.r = s.p.register_file
        if state: s.load(state)
    def load(s, name):
        with open(os.path.join(WORK, 'states', name), 'rb') as f: s.p.load_state(f)
    def save(s, name):
        os.makedirs(os.path.join(WORK, 'states'), exist_ok=True)
        with open(os.path.join(WORK, 'states', name), 'wb') as f: s.p.save_state(f)
    def tick(s, n=1, render=False): s.p.tick(n, render, False)
    def press(s, b, hold=4, wait=8): s.p.button(b, hold); s.tick(hold + wait)
    def w(s, a): return s.m[a] << 8 | s.m[a + 1]
    def setw(s, a, v): s.m[a] = v >> 8; s.m[a + 1] = v & 255
    def hook(s, b, a, f): s.p.hook_register(b, a, lambda _: f(), None)
    def shot(s, name):
        s.tick(1, True); open(os.path.join(WORK, name), 'wb').write(png(s.p.screen.ndarray[:, :, :3]))
    def info(s): return dict(state=s.m[0xd586], sub=s.m[0xd58b] & 127, map=s.w(0xc142), x=s.w(0xc144), y=s.w(0xc146), event=s.m[0xd2c3], flags=[i for i in range(0x1f) if s.m[0xc155 + i]])
