#!/usr/bin/env python3
"""One list of what the live site leaves out, for BOTH hosts (Tim, 4 Dec: the site must work on GitHub Pages
and on Cloudflare; work and pushes stay on GitHub, nothing is deployed from here).

  python3 lessons/_kit/publish.py --write   writes _config.yml (GitHub Pages / Jekyll) and .assetsignore (Cloudflare)
  python3 lessons/_kit/publish.py --check   counts the published files against both hosts' limits (exit 1 if over)
  python3 lessons/_kit/publish.py --stage DIR   copies the published files to DIR
  python3 lessons/_kit/publish.py --stage DIR --compress   the same, with the lesson data packed (compress_lessons.py): what
      .github/workflows/pages.yml sends to GitHub Pages once Settings > Pages > Source is "GitHub Actions"

Edit EXCLUDE here, then run --write and commit _config.yml and .assetsignore with it.
--write also rebuilds lessons/bundles/ (one file per lesson from the per-lesson papers, guide3, res and paper_matches
files, which the site does not publish): after a builder changes those files, run --write and commit lessons/bundles/.
--check fails while lessons/bundles/ is out of date.
--check and --stage fail while a file holds the marks of an unfinished git join (<<<<<<<, >>>>>>>).
home/calendar.js (the school calendar for the stand-alone strand pages) is made from index.html by
lessons/_kit/build_calendar.js (Node + Playwright): --write runs it when the pacing calendar changed, and --check fails
while home/calendar.js was made from another calendar.
home/xp_index.json (the lessons with Extra Practice) is made from the lesson folders by lessons/_kit/build_xp_index.py:
--write refreshes it and --check fails while it is stale.
home/search_index.json (the search box) is made from the lessons, the calendar, the word bank and the tools by
lessons/_kit/build_search.py, in the same way.
Jekyll also skips every path part that starts with "_" or "." by itself: a RUNTIME folder whose name starts with "_"
must be added to INCLUDE (e.g. "lessons/_pp" if a pilot folder ever goes live)."""
import fnmatch, json, os, posixpath, re, shutil, struct, subprocess, sys, zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# January 3 PD pictures that no page shows (older versions, 16 MB; 22 Dec): they stay in git. --check fails if a PD page uses one
# again: take it off this list then, and run --write.
PD_UNUSED = [
    '_cap_example.js.txt', 'deck-echo.png', 'deck-feedback.png', 'deck-g3.png', 'deck-ido.png', 'deck-magic.png',
    'deck-progress-design.png', 'deck-progress-live.png', 'deck-progress-make.png', 'deck-progress.png', 'deck-stations.png',
    'deck-steps.png', 'deck-support.png', 'deck-wedo.png', 'int.png', 'journey-k-before-after.png', 'print.png',
    'v2-guides.png', 'wb-best.png', 'wb-echo.png', 'wb-feedback.png', 'wb-g1w15.png', 'wb-grade1.png', 'wb-ido.png',
    'wb-int.png', 'wb-magic.png', 'wb-more.png', 'wb-myclass.png', 'wb-pdfview.png', 'wb-player.png', 'wb-print.png',
    'wb-progress-design.png', 'wb-res.png', 'wb-sheet1.png', 'wb-sheet2.png', 'wb-sitefb.png', 'wb-steps-menu.png',
    'wb-steps.png', 'wb-support.png', 'wb-timer.png', 'wb-today.png',
]

