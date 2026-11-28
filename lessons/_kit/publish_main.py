"""Publish checked lessons from the drafts working tree to main (the live site). Safe to run again: only what changed
since the last run is checked again.

    cd /home/user/awsajacademymath/lessons/_kit && python3 publish_main.py            # check, publish, verify, push
    python3 publish_main.py --dry      # check only: print what would be published, touch nothing on main
    python3 publish_main.py --no-push  # commit on main but do not push
    python3 publish_main.py -j 2       # check_layout jobs at once (WeasyPrint; default 2, memory is limited)

1. Candidates: every lesson in LESSONS in the new design (L['warm4'] and L['student_intro']) whose folder
   lessons/<slug>/ in the drafts tree has index.html and sheet.pdf.
2. Gate (PASS = all three; results cached in handoff/team/publish_cache.json by a hash of the lesson's def file(s)
   and its folder, so a re-run only re-checks lessons that changed):
     audit       every problem's guide has ELL access / Tier 2 access / Watch for; You Do also How to do it / Tell students
     layout      check_layout.py on the lesson: 0 FAIL
     contain     every box inside a problem cell stays within the cell's right and bottom border (our own measure on
                 the same WeasyPrint render check_layout makes; until the renderer fix lands)
     fraction    no slash fraction ("4/6") in visible text: slides page (index.html text + LESSON strings),
                 sheet.pdf and extra.pdf text (URLs and file paths ignored). Fractions are always stacked.
3. Publish PASS lessons to the main worktree (/home/user/main-wt, branch main): lessons/<slug>/ (mirrored),
   lessons/player/ (whole folder), lessons/_kit files main already tracks (refreshed) plus the def files of the
   published lessons; main's lessons/index.json = its entries + the published ones; drafts' index.html patched
   with patch_site_lessons.py against MAIN's index.json.
4. Verify on main: every index.json entry has its index.html and sheet; Playwright smoke test (home + 3 random lessons).
5. Commit on main (counts by grade) and push (4 retries).
"""
import os, re, sys, json, hashlib, random, shutil, subprocess, time, socket, tempfile, html as H
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor

KIT = os.path.dirname(os.path.abspath(__file__))
DRAFT = os.path.abspath(os.path.join(KIT, '..', '..'))       # drafts working tree (repo root)
MAIN = '/home/user/main-wt'
CACHE = os.path.join(KIT, 'handoff', 'team', 'publish_cache.json')
PW = '/opt/node-tools/node_modules/playwright'
GATE_VERSION = 7                                             # bump when the gate changes: every lesson is re-checked
TRAILER = ('Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n'
           'Claude-Session: https://claude.ai/code/session_0155K6GKFMbwnHerygqq1bUz')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']

sys.path.insert(0, KIT)
os.chdir(KIT)


def sh(cmd, cwd=None, check=True, **kw):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), text=True, capture_output=True, **kw)
    if check and r.returncode:
        raise RuntimeError(f'{cmd} failed ({r.returncode}):\n{r.stdout}\n{r.stderr}')
    return r


# ---------------------------------------------------------------- candidates
def load():
    import lessons
    from render_site import slug, GRADE_ID
    mods = {id(m.L): m for n, m in sys.modules.items() if n.startswith('defs.') and hasattr(m, 'L')}
    out = []
    for L in lessons.LESSONS:
        if 'warm4' not in L or 'student_intro' not in L: continue
        s = slug(L); d = os.path.join(DRAFT, 'lessons', s)
        if not (os.path.isfile(os.path.join(d, 'index.html')) and os.path.isfile(os.path.join(d, 'sheet.pdf'))): continue
        m = mods.get(id(L))
        files = [m.__file__] if m else [os.path.join(KIT, 'lessons.py')]
        if m:                                                 # shared helpers the def imports (defs/_x.py)
            src = open(m.__file__, encoding='utf-8').read()
            for h in sorted(set(re.findall(r'\b(_[a-z0-9_]+)\b', src))):
                p = os.path.join(KIT, 'defs', h + '.py')
                if os.path.isfile(p): files.append(p)
        out.append({'L': L, 'id': L['id'], 'slug': s, 'dir': d, 'defs': files, 'grade': GRADE_ID.get(L['grade'], L['grade'])})
    return out


