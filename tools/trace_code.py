"""Follow the program through the ROM and list every routine: python tools/trace_code.py

Starts at the reset and interrupt vectors, the named routines and the jump tables, and follows every jump and call. For calls from bank 00 into 4000-7fff it
looks for the bank number that was written to 2000 just before. Writes data/routines.csv: every routine, its size, what it does, and what calls what.
"""
import collections, csv, re, sys

from rom import ROOT, find_rom

rom = find_rom().read_bytes(); BANK = 0x4000
LEN = [1] * 256
for o in (0x06, 0x0e, 0x16, 0x1e, 0x26, 0x2e, 0x36, 0x3e, 0xc6, 0xce, 0xd6, 0xde, 0xe6, 0xee, 0xf6, 0xfe, 0x18, 0x20, 0x28, 0x30, 0x38, 0xe0, 0xf0, 0xe8, 0xf8, 0xcb, 0x10): LEN[o] = 2
for o in (0x01, 0x11, 0x21, 0x31, 0x08, 0xc3, 0xc2, 0xca, 0xd2, 0xda, 0xcd, 0xc4, 0xcc, 0xd4, 0xdc, 0xea, 0xfa): LEN[o] = 3
BAD = {0xd3, 0xdb, 0xdd, 0xe3, 0xe4, 0xeb, 0xec, 0xed, 0xf4, 0xfc, 0xfd}
off = lambda b, a: a if a < BANK else b * BANK + a - BANK
where = lambda b, a: (0 if a < BANK else b, a)


def word(b, a): o = off(b, a); return rom[o] | rom[o + 1] << 8


def big(b, a): o = off(b, a); return rom[o] << 8 | rom[o + 1]


mark = bytearray(len(rom)); calls = collections.defaultdict(set); kind = {}; unresolved = collections.defaultdict(set); bad = []; todo = []; listed = set()      # listed: in a table or a record


def add(b, a, how, src=None, bank=None):
    k = where(b, a)
    if k == (0, 0x3bc1): return      # entry 7 of the state table: never used, and not the start of an instruction
    if how in ('table', 'stored', 'vector'): listed.add(k)
    if how in ('call', 'vector', 'table', 'named', 'farcall', 'stored'):
        if kind.get(k) not in ('vector', 'named'): kind[k] = how if k not in kind or how in ('vector', 'named') else kind[k]
        if src: calls[k].add(src)
    todo.append((k, src, bank))


def trace():
    seen = set()
    while todo:
        (b, a), src, known = todo.pop()      # known:      # bank last written to 2000 in this straight run of code
        acc = None
        while (b, a) not in seen:
            o = off(b, a)
            if o >= len(rom) or a >= 0x8000: break
            op = rom[o]
            if op in BAD: bad.append((b, a, op, src)); break
            seen.add((b, a)); n = LEN[op]; mark[o] = 1
            for i in range(1, n): mark[o + i] = mark[o + i] or 2
            t = word(b, a + 1) if n == 3 else None; here = (b, a)
            if op == 0x3e: acc = rom[o + 1]
            elif op == 0xea and t is not None and 0x2000 <= t < 0x4000: known = acc
            elif op == 0xfa: acc = None
            elif op in (0xaf,): acc = 0
            elif op in (0x78, 0x79, 0x7a, 0x7b, 0x7c, 0x7d, 0x7e, 0xf0, 0x2a, 0x0a, 0x1a, 0xf1): acc = None
            if op in (0xcd, 0xc4, 0xcc, 0xd4, 0xdc, 0xc3, 0xc2, 0xca, 0xd2, 0xda):
                call = op in (0xcd, 0xc4, 0xcc, 0xd4, 0xdc); tb = b
                if b == 0 and t >= BANK and t < 0x8000:
                    if known: tb = known
                    else: unresolved[t].add(here); tb = None
                if t < 0x8000 and tb is not None: add(tb, t, ('farcall' if b == 0 and t >= BANK else 'call') if call else 'jump' if not (b == 0 and t >= BANK) else 'farcall', here, known if not call and t < BANK else None)
                if op == 0xc3: break
                if t == 0x3cca:      # calls the address in hl in the bank in b
                    r = rom[o - 12:o]; h = r.rfind(b'\x21'); q = r.rfind(b'\x06')
                    if h >= 0 and q >= 0: add(r[q + 1], r[h + 1] | r[h + 2] << 8, 'farcall', here)
                if call: acc = None
            elif op in (0x18, 0x20, 0x28, 0x30, 0x38):
                d = rom[o + 1]; add(b, a + 2 + (d - 256 if d > 127 else d), 'jump', here, known)
                if op == 0x18: break
            elif op in (0xc9, 0xd9, 0xe9): break
            elif op == 0xc7:      # rst 0: a jump table of little-endian addresses follows; it ends where its first target begins
                k = a + 1; end = 0x8000
                while k < end and k - a < 80:
                    v = word(b, k)
                    if not (0x150 <= v < 0x8000) or (b and v >= BANK and off(b, v) >= len(rom)): break
                    if (v >= BANK) == (b > 0) and v > a: end = min(end, v)
                    tables[here].append(v); k += 2
                    if not (b == 0 and v >= BANK): add(b, v, 'table', here)
                break
            a += n


