"""Play the game from a new game to the credits: python playthrough.py SEED DETOUR [MAXFRAMES] [staff|magic] [EVENT]

DETOUR: how many steps the player goes out of their way for a chest or spirit (0 none, 100000 everything that can be reached).
staff (the usual way to play): hits with the staff when an enemy is near, casts when that is clearly better, runs away when nearly beaten. magic: casts whenever it pays.
Uses only buttons. It never uses items, rests at inns, and when it dies it goes back to the last rest and trains one more level.
Saves the game after every story event; give an event number to go on from there.
Writes work/play_SEED_DETOUR_STYLE.jsonl: one line per story event with Brian's strength when he got there.
"""
import collections, csv, io, json, random, sys
from lab import Lab, DATA, WORK
from route import *
from walk import MAPS, R, grid
seed, detour = int(sys.argv[1]), int(sys.argv[2]); LIMIT = int(sys.argv[3]) if len(sys.argv) > 3 else 9_000_000; STYLE = sys.argv[4] if len(sys.argv) > 4 else 'staff'; RESUME = sys.argv[5] if len(sys.argv) > 5 else ''
rnd = random.Random(seed); EL = ['fire', 'wind', 'water', 'earth']; KEY = dict(fire='up', wind='right', water='down', earth='left'); OPP = dict(fire='water', water='fire', wind='earth', earth='wind')
SP = {r['name']: dict(els=r['presses'].split(' or ')[-1 if r['name'] in ('ice knife',) else 0].split(' + '), mp=int(r['mp']), need=[int(r[e + '_level'] or 0) for e in EL], el=r['element'], power=int(r['power'] or 0)) for r in csv.DictReader(open(DATA / 'spells.csv', encoding='utf-8'))}
HITS = {'fire ball lv1': 1, 'fire ball lv2': 2, 'fire ball lv3': 3, 'wind cutter lv1': 1, 'wind cutter lv2': 4, 'wind cutter lv3': 8, 'homing arrow lv1': 3, 'homing arrow lv2': 6, 'rock lv1': 1, 'rock lv2': 1, 'rock lv3': 1, 'magnet rock': 2, 'ice knife': 1}      # how often each usually hits (test_spells.py)
TALK = {5: (60, 'morague'), 6: (90, 'leila'), 7: (90, 'leila'), 10: (78, 'leonardo'), 13: (181, 'nepty')}; HEALERS = [(int(g['map']), g['name']) for g in R('item_givers') if g['heals']]
THINGS = [('chest', int(c['map']), int(c['x']), int(c['y']), 0xc255 + int(c['number'], 16)) for c in R('chests')] + [('spirit', int(c['map']), int(c['x']), int(c['y']), 0xc355 + int(c['number'], 16)) for c in R('spirits')]
BATTLES = {i for i, m in MAPS.items() if m['random_battles']}


class Dead(Exception): pass
class Done(Exception): pass