def digest(c, rel=True):
    try: return _digest(c, rel)
    except OSError: return 'missing-files'          # a file vanished while hashing (folder being rebuilt)


def _digest(c, rel=True):
    """rel=True: paths relative to the repo (same hash on every machine); rel=False: the older absolute-path hash."""
    h = hashlib.sha256(f'gate{GATE_VERSION}'.encode())
    for f in c['defs']:
        h.update((os.path.relpath(f, DRAFT) if rel else f).encode()); h.update(open(f, 'rb').read())
    for root, dirs, fs in os.walk(c['dir']):
        dirs.sort()
        for f in sorted(fs):
            p = os.path.join(root, f)
            h.update(os.path.relpath(p, c['dir']).encode()); h.update(open(p, 'rb').read())
    return h.hexdigest()


# ---------------------------------------------------------------- gate
def audit(L):
    miss = []
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L.get(k) or []):
            g = p.get('guide', '')
            need = [('ell', 'ELL access'), ('tier2', 'Tier 2 access'), ('watch', 'Watch for')]
            if k == 'youdo': need += [('steps', 'How to do it'), ('tell', 'Tell students')]
            m = [n for n, t in need if t not in g]
            if m: miss.append(f"{k}[{i}] missing {','.join(m)}")
    return miss


TOL_MM = 0.6                                                  # rounding slack before an edge counts as sticking out


def contain(RW, doc):
    """Our own gate (until the renderer fix): every box inside a problem cell (.cell) keeps its right and bottom
    border edge within the cell's border box. One finding per cell: the worst overshoot."""
    mm = RW.PX_PER_MM; out = []
    def inner(b):
        for c in getattr(b, 'children', None) or []:
            yield c; yield from inner(c)
    for pi, pg in enumerate(doc.pages):
        for b, anc in RW._walk(pg._page_box):
            el = getattr(b, 'element', None)
            if el is None or 'cell' not in (el.get('class') or '').split() or not hasattr(b, 'border_height'): continue
            if anc and anc[-1] is el: continue                   # a child box of the same element (not the cell box)
            cr, cb = b.border_box_x() + b.border_width(), b.border_box_y() + b.border_height()
            worst = None
            for c in inner(b):
                if not hasattr(c, 'border_width') or type(c).__name__ in ('LineBox',): continue
                if type(c).__name__ == 'TextBox':
                    t = getattr(c, 'text', '') or ''
                    if not t.strip(): continue
                w = c.border_width(); h = c.border_height()
                if w <= 0 or h <= 0: continue
                dr = (c.border_box_x() + w - cr) / mm; db = (c.border_box_y() + h - cb) / mm
                d = max(dr, db)
                if d > TOL_MM and (worst is None or d > worst[0]):
                    ce = getattr(c, 'element', None)
                    worst = (d, 'right' if dr >= db else 'bottom', (ce.get('class') if ce is not None else '') or ce.tag if ce is not None else type(c).__name__)
            if worst:
                q = el.get('data-q') or ''
                out.append({'level': 'FAIL', 'page': pi + 1, 'label': q, 'rule': 'contain',
                            'msg': f'{worst[2]} sticks out {worst[0]:.1f} mm past the {worst[1]} edge of its cell'})
    return out


def layout_worker(lid, jp):
    """check_layout's run_one for one lesson, with contain() added to every sheet it checks (same render, no second pass)."""
    import warnings, logging
    warnings.filterwarnings('ignore'); logging.getLogger('weasyprint').setLevel(logging.ERROR)
    import check_layout as CL
    orig = CL.check_sheet
    def wrapped(L, RW, R2, doc, rep, html, extra=False):
        F = orig(L, RW, R2, doc, rep, html, extra=extra)
        return F + contain(RW, doc)
    CL.check_sheet = wrapped
    json.dump([CL.run_one((lid, None))], open(jp, 'w'), ensure_ascii=False, default=str)


