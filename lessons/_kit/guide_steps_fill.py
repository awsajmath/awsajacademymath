"""L5 step 1: every problem on a slide gets a "How to do it" list the Steps engine can read, so it gets a problem
menu (data-q), a Steps button, and the Regenerate / Practice buttons where regen_matches.json has a match.

Why problems had no data-q: lessons/player/probsteps.js places a Steps button (and with it the problem's menu, the
data-q element) only when the problem has a regen match, a paper item, answer boxes the engine can read, or a "How to
do it" list in its guide note (LESSON.guideProblems[q].html). 1,236 problems on K-5 slides had none of these:
  - 337 had "How to do it" as one paragraph ("1. Ones first: 0 − 0 = 0 and 5 − 0 = 5. 2. Tens: ..."). The engine's
    paragraph reader stops when a step ends in a number ("= 5. 2. Tens"), so it read fewer than 2 steps and gave up.
    Here the paragraph becomes a real list (<ol>), split at 1., 2., 3. ... in order. The words stay the same.
  - the rest had no "How to do it" at all (Teaching point, Teacher words, Students say only). Their steps are in
    guide_steps_fill.json, written for each problem from its own numbers (or the note's own Students say lines),
    keyed by lesson slug and problem key, with the note's Introduce line as a check: if the lesson's problem order
    changes, the Introduce no longer matches and the steps are not put in (the script lists it).

Where the engine's own closing line (probsteps.js builds "So ..." from the question words) came out wrong or garbled
for one of these problems, the last step ends in a "So ..." sentence that states the answer; the engine then adds none.

Only the problems listed in guide_steps_fill.json, and only while they have no steps the engine reads, are changed;
every other note stays byte for byte. The guide panel's per-slide
notes (LESSON.guideSlides) get the same change where the same note text is found, so the guide shows the same list.
Idempotent: a note that already has a list is left alone.

    python3 guide_steps_fill.py            # every lesson folder
    python3 guide_steps_fill.py g1-add-and-subtract-10s ...
    python3 guide_steps_fill.py --check    # report only, write nothing

Run it LAST after any re-render, after the house-word passes (teacher_wording.py, student_fourth.py,
reprint_text.py, students_say.py apply, tier23.py apply), then land_papers.py --parts-only. It is not hooked into
render_site.py on purpose: students_say.py and tier23.py find each problem by a key made from its Introduce,
How to do it and Teaching point, so the steps must be added after those scripts have written their blocks."""
import os, re, sys, json, html as H

B = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(B, '..'))
DATA = os.path.join(B, 'guide_steps_fill.json')
PROB = re.compile(r'^(warm|pre|ido|wedo|youdo|exit|check)-\d+$')
MARK = 'Object.assign(window.LESSON, '
HOW = '<h4>How to do it</h4>'

_data = None
def data():
    global _data
    if _data is None:
        _data = json.load(open(DATA, encoding='utf-8')) if os.path.exists(DATA) else {}
    return _data


def clean(s):
    return H.unescape(re.sub(r'<[^>]+>', ' ', s or '')).replace('\xa0', ' ').strip()


def engine_reads(h):
    """True when lessons/player/probsteps.js guideSteps() finds steps in this note (same rules, same regexes)."""
    if re.search(r'<h4>How to do it</h4>\s*<ol>([\s\S]*?)</ol>', h):
        m = re.search(r'<h4>How to do it</h4>\s*<ol>([\s\S]*?)</ol>', h)
        return any(clean(x) for x in re.findall(r'<li>([\s\S]*?)</li>', m.group(1)))
    pm = re.search(r'<h4>How to do it</h4>\s*<p>([\s\S]*?)</p>', h) or re.search(r'<h4>Teaching point</h4>\s*<p>(1\.\s[\s\S]*?)</p>', h)
    if not pm: return False
    t = re.sub(r'\s+', ' ', clean(pm.group(1))); want = 1; n = 0
    for r in re.finditer(r'(?:^|\s)(\d{1,2})\.\s+(?=\S)', t):      # JS: the match eats the space before the next "2."
        if int(r.group(1)) == want: n += 1; want += 1
    return n >= 2


def split_numbered(p):
    """'1. a 2. b = 4. 3. c' -> ['a', 'b = 4.', 'c']: the step numbers in order. A number in the text is never taken as a
    step: "= 4. 4. Say" (an answer that is the next step's number) takes the second 4. One step: '1. Write 24%.'"""
    at, want = [], 1
    for r in re.finditer(r'(?:^|(?<=\s))(\d{1,2})\.\s+(?=\S)', p):
        if int(r.group(1)) != want: continue
        if p[r.end():].startswith(r.group(1) + '. '): continue      # "= 4. 4. Say": the step is the second 4.
        at.append((r.start(), r.end())); want += 1
    if not at or p[:at[0][0]].strip(): return None
    return [p[a[1]:(at[i + 1][0] if i + 1 < len(at) else len(p))].strip() for i, a in enumerate(at)]


def intro_of(h):
    m = re.search(r'<h4>Introduce</h4>\s*<p>([\s\S]*?)</p>', h)
    return re.sub(r'\s+', ' ', clean(m.group(1))) if m else ''


def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def ol(steps):
    return '<ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol>'