class Player(Lab):
    def __init__(s):
        super().__init__('field.state'); s.frames = s.battles = s.deaths = 0; s.skip = {}; s.acts = collections.deque(maxlen=14); s.mark = 0; s.fled = 0; s.file = 'play_%d_%d_%s' % (seed, detour, STYLE); s.out = open('%s/%s.jsonl' % (WORK, s.file), 'a' if RESUME else 'w'); s.blocked = set(); s.logged = set(); s.train = 0
        if RESUME: s.load('%s_%s.state' % (s.file, RESUME)); k = json.load(open('%s/states/%s_%s.json' % (WORK, s.file, RESUME))); s.frames, s.battles, s.deaths, s.fled = k['counts']; s.skip = {tuple(a): b for a, b in k['skip']}; s.logged = set(k['logged'])
        s.save()
    def t(s, n=1):
        s.tick(n); s.frames += n
        if s.frames > LIMIT: raise Done('out of time')
    def push(s, b, hold=4, wait=8): s.p.button(b, hold); s.t(hold + wait)
    def sub(s): return s.m[0xd58b] & 127
    def walking(s): return s.m[0xd586] == 1 and s.sub() == 1
    def pos(s): return s.w(0xc142), s.w(0xc144) // 8, s.w(0xc146) // 8
    def flags(s): return {i for i in range(0x1f) if s.m[0xc155 + i]}
    def levels(s): return [s.m[0xc10e + i] for i in range(4)]
    def stats(s): return dict(level=s.m[0xc141], hp=s.w(0xc106), maxhp=s.w(0xc104), mp=s.w(0xc102), maxmp=s.w(0xc100), agility=s.w(0xc108), defence=s.w(0xc10a), elements=s.levels(), map=s.w(0xc142), minutes=round(s.frames / 3583.6, 1), battles=s.battles, fled=s.fled, deaths=s.deaths, spirits=sum(s.m[0xc355 + i] & 1 for i in range(256)), chests=sum(s.m[0xc255 + i] & 1 for i in range(256)))
    def log(s, **k): s.out.write(json.dumps(dict(k, **s.stats())) + '\n'); s.out.flush(); s.mark = s.frames
    def save(s): s.point = io.BytesIO(); s.p.save_state(s.point)
    def back(s): s.point.seek(0); s.p.load_state(s.point)
    def keep(s, event):
        Lab.save(s, '%s_%s.state' % (s.file, event)); json.dump(dict(counts=[s.frames, s.battles, s.deaths, s.fled], skip=list(s.skip.items()), logged=sorted(s.logged)), open('%s/states/%s_%s.json' % (WORK, s.file, event), 'w'))

    # ------------------------------------------------------------ element choice and text
    def wish(s):
        f, w, a, e = s.levels()
        for i, n in ((1, 4), (2, 4), (3, 3), (1, 12), (3, 12), (2, 13), (1, 23), (3, 20), (0, 16)):
            if s.levels()[i] < n: return EL[i]
        left = [(v / k, EL[i]) for i, (v, k) in enumerate(zip((f, w, a, e), (2, 3, 1, 2))) if v < 50]
        return min(left)[1] if left else 'fire'
    def choose(s):
        """The element menu is a square: fire and water on top, wind and earth below."""
        if s.m[0xcc52] != 3: s.t(2); return      # still opening or closing
        for b in dict(fire=('up', 'left'), water=('up', 'right'), wind=('down', 'left'), earth=('down', 'right'))[s.wish()]: s.push(b, 4, 6)
        s.push('a', 4, 10)
    def wait(s):
        """Anything that is not walking or fighting: scenes, text, choices, fades."""
        n = 0
        while not s.walking():
            st = s.m[0xd586]
            if st == 3: s.fight()
            elif st == 6: raise Dead()
            elif st == 5: raise Done('credits')
            elif st == 1 and s.sub() == 6: s.choose()
            else: s.push('a', 4, 6)
            n += 1
            if n > 40000: raise Done('stuck in state %d, %d' % (st, s.sub()))

    # ------------------------------------------------------------ battle
    def alive(s): return [a for a in [s.m[0x33d + 2 * i] << 8 | s.m[0x33e + 2 * i] for i in range(min(5, s.m[0xc588]))] if s.m[a] and s.w(a + 0x19)]
    def turn(s):
        n = k = 0
        while s.m[0xd586] == 3:
            if not s.alive(): return False
            ok = s.m[0xc566] == 0 and s.sub() == 1 and s.m[0xcb27] == 2 and s.m[0xc574] == 0 and s.m[0xcc22] == 0; n = n + 1 if ok else 0; s.t(1); k += 1
            if n >= 14: return True
            if k > 6000: s.push('a', 4, 10)
            if k > 12000: raise Done('battle hangs')
        return False
    def cast(s, name):
        s.push('b', 6, 30)
        for e in SP[name]['els']: s.push(KEY[e], 6, 30)
        s.push('a', 6, 20)
    def best(s, boss):
        L = s.levels(); mp = s.w(0xc102); mon = [(s.w(a + 0x19), s.w(a + 0x1d), EL[s.m[a + 0x21]] if s.m[a + 0x21] < 4 else 'fire') for a in s.alive()]; opts = []
        for n, h in HITS.items():
            q = SP[n]
            if q['mp'] > mp or any(a < b for a, b in zip(L, q['need'])): continue
            lv = L[EL.index(q['el'])]; tot = 0; h = min(h, len(mon)) if n == 'magnet rock' else h; per = h / len(mon)
            for hp, df, el in mon: one = max(1, (lv * q['power'] / 10 + lv * 2 + 1.5) * (1.25 if OPP[el] == q['el'] else .5 if el == q['el'] else 1) - df); tot += min(hp, one * per)
            opts.append((tot / sum(m[0] for m in mon) - (0.02 if boss else 0.06) * q['mp'], n))
        staff = min(1, max(1, sum(L) - min(m[1] for m in mon) + 1.5) / sum(m[0] for m in mon)); return (max(opts) if opts else (0, None)), staff
    def run(s):
        """Leave the battle at the nearest side of the screen. False if it is too far this turn."""
        d = 'left' if s.m[0xc45d] < 80 else 'right'; s.p.button_press(d)
        for _ in range(60):
            s.t(1)
            if s.m[0xc5ab] or s.m[0xd586] != 3: break
        s.p.button_release(d); s.t(6)
        if s.m[0xc5ab] == 1: s.fled += 1; s.push('a', 6, 30)
        return s.m[0xd586] != 3
    def fight(s):
        s.battles += 1; boss = s.m[0xd318]
        while s.turn():
            hp, top, mp, L = s.w(0xc106), s.w(0xc104), s.w(0xc102), s.levels(); heal = 'healing lv2' if L[2] >= 13 and L[3] >= 12 and mp >= 3 else 'healing lv1' if L[2] >= 4 and L[3] >= 3 and mp >= 2 else None
            if heal and hp < top * (0.55 if boss else 0.4): s.cast(heal); continue
            (gain, spell), staff = s.best(boss)
            if not boss and not heal and hp < top * 0.35 and s.run(): break
            if STYLE == 'magic' and spell and gain > staff * 0.8 and (boss or mp > s.w(0xc100) * 0.25 or hp < top * 0.6): s.cast(spell); continue
            # walk to the nearest enemy and use the staff; if it is too far, pressing A gives 1 MP back
            q = min(s.alive(), key=lambda a: abs(s.m[a + 3] - s.m[0xc45c]) + abs(s.m[a + 4] - s.m[0xc45d]))
            for _ in range(3):
                if s.m[0xc470] or s.m[0xc566]: break
                dy, dx = s.m[q + 3] - s.m[0xc45c], s.m[q + 4] - s.m[0xc45d]; d = ('down' if dy > 0 else 'up') if abs(dy) > abs(dx) else ('right' if dx > 0 else 'left'); s.p.button_press(d)
                for _ in range(min(60, abs(dx) + abs(dy))):
                    s.t(1)
                    if s.m[0xc470] or s.m[0xd586] != 3: break
                s.p.button_release(d); s.t(6)
            if s.m[0xc5ab] == 1 and not s.m[0xc470]: s.p.button('left' if s.m[0xc45d] > 80 else 'right', 20); s.t(26)      # at the edge A would mean running away
            if STYLE == 'staff' and spell and (gain > staff * (1.5 if boss else 2.5) if s.m[0xc470] else gain > 0.1 and (boss or mp > s.w(0xc100) * 0.2)): s.cast(spell); continue      # after the walk, so agility grows too
            s.push('a', 6, 20)
        n = 0
        while s.m[0xd586] == 3:
            if s.sub() == 6: s.choose()
            else: s.push('a', 4, 10)
            n += 1
            if n > 1500: raise Done('battle does not end')
        if s.m[0xd586] == 6 or s.w(0xc106) == 0: raise Dead()

    # ------------------------------------------------------------ walking
    def follow(s, path):
        """Walk along a path of places. Returns True when all of it was walked."""
        i = same = 0
        while i < len(path) - 1:
            s.wait()
            if s.pos() != path[i]: return False
            (m, x, y), (m2, x2, y2) = path[i], path[i + 1]
            if m2 != m or abs(x2 - x) + abs(y2 - y) != 1:
                ride = next((who for bm, _, who, to in BOATS if bm == m and to == (m2, x2, y2)), None)
                if ride:      # ask the boatman; the answer starts on yes
                    s.face(next_to(m, *person(m, ride))[x, y][0]); s.push('a', 4, 20); s.wait(); return s.pos() == path[-1]
                s.t(8); s.wait(); i += 1; continue
            d = next(k for k, v in STEP.items() if v == (x2 - x, y2 - y)); j = i + 1
            while j < len(path) - 1 and path[j + 1][0] == m and (path[j + 1][1] - path[j][1], path[j + 1][2] - path[j][2]) == STEP[d]: j += 1
            s.p.button_press(d); still = 0; best = 10 ** 9
            while True:
                here = s.w(0xc144), s.w(0xc146); gap = abs(path[j][1] * 8 - here[0]) + abs(path[j][2] * 8 - here[1])
                if gap <= 6 or not s.walking(): break
                still = still + 1 if gap >= best else 0; best = min(best, gap)      # against a wall the position flickers by a pixel
                if still > 30: break
                s.t(1)
            s.p.button_release(d)
            for _ in range(16):
                if not s.walking() or s.m[0xc45b] == 0 and (s.w(0xc144) & 7, s.w(0xc146) & 7) == (0, 0): break
                s.t(1)
            s.t(2)
            if still > 30: s.blocked.add((m,) + next((path[k][1], path[k][2]) for k in range(i, j + 1) if (path[k][1], path[k][2]) != s.pos()[1:] and k > i)); return False
            if not s.walking(): s.wait()
            here = s.pos(); k = next((k for k in range(i, min(len(path), j + 2)) if path[k] == here), None)
            if k is None: return False
            same = same + 1 if k == i else 0; i = k
            if same > 3: s.blocked.add(path[i + 1]); return False      # pushed back again and again
        return True
    def route(s, avoid=True):
        f = s.flags(); n = next((i for i in range(1, 0x1a) if i not in f), None); return Route(f, s.blocked, n if avoid else None)
    def face(s, d): s.push(d, 2, 10); s.wait()
    def go(s, goal, avoid=True, tries=60):
        for _ in range(tries):
            s.wait(); p, par, _ = s.route(avoid).search(s.pos(), goal)
            if p is None:
                if s.blocked: s.blocked.clear(); s.t(40); continue
                return False
            if s.follow(path_to(p, par)): return True
            if rnd.random() < .3: s.blocked.clear()
            if s.blocked and s.walking() and rnd.random() < .4:      # someone is in the way: step aside and let them move
                for _ in range(3): s.p.button(rnd.choice(list(STEP)), 10); s.t(24); s.wait()
            if s.tired(): return False
        return False
    def talk(s, m, who):
        spots = {(m,) + p: d for p, (d, n) in next_to(m, *person(m, who)).items()}
        if not s.go(lambda p: p in spots, avoid=True): return False
        s.face(spots[s.pos()]); s.push('a', 4, 20); return True
    def rest(s):
        """Go to the healer that is the shortest walk away."""
        s.resting = True; spots = {}
        for m, who in HEALERS:
            if dict(agnes=2, rysha=0xb).get(who, 0) not in s.flags(): continue      # these two inns open later
            for p, (d, n) in next_to(m, *person(m, who)).items(): spots[(m,) + p] = d
        if Route(s.flags()).search(s.pos(), lambda p: p in spots)[0] is None: s.norest = s.flags(); s.resting = False; return False      # no inn can be reached yet
        ok = s.go(lambda p: p in spots)
        if ok:
            s.face(spots[s.pos()])
            for _ in range(60):
                s.push('a', 4, 14)
                if s.w(0xc106) == s.w(0xc104) and s.w(0xc102) == s.w(0xc100): break
            s.wait(); s.t(20); s.wait(); s.save()
        s.resting = False; return ok
    resting = False; norest = None; lost = idle = 0; last = None
    def tired(s):
        L = s.levels()
        if s.resting or s.norest == s.flags(): return False
        if s.w(0xc106) < s.w(0xc104) * .5 and L[2] >= 4 and L[3] >= 3 and s.w(0xc102) >= 5: s.wait(); s.cast('healing lv2' if L[2] >= 13 and L[3] >= 12 else 'healing lv1'); s.t(120); s.wait()
        return s.w(0xc106) < s.w(0xc104) * .45 or s.w(0xc102) < s.w(0xc100) * .2
    def fetch(s, reach):
        """The nearest chest or spirit within the detour. False if there is none."""
        _, par, dist = reach; todo = []
        for kind, m, x, y, flag in THINGS:
            if s.m[flag] & 1 or s.skip.get((m, x, y), 0) > 2: continue
            spots = {(m,) + p: d for p, (d, n) in next_to(m, x, y).items()}; near = [(dist[p], p) for p in spots if p in dist]
            if near and min(near)[0] <= detour: todo.append((min(near), kind, (m, x, y), spots, flag))
        if not todo: return False
        (n, p), kind, key, spots, flag = min(todo); s.skip[key] = s.skip.get(key, 0) + 1
        if not s.go(lambda q: q in spots, tries=20):
            if s.tired(): s.skip[key] -= 1      # only interrupted
            return True
        d = spots[s.pos()]
        s.face(d)
        for _ in range(20):
            s.push('a', 4, 14)
            if s.m[flag] & 1: break
            if s.m[0xd58b] & 127 == 6: s.wait()
        s.wait()
        return True
    def trains(s, goal_level):
        """Walk up and down where enemies are until this level is reached."""
        while s.m[0xc141] < goal_level and min(s.levels()) < 50:
            if s.tired(): s.rest()
            if s.pos()[0] not in BATTLES and not s.go(lambda p: p[0] in BATTLES): return
            _, _, dist = s.route().search(s.pos(), limit=14, stay=True); near = [p for p, n in dist.items() if n > 5 and p[0] == s.pos()[0]]
            if not near: return
            t = rnd.choice(near); s.go(lambda p: p == t, tries=2)
    def play(s):
        seen = None
        while True:
            try:
                s.acts.append((s.pos(), s.w(0xc106), s.w(0xc102), s.m[0xc141], s.train, round(s.frames / 3583.6, 1))); now = (s.battles, s.flags())
                s.idle = s.idle + 1 if s.pos() == s.last else 0; s.last = s.pos()
                if now != seen: seen = now; s.mark = s.frames
                if s.frames - s.mark > 60000 or s.idle > 10:
                    s.idle = 0; print('no progress:', *s.acts, sep='\n   ', flush=True); s.mark = s.frames; s.skip = {k: 9 for k in s.skip}; s.blocked.clear(); s.rested = None; s.norest = s.flags()
                    _, _, dist = s.route().search(s.pos(), limit=200); t = rnd.choice(sorted(dist)); s.go(lambda p: p == t, tries=2); continue
                s.wait(); f = s.flags(); e = next(i for i in range(1, 0x1a) if i not in f)
                if s.train > s.m[0xc141]: s.trains(s.train); s.rest(); continue
                if s.tired() and e < 0x16 and s.rest(): continue
                if detour and s.fetch(s.route().search(s.pos(), limit=detour if detour < 9999 else 10 ** 9)): continue
                here = s.target(e); p, par, dist = s.route(False).search(s.pos(), here)
                if p is None and s.blocked: s.blocked.clear(); s.t(40); continue      # someone stood in the way
                if p is None and s.lost < 40: s.lost += 1; s.p.button(rnd.choice(list(STEP)), 10); s.t(24); continue      # standing where someone else usually stands
                if p is None: raise Done('no way to event %02x from %s' % (e, s.pos()))
                if e < 0x16 and dist[p] > 60 and (s.w(0xc106) < s.w(0xc104) * .8 or s.w(0xc102) < s.w(0xc100) * .7) and not getattr(s, 'rested', 0) == e: s.rested = e; s.rest(); continue
                before = s.stats()
                if not s.go(here, avoid=False, tries=12) and s.m[0xc155 + e] == 0: continue
                if e in TALK: m, who = TALK[e]; s.face({(m,) + q: d for q, (d, n) in next_to(m, *person(m, who)).items()}[s.pos()]); s.push('a', 4, 20)
                else: s.p.button(rnd.choice(list(STEP)), 10); s.t(14)
                s.wait(); now = s.flags()
                for i in sorted(now - f - s.logged): s.logged.add(i); s.log(event='%02x' % i, before={k: before[k] for k in ('level', 'maxhp', 'maxmp', 'agility', 'defence', 'elements')})
                if now != f: s.blocked.clear(); s.save(); s.keep('%02x' % max(now))
            except Dead:
                s.deaths += 1; lv = s.m[0xc141]; died = s.w(0xc142), s.m[0xd318]; s.back(); s.train = min(200, max(s.train, s.m[0xc141] + 1)); s.log(died_on_map=died[0], in_battle=died[1])
                if s.deaths > 150: raise Done('too many deaths')
    def target(s, e):
        if e in TALK: m, who = TALK[e]; spots = {(m,) + p for p in next_to(m, *person(m, who))}; return lambda p: p in spots
        marks = {m: v for (m, v), x in MARK.items() if x == e}
        def f(p):
            m, x, y = p
            if m not in marks: return False
            g, w, h = grid(m); return any(g[(y + j) * w + x + i] == marks[m] for j in (0, 1) for i in (0, 1) if x + i < w and y + j < h)
        return f


if __name__ == '__main__':
    s = Player()
    try: s.play()
    except Done as why: s.log(end=str(why)); print(why, s.stats())
    s.p.stop(save=False)