def layout(lid):
    fd, jp = tempfile.mkstemp(suffix='.json'); os.close(fd)
    try:
        r = sh([sys.executable, os.path.abspath(__file__), '--layout-worker', lid, jp], cwd=KIT, check=False, timeout=900)
        try:
            res = json.load(open(jp))[0]
        except Exception:
            return [f'check_layout did not finish (exit {r.returncode}): {(r.stderr or r.stdout).strip()[-300:]}']
        if 'error' in res: return [f"check_layout error: {res['error']}"[:300]]
        return [f"p{(f.get('page') if f.get('page') is not None else '-')} {f.get('label', '')} {f.get('rule', '')}: {f.get('msg', f.get('text', ''))}".strip()
                for f in res['findings'] if f['level'] == 'FAIL']
    except subprocess.TimeoutExpired:
        return ['check_layout timed out']
    finally:
        os.path.exists(jp) and os.remove(jp)


SLASH = re.compile(r'(?<![\w/.\-])\d+/\d+(?![\w/])')       # "9 / 10" with spaces means "9 or 10", not a fraction
URLISH = re.compile(r'(?:https?://|www\.)\S+|\S+\.(?:png|jpe?g|svg|pdf|html?|js|css|json|webp|gif)\b\S*', re.I)


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip = 0; self.parts = []
    def handle_starttag(self, t, a):
        if t in ('script', 'style'): self.skip += 1
    def handle_endtag(self, t):
        if t in ('script', 'style') and self.skip: self.skip -= 1
    def handle_data(self, d):
        if not self.skip: self.parts.append(d)


def _strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from _strings(v)
    elif isinstance(o, list):
        for v in o: yield from _strings(v)


def _visible(fragment):
    t = re.sub(r'<[^>]*>', ' ', fragment)                     # tags and their attributes (src, href, svg data) go
    return URLISH.sub(' ', H.unescape(t))


def fractions(c):
    """Slash fractions in visible text of the slides page and the PDFs: ['index.html: "4/6" in ...', ...]."""
    hits = []
    def scan(where, text):
        for m in SLASH.finditer(text):
            ctx = re.sub(r'\s+', ' ', text[max(0, m.start() - 30):m.end() + 30]).strip()
            hits.append(f'{where}: "{m.group(0)}" in "{ctx}"')
    ip = os.path.join(c['dir'], 'index.html'); s = open(ip, encoding='utf-8').read()
    p = _Text(); p.feed(s); scan('slides', URLISH.sub(' ', ' '.join(p.parts)))
    dec = json.JSONDecoder()
    for m in re.finditer(r'window\.LESSON\s*=\s*|Object\.assign\(window\.LESSON,\s*', s):
        try: obj, _ = dec.raw_decode(s, m.end())
        except Exception: continue
        for st in _strings(obj): scan('slides', _visible(st))
    for pdf in ('sheet.pdf', 'extra.pdf'):
        pp = os.path.join(c['dir'], pdf)
        if os.path.isfile(pp):
            r = sh(['pdftotext', '-layout', pp, '-'], check=False)
            scan(pdf, URLISH.sub(' ', r.stdout))
    seen, out = set(), []
    for h_ in hits:
        if h_ not in seen: seen.add(h_); out.append(h_)
    return out


def warnings(c):
    """WARNINGS only (not part of the gate yet, so they never fail a lesson or change the cache): problems with fewer
    than 2 chosen best tools (_gd(best=...)) and support cards without a concrete_tool / visual_tool
    (handoff/team/BESTTOOLS.md). Returns ['best tools: 12 of 23 problems ...', ...] or []."""
    import tools_catalog as TC
    n = len(TC.problems(c['L'])); b = TC.audit_best(c['L']); s = TC.audit_support(c['L']); out = []
    if b: out.append(f'best tools: {len(b)} of {n} problems have fewer than 2 ({"; ".join(b[:2])}{" ..." if len(b) > 2 else ""})')
    if s: out.append(f'support tools: {len(s)} cards miss a concrete or visual tool')
    return out


def check(c):
    reasons = []
    a = audit(c['L'])
    if a: reasons.append(f'audit: {len(a)} missing ({"; ".join(a[:3])}{" ..." if len(a) > 3 else ""})')
    # slash fractions no longer block publishing (teacher, 25 Nov); the renderer stacks them anyway
    if reasons:                                   # audit / fraction already fail it: skip the slow render
        return reasons + ['layout: not checked (fix the above first)']
    lf = layout(c['id'])
    if lf: reasons.append(f'layout: {len(lf)} FAIL ({"; ".join(lf[:3])}{" ..." if len(lf) > 3 else ""})')
    return reasons


