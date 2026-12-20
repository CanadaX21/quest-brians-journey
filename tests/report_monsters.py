"""python report_monsters.py all|low|stick : compare what test_monsters.py logged with the guide"""
import json, glob, collections, csv, sys
from lab import DATA, ROM, WORK
PAT = WORK + '/mon_%s_*.jsonl' % sys.argv[1]
M = list(csv.DictReader(open(DATA / 'monsters.csv', encoding='utf-8')))
rom = ROM.read_bytes(); rec = lambda i: rom[0x20000 + 0x1006 + 38*i:][:38]
T = collections.defaultdict(list); hits = []; errs = []; groups = 0
for f in glob.glob(PAT):
    for l in open(f):
        r = json.loads(l)
        if 'error' in r: errs.append((r['group'], r['error'][:60])); continue
        groups += 1; hits += r['hits']
        for t in r['turns']: T[t['id']].append(t)
print('groups', groups, 'errors', errs[:8], '| turns', sum(map(len, T.values())), 'hits', len(hits), '| monsters seen', len(T), 'missing', [M[i]['name'] + '#%d' % i for i in range(86) if i not in T])
ok = 0; bad = collections.Counter()
for k, a, t, dmg, e in hits:
    if t['el'] != 5: continue
    base = a['atk'] if k == 'staff' else a['atk'] * e['power'] // 20
    if k == 'staff': c = {max(1, base - t['df'] if base >= t['df'] else 1) + x for x in range(4)} | {base - t['df'] + x for x in range(4) if base - t['df'] + x > 0 and base >= t['df']}
    else: c = {base + x - t['df'] if base + x >= t['df'] else 1 for x in range(4)}
    if dmg in c: ok += 1
    else: bad[k, a['atk'], e and e['power'], t['df'], dmg, tuple(sorted(c))] += 1
print('hits on brian inside the formula', ok, 'outside', sum(bad.values()), bad.most_common(8))
B = collections.defaultdict(lambda: collections.Counter()); reach = collections.defaultdict(collections.Counter); walk = collections.Counter(); far = []
for i, ts in T.items():
    r = rec(i); a1, a2 = '%02x%02x' % (r[34], r[35]), '%02x%02x' % (r[36], r[37]); b = M[i]['behaviour']
    for t in ts:
        act = 'first' if t['act'] == a1 and a1 != a2 else 'second' if t['act'] == a2 and a1 != a2 else 'same' if t['act'] == a1 else t['act']
        dy, dx = abs(t['y1'] - t['y0']), abs(t['x1'] - t['x0']); lim = max(1, min(20, t['agi'] // 12)) * 8; far.append((max(dy, dx) - lim, M[i]['name'])); moved = dy + dx > 0
        gy = max(t['y1'] - (t['by1'] + 16), t['by1'] - (t['y1'] + t['h'])); gx = max(t['x1'] - (t['bx1'] + 16), t['bx1'] - (t['x1'] + t['w'])); near = max(gy, gx) <= 0
        B[b]['%s %s %s' % ('near' if near else 'far', act, '')] += 1; walk[b, moved] += 1
for b in sorted(B): print('%-15s %s | moved %d stayed %d' % (b, dict(B[b].most_common(9)), walk[b, True], walk[b, False]))
print('walked further than agility/12 tiles:', sum(x > 0 for x, _ in far), 'of', len(far), '| worst', sorted(far, reverse=True)[:4])
