"""Export monsters, encounters and maps from Quest: Brian's Journey.

    python tools/extract_data.py        writes CSV files and map pictures to data/

Only reads the ROM. Every table is checked while it is read; the script stops if something does not fit.
"""
import argparse, collections, csv, hashlib, pathlib, re, struct, sys, zlib

from rom import ROOT, find_rom

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--rom', type=pathlib.Path)
ap.add_argument('--out', type=pathlib.Path, default=ROOT / 'data')
args = ap.parse_args()
rom = (args.rom or find_rom()).read_bytes()
if hashlib.md5(rom).hexdigest() != '93ff3f6b4bfe0a138d8a8897899e8cb0':
    sys.exit('This is not the ROM these tables were worked out for (MD5 differs).')

BANK = 0x4000
PUNCT = {0x97: ' ', 0xd3: '.', 0xd4: ',', 0x90: '?', 0x8f: '!', 0x9a: "'", 0x91: '-', 0xd9: ':'}


def data(b, a, n):
    if not (BANK <= a and a + n <= 2 * BANK):
        raise ValueError('%02x:%04x +%x leaves its bank' % (b, a, n))
    o = b * BANK + a - BANK
    return rom[o:o + n]


def word(b, a):
    return int.from_bytes(data(b, a, 2), 'big')


def text(b, a, stop, limit=80):
    s = ''
    for x in rom[b * BANK + a - BANK:][:limit]:
        if x in stop:
            break
        s += chr(x - 8) if 0x69 <= x <= 0x82 else str(x - 0x83) if 0x83 <= x <= 0x8c else PUNCT.get(x, '')
    return s


# ------------------------------------------------------------------ monsters: 86 records of 38 bytes at 08:5006
MONSTERS, COUNT, SIZE = 0x5006, 86, 38
ELEMENTS = {0: 'fire', 1: 'wind', 2: 'water', 3: 'earth'}  # named after the orb bosses fargo, zelse, nepty, solvaring
ITEMS = {0: ''}
for n in range(1, 0x10):  # 04:417d: "obtained" message for each item number, in bank 14
    p = word(4, 0x417d + 2 * n)
    ITEMS[n] = text(0x14, p, (0x96, 0xff)) if p >= BANK else 'item %02x' % n
ITEMS[0x10] = 'spirit gemstones'
# Dialogue uses its own numbers from 10 up: they set the key items at c127, in the order of the menu text in bank 06
KEY_ITEMS = dict(enumerate(['white wings', 'yellow wings', 'blue wings', 'green wings', 'red wings', 'black wings', 'earth orb', 'wind jade', 'water jewel',
                            'fire ruby', 'eletale book', "dark gaol key", "warrior's badge", "warrior's staff", "warrior's cape", 'orchestra'], 0x10))
IMMUNE = ['restriction', 'silence', 'slow enemy', 'weakness', 'compression', 'escape', 'extinction']  # bits 0-6 of monster byte 10

# ------------------------------------------------------------------ spells: 60 records of 31 bytes at 10:6d75
SPELLS, ORDER = 0x6d75, ['fire', 'wind', 'water', 'earth']
ALWAYS, HALF = 'always', '1 in 2'
# routine address -> (what it does, chance to work), read from the code of each routine in bank 10
EFFECTS = {
    0x6497: ('raises your attack by {up} for 4-11 turns', ALWAYS), 0x64ee: ('raises your agility by {up} for 4-11 turns', '7 in 8'),
    0x6552: ('raises your defence by {up} for 4-11 turns', '7 in 8'), 0x65b6: ('halves the target\'s agility for 4-11 turns', '7 in 8'),
    0x663c: ('lowers the target\'s defence by {down} for 4-11 turns', '3 in 4'), 0x66e7: ('lowers the defence of every target by 25% for 2-5 turns', '3 in 4'),
    0x6906: ('ends the battle (not scripted ones)', HALF), 0x6967: ('ends every timed effect on you', '3 in 4'),
    0x69bb: ('restores {heal} of your maximum HP, plus 0-7', ALWAYS), 0x6a7e: ('in a dungeon, takes you back to where you came in', ALWAYS), 0x6a8c: ('on the field, takes you back to where you last left a town', ALWAYS),
    0x6a99: ('lets you move as far as you like for 3-6 turns', '3 in 4'), 0x6af5: ('heals you by 1/8 of the damage of your staff hits for 8-15 turns', ALWAYS),
    0x6b40: ('blocks enemy spells for 2-5 turns', '1 in 4'), 0x6b9a: ('damage you take is added to your MP for 5-12 turns', '3 in 4'),
    0x52b0: ('shrinks the target and halves its attack for the rest of the battle', '1 in 8'), 0x620c: ('stops the target casting for 2-5 turns', '3 in 4'),
    0x62d9: ('stops the target moving or acting for 2-5 turns', HALF), 0x60e8: ('shows the target\'s HP, attack, defence, agility and element for 8-15 turns', '3 in 4'),
    0x615e: ('restores MP equal to 1/8 of the target\'s HP; the target is not hurt', '7 in 8'), 0x5ef9: ('defeats the target at once', '1 in 8')}