def new_note(h, own):
    """The note with readable steps, None (nothing to do), or 'stale'. own: this problem's guide_steps_fill.json entry:
    {"intro": the note's Introduce line, "list": true} (split the note's own paragraph; "so": an optional closing "So ..."
    sentence added to the last step) or {"intro", "steps": [...]}."""
    if not own or engine_reads(h): return None
    if own.get('intro') and norm(own['intro']) != norm(intro_of(h)): return 'stale'
    m = re.search(r'<h4>How to do it</h4>\s*<p>([\s\S]*?)</p>', h)
    if own.get('list'):
        st = split_numbered(m.group(1)) if m else None
        if st and own.get('so'): st[-1] = st[-1].rstrip() + ' ' + H.escape(own['so'], quote=False)   # a closing "So ..." line
        return (h[:m.start()] + HOW + ol(st) + h[m.end():], 'list') if st else 'stale'
    if not own.get('steps'): return None
    li = ol([H.escape(s, quote=False) for s in own['steps']])
    if HOW in h:                                   # a How to do it the engine cannot read and that does not split: replace it
        m2 = re.search(r'<h4>How to do it</h4>\s*(<p>[\s\S]*?</p>|<ol>[\s\S]*?</ol>)', h)
        return h[:m2.start()] + HOW + li + h[m2.end():], 'added'
    # after the Teaching point (else after Introduce, else first): where _gd puts "How to do it"
    for sec in ('Teaching point', 'Introduce'):
        m3 = re.search(r'<h4>' + sec + r'</h4>\s*(<p>[\s\S]*?</p>|<ol>[\s\S]*?</ol>)', h)
        if m3: return h[:m3.end()] + HOW + li + h[m3.end():], 'added'
    m4 = re.search(r'<h4>', h)
    at = m4.start() if m4 else len(h)
    return h[:at] + HOW + li + h[at:], 'added'


def fix_file(slug, write=True, log=None):
    ip = os.path.join(SITE, slug, 'index.html')
    if not os.path.exists(ip) or MARK not in open(ip, encoding='utf-8').read(): return {}
    t = open(ip, encoding='utf-8').read()
    i = t.index(MARK) + len(MARK); extra, j = json.JSONDecoder().raw_decode(t, i)
    k0 = t.index('window.LESSON = ') + len('window.LESSON = '); lesson, k1 = json.JSONDecoder().raw_decode(t, k0)
    # write back only if the JSON round-trips exactly (other scripts edit these files: never reformat them)
    if json.dumps(extra, ensure_ascii=False) != t[i:j] or json.dumps(lesson, ensure_ascii=False) != t[k0:k1]:
        if log is not None: log.append((slug, '-', 'json does not round-trip: skipped'))
        return {}
    GP, GS = extra.get('guideProblems') or {}, lesson.get('guideSlides') or []
    own = data().get(slug, {})
    done = {}
    for q in sorted(k for k in GP if PROB.match(k)):
        h = GP[q].get('html') or ''
        r = new_note(h, own.get(q))
        if r is None: continue
        if r == 'stale':
            if log is not None: log.append((slug, q, 'Introduce changed (or no list to split): steps not put in'))
            continue
        nh, how = r
        GP[q]['html'] = nh; done[q] = how
        # the guide panel's note for the same problem (the per-slide notes): the same change where the same text is there
        old_sec = re.search(r'<h4>How to do it</h4>\s*<p>[\s\S]*?</p>', h)
        new_sec = re.search(r'<h4>How to do it</h4>\s*<ol>[\s\S]*?</ol>', nh).group(0)
        for n, g in enumerate(GS):
            if not isinstance(g, str): continue
            if old_sec and g.count(old_sec.group(0)) == 1:
                GS[n] = g.replace(old_sec.group(0), new_sec)
            elif not old_sec:
                # insert after the same Teaching point paragraph, once, only inside a note with the same Introduce
                tp = re.search(r'<h4>Teaching point</h4>\s*<p>[\s\S]*?</p>', h) or re.search(r'<h4>Introduce</h4>\s*<p>[\s\S]*?</p>', h)
                ib = re.search(r'<h4>Introduce</h4>\s*<p>[\s\S]*?</p>', h)
                if tp and ib and g.count(tp.group(0)) == 1 and g.count(ib.group(0)) == 1 and HOW + '<ol>' not in g[g.index(ib.group(0)):g.index(tp.group(0)) + len(tp.group(0)) + 30]:
                    a = g.index(tp.group(0)) + len(tp.group(0))
                    if g.index(ib.group(0)) <= g.index(tp.group(0)): GS[n] = g[:a] + new_sec + g[a:]
    if done and write:
        t = t[:k0] + json.dumps(lesson, ensure_ascii=False) + t[k1:]
        i = t.index(MARK) + len(MARK); _, j = json.JSONDecoder().raw_decode(t, i)
        t = t[:i] + json.dumps(extra, ensure_ascii=False) + t[j:]
        open(ip, 'w', encoding='utf-8').write(t)
    return done


def main(argv):
    check = '--check' in argv
    slugs = [a for a in argv if not a.startswith('--')] or sorted(s for s in os.listdir(SITE) if re.match(r'^(k|g[1-5])-', s))
    tot, log = {}, []
    for s in slugs:
        d = fix_file(s, write=not check, log=log)
        for q, how in d.items(): tot[how] = tot.get(how, 0) + 1
        if d: print(s, ' '.join(f'{q}:{how}' for q, how in sorted(d.items())))
    for x in log: print('  !', *x)
    print('steps lists:', tot, '(check only)' if check else '')


if __name__ == '__main__':
    main(sys.argv[1:])
