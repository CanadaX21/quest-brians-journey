"""Export the music and sounds of Quest: Brian's Journey.

    python extract_music.py        writes data/songs.csv, data/sounds.csv and data/music/*.mid, *.wav

The .wav files are made by a small imitation of the Game Boy sound chip (needs numpy; without it only MIDI is written).
Needs the files made by extract_data.py and dump_events.py. Only reads the ROM.
"""
import collections, csv, pathlib, re, struct, wave

from rom import ROOT, find_rom

rom = find_rom().read_bytes()
byte = lambda b, a: rom[b * 0x4000 + a - 0x4000]
word = lambda b, a: byte(b, a) | byte(b, a + 1) << 8
TICKS = 4194304 / 70224  # about 59.7: the main loop updates the music once per screen frame (00:022e), measured in an emulator
SOUNDS, SONGS, INSTRUMENTS, DRUMS, PATTERNS = 0x7235, 0x727f, 0x72ad, 0x7402, 0x7414
PITCH = [byte(1, 0x47f4 + 2 * i) << 8 | byte(1, 0x47f5 + 2 * i) for i in range(0x4e)]
WAVES = [[n for x in rom[0x4000 + word(1, 0x4886 + 2 * i) - 0x4000:][:16] for n in (x >> 4, x & 15)] for i in range(5)]
CHANNELS = ('square 1', 'square 2', 'wave', 'drums')


def gate(mode, length):
    """Articulation 50-57: how much of a note sounds before it is cut (01:430a)."""
    return {0: length, 1: length - 1, 2: length >> 1, 4: length - 2}.get(mode, 1)


def play(b, start, channel, limit=None):
    """Run one channel. Returns (notes, intro ticks, loop ticks or None, end address)."""
    a, t, mode, instrument, shape = start + 4, 0, 0, None, 1  # wave 1 is loaded at start-up (01:4000); six songs rely on that
    duty, volume = byte(b, start + 1), byte(b, start + 2)
    loop, loop_t, back, second, after, top = a, 0, None, False, None, a
    notes, first = [], None
    for _ in range(200000):
        if limit is not None and t >= limit:
            break
        x = byte(b, a)
        a += 1
        top = max(top, a)
        if x == 0xff:
            if limit is None or t == loop_t:
                return notes, loop_t, t - loop_t, top
            a = loop
        elif x == 0xf0:
            return notes, t, None, top
        elif x == 0xb0:
            loop, loop_t = a, t
        elif x == 0xb1:
            back, second = a, False
        elif x == 0xb2:
            a = after if second else a
        elif x == 0xb3:
            after, second, a = a, not second, back
        elif channel == 3:  # the drum channel is a list of pattern numbers
            p = word(1, PATTERNS + 2 * x)
            while byte(1, p) != 0xff:
                if byte(1, p) < 0x50:
                    if byte(1, p):
                        notes.append((t, byte(1, p + 1), byte(1, p + 1), byte(1, p), None, 0, 0, 0))
                    t += byte(1, p + 1)
                    p += 2
                else:
                    assert byte(1, p) < 0x60, hex(p)
                    p += 1
        elif x < 0x50:
            length = byte(b, a)
            a += 1
            if x >= 2:
                notes.append((t, length, max(1, gate(mode, length)), x - 2, instrument, duty, volume, shape))
            t += length
        elif x < 0x60:
            mode = x & 7
        elif x < 0x80:
            a += 1
        elif x < 0xa0:
            instrument = x & 0x7f
        elif x < 0xb0:
            shape = x & 15
        else:
            raise ValueError('unknown command %02x at %02x:%04x' % (x, b, a - 1))
    return notes, loop_t, None, top


def header(b, h):
    """Four channel addresses. The game skips a channel when the LOW byte is 00 (00:1206), even if the address is real."""
    return [word(b, h + 2 * c) for c in range(4)]


