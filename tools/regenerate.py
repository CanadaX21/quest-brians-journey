"""Regenerate the labelled disassembly of Quest: Brian's Journey.

    python tools/regenerate.py

1. Works out labels for text, tables and sprites from the ROM and adds labels/names.sym.
2. Runs mgbdis on a temporary copy of the ROM (rom/ is only ever read).
3. Turns the sprite images into readable 8x16 sheets and writes a Makefile that works on Windows.
4. Rebuilds the ROM and compares it with the original.

The result is only put in place if the rebuilt ROM is identical. An existing disassembly folder is never
deleted: it is renamed to disassembly_old_<date>, so your edits are safe.
"""
import argparse, datetime, hashlib, os, pathlib, re, shutil, struct, subprocess, sys, tempfile, zlib

from rom import ROOT, find_rom

BANK = 0x4000

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--rom', type=pathlib.Path)
ap.add_argument('--mgbdis', type=pathlib.Path, default=ROOT / 'mgbdis-3.0' / 'mgbdis.py')
ap.add_argument('--out', type=pathlib.Path, default=ROOT / 'disassembly')
args = ap.parse_args()
args.rom = args.rom or find_rom()
args.mgbdis = args.mgbdis.resolve()
if not args.mgbdis.exists():
    sys.exit('mgbdis 3.0 is missing: unpack it as mgbdis-3.0/ here, or give --mgbdis PATH. See docs/BUILDING.md.')

rom = args.rom.read_bytes()
MD5 = '93ff3f6b4bfe0a138d8a8897899e8cb0'
if hashlib.md5(rom).hexdigest() != MD5:
    sys.exit('This is not the ROM these labels were made for (MD5 differs).')


def bank(n):
    return rom[n * BANK:(n + 1) * BANK]


# ------------------------------------------------------------------ character table
CHARS = {0x69 + i: chr(97 + i) for i in range(26)}
CHARS.update({0x83 + i: str(i) for i in range(10)})
CHARS.update({0x97: ' ', 0xd3: '.', 0xd4: ',', 0x90: '?', 0x8f: '!', 0x91: '-', 0x9a: "'", 0xd9: ':',
              0x95: '[', 0x96: ']', 0xd6: '<lt>', 0xd7: '<gt>',
              0xda: '<semicolon>', 0xdb: '<down>', 0xdc: '<up>', 0xdd: '<right>', 0xde: '<left>',
              # control codes without extra bytes
              0xf2: '<mapmusic>', 0xf3: '<heal>', 0xf9: '<stop>', 0xfa: '<fadein>', 0xfb: '<fadeout>',
              0xfd: '<line>', 0xfe: '<page>'})
# control codes with extra bytes: (parameter bytes, big-endian addresses)
CODES = {0xf4: (1, 0), 0xf5: (1, 0), 0xf6: (1, 2), 0xf7: (1, 2), 0xf8: (1, 0), 0xfc: (0, 2)}
SIGNPOSTS = 0x462f  # bank 14: table of signpost messages, read by 00:07xx

labels, blocks = {}, {}  # (bank, address) -> name / block definition
unknown = 0


def label(b, a, name):
    labels.setdefault((b, a), name)


def block(b, a, kind, length, extra=''):
    assert length > 0 and (b, a) not in blocks
    blocks[b, a] = '.%s:%x%s' % (kind, length, extra)