tables = collections.defaultdict(list)
def stored():
    """Addresses that code writes to memory to jump to later: cc24 (drawing routine, bank in cc2f), c52b (screen line interrupt), cb0b (spell routine)."""
    out = set()
    for o in range(len(rom) - 12):
        if mark[o] != 1: continue
        b = o // BANK; at = o if b == 0 else o % BANK + BANK; d = rom[o:o + 14]
        for p in (0xcc24, 0xc52b):
            lo, hi = p & 255, p >> 8
            v = None
            if d[0] == 0x3e and d[2:5] == bytes((0xea, lo, hi)) and d[5] == 0x3e and d[7:10] == bytes((0xea, lo + 1, hi)): v = d[1] << 8 | d[6]      # ld a, high / ld [p], a / ld a, low / ld [p+1], a
            if d[0] == 0x21 and d[1:3] == bytes((lo, hi)) and d[3] == 0x3e and d[5] in (0x22, 0x36) and d[5] == 0x22 and d[6] in (0x36, 0x3e): v = d[4] << 8 | d[7]      # ld hl, p / ld a, high / ld [hl+], a / ld [hl], low
            if d[0] == 0x7c and d[1:4] == bytes((0xea, lo, hi)) and d[4] == 0x7d:      # ld a, h / ld [p], a / ld a, l: look back for the ld hl, value
                for k in range(1, 24):
                    if mark[o - k] == 1 and rom[o - k] == 0xcd: break      # hl comes out of a call
                    if mark[o - k] == 1 and rom[o - k] == 0x21:
                        v = rom[o - k + 1] | rom[o - k + 2] << 8
                        if 0x150 <= v < 0x8000: out.add((b if v >= BANK else 0, v, (b, at), p))
                v = None
            if d[0] == 0x21 and d[3] != 0xcd and 0x150 <= (d[1] | d[2] << 8) < 0x8000 and bytes((0x7c, 0xea, lo, hi)) in rom[o + 3:o + 16]: v = d[1] | d[2] << 8
            if v and 0x150 <= v < 0x8000: out.add((b if v >= BANK else 0, v, (b, at), p))
    return out


def records():
    """Spell records: 25 bytes that code copies to cb02 (00:0591 with b = 19 hex). Bytes 9-10 are the routine, byte 24 its bank."""
    out = set()
    for o in range(len(rom) - 12):
        if mark[o] == 1 and rom[o] == 0x21 and bytes((0x11, 0x02, 0xcb)) in rom[o + 3:o + 12]:
            b = o // BANK; v = rom[o + 1] | rom[o + 2] << 8
            if BANK <= v < 0x8000: out.add((b, v))
    return out


