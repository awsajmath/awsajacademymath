#!/usr/bin/env python3
"""Site scans for the streams build (HANDOFF_STREAMS section 10). Exit 1 if any check fails.

    python3 lessons/_kit/streams_scan.py

1. No input field that accepts a name (student or other), on the site. The two teacher-only feedback fields
   ("Teacher name (optional)", shown only when no teacher is signed in) are listed as allowed, not as failures.
2. No string matching SAMPLE-\\d{4} outside test fixtures (the built site: index.html, lessons/ outside lessons/_kit,
   tracker/ outside its tests).
3. No fetch, sendBeacon, XHR or browser storage call that sends or keeps test answers: test pages (lessons/tests/) make
   none at all, and no network or storage call anywhere names answers, scores or responses.
4. No em dashes and no banned words (pig, hog, ham, pork, lard, sow, piglet, bacon; whole words) in the new teacher-facing
   pages: PD guides, Group views, the Intervention pathway pages and data, and the streams parts of index.html.
"""
import glob, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BANNED = re.compile(r'\b(pig|pigs|hog|hogs|ham|pork|lard|sow|sows|piglet|piglets|bacon)\b', re.I)
ALLOWED_NAME_INPUTS = {'fbName', 'sfbName'}   # teacher's own name on a feedback note, only when not signed in


def rd(p):
    with open(p, encoding='utf-8', errors='replace') as f: return f.read()


def rel(p): return os.path.relpath(p, ROOT)


def site_files():
    out = [os.path.join(ROOT, 'index.html')]
    for p in glob.glob(os.path.join(ROOT, 'lessons', '**', '*'), recursive=True):
        r = rel(p)
        if os.path.isfile(p) and p.endswith(('.html', '.js', '.json')) and not r.startswith('lessons/_kit/') and '/vendor/' not in r:
            out.append(p)
    out += [p for p in glob.glob(os.path.join(ROOT, 'tracker', '*.js'))]
    return out


def app_part(s):
    """index.html without the gzipped data blob."""
    return re.sub(r'(<script id="__data"[^>]*>).*?(</script>)', r'\1\2', s, flags=re.S)


def check_inputs(files):
    bad, allowed = [], []
    pat = re.compile(r'<input\b[^>]*>|createElement\(\s*"input"\s*,\s*\{[^}]*\}', re.I)
    for p in files:
        s = rd(p)
        if p.endswith('index.html'): s = app_part(s)
        for m in pat.finditer(s):
            if re.search(r'(?i)type\s*[=:]\s*["\']?(radio|checkbox|range|color|file|button|submit|number)\b', m.group(0)): continue
            ctx = re.sub(r'\bname\s*=\s*"[^"]*"', '', s[max(0, m.start() - 80):m.end()])   # the HTML name= attribute is not a name field
            if re.search(r'(?i)name|student|pupil', ctx):
                idm = re.search(r'id[=:]\s*["\']?([\w-]+)', m.group(0))
                hit = f'{rel(p)}: {m.group(0)[:90]}'
                (allowed if idm and idm.group(1) in ALLOWED_NAME_INPUTS else bad).append(hit)
    return bad, allowed


def check_sample(files):
    bad = []
    for p in files:
        r = rel(p)
        if re.search(r'(^|/)(test|tests|fixtures?)/', r) and not r.startswith('lessons/tests/'): continue
        s = rd(p)
        for m in re.finditer(r'SAMPLE-\d{4}', s):
            bad.append(f'{r}: ...{s[max(0, m.start() - 40):m.end() + 20]}...')
    return bad


def check_sending(files):
    bad = []
    net = re.compile(r'\bfetch\s*\(|sendBeacon|XMLHttpRequest|localStorage\.setItem|sessionStorage\.setItem|indexedDB|\.setItem\(')
    for p in files:
        r = rel(p)
        s = rd(p)
        if p.endswith('index.html'): s = app_part(s)
        is_test = r.startswith('lessons/tests/')
        for m in net.finditer(s):
            if is_test:
                bad.append(f'{r}: a test page makes a network or storage call ({m.group(0)})'); continue
            ctx = s[m.start():m.start() + 220]
            if re.search(r'(?i)\b(answers|studentAnswers?|scores?|responses|testResults?|results)\b\s*[:,)\]]', ctx):
                bad.append(f'{r}: {ctx[:120]}')
    return bad


def teacher_pages():
    out = glob.glob(os.path.join(ROOT, 'lessons', 'pd', '*.html')) + glob.glob(os.path.join(ROOT, 'lessons', '*', 'group.html'))
    out += glob.glob(os.path.join(ROOT, 'lessons', 'intervention', '**', '*.html'), recursive=True)
    out += [os.path.join(ROOT, 'lessons', 'intervention', f) for f in ('pathways.json', 'intervention_units.json', 'pathway.js')]
    return [p for p in out if os.path.exists(p)]


def visible(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    return re.sub(r'<[^>]+>', ' ', s)


def check_words():
    bad = []
    for p in teacher_pages():
        s = rd(p)
        t = visible(s) if p.endswith('.html') else s
        if '—' in t: bad.append(f'{rel(p)}: em dash')
        m = BANNED.search(t)
        if m: bad.append(f'{rel(p)}: banned word "{m.group(0)}"')
    # the streams parts of index.html: the unit panel, the group planner, the pathway views
    s = rd(os.path.join(ROOT, 'index.html'))
    a, b = s.index('/*MENUS_A'), s.index('/*END_MENUS_A*/')
    block = s[a:b]
    for m in re.finditer(r'"((?:[^"\\]|\\.){3,})"', block):
        v = m.group(1)
        if '—' in v: bad.append(f'index.html menus: em dash in "{v[:60]}"')
        w = BANNED.search(v)
        if w: bad.append(f'index.html menus: banned word "{w.group(0)}"')
    return bad


def main():
    files = site_files()
    res = {}
    res['name inputs'], allowed = check_inputs(files)
    res['SAMPLE ids outside fixtures'] = check_sample(files)
    res['test answers sent or stored'] = check_sending(files)
    res['em dashes / banned words in teacher pages'] = check_words()
    fail = False
    for k, v in res.items():
        print(f'{"FAIL" if v else "PASS"}  {k}' + (f': {len(v)}' if v else ''))
        for x in v[:12]: print('      ', x)
        fail |= bool(v)
    for x in allowed: print(f'ALLOWED  teacher feedback name field: {x}')
    print(f'{len(files)} site files, {len(teacher_pages())} teacher pages scanned')
    sys.exit(1 if fail else 0)


if __name__ == '__main__':
    main()
