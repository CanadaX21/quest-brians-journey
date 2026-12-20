"""Write every story event of Quest: Brian's Journey as readable steps.

    python dump_events.py        writes data/events.txt, data/events.csv and data/story_flags.csv

Needs the files made by extract_data.py. Only reads the ROM.
"""
import collections, csv, pathlib, re, sys

from rom import ROOT, find_rom

rom = find_rom().read_bytes()
BANK = 0x4000
k = rom[5 * BANK:6 * BANK]
byte = lambda a: k[a - BANK]
word = lambda a: k[a - BANK] << 8 | k[a - BANK + 1]
read = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
MAPS, PEOPLE, GROUPS, MARKERS, REDIRECTS = read('maps'), read('map_characters'), read('battle_groups'), read('map_events'), read('map_redirects')
DIRS = {1: 'right', 2: 'left', 3: 'up', 4: 'down'}


def walk(p):
    """distance, side it faces, direction, speed"""
    return 'walks %s %d' % (DIRS.get(p[2], p[2]), p[0] * p[3]) + (' facing %s' % DIRS.get(p[1], p[1]) if p[1] != p[2] else '') + (' at speed %d' % p[3] if p[3] != 1 else '')

KEY = ['earth orb', 'wind jade', 'water jewel', 'fire ruby', 'eletale book', 'dark gaol key', "warrior's badge", "warrior's staff", "warrior's cape", 'orchestra']
BATTLES = {int(g['slot']): g['monsters'] for g in GROUPS if g['kind'] == 'scripted'}
EVENTS = 31
PUNCT = {0x97: ' ', 0xd3: '.', 0xd4: ',', 0x90: '?', 0x8f: '!', 0x9a: "'", 0x91: '-', 0xd9: ':', 0x95: '[', 0x96: ']', 0xd6: '<', 0xd7: '>', 0xda: ';', 0xfd: ' ', 0xfe: ' '}


def place(i):
    m = MAPS[i]
    return 'map %d%s' % (i, ' (%s)' % m['town'].title() if m['town'] else '')


def message(b, a):
    """Text of a message: lines joined, the speaker's name kept once per run."""
    raw, i = '', a
    while True:
        x = rom[b * BANK + i - BANK]
        if x in (0xff, 0xf9):
            break
        if x in (0xf4, 0xf5, 0xf8):
            if x == 0xf4:
                raw += ' (starts event %02x) ' % rom[b * BANK + i + 1 - BANK]
            i += 2
            if x == 0xf4 and 0x40 <= rom[b * BANK + i - BANK] < 0x80 and a <= (rom[b * BANK + i - BANK] << 8 | rom[b * BANK + i + 1 - BANK]) <= i:
                i += 2  # where the conversation resumes
            continue
        if x in (0xf6, 0xf7, 0xfc):
            raw += ' ' if x != 0xfc else ' / '
            i += 6 if x != 0xfc else 5
            continue
        if x == 0xfe:
            raw += '\n'
        else:
            raw += chr(x - 8) if 0x69 <= x <= 0x82 else str(x - 0x83) if 0x83 <= x <= 0x8c else PUNCT.get(x, '')
        i += 1
        if i - a > 2000:
            return '(no text here)'
    out, last = '', None
    for page in raw.split('\n'):
        page = re.sub(' +', ' ', page).strip()
        m = re.match(r"([a-z. ']{2,18}): ?(.*)", page)
        who, said = (m[1], m[2]) if m else (None, page)
        out += (' ' if out else '') + ('%s: ' % who if who and who != last else '') + said
        last = who or last
    return out.strip()