def text_region(b, start, end, prefix):
    """Split one run of text into text blocks (one per page) and data blocks (codes with extra bytes)."""
    global unknown
    k = bank(b)
    word = lambda i: k[i] << 8 | k[i + 1]
    i, end = start - BANK, end - BANK
    seen, starts, targets = set(), [start], []
    run = None  # start of the current text block

    def flush():
        nonlocal run
        if run is not None and i > run:
            block(b, BANK + run, 'text', i - run, ':cm=quest')
        run = None

    def data(length):
        nonlocal i
        flush()
        block(b, BANK + i, 'data', length)
        i += length

    while i < end:
        here = BANK + i
        seen.add(here)
        x = k[i]
        if b == 0x14 and here == SIGNPOSTS:
            n = 0
            while 0x45 <= k[i + n] <= 0x46:
                label(b, word(i + n), 'Signpost_%02x_%04x' % (b, word(i + n)))
                n += 2
            label(b, here, 'SignpostTable')
            data(n)
            starts.append(BANK + i)
        elif x == 0xff:
            data(3)
            starts.append(BANK + i)
        elif x in CODES:
            p, a = CODES[x]
            targets += [word(i + 1 + p + 2 * j) for j in range(a)]
            n, j = 1 + p + 2 * a, i + 1 + p + 2 * a
            if x == 0xf4 and ((word(j) in seen and 0 <= here - word(j) < 0x600) or word(j) == BANK + j + 2):
                n += 2
                starts.append(BANK + i + n)
            data(n)
        elif x == 0xf9 and word(i + 1) in seen and 0 <= here - word(i + 1) < 0x600:
            data(3)
            starts.append(BANK + i)
        else:
            if x not in CHARS:
                unknown += b != 0x06  # bank 06 ends with untranslated text
            if run is None:
                run = i
            i += 1
            if x == 0xfe:
                flush()
    flush()
    stop = BANK + i
    starts = [s for s in starts if s < stop]
    for s in starts:
        plain = ''
        j = s - BANK
        while j < i and len(plain) < 14:
            if k[j] in CODES:
                j += 1 + CODES[k[j]][0] + 2 * CODES[k[j]][1]
                continue
            plain += CHARS.get(k[j], '#')
            j += 1
        who = re.match(r'([a-z]+):', plain)
        label(b, s, '%s_%02x_%04x%s' % (prefix, b, s, '_' + who[1] if who else ''))
    for t in targets:
        assert t in seen, 'branch to %02x:%04x is not on a character' % (b, t)
        label(b, t, 'Branch_%02x_%04x' % (b, t))
    if stop < 2 * BANK and not any(k[i:]):
        block(b, stop, 'data', 2 * BANK - stop)
    return len(starts)


def used(b):
    return BANK + len(bank(b).rstrip(b'\0'))


def last_end(b, lowest):
    """End of the last message that closes with FF + an address shortly before it."""
    k = bank(b)
    return max(BANK + i + 3 for i in range(lowest - BANK, BANK - 2)
               if k[i] == 0xff and lowest <= (k[i + 1] << 8 | k[i + 2]) and 0 < BANK + i - (k[i + 1] << 8 | k[i + 2]) < 0x200)


counts = {b: text_region(b, BANK, used(b), 'Msg') for b in (0x14, 0x15, 0x16, 0x17)}
counts[0x18] = text_region(0x18, BANK, 0x470e, 'Msg')
counts[0x06] = text_region(0x06, 0x7996, last_end(0x06, 0x7996), 'Menu')

# ------------------------------------------------------------------ message tables, bank 05
k5 = bank(5)
lists = {}  # one list of messages per story event (the number after the EVENT text code)
for m in range(30):
    a = 0x7922 + 2 * m - BANK
    lists.setdefault(k5[a] << 8 | k5[a + 1], []).append('%02x' % m)
label(5, 0x7922, 'TextTableByEvent')
for a, m in lists.items():
    label(5, a, 'TextTable_Event_' + '_'.join(m))
block(5, 0x7922, 'data', 0x7b88 - 0x7922)
# event scripts: one label each, the rest of 05:4e49-7921 is all script data (decoded by dump_events.py)
label(5, 0x4e49, 'EventTable')
for e in range(31):
    label(5, k5[0x4e49 + 2 * e - BANK] << 8 | k5[0x4e49 + 2 * e + 1 - BANK], 'Event_%02x' % e)
label(5, 0x75e9, 'SharedSceneTable')
for e in range(2):
    label(5, k5[0x75e9 + 2 * e - BANK] << 8 | k5[0x75e9 + 2 * e + 1 - BANK], 'SharedScene_%d' % e)
block(5, 0x4e49, 'data', 0x7922 - 0x4e49)

# ------------------------------------------------------------------ sprites and empty banks
SHEETS = [  # bank, start, end, columns, name
    (0x13, 0x5400, 0x6a00, 16, 'EffectSprites_13'), (0x19, 0x4000, 0x7c00, 16, 'CharacterSprites_19')]