def presses(i):
    """Table index -> element presses: 21 entries per first press (1 alone, then 5 per second press: alone, then 4 third presses)."""
    first, r = divmod(i, 21)
    if r == 0:
        return [first]
    second, third = divmod(r - 1, 5)
    return [first, second] + ([third - 1] if third else [])


spells, spell_at = [], {}
table = [word(0x10, 0x6ccd + 2 * i) for i in range(84)]
for n in range(60):
    a = SPELLS + 31 * n
    r = data(0x10, a, 31)
    levels, f = r[2:6], r[6:]
    name = re.sub(r' *(lv\d)$', r' \1', re.sub(' +', ' ', text(0x14, r[0] << 8 | r[1], (0xf9,)))).strip()
    combos = [presses(i) for i in range(84) if table[i] == a]
    assert combos, a
    for c in combos:  # the presses must be exactly the elements that need a level
        assert {i for i in range(4) if levels[i]} == set(c), (name, c, levels)
    assert all(len(c) == len(combos[0]) for c in combos)
    routine, power = f[9] << 8 | f[10], f[8]
    if routine in EFFECTS:
        what, chance = EFFECTS[routine]
        what = what.format(up='25%' if power == 1 else '50%', down='50%' if power else '25%', heal='1/2' if power else '1/4')
    else:
        # 10:4627 hits every enemy; 563c and 5c28 hit the chosen target directly; the rest test for contact (10:4fd5)
        what = 'damage, power %d' % power
        chance = 'hits every enemy' if routine in (0x53a7, 0x583c, 0x5ff3) else 'always hits its target' if routine in (0x563c, 0x5c28) else 'whoever stands where it lands' if routine in (0x5251, 0x54e3, 0x5571, 0x56b9, 0x5a72, 0x5910, 0x5e3c) else 'on contact'
    m = dict(id=n, name=name, presses=' or '.join(' + '.join(ORDER[e] for e in c) for c in combos), mp=len(combos[0]), **{e + '_level': levels[i] or '' for i, e in enumerate(ORDER)}, element=ORDER[f[0]],
             use={0: 'battle', 1: 'outside battle', 2: 'both'}[f[1]], count='all' if f[2] == 0xff else f[2], power=power if routine not in EFFECTS else '', effect=what, works=chance, routine='10:%04x' % routine, record='10:%04x' % a,
             frames=f[3] or 256, wait=f[4], speed=f[5], interval=f[6], odds_mask='%02x' % f[7], width=f[18], height=f[19], sound='%02x' % f[20], tiles=f[11], sprites=f[14])
    spells.append(m)
    spell_at[a] = m
assert len({presses(i)[0] * 100 + len(presses(i)) for i in range(84)}) == 12


def attack(a):
    return '' if not a else spell_at[a]['name'] if a in spell_at else 'own attack %04x' % a