def decode(start, event):
    """One script -> list of (text, facts) steps, and the address after it."""
    a, steps, facts = start, [], collections.defaultdict(list)
    take = lambda n: [byte(a + 1 + i) for i in range(n)]
    say = lambda s: steps.append('%04x  %s' % (a, s))
    w = lambda hi, lo: hi << 8 | lo

    def spawn(p):
        facts['spawn'].append(p[5])
        return 'character %d appears at %d,%d facing %s (look %02x)' % (p[0], w(p[1], p[2]) // 8, w(p[3], p[4]) // 8, DIRS.get(p[6], p[6]), p[5])

    while True:
        op = byte(a)
        n = None
        if op == 0x00:
            p, n = take(8), 8
            say(spawn(p))
        elif op == 0x01:
            p, n = take(5), 5
            say('character %d %s' % (p[0], walk(p[1:]) if p[1] else 'turns %s' % DIRS.get(p[2], p[2])))
        elif op == 0x02:
            p, n = take(1), 1
            t = word(word(0x7922 + 2 * event) + 2 * p[0])
            b = 0x16 if event < 0x11 else 0x17
            s = message(b, t)
            facts['said'].append(s)
            say('MESSAGE %d (%02x:%04x)  %s' % (p[0], b, t, s))
        elif op == 0x03:
            p, n = take(1), 1
            say('character %d leaves' % p[0])
        elif op == 0x04:
            p, n = take(5), 5
            say('camera moves %s' % (' and '.join(x for x in ('%s %d' % ('left' if p[0] else 'right', p[1]) if p[1] else '', '%s %d' % ('up' if p[2] else 'down', p[3]) if p[3] else '') if x) or 'nowhere'))
        elif op == 0x05:
            p, n = take(1), 1
            say('screen shakes for %d frames' % p[0])
        elif op == 0x06:
            p, n = take(2), 2
            say('screen flashes %d times' % p[0])
        elif op == 0x07:
            p, n = take(1), 1
            say('colours fade %s' % ('back to normal' if p[0] else 'to black'))
        elif op in (0x08, 0x27):
            p, n = take(4), 4
            s = '%s %s' % ('SCENE MOVES TO' if op == 8 else 'ENDING SCENE ON', place(w(p[0], p[1])))
            facts['maps'].append(w(p[0], p[1]))
            if p[2] == 0:
                s += ', Brian hidden'
            if byte(a + 1 + n) == 0x11:
                q = [byte(a + 2 + n + i) for i in range(5)]
                s += ', Brian at %d,%d facing %s' % (w(q[0], q[1]) // 8, w(q[2], q[3]) // 8, DIRS.get(q[4], q[4]))
                n += 6
            say(s)
            while byte(a + 1 + n) == 0x00:
                say('  ' + spawn([byte(a + 2 + n + i) for i in range(8)]))
                n += 9
        elif op == 0x09:
            p, n = take(1), 1
            facts['battle'].append(BATTLES[p[0]])
            say('BATTLE %d: %s' % (p[0], BATTLES[p[0]]))
        elif op == 0x0a:
            p, n = take(2), 2
            say('magic effect %d, %d' % tuple(p))
        elif op == 0x0b:
            p, n = take(1), 1
            say('end of shared scene' if p[0] == 2 else 'shared scene %d' % p[0])
            if p[0] == 2:
                return steps, facts, a + 2
        elif op == 0x0c:
            p, n = take(1), 1
            say('%s %02x' % ('music' if p[0] >= 0x80 else 'sound', p[0]))
        elif op == 0x0d:
            p, n = take(2), 2
            facts['sets'].append(p[0])
            if p[1]:
                m = w(byte(a + 3), byte(a + 4))
                facts['maps'].append(m)
                say('END, flag %02x set, continues on %s' % (p[0], place(m)))
                return steps, facts, a + 5
            say('END, flag %02x set' % p[0])
            return steps, facts, a + 3
        elif op == 0x0e:
            n = 0  # separates walks: the next one starts when these have finished
        elif op == 0x0f:
            p, n = take(1), 1
            say('Brian %s' % ('disappears' if p[0] == 0 else 'appears'))
        elif op == 0x10:
            p, n = take(4), 4
            say('Brian %s' % (walk([p[0], p[1], p[2] + 1, p[3]]) if p[0] else 'turns %s' % DIRS.get(p[1], p[1])))
        elif op == 0x11:
            p, n = take(5), 5
            say('Brian is placed at %d,%d facing %s' % (w(p[0], p[1]) // 8, w(p[2], p[3]) // 8, DIRS.get(p[4], p[4])))
        elif op == 0x12:
            p, n = take(1), 1
            say('wait %d frames' % p[0])
        elif op == 0x13:
            p, n = take(1), 1
            say('screen fades %s' % ('out' if p[0] else 'in'))
        elif op == 0x14:
            n = 0  # closes the text box
        elif op == 0x15:
            p, n = take(1), 1
            facts['item'].append(KEY[p[0]])
            say('BRIAN GETS: %s' % KEY[p[0]])
        elif op == 0x16:
            say('GAME RESTARTS')
            return steps, facts, a + 1
        elif op == 0x17:
            p, n = take(5), 5
            say('character %d glides %s' % (p[0], ' and '.join(x for x in ('%s %d' % ('left' if p[1] else 'right', p[2]) if p[2] else '', '%s %d' % ('up' if p[3] else 'down', p[4]) if p[4] else '') if x) or 'nowhere'))
        elif op in (0x18, 0x19):
            p, n = take(1), 1
            facts['sets' if op == 0x18 else 'clears'].append(p[0])
            say('flag %02x %s' % (p[0], 'set' if op == 0x18 else 'cleared'))
        elif op in (0x1a, 0x1b, 0x1e, 0x1f, 0x23):
            n = 0
            say({0x1a: 'Brian strikes a pose', 0x1b: 'display setting c46b', 0x1e: 'music fades out', 0x1f: 'the word fin appears', 0x23: 'window layer off'}[op])
        elif op == 0x1c:
            p, n = take(2), 2
            say('Brian leaps %s %d' % ('left' if p[0] else 'right', p[1]))
        elif op == 0x1d:
            p, n = take(1), 1
            say('music %s when the map changes' % ('keeps playing' if p[0] else 'changes again'))
        elif op == 0x20:
            p, n = take(1), 1
            say('flashback colours %s' % ('on' if p[0] else 'off'))
        elif op == 0x21:
            p, n = take(1), 1
            say("Brian's shadow %s" % ('on' if p[0] else 'off'))
        elif op == 0x22:
            p, n = take(2), 2
            say('Brian jumps %d' % p[0])
        elif op == 0x24:
            p, n = take(2), 2
            say('character %d dissolves and vanishes' % p[0])
        elif op == 0x25:
            p, n = take(1), 1
            say('character %d stops moving' % p[0])
        elif op == 0x26:
            p, n = take(1), 1
            say('%s level +1' % ['fire', 'wind', 'water', 'earth'][p[0]])
        else:
            raise ValueError('event %02x: unknown command %02x at %04x' % (event, op, a))
        a += 1 + n


# ------------------------------------------------------------------ what starts each event
starts = collections.defaultdict(list)
for m in MARKERS:
    e = int(m['event'], 16)
    starts[e].append('step on a marker on %s at %s,%s, once flag %02x is set' % (place(int(m['map'])), m['x'], m['y'], e - 1))
talk = collections.defaultdict(set)  # flag -> people whose text tests it


def scan(b, start, who, how='talk to %s'):
    seen, todo = set(), [(start, ())]
    while todo:
        a, needs = todo.pop()
        while a not in seen:
            seen.add(a)
            o = b * BANK + a - BANK
            x = rom[o]
            if x == 0xff:
                a = rom[o + 1] << 8 | rom[o + 2]
            elif x in (0xf6, 0xf7):
                if x == 0xf7:
                    talk[rom[o + 1]].add(who)
                    f = '%02x' % rom[o + 1]
                    todo.append((rom[o + 2] << 8 | rom[o + 3], needs + ('flag %s is clear' % f,)))
                    needs += ('flag %s is set' % f,)
                else:
                    todo.append((rom[o + 2] << 8 | rom[o + 3], needs))
                a = rom[o + 4] << 8 | rom[o + 5]
            elif x == 0xfc:
                todo.append((rom[o + 1] << 8 | rom[o + 2], needs + ('you say yes',)))
                needs += ('you say no',)
                a = rom[o + 3] << 8 | rom[o + 4]
            elif x == 0xf4:
                s = how % who + '%s' % (' when ' + ' and '.join(needs) if needs else '')
                if s not in starts[rom[o + 1]]:
                    starts[rom[o + 1]].append(s)
                a = rom[o + 2] << 8 | rom[o + 3]
            elif x == 0xf9:
                if BANK <= (rom[o + 1] << 8 | rom[o + 2]) < 2 * BANK and rom[o + 1] != 0xff:
                    a = rom[o + 1] << 8 | rom[o + 2]
                else:
                    break
            else:
                a += 2 if x in (0xf5, 0xf8) else 1


for q in PEOPLE:
    if q['first_words'] == '(placeholder text)':
        continue
    b, a = (int(v, 16) for v in q['text'].split(':'))
    scan(b, a, '%s on %s' % (q['name'], place(int(q['map']))))

# messages shown by the events themselves can start another event too
for e in range(EVENTS):
    b, used, a = 0x16 if e < 0x11 else 0x17, set(), word(0x4e49 + 2 * e)
    for step in decode(a, e)[0]:
        m = re.search(r'MESSAGE \d+ \(\w\w:(\w{4})\)', step)
        if m and int(m[1], 16) not in used:
            used.add(int(m[1], 16))
            scan(b, int(m[1], 16), 'event %02x' % e, 'the conversation in %s')

# ------------------------------------------------------------------ decode all scripts and check that they fit together
table = [word(0x4e49 + 2 * e) for e in range(EVENTS)]
events, ends = [], {}
for e, a in enumerate(table):
    steps, facts, end = decode(a, e)
    events.append((e, a, end, steps, facts))
    ends[a] = end
shared = [word(0x75e9 + 2 * i) for i in range(2)]
for i, a in enumerate(shared):
    steps, facts, end = decode(a, 0)
    events.append((None, a, end, steps, facts))
    ends[a] = end
order = sorted(ends)
gaps = [(a, ends[a], b) for a, b in zip(order, order[1:]) if ends[a] != b]
print('scripts', len(order), 'from %04x to %04x' % (order[0], ends[order[-1]]), '| not followed directly by the next script:', ['%04x-%04x, next %04x' % g for g in gaps])

flag_rows = []
for f in sorted({x for ev in events for x in ev[4]['sets']} | set(talk)):
    flag_rows.append(dict(flag='%02x' % f, set_by=', '.join('event %02x' % ev[0] for ev in events if ev[0] is not None and f in ev[4]['sets']),
                          map_swaps='; '.join('%s becomes the normal version (was %s)' % (place(int(r['going_to'])), r['loads_instead']) for r in REDIRECTS if int(r['until_flag'], 16) == f),
                          people_gone='; '.join('%s on map %s' % (q['name'] or 'someone', q['map']) for q in PEOPLE if q['hidden_after_flag'] == '%02x' % f),
                          people_with_new_lines='; '.join(sorted(talk.get(f, [])))))
for name, rows in (('story_flags', flag_rows), ('events', [dict(event='%02x' % e, address='05:%04x' % a, starts='; '.join(starts.get(e, [])), maps=' '.join(map(str, dict.fromkeys(f['maps']))),
                   battles='; '.join(f['battle']), gets=', '.join(f['item']), sets_flags=' '.join('%02x' % x for x in f['sets']), first_words=(f['said'] or [''])[0][:90]) for e, a, end, st, f in events if e is not None])):
    with open(ROOT / 'data' / (name + '.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, rows[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
with open(ROOT / 'data' / 'events.txt', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('Story events, decoded from bank 05. Positions are in tiles, distances in pixels. Made by dump_events.py.\n')
    for e, a, end, st, f in events:
        fh.write('\n\n==== %s (05:%04x) ====\n' % ('EVENT %02x' % e if e is not None else 'SHARED SCENE %d' % shared.index(a), a))
        if e is not None:
            fh.write('Starts: %s\n' % ('; '.join(starts.get(e, [])) or 'not found'))
        fh.write('\n'.join('  ' + s for s in st) + '\n')
print('events without a known start:', ['%02x' % e for e in range(EVENTS) if not starts.get(e)])