# Monsters: every sprite set is followed by 8-byte palettes, so the sets do not share one tile grid.
# The monster records at 08:5006 give the address, tile count and palette address of each set.
k8 = bank(8)
pieces = {}  # (bank, start) -> (end, sheet columns or None for a palette, name)
records = [k8[0x5006 + 38 * m - BANK:][:38] for m in range(86)]
palettes = sorted({(r[9], r[5] << 8 | r[6]) for r in records})
for m in range(86):
    r = records[m]
    n, g, p, tiles, b = [r[o] << 8 | r[o + 1] for o in (0, 3, 5)] + [r[7], r[9]]
    name = ''.join(CHARS.get(c, '') for c in k8[n - BANK:k8.index(0xf9, n - BANK)])
    name = re.sub('[^a-z]+', '_', name).strip('_')
    label(8, 0x5006 + 38 * m, 'Monster_%02d_%s' % (m, name))
    # hell hound asks for 54 tiles although its palettes start after 52, so stop at the first palette
    tiles = min([tiles] + [(a - g) // 16 for c, a in palettes if c == b and a > g])
    pairs = tiles // 2
    cols = max([c for c in range(4, 17) if pairs % c == 0], default=pairs)
    old = pieces.setdefault((b, g), (g + tiles * 16, cols, 'Sprites_%02x_%04x_%s' % (b, g, name)))
    assert tiles % 2 == 0 and old[0] == g + tiles * 16
    pieces.setdefault((b, p), (p + 8, None, 'Palette_%02x_%04x' % (b, p)))
ends = {}
for (b, a), (e, cols, name) in sorted(pieces.items()):
    assert a == ends.get(b, BANK), 'gap or overlap in monster sprites at %02x:%04x' % (b, a)
    ends[b] = e
    if cols:
        SHEETS.append((b, a, e, cols, name))
    else:
        label(b, a, name)
        block(b, a, 'data', 8)
for b, s, e, cols, name in SHEETS:
    label(b, s, name + '_8x16')
    block(b, s, 'image', e - s, ':w%d,pe4' % (cols * 8))
for b, s, name in ((0x09, ends[9], None), (0x0a, ends[10], None), (0x0b, ends[11], None), (0x0c, ends[12], 'Unknown_0c_%04x' % ends[12]), (0x19, 0x7c00, None),
                   (0x13, 0x6a00, 'Unknown_13_6a00'), (0x1b, 0x4000, 'Empty_1b'), (0x1c, 0x4000, 'Empty_1c')):
    block(b, s, 'data', 2 * BANK - s)
    if name:
        label(b, s, name)
label(0x13, 0x4000, 'Unknown_13_4000')
block(0x13, 0x4000, 'data', 0x1400)

# ------------------------------------------------------------------ one label per spell record
k10, k14 = bank(0x10), bank(0x14)
for m in range(60):
    a = 0x6d75 + 31 * m
    n = (k10[a - BANK] << 8 | k10[a - BANK + 1]) - BANK
    name = ''.join(CHARS.get(c, '') for c in k14[n:k14.index(0xf9, n)]).replace('<line>', ' ')
    label(0x10, a, 'Spell_%02d_%s' % (m, re.sub('[^a-z0-9]+', '_', name).strip('_')))
for a in range(0x752f, 0x77f8, 31):
    label(0x10, a, 'MonsterAttack_%04x' % a)

# ------------------------------------------------------------------ songs and sounds (decoded by extract_music.py)
k1, k2 = bank(1), bank(2)
little = lambda k, a: k[a - BANK] | k[a - BANK + 1] << 8
for n in range(23 + 37):
    b, k = (2, k2) if 11 <= n < 23 else (1, k1)
    h = little(k1, 0x727f + 2 * n) if n < 23 else little(k1, 0x7235 + 2 * (n - 23))
    name = 'Song_%02x' % (0x81 + n) if n < 23 else 'Sound_%02x' % (n - 22)
    label(b, h, name)
    for c in range(4):
        if little(k, h + 2 * c):
            label(b, little(k, h + 2 * c), '%s_%s' % (name, ('Square1', 'Square2', 'Wave', 'Drums')[c]))
for n in range(78):
    label(1, little(k1, 0x7414 + 2 * n), 'DrumPattern_%02x' % n)
for n in range(14):
    label(1, little(k1, 0x72ad + 2 * n), 'Instrument_%02x' % (0x80 + n))
block(1, 0x47f4, 'data', 0x8000 - 0x47f4)
block(2, BANK, 'data', BANK)

# ------------------------------------------------------------------ one label per map header
for m in range(208):
    label(3, 0x428a + 37 * m, 'MapHeader_%03d' % m)

# ------------------------------------------------------------------ add the hand-written names
ram = []
for n, line in enumerate((ROOT / 'labels' / 'names.sym').read_text(encoding='utf-8').splitlines(), 1):
    if not line.strip() or line.lstrip().startswith(';'):
        continue
    m = re.fullmatch(r'\s*([0-9a-fA-F]{1,2}):([0-9a-fA-F]{4})\s+(\S+)\s*', line)
    if not m:
        sys.exit('labels/names.sym line %d is not "BANK:ADDRESS Name": %s' % (n, line))
    key = int(m[1], 16), int(m[2], 16)
    if m[3].startswith('.') and ':' in m[3]:
        blocks[key] = m[3]
    else:
        labels[key] = m[3]
        if key[1] >= 0x8000:
            ram.append((key[1], m[3]))
names = list(labels.values())
dupes = sorted({x for x in names if names.count(x) > 1})
if dupes:
    sys.exit('Names used twice: ' + ', '.join(dupes))

sym = ['; Generated by regenerate.py. Put your own names in names.sym instead.']
for key in sorted(set(labels) | set(blocks)):
    sym += ['%02x:%04x %s' % (*key, d[key]) for d in (labels, blocks) if key in d]
charmap = ['NEWCHARMAP quest'] + ['CHARMAP "%s", $%02x' % (CHARS[c], c) for c in sorted(CHARS)]


# ------------------------------------------------------------------ helper files for the disassembly folder
def sheet_png(data, cols):
    """8x16 sprites side by side: tile 0 above tile 1, then the next pair to the right."""
    tiles = len(data) // 16
    width, height = cols * 8, tiles // cols * 8
    px = [bytearray(width) for _ in range(height)]
    for t in range(tiles):
        tx, ty = t // 2 % cols, t // (2 * cols) * 2 + t % 2
        for y in range(8):
            lo, hi = data[t * 16 + y * 2], data[t * 16 + y * 2 + 1]
            for x in range(8):
                px[ty * 8 + y][tx * 8 + x] = (lo >> (7 - x) & 1) | (hi >> (7 - x) & 1) << 1
    chunk = lambda t, c: struct.pack('>I', len(c)) + t + c + struct.pack('>I', zlib.crc32(t + c))
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 3, 0, 0, 0))
            + chunk(b'PLTE', bytes(v for g in (255, 170, 85, 0) for v in (g, g, g)))
            + chunk(b'IDAT', zlib.compress(b''.join(b'\0' + bytes(r) for r in px), 9)) + chunk(b'IEND', b''))


