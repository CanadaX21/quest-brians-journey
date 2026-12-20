"""Write the long tables in docs/ from data/ and labels/names.sym: python tools/make_indexes.py

docs/FUNCTIONS.md is written whole. In MEMORY, MONSTERS and WORLD only the text between "<!-- generated:... -->" and "<!-- end -->" changes.
"""
import collections, re

from places import MAPS, OLD, PLACES, label, place_of, read
from rom import ROOT

DOCS = ROOT / 'docs'
title = lambda s: ' '.join(re.sub(r"(^|-)([a-z])", lambda m: m[1] + m[2].upper(), w) for w in s.split()).replace(" O' Lantern", " o' Lantern")


def table(head, rows, right=()):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows])


def put(page, mark, text):
    p = DOCS / (page + '.md'); t = p.read_text(encoding='utf-8'); pat = r'(<!-- generated:%s -->\n).*?(<!-- end -->)' % mark
    assert len(re.findall(pat, t, re.S)) == 1, (page, mark)
    p.write_text(re.sub(pat, lambda m: m.group(1) + '\n' + text.strip('\n') + '\n\n' + m.group(2), t, flags=re.S), encoding='utf-8', newline='\n')


# ---------------------------------------------------------------- names.sym: groups, comments, code, data and variables
groups, note, kinds, current = collections.OrderedDict(), [], {}, 'Other'
for line in (ROOT / 'labels' / 'names.sym').read_text(encoding='utf-8').splitlines():
    h = re.match(r'; -{4} (.*)', line); e = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\S+)$', line)
    if h: current = h.group(1); note = []
    elif line.startswith(';'): note.append(line[1:].strip())
    elif e and e.group(3).startswith('.'): kinds[e.group(1), e.group(2)] = e.group(3).split(':')[0][1:]
    elif e: groups.setdefault(current, []).append((e.group(1), e.group(2), e.group(3), ' '.join(note))); note = []
    else: note = []
code = {g: [x for x in v if int(x[1], 16) < 0x8000] for g, v in groups.items()}; ram = [(a, n, c) for v in groups.values() for b, a, n, c in v if int(a, 16) >= 0x8000]
out = ['# Functions and tables: every named address', '', 'This page lists every address with a name, in the order of the ROM, with what it does. The names are this project\'s; the game has none.', '', '**Where to find the rest.** [MEMORY.md](MEMORY.md) has the variables, [ARCHITECTURE.md](ARCHITECTURE.md) shows how the routines work together, and `data/routines.csv` says what calls what.', '', '**How it is known.** Read from the code. "(likely)" means that the description is a good guess. `tools/make_indexes.py` writes the page from `labels/names.sym`: correct a name there.', '']
size = {r['address']: r['bytes'] for r in read('routines')}; flat = sorted((b, a, n, c, g) for g, v in code.items() for b, a, n, c in v); n_all = len(flat)
out += ['There are %d names for code and data here, among them all %d routines of the game, and %d for variables. `tools/regenerate.py` adds about 1,600 more for messages, sprites, palettes and monsters, which it works out from the ROM.' % (n_all, len(size), len(ram)), '']
for b in sorted({x[0] for x in flat}):
    rows = []
    for b2, a, n, c, g in flat:
        if b2 != b: continue
        k = {'data': 'table', 'text': 'text', 'image': 'picture'}.get(kinds.get((b, a))) or ('code, %s' % size[b + ':' + a] if b + ':' + a in size else 'table' if re.search(r'(Table|Slot|Stats|Names|Frequencies|Sounds|Buttons|Items|Values|Amounts|Font|Record)|^ItemEffect', n) else 'code')
        rows.append(('%s:%s' % (b, a), '`%s`' % n, k, re.sub(r' See docs/\S+', '', c).replace('|', '/')))
    out += ['## Bank %s' % b, '', table(('Address', 'Name', 'Kind, bytes', 'What it does'), rows), '']
