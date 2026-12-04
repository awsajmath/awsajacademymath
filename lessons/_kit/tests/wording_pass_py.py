"""The wording pass (wording_pass.py) on the lesson and assessment GENERATORS, so a re-render keeps it (Tim, 4 Dec).
Same rules: "assessment" not "test" (the noun; the verb "test" = try or check stays, Tim 4 Dec), "instructional
assistant" not "TA", US spelling, no em dashes. Only string literals that people can see change: a string with a
space in it (prose), not a docstring, not a key ("G1|..."), not a regex or a file name. Comments and code are untouched.

    python3 lessons/_kit/tests/wording_pass_py.py [--apply] [--list RULE] [files...]
    (no files: every generator .py under lessons/_kit except handoff/ and tests/ scripts, plus lessons/_kit/tests/defs)"""
import ast, collections, io, os, re, subprocess, sys, tokenize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wording_pass as W  # noqa: E402

W.TITLES = None            # titles are US now (us_titles.py): nothing is held back
CODE_LIKE = re.compile(r'^\s*(?:\(\?|\^|\\b|[\w.-]+\.(?:py|json|html|pdf|png|svg|js|css|txt|md)$)|[\[\]{}()*+?]\S*\\[dswb]')


def generators():
    ls = subprocess.run(['git', 'ls-files', 'lessons/_kit'], capture_output=True, text=True, cwd=W.ROOT).stdout.split('\n')
    keep = []
    for p in ls:
        if not p.endswith('.py') or p.startswith('lessons/_kit/handoff/'): continue
        if p.startswith('lessons/_kit/tests/') and not p.startswith('lessons/_kit/tests/defs/'): continue
        name = p.split('/')[-1]
        if p.count('/') == 2 and (name.startswith(('patch_', 'publish', 'check_', 'rename_', 'fetch_', 'make_', 'pacing_', 'coverage_',
                                                   'streams_', 'best_tools_')) or name in ('us_titles.py', 'unclip.py')):
            continue                                                  # site patch and report tools, not generators
        if p.startswith('lessons/_kit/strands/') and name != 'strandlib.py': continue
        keep.append(p)
    return keep


def docstring_lines(src):
    """(start line, end line) of every bare string statement (docstrings and string 'comments')."""
    out = set()
    try: tree = ast.parse(src)
    except SyntaxError: return None
    for n in ast.walk(tree):
        if isinstance(n, ast.Expr) and isinstance(getattr(n, 'value', None), ast.Constant) and isinstance(n.value.value, str):
            out.add((n.lineno, n.col_offset))
    return out


# "test" meaning a check (sides equal? angles equal?, the fold test, a divisibility test): Tim, 4 Dec: keep it
KEEP_TEST = re.compile(r'(?i)\b(?:both|each|that|a|the) tests?\b(?= (?:must|pass|yes|tells|is secure|:))|\b(?:pass|fails?) (?:both|a|the) tests?\b'
                       r'|\bfold test\b|\bBOTH tests\b|\bfor each test\b|\bdo that test\b|\btests? pass\b|\bThe test tells\b')


def fix_literal(body, count, where, only):
    if ' ' not in body.strip() or '|' in body or CODE_LIKE.search(body): return body
    t = body.replace('\\u2014', '—')
    kept = []
    def hold(m): kept.append(m.group(0)); return f'\x01{len(kept) - 1}\x01'
    t = KEEP_TEST.sub(hold, t)
    new = W._rules(t, count, where, only)
    new = re.sub('\x01(\\d+)\x01', lambda m: kept[int(m.group(1))], new)
    if new == body.replace('\\u2014', '—'): return body
    return new


def one(path, count, where, only):
    src = open(os.path.join(W.ROOT, path), encoding='utf-8', newline='').read()
    if not W.QUICK.search(src): return src, src
    docs = docstring_lines(src)
    if docs is None: return src, src
    W.CUR[0], W.CUR[1] = 'lessons/_kit/' + (path.split('/')[2] if path.count('/') > 2 else path.split('/')[-1]), path
    lines = src.splitlines(keepends=True)
    offs = [0]
    for ln in lines: offs.append(offs[-1] + len(ln))
    edits = []
    toks = tokenize.generate_tokens(io.StringIO(src).readline)
    for tk in toks:
        if tk.type == tokenize.STRING:
            if (tk.start[0], tk.start[1]) in docs: continue
            s = tk.string
            m = re.match(r'(?i)([rbuf]*)("""|\'\'\'|"|\')', s)
            pre, q = m.group(1), m.group(2)
            if 'b' in pre.lower(): continue
            body = s[len(pre) + len(q):len(s) - len(q)]
            if 'r' in pre.lower() and re.search(r'\\[dswbS(]', body): continue          # a regex
            nb = fix_literal(body, count, where, only)
            if nb != body: edits.append((offs[tk.start[0] - 1] + tk.start[1], offs[tk.end[0] - 1] + tk.end[1], pre + q + nb + q))
        elif tk.type == getattr(tokenize, 'FSTRING_MIDDLE', -1):
            body = tk.string
            nb = fix_literal(body, count, where, only)
            if nb != body:
                a = offs[tk.start[0] - 1] + tk.start[1]; b = offs[tk.end[0] - 1] + tk.end[1]
                if src[a:b] == body: edits.append((a, b, nb))
    new = src
    for a, b, rep in sorted(edits, reverse=True): new = new[:a] + rep + new[b:]
    if new != src:
        try: ast.parse(new)
        except SyntaxError as e: print('  SKIP (would not parse):', path, e); return src, src
    return src, new


def main(a):
    apply = '--apply' in a
    only = a[a.index('--list') + 1] if '--list' in a else None
    files = [x for x in a if x.endswith('.py')] or generators()
    count = collections.Counter(); where = collections.defaultdict(collections.Counter); changed = []
    for p in files:
        old, new = one(p, count, where, only)
        if new != old:
            changed.append(p)
            if apply: open(os.path.join(W.ROOT, p), 'w', encoding='utf-8', newline='').write(new)
    tot = collections.Counter()
    for k, v in count.items(): tot[k.split(':')[0]] += v
    print('totals:', dict(tot), '| files changed:', len(changed))
    for k, v in sorted(count.items(), key=lambda x: -x[1])[:40]: print(f'  {v:6d}  {k}   ', dict(where[k].most_common(4)))
    if apply: open(os.path.join(W.ROOT, '.wording_py_changed.txt'), 'w').write('\n'.join(changed))


if __name__ == '__main__':
    main(sys.argv[1:])