# build sources, handoff notes, old site, Form-only assets that never served the site
EXCLUDE = [
    'handoff', 'old', 'lessons/_kit', 'node_modules', '.github',
    'lessons/tests/*/img',
    # Google Form cut-outs (Tim, 4 Dec): kept on GitHub, read from RAW_BASE by the Forms builder and the paper player
    'lessons/tests/*/paper',
    # per-lesson data: the site serves one file per lesson from lessons/bundles/ instead (10 files become 1) (Tim, 13 Dec, file limit;
    # made by bundle() below, read through lessons/player/databundles.js). The per-lesson files stay on GitHub.
    'lessons/papers/pk-*', 'lessons/papers/k-*', 'lessons/papers/g[1-5]-*',
    'lessons/guide3', 'lessons/player/res', 'lessons/player/paper_matches', 'lessons/steps-write',
    # build scripts, tests, notes and review pages nothing on the site links to (Tim, 13 Dec)
    '*.py', '*_test.js', 'lessons/HANDOFF.md', 'lessons/player/PROBSTEPS.md', 'lessons/tests/FORM_REPHRASED.md',
    'tracker/DEPLOY.md', 'tracker/test', 'lessons/draft-check.html', 'lessons/player/xpsheet_preview.html', 'lessons/tests/pilot.html',
    # weekly quizzes (Tim, 13 Dec): the site serves one PDF per week, student and key; HTML sources and items.json stay in git
    # (since 23 Dec one packed file per quiz folder has both, lessons/bundles/quiz-*.z, so the quizzes open on the board)
    'lessons/tests/quiz-*/*.html', 'lessons/tests/quiz-*/items.json',
    # the steps and tools of assessment questions (build_assess_help.py): served packed, lessons/bundles/help-*.z
    'lessons/tests/help',
    # size (Tim, 14 Dec: GitHub Pages 1 GB): nothing on the site opens these; they stay in git (Forms and tests read them there)
    #  - assessment key HTML: Key slides rebuild from the student HTML twin and write the answers in red (lessons/paper/paper.js)
    #  - lesson answer-card HTML: the player opens cards.pdf (L.cards)
    'lessons/tests/*/*-key.html', 'lessons/*/cards.html',
    *('pd/jan3/img/' + n for n in PD_UNUSED),
    # screenshots of a feedback button test (Tim, 27 Dec, 4 MB): no page uses them; they stay in git
    '8805',
    '*.bundle', '*.lock', 'README.md', '_config.yml', '.assetsignore', '.gitignore', '.nojekyll',
]
RAW_BASE = 'https://raw.githubusercontent.com/timjmills/awsajacademymath/main/'   # public repo: cut-outs live here
INCLUDE = []          # runtime paths that start with "_" (Jekyll would skip them)

# True since 23 Dec: Settings > Pages > Source is "GitHub Actions" (set False if it goes back to "Deploy from a branch");
# then --check measures the packed copy that .github/workflows/pages.yml sends (handoff/SITE_SIZE_OPTION3.md).
PAGES_PACKED = True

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


# per-lesson data folders served as ONE file per lesson (lessons/bundles/<slug>.z, deflated): (folder, how a lesson's files sit in it, bundle folder)
BUNDLES = [('lessons/papers', 'dir', 'papers'), ('lessons/guide3', 'file', 'guide3'),
           ('lessons/player/res', 'file', 'res'), ('lessons/player/paper_matches', 'file', 'paper_matches'),
           ('lessons/steps-write', 'file', 'steps-write')]
BUNDLE_DIR = 'lessons/bundles'
GRADE_RE = re.compile(r'^(pk|k|g[1-5])-')


