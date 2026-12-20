"""Sum up the logs of playthrough.py: how strong Brian was at each story battle, and where he died: python report_playthrough.py"""
import collections, csv, glob, json, os, re
from lab import DATA, WORK
G = {g['slot']: g['monsters'] for g in csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8')) if g['kind'] == 'scripted'}
EV = {e['event']: e for e in csv.DictReader(open(DATA / 'events.csv', encoding='utf-8'))}
RUNS = {}
for f in sorted(glob.glob(os.path.join(WORK, 'play_*_*_*.jsonl'))):
    m = re.search(r'play_(\d+)_(\d+)_(\w+)\.jsonl', f); RUNS[m[1], int(m[2]), m[3]] = [json.loads(l) for l in open(f)]
def line(r, b): return '%5.0f min  level %3d  HP %3d  MP %3d  agility %3d  defence %3d  fire/wind/water/earth %s  spirits %2d  battles %4d  fled %3d  deaths %3d' % (r['minutes'], b['level'], b['maxhp'], b['maxmp'], b['agility'], b['defence'], '/'.join(map(str, b['elements'])), r['spirits'], r['battles'], r.get('fled', 0), r['deaths'])
for (seed, detour, style), log in RUNS.items():
    print('\n=== seed %s, detour %s, %s' % (seed, {0: 'none', 100000: 'everything'}.get(detour, '%d steps' % detour), style)); lost = collections.Counter()
    for r in log:
        if 'event' in r:
            e = EV.get(r['event'], {}); print('%s %-34s %s%s' % (r['event'], (e.get('battles') or '-')[:34], line(r, r['before']), '  lost before: %s' % dict(lost) if lost else '')); lost = collections.Counter()
        elif 'died_on_map' in r: lost['%s' % ('battle: ' + G.get(str(r['in_battle']), '?') if r['in_battle'] else 'map %d' % r['died_on_map'])] += 1
        else: print('end: %s  %s' % (r['end'], line(r, r)))
    if lost: print('   lost since: %s' % dict(lost))
