#!/usr/bin/env python3
"""One list of what the live site leaves out, for BOTH hosts (Tim, 4 Dec: the site must work on GitHub Pages
and on Cloudflare; work and pushes stay on GitHub, nothing is deployed from here).

  python3 lessons/_kit/publish.py --write   writes _config.yml (GitHub Pages / Jekyll) and .assetsignore (Cloudflare)
  python3 lessons/_kit/publish.py --check   counts the published files against both hosts' limits (exit 1 if over)
  python3 lessons/_kit/publish.py --stage DIR   copies the published files to DIR (for a Cloudflare deploy, when Tim asks)

Edit EXCLUDE here, then run --write and commit _config.yml and .assetsignore with it.
Jekyll also skips every path part that starts with "_" or "." by itself: a RUNTIME folder whose name starts with "_"
must be added to INCLUDE (e.g. "lessons/_pp" if a pilot folder ever goes live)."""
import fnmatch, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# build sources, handoff notes, old site, Form-only assets that never served the site
EXCLUDE = [
    'handoff', 'old', 'lessons/_kit', 'node_modules', '.github',
    'lessons/tests/*/img',
    # Google Form cut-outs (Tim, 4 Dec): kept on GitHub, read from RAW_BASE by the Forms builder and the paper player
    'lessons/tests/*/paper',
    # weekly quizzes (Tim, 13 Dec): the site serves one PDF per week, student and key; HTML sources and items.json stay in git
    'lessons/tests/quiz-*/*.html', 'lessons/tests/quiz-*/items.json',
    # size (Tim, 14 Dec: GitHub Pages 1 GB): nothing on the site opens these; they stay in git (Forms and tests read them there)
    #  - assessment key HTML: Key slides rebuild from the student HTML twin and write the answers in red (lessons/paper/paper.js)
    #  - lesson answer-card HTML: the player opens cards.pdf (L.cards)
    'lessons/tests/*/*-key.html', 'lessons/*/cards.html',
    '*.bundle', '*.lock', 'README.md', '_config.yml', '.assetsignore', '.gitignore', '.nojekyll',
]
RAW_BASE = 'https://raw.githubusercontent.com/timjmills/awsajacademymath/main/'   # public repo: cut-outs live here
INCLUDE = []          # runtime paths that start with "_" (Jekyll would skip them)

LIMITS = {
    'cloudflare': {'files': 19000, 'file_bytes': 25 * 1024 * 1024},
    'github-pages': {'bytes': 1_000_000_000, 'file_bytes': 100 * 1000 * 1000},
}


def excluded(path):
    parts = path.split('/')
    for pat in EXCLUDE:
        n = pat.count('/') + 1
        for i in range(1, len(parts) + 1):
            if i >= n and fnmatch.fnmatch('/'.join(parts[:i]), pat) and pat.count('/') == '/'.join(parts[:i]).count('/'):
                return True
            if '/' not in pat and fnmatch.fnmatch(parts[i - 1], pat):
                return True
    return False


def published():
    files = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    return [f for f in files if f and not excluded(f) and os.path.isfile(os.path.join(ROOT, f))]


def write():
    yml = ['# GitHub Pages (Jekyll). Made by lessons/_kit/publish.py --write: edit EXCLUDE there, not here.',
           '# The site is plain HTML: Jekyll only copies it. Folders starting with "_" or "." are skipped by Jekyll.',
           'exclude:'] + [f'  - "{p}"' for p in EXCLUDE]
    if INCLUDE:
        yml += ['include:'] + [f'  - "{p}"' for p in INCLUDE]
    open(os.path.join(ROOT, '_config.yml'), 'w').write('\n'.join(yml) + '\n')
    ign = ['# Cloudflare Workers static assets. Made by lessons/_kit/publish.py --write: edit EXCLUDE there, not here.']
    ign += [p.rstrip('/') + ('/' if '.' not in p.split('/')[-1] or p.endswith(('img', 'paper')) else '') for p in EXCLUDE]
    # Jekyll's own skip rule, so both hosts publish the same files
    ign += ['_*/', '**/_*/', '.*'] + [f'!{p}/' for p in INCLUDE]
    open(os.path.join(ROOT, '.assetsignore'), 'w').write('\n'.join(ign) + '\n')
    print('wrote _config.yml and .assetsignore')


def check():
    files = [f for f in published() if not any(p.startswith(('_', '.')) for p in f.split('/')[:-1])
             or any(f.startswith(i + '/') for i in INCLUDE)]
    sizes = {f: os.path.getsize(os.path.join(ROOT, f)) for f in files}
    total, big = sum(sizes.values()), max(sizes.items(), key=lambda x: x[1])
    ok = True
    print(f'published: {len(files)} files, {total / 1e6:.1f} MB; largest {big[0]} {big[1] / 1e6:.1f} MB')
    c, g = LIMITS['cloudflare'], LIMITS['github-pages']
    r = len(files) <= c['files'] and big[1] <= c['file_bytes']
    print(f"cloudflare: {len(files)} of {c['files']} files, largest under 25 MiB: {'OK' if r else 'OVER'}"); ok &= r
    r = total <= g['bytes'] and big[1] <= g['file_bytes']
    print(f"github pages: {total / 1e9:.3f} of 1.000 GB: {'OK' if r else 'OVER'}"); ok &= r
    return ok


def stage(dest):
    for f in published():
        d = os.path.join(dest, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(os.path.join(ROOT, f), d)
    print('staged', dest)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--write' in a: write()
    if '--stage' in a: stage(a[a.index('--stage') + 1])
    if '--check' in a or not a: sys.exit(0 if check() else 1)
