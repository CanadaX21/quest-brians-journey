"""Put everything into one web page: python tools/build_site.py   (writes index.html)

    python tools/build_site.py --with-music      writes index_with_music.html instead, with a player for every song

Reads docs/ and data/. It also needs what the other tools make from your ROM: data/dialogue.txt, data/maps/, data/monsters/ and data/graphics/.
Pictures are inside the page. Enemies whose picture is not in data/monsters/ are shown without one.
The players use the recordings in data/music/, which tools/extract_music.py makes, so that page only works next to them.
"""
import base64, collections, csv, html, io, pathlib, re, sys
from PIL import Image

from places import MAPS, OLD, PLACES, label, place_of
from rom import ROOT

A = DOCS = ROOT / 'docs'; N = DOCS / 'research'
R = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
esc = html.escape
MUSIC = '--with-music' in sys.argv
if MUSIC and not (ROOT / 'data' / 'music' / 'song_81.wav').exists(): sys.exit('There are no recordings in data/music/. Make them with python tools/extract_music.py, which needs NumPy.')
NAMES = 'brian bart shannon lavaar gabriel cerius abbott flora solvaring clay leila epona chappy colleen kiliac leonardo zelse nepty fargo deanna william beigis dinaldo guilty shilf mammon morague tim dorley scottfort melrode dondoran larapool normoon limelin brannoch greenoch carmagh baragoon celtland connor kilderey skye nord kennishire eletale zonne donovan elgin roy opal coral margaret margeret frank billy rocks edgar lenon crystal'.split()
TITLE = lambda s: ' '.join(re.sub(r"(^|-)([a-z])", lambda m: m[1] + m[2].upper(), w) for w in s.split()).replace(" O' Lantern", " o' Lantern")

# ---------------------------------------------------------------- tables
TECHNICAL = 'ARCHITECTURE ROM_MAP MEMORY MAPS CHARACTERS WORLD TEXT EVENTS BATTLE MONSTERS SPELLS ITEMS SAVE AUDIO BUGS LEFTOVERS FUNCTIONS METHODOLOGY OPEN_WORK BUILDING REPOSITORY'.split()
title = lambda f: (DOCS / (f + '.md')).read_text(encoding='utf-8').split('\n')[0].lstrip('# ')
slug = lambda s: re.sub('[^a-z0-9]+', '-', s.lower()).strip('-')
MON = R('monsters'); GROUPS = R('battle_groups'); CHARS = R('map_characters'); CHESTS = R('chests'); SPIRITS = R('spirits'); EXITS = R('map_exits'); ITEMS = R('items'); GIVERS = R('item_givers')


# ---------------------------------------------------------------- Markdown, only what our files use
INSIDE = {'OVERVIEW.md': 'start', 'JOURNEY.md': 'journey', 'PEOPLE.md': 'people', 'RULES.md': 'rules', 'SECRETS.md': 'secrets', 'CLAIMS.md': 'claims', 'STRATEGY.md': 'tips', 'BACKGROUND.md': 'background', 'QUEST64.md': 'quest64', 'PLAYTHROUGH.md': 'playthrough', **{f + '.md': 'doc-' + slug(f) for f in TECHNICAL}}


def inline(t):
    codes = []
    t = re.sub(r'`([^`]+)`', lambda m: codes.append(m.group(1)) or '\x01%d\x02' % (len(codes) - 1), t)
    t = esc(t, quote=False).replace('&lt;br&gt;', '<br>')
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', t); t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t); t = re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])', r'<em>\1</em>', t)
    def page_link(m):
        f = m.group(2).split('#')[0].split('/')[-1]
        return '<a href="#%s">%s</a>' % (INSIDE[f], m.group(1)) if f in INSIDE else m.group(1)
    t = re.sub(r'\[([^\]]+)\]\(((?!https?:)[^)]+)\)', page_link, t)

    def code(m):
        return '<code>%s</code>' % esc(codes[int(m.group(1))])
    return re.sub('\x01(\\d+)\x02', code, t)