# What a monster does on its turn: bytes 16-17 are the address of a routine in bank 0f
BEHAVIOUR = {
    0x4214: ('chaser', 'walks to you; if it touches you it uses its second attack (or hits you if it has none), otherwise its first attack'),
    0x423d: ('brawler', 'walks to you and only attacks if it touches you, with its second attack'),
    0x426d: ('chasing caster', 'walks to you, then always uses its first attack'),
    0x4372: ('random chaser', 'walks to you, then uses its first attack 2 times in 3 and its second 1 time in 3'),
    0x430b: ('turret', 'stands still and always uses its first attack'),
    0x432c: ('random turret', 'stands still; first attack 2 times in 3, second 1 time in 3'),
    0x429d: ('guard', 'stands still; uses its second attack (or hits you if it has none) if you are in reach, otherwise its first attack'),
    0x46fc: ('dragon', 'own routine, see docs/MONSTERS.md'), 0x47e9: ('dragon', 'own routine, see docs/MONSTERS.md'), 0x49b1: ('leonardo', 'own routine, see docs/MONSTERS.md'),
    0x4a0d: ('kiliac', 'own routine, see docs/MONSTERS.md'), 0x4ac5: ('shilf', 'own routine, see docs/MONSTERS.md'), 0x4b90: ('mammon', 'own routine, see docs/MONSTERS.md')}

monsters, by_record = [], {}
for i in range(COUNT):
    a = MONSTERS + i * SIZE
    r = data(8, a, SIZE)
    W = lambda o: r[o] << 8 | r[o + 1]
    m = dict(id=i, name=text(8, W(0), (0xf9,)), hp=W(20), attack=W(28), defense=W(26), agility=W(24), element=ELEMENTS[r[30]], exp=W(31),
             drop=ITEMS[r[33]], attack_1=attack(W(34)), attack_2=attack(W(36)), behaviour=BEHAVIOUR[W(16)][0], on_its_turn=BEHAVIOUR[W(16)][1], immune_to=', '.join(n for i, n in enumerate(IMMUNE) if r[10] >> i & 1), width=r[18], height=r[19],
             sprites='%02x:%04x' % (r[9], W(3)), palette='%02x:%04x' % (r[9], W(5)), tiles=r[7], record='08:%04x' % a)
    assert re.fullmatch(r"[a-z.' -]+", m['name']), m
    assert W(20) == W(22) and r[8] == 0 and r[10] in (0, 0x7f) and 9 <= r[9] <= 12, m
    data(r[9], W(3), r[7] * 16), data(r[9], W(5), 8)
    monsters.append(m)
    by_record[a] = m

# ------------------------------------------------------------------ the bosses' own attacks: 23 records without a name from 10:752f
routines = sorted({(data(0x10, 0x752f + 31 * i, 31)[30], word(0x10, 0x752f + 31 * i + 15)) for i in range(23)})
# Read from each routine in banks 11 (hit call 11:53c8) and 12, and watched in an emulator: how often it can hit
REPEATS = {0x752f: 'on contact, 3 rounds', 0x758c: 'on contact, 3 rounds', 0x754e: 'on contact; the second part only comes if it hits', 0x756d: 'up to 6 times while you stand in the wave', 0x75ab: 'on contact, 3 rounds, bounces off the edges',
           0x75e9: 'on contact; breaks into the second part at the edge', 0x7608: 'on contact, 5 rounds', 0x7627: 'on contact, 5 rounds', 0x7665: 'up to 8 times while you stand in the beam', 0x76a3: 'up to 7 times while you stay',
           0x76c2: 'on contact, 3 strikes', 0x76e1: 'about once a second while it covers you, and always once at the end', 0x7700: 'every 30 frames while it touches you',
           0x771f: 'on contact, 5-8 shots', 0x773e: 'on contact, 5 shots', 0x775d: 'grabs you on contact, then 11 hits in all',
           0x777c: 'every frame while it touches you', 0x779b: 'every frame while it touches you', 0x77ba: 'always', 0x77d9: 'every 16 frames while it touches you'}