HELPER = '''"""Build helper used by the Makefile."""
import hashlib, pathlib, struct, sys

if sys.argv[1] == 'sprites':      # sprites SHEET.png TILES.2bpp: row order -> 8x16 sprite order
    cols = struct.unpack('>I', open(sys.argv[2], 'rb').read(20)[16:])[0] // 8
    path = pathlib.Path(sys.argv[3])
    d = path.read_bytes()
    n = len(d) // 16
    where = lambda t: (t // (2 * cols) * 2 + t % 2) * cols + t // 2 % cols
    path.write_bytes(b''.join(d[where(t) * 16:where(t) * 16 + 16] for t in range(n)))
elif sys.argv[1] == 'check':      # check ROM
    h = hashlib.md5(open(sys.argv[2], 'rb').read()).hexdigest()
    print(h, sys.argv[2])
    print('Identical to the original ROM.' if h == 'ORIGINAL_MD5' else 'Different from the original ROM (expected if you edited something).')
elif sys.argv[1] == 'clean':
    for f in [pathlib.Path(n) for n in ('game.o', 'game.gbc', 'game.sym', 'game.map')] + list(pathlib.Path('gfx').glob('*.2bpp')):
        f.unlink(missing_ok=True)
'''.replace('ORIGINAL_MD5', MD5)

images = ['gfx/%s_8x16.2bpp' % s[4] for s in SHEETS]
for key, d in sorted(blocks.items()):  # plain images added in names.sym
    if d.startswith('.image') and not labels.get(key, '').endswith('_8x16'):
        if key not in labels or '1bpp' in d:
            sys.exit('names.sym: the image at %02x:%04x needs a name and must be 2bpp' % key)
        images.append('gfx/%s.2bpp' % labels[key])