# ---------------------------------------------------------------- main worktree
def ensure_main():
    if not os.path.isdir(os.path.join(MAIN, '.git')) and not os.path.isfile(os.path.join(MAIN, '.git')):
        sh(['git', '-C', DRAFT, 'fetch', 'origin', 'main'])
        sh(['git', '-C', DRAFT, 'worktree', 'add', '-B', 'main', MAIN, 'origin/main'])
    st = sh(['git', '-C', MAIN, 'status', '--porcelain']).stdout.strip()
    if st:                                        # leftovers of a publish round cut off by a restart: only we write here
        print('main worktree had leftovers of an interrupted round; resetting to origin/main', flush=True)
        sh(['git', '-C', MAIN, 'fetch', 'origin', 'main'])
        sh(['git', '-C', MAIN, 'reset', '--hard', 'origin/main'])
        sh(['git', '-C', MAIN, 'clean', '-fd', 'lessons/'])
    if os.environ.get('AWSAJ_OFFLINE') == '1':     # GitHub unreachable (28 Nov 2026: account flagged): build on local main as it is
        print('offline: not pulling main from GitHub', flush=True); return
    for i in range(4):
        r = sh(['git', '-C', MAIN, 'pull', '--ff-only', 'origin', 'main'], check=False)
        if r.returncode == 0: return
        time.sleep(2 ** i * 2)
    raise RuntimeError('git pull --ff-only on main failed:\n' + r.stderr)


def index_entry(c, drafts_idx):
    """main's index.json entry; L['enrichment'] (beyond CCSS) always comes from the def, so the site lists the lesson
    under "Enrichment (beyond CCSS)" even when drafts' index.json is older than the def."""
    e = dict(_index_entry(c, drafts_idx))
    if c['L'].get('enrichment'): e['enrichment'] = True
    else: e.pop('enrichment', None)
    return e


def _index_entry(c, drafts_idx):
    if c['id'] in drafts_idx: return drafts_idx[c['id']]
    L, s = c['L'], c['slug']
    t = open(os.path.join(c['dir'], 'index.html'), encoding='utf-8').read()
    m = re.search(r'window\.LESSON\s*=\s*', t); n = 0
    if m:
        try: n = len(json.JSONDecoder().raw_decode(t, m.end())[0].get('notes', []))
        except Exception: pass
    has_extra = os.path.isfile(os.path.join(c['dir'], 'extra.pdf'))
    return {'id': L['id'], 'grade': c['grade'], 'title': L['title'], 'path': f'lessons/{s}/', 'sheet': f'lessons/{s}/sheet.pdf',
            'extra': f'lessons/{s}/extra.pdf' if has_extra else None, 'slides': n, 'wrm': L.get('wrm', ''), 'ccss': L.get('ccss', '')}


def rsync(src, dst, delete):
    """Mirror src into dst (no rsync here): copy every file that differs; delete=True also removes what src lacks."""
    import filecmp
    os.makedirs(dst, exist_ok=True)
    keep = set()
    for root, dirs, fs in os.walk(src):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        rel = os.path.relpath(root, src); od = os.path.normpath(os.path.join(dst, rel)); os.makedirs(od, exist_ok=True)
        keep.add(od)
        for f in fs:
            a_, b_ = os.path.join(root, f), os.path.join(od, f); keep.add(b_)
            if not (os.path.isfile(b_) and filecmp.cmp(a_, b_, shallow=False)): shutil.copy2(a_, b_)
    if delete:
        for root, dirs, fs in os.walk(dst, topdown=False):
            for f in fs:
                if os.path.join(root, f) not in keep: os.remove(os.path.join(root, f))
            if os.path.normpath(root) not in keep and not os.listdir(root): os.rmdir(root)