boss_attacks = []
for i in range(23):
    a = 0x752f + 31 * i
    r = data(0x10, a, 31)
    b, routine, power = r[30], r[15] << 8 | r[16], r[14]
    stage2 = ''
    if b == 0x12:  # some of these launch a second part, loaded from a 25-byte record in bank 12
        after = min([x for bb, x in routines if bb == b and x > routine] + [0x5c00])
        hit = re.search(rb'\x21([\x00-\xff])([\x40-\x7f])\x11\x02\xcb', data(b, routine, after - routine))
        if hit:
            s2 = data(b, hit[2][0] << 8 | hit[1][0], 25)
            stage2 = '%d x power %d' % (s2[2], s2[8])
    users = [m['name'] for m in monsters if 'own attack %04x' % a in (m['attack_1'], m['attack_2'])]
    # 7608, 7684 and 76a3 only launch their second part: their own code never hits, so their power byte is not used
    extra = {0x7608: 'shilf (below 300 HP)', 0x7684: 'mammon (1 turn in 4)', 0x7665: 'mammon (1 turn in 4)', 0x76a3: 'mammon (2 turns in 4)'}
    boss_attacks.append(dict(address='10:%04x' % a, used_by=extra.get(a) or ', '.join(dict.fromkeys(users)), element=ORDER[r[6]], count=r[8], power='' if a in (0x7608, 0x7684, 0x76a3) else power, second_part=stage2,
                             hits=REPEATS.get(a, 'on contact'), routine='%02x:%04x' % (b, routine)))

# ------------------------------------------------------------------ battle groups in bank 08
def group(a):
    music, zero, background, count = data(8, a, 4)
    assert 1 <= count <= 6 and background < 18, '%04x' % a
    out = []
    for n in range(count):
        x, y, hi, lo = data(8, a + 4 + 4 * n, 4)
        out.append(by_record[hi << 8 | lo])  # KeyError here would mean a wrong address
    return background, out


groups, areas = [], collections.defaultdict(list)
for area in range(15):
    for n in range(8):  # one of eight groups is picked at random
        a = word(8, word(8, 0x4615 + 2 * area) + 2 * n)
        bg, ms = group(a)
        groups.append(dict(kind='random', area='%02x' % area, slot=n, background=bg, can_run='no' if data(8, a + 1, 1)[0] == 2 else 'yes', monsters=', '.join(m['name'] for m in ms), ids=' '.join(str(m['id']) for m in ms), address='08:%04x' % a))
        for m in ms:
            if m['name'] not in areas[area]:
                areas[area].append(m['name'])
n = 0
while 0x4527 + 2 * n < 0x454d:
    a = word(8, 0x4527 + 2 * n)
    bg, ms = group(a)
    groups.append(dict(kind='scripted', area='', slot=n + 1, background=bg, can_run='no' if data(8, a + 1, 1)[0] == 2 else 'yes', monsters=', '.join(m['name'] for m in ms), ids=' '.join(str(m['id']) for m in ms), address='08:%04x' % a))
    n += 1

# ------------------------------------------------------------------ maps: 208 headers of 37 bytes, listed at 03:40ea
MAPS = 208
maps, exits, people, events, chests, spirits = [], [], [], [], [], []
TOWNS = {206: 'melrode', 29: 'dondoran', 90: 'larapool', 67: 'normoon', 101: 'limelin', 205: 'brannoch'}  # where the six wings take you (06:592b)
pictures = {}
# The last maps have no entry in these tables: each table ends where its first list begins.
EXITS, PEOPLE, EVENTS, CHESTS, SPIRITS = 0x6681, 0x7477, 0x609a, 0x624e, 0x6488


def spirit_number(m, n):
    """Map 11 has a spirit but no list: its pointer is 0, so the game reads the number from the start of the ROM (c3). It works, by luck."""
    a = word(3, SPIRITS + 2 * m)
    return rom[a + n] if a < BANK else data(3, a + n, 1)[0]


