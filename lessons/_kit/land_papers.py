#!/usr/bin/env python3
"""Land the warm-up and homework papers (awsaj-paper/1 JSON, Core and Support) from the warmup-audit pilot into
lessons/papers/<lesson-slug>/, and write each lesson's parts.json (the part bar's manifest, Tim's option B).
JSON only (Tim, 4 Dec, "File limit"): the paper player makes the slides, the key and the printable paper from it.

  python3 lessons/_kit/land_papers.py [--from origin/warmup-audit] [--check]
  python3 lessons/_kit/land_papers.py --dir <render out> [--only slug,slug] [--check]   from a local warmup.render run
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
    if '--landed' in argv:      # check what is in lessons/papers/: every paper is awsaj-paper/1 with questions, parts.json agrees
        bad, n, L = [], 0, 0
        for slug in sorted(os.listdir(OUT)):
            d = os.path.join(OUT, slug)
            if not os.path.isdir(d) or slug == 'fluency': continue      # fluency/: the level ladders, not a lesson
            L += 1
            if not os.path.isfile(os.path.join(ROOT, 'lessons', slug, 'index.html')): bad.append(f'{slug}: no lesson folder')
            for f in sorted(os.listdir(d)):
                if not re.fullmatch(r'(warmup|homework)-(core|support)\.json', f): continue
                P = json.load(open(os.path.join(d, f), encoding='utf-8')); n += 1
                if P.get('format') != 'awsaj-paper/1' or not nitems(P): bad.append(f'{slug}/{f}: not a paper with questions')
            pj = os.path.join(d, 'parts.json')
            if not os.path.isfile(pj): bad.append(f'{slug}: no parts.json'); continue
            PJ = json.load(open(pj, encoding='utf-8'))
            for part in PJ['parts']:
                for lv, path in part['levels'].items():
                    if not os.path.isfile(os.path.join(ROOT, path)): bad.append(f'{slug}: parts.json names a missing {path}')
                    elif nitems(json.load(open(os.path.join(ROOT, path), encoding='utf-8'))) + 1 != part['slides'] and lv == 'core':
                        bad.append(f'{slug}: parts.json slides {part["slides"]} for {path}')
        print(f'landed: {L} lessons, {n} papers; {len(bad)} problems')
        for b in bad[:50]: print('  ', b)
        return 1 if bad else 0
    if '--parts-only' in argv:
        n = sum(1 for s in sorted(os.listdir(OUT)) if os.path.isdir(os.path.join(OUT, s)) and write_parts(s))
        print(f'parts.json for {n} lessons'); return 0
    ref = argv[argv.index('--from') + 1] if '--from' in argv else 'origin/warmup-audit'
    check = '--check' in argv
    src_dir = os.path.abspath(argv[argv.index('--dir') + 1]) if '--dir' in argv else None
    only = set(argv[argv.index('--only') + 1].split(',')) if '--only' in argv else None
    if src_dir:          # a local render (python3 -m warmup.render --out DIR): DIR/papers/<slug>/*.json
        base = os.path.join(src_dir, 'papers')
        files = [f'{s}/{n}' for s in sorted(os.listdir(base)) for n in sorted(os.listdir(os.path.join(base, s)))]
        read = lambda f: open(os.path.join(base, f), encoding='utf-8').read()
        pre = ''
    else:
        files = [f for f in git('ls-tree', '-r', '--name-only', ref, '--', SRC).decode().split('\n') if f.endswith('.json')]
        read = lambda f: git('show', f'{ref}:{f}')
        pre = SRC
    by = {}
    for f in files:
        if not f.endswith('.json'): continue
        slug, name = f[len(pre):].split('/')
        if only and slug not in only: continue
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
                d = json.loads(read(P[key][lv]))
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