(DOCS / 'FUNCTIONS.md').write_text('\n'.join(out).rstrip('\n') + '\n', encoding='utf-8', newline='\n')
put('MEMORY', 'ram', table(('Address', 'Name', 'Note'), [(a, '`%s`' % n, c or '') for a, n, c in sorted(ram)]))

# ---------------------------------------------------------------- monsters
MON, GROUPS = read('monsters'), read('battle_groups'); name = {m['id']: title(m['name']) for m in MON}
put('MONSTERS', 'monsters', table(('No.', 'Name', 'Element', 'HP', 'Attack', 'Defence', 'Agility', 'Exp', 'Drops', 'Attacks', 'Behaviour', 'Record'), [(m['id'], title(m['name']), m['element'], m['hp'], m['attack'], m['defense'], m['agility'], m['exp'], title(m['drop']) or '-', ', '.join(dict.fromkeys(title(a) for a in (m['attack_1'], m['attack_2']) if a)) or '-', m['behaviour'], m['record']) for m in MON], right=('No.', 'HP', 'Attack', 'Defence', 'Agility', 'Exp')))
area = collections.defaultdict(list)
for g in GROUPS:
    if g['kind'] == 'random':
        for i in g['ids'].split():
            if i not in area[g['area']]: area[g['area']].append(i)
where = lambda a: ', '.join('%s (%s)' % (p, ', '.join(str(i) for i in ms2)) for p, ms2 in ((p, [i for i in ms if MAPS[i]['battle_area'] == a]) for p, _, ms in PLACES) if ms2)
put('MONSTERS', 'areas', table(('Area', 'Places (maps)', 'Monsters'), [(a, where(a), ', '.join(name[i] for i in v)) for a, v in sorted(area.items())]))

# ---------------------------------------------------------------- the world
EX, CH, SP, CHARS, GV, EV = read('map_exits'), read('chests'), read('spirits'), read('map_characters'), read('item_givers'), read('map_events'); text = []
on = lambda rows, i: [r for r in rows if int(r['map']) == i]
for p, _, ms in PLACES:
    rows = []
    for i in ms:
        to = list(dict.fromkeys((lambda t: '%s (%d)' % (place_of[t] if place_of.get(t) and place_of[t] != p else label(OLD.get(t, t)), OLD.get(t, t)))(int(e['to_map'])) for e in on(EX, i) if int(e['to_map']) in place_of))
        give = {g['name']: g['gives'] for g in on(GV, i) if g['gives']}; heal = {g['name'] for g in on(GV, i) if g['heals']}
        who = ', '.join(c['name'].capitalize() + (' (%s)' % title(give[c['name']]) if c['name'] in give else ' (rest)' if c['name'] in heal else '') for c in {c['name']: c for c in on(CHARS, i)}.values())
        things = ['%s %s' % (title(c['item']), '(%s, %s)' % (c['x'], c['y'])) for c in on(CH, i)] + ['Spirit (%s, %s)' % (s['x'], s['y']) for s in on(SP, i)]
        rows.append((i, label(i), MAPS[i]['battle_area'] or '-', who or '-', ', '.join(things) or '-', ', '.join(to) or '-', ', '.join(e['event'] for e in on(EV, i)) or '-'))
    text += ['### ' + p, '', table(('Map', 'What it is', 'Area', 'People', 'Chests and spirits (tile)', 'Leads to', 'Event'), rows, right=('Map',)), '']
shown = {i for _, _, ms in PLACES for i in ms}
text += ['### Maps not listed above', '', table(('Map', 'What it is'), [(i, 'Another version of map %d' % OLD[i] if i in OLD else 'Used only in story scenes') for i in sorted(set(MAPS) - shown)], right=('Map',))]
put('WORLD', 'world', '\n'.join(text))
print('%d names, %d variables, %d monsters, %d areas, %d places' % (n_all, len(ram), len(MON), len(area), len(PLACES)))

import docs_format
docs_format.run()