def markdown(text, prefix, drop=1, maplinks=False):
    """Headings move down one level and get ids. drop: leave out the first heading."""
    out, L, i = [], text.split('\n'), 0

    def block(lines):
        para, k = [], 0

        def flush():
            if para: out.append('<p>%s</p>' % inline(' '.join(para))); para.clear()
        while k < len(lines):
            s = lines[k]
            if s.startswith('```'):
                flush(); e = next(j for j in range(k + 1, len(lines)) if lines[j].startswith('```')); out.append('<pre>%s</pre>' % esc('\n'.join(lines[k + 1:e]))); k = e + 1; continue
            h = re.match(r'(#+) (.*)', s)
            if h:
                flush(); n = min(len(h.group(1)) + 1, 5)
                if not (drop and len(h.group(1)) == 1): out.append('<h%d id="%s-%s">%s</h%d>' % (n, prefix, slug(h.group(2)), inline(h.group(2)), n))
                k += 1; continue
            if s.lstrip().startswith('|'):
                flush(); rows = []
                while k < len(lines) and lines[k].lstrip().startswith('|'): rows.append([c.strip() for c in re.split(r'(?<!\\)\|', lines[k].strip().strip('|'))]); k += 1
                al = ['r' if len(col) > 1 and all(re.fullmatch(r'[-+]?[\d,.]+%?|-|', c) for c in col) and any(c not in '-' for c in col) else '' for col in ([r[i] if i < len(r) else '' for r in rows[2:]] for i in range(len(rows[1])))]; cell = lambda t, c, a: '<%s%s>%s</%s>' % (t, ' class="r"' if a else '', inline(c), t)
                head = '<thead><tr>%s</tr></thead>' % ''.join(cell('th', c, a) for c, a in zip(rows[0], al)) if any(rows[0]) else ''
                out.append('<div class="scroll"><table>%s<tbody>%s</tbody></table></div>' % (head, ''.join('<tr>%s</tr>' % ''.join(cell('td', c, a) for c, a in zip(r, al)) for r in rows[2:]))); continue
            b = re.match(r'( *)(-|\d+\.) (.*)', s)
            if b:
                flush(); ind = len(b.group(1)); tag = 'ul' if b.group(2) == '-' else 'ol'; items = []
                while k < len(lines):
                    b2 = re.match(r'( *)(-|\d+\.) (.*)', lines[k])
                    if b2 and len(b2.group(1)) == ind: items.append([b2.group(3)]); k += 1
                    elif items and (lines[k].startswith(' ' * (ind + 2)) or (not lines[k].strip() and k + 1 < len(lines) and (lines[k + 1].startswith(' ' * (ind + 2)) or re.match(' {%d}(-|\\d+\\.) ' % ind, lines[k + 1])))): items[-1].append(lines[k][ind + 2:] if lines[k].strip() else ''); k += 1
                    else: break
                out.append('<%s>' % tag)
                for it in items:
                    out.append('<li>'); n0 = len(out); block(it)
                    if len(out) > n0 and out[n0].startswith('<p>'): out[n0] = out[n0][3:-4]
                    out.append('</li>')
                out.append('</%s>' % tag); continue
            if s.startswith('>'):
                flush(); q = []
                while k < len(lines) and lines[k].startswith('>'): q.append(lines[k][1:].strip()); k += 1
                out.append('<blockquote>'); block(q); out.append('</blockquote>'); continue
            if not s.strip(): flush()
            else: para.append(s.strip())
            k += 1
        flush()
    block(L); t = '\n'.join(out)
    if maplinks: t = re.sub(r'\[(\d+(?:(?:, |-)\d+)*)\]', lambda m: '<span class="maps">%s</span>' % re.sub(r'\d+', lambda d: '<a href="#map-%d">%s</a>' % (OLD.get(int(d.group()), int(d.group())), d.group()), m.group(1)), t)
    return t


# ---------------------------------------------------------------- dialogue
BLOCKS, cur = {}, None
for line in (ROOT / 'data' / 'dialogue.txt').read_text(encoding='utf-8').split('\n'):
    h = re.match(r'\[([0-9a-f]{2}:[0-9a-f]{4})\]$', line)
    if h: cur = h.group(1); BLOCKS[cur] = []
    elif line.startswith('===='): cur = None
    elif cur: BLOCKS[cur].append(line[2:])
WHEN = {'02': 'the journey begins', '03': 'the kidnapping', '04': 'Solvaring is beaten', '05': 'the first boat trip', '06': 'Leila asks for help', '07': 'the cave is open', '0b': 'the wind is back', '0d': 'the water jewel is found', '10': 'Fargo is beaten', '11': 'the cannon scene', '15': 'the mirror is repaired'}
PRETTY = [(re.compile(r'\bgrand abbott\b'), 'Grand Abbott'), (re.compile(r'\bloch\b'), 'Loch')] + [(re.compile(r'\b%s\b' % n), n.capitalize()) for n in NAMES]


