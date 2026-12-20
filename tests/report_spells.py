"""Summarise what test_spells.py logged."""
import json, glob, collections, csv
from lab import DATA, WORK
R = collections.defaultdict(list)
for f in glob.glob(WORK + '/spell_*.jsonl'):
    for l in open(f): r = json.loads(l); R[r['spell']].append(r)
S = {s['name']: s for s in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}
WEAK = {0: 2, 1: 3, 2: 0, 3: 1}; bad = collections.Counter(); ok = 0; tot = 0
for n in S:
    if n not in R: continue
    rs = R[n]; mp = collections.Counter(r['mp_cost'] for r in rs); nh = collections.Counter(len([h for h in r['hits'] if h[0] == 'spell']) for r in rs)
    for r in rs:
        for k, a, t, dmg, e in r['hits']:
            if k != 'spell': continue
            tot += 1; lv = e['levels'][e['el']]; lo = lv * e['power'] // 10 + 2 * lv; c = set()
            for x in range(4):
                v = lo + x
                if WEAK[e['el']] == t['el']: v = v // 4 + v
                elif e['el'] == t['el']: v = v - v // 2
                c.add(v - t['df'] if v - t['df'] >= 0 else 1)
            if dmg in c: ok += 1
            else: bad[n, dmg, tuple(sorted(c)), t['el'], e['el']] += 1
    fx = collections.Counter()
    for r in rs:
        B0, B1 = r['before']['brian'], r['after']['brian']; ch = []
        for i, (x, y) in enumerate(zip(B0['timers'], B1['timers'])):
            if x != y: ch.append('you t%02x' % (0x30 + i))
        for k in ('agi', 'df', 'atk', 'hp'):
            if B0[k] != B1[k]: ch.append('you %s %d>%d' % (k, B0[k], B1[k]) if k != 'hp' else 'you hp%s' % ('+' if B1[k] > B0[k] else '-'))
        for j, (x, y) in enumerate(zip(r['before']['mon'], r['after']['mon'])):
            for i, (p, q) in enumerate(zip(x['timers'], y['timers'])):
                if p != q: ch.append('mon%d t%02x' % (j, 0x30 + i))
            for k in ('agi', 'df', 'atk'):
                if x[k] != y[k]: ch.append('mon%d %s %d>%d' % (j, k, x[k], y[k]))
            if x['alive'] and not y['alive']: ch.append('mon%d gone' % j)
        if r['after']['mp'] > r['before']['mp'] - r['mp_cost']: ch.append('mp+')
        if r['after']['state'][0] != 3: ch.append('battle left')
        fx[tuple(ch)] += 1
    tm = sorted({y for r in rs for x0, x1 in zip([r['before']['brian']] + r['before']['mon'], [r['after']['brian']] + r['after']['mon']) for x, y in zip(x0['timers'], x1['timers']) if x != y})
    print('%-18s started %d mp %s hits %s | timers set to %s | %s' % (n, sum(r['started'] for r in rs), dict(mp), dict(nh) if S[n]['power'] else '-', ['%d%s' % (t & 127, '*' if t & 128 else '') for t in tm], '; '.join('%dx %s' % (c, ' '.join(k) or 'nothing') for k, c in fx.most_common(4))))
print('damage inside the formula: %d of %d, outside:' % (ok, tot), bad.most_common(12))