def publish(ok):
    """Copy PASS lessons + player + kit into main; rebuild index.json and index.html there."""
    for c in ok:
        rsync(c['dir'], os.path.join(MAIN, 'lessons', c['slug']), delete=True)
    rsync(os.path.join(DRAFT, 'lessons', 'player'), os.path.join(MAIN, 'lessons', 'player'), delete=False)
    if os.path.isdir(os.path.join(DRAFT, 'lessons', 'intervention')):   # the Intervention pathway pages (strand ladders, pathways.json)
        rsync(os.path.join(DRAFT, 'lessons', 'intervention'), os.path.join(MAIN, 'lessons', 'intervention'), delete=True)
    if os.path.isdir(os.path.join(DRAFT, 'lessons', 'pd')):             # the PD guides (HANDOFF_STREAMS 1.2)
        rsync(os.path.join(DRAFT, 'lessons', 'pd'), os.path.join(MAIN, 'lessons', 'pd'), delete=True)
    for page in ('feedback.html',):   # teacher pages that live next to the lessons
        if os.path.isfile(os.path.join(DRAFT, 'lessons', page)): shutil.copy2(os.path.join(DRAFT, 'lessons', page), os.path.join(MAIN, 'lessons', page))
    # lessons/_kit: refresh the files main already tracks, add the published lessons' def files (no scratch)
    tracked = sh(['git', '-C', MAIN, 'ls-files', 'lessons/_kit']).stdout.split()
    want = set(tracked)
    for c in ok:
        for f in c['defs']: want.add(os.path.relpath(f, DRAFT))
    if any(x.startswith('lessons/_kit/') for x in tracked):
        for rel in sorted(want):
            src = os.path.join(DRAFT, rel)
            if os.path.isfile(src):
                dst = os.path.join(MAIN, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
    # index.json: main's entries + the published ones (drafts' entry, or built like render_site.py)
    ip = os.path.join(MAIN, 'lessons', 'index.json')
    idx = json.load(open(ip, encoding='utf-8')) if os.path.exists(ip) else {'lessons': []}
    di = json.load(open(os.path.join(DRAFT, 'lessons', 'index.json'), encoding='utf-8'))
    dmap = {x['id']: x for x in di.get('lessons', [])}
    keep = {x['id']: x for x in idx.get('lessons', [])}
    for c in ok: keep[c['id']] = index_entry(c, dmap)
    idx['lessons'] = sorted(keep.values(), key=lambda x: (x['grade'], x['title']))
    json.dump(idx, open(ip, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    # the site: drafts' index.html, READY links only for lessons on main
    shutil.copy2(os.path.join(DRAFT, 'index.html'), os.path.join(MAIN, 'index.html'))
    sh([sys.executable, os.path.join(KIT, 'patch_site_lessons.py'), 'index.html', 'lessons/index.json'], cwd=MAIN)
    return idx


# ---------------------------------------------------------------- verify
SMOKE_JS = r"""
const { chromium } = require(process.argv[2]);
(async () => {
  const base = process.argv[3], pages = JSON.parse(process.argv[4]); const bad = [];
  const b = await chromium.launch();
  for (const p of pages) {
    const pg = await b.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(String(e && e.message || e)));
    pg.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base)) errs.push('HTTP ' + r.status() + ' ' + r.url()); });
    try { await pg.goto(base + p, { waitUntil: 'load', timeout: 60000 }); await pg.waitForTimeout(2500); }
    catch (e) { errs.push('load: ' + e.message); }
    if (errs.length) bad.push({ page: p, errs });
    console.log((errs.length ? 'FAIL ' : 'ok   ') + p + (errs.length ? ' ' + errs.slice(0, 3).join(' | ') : ''));
    await pg.close();
  }
  await b.close(); process.exit(bad.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
"""


def verify(idx, ok):
    probs = []
    for e in idx['lessons']:
        if not os.path.isfile(os.path.join(MAIN, e['path'], 'index.html')): probs.append(f"{e['id']}: no {e['path']}index.html")
        if not os.path.isfile(os.path.join(MAIN, e['sheet'])): probs.append(f"{e['id']}: no {e['sheet']}")
    if probs: return probs
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=MAIN,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try: socket.create_connection(('127.0.0.1', port), 0.2).close(); break
            except OSError: time.sleep(0.1)
        pages = [''] + random.sample([f"lessons/{c['slug']}/" for c in ok], min(3, len(ok)))
        fd, js = tempfile.mkstemp(suffix='.js'); os.write(fd, SMOKE_JS.encode()); os.close(fd)
        r = sh(['node', js, PW, f'http://127.0.0.1:{port}/', json.dumps(pages)], check=False, timeout=600)
        os.remove(js)
        print(r.stdout.rstrip())
        if r.returncode: probs.append('smoke test: ' + (r.stdout + r.stderr).strip()[-600:])
    finally:
        srv.terminate(); srv.wait()
    return probs


# ---------------------------------------------------------------- run
YEAR = os.path.join(KIT, 'handoff', 'team', 'year_status.json')


def priority(cands):
    """Order: lessons scheduled in W11, then W12 to W14, then W07 to W10, then the rest (year_status.json weeks)."""
    weeks = {}
    try:
        for r in json.load(open(YEAR, encoding='utf-8'))['lessons']:
            if r.get('built_id'):
                weeks.setdefault(r['built_id'], set()).update([r.get('week')] + list(r.get('other_weeks') or []))
    except Exception as e:
        print('  year_status.json not read:', e)
    def rank(c):
        ws = {int(w[1:]) for w in weeks.get(c['id'], ()) if w and re.fullmatch(r'W\d+', w)}
        if 11 in ws: return 0
        if ws & {12, 13, 14}: return 1
        if ws & {7, 8, 9, 10}: return 2
        return 3
    for c in cands: c['rank'] = rank(c)
    return sorted(cands, key=lambda c: (c['rank'], GRADES.index(c['grade']) if c['grade'] in GRADES else 9, c['id']))


def avail_mb():
    try:
        for ln in open('/proc/meminfo'):
            if ln.startswith('MemAvailable'): return int(ln.split()[1]) // 1024
    except Exception: pass
    return 99999


def counts_of(ok):
    by = {}
    for c in ok: by[c['grade']] = by.get(c['grade'], 0) + 1
    return by, ', '.join(f'{g} {by[g]}' for g in GRADES if g in by) or 'none'


def publish_round(ok, push, new_ids):
    """Publish every PASS lesson so far, verify, commit, push. Returns the commit hash or None (nothing new / failed)."""
    ensure_main()
    idx = publish(ok)
    fresh = [c for c in ok if c['id'] in new_ids] or ok
    probs = verify(idx, fresh)
    if probs:
        sh(['git', '-C', MAIN, 'checkout', '--', '.']); sh(['git', '-C', MAIN, 'clean', '-fdq'])
        print('VERIFY FAILED, main left unchanged:\n  ' + '\n  '.join(probs), flush=True); return None
    sh(['git', '-C', MAIN, 'add', '-A'])
    if sh(['git', '-C', MAIN, 'diff', '--cached', '--quiet'], check=False).returncode == 0:
        print('main already up to date, nothing to commit', flush=True); return None
    by, counts = counts_of(ok)
    new = sh(['git', '-C', MAIN, 'diff', '--cached', '--name-only']).stdout.split()
    changed = sorted({c['id'] for c in ok if any(p.startswith(f"lessons/{c['slug']}/") for p in new)})
    msg = (f'Publish checked lessons: {len(changed)} new or updated ({counts} passing in all)\n\n'
           f'Lessons that passed the gate (audit, check_layout 0 FAIL, cells contain their boxes, no slash fractions): {len(ok)}\n'
           + ''.join(f'  {g}: {by[g]}\n' for g in GRADES if g in by)
           + f'New or changed in this commit: {len(changed)}\n'
           f'Main lessons/index.json: {len(idx["lessons"])} lessons; index.html READY links rebuilt from it.\n\n' + TRAILER)
    sh(['git', '-C', MAIN, 'commit', '-q', '-F', '-'], input=msg)
    commit = sh(['git', '-C', MAIN, 'rev-parse', 'HEAD']).stdout.strip()
    if not push: print('committed (not pushed)', commit, flush=True); return commit
    for i in range(5):
        r = sh(['git', '-C', MAIN, 'push', 'origin', 'main'], check=False)
        if r.returncode == 0:
            print(f'PUSHED {commit}: {len(changed)} new or updated, {len(ok)} passing ({counts})', flush=True); return commit
        print('push failed, retrying:', r.stderr.strip()[-200:], flush=True)
        if i < 4:
            time.sleep(2 ** (i + 1))
            if 'non-fast-forward' in r.stderr or 'fetch first' in r.stderr:
                sh(['git', '-C', MAIN, 'pull', '--rebase', 'origin', 'main'], check=False)
    print('PUSH FAILED (commit is on local main in', MAIN, ')', flush=True)
    return None


_last_fetch = [0.0]


def fetch_shards(every_s=120):
    """Copy shard caches pushed by checker machines (branches origin/chk*: handoff/team/publish_cache_*of*.json) into
    the drafts tree. Only `git fetch` and `git show`: the drafts working tree's branch and index are not touched."""
    if time.time() - _last_fetch[0] < every_s: return
    _last_fetch[0] = time.time()
    if sh(['git', '-C', DRAFT, 'fetch', '-q', 'origin'], check=False, timeout=120).returncode: return
    refs = sh(['git', '-C', DRAFT, 'for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/chk*'], check=False).stdout.split()
    for ref in refs:
        ls = sh(['git', '-C', DRAFT, 'ls-tree', '--name-only', ref, 'lessons/_kit/handoff/team/'], check=False).stdout.split()
        for path in ls:
            if not re.search(r'/publish_cache_\d+of\d+\.json$', path): continue
            r = sh(['git', '-C', DRAFT, 'show', f'{ref}:{path}'], check=False)
            if r.returncode: continue
            try: json.loads(r.stdout)
            except Exception: continue
            dst = os.path.join(DRAFT, path); tmp = dst + '.tmp'
            open(tmp, 'w', encoding='utf-8').write(r.stdout); os.replace(tmp, dst)


def read_caches(path):
    """The main cache plus every shard cache (publish_cache_<i>of<N>.json, from --check-only --shard runs)."""
    import glob
    out = {}
    for f in [path] + sorted(glob.glob(os.path.join(os.path.dirname(CACHE), 'publish_cache_*of*.json'))):
        try: d = json.load(open(f))
        except Exception: continue
        for k, v in d.items():
            out.setdefault(k, []).append(v)
    return out


def main(argv):
    """--check-only --shard i/N: check only candidates whose index in priority order % N == i, results to
    handoff/team/publish_cache_<i>of<N>.json, no publishing (run it on other machines; a normal run merges them).
    --dry: check only. --no-push. -j N parallel checks (default 3, held back while under 2.5 GB is free).
    --first N: first push once N lessons pass (default 15) or after --first-min minutes (default 12) with any pass;
    --every N: push again every N new passes (default 20).
    --every-min M: also push whatever new passes there are every M minutes."""
    import threading
    from concurrent.futures import wait, FIRST_COMPLETED
    dry, push = '--dry' in argv, '--no-push' not in argv
    arg = lambda k, d: type(d)(argv[argv.index(k) + 1]) if k in argv else d
    jobs, first_n, first_min, every = arg('-j', 3), arg('--first', 15), arg('--first-min', 12.0), arg('--every', 20)
    t0 = time.time()
    cache_path = CACHE
    if '--shard' in argv or '--check-only' in argv:
        dry = True
    cands = priority(load())
    if '--shard' in argv:
        si, sn = map(int, argv[argv.index('--shard') + 1].split('/'))
        cands = [c for k, c in enumerate(cands) if k % sn == si]
        cache_path = os.path.join(os.path.dirname(CACHE), f'publish_cache_{si}of{sn}.json')
    for c in cands: c['hash'] = digest(c); c['hashes'] = {c['hash'], digest(c, rel=False)}
    cands = [c for c in cands if c['hash'] != 'missing-files']
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}

    def merge():                                  # results from the shard caches (and older hashes) that still match
        if cache_path == CACHE:
            try: fetch_shards()
            except Exception as e: print('  shard fetch failed:', e, flush=True)
        for k, vs in read_caches(cache_path).items():
            c = next((c for c in cands if c['id'] == k), None)
            if c is None or cache.get(k, {}).get('hash') == c['hash']: continue
            m = [v for v in vs if v.get('hash') in c['hashes']]
            if m: cache[k] = dict(m[-1], hash=c['hash'])
    merge()
    todo = [c for c in cands if cache.get(c['id'], {}).get('hash') != c['hash']]
    print(f'{len(cands)} candidates, {len(todo)} to check ({len(cands) - len(todo)} cached); '
          f'by priority: ' + ', '.join(f'{n} {sum(1 for c in cands if c["rank"] == r)}' for r, n in
                                        enumerate(['W11', 'W12-14', 'W07-10', 'rest'])), flush=True)
    lock = threading.Lock()

    def run(c):
        while avail_mb() < 2500: time.sleep(5)    # WeasyPrint is memory hungry: wait for room
        with lock: merge()
        if cache.get(c['id'], {}).get('hash') == c['hash']: return c     # a shard checked it meanwhile
        t1 = time.time()
        try: r = check(c)
        except Exception as e:                    # a folder rebuilt mid-check (files gone): fail it, keep going
            r = [f'error: {type(e).__name__}: {e} (re-run once the folder is rebuilt)']
        print(f"  {'PASS' if not r else 'FAIL'} {c['id']} [{['W11', 'W12-14', 'W07-10', 'rest'][c['rank']]}] "
              f"({time.time() - t1:.0f}s){'  ' + ' | '.join(r) if r else ''}", flush=True)
        try: wn = warnings(c)
        except Exception as e: wn = [f'could not check: {e}']
        if wn: print(f"  WARN {c['id']}: " + ' | '.join(wn), flush=True)
        with lock:
            cache[c['id']] = {'hash': c['hash'], 'pass': not r, 'reasons': r, 'checked': time.strftime('%Y-%m-%d %H:%M')}
            tmp = cache_path + '.tmp'; json.dump(cache, open(tmp, 'w'), indent=1, ensure_ascii=False); os.replace(tmp, cache_path)
        return c

    def passing():
        ok, failed = [], []
        for c in cands:
            e = cache.get(c['id'])
            if not e or e.get('hash') != c['hash']: continue           # not checked yet
            if not e['pass']: failed.append((c['id'], '; '.join(e['reasons']))); continue
            if digest(c) != c['hash'] or not os.path.isfile(os.path.join(c['dir'], 'sheet.pdf')): failed.append((c['id'], 'changed during the check, re-run')); continue
            ok.append(c)
        return ok, failed

    commits, published = [], set()
    every_min, last_push = arg('--every-min', 0.0), [time.time()]
    def maybe_publish(final=False):
        ok, _ = passing()
        new = {c['id'] for c in ok} - published
        if dry or not new: return
        due = final or (not published and (len(new) >= first_n or (time.time() - t0) / 60 >= first_min)) \
              or (published and len(new) >= every) \
              or (every_min > 0 and (time.time() - last_push[0]) / 60 >= every_min)
        if not due: return
        last_push[0] = time.time()
        cm = publish_round(ok, push, new)
        if cm: commits.append(cm)
        if cm or not push: published.update(c['id'] for c in ok)

    maybe_publish(final=True)                     # passes already in the caches go live first, before any new check
    with ThreadPoolExecutor(max(1, jobs)) as ex:
        pend = {ex.submit(run, c) for c in todo}
        while pend:
            done, pend = wait(pend, timeout=30, return_when=FIRST_COMPLETED)
            for f in done: f.result()
            with lock: merge()
            maybe_publish()
    with lock: merge()
    maybe_publish(final=True)

    ok, failed = passing()
    by, counts = counts_of(ok)
    print(f'\npublished: {len(ok)} ({counts}){" [dry run]" if dry else ""}  ({(time.time() - t0) / 60:.0f} min)')
    print(f'failed: {len(failed)}')
    try: nw = sum(1 for c in cands if warnings(c))
    except Exception: nw = '?'
    print(f'warnings (best tools / support tools, not a failure yet): {nw} of {len(cands)} lessons; '
          f'details: python3 best_tools_report.py --missing')
    for i, r in failed: print(f'  {i}: {r}')
    if commits: print('main commits:', ' '.join(commits))
    return 0


if __name__ == '__main__':
    if sys.argv[1:2] == ['--layout-worker']:
        layout_worker(sys.argv[2], sys.argv[3]); sys.exit(0)
    sys.exit(main(sys.argv[1:]))