# ------------------------------------------------------------------ MIDI
def midi(path, title, parts):
    def number(n):
        out = [n & 127]
        while n > 127:
            n >>= 7
            out.insert(0, n & 127 | 128)
        return bytes(out)

    def track(events):
        body, last = b'', 0
        for t, _, e in sorted(events, key=lambda v: (v[0], v[1])):
            body += number(t - last) + e
            last = t
        return b'MTrk' + struct.pack('>I', len(body) + 4) + body + b'\0\xff\x2f\0'

    # 32 MIDI ticks per quarter, with the length of a quarter set so that one MIDI tick is one screen frame, as in the game
    tracks = [track([(0, 0, b'\xff\x51\x03' + round(32e6 / TICKS).to_bytes(3, 'big')), (0, 0, b'\xff\x03' + number(len(title)) + title.encode())])]
    general = {1: 42, 2: 38, 3: 46, 4: 49, 5: 42, 6: 36, 7: 38, 8: 49}  # nearest General MIDI drums, chosen by ear of the settings, not from the game
    for c, notes in parts:
        ch = (0, 1, 2, 9)[c]
        ev = [(0, 0, bytes((0xc0 | ch, (80, 80, 33, 0)[c]))), (0, 0, b'\xff\x03' + number(len(CHANNELS[c])) + CHANNELS[c].encode())]
        for t, length, sounding, n, *_ in notes:
            key = general.get(n, 42) if c == 3 else n + (24 if c == 2 else 36)
            ev += [(t, 2, bytes((0x90 | ch, key, 90))), (t + max(1, min(sounding, length)), 1, bytes((0x80 | ch, key, 0)))]
        tracks.append(track(ev))
    path.write_bytes(b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), 32) + b''.join(tracks))


# ------------------------------------------------------------------ WAV
RATE, OVER = 32000, 4
try:
    import numpy as np
except ImportError:
    np = None


def envelope(n, length, sounding, default_duty, default_volume):
    """(duty, volume) for every tick of a note: an instrument is a list of duty, volume, ticks; FE marks and FF repeats (01:472b)."""
    out = []
    if n is None:
        out = [(default_duty >> 6, default_volume >> 4)] * length
    else:
        p = mark = word(1, INSTRUMENTS + 2 * n)
        while len(out) < length:
            x = byte(1, p)
            if x == 0xfe:
                p += 1
                mark = p
            elif x == 0xff:
                p = mark
            elif x == 0xfd:
                p += 2
            else:
                out += [(x >> 6, byte(1, p + 1) >> 4)] * max(1, byte(1, p + 2))
                p += 3
    return [v if i < sounding else (v[0], 1) for i, v in enumerate(out[:length])]  # squares fade to volume 1 after the gate


def render(parts, ticks):
    per = round(RATE / TICKS) * OVER
    mix = np.zeros(ticks * per + per, np.float32)
    lfsr, bits = 0x7fff, []
    for _ in range(32767):
        bits.append(1 - (lfsr & 1))
        lfsr = lfsr >> 1 | ((lfsr ^ lfsr >> 1) & 1) << 14
    noise = np.array(bits, np.float32) * 2 - 1
    for c, notes in parts:
        for t, length, sounding, n, instrument, duty, volume, shape in notes:
            length = min(length, ticks - t)
            if length <= 0:
                continue
            i = np.arange(length * per, dtype=np.float64) / (RATE * OVER)
            if c == 3:
                poly, env = byte(1, DRUMS + 2 * n), byte(1, DRUMS + 2 * n + 1)
                hz = 524288 / (poly & 7 or .5) / 2 ** ((poly >> 4) + 1)
                wav = noise[(i * hz).astype(np.int64) % (127 if poly & 8 else 32767)]
                step = np.floor(i * 64 / (env & 7)) if env & 7 else 0
                wav = wav * np.clip((env >> 4) + (step if env & 8 else -step), 0, 15) / 15
            elif c == 2:
                phase = i * 65536 / (2048 - PITCH[n]) % 1
                wav = np.array(WAVES[shape], np.float32)[(phase * 32).astype(np.int64)] / 7.5 - 1
                wav = np.where(i * TICKS < sounding, wav, 0)
            else:
                steps = envelope(instrument, length, sounding, duty, volume)
                phase = i * 131072 / (2048 - PITCH[n]) % 1
                wide = np.repeat(np.array([(.125, .25, .5, .75)[d] for d, _ in steps], np.float32), per)
                loud = np.repeat(np.array([v for _, v in steps], np.float32), per) / 15
                wav = np.where(phase < wide, 1, -1) * loud
            mix[t * per:t * per + len(i)] += wav.astype(np.float32)
    mix = mix[:ticks * per].reshape(-1, OVER).mean(1)
    return np.clip(mix * 30 + 128, 0, 255).astype(np.uint8)  # four channels of 16 levels fit well in 8 bits


def save(path, parts, ticks):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1), w.setsampwidth(1), w.setframerate(RATE)
        w.writeframes(render(parts, ticks).tobytes())


# ------------------------------------------------------------------ where each number is used
read = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
used = collections.defaultdict(list)
maps = collections.defaultdict(list)
for m in read('maps'):
    maps[int(m['music'], 16)].append(m['id'])
event = ''
for line in open(ROOT / 'data' / 'events.txt', encoding='utf-8'):
    if line.startswith('===='):
        event = line.split('(')[0].strip('= ').lower()
    m = re.search(r'  (?:music|sound) (\w\w)$', line.rstrip())
    if m and event not in used[int(m[1], 16)]:
        used[int(m[1], 16)].append(event)
