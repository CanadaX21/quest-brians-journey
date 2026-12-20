"""Run every test, several at a time, and write the results to work/results.txt: python run_all.py [HOW MANY AT A TIME]. Takes a few minutes."""
import concurrent.futures as cf, csv, json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent; WORK = HERE / 'work'; DATA = HERE.parent / 'data'; t0 = time.time()
def run(*a):
    r = subprocess.run([sys.executable, *map(str, a)], cwd=HERE, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else 'FAILED: ' + (r.stderr.strip().split('\n') or ['?'])[-1]
if not (WORK / 'states' / 'field.state').exists(): print(run('make_state.py')[:100])
EV = {e['event']: e for e in csv.DictReader(open(DATA / 'events.csv', encoding='utf-8'))}; GROUP = {g['slot']: g['monsters'] for g in csv.DictReader(open(DATA / 'battle_groups.csv', encoding='utf-8')) if g['kind'] == 'scripted'}
KEYS = ['earth orb', 'wind jade', 'water jewel', 'fire ruby', 'eletale book', 'dark gaol key']
def story(e):
    for n in range(7):      # some people can only be reached from one side, so try other places
        t = run('test_story.py', e, n).split('\n')[-1]
        if not t.startswith('{'): return 'event %s %s' % (e, t)
        r = json.loads(t)
        if r.get('with_flag') == 'starts': break
    else: return 'event %s never started' % e
    x = EV[e]; seen = r['log']['maps']; want = [int(v) for v in x['maps'].split()]; fights = [GROUP[str(b)] for b in r['log']['battles']]; got = ', '.join(KEYS[i] for i in r['items'] if i < 6)
    ok = r['finished'] and not [m for m in want if m not in seen] and fights == [b for b in x['battles'].split('; ') if b] and got == x['gets']
    return 'event %s %s | without the flag it needs: %s | maps %s | battles %s | key items %s' % (e, 'ok' if ok else 'CHECK', r['without_previous_flag'], seen, fights, got or '-')
jobs = {}
for e in ['%02x' % i for i in range(1, 0x1d)]: jobs['story ' + e] = (story, e)
for m, n in (('exits', 8), ('chests', 2), ('spirits', 3), ('people', 2)):
    for i in range(n): jobs['%s %d' % (m, i)] = (run, 'test_places.py', m, i, n)
for m in ('travel', 'door', 'speed', 'save'): jobs[m] = (run, 'test_places.py', m)
for m in ('escape', 'invalidity', 'rewards', 'kills', 'levelup', 'growth', 'defence', 'run', 'items'): jobs['battle ' + m] = (run, 'test_battle.py', m)
for m in ('gear', 'wings', 'group5', 'encounters', 'choice', 'undo'): jobs['more ' + m] = (run, 'test_more.py', m)
for m in ('hut', 'hits', 'staff', 'levels'): jobs['guides ' + m] = (run, 'test_guides.py', m)
for i in range(4): jobs['guides bomb %d' % i] = (run, 'test_guides.py', 'bomb', i, 4)
for m in ('drops', 'vampire', 'zero', 'compression', 'agility', 'confusion', 'extinction', 'frozen', 'bosses', 'rock3', 'avalanche', 'first_left', 'reset', 'empty_saves'): jobs['findings ' + m] = (run, 'test_findings.py', m)
for i in range(3): jobs['rest lottery %d' % i] = (run, 'test_rest.py', 'lottery', i, 3); jobs['rest enemyspells %d' % i] = (run, 'test_rest.py', 'enemyspells', i, 3)
for a in (('spells', 0, 2), ('spells', 1, 2), ('walk',), ('vibrato',), ('title',), *(('bosses', i, 5) for i in range(5))): jobs['paths ' + ' '.join(map(str, a))] = (run, 'test_paths.py', *a)
for e in ('03', '0b', '11'): jobs['walks ' + e] = (run, 'test_walks.py', e)
for m in ('mailbox', 'limits'): jobs['rest ' + m] = (run, 'test_rest.py', m)
jobs['more mp'] = (run, 'test_more.py', 'mp', 40)
for i in range(10): jobs['monsters all %d' % i] = (run, 'test_monsters.py', i, 10, 6000, 'all')
for i in range(3): jobs['monsters low %d' % i] = (run, 'test_monsters.py', i, 3, 5000, 'low'); jobs['monsters stick %d' % i] = (run, 'test_monsters.py', i, 3, 5000, 'stick')
for i in range(6): jobs['spells %d' % i] = (run, 'test_spells.py', i, 6, 20)
with cf.ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 4) - 2)) as pool:
    fut = {k: pool.submit(*j) for k, j in jobs.items()}; res = {k: f.result() for k, f in fut.items()}
out = []
for m in ('exits', 'chests', 'spirits', 'people'):
    parts = [res.pop(k) for k in list(res) if k.startswith(m + ' ')]; good = [json.loads(p.split('\n')[-1]) for p in parts if not p.startswith('FAILED')]
    out.append('%s: %d ok, others: %s %s' % (m, sum(g['ok'] for g in good), [w for g in good for w in g['wrong']], [p for p in parts if p.startswith('FAILED')] or ''))
for k, v in res.items():
    if k.split()[0] in ('monsters', 'spells'):
        if v.startswith('FAILED'): out.append(k + ' ' + v)
    else: out.append(v if k.startswith('story') else '\n--- %s\n%s' % (k, v))
for m in ('all', 'low', 'stick'): out.append('\n--- monsters, %s\n%s' % (m, run('report_monsters.py', m)))
out.append('\n--- spells\n' + run('report_spells.py')); (WORK / 'results.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('done in %d seconds, see work/results.txt' % (time.time() - t0))
