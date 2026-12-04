#!/usr/bin/env python3
"""Land the warm-up and homework papers (awsaj-paper/1 JSON, Core and Support) from the warmup-audit pilot into
lessons/papers/<lesson-slug>/, and write each lesson's parts.json (the part bar's manifest, Tim's option B).
JSON only (Tim, 4 Dec, "File limit"): the paper player makes the slides, the key and the printable paper from it.

  python3 lessons/_kit/land_papers.py [--from origin/warmup-audit] [--check]
  python3 lessons/_kit/land_papers.py --parts-only     rebuild every parts.json from the files in lessons/papers/ (after a
                                                       render writes exit.json: cpv-lesson-fixes, kind "exit-ticket")
Parts, in lesson order: Warm-up, Exit ticket (exit.json, one level), Homework.

parts.json (format awsaj-parts/1), read by the lesson player (part bar pills) and by lessons/paper/paper.js:
  {"format": "awsaj-parts/1", "lesson": "<slug>", "parts": [
     {"key": "warmup", "name": "Warm-up", "slides": 11, "levels": {"core": "lessons/papers/<slug>/warmup-core.json", "support": ...}},
     {"key": "homework", "name": "Homework", "slides": 9, "levels": {...}}]}
slides = questions + the title slide. Open a deck: lessons/paper/?src=<level path>&back=lessons/<slug>/ (+ &view=key, &print=sheet.html)."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = 'handoff/warmup-audit/pilot/papers/'
OUT = os.path.join(ROOT, 'lessons', 'papers')
PARTS = [('warmup', 'Warm-up'), ('exit', 'Exit ticket'), ('homework', 'Homework')]


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, check=True).stdout


def nitems(d):
    return sum(len(s.get('items') or []) for s in d.get('sections') or []) or len(d.get('items') or [])


def write_parts(slug):
    """parts.json from the papers in lessons/papers/<slug>/ (none: no parts.json)."""
    d = os.path.join(OUT, slug); parts = []
    for key, name in PARTS:
        files = {'core': 'exit.json'} if key == 'exit' else {lv: f'{key}-{lv}.json' for lv in ('core', 'support')}
        levels = {lv: f'lessons/papers/{slug}/{f}' for lv, f in files.items() if os.path.isfile(os.path.join(d, f))}
        if not levels: continue
        P = json.load(open(os.path.join(ROOT, next(iter(levels.values()))), encoding='utf-8'))
        parts.append(dict(key=key, name=name, slides=nitems(P) + 1, levels=levels))
    p = os.path.join(d, 'parts.json')
    if parts: json.dump({'format': 'awsaj-parts/1', 'lesson': slug, 'parts': parts}, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    elif os.path.isfile(p): os.remove(p)
    return parts


def main(argv):
    if '--parts-only' in argv:
        n = sum(1 for s in sorted(os.listdir(OUT)) if os.path.isdir(os.path.join(OUT, s)) and write_parts(s))
        print(f'parts.json for {n} lessons'); return 0
    ref = argv[argv.index('--from') + 1] if '--from' in argv else 'origin/warmup-audit'
    check = '--check' in argv
    files = [f for f in git('ls-tree', '-r', '--name-only', ref, '--', SRC).decode().split('\n') if f.endswith('.json')]
    by = {}
    for f in files:
        slug, name = f[len(SRC):].split('/')
        m = re.fullmatch(r'(warmup|homework)-(core|support)\.json', name)
        if m: by.setdefault(slug, {}).setdefault(m.group(1), {})[m.group(2)] = f
    bad, n = [], 0
    for slug, P in sorted(by.items()):
        if not os.path.isfile(os.path.join(ROOT, 'lessons', slug, 'index.html')): bad.append(f'{slug}: no lesson folder'); continue
        for key, name in PARTS:
            if key not in P: continue
            levels, slides = {}, 0
            for lv in ('core', 'support'):
                if lv not in P[key]: continue
                d = json.loads(git('show', f'{ref}:{P[key][lv]}'))
                if d.get('format') != 'awsaj-paper/1' or not nitems(d): bad.append(f'{slug} {key}-{lv}: not an awsaj-paper/1 paper with questions'); continue
                d['paper'].pop('html', None)              # the pilot's HTML twin stays in handoff: the player prints on demand
                d['paper']['lesson'] = f'lessons/{slug}/'
                rel = f'lessons/papers/{slug}/{key}-{lv}.json'
                levels[lv] = rel; slides = slides or nitems(d) + 1
                if not check:
                    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
                    json.dump(d, open(os.path.join(ROOT, rel), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
                n += 1
        if not check: write_parts(slug)
    print(f'{len(by)} lessons, {n} papers{" (check only)" if check else " written"}; {len(bad)} problems')
    for b in bad: print('  ', b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