k8 = lambda a: byte(8, a) << 8 | byte(8, a + 1)
fights = collections.defaultdict(list)
for s in range(19):
    fights[byte(8, k8(0x4527 + 2 * s))].append(str(s + 1))
random_music = {byte(8, k8(k8(0x4615 + 2 * a) + 2 * s)) for a in range(15) for s in range(8)}
for i in range(60 + 23):
    a = 0x6d75 + 31 * i if i < 60 else 0x752f + 31 * (i - 60)
    n = byte(0x10, a + 26)
    used[n] += [x for x in ['spells' if i < 60 else 'boss attacks'] if x not in used[n]]
for b in (0, 4, 5, 6, 7, 8, 0xf, 0x10, 0x11, 0x12, 0x18, 0x24, 0x7f):  # ld a,number / call PlaySound
    for m in re.finditer(rb'\x3e([\x00-\xff])[\xcd\xc3]\xa8\x11', rom[b * 0x4000:(b + 1) * 0x4000]):
        used[m[1][0]].append('code %02x:%04x' % (b, m.start() + (0x4000 if b else 0)))
WHAT = {0x83: 'normal battles', 0x8d: 'boss battles', 0x8b: 'the battle with Mammon', 0x86: 'the title screen', 0x87: 'the load-game screen', 0x8c: 'the ending and credits',
        0x01: 'choosing something', 0x02: 'moving the cursor', 0x07: 'getting an item', 0x15: 'a battle begins, or magical travel in events 08, 0e and 15', 0x16: 'not allowed', 0x18: 'resting at an inn or healer'}

# ------------------------------------------------------------------ export
out = ROOT / 'data' / 'music'
out.mkdir(parents=True, exist_ok=True)
songs, sounds = [], []
for s in range((INSTRUMENTS - SONGS) // 2 + (SONGS - SOUNDS) // 2):
    is_song = s < (INSTRUMENTS - SONGS) // 2
    n = 0x81 + s if is_song else s - (INSTRUMENTS - SONGS) // 2 + 1
    b = 2 if is_song and s >= 11 else 1  # 00:11c9: songs from 8c on are in bank 02
    h = word(1, SONGS + 2 * s) if is_song else word(1, SOUNDS + 2 * (n - 1))
    tracks = {c: play(b, a, c) for c, a in enumerate(header(b, h)) if a}
    heard = {c: t for c, t in tracks.items() if header(b, h)[c] & 0xff}
    loops = {t[2] for t in tracks.values() if t[0] or not is_song}  # a channel with only rests cannot drift
    intro, loop = max(t[1] for t in tracks.values()), max((t[2] or 0) for t in tracks.values())
    if is_song:
        assert None not in loops and all(loop % x == 0 for x in loops), (hex(n), loops)  # channels must stay together
    ticks = intro + loop
    parts = lambda which: [(c, play(b, header(b, h)[c], c, ticks)[0]) for c in which]
    name = ('song_%02x' if is_song else 'sound_%02x') % n
    if is_song:
        midi(out / (name + '.mid'), 'Song %02x' % n, parts(tracks))
    if np is not None:
        save(out / (name + '.wav'), parts(heard), ticks)
        if len(heard) < len(tracks):
            save(out / (name + '_with_missing_bass.wav'), parts(tracks), ticks)
    row = dict(number='%02x' % n, plays=WHAT.get(n, ''))
    if is_song:
        row.update(maps=' '.join(maps.get(n, [])), battles=('random; ' if n in random_music else '') + ' '.join(fights.get(n, [])), other='; '.join(used.get(n, [])), intro_seconds='%.1f' % (intro / TICKS), loop_seconds='%.1f' % (loop / TICKS),
                   channels=', '.join(CHANNELS[c] for c in heard if tracks[c][0]), silent_by_mistake=', '.join(CHANNELS[c] for c in tracks if c not in heard), address='%02x:%04x' % (b, h))
        songs.append(row)
    else:
        row.update(used_by='; '.join(used.get(n, [])) or 'no use found', seconds='%.2f' % (ticks / TICKS), channels=', '.join(CHANNELS[c] for c in heard), address='%02x:%04x' % (b, h))
        sounds.append(row)
for name, rows in (('songs', songs), ('sounds', sounds)):
    with open(ROOT / 'data' / (name + '.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
print(len(songs), 'songs,', len(sounds), 'sounds; silent by mistake:', [(r['number'], r['silent_by_mistake']) for r in songs if r['silent_by_mistake']], '| WAV files:', 'yes' if np is not None else 'no, numpy is missing')
