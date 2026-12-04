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


def teacher(r, p):
    """teacher wording in the lesson guide format (launch, routine, a prompt and "if stuck" per part, going over answers,
    what next) and the 4 support options, for the instructional assistant (Group view)."""
    w = r['words']
    prev = ', '.join(s['title'] for s in p['steps'])
    return ['**Teacher wording (Group view, instructional assistant)**', '',
            f'- **Launch:** "Today we practice one thing: {r["title"].lower()}." Read the I can line: "{r["goal"]}" Students echo.',
            f'- **Key words:** point and say {", ".join(w)}; students echo each word.',
            '- **Routine:** with objects (I Do), with pictures (We Do), with numbers (You Do), then the 2 check problems alone.',
            f'- **With objects:** {r["concrete"][0]} Say: "Watch me. Now you." If stuck, say or show: "Touch each one and count with me."',
            f'- **With pictures:** {r["pictures"][0]} Say: "Point with me." If stuck, say or show: go back to the objects.',
            f'- **With numbers:** {r["numbers"][0]} Say: "Now with numbers only." If stuck, say or show: draw it, or build it again.',
            f'- **If still stuck:** {r["still_stuck"]} This review lesson is the Intervention step "{prev}"; if it is still hard, teach the step before it on the pathway.',
            '- **Going over answers:** for each check problem: "Show me how you know." The student shows it with objects or the picture.',
            '- **What to do next:** 2 of 2 right: ready for the unit. 1 of 2: start the unit; reteach with objects on day 1. 0 of 2: teach this review lesson again with objects only, and tell the teacher.',
            '', '**Support options (same as every lesson)**', '',
            f'- **ELL access:** teach the words {", ".join(w)} with a gesture or picture; one sentence frame for the whole lesson; students echo, then say it to a partner.',
            f'- **Tier 2-3 access:** {r["still_stuck"]}',
            f'- **Concrete / visual access:** objects: {"; ".join(r["objects"])}. No objects: {r["picture_only"]}',
            '- **No-writing access:** point, say, or hold up a number card or fingers for every answer; the adult writes it.', '']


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
             ['', '**Check (2 problems)**', ''] + [f'- {x}' for x in r['check']] + ['', f'**Still stuck:** {r["still_stuck"]}', ''] + teacher(r, p)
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