covered = {t: (min(a for a in (word(3, t + 2 * i) for i in range(200)) if a > t) - t) // 2 for t in (EXITS, PEOPLE, EVENTS, CHESTS, SPIRITS)}
skipped = collections.Counter()


def colours(raw):
    v = [raw[i] | raw[i + 1] << 8 for i in range(0, len(raw), 2)]
    return [bytes((c >> s & 31) * 255 // 31 for s in (0, 5, 10)) for c in v]


def picture(m):
    n = m['w'] * m['h']
    tiles, attrs, gfx, pal = data(m['tb'], m['t'], n), data(m['ab'], m['a'], n), data(m['gb'], m['g'], 0xb20), colours(data(m['pb'], m['p'], 64))
    cache, missing = {}, 0

    def tile(t, a):
        if (t, a) not in cache:
            k = t - 0xce if t >= 0xce else t + 0x32  # tiles ce-ff, then 00-7f, are copied to video memory at 8ce0
            rows = []
            for y in (range(7, -1, -1) if a & 0x40 else range(8)):
                lo, hi = gfx[k * 16 + y * 2], gfx[k * 16 + y * 2 + 1]
                rows.append(b''.join(pal[(a & 7) * 4 + ((lo >> s & 1) | (hi >> s & 1) << 1)] for s in (range(8) if a & 0x20 else range(7, -1, -1))))
            cache[t, a] = rows
        return cache[t, a]

    blank = [b'\xff\x00\xff' * 8] * 8
    raw = bytearray()
    for y in range(m['h']):
        row = []
        for i in range(y * m['w'], (y + 1) * m['w']):
            if 0x80 <= tiles[i] < 0xce:
                missing += 1
                row.append(blank)
            else:
                row.append(tile(tiles[i], attrs[i]))
        for line in range(8):
            raw += b'\0' + b''.join(r[line] for r in row)
    chunk = lambda t, c: struct.pack('>I', len(c)) + t + c + struct.pack('>I', zlib.crc32(t + c))
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', m['w'] * 8, m['h'] * 8, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(bytes(raw), 6)) + chunk(b'IEND', b'')), missing


for i in range(MAPS):
    p = word(3, 0x40ea + 2 * i)
    assert p == 0x428a + 37 * i
    r = data(3, p, 37)
    W = lambda o: r[o] << 8 | r[o + 1]
    m = dict(id=i, header='03:%04x' % p, w=W(0x18), h=W(0x1a), tb=r[5], t=W(0xe), ab=r[7], a=W(0x10), cb=r[9], c=W(0x12), gb=r[11], g=W(0x14), pb=r[13], p=W(0x16))
    assert W(0x1c) == m['w'] * 8 and W(0x1e) == m['h'] * 8
    walk = data(m['cb'], m['c'], m['w'] * m['h'])
    where = collections.defaultdict(list)
    for n, v in enumerate(walk):
        where[v].append((n % m['w'], n // m['w']))
    to, who = [], []
    for v in sorted(where):
        x, y = where[v][0]
        table = EXITS if 0x20 <= v < 0x40 else EVENTS if 0x40 <= v < 0x47 else PEOPLE if 0x10 <= v < 0x1a else SPIRITS if 0x60 <= v < 0x80 else CHESTS if 0x90 <= v < 0xb0 else None
        if table and (i >= covered[table] or word(3, table + 2 * i) == 0 and (table, i) != (SPIRITS, 11)):  # no list for this map
            skipped[i, '%02x' % v] += len(where[v])
            continue
        if 0x20 <= v < 0x40:
            e = data(3, word(3, EXITS + 2 * i) + 8 * (v - 0x20), 8)
            dest = e[0] << 8 | e[1]
            assert dest < MAPS, (i, v, e.hex())
            if dest not in to:
                to.append(dest)
            exits.append(dict(map=i, exit=v - 0x20, x=x, y=y, tiles=len(where[v]), to_map=dest, to_x=(e[2] << 8 | e[3]) // 8, to_y=(e[4] << 8 | e[5]) // 8))
        elif 0x40 <= v < 0x47:
            events.append(dict(map=i, trigger=v - 0x40, x=x, y=y, tiles=len(where[v]), event='%02x' % data(3, word(3, EVENTS + 2 * i) + v - 0x40, 1)[0]))
        elif 0x60 <= v < 0x80:
            spirits.append(dict(map=i, x=x, y=y, number='%02x' % spirit_number(i, v - 0x60)))
        elif 0x90 <= v < 0xb0:
            number, item = data(3, word(3, CHESTS + 2 * i) + 2 * (v - 0x90), 2)
            chests.append(dict(map=i, x=x, y=y, number='%02x' % number, item=ITEMS[item]))
        elif 0x10 <= v < 0x1a:
            o = data(3, word(3, PEOPLE + 2 * i) + 8 * (v - 0x10), 8)
            a = o[2] << 8 | o[3]
            j, b = a, o[7]
            while data(b, j, 1)[0] in (0xf6, 0xf7):  # skip "if you have the item / if the flag is set"
                j += 6
            s = text(b, j, (0xff, 0xfe), 60)
            name = s.split(':')[0] if ':' in s else ''
            if name == 'nepty' and o[1] != 0x16:  # companions on maps 183 and 193 reuse nepty's text entry; the look tells who they are
                name, s = {0x00: 'flora', 0x01: 'kiliac', 0x04: 'shannon'}[o[1]], '(placeholder text)'  # names inferred from the sprite
            if name and name not in who:
                who.append(name)
            people.append(dict(map=i, slot=v - 0x10, name=name, x=x, y=y, look='%02x' % o[1], hidden_after_flag='%02x' % (o[0] - 1) if o[0] else '', text='%02x:%04x' % (b, a), first_words=s.split(':', 1)[-1].strip()))
    png, missing = picture(m)
    pictures[i] = png
    maps.append(dict(id=i, town=TOWNS.get(i, ''), kind={0: 'town', 1: 'field', 2: 'dungeon', 4: 'other'}[r[36]], width=m['w'], height=m['h'], music='%02x' % r[0], random_battles='yes' if r[1] else '', battle_area='%02x' % r[2] if r[1] else '', monsters=', '.join(areas[r[2]]) if r[1] else '', leads_to=' '.join(map(str, to)), characters=', '.join(who),
                     tiles='%02x:%04x' % (m['gb'], m['g']), layout='%02x:%04x' % (m['tb'], m['t']), colours_layout='%02x:%04x' % (m['ab'], m['a']), collision='%02x:%04x' % (m['cb'], m['c']),
                     palette='%02x:%04x' % (m['pb'], m['p']), header=m['header'], tiles_not_drawn=missing or ''))

for e in exits:  # every exit must land inside the map it leads to
    m = maps[e['to_map']]
    if not (e['to_x'] < m['width'] and e['to_y'] < m['height']):
        print('exit lands outside its map:', e)

# Which town a building belongs to: follow exits from each version of the town map through "other" maps only
links = collections.defaultdict(set)
for e in exits:
    links[e['map']].add(e['to_map'])
versions = collections.defaultdict(set)
for n in range(11):
    r = rom[0x38b + 6 * n:][:6]
    versions[r[0] << 8 | r[1]].add(r[4] << 8 | r[5])
belongs = collections.defaultdict(set)
for start, town in TOWNS.items():
    todo, seen = [start, *versions[start]], set()
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            belongs[i].add(town)
            todo += [j for j in links[i] if maps[j]['kind'] == 'other']
for m in maps:
    m['town'] = ' or '.join(sorted(belongs[m['id']]))

# ------------------------------------------------------------------ who gives items or heals: follow every branch of their dialogue
def follow(b, start):
    gives, heals, seen, todo = [], False, set(), [start]
    while todo:
        a = todo.pop()
        while a not in seen:
            seen.add(a)
            x = data(b, a, 1)[0]
            if x == 0xff:
                a = word(b, a + 1)  # what they say next time
                if data(b, a - 1, 1)[0] in (0xf6, 0xf7):
                    break
            elif x in (0xf6, 0xf7):
                todo.append(word(b, a + 2))
                a = word(b, a + 4)
            elif x == 0xfc:
                todo.append(word(b, a + 1))
                a = word(b, a + 3)
            elif x == 0xf5:
                gives.append(data(b, a + 1, 1)[0])
                a += 2
            elif x in (0xf4, 0xf8):
                a += 2
                if x == 0xf4:
                    break
            elif x == 0xf9:
                break
            else:
                heals |= x == 0xf3
                a += 1
    return gives, heals


# ------------------------------------------------------------------ items and the lottery
AMOUNTS = [word(0x18, 0x63f6 + 2 * i) for i in range(8)]  # HP for items 1-4, MP for items 5-8; 999 means all of it
BATTLE = {0x0a + i: word(0x18, 0x6406 + 2 * i) for i in range(6)}
items = []
for n in range(1, 0x10):
    if n <= 8:
        v = AMOUNTS[n - 1]
        use = 'restores %s %s' % ('all' if v == 999 else v, 'HP' if n <= 4 else 'MP')
    elif n == 9:
        use = 'restores all HP and MP'
    else:
        use = 'in battle, works like the spell ' + spell_at[BATTLE[n]]['name'] + ' (no MP, no level needed): ' + spell_at[BATTLE[n]]['effect']
    items.append(dict(number='%02x' % n, name=ITEMS[n] if word(4, 0x417d + 2 * n) >= BANK else 'secret potion', kind='item', effect=use))
for n, name in KEY_ITEMS.items():
    items.append(dict(number='%02x' % n, name=name, kind='key item', effect='', ))
for i in range(6):
    a = word(6, 0x592b + 2 * i)
    r = data(6, a, 6)
    items[15 + i]['effect'] = 'takes you to %s (map %d); used up' % (TOWNS[r[0]], r[0])
for n, t in ((0x1c, 'random battles come half as often'), (0x1d, 'attack x 1.5'), (0x1e, 'defence x 1.5'), (0x1f, 'sound mode: play any tune')):
    items[n - 1]['effect'] = t
lottery = []
for i in range(10):
    kind, n = data(0x11, 0x6133 + 2 * i, 2)
    lottery.append(dict(prize=KEY_ITEMS[0x16 + n] if kind else items[n - 1]['name'], gemstones=data(0x11, 0x611f + i, 1)[0], chance='1 in %d' % data(0x11, 0x6129 + i, 1)[0]))

givers = []
for q in people:
    b, a = (int(v, 16) for v in q['text'].split(':'))
    gives, heals = follow(b, a)
    if gives or heals:
        givers.append(dict(map=q['map'], town=maps[q['map']]['town'], name=q['name'], x=q['x'], y=q['y'], gives=', '.join(KEY_ITEMS[g] if g >= 0x10 else ITEMS[g] for g in sorted(set(gives))), heals='yes' if heals else '', text=q['text']))

# 11 redirects of 6 bytes at 00:038b: the first match whose story flag is still clear swaps the map (00:2c15)
redirects = []
for n in range(11):
    r = rom[0x38b + 6 * n:][:6]
    redirects.append(dict(order=n, going_to=r[0] << 8 | r[1], loads_instead=r[4] << 8 | r[5], until_flag='%02x' % r[3]))
    assert redirects[-1]['going_to'] < MAPS and redirects[-1]['loads_instead'] < MAPS
for m in maps:
    m['swapped_for'] = ', '.join('%d until flag %s' % (r['loads_instead'], r['until_flag']) for r in redirects if r['going_to'] == m['id'])
reached = {e['to_map'] for e in exits} | {r['loads_instead'] for r in redirects}
print('maps that no exit or redirect leads to:', [m['id'] for m in maps if m['id'] not in reached])

# ------------------------------------------------------------------ write everything
(args.out / 'maps').mkdir(parents=True, exist_ok=True)
for name, rows in (('monsters', monsters), ('battle_groups', groups), ('maps', maps), ('map_exits', exits), ('map_characters', people), ('map_events', events), ('map_redirects', redirects), ('spells', spells), ('chests', chests), ('spirits', spirits), ('item_givers', givers), ('items', items), ('lottery', lottery), ('boss_attacks', boss_attacks)):
    with open(args.out / (name + '.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('%-15s %4d rows' % (name, len(rows)))
print('different chests:', len({c['number'] for c in chests}), '| different spirits:', len({c['number'] for c in spirits}))
for i, png in pictures.items():
    (args.out / 'maps' / ('map_%03d.png' % i)).write_bytes(png)
print('map pictures    %4d' % len(pictures))
print('table sizes (maps):', {'%04x' % t: n for t, n in covered.items()}, '| markers without a list, (map, marker): tiles:', dict(skipped))
