"""Markdown from lessons/_kit/tests/preskills_cpv.json (one source, one wording pass):

    python3 lessons/_kit/preskills/make_specs.py
writes handoff/preskills-pilot/review-lesson-specs.md (every review lesson spec) and
handoff/preskills-pilot/preskills-by-unit.md (the preskills of every unit and rung, with the critical-path reason).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
D = json.load(open(os.path.join(ROOT, 'lessons', '_kit', 'tests', 'preskills_cpv.json'), encoding='utf-8'))
OUT = os.path.join(ROOT, 'handoff', 'preskills-pilot')
GN = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
L = {p['id']: p for p in D['preskills']}


def specs():
    o = ['# Review lesson specs: Counting and Place Value (pilot)', '',
         'One short review lesson per preskill. Generated from `lessons/_kit/tests/preskills_cpv.json` by '
         '`lessons/_kit/preskills/make_specs.py`: edit `lessons/_kit/preskills/review_lessons.py`, not this file.', '',
         'Every review lesson: 15 to 20 minutes, one skill, a small group, usually with the instructional assistant and the '
         'Group view. **Objects first, then pictures, then numbers.** The picture-only option is for when there are no '
         'objects, and for older students who start from pictures. Slides use the usual routine: Check (1 question), '
         'Learn (key words and the model), I Do = with objects, We Do = with pictures, You Do = with numbers, Exit = the 2 '
         'check problems.', '',
         'Built as real lessons in the pilot: **Tens and ones** (`lessons/review-cpv-tens-and-ones/`) and **Count to 20** '
         '(`lessons/review-cpv-count-to-20/`).', '']
    for r in D['review_lessons']:
        p = L[r['preskill']]
        o += [f'## {r["title"]} ({r["minutes"]} min)', '',
              f'- **Slug:** `{r["slug"]}`{" (built)" if r["built"] else ""}',
              f'- **Preskill:** {p["title"]}, from {GN[p["grade"]]}; critical-path step(s): ' +
              ', '.join(f'{s["title"]} ({"critical" if s["critical"] else "connection"})' for s in p['steps']),
              f'- **Used before:** {", ".join(r["used_by"]) or "(none yet)"}',
              f'- **Goal:** {r["goal"]}',
              f'- **Key words:** {", ".join(r["words"])}',
              f'- **Objects:** {"; ".join(r["objects"])}',
              f'- **No objects (picture-only option):** {r["picture_only"]}', '',
              '**1. With objects**', ''] + [f'- {x}' for x in r['concrete']] + ['', '**2. With pictures**', ''] + \
             [f'- {x}' for x in r['pictures']] + ['', '**3. With numbers**', ''] + [f'- {x}' for x in r['numbers']] + \
             ['', '**Check (2 problems)**', ''] + [f'- {x}' for x in r['check']] + ['', f'**Still stuck:** {r["still_stuck"]}', '']
    return '\n'.join(o)


def by_unit():
    o = ['# Preskills by unit and rung: Counting and Place Value (pilot)', '',
         f'Generated from `lessons/_kit/tests/preskills_cpv.json`. Choice rule: {D["choice_rule"]}', '',
         '"Needed for" = the unit or rung critical-path steps whose prerequisite chain (`requires` in pathways.json) reaches '
         'the preskill step (computed, not typed).', '']
    for t in D['targets']:
        kind = 'Unit' if t['kind'] == 'unit' else 'Intervention rung'
        o += [f'## {kind} {t["target"]}: {t["name"]}', '',
              f'Short pre-assessment: {t["questions"]} Preskills questions + {len(t["core"])} unit questions = {t["short_pre_questions"]}. '
              f'Unit questions: {t["core_how"]}.', '']
        if t['preskills']:
            o += ['| # | Preskill | From | Critical-path step | Needed for | Review lesson |', '|---|---|---|---|---|---|']
            for i, x in enumerate(t['preskills'], 1):
                p = L[x['preskill']]
                st = '; '.join(f'{s["title"]} ({"critical" if s["critical"] else "connection"}, {s["unit"]})' for s in p['steps'])
                o.append(f'| {i} | {p["title"]} | {GN[p["grade"]]} | {st} | {", ".join(n["title"] for n in x["needed_by"]) or "(by hand)"} | `{x["review_lesson"]}` |')
            o.append('')
        if t['core']:
            o += ['Unit questions (Part 2): ' + '; '.join(f'{c["id"]} ({c["key_idea"]})' for c in t['core']), '']
        for f in t['flags']: o += [f'- Note: {f}']
        if t['flags']: o.append('')
    return '\n'.join(o)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'review-lesson-specs.md'), 'w', encoding='utf-8').write(specs())
    open(os.path.join(OUT, 'preskills-by-unit.md'), 'w', encoding='utf-8').write(by_unit())
    print('wrote handoff/preskills-pilot/review-lesson-specs.md and preskills-by-unit.md')
