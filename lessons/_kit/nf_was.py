"""Keep the fluency facts that older printed sheets were made from, so their codes still make the same sheet and key.

A sheet code (numfluency.js encCode) names a grade's level or skill by number. When a ladder changes, that number holds
other facts, and an old sheet marked on the board would get a wrong key. Codes from 27 Dec start with version 3 and read
lessons/player/fluency/<grade>.json; older codes (versions 1 and 2) read the file this writes from the last commit
before the change: lessons/player/fluency/was/<grade>.json
  {"grade", "f": [every fact once], "levels": [{"l", "name", "skills", "facts": [numbers in f]}],
   "skills": [{"id", "name", "strand", "levels", "facts": [numbers in f]} or "id" (the same skill as today)]}
Run once, from the repo root:  python3 lessons/_kit/nf_was.py GIT_COMMIT G1 G2 ...
"""
import json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REL = 'lessons/player/fluency/'


def main(commit, grades):
    os.makedirs(os.path.join(ROOT, REL, 'was'), exist_ok=True)
    for g in grades:
        old = json.loads(subprocess.check_output(['git', 'show', f'{commit}:{REL}{g}.json'], cwd=ROOT))
        now = {s['id']: s for s in json.load(open(os.path.join(ROOT, REL, g + '.json'), encoding='utf-8'))['skills']}
        table, at = [], {}

        def nums(facts):
            out = []
            for f in facts:
                k = json.dumps(f, ensure_ascii=False)
                if k not in at: at[k] = len(table); table.append(f)
                out.append(at[k])
            return out
        skills = []
        for s in old['skills']:
            n = now.get(s['id'])
            if n and n['facts'] == s['facts'] and n['name'] == s['name'] and not s['levels']: skills.append(s['id'])
            else: skills.append({'id': s['id'], 'name': s['name'], 'strand': s['strand'], 'levels': s['levels'], 'facts': nums(s['facts'])})
        levels = [dict(L, facts=nums(L['facts'])) for L in old['levels']]
        path = os.path.join(ROOT, REL, 'was', g + '.json')
        json.dump({'grade': g, 'f': table, 'levels': levels, 'skills': skills}, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(g, len(table), 'facts,', os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