def bundle_files():
    """{path under lessons/bundles: JSON text} from the per-lesson files git tracks: one file per lesson,
    {"papers/<kind>": ..., "guide3": ..., "res": ..., "paper_matches": ...,
    "steps-write": ...} (only the parts the lesson has)."""
    tracked = subprocess.run(['git', 'ls-files'] + [b[0] for b in BUNDLES], cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.split('\n')
    out = {}
    for folder, how, name in BUNDLES:
        for f in tracked:
            if not f.startswith(folder + '/') or not f.endswith('.json') or not os.path.isfile(os.path.join(ROOT, f)):
                continue
            rest = f[len(folder) + 1:].split('/')
            if how == 'dir' and len(rest) == 2:
                slug, key = rest[0], name + '/' + rest[1][:-5]
            elif how == 'file' and len(rest) == 1:
                slug, key = rest[0][:-5], name
            else:
                continue
            if GRADE_RE.match(slug):
                out.setdefault(slug + '.z', {})[key] = json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
    # the assessments: the help of each folder's questions, and each weekly quiz folder's question list and pages (Tim, 23 Dec)
    for f in subprocess.run(['git', 'ls-files', 'lessons/tests'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n'):
        m = re.match(r'^lessons/tests/(?:help/([^/]+)\.json|(quiz-[^/]+)/(items\.json|[^/]+\.html))$', f)
        if not m or f.endswith('-key.html') or not os.path.isfile(os.path.join(ROOT, f)):
            continue
        with open(os.path.join(ROOT, f), encoding='utf-8') as h:
            if m[1]:
                out['help-' + m[1] + '.z'] = {'help': json.load(h)}
            else:
                out.setdefault(m[2] + '.z', {})[m[3]] = json.load(h) if f.endswith('.json') else h.read()
    # the homework's quick facts come from its grade's fluency ladder (0.5 MB). A lesson shows its homework as its last part
    # (lessons/player/homework.js), so its own level of the ladder goes in its file: no lesson downloads the whole ladder.
    # The level is chosen as in lessons/paper/paper.js applyFluency
    from build_classgrade import borrowed
    borrow = borrowed()
    ladders = {}
    for k, v in out.items():
        p = (v.get('papers/homework-core') or {}).get('paper') or {}
        g = str(p.get('grade') or '').upper()
        cg = borrow.get(k[:-2])                          # borrowed by one other grade's calendar: that grade's facts
        if isinstance(cg, str) and g:
            g = cg; p = dict(p, fluency=None, fluency_week=0)
        if g not in ladders:
            f = os.path.join(ROOT, 'lessons/papers/fluency', g + '.json')
            ladders[g] = json.load(open(f, encoding='utf-8')) if g and os.path.isfile(f) else None
        lad, slug = ladders[g], k[:-2]
        if not lad or not lad.get('levels') or (p.get('fluency') or {}).get('ladder'):
            continue
        own = int((p.get('fluency') or {}).get('level') or (lad.get('lessons') or {}).get(slug) or -(-int(p.get('fluency_week') or 0) // 2))
        if not own:
            continue
        n = len(lad['levels'])
        own = max(1, min(n, own))
        v['papers/fluency-row'] = {'grade': lad.get('grade') or g, 'max': n, 'level': own, 'swap': bool(lad.get('skill_info')),
                                   'row': lad['levels'][own - 1]}
    # stored deflated (Tim, 14 Dec: GitHub Pages' 1 GB limit): "AWZ1", the JSON's byte length (4 bytes, little-endian),
    # then raw deflate; lessons/player/databundles.js reads it
    res = {}
    for k, v in sorted(out.items()):
        raw = json.dumps(dict(sorted(v.items())), ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        c = zlib.compressobj(9, zlib.DEFLATED, -15)
        res[k] = b'AWZ1' + struct.pack('<I', len(raw)) + c.compress(raw) + c.flush()
    return res


def bundle(write=True):
    """Write lessons/bundles/ (write=True) or list what is out of date (write=False)."""
    want, stale = bundle_files(), []
    have = set()
    for dp, _, fs in os.walk(os.path.join(ROOT, BUNDLE_DIR)):
        have |= {os.path.relpath(os.path.join(dp, x), os.path.join(ROOT, BUNDLE_DIR)).replace(os.sep, '/') for x in fs}
    for k, txt in want.items():
        p = os.path.join(ROOT, BUNDLE_DIR, k)
        if not os.path.isfile(p) or open(p, 'rb').read() != txt:
            stale.append(k)
            if write:
                os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(txt)
    for k in sorted(have - set(want)):
        stale.append(k)
        if write:
            os.remove(os.path.join(ROOT, BUNDLE_DIR, k))
    return stale


# Each lesson's sheet.html and extra.html carried its own copy of a big style block (about 40 KB; only 27 different
# blocks across the 1,870 pages). publish.py --write moves each into one shared file, lessons/styles/<kind>-<hash>.css,
# and links it in the same place (Tim, 14 Dec: GitHub Pages' 1 GB limit). The builders still write the style inline:
# run --write after a rebuild; --check fails while a page holds the inline copy again. Readers that copy a sheet's
# style (nav.js, shortprint.js, player.js) also read the linked file.
STYLE_DIR = 'lessons/styles'
# lesson sheet / extra pages, and the assessments' HTML twins (Tim, 14 Dec, option 2b; the paper player reads only their
# drawings, not their style)
STYLE_PAGES = re.compile(r'^lessons/(?:tests/.+/[^/]+|[^/]+/(?:sheet|extra))\.html$')
STYLE_RE = re.compile(r'<style>([^<]{4000,})</style>')
STYLE_LINK_RE = re.compile(r'<link rel="stylesheet" href="(?:\.\./)+styles/([\w.-]+\.css)" data-shared-style>')


def share_styles(write=True):
    """Move big inline style blocks of lesson sheet/extra pages into lessons/styles/ (write) or list what is out of date."""
    import hashlib
    tracked = subprocess.run(['git', 'ls-files', 'lessons'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    stale, used, want = [], set(), {}
    for f in tracked:
        m = STYLE_PAGES.match(f); p = os.path.join(ROOT, f)
        if not m or not os.path.isfile(p) or excluded(f):
            continue
        h = open(p, encoding='utf-8').read()
        used |= set(STYLE_LINK_RE.findall(h))
        kind = 'test' if f.startswith('lessons/tests/') else f.rsplit('/', 1)[1][:-5]
        pdir = f.rsplit('/', 1)[0]
        up = '../' * (f.count('/') - 1)                       # from the page's folder back to lessons/
        def rebase(u):                                        # a url() relative to the page, made relative to lessons/styles
            v = u.group(2)
            if re.match(r'^(?:[a-z]+:|/|#)', v, re.I):
                return u.group(0)
            return f"url({u.group(1)}{posixpath.relpath(posixpath.normpath(posixpath.join(pdir, v)), STYLE_DIR)}{u.group(1)})"
        def link(mm):
            css = re.sub(r'url\((["\']?)([^)"\']+)\1\)', rebase, mm.group(1))
            name = f'{kind}-{hashlib.sha1(css.encode("utf-8")).hexdigest()[:10]}.css'
            want[name] = css; used.add(name)
            return f'<link rel="stylesheet" href="{up}styles/{name}" data-shared-style>'
        h2 = STYLE_RE.sub(link, h)
        if h2 != h:
            stale.append(f)
            if write:
                open(p, 'w', encoding='utf-8').write(h2)
    d = os.path.join(ROOT, STYLE_DIR)
    for name, css in want.items():
        q = os.path.join(d, name)
        if not os.path.isfile(q) or open(q, encoding='utf-8').read() != css:
            if write:
                os.makedirs(d, exist_ok=True); open(q, 'w', encoding='utf-8').write(css)
    have = set(os.listdir(d)) if os.path.isdir(d) else set()
    for name in sorted(used - have - set(want)):
        stale.append(STYLE_DIR + '/' + name + ' (missing)')
    for name in sorted(have - used):
        stale.append(STYLE_DIR + '/' + name + ' (not used)')
        if write:
            os.remove(os.path.join(d, name))
    return stale


CALENDAR = 'home/calendar.js'


def calendar_fresh():
    """True when home/calendar.js was made from index.html's pacing calendar: its "src" is the sha1 of
    JSON.stringify(PACING.weekDates) + JSON.stringify(PACING.grades), as lessons/_kit/build_calendar.js computes it."""
    import base64, gzip, hashlib
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<script id="__data"[^>]*>([\s\S]*?)</script>', s)
    P = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))['PACING']
    d = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    src = hashlib.sha1((d(P['weekDates']) + d(P['grades'])).encode('utf-8')).hexdigest()
    try:
        have = re.search(r'"src":"([0-9a-f]{40})"', open(os.path.join(ROOT, CALENDAR), encoding='utf-8').read())
    except OSError:
        have = None
    return bool(have) and have.group(1) == src


def published():
    files = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    # folders starting with "_" or "." are not published (Jekyll's rule; .assetsignore says the same)
    hidden = lambda f: any(p.startswith(('_', '.')) for p in f.split('/')[:-1]) and not any(f.startswith(i + '/') for i in INCLUDE)
    return [f for f in files if f and not excluded(f) and not hidden(f) and os.path.isfile(os.path.join(ROOT, f))]


def pd_unused_shown():
    """PD_UNUSED pictures that a PD page names (they would be missing on the site)."""
    txt = ''.join(open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
                  for f in published() if f.startswith('pd') and f.endswith(('.html', '.js', '.css', '.json')))
    return [n for n in PD_UNUSED if re.search(r'(?<![\w.-])' + re.escape(n), txt)]


def jekyll_exclude():
    """EXCLUDE as Jekyll must see it. Jekyll drops every path that STARTS with a plain exclude line, so "lessons/player/res"
    also dropped lessons/player/resbtn.js (no Resources button on GitHub Pages until 22 Dec). A folder whose name starts
    a published file's name is written as "folder/*", which drops only what is inside it."""
    files = published()
    return [p + '/*' if not re.search(r'[*?\[]', p) and any(f.startswith(p) for f in files) else p for p in EXCLUDE]


def write():
    yml = ['# GitHub Pages (Jekyll). Made by lessons/_kit/publish.py --write: edit EXCLUDE there, not here.',
           '# The site is plain HTML: Jekyll only copies it. Folders starting with "_" or "." are skipped by Jekyll.',
           'exclude:'] + [f'  - "{p}"' for p in jekyll_exclude()]
    if INCLUDE:
        yml += ['include:'] + [f'  - "{p}"' for p in INCLUDE]
    open(os.path.join(ROOT, '_config.yml'), 'w').write('\n'.join(yml) + '\n')
    ign = ['# Cloudflare Workers static assets. Made by lessons/_kit/publish.py --write: edit EXCLUDE there, not here.']
    ign += [p.rstrip('/') + ('/' if '.' not in p.split('/')[-1] or p.endswith(('img', 'paper')) else '') for p in EXCLUDE]
    # Jekyll's own skip rule, so both hosts publish the same files
    ign += ['_*/', '**/_*/', '.*'] + [f'!{p}/' for p in INCLUDE]
    open(os.path.join(ROOT, '.assetsignore'), 'w').write('\n'.join(ign) + '\n')
    print('wrote _config.yml and .assetsignore')
    n = share_styles(write=True)
    print(f'moved the style of {len(n)} sheet, extra and assessment pages to {STYLE_DIR}/' if n else f'{STYLE_DIR}/ already up to date')
    if calendar_fresh():
        print(f'{CALENDAR} already up to date')
    else:
        r = subprocess.run(['node', os.path.join(ROOT, 'lessons/_kit/build_calendar.js')], cwd=ROOT)
        if r.returncode:
            print(f'{CALENDAR}: could not rebuild it here (needs Node and Playwright): run node lessons/_kit/build_calendar.js')
    subprocess.run([sys.executable, os.path.join(ROOT, 'lessons/_kit/build_classgrade.py')], cwd=ROOT)   # from the calendar; the bundles use it
    r = subprocess.run(['node', os.path.join(ROOT, 'lessons/_kit/build_tool_names.js')], cwd=ROOT)   # every tool's name, for lessons (tk/later.js)
    if r.returncode:
        print('lessons/player/tk/names.js: could not rebuild it here (needs Node and Playwright): run node lessons/_kit/build_tool_names.js')
    n = bundle(write=True)
    print(f'wrote {len(n)} changed lesson files in {BUNDLE_DIR}/' if n else f'{BUNDLE_DIR}/ already up to date')
    import build_xp_index
    print(f'wrote {build_xp_index.OUT}' if build_xp_index.write() else f'{build_xp_index.OUT} already up to date')
    import build_search
    print(f'wrote {build_search.OUT}' if build_search.write() else f'{build_search.OUT} already up to date')


def conflict_marks():
    """The files where a git join left its marks (<<<<<<< and >>>>>>>): two versions of the page in one file, which breaks it.
    Every file git holds is read, published or not. 27 Dec: Grade 2 Understand the whole was on the site like this for 4 hours."""
    r = subprocess.run(['git', 'grep', '-lIE', r'^(<<<<<<< |>>>>>>> |\|\|\|\|\|\|\| )'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode > 1: return ['git grep could not run: ' + r.stderr.strip()[:200]]
    return r.stdout.split('\n')[:-1]


def check():
    files = published()
    sizes = {f: os.path.getsize(os.path.join(ROOT, f)) for f in files}
    total, big = sum(sizes.values()), max(sizes.items(), key=lambda x: x[1])
    ok = True
    print(f'published: {len(files)} files, {total / 1e6:.1f} MB; largest {big[0]} {big[1] / 1e6:.1f} MB')
    c, g = LIMITS['cloudflare'], LIMITS['github-pages']
    r = len(files) <= c['files'] and big[1] <= c['file_bytes']
    print(f"cloudflare: {len(files)} of {c['files']} files, largest under 25 MiB: {'OK' if r else 'OVER'}"); ok &= r
    if PAGES_PACKED:
        import compress_lessons as cl
        total += cl.saving([os.path.join(ROOT, f) for f in files if cl.PACKED_RE.match(f)])
        print(f'github pages copy, lesson data packed: {total / 1e6:.1f} MB')
    r = total <= g['bytes'] and big[1] <= g['file_bytes']
    print(f"github pages: {total / 1e9:.3f} of 1.000 GB: {'OK' if r else 'OVER'}"); ok &= r
    if r and total > 900_000_000:   # Tim, 14 Dec: compress the Guide notes in lesson pages once the site passes 900 MB
        print('WARNING: over 900 MB. ' + ('Make room: handoff/SITE_SIZE_OPTION3.md' if PAGES_PACKED else
              'Switch GitHub Pages to the packed copy: handoff/SITE_SIZE_OPTION3.md'))
    shown = pd_unused_shown()
    if shown:
        print(f"PD pictures left off the site but used on a PD page: {', '.join(shown)}. Take them off PD_UNUSED and run --write"); ok = False
    have = re.findall(r'^  - "(.*)"$', open(os.path.join(ROOT, '_config.yml'), encoding='utf-8').read(), re.M)
    r = have == jekyll_exclude() + INCLUDE
    print(f"_config.yml: {'up to date' if r else 'OUT OF DATE (GitHub Pages would skip or serve the wrong files): run publish.py --write and commit'}")
    ok &= r
    marks = conflict_marks()
    r = not marks
    print(f"conflict marks: {'none' if r else 'LEFT IN ' + str(len(marks)) + ' files: ' + ', '.join(marks[:10]) + ': join the two versions by hand, take the marks out and commit'}")
    ok &= r
    stale = share_styles(write=False)
    r = not stale
    print(f"{STYLE_DIR}: {'up to date' if r else 'OUT OF DATE (' + str(len(stale)) + ', e.g. ' + stale[0] + '): run publish.py --write and commit'}")
    ok &= r
    stale = bundle(write=False)
    r = not stale
    print(f"{BUNDLE_DIR}: {'up to date' if r else 'OUT OF DATE (' + str(len(stale)) + ' files, e.g. ' + stale[0] + '): run publish.py --write and commit'}")
    ok &= r
    r = calendar_fresh()
    print(f"{CALENDAR}: {'up to date' if r else 'OUT OF DATE (the pacing calendar in index.html changed): run node lessons/_kit/build_calendar.js (or publish.py --write) and commit'}")
    ok &= r
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'lessons/_kit/build_classgrade.py'), '--check'], cwd=ROOT).returncode == 0
    ok &= r
    import build_xp_index
    r = build_xp_index.fresh()
    print(f"{build_xp_index.OUT}: {'up to date' if r else 'OUT OF DATE (lessons gained or lost Extra Practice): run publish.py --write (or lessons/_kit/build_xp_index.py) and commit'}")
    ok &= r
    import build_search
    r = build_search.fresh()
    print(f"{build_search.OUT}: {'up to date' if r else 'OUT OF DATE (lessons, the calendar, key words, tools or fluency skills changed): run publish.py --write (or lessons/_kit/build_search.py) and commit'}")
    ok &= r
    return ok


def stage(dest):
    for f in published():
        d = os.path.join(dest, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(os.path.join(ROOT, f), d)
    print('staged', dest)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--write' in a: write()
    if '--stage' in a:
        if conflict_marks(): sys.exit('conflict marks left in: ' + ', '.join(conflict_marks()[:10]))      # the live site keeps its last good version
        stage(a[a.index('--stage') + 1])
        if '--compress' in a:
            import compress_lessons
            compress_lessons.compress_dir(a[a.index('--stage') + 1])
    if '--check' in a or not a: sys.exit(0 if check() else 1)
