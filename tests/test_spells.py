"""Cast every battle spell many times from the same saved moment; log what changed: python test_spells.py PART PARTS TRIALS"""
import csv, io, json, random, sys
from battle import Battle
part, parts, trials = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
from lab import DATA, WORK
KEY = dict(fire='up', wind='right', water='down', earth='left'); GROUP = 0x46b5  # two frog knights-type group in area 01
S = [s for s in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8')) if s['use'] != 'outside battle']
def strong(s):
    for i in range(4): s.m[0xc10e + i] = 50
    for a in (0xc100, 0xc102): s.setw(a, 400)
    s.setw(0xc104, 400); s.setw(0xc106, 200); s.setw(0xc108, 100); s.setw(0xc10a, 100)
b = Battle(GROUP, setup=strong); assert b.ready
while not (b.m[0xc566] == 0 and b.m[0xd58b] & 127 == 1 and b.m[0xcb27] == 2): b.run(1)
b.run(30); M = b.monsters()
for a in M: b.setw(a + 0x17, 900); b.setw(a + 0x19, 800)
snap = io.BytesIO(); b.p.save_state(snap)
def view(a): s = b.slot(a); s.update(alive=b.m[a], timers=[b.m[a + 0x30 + i] for i in range(13)], w=b.m[a + 0x15]); return s
out = open(WORK + '/spell_%d.jsonl' % part, 'w'); rnd = random.Random(part)
for i, s in enumerate(S):
    if i % parts != part: continue
    for t in range(trials):
        snap.seek(0); b.p.load_state(snap); b.hits.clear(); b.turns.clear()
        b.m[0xd82c] = rnd.randrange(256); b.m[0xd522] = rnd.randrange(256)
        before = dict(mp=b.w(0xc102), brian=view(0xc5d7), mon=[view(a) for a in M])
        b.press('b', 6, 34)
        for e in s['presses'].split(' or ')[t % (s['presses'].count(' or ') + 1)].split(' + '): b.press(KEY[e], 6, 34)
        ready = b.m[0xca4d]; b.p.button('a', 6); f = 0
        while b.m[0xcb27] != 0 and f < 60: b.run(1); f += 1
        mp = b.w(0xc102); started = b.m[0xcb27] == 0
        while b.m[0xcb27] == 0 and b.m[0xd586] == 3 and f < 1500: b.run(1); f += 1
        after = dict(mp=b.w(0xc102), brian=view(0xc5d7), mon=[view(a) for a in M], state=[b.m[0xd586], b.m[0xd58b] & 127])
        out.write(json.dumps(dict(spell=s['name'], trial=t, ready=ready, started=started, mp_cost=before['mp'] - mp, before=before, after=after, frames=f, hits=[(k, dict(atk=x['atk']), dict(df=y['df'], el=y['el'], rec=y['rec']), dmg, e) for k, x, y, dmg, e in b.hits])) + '\n')
out.close(); print('spell part', part, 'done'); b.p.stop(save=False)