def readable(t, who):
    t = re.sub(r'\{[^}]*\}', ' ', re.sub(r'\[(?:button|end[^\]]*)\]', ' ', t)); t = re.sub(r'\b%s:' % re.escape(who), ' ', t) if who else t
    t = re.sub(r'\s+', ' ', t).replace('[', '').replace(']', '').strip(); t = re.sub(r' ([,.!?])', r'\1', t)
    for p, n in PRETTY: t = p.sub(n, t)
    t = re.sub(r"\bi\b(?=[ ',]|$)", 'I', t)
    return re.sub(r'(^|[.!?]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), t)


def says(start, who):
    """Every message this person can say, following the script's own pointers. Returns (condition, text) pairs."""
    bank = start[:2]; todo, seen, out = [(start, '')], set(), []
    while todo:
        a, cond = todo.pop(0)
        if a in seen or a not in BLOCKS: continue
        seen.add(a); raw = '\n'.join(BLOCKS[a]); first = cond; lines = []
        for l in BLOCKS[a]:      # a full line is 18 letters wide, and the next one follows without a space
            l = re.sub(r'\s*\[(?:button|end[^\]]*)\]', '', l); tags = re.findall(r'\{[^}]*\}', l); l = re.sub(r'\{[^}]*\}', '', l) if 'CHOICE' not in l else 'yes no'; lines.append(' '.join(l[k:k + 18] for k in range(0, max(len(l), 1), 18)))
        g = re.search(r'\{IF_ITEM ([0-9a-f]{2}) ([0-9a-f]{4}) ([0-9a-f]{4})\}', raw)
        for f in re.findall(r'\{IF_FLAG ([0-9a-f]{2}) ([0-9a-f]{4}) ([0-9a-f]{4})\}', raw):      # flag clear: first address; set: second. One of them is usually this very message
            w = WHEN.get(f[0], 'event ' + f[0]); clear, done = '%s:%s' % (bank, f[1]), '%s:%s' % (bank, f[2])
            early = not re.search('[a-z]{3}', re.sub(r'\{[^}]*\}', '', raw[:raw.index('{IF_FLAG ' + ' '.join(f))]).replace(who, ''))      # a test after the text only decides what happens next
            if clear in BLOCKS: todo.append((clear, 'Until ' + w)); first = 'After ' + w if early else first
            elif early: first = 'Until ' + w
            if done in BLOCKS: todo.append((done, 'After ' + w))
        if g: todo.append(('%s:%s' % (bank, g.group(3)), 'If you still have it'))
        for x in re.findall(r'\{CHOICE ([0-9a-f]{4}) ([0-9a-f]{4})\}', raw): todo.append(('%s:%s' % (bank, x[1]), 'If you say no'))
        for x in re.findall(r'end -> ([0-9a-f]{4})', raw): todo.append(('%s:%s' % (bank, x), 'After that'))
        t = readable(re.sub(r'\byes +no\b', ' (Yes / No) ', '\n'.join(lines)), who)
        if len(t) > 3: out.append((first, t))
    if len(out) > 1 and out[0][0].startswith('After ') and out[1][0].startswith('Until '): out.append(out.pop(0))      # earlier lines first
    return out


# ---------------------------------------------------------------- pictures
def data_uri(im, fmt='PNG'):
    b = io.BytesIO(); im.save(b, fmt, optimize=True); return 'data:image/%s;base64,%s' % (fmt.lower(), base64.b64encode(b.getvalue()).decode())


def map_picture(i):
    im = Image.open(ROOT / 'data' / 'maps' / ('map_%03d.png' % i)).convert('RGB'); w, h = im.size; box = im.convert('L').point(lambda v: 255 if v > 6 else 0).getbbox() or (0, 0, w, h)
    box = (max(0, box[0] // 8 * 8 - 8), max(0, box[1] // 8 * 8 - 8), min(w, -(-box[2] // 8) * 8 + 8), min(h, -(-box[3] // 8) * 8 + 8)); c = im.crop(box); pal = c.quantize(64, dither=0)
    return data_uri(pal), box, c.size


monster_picture = {m['id']: data_uri(Image.open(ROOT / 'data' / 'monsters' / ('monster_%02d.png' % int(m['id']))).convert('RGB').quantize(32)) for m in MON if (ROOT / 'data' / 'monsters' / ('monster_%02d.png' % int(m['id']))).exists()}
monster_img = lambda i, alt='': '<img src="%s" alt="%s">' % (monster_picture[i], alt) if i in monster_picture else '<span></span>'      # the empty one keeps its column
OPP = dict(fire='water', water='fire', wind='earth', earth='wind'); EL = lambda e: '<span class="el %s">%s</span>' % (e, e)
area_monsters = collections.defaultdict(dict)
for g in GROUPS:
    if g['kind'] == 'random':
        for i in g['ids'].split(): area_monsters[g['area']][i] = 1
found = collections.defaultdict(list)
for p, _, ms in PLACES:
    for i in ms:
        for k in area_monsters.get(MAPS[i]['battle_area'], ()):
            if p not in found[k]: found[k].append(p)
MID = {m['id']: m for m in MON}; mon_link = lambda i: '<a href="#enemy-%s">%s</a>' % (i, TITLE(MID[i]['name']))
item_effect = {i['name']: i['effect'] for i in ITEMS}


# ---------------------------------------------------------------- places
def place_html(p, kind, ms):
    o = ['<section class="place" id="place-%s"><h3>%s</h3>' % (slug(p), esc(p))]; en = list(dict.fromkeys(k for i in ms for k in area_monsters.get(MAPS[i]['battle_area'], ())))
    boss = [(b, w) for b, w, *_ in BOSSES if w[0] == p]
    facts = []
    if boss: facts.append('<b>Bosses:</b> ' + ', '.join('<a href="#boss-%s">%s</a>' % (slug(b), esc(b)) for b, _ in boss))
    if en: hp = [int(MID[k]['hp']) for k in en]; facts.append('<b>Enemies (%d-%d HP):</b> ' % (min(hp), max(hp)) + ', '.join(mon_link(k) for k in sorted(en, key=lambda k: int(MID[k]['hp']))))
    gv = [(g['name'], g['gives']) for g in GIVERS if int(g['map']) in ms and g['gives']]; he = [g['name'] for g in GIVERS if int(g['map']) in ms and g['heals']]
    if gv: facts.append('<b>Free items:</b> ' + ', '.join('%s from %s' % (esc(TITLE(b)), a.capitalize()) for a, b in gv))
    if he: facts.append('<b>Rest:</b> ' + ', '.join(a.capitalize() for a in he))
    if facts: o.append('<ul class="facts">%s</ul>' % ''.join('<li>%s</li>' % f for f in facts))
    cards = []
    for i in ms:
        uri, box, (w, h) = map_picture(i); pins, lst = [], []
        for kind2, rows in (('spirit', SPIRITS), ('chest', CHESTS)):
            for n, c in enumerate([c for c in rows if int(c['map']) == i], 1):
                key = '%s-%s' % (kind2, c['number']); nm = 'Spirit' if kind2 == 'spirit' else TITLE(c['item']); t = '%s%d' % (kind2[0].upper(), n); x = (int(c['x']) * 8 + 8 - box[0]) / w * 100; y = (int(c['y']) * 8 + 8 - box[1]) / h * 100
                pins.append('<i class="pin %s" data-key="%s" style="left:%.2f%%;top:%.2f%%" title="%s">%s</i>' % (kind2, key, x, y, esc(nm), t)); lst.append('<label><input type="checkbox" data-key="%s" data-kind="%s"> <b class="tag %s">%s</b> %s</label>' % (key, kind2, kind2, t, esc(nm)))
        to = list(dict.fromkeys(place_of.get(int(e['to_map']), '') if place_of.get(int(e['to_map'])) != p else label(OLD.get(int(e['to_map']), int(e['to_map']))) for e in EXITS if int(e['map']) == i)); to = [t for t in to if t]
        talk = []
        for c in CHARS:
            if int(c['map']) != i or c['name'] in ('horse', 'sheep') or not c['text']: continue
            s = says(c['text'], c['name'])
            if s: talk.append('<dt>%s</dt><dd>%s</dd>' % (c['name'].capitalize(), ''.join('<p>%s%s</p>' % ('<span class="cond">%s:</span> ' % esc(a) if a else '', esc(b)) for a, b in s)))
        big = max(w, h) > 330; extra = ''.join(('<div class="check">%s</div>' % ''.join(lst) if lst else '', '<p class="to"><b>Leads to:</b> %s</p>' % esc(', '.join(to)) if to else '', '<details class="talk"><summary>What people say</summary><dl>%s</dl></details>' % ''.join(talk) if talk else ''))
        cards.append('<figure class="map%s" id="map-%d" data-search="%s"><div class="pic" style="aspect-ratio:%d/%d;max-width:%dpx"><img loading="lazy" src="%s" alt="Map of %s">%s</div><figcaption><h4>%s <small>map %d</small></h4>%s</figcaption></figure>' % (' big' if big else '', i, esc('%s, %s' % (label(i), p)), w, h, min(w * 2, 1100) if big else min(w * 2, 420), uri, esc(label(i)), ''.join(pins), esc(label(i)), i, extra))
    o.append('<div class="maps-grid">%s</div></section>' % ''.join(cards)); return '\n'.join(o)


# ---------------------------------------------------------------- bosses: name, (place, where), monster id, story, what players do
BOSSES = [
    ('Tim', ('Melrode', 'in the house in the pasture'), '67', 'A stranger who does not want to be found.', 'Any spell, or the staff.'),
    ('Solvaring', ('Connor Forest', 'in the bandit fortress'), '78', 'Kidnapped Princess Flora. You get the earth orb.', 'One Wind Cutter Lv3 can be enough.'),
    ('Kiliac', ('West Carmagh', 'on the boat from the Dondoran Flats'), '68', 'The pirate prince robs the boat.', 'One Wind Cutter Lv3 can be enough. Below 100 HP he only uses his stronger attack.'),
    ('The dragon', ('Cull Hazard', 'at the far end of the cave'), '69', 'Tests whether you can face the book.', 'Fire magic. Its breath can kill in one go: move right, then up above the flames.'),
    ('Leonardo', ('Normoon', 'upstairs in the inn'), '72', 'A rival who wants a match.', 'Earth magic, such as Magnet Rock about 5 times.'),
    ('Zelse', ('Windward Forest', 'deep in the forest'), '79', 'Stopped the wind with the wind jade. You get it.', 'Spirit Armor Lv2 first, because the big wind attack can kill in one go. Then earth magic, or Wind Bomb from up close.'),
    ('Winged sunfish', ("Kiliac's ship", 'when you leave the cabin'), '42', 'A sea monster attacks the ship.', 'Easy. Fire magic or one Wind Cutter Lv3.'),
    ('Nepty', ('Isle of Skye', 'on the lake floor'), '80', 'Stole the water jewel. You get it.', 'Fire Ball Lv3, or Spirit Armor Lv2 and Wind Bomb.'),
    ('Lavaar', ('Baragoon Tunnel', 'in the first ruins'), '83', 'Cursed by the book and asking to be stopped.', 'Two Wind Cutter Lv3. Don\'t stand in his attacks: they hit on every moment of contact.'),
    ('Fargo', ('Baragoon Tunnel', 'in the second ruins'), '81', 'An escaped killer who wants every orb. You get the fire ruby.', 'Water magic, or Wind Bomb twice. Does little damage.'),
    ('Lavaar, the last fight', ('Brannoch Castle', 'during the cannon scene'), '84', 'First his old form again with 900 HP, then straight on to this one.', 'Spirit Armor Lv2, then about four Wind Cutter Lv3.'),
    ('Shilf', ('Shamwood', 'at the top of the temple'), '73', 'Guards the magic mirror.', 'Earth magic such as Magnet Rock. Many weak hits, so armour is not needed. Below 300 HP the attacks change.'),
    ('The dragon again', ('Cull Hazard', 'at the far end of the cave'), '74', 'You need one of its scales.', 'Fire magic, or four Wind Cutter Lv3. Easier than it sounds.'),
    ('Guilty', ('Brannoch Castle', 'as soon as you arrive'), '85', "The king's researcher. There is no way back from here on.", 'Spirit Armor Lv2, then Wind Bomb from up close, or water magic.'),
    ('King Beigis', ('Brannoch Castle', 'in the throne room'), '82', 'Knows he is being used, and does not care.', 'The same as Guilty. His second attack grabs you and hits 11 times.'),
    ('Mammon', ('World of Mammon', 'at the end of the path'), '75', 'The evil behind everything.', 'Wind magic with Spirit Armor Lv2 always up. Rest at the Spirit of Stone and save first. The missiles are the worst attack.')]


def doc_table(page, head):
    """The rows of the table in a page of docs/ whose header starts like this, as lists of cells."""
    t = (DOCS / page).read_text(encoding='utf-8'); i = t.index(head); return [[c.strip() for c in l.strip('|').split('|')] for l in t[i:t.index('\n\n', i) if '\n\n' in t[i:] else None].split('\n')[2:] if l.startswith('|')]


def picture(name, box=None, scale=1):
    im = Image.open(ROOT / 'data' / 'graphics' / (name + '.png')).convert('RGBA')
    if box: im = im.crop(box(im))
    return data_uri(im.resize((im.width * scale, im.height * scale), 0) if scale > 1 else im)


ATTACKS = {r[0].replace(' *', ''): (*r[1:], '*' in r[0]) for r in doc_table('MONSTERS.md', '| Boss | What you see |')}      # a star: worked out from the code, not tested in the game


def boss_html():
    o = []
    for n, (b, (p, where), i, story, tip) in enumerate(BOSSES, 1):
        m = MID[i]; o.append('<article class="boss" id="boss-%s" data-search="%s">%s<div><h3><span class="n">%d</span> %s</h3><p class="where"><a href="#place-%s">%s</a>, %s</p><p>%s</p><p class="stats">%s &nbsp;·&nbsp; <b>%s</b> HP &nbsp;·&nbsp; attack %s &nbsp;·&nbsp; defence %s &nbsp;·&nbsp; agility %s &nbsp;·&nbsp; use %s</p>%s<p><b>Players say:</b> %s</p></div></article>' % (slug(b), esc(b), monster_img(i, esc(b)), n, esc(b), slug(p), esc(p), esc(where), esc(story), EL(m['element']), '{:,}'.format(int(m['hp'])), m['attack'], m['defense'], m['agility'], EL(OPP[m['element']]), next(('<p><b>Attacks:</b> %s. <b>What helps:</b> %s.%s</p>' % (inline(v[0].rstrip('.')), inline(v[1].rstrip('.')), ' <small>(Worked out from the code, not tested in the game.)</small>' if v[2] else '') for k, v in ATTACKS.items() if k.lower() in b.lower()), ''), esc(tip)))
    return '\n'.join(o)


def enemy_html():
    act = {'chaser': 'Walks to you', 'random chaser': 'Walks to you, picks between two attacks', 'chasing caster': 'Walks to you, always the same spell', 'random turret': 'Stands still, picks between two attacks', 'turret': 'Stands still, always the same attack', 'brawler': 'Only attacks when it reaches you', 'guard': 'Stands still'}
    rows = []
    for m in sorted((m for m in MON if found.get(m['id'])), key=lambda m: int(m['hp'])):
        atk = ', '.join(dict.fromkeys(TITLE(a) for a in (m['attack_1'], m['attack_2']) if a and not re.match(r'(own|10:|boss|unnamed)', a)))
        rows.append('<tr id="enemy-%s" data-search="%s"><td>%s</td><td><b>%s</b><br>%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td><td>%s<br><small>%s</small></td><td>%s</td><td>%s</td></tr>' % (m['id'], esc(TITLE(m['name'])), monster_img(m['id']), esc(TITLE(m['name'])), EL(m['element']), m['hp'], m['attack'], m['defense'], m['agility'], m['exp'], esc(act.get(m['behaviour'], m['behaviour'])), esc(atk), esc(TITLE(m['drop'])) or '-', ', '.join('<a href="#place-%s">%s</a>' % (slug(p), esc(p)) for p in found[m['id']])))
    return '<div class="scroll"><table class="enemies"><thead><tr><th></th><th>Enemy</th><th class="r">HP</th><th class="r">Attack</th><th class="r">Defence</th><th class="r">Agility</th><th class="r">Exp</th><th>What it does</th><th>Drops</th><th>Where</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(rows)


def spell_html():
    o = []; S = R('spells'); path = {}
    for n, _, how, hits in doc_table('SPELLS.md', '| Spell | Speed | Path'):
        for k in re.sub(r' lv1-3', '', n.lower()).split(', '): path[k] = '%s. <b>Hits:</b> %s.' % (inline(how), inline(hits))
    def shape(q):
        f = ROOT / 'data' / 'graphics' / 'spells' / (q['name'].replace(' ', '_').replace("'", '') + '.png')
        if not q['power'] or not f.exists(): return ''
        im = Image.open(f); c = im.crop((0, 0, min(im.width, 2 * int(q['width']) + 8 if im.width > 70 else im.width), min(im.height, 66))); return '<img class="cast" src="%s" alt="">' % data_uri(c) if c.getbbox() else ''
    for e in ('fire', 'wind', 'water', 'earth'):
        rows = []
        for s in S:
            if s['element'] != e: continue
            orders = '<br>'.join(' '.join('<span class="key %s">%s</span>' % (k, k) for k in q.split(' + ')) for q in s['presses'].split(' or ')); need = ' '.join('<span class="lv %s">%s %s</span>' % (k, k, s[k + '_level']) for k in ('fire', 'wind', 'water', 'earth') if s[k + '_level'])
            rows.append('<tr id="spell-%s" data-search="%s (spell)"><td><b>%s</b>%s</td><td>%s</td><td>%s</td><td class="r">%s</td><td>%s</td></tr>' % (s['id'], esc(TITLE(s['name'])), esc(TITLE(s['name']).replace('Vanpire', 'Vampire')), shape(s), orders, need, s['mp'], esc(s['effect'][:1].upper() + s['effect'][1:]) + ('<br><small>%s</small>' % path[re.sub(r' lv\d', '', s['name'])] if s['power'] else '')))
        o.append('<h3 id="spells-%s">%s</h3><div class="scroll"><table><thead><tr><th>Spell</th><th>Press</th><th>Levels needed</th><th class="r">MP</th><th>What it does</th></tr></thead><tbody>%s</tbody></table></div>' % (e, e.capitalize(), ''.join(rows)))
    return '\n'.join(o)


def item_html():
    o = []; who = collections.defaultdict(list); ch = collections.defaultdict(list); dr = collections.defaultdict(list)
    for g in GIVERS:
        if g['gives']: who[g['gives']].append('%s (%s)' % (g['name'].capitalize(), place_of.get(int(g['map']), '')))
    for c in {c['number']: c for c in CHESTS}.values(): ch[c['item']].append(place_of.get(int(c['map']), ''))
    for m in MON:
        if m['drop'] and found.get(m['id']): dr[m['drop']].append(m['id'])
    lot = {l['prize']: l for l in R('lottery')}; story = {'earth orb': 'From Flora, after Solvaring', 'wind jade': 'From Zelse', 'water jewel': 'From Nepty', 'fire ruby': 'From Fargo', 'eletale book': 'From Shannon', 'dark gaol key': 'From Shannon'}

    def row(i):
        n = i['name']; src = []
        if who[n]: src.append('Free: ' + ', '.join(who[n]))
        if ch[n]: src.append('Chests: ' + ', '.join('%s%s' % (p, ' x%d' % k if k > 1 else '') for p, k in collections.Counter(ch[n]).items()))
        if dr[n]: src.append('Dropped by: ' + ', '.join(mon_link(k) for k in dict.fromkeys(dr[n])))
        if n in lot: src.append('Lottery: %s gemstone%s, %s' % (lot[n]['gemstones'], '' if lot[n]['gemstones'] == '1' else 's', lot[n]['chance'].replace('1 in 1', 'always') if lot[n]['chance'] == '1 in 1' else lot[n]['chance'] + ' chance'))
        if n in story: src.append(story[n])
        eff = i['effect'] if i['effect'] else 'story item, does nothing in battle'
        return '<tr data-search="%s"><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (esc(TITLE(n)), esc(TITLE(n)), esc(re.sub(r' \(map \d+\)', '', eff)), '<br>'.join(src) or '-')
    for t, k in (('Items you can carry', 'item'), ('Things you keep', 'key item')): o.append('<h3>%s</h3><div class="scroll"><table><thead><tr><th>Item</th><th>What it does</th><th>Where to get it</th></tr></thead><tbody>%s</tbody></table></div>' % (t, ''.join(row(i) for i in ITEMS if i['kind'] == k)))
    o.append('<h3>Spirit gemstones</h3><p>Tickets for the lottery in Limelin. Chests: %s. Dropped by: %s.</p>' % (', '.join('%s%s' % (p, ' x%d' % k if k > 1 else '') for p, k in collections.Counter(ch['spirit gemstones']).items()), ', '.join(mon_link(k) for k in dict.fromkeys(dr['spirit gemstones'])) or 'nobody'))
    return '\n'.join(o)


player = lambda name: '<audio controls preload="none" src="data/music/%s.wav"></audio>' % name


def music_html():
    t = (DOCS / 'AUDIO.md').read_text(encoding='utf-8'); rows = []
    for m in re.finditer(r'^\| ([0-9a-f]{2}) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', t, re.M):
        n = m.group(1); rows.append('<tr data-search="Song %s"><td><b>%s</b></td><td>%s</td><td>%s</td>%s</tr>' % (n, n, inline(re.sub(r' ?\(maps? [^)]*\)| ?\(\d[^)]*\)', '', m.group(2))), esc(m.group(3)), '<td>%s</td>' % (player('song_' + n) + ('<br><small>With the missing bass:</small><br>' + player('song_91_with_missing_bass') if n == '91' else '')) if MUSIC else '') if int(n, 16) > 0x40 else '')
    return '<p>The game numbers its songs but gives them no titles. %s</p><div class="scroll"><table><thead><tr><th>Song</th><th>Where you hear it</th><th>Loop</th>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        'The players use the recordings in <code>data/music/</code>, next to this page.' if MUSIC else 'This page has no recordings. <code>tools/extract_music.py</code> makes them from your own ROM.', '<th>Listen</th>' if MUSIC else '', ''.join(rows))


def rd(p):
    """A page without the lines that only make sense in separate files: where it belongs, and its list of sections. Links named after a file get the page's title."""
    t = p.read_text(encoding='utf-8'); t = re.sub(r'^\[Documentation\]\([^)]*\) · [^\n]*\n\n', '', t, count=1, flags=re.M); t = re.sub(r'\*\*On this page:\*\*.*?\n\n', '', t, count=1, flags=re.S)
    name = lambda m: '[%s](%s)' % (next((l[2:].split(':')[0] for l in q.read_text(encoding='utf-8').split('\n') if l.startswith('# ')), m[1]) if (q := (p.parent / m[2].split('#')[0])).exists() and q.suffix == '.md' else m[1], m[2])
    return re.sub(r'\[((?:research/)?[A-Z0-9_]+\.md)\]\(([^)]+)\)', name, t)


def without(p, *pairs):
    """The file's text with a few sentences changed that only make sense in separate files."""
    t = rd(p)
    for a, b in pairs:
        a = re.sub(r'\\?\s+', r'\\s+', re.escape(a)); assert len(re.findall(a, t)) == 1, (p.name, a); t = re.sub(a, lambda m: b, t)
    return t


REPO = 'https://github.com/CanadaX21/quest-brians-journey'
ABOUT = '''<p>This page is part of <a href="%s">quest-brians-journey</a>, a documented disassembly of <em>Quest RPG: Brian's Journey</em> for the Game Boy Color. The repository has the same notes as separate pages, the tables, the tools and the tests.</p>
<p><strong>It is unofficial.</strong> The project is independent of Nintendo and the game's rights holders. The maps, the pictures and what the characters say come from the game, and all rights to them belong to their owners.</p>
<p><strong>It is AI-assisted.</strong> Anthropic's Claude did the analysis, naming, documentation and tools, under human direction. Some explanations will be wrong. <a href="#doc-methodology">Methodology</a> says how each kind of statement is known.</p>
<p><a href="%s/blob/main/CREDITS.md">The credits</a> list everyone whose work is used here. If you spot an error, please <a href="%s/issues">open an issue</a>.</p>''' % (REPO, REPO, REPO)

nsp, nch = len({s['number'] for s in SPIRITS}), len({c['number'] for c in CHESTS})
SECTIONS = [
    ('start', 'Start here', markdown(without(A / 'OVERVIEW.md', (' **This page gives away the whole story.**', '')), 'start')), ('journey', 'The journey', markdown(without(A / 'JOURNEY.md', ('Numbers in [square brackets] are maps, listed in [The world](WORLD.md) and pictured on the [web page](../index.html). Names', 'Click a map number to see the place. Names')), 'journey', maplinks=True)), ('people', 'The people', markdown(rd(A / 'PEOPLE.md'), 'people')),
    ('rules', 'How it works', markdown(rd(A / 'RULES.md'), 'rules')), ('tips', 'How people play it', markdown(rd(N / 'STRATEGY.md'), 'tips')),
    ('places', 'Places and maps', '<p>Every place in story order, as you normally see it. Earlier versions of a place, and maps used only in story scenes, are left out. <b class="tag spirit">S</b> marks a hidden spirit and <b class="tag chest">C</b> a chest. Tick them off as you find them; this browser remembers. Click a map to enlarge it.</p><p class="progress">Found: <b id="n-spirit">0</b> of %d spirits, <b id="n-chest">0</b> of %d chests <button id="reset">Clear</button></p><p class="jump">%s</p>' % (nsp, nch, ' '.join('<a href="#place-%s">%s</a>' % (slug(p), esc(p)) for p, _, _ in PLACES)) + '\n'.join(place_html(*p) for p in PLACES)),
    ('bosses', 'Bosses', '<p>In the order you meet them. Numbers come from the game. How the attacks behave was tested in an emulator unless it says otherwise. "Players say" comes from players\' guides.</p>' + boss_html()), ('enemies', 'Enemies', '<p>All enemies from random battles, weakest first. Use the opposite element for 25% more damage.</p>' + enemy_html()),
    ('spells', 'Spells', '<p>In the spell menu, <span class="key fire">fire</span> is up, <span class="key wind">wind</span> right, <span class="key water">water</span> down and <span class="key earth">earth</span> left. The order matters.</p>' + spell_html()),
    ('items', 'Items and lottery', item_html()), ('music', 'Music', music_html()), ('secrets', 'Secrets and bugs', markdown(rd(A / 'SECRETS.md'), 'secrets') + '<h3>The border this version never shows</h3><p>The ROM still holds support for the Super Game Boy, which could put a frame around the game on a television. Nothing in this version uses it. The Japanese version is said to show a different one. This is the frame:</p><p><img class="found" src="%s" alt="A frame of crudely drawn heads that look like Brian and Princess Flora, with red balls above and below"></p>' % picture('screens/super_game_boy_border')),
    ('playthrough', 'A playthrough by script', markdown(rd(A / 'PLAYTHROUGH.md'), 'playthrough')), ('quest64', 'Compared with Quest 64', markdown(rd(N / 'QUEST64.md'), 'quest64')),
    ('claims', 'What players say, checked', markdown(rd(N / 'CLAIMS.md'), 'claims')), ('background', 'Background and reviews', markdown(rd(N / 'BACKGROUND.md'), 'background')),
    ('technical', 'Decomp notes', '<p>How the ROM works, one part at a time, with addresses. Click to open.</p>' + '\n'.join('<details class="doc" id="doc-%s"><summary>%s</summary>%s</details>' % (slug(f), esc(title(f)), markdown(rd(DOCS / (f + '.md')), 'doc-' + slug(f))) for f in TECHNICAL)),
    ('about', 'About this page', ABOUT)]
CSS = rd(ROOT / 'tools' / 'site.css') + ('audio{height:34px;max-width:260px}\n' if MUSIC else ''); JS = rd(ROOT / 'tools' / 'site.js')
page = '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Quest: Brian\'s Journey - Complete Guide</title><style>%s</style></head><body><nav><a class="brand" href="#top">Quest: Brian\'s Journey</a><div class="find"><input id="q" type="search" placeholder="Find a place, enemy, spell..." aria-label="Search" autocomplete="off"><ul id="hits"></ul></div>%s</nav><main id="top"><header><h1>Quest: Brian\'s Journey</h1><p>Everything this project knows about the game in one place: the story, the route, the rules and the secrets. <strong>Full spoilers.</strong></p><p class="note">Unofficial and AI-assisted: <a href="#about">about this page</a>.</p></header>%s</main><script>%s</script></body></html>\n' % (
    CSS, ''.join('<a href="#%s">%s</a>' % (i, esc(t)) for i, t, _ in SECTIONS), '\n'.join('<section class="part" id="%s"><h2>%s</h2>%s</section>' % (i, esc(t), b) for i, t, b in SECTIONS), JS)
out = ROOT / ('index_with_music.html' if MUSIC else 'index.html'); out.write_text(page, encoding='utf-8', newline='\n')
ids = re.findall(r' id="([^"]+)"', page); links = set(re.findall(r'href="#([^"]+)"', page))
print('%.1f MB | links without a target: %s | ids used twice: %s' % (len(page) / 1e6, sorted(links - set(ids))[:20], [i for i, n in collections.Counter(ids).items() if n > 1][:10]))
no_picture = [m['id'] for m in MON if m['id'] not in monster_picture and m['id'] not in ('70', '71', '76', '77')]      # those four are only body parts, and never have one
if no_picture: print('%d enemy pictures are missing from data/monsters/, and the page leaves them out. docs/BUILDING.md says how to make them.' % len(no_picture))
print('maps left out:', sorted(set(MAPS) - {i for _, _, ms in PLACES for i in ms}), '| spirits not shown:', sorted({s['number'] for s in SPIRITS} - set(re.findall('data-key="spirit-(..)"', page))), '| chests not shown:', sorted({c['number'] for c in CHESTS} - set(re.findall('data-key="chest-(..)"', page))))