def everything():
    """All starting points, then everything they lead to. Returns names and data blocks from names.sym."""
    R = lambda n: list(csv.DictReader(open(ROOT / 'data' / (n + '.csv'), encoding='utf-8')))
    for v in (0x100, 0x40, 0x48, 0x50, 0x58, 0x60, 0x00): add(0, v, 'vector')
    names, data = {}, {}
    for l in (ROOT / 'labels' / 'names.sym').read_text(encoding='utf-8').splitlines():
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\S+)$', l)
        if not m or int(m[2], 16) >= 0x8000: continue
        k = (int(m[1], 16), int(m[2], 16)); (data if m[3].startswith('.') else names)[k] = m[3]
    for k, n in names.items():
        if k not in data and not re.search(r'(Table|Slot|Stats|Names|Frequencies|Sounds|Buttons|Items|Values|Amounts|Font.*)$', n) and not n.startswith('ItemEffect'): add(*k, 'named')
    recs = {(0x10, int(r['record'][3:], 16) + 6) for r in R('spells')} | {(0x10, int(r['address'][3:], 16) + 6) for r in R('boss_attacks')}
    for i in range(86): o = 8 * BANK + 0x1006 + 38 * i + 16; add(0xf, rom[o] << 8 | rom[o + 1], 'table')
    for i in range(17): add(0x23, big(0x23, BANK + 2 * i), 'table')      # moving map tiles
    for i in range(4): add(0x11, word(0x11, 0x53ab + 2 * i), 'table')      # drawing steps of Nepty's flood
    for i in range(7): add(0, big(0, 0x37d + 2 * i), 'table')            # screen line routines for battle effects
    while True:
        for b, a in recs:
            o = off(b, a); add(rom[o + 24], rom[o + 9] << 8 | rom[o + 10], 'table', (b, a))
        trace(); before = len(kind), len(recs)
        for b, v, src, p in stored(): add(b, v, 'stored', src); kind.setdefault(where(b, v), 'stored'); calls[where(b, v)].add(src)
        recs |= records(); trace()
        if (len(kind), len(recs)) == before and not todo: return names, data, recs


def body(k):
    """The instructions (address, opcode, operand) that belong to a routine, and the routines it calls or runs on into."""
    seen, todo, out, calls_to = set(), [k], [], {}
    while todo:
        b, a = todo.pop()
        while (b, a) not in seen and (a < BANK or b):
            if (b, a) != k and (b, a) in kind: calls_to[b, a] = 1; break
            o = off(b, a)
            if mark[o] != 1: break
            seen.add((b, a)); op = rom[o]; n = LEN[op]; v = word(b, a + 1) if n == 3 else rom[o + 1] if n == 2 else None; out.append((a, op, v))
            if op in (0xcd, 0xc4, 0xcc, 0xd4, 0xdc):
                for c in ([where(b, v)] if b or v < BANK else [x for x in kind if x[1] == v and (b, a) in calls[x]]): calls_to[c] = 1
            elif op in (0xc3, 0xc2, 0xca, 0xd2, 0xda):
                if v < BANK or b: todo.append(where(b, v))
                if op == 0xc3: break
            elif op in (0x18, 0x20, 0x28, 0x30, 0x38):
                todo.append((b, a + 2 + (v - 256 if v > 127 else v)))
                if op == 0x18: break
            elif op in (0xc9, 0xd9, 0xe9, 0xc7): break
            a += n
    for c, src in calls.items():      # jump tables and stored addresses
        if any(sb == k[0] and any(sa == x[0] for x in out) for sb, sa in src): calls_to[c] = 1
    calls_to.pop(k, None); return sorted(out), list(calls_to)


def notes():
    """The comment above each name in names.sym."""
    out, note = {}, []
    for l in (ROOT / 'labels' / 'names.sym').read_text(encoding='utf-8').splitlines():
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\w+)$', l)
        if l.startswith('; ----') or not l: note = []
        elif l.startswith(';'): note.append(l[1:].strip())
        elif m: out[int(m[1], 16), int(m[2], 16)] = ' '.join(note); note = []
    return out


if __name__ == '__main__':
    names, data, recs = everything(); say = lambda k: '%02x:%04x' % k; what = notes(); B = {k: body(k) for k in kind}; callers = collections.defaultdict(list)
    for k, (_, c) in B.items():
        for x in c: callers[x].append(k)
    with open(ROOT / 'data/routines.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['address', 'name', 'bytes', 'reached_by', 'called_by', 'calls', 'what'])
        for k in sorted(kind): w.writerow([say(k), names.get(k, ''), sum(LEN[op] for _, op, _ in B[k][0]), 'table' if k in listed else 'call' if callers[k] else 'nothing', ' '.join(names.get(x) or say(x) for x in sorted(callers[k])), ' '.join(names.get(x) or say(x) for x in B[k][1]), what.get(k, '')])
    print('%d bytes of code, %d routines, %d spell records; without a name: %s' % (sum(1 for x in mark if x), len(kind), len(recs), [say(k) for k in sorted(kind) if k not in names])); print('problems:', ['%s from %s' % (say((b, a)), s and say(s)) for b, a, op, s in bad]); print('far calls without a bank:', {'%04x' % t: [say(s) for s in v] for t, v in sorted(unresolved.items())})