MAKEFILE = '''PYTHON ?= python
IMAGES = %s

all: game.gbc

gfx/%%_8x16.2bpp: gfx/%%_8x16.png
	rgbgfx --colors embedded -o $@ $<
	$(PYTHON) build_helper.py sprites $< $@

gfx/%%.2bpp: gfx/%%.png
	rgbgfx --colors embedded -o $@ $<

game.o: game.asm hardware.inc charmap.asm ram.inc $(wildcard bank_*.asm) $(IMAGES)
	rgbasm -o game.o game.asm

game.gbc: game.o
	rgblink -n game.sym -m game.map -o $@ $<
	rgbfix -v -p 255 $@
	@$(PYTHON) build_helper.py check $@

clean:
	$(PYTHON) build_helper.py clean

.PHONY: all clean
.DELETE_ON_ERROR:
''' % ' '.join(images)


def edit(path, fn):
    path.write_text(fn(path.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    copy, out = tmp / args.rom.name, tmp / 'disassembly'
    shutil.copyfile(args.rom, copy)
    copy.with_suffix('.sym').write_text('\n'.join(sym) + '\n', encoding='ascii')
    (tmp / 'charmap.asm').write_text('\n'.join(charmap) + '\n', encoding='ascii')
    print('Running mgbdis (%d labels, %d blocks)...' % (len(labels), len(blocks)), flush=True)
    r = subprocess.run([sys.executable, '-B', str(args.mgbdis), '--character-map-path', str(tmp / 'charmap.asm'),
                        '--output-dir', str(out), str(copy)], cwd=tmp, capture_output=True, text=True)
    if r.returncode or 'Ignored invalid' in r.stdout:
        sys.exit('mgbdis failed:\n' + r.stdout[-3000:] + r.stderr[-3000:])

    for p in out.glob('bank_*.asm'):  # mgbdis writes gfx\\name on Windows, which RGBDS cannot read
        if 'INCBIN' in p.read_text(encoding='utf-8'):
            edit(p, lambda t: re.sub(r'INCBIN "gfx\\+', 'INCBIN "gfx/', t))
    for b, s, e, cols, name in SHEETS:
        (out / 'gfx' / (name + '_8x16.png')).write_bytes(sheet_png(bank(b)[s - BANK:e - BANK], cols))
    (out / 'ram.inc').write_text('; Generated from labels/names.sym\n' + ''.join('DEF %s EQU $%04x\n' % (n, a) for a, n in sorted(ram)), encoding='ascii')
    edit(out / 'game.asm', lambda t: t.replace('INCLUDE "hardware.inc"', 'INCLUDE "hardware.inc"\nINCLUDE "ram.inc"', 1))
    (out / 'Makefile').write_text(MAKEFILE, encoding='ascii', newline='\n')
    (out / 'build_helper.py').write_text(HELPER, encoding='ascii', newline='\n')

    print('Rebuilding the ROM...', flush=True)
    r = subprocess.run(['make', '-C', str(out), 'PYTHON="%s"' % pathlib.Path(sys.executable).as_posix()], capture_output=True, text=True)
    built = out / 'game.gbc'
    if r.returncode or not built.exists():
        sys.exit('Build failed, nothing was changed:\n' + (r.stdout + r.stderr)[-4000:])
    if built.read_bytes() != rom:
        sys.exit('The rebuilt ROM differs from the original, nothing was changed.')
    if (r.stderr or '').strip():
        print('Build messages:\n' + r.stderr[-2000:])
    subprocess.run([sys.executable, 'build_helper.py', 'clean'], cwd=out, check=True)

    if args.out.exists():
        old = args.out.with_name(args.out.name + datetime.datetime.now().strftime('_old_%Y%m%d_%H%M%S'))
        args.out.rename(old)
        print('Kept the previous folder as', old)
    shutil.copytree(out, args.out)
    for n, t in (('quest.sym', sym), ('charmap.asm', charmap)):
        (ROOT / 'labels' / n).write_text('\n'.join(t) + '\n', encoding='ascii')

print('Messages per bank:', {'%02x' % b: n for b, n in counts.items()}, '| unexplained text bytes:', unknown)
print('Rebuilt ROM is identical to the original. Output:', args.out)
