"""Find the way through the game's maps: which tiles Brian can walk on, where exits lead, and what the story has opened."""
import collections
from walk import MAPS, R, grid

X = {(int(e['map']), int(e['exit'])): (int(e['to_map']), int(e['to_x']), int(e['to_y'])) for e in R('map_exits')}; PEOPLE = collections.defaultdict(dict); RED = [(int(r['going_to']), int(r['loads_instead']), int(r['until_flag'], 16)) for r in R('map_redirects')]
for c in R('map_characters'): PEOPLE[int(c['map'])][int(c['slot'])] = c
MARK = {(int(e['map']), 0x40 + int(e['trigger'])): int(e['event'], 16) for e in R('map_events')}
STEP = dict(down=(0, 1), up=(0, -1), right=(1, 0), left=(-1, 0))


def load(i, flags): return next((b for a, b, f in RED if a == i and f not in flags), i)


def person(m, name): sl = next(k for k, c in PEOPLE[m].items() if c['name'] == name); g, w, h = grid(m); p = g.index(0x10 + sl); return p % w, p // w


BOATS = [(60, 5, 'morague', (62, 121, 51)), (64, 0xd, 'morague', (159, 13, 10)), (160, 0xd, 'morague', (59, 33, 182))]      # map, flag needed, who, where you land


def next_to(m, cx, cy):
    """Places from which A reaches this tile: (x, y) -> (direction, distance). The game looks at the one tile two steps ahead of Brian's top left
    corner, or four steps ahead when that tile is a counter (81)."""
    g, w, h = grid(m); out = {}; at = lambda x, y: g[y * w + x] if 0 <= x < w and 0 <= y < h else 0x80
    for d, (dx, dy) in STEP.items():
        for n in (2, 4):
            x, y = cx - dx * n, cy - dy * n
            if all(at(x + i, y + j) < 0x10 for i in (0, 1) for j in (0, 1)) and (n == 2 or at(x + 2 * dx, y + 2 * dy) == 0x81): out[x, y] = (d, n)
    return out


class Route:
    def __init__(s, flags, blocked=(), avoid_event=None):
        s.flags, s.blocked, s.avoid = flags, set(blocked), avoid_event

    def solid(s, m, x, y, g, w, h):
        if not (0 <= x < w and 0 <= y < h): return True
        v = g[y * w + x]
        if v < 0x10 or 0x20 <= v < 0x40 or 0x60 <= v < 0x80: return False
        if 0x40 <= v < 0x47: return s.avoid is not None and MARK.get((m, v)) == s.avoid
        if 0x10 <= v < 0x1a and v - 0x10 in PEOPLE[m]: f = PEOPLE[m][v - 0x10]['hidden_after_flag']; return not (f and int(f, 16) in s.flags)
        return v != 0

    def search(s, start, goal=None, limit=10 ** 9, stay=False):
        """Breadth first from (map, x, y). Returns (goal place or None, parents, distances). An exit counts as one step."""
        par = {start: None}; dist = {start: 0}; q = collections.deque([start])
        while q:
            p = q.popleft(); m, x, y = p; n = dist[p]
            if goal and goal(p): return p, par, dist
            if n >= limit: continue
            g, w, h = grid(m); nxt = []
            if n:
                for bx, by in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)):
                    if bx < w and by < h:
                        v = g[by * w + bx]
                        if 0x40 <= v < 0x47 and (bx, by) == (x, y): break      # a marker in the first tile hides exits (bug 3)
                        if 0x20 <= v < 0x40 and (m, v - 0x20) in X: t = X[m, v - 0x20]; nxt = [(load(t[0], s.flags), t[1], t[2])]; break
            if nxt and stay: continue
            if not nxt:
                for dx, dy in STEP.values():
                    a, b = x + dx, y + dy
                    if (m, a, b) not in s.blocked and not any(s.solid(m, a + i, b + j, g, w, h) for i in (0, 1) for j in (0, 1)): nxt.append((m, a, b))
                for bm, need, who, to in BOATS:
                    if bm == m and need in s.flags and (x, y) in s.boat(bm, who): nxt.append(to)
            for t in nxt:
                if t not in par: par[t] = p; dist[t] = n + 1; q.append(t)
        return None, par, dist
    _boat = {}

    def boat(s, m, who):
        if m not in s._boat: s._boat[m] = next_to(m, *person(m, who))
        return s._boat[m]


def path_to(p, par):
    out = []
    while p is not None: out.append(p); p = par[p]
    return out[::-1]
