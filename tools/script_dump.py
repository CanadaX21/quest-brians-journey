"""Dump the dialogue script of Quest: Brian's Journey (GBC). Writes data/dialogue.txt (not in the repository): python tools/script_dump.py"""
import sys, collections
from rom import ROOT, find_rom
d = find_rom().read_bytes(); B = 0x4000
PUNCT = {0x97:' ',0xd3:'.',0xd4:',',0x90:'?',0x8f:'!',0x9a:"'",0x95:'[',0x96:']',0xd9:':',0x91:'-',0xd6:'<',0xd7:'>',
         # arrows on signposts; all symbols checked against the font at 22:6ec0
         0xdb:'\u2193',0xdc:'\u2191',0xdd:'\u2192',0xde:'\u2190',0xda:';'}
# opcode: (name, number of byte params, number of big-endian address params) - from the handlers at 00:25d9-00:2918
OPS = {0xf2:('MAP_MUSIC',0,0),0xf3:('HEAL',0,0),0xf4:('EVENT',1,0),0xf5:('GIVE_ITEM',1,0),0xf6:('IF_ITEM',1,2),0xf7:('IF_FLAG',1,2),
       0xf8:('WAIT',1,0),0xf9:('STOP',0,0),0xfa:('FADE_IN',0,0),0xfb:('FADE_OUT',0,0),0xfc:('CHOICE',0,2)}
unknown = collections.Counter(); opcount = collections.Counter(); out = []; bad_end = []; targets = []; resumes = []; tables = 0
for b in (0x14,0x15,0x16,0x17,0x18):
    k = d[b*B:(b+1)*B]; end = B
    while end and k[end-1] in (0, 0xff): end -= 1
    end = end if b != 0x18 else max(j + 3 for j in range(0x1000) if k[j] == 0xff and 0x40 <= k[j+1] < 0x80 and 0 < 0x4000 + j - (k[j+1] << 8 | k[j+2]) < 0x400); i = 0; start = 0; line = ''; msgs = 0; addrs = set()
    out.append('\n======== BANK %02X ========' % b); out.append('\n[%02x:%04x]' % (b, 0x4000)); addrs.add(0x4000)
    while i < end:
        if b == 0x14 and k[i:i+6] == bytes.fromhex('4564458345b3'):  # signpost pointer table
            w = []
            while 0x45 <= k[i] <= 0x46: w.append('%04x' % (k[i] << 8 | k[i+1])); i += 2
            out.append('  {POINTER_TABLE %s}' % ' '.join(w)); tables += 1; continue
        x = k[i]; addrs.add(0x4000 + i)
        if 0x69 <= x <= 0x82: line += chr(x - 8); i += 1
        elif 0x83 <= x <= 0x8c: line += chr(x - 0x83 + 48); i += 1
        elif x in PUNCT: line += PUNCT[x]; i += 1
        elif x == 0xfd: out.append('  ' + line); line = ''; i += 1
        elif x == 0xfe: out.append('  ' + line + '  [button]'); line = ''; i += 1
        elif x == 0xff and i + 2 < B and 0x40 <= k[i+1] < 0x80:
            opcount['END'] += 1; back = k[i+1] << 8 | k[i+2]; out.append('  ' + line + '  [end -> %04x]' % back); line = ''
            if back > 0x4000 + i: bad_end.append('%02x:%04x->%04x' % (b, 0x4000+i, back))
            i += 3; msgs += 1
            if i < end: out.append('\n[%02x:%04x]' % (b, 0x4000 + i))
        elif x in OPS:
            n, p, a = OPS[x]; opcount[n] += 1; args = ['%02x' % v for v in k[i+1:i+1+p]]
            for j in range(a):
                t = k[i+1+p+2*j] << 8 | k[i+2+p+2*j]; args.append('%04x' % t); targets.append((b, 0x4000 + i, n, t))
            at = i; i += 1 + p + 2 * a
            # STOP/EVENT may carry a 2-byte address like END does; that closes the message
            closed = False
            if n in ('STOP','EVENT') and i + 1 < B:
                t = k[i] << 8 | k[i+1]
                if (t in addrs and 0 <= 0x4000 + at - t < 0x600) or t == 0x4000 + i + 2: args.append('-> %04x' % t); i += 2; closed = True; msgs += 1; resumes.append('%02x:%04x %s' % (b, 0x4000 + at, n))
            line += '{%s}' % ' '.join([n] + args)
            if closed:
                out.append('  ' + line); line = ''
                if i < end: out.append('\n[%02x:%04x]' % (b, 0x4000 + i))
        else: unknown['%02x:%02x' % (b, x)] += 1; line += '<%02x>' % x; i += 1
    if line: out.append('  ' + line)
    print('bank %02x: parsed %04x-%04x, %d messages' % (b, 0x4000, 0x4000 + end, msgs))
    for q in targets:
        if q[0] == b and q[3] not in addrs: unknown['%02x branch to %04x lands mid-opcode' % (b, q[3])] += 1
print('opcodes', dict(opcount)); print('branches', len(targets)); print('unknown bytes / bad branches', sum(unknown.values()), unknown.most_common()); print('resume addresses', len(resumes), resumes, 'tables', tables); print('END pointing forward', bad_end)
open(ROOT / 'data' / 'dialogue.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
k = d[5*B:6*B]; W = lambda a: k[a-0x4000] << 8 | k[a-0x4000+1]
print('\nper-map message lists (05:7922):', ['%02x:%04x' % (m, W(0x7922 + 2*m)) for m in range(30)])
