"""Give every page of the documentation the same layout, and check its wording: python tools/docs_format.py [--check]

Writes into each page of docs/: the line under the title that says where the page belongs, the list "On this page" from its headings, lines of at most 120
characters, and plain table separators. --check changes nothing. It reports what would change, broken links, tables without a header row, first person and
contractions.
"""
import pathlib, re, sys, textwrap

from rom import ROOT

WIDTH = 120
GROUPS = [
    ('For players', 'OVERVIEW JOURNEY PEOPLE RULES SECRETS PLAYTHROUGH'),
    ('Project overview', 'ARCHITECTURE BUILDING REPOSITORY'),
    ('World and combat data', 'WORLD MONSTERS SPELLS ITEMS'),
    ('Gameplay', 'BATTLE MAPS CHARACTERS EVENTS'),
    ('Presentation', 'TEXT AUDIO'),
    ('Storage and memory', 'SAVE MEMORY ROM_MAP FUNCTIONS'),
    ('The original game', 'BUGS LEFTOVERS research/QUEST64 research/BACKGROUND'),
    ('Verification', 'METHODOLOGY OPEN_WORK research/CLAIMS research/STRATEGY')]
GROUP = {'docs/%s.md' % p: g for g, pages in GROUPS for p in pages.split()}
OTHER = ['README.md', 'CREDITS.md', 'CHANGELOG.md', 'docs/README.md', 'tests/README.md', 'rom/README.md']      # wrapped and checked, without the two lines
anchor = lambda h: re.sub(r'[^\w\- ]', '', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h).replace('`', '').replace('*', '').lower()).strip().replace(' ', '-')
BLOCK = re.compile(r'(\s*)([-*+] |\d+\. |> ?)?(.*)')
SEPARATOR = re.compile(r'\|( *:?-+:? *\|)+')      # the line under a table's header. An empty header, | | |, is not one
STARTS = re.compile(r'([-+*>|]|#{1,6}|\d+[.)])(\s|$)|\|')      # what would begin a list, a quote, a heading or a table at the start of a line


def wrap(text, first, rest):
    """Wrap one paragraph. No line may begin with something that Markdown would take for a list or a heading."""
    words, lines, cur = [w.replace('\0', ' ') for w in re.sub(r'`[^`]*`', lambda m: re.sub(r'\s+', '\0', m[0]), text).split()], [], first      # code in `marks` stays whole
    for i, w in enumerate(words):
        if len(cur) + len(w) + (cur not in (first, rest)) > WIDTH and cur not in (first, rest):
            down = ''
            while STARTS.match((down or w) + ' ') and ' ' in cur[len(rest):].strip(): cur, _, word = cur.rpartition(' '); down = word + (' ' + down if down else '')      # take the word before along
            lines.append(cur); cur = rest + down
        cur += ('' if cur in (first, rest) else ' ') + w
    return lines + [cur]


def layout(text):
    """Wrap paragraphs and list items; leave tables, code, headings, HTML comments and anchors alone."""
    out, para, lead, hang, code = [], [], '', '', False

    def flush():
        if para: out.extend(wrap(' '.join(para), lead, hang)); para.clear()
    for line in text.split('\n'):
        if line.lstrip().startswith('```'): flush(); code = not code; out.append(line); continue
        if code: out.append(line); continue
        s = line.strip()
        if SEPARATOR.fullmatch(s): flush(); out.append(line[:len(line) - len(line.lstrip())] + '|' + '---|' * (s.count('|') - 1)); continue
        if not s or s.startswith(('|', '#', '<!--')) or re.fullmatch(r'(<a id=[^>]*></a>)+', s): flush(); out.append(line.rstrip()); continue
        ind, mark, body = BLOCK.match(line).groups()
        if mark: flush(); lead = ind + mark if mark.strip() != '>' else ind + '> '; hang = ind + ('> ' if mark.strip() == '>' else ' ' * len(mark)); para.append(body.strip()); continue
        if para: para.append(s)
        else: lead = hang = ind; para.append(s)
    flush(); return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n') + '\n'


def page(name, text):
    if name in GROUP:
        up = '../' if name.startswith('docs/research/') else ''; title, _, body = text.partition('\n')
        body = re.sub(r'^\[Documentation\]\([^)]*\) · [^\n]*\n', '', body.lstrip('\n')); body = re.sub(r'\*\*On this page:\*\*.*?\n\n', '', body, count=1, flags=re.S)
        heads = re.findall(r'^## (.+)$', re.sub(r'```.*?```', '', body, flags=re.S), re.M); i = re.search(r'^## ', body, re.M)
        if len(heads) > 2: body = body[:i.start()].rstrip('\n') + '\n\n**On this page:** ' + ' · '.join('[%s](#%s)' % (re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h), anchor(h)) for h in heads) + '\n\n' + body[i.start():]
        text = '%s\n\n[Documentation](%sREADME.md) · %s\n\n%s' % (title, up, GROUP[name], body.lstrip('\n'))
    return layout(text)


def check(name, text):
    """Broken links, tables without a header row, first person and contractions, outside code and quotations."""
    out, p = [], ROOT / name
    for m in re.finditer(r'\]\((?!https?:)([^)\s]+)\)', text):
        f, _, a = m[1].partition('#'); q = (p.parent / f).resolve() if f else p.resolve()
        if not q.exists(): out.append('no file: ' + m[1])
        elif a and q.suffix == '.md':
            t = q.read_text(encoding='utf-8')
            if a not in {anchor(h) for h in re.findall(r'^#+ (.+)$', t, re.M)} and 'id="%s"' % a not in t: out.append('no heading: ' + m[1])
    rows = [''] + re.sub(r'```.*?```', '', text, flags=re.S).split('\n')
    out += ['table without a header row, before: ' + (rows + [''])[i + 2][:60] for i in range(len(rows) - 1) if SEPARATOR.fullmatch(rows[i + 1].strip()) and (not rows[i].strip().startswith('|') or SEPARATOR.fullmatch(rows[i].strip()))]
    plain = re.sub(r'```.*?```|`[^`]*`|"[^"\n]*"|“[^”]*”', '', text, flags=re.S)
    for n, line in enumerate(plain.split('\n'), 1):
        for m in re.finditer(r"\b(we|our|ours|us|we've|I|my)\b|\b\w+n't\b|\b(it|that|there|here|what|he|she|who|let|you|they|we)'(s|re|ll|ve|d)\b", line, re.I):
            if m[0] not in ('US', 'i') and 'I want to' not in line: out.append('wording: %s  (%s)' % (m[0], line.strip()[:70]))
    return out + ['long line: ' + l[:70] for l in text.split('\n') if len(l) > WIDTH and not l.lstrip().startswith(('|', '<')) and ' ' in l.strip()[:WIDTH] and 'http' not in l]


def run(write=True):
    bad = 0
    for name in [*GROUP, *OTHER]:
        p = ROOT / name; old = p.read_text(encoding='utf-8'); new = page(name, old)
        if write and new != old: p.write_text(new, encoding='utf-8', newline='\n')
        for x in (['layout: run tools/docs_format.py'] if not write and new != old else []) + check(name, new): print('%s: %s' % (name, x)); bad += 1
    missing = {str(p.relative_to(ROOT)).replace('\\', '/') for p in (ROOT / 'docs').rglob('*.md')} - set(GROUP) - set(OTHER)
    if missing: print('no group for', sorted(missing)); bad += 1
    print('%d pages, %s' % (len(GROUP) + len(OTHER), '%d to look at' % bad if bad else 'all in order')); return bad


if __name__ == '__main__': sys.exit(bool(run('--check' not in sys.argv)))
