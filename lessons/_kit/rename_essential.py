#!/usr/bin/env python3
"""One-off (HANDOFF_STREAMS 4.6): the third pacing track is Essential pacing, not "Intervention".

    python3 lessons/_kit/rename_essential.py      # idempotent; then python3 lessons/_kit/pacing_counts.py must match

- data: PACING weeks[].t.intervention -> t.essential in index.html __data and handoff/scripts/pacing.json;
- index.html app code: the track loops and keys, every visible pacing label, and "TA" visible text -> "instructional
  assistant"; the loader still reads the old key (t.intervention is moved to t.essential when the data loads).
"""
import base64, gzip, json, os, re

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(KIT, '..', '..'))


def rename_weeks(P):
    n = 0
    for G in P['grades'].values():
        for w in G['weeks']:
            t = w.get('t') or {}
            if 'intervention' in t:
                t['essential'] = t.pop('intervention') if 'essential' not in t else t['essential']
                t.pop('intervention', None)
                w['t'] = {k: t[k] for k in ('standard', 'priority', 'essential') if k in t} | {k: v for k, v in t.items() if k not in ('standard', 'priority', 'essential')}
                n += 1
    return n


APP = [  # (old, new) exact, in the __app script only
    ('["standard","priority","intervention"]', '["standard","priority","essential"]'),
    ('["intervention","INTERVENTION","~2 new / wk"]', '["essential","ESSENTIAL","~2 new / wk"]'),
    ('React.createElement("b",null,"Intervention")," (~2)', 'React.createElement("b",null,"Essential")," (~2)'),
    ('down to Priority or Intervention', 'down to Priority or Essential'),
    ('intervention:{L:"INTERVENTION"', 'essential:{L:"ESSENTIAL"'),
    ('· INTERVENTION ${counts[2]}', '· ESSENTIAL ${counts[2]}'),
    ('{k:"INTERVENTION",c:', '{k:"ESSENTIAL",c:'),
    ('intervention:"Intervention"}', 'essential:"Essential"}'),
    ('Standard, Priority or Intervention;', 'Standard, Priority or Essential;'),
    ('["ta","TA / PRE-TEACH"]', '["ta","INSTRUCTIONAL ASSISTANT / PRE-TEACH"]'),
    ('"TA GUIDANCE"', '"INSTRUCTIONAL ASSISTANT GUIDANCE"'),
    ('(teacher or TA)', '(teacher or instructional assistant)'),
    ('split the TA lesson', 'split the instructional assistant lesson'),
    ('"TA pre-teach packs"', '"Instructional assistant pre-teach packs"'),
    ('["ta","TA pre-teach"]', '["ta","Instructional assistant pre-teach"]'),
    ('15-minute TA pre-teach pack', '15-minute instructional assistant pre-teach pack'),
    ('Run the TA pre-teach first', 'Run the instructional assistant pre-teach first'),
    ('Teach from the TA pre-teach itself', 'Teach from the instructional assistant pre-teach itself'),
    (' TA pre-teach', ' instructional assistant pre-teach'),
]
LOADER_OLD = "    var d=JSON.parse(txt);\n"
LOADER_NEW = ("    var d=JSON.parse(txt);\n"
              "    // Essential pacing: the old track key 'intervention' is still read (HANDOFF_STREAMS 4.6)\n"
              "    try{for(var g in ((d.PACING||{}).grades||{}))(d.PACING.grades[g].weeks||[]).forEach(function(w){var t=w.t||{};if(t.intervention&&!t.essential)t.essential=t.intervention;delete t.intervention;});}catch(e){}\n")


def main():
    p = os.path.join(ROOT, 'index.html')
    s = open(p, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    n = rename_weeks(D['PACING'])
    e = json.dumps(D.get('ENRICH'), ensure_ascii=False)
    e2 = re.sub(r'(W\d+) intervention\b', r'\1 essential', e)    # enrichment notes: "Was on the calendar: W29 intervention."
    if e2 != e:
        D['ENRICH'] = json.loads(e2); n += 1
    if n:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        s = s[:m.start(2)] + blob + s[m.end(2):]
    a = s.index('<script id="__app"'); b = s.index('</script>', a)
    app = s[a:b]
    for o, nw in APP:
        app = app.replace(o, nw)
    s = s[:a] + app + s[b:]
    if 'Essential pacing: the old track key' not in s:
        s = s.replace(LOADER_OLD, LOADER_NEW, 1)
    open(p, 'w', encoding='utf-8').write(s)
    q = os.path.join(KIT, 'handoff', 'scripts', 'pacing.json')
    if os.path.exists(q):
        raw = open(q, encoding='utf-8').read()
        P = json.loads(raw)
        if rename_weeks(P):
            with open(q, 'w', encoding='utf-8') as f:
                f.write(json.dumps(P, ensure_ascii='\\u' in raw))
    print(f'index.html: {n} pacing weeks renamed')


if __name__ == '__main__':
    main()
