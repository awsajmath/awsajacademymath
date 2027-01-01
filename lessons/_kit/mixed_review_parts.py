#!/usr/bin/env python3
"""The word files of a mixed review day (defs/_mixed_review.py): the written Steps (steps-write), the Class echo
(students_say), the Tier 2-3 lines (tier23) and the teacher notes of the slides (guide3), all from the day's own problem
records, so the numbers always match the slides. Run it after render_site.py.

  python3 lessons/_kit/mixed_review_parts.py G3_Mixed_review_1 [G3_Mixed_review_2 ...]"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(LES, 'guide3')]
import students_say as SS, tier23 as T23
from new_lesson_parts import load

ANS = re.compile(r'\d[\d,]*(?:\.\d+)?(?:/\d+)?|(?<=[ ])(?:rhombus|hexagon)(?=\.)|\b[A-D]\b')


def dump(o, f): json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def echo(say, prompt, a, word=None):
    """the 3 lines as a Class echo: 2 short lines | the answer line, with the answer in [ ] (blank until Show answer).
    A number the problem already gives stays in print, unless the line has no other number.
    word: the answer when it is a word (Kindergarten); its last place in the line is blank."""
    if word:
        assert word in say[2], (word, say); i = say[2].rindex(word)
        s = f"{say[0]} / {say[1]} | {say[2][:i]}[{word}]{say[2][i + len(word):]}"; e = SS.form_errors(s); assert not e, (s, e); return s
    given = set(ANS.findall(re.sub(r'<[^>]+>', ' ', html.unescape(prompt))))
    word = html.unescape(a)                                                       # an answer in words (a name): that word is the blank
    if not ANS.search(' ' + word + '.') and word in say[2]: s = f"{say[0]} / {say[1]} | {say[2].replace(word, f'[{word}]', 1)}"; assert not SS.form_errors(s), s; return s
    toks = ANS.findall(say[2]); own = set(ANS.findall(' ' + html.unescape(a) + '.'))
    new = [x for x in toks if x in own and (x not in given or not x[0].isdigit() or '/' in x)] or [x for x in toks if x not in given] or toks[-1:]
    assert new, say
    idea = [re.sub(r'= (\d[\d,]*)', r'= [\1]', x) for x in say[:2]]              # the answer of a step is blank too
    s = f"{idea[0]} / {idea[1]} | " + ANS.sub(lambda m: f'[{m.group(0)}]' if m.group(0) in new else m.group(0), say[2])
    e = SS.form_errors(s); assert not e, (s, e)
    return s


def main(did):
    L = load(did); s = L['slug']; ps = L['wedo'] + L['youdo']; nw = len(L['wedo'])
    keys = [f'wedo-{i}' for i in range(nw)] + [f'youdo-{i}' for i in range(len(L['youdo']))]
    dump({k: p['_r']['steps'] for k, p in zip(keys, ps)}, f'{LES}/steps-write/{s}.json')
    # the title is slide 1, problem n is slide n + 1, the answers come last
    at = {pr['slides'][0] - 2: pr['key'] for pr in SS.problems(s)}
    assert sorted(at) == list(range(len(ps))), at
    dump({'slug': s, 'scripts': {at[i]: echo(p['_r']['steps']['say'], p['prompt'] + ' ' + re.sub(r'<svg.*?</svg>', '', p.get('work', ''), flags=re.S), p['a'], p['_r'].get('word')) for i, p in enumerate(ps)}}, f'{HERE}/students_say/{s}.json')
    for p in ps: assert not T23.form_errors(p['_r']['tier']), p['_r']['tier']
    dump({'slug': s, 'lines': {at[i]: p['_r']['tier'] for i, p in enumerate(ps)}}, f'{HERE}/tier23/{s}.json')
    kg = s.startswith('k-')                                # Kindergarten notes are shorter (check_guide3.py)
    notes = [{'n': 1, 'say': 'Today we solve 8 new problems from 4 old lessons.', 'ask': 'What do we do first?' if kg else 'What do we do first with a new problem?',
              'look_for': {'right': 'We read it and say what we need to find.', 'mistake': 'Adds the numbers before reading.'}}]
    for i, p in enumerate(ps):
        r = p['_r']
        notes.append({'n': i + 2, 'say': 'We need to find ' + r['steps']['goal'][len('We find: '):], 'ask': r['ask'],
                      'look_for': {'right': html.unescape(p['a']), 'mistake': html.unescape(r['wrong'])}})
    last = lambda a: a.split('; ')[-1] if '=' in a else a
    ans = lambda short: ' · '.join(f'{nw + i + 1}: {(last if short else str)(html.unescape(p["a"]))}' for i, p in enumerate(L['youdo']))
    notes.append({'n': len(ps) + 2, 'say': 'Check your work and fix 1 problem in color.' if kg else 'Check your work and fix 1 problem with a colored pen.', 'ask': 'Which problem was hard for you?',
                  'look_for': {'right': ans(len(re.findall(r'\w+', ans(False))) > 22),      # 22 words at most: a long working shows its last sum
                               'mistake': 'Misses 2 problems from the same old lesson: teach that lesson again.'}})
    dump({'slug': s, 'slides': notes}, f'{LES}/guide3/{s}.json')
    print(s, len(keys), 'steps,', SS.apply(s), 'echoes,', T23.apply(s), 'Tier 2-3 lines,', len(notes), 'slide notes')


if __name__ == '__main__':
    if len(sys.argv) > 2:                                  # load() reads one lesson for each run
        import subprocess
        sys.exit(max(subprocess.run([sys.executable, __file__, d]).returncode for d in sys.argv[1:]))
    main(sys.argv[1])
