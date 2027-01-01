"""Number Fluency data (Tim, 13-17 Dec; spec /mnt/project-files/m-jobs/fast-facts/NUMBER_FLUENCY.md).

Reads the grade fluency ladders the papers already use (Grade 3 from 20 Dec: written by build_nf_ccss.py in Common Core
order, with skill_info, topic_skills and topics, which pass through here) (lessons/papers/fluency/<grade>.json: 18 levels of 40 facts,
each fact tagged with its skill, plus the lesson -> level map) and writes small files for the on-screen tool:

  lessons/player/fluency/<grade>.json   levels (name, skills, facts), skills (name, strand, facts), lesson levels
  lessons/player/fluency/index.json     every grade's skills and levels, names only (for By strand / By grade)
  home/nf_index.json                    the few built lessons WITHOUT a fluency level (the lesson rows' Fluency chip
                                        shows on every other lesson; a short list keeps the site pages light)

No new math: every fact, answer and picture comes from the ladder files, which are checked by the warm-up audits.
Run from the repo root:  python3 lessons/_kit/build_number_fluency.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nf_extra   # Phase 3 skills beside the ladders (time, money, measures; more strands later)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'lessons', 'papers', 'fluency')
OUT = os.path.join(ROOT, 'lessons', 'player', 'fluency')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
STRANDS = [['count', 'Counting and number sense', '#0F766E'], ['addsub', 'Addition and subtraction', '#1F4E8C'],
           ['muldiv', 'Multiplication and division', '#6A3FA0'], ['pv', 'Place value, comparing, rounding', '#A8540F'],
           ['fdp', 'Fractions and decimals', '#B42318'], nf_extra.STRAND]
# skills the name rules put in the wrong strand
OVERRIDE = {'G4-10': 'addsub', 'G3-10': 'muldiv', 'K-7': 'addsub'}


def review_levels(g, top):
    """a mixed review day (review_days.py) has the level of its school week: two weeks a level"""
    with open(os.path.join(ROOT, 'lessons', 'index.json'), encoding='utf-8') as f: days = json.load(f).get('review_days', [])
    return {x['path'].rstrip('/').split('/')[-1]: min(top, (x['week'] + 1) // 2) for x in days if x['grade'] == g}


def strand(stage, name):
    if stage in OVERRIDE:
        return OVERRIDE[stage]
    s = name.lower()
    if re.search(r'fraction|decimal|half of', s): return 'fdp'
    if re.search(r'times table|×|÷|multipl|divi|factor|related facts|tables', s): return 'muldiv'
    if re.search(r'compare|round|break apart|hundreds|how many; 100|how many \(to 100\)', s): return 'pv'
    if re.search(r'subitiz|how many|count|more|less|10 and a bit|odd', s): return 'count'
    return 'addsub'


def nice(name):
    name = re.sub(r'; games$', '', name).replace('(G2 step)', '(review)')
    return name[:1].upper() + name[1:]


def svg_scale(svg):
    # the paper picture has a fixed width and height: let it fill whatever box shows it
    return re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"', r'\1', svg, count=1)


def fact(it, sid):
    disp = it['display']
    f = {'s': sid, 'a': str(it['answer'])}
    if it.get('answer_line'):
        f['t'] = re.sub(r'_{2,}', '□', it['answer_line'])
    else:
        f['t'] = re.sub(r'\s*=\s*$', '', it['prompt']).strip()
    f['t'] = re.sub(r'(?<![\d.,])\d{4,}(?![\d.])', lambda m: f'{int(m.group()):,}', f['t'])   # 3500 ÷ 7: 3,500 ÷ 7
    if disp in ('fraction-bar', 'long-division-bracket'):
        m = re.match(r'^\s*([\d,]+)\s*÷\s*([\d,]+)', it['prompt'])
        if m:
            f['f'] = 'bar' if disp == 'fraction-bar' else 'bracket'
            f['x'] = [m.group(1), m.group(2)]
    if disp == 'picture':
        if it.get('svg'):
            f['p'] = svg_scale(it['svg'])
        else:
            f['d'] = int(it['answer'])           # PK: draw this many dots (the answer to "How many?")
    if '□' not in f['t'] and disp in ('sentence', 'seq'):
        f['t'] += ' □'
    return f


# ------------------------------------------------------------------ Extra skills (Tim 20 Dec 18:15: "nothing is deleted")
WR = os.path.join(SRC, 'wr')   # the White Rose ladders as they were before the Common Core rebuild (git 74183946d)
COVERED = 0.75                 # a White Rose skill is on the new ladder when this share of its facts is there (the old
                               # times tables are 75-90% there: only their 11s and 12s facts are off, kept by the 11s and 12s Extras)


def fkey(f):
    return (re.sub(r'\s+', '', f['t']), f['a'].replace(',', ''), f.get('f'), tuple(f.get('x') or ()),
            f.get('p', '')[:60] if f.get('p') else f.get('d'))


def wr_extras(g, new_skills):
    """Every skill of the grade's old White Rose ladder (wr/<grade>.json) that the new ladder does not carry comes back as an
    Extra skill: in Pick skills and print, marked extra, on no level. A White Rose skill is carried when a new skill has its
    name, or when COVERED of its facts are in the new skills. Generic: a grade gets this just by having wr/<grade>.json
    (a grade still on its White Rose ladder carries every skill, so it gets no Extras).
    Returns (extra skills, {old skill id: [new skill ids] or 'extra'})."""
    path = os.path.join(WR, g + '.json')
    if not os.path.exists(path): return [], {}
    old, order = {}, []
    for L in json.load(open(path))['levels']:
        for it in L['items']:
            st, nm = it['fluency']['stage'], it['fluency']['name']
            if st not in old: old[st] = {'name': nm, 'facts': [], 'keys': set()}; order.append(st)
            f = fact(it, st); k = fkey(f)
            if k not in old[st]['keys']: old[st]['keys'].add(k); old[st]['facts'].append(f)
    where, names, ids = {}, {}, {s['id'] for s in new_skills}
    for s in new_skills:
        names.setdefault(s['name'].lower(), s['id'])
        for f in s['facts']: where.setdefault(fkey(f), set()).add(s['id'])
    extras, wr_map = [], {}
    for st in order:
        o = old[st]; nm = nice(o['name'])
        if st in ids: wr_map[st] = [st]; continue                  # the same skill (a grade still on its White Rose ladder)
        if nm.lower() in names: wr_map[st] = [names[nm.lower()]]; continue
        hit = [where[k] for k in o['keys'] if k in where]
        if len(hit) >= COVERED * len(o['keys']):
            wr_map[st] = sorted(set().union(*hit)); continue
        m = [re.match(r'^(\d+) \+ (\d+)$', f['t']) for f in o['facts']]
        if len(m) > 3 and all(m) and len({f['a'] for f in o['facts']}) == 1:   # Bonds to 10 (8 + 2, 7 + 3 …): every answer is 10, so ask for the part
            for x, f in zip(m, o['facts']): f['t'], f['a'] = f'{x.group(1)} + □ = {f["a"]}', x.group(2)
        extras.append({'id': st, 'name': re.sub(r' \(review\)$', '', nm), 'strand': strand(st, o['name']), 'levels': [],
                       'facts': o['facts'], 'extra': 1})   # the old id: Run a drill's kinds and saved picks still know it
        wr_map[st] = 'extra'
    if all(v == [k] for k, v in wr_map.items()): wr_map = {}   # still the White Rose ladder: nothing to say
    return extras, wr_map


def main():
    os.makedirs(OUT, exist_ok=True)
    index = {'strands': STRANDS, 'grades': {}}
    for g in GRADES:
        d = json.load(open(os.path.join(SRC, g + '.json')))
        skills, order = {}, []
        levels = []
        info = d.get('skill_info', {})      # CCSS ladders (build_nf_ccss.py): each skill's strand and standard
        for L in d['levels']:
            facts, seen = [], set()
            for it in L['items']:
                st, nm = it['fluency']['stage'], it['fluency']['name']
                if st not in skills:
                    skills[st] = {'id': st, 'name': nice(nm), 'strand': info[st]['strand'] if st in info else strand(st, nm), 'levels': [], 'facts': [], '_seen': set()}
                    if st in info: skills[st]['ccss'] = info[st]['ccss']
                    order.append(st)
                sk = skills[st]
                if L['level'] not in sk['levels']: sk['levels'].append(L['level'])
                f = fact(it, st)
                key = (f['t'], f['a'], f.get('f'), f.get('p') or f.get('d'))   # the whole picture: 1 and 4 is not 2 and 3
                if key not in sk['_seen']:
                    sk['_seen'].add(key); sk['facts'].append(f)
                if key not in seen:
                    seen.add(key); facts.append(f)
            lsk = []
            for f in facts:
                if f['s'] not in lsk: lsk.append(f['s'])
            levels.append({'l': L['level'], 'name': nice(L['name'].split(';')[0]), 'skills': lsk, 'facts': facts})
            if L.get('new'): levels[-1]['new'] = L['new'][0]     # its new skill (a skill can be in an earlier level's mix first)
        for s in skills.values(): s.pop('_seen')
        sk_all = [skills[s] for s in order] + d.get('topic_skills', []) + nf_extra.extra(g)
        extras, wr_map = wr_extras(g, sk_all)
        # Extra skills go LAST: the print codes (numfluency.js encCode) number a grade's skills in this order
        out = {'grade': g, 'levels': levels, 'skills': sk_all + extras, 'lessons': dict(d['lessons'], **review_levels(g, len(levels)))}
        if wr_map: out['wr_map'] = wr_map
        if d.get('topics'):   # the topic of the week strip (CCSS ladders): {weeks, name, ccss, review?, skills, lessons}
            out['topics'] = d['topics']
        json.dump(out, open(os.path.join(OUT, g + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
        index['grades'][g] = {'levels': [[L['l'], L['name'], L['skills']] for L in levels],
                              'skills': [[s['id'], s['name'], s['strand'], s['levels'], len(s['facts'])] + ([1] if s.get('extra') else []) for s in out['skills']]}
        print(g, len(levels), 'levels', len(out['skills']), 'skills', sum(len(s['facts']) for s in out['skills']), 'facts',
              (f'({len(extras)} Extra: ' + ', '.join(s['name'] for s in extras) + ')') if extras else '')
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    write_home_list()


def write_home_list():
    # the lesson rows (index.html MA_ROW_BTNS, lessons/intervention/pathway.js) show a "Fluency · 2 min" chip on lessons with a level
    have = set()
    for g in GRADES:
        have.update(json.load(open(os.path.join(OUT, g + '.json')))['lessons'])
    L = os.path.join(ROOT, 'lessons')
    built = sorted(d for d in os.listdir(L) if re.match(r'^(pk|k|g[1-5])-', d) and os.path.isfile(os.path.join(L, d, 'index.html')))
    none = [d for d in built if d not in have]
    out = {'about': 'Built lessons with no Number Fluency level (no Fluency chip on their row). Rebuild: python3 lessons/_kit/build_number_fluency.py', 'none': none}
    json.dump(out, open(os.path.join(ROOT, 'home', 'nf_index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('home/nf_index.json:', len(built), 'built lessons,', len(none), 'without a level')


if __name__ == '__main__':
    main()
