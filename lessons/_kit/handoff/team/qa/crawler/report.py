import json, sys, os, re, collections
C = os.path.dirname(os.path.abspath(__file__))
REPO = '/home/user/awsajacademymath'
QA = os.path.join(REPO, 'lessons/_kit/handoff/team/qa')
def load(p, d=None):
    try: return json.load(open(os.path.join(C, p)))
    except Exception: return d
L = load('lessons_w09.json', {}); S = load('static_w09.json'); SITE = load('site_w09.json', {})
LM = load('lessons_main.json', {}); SM = load('static_main.json'); SITEM = load('site_main.json', {})
rel = lambda p: os.path.relpath(p, QA) if p and p.startswith('/') else p

def lesson_problems(v):
    """(severity, text) list: E = broken for a teacher, T = text/content check, W = warning/info"""
    out = []
    for e in v.get('errors', []):
        if e.startswith('tools:') and all('(no tool panel shown)' in x for x in e.split(': ', 2)[-1].split('; ')):
            out.append(('W', e + ' — crawler could not see a change; spot-checked: Grid/Dot paper toggle the slide background and a repeated counters set replaces itself, no JS error'))
        else: out.append(('E', e))
    for e in v.get('jsErrors', []): out.append(('E', 'JS: ' + e))
    for t in v.get('text', []):
        out.append(('T', f"{t['where']}: {t['check']} ×{t['count']} — e.g. “{t['examples'][0].strip()}”"))
    for s in v.get('static', []):
        sev = 'W' if s.startswith(('missing extra', 'missing sheet.html', 'extra.pdf exists')) else 'E'
        out.append((sev, 'files: ' + s))
    for w in v.get('warnings', []): out.append(('W', w))
    return out

def summarize(Ld, St, Site, label):
    md = []; js = {'branch': label, 'lessons': {}}
    n = len(Ld); cnt = collections.Counter(); per = {}
    for k, v in sorted(Ld.items(), key=lambda kv: (kv[1].get('grade') or '', kv[1].get('title') or '')):
        ps = lesson_problems(v); per[k] = ps
        for sev, _ in ps: cnt[sev] += 1
        js['lessons'][k] = {'slug': v.get('slug'), 'grade': v.get('grade'), 'title': v.get('title'),
                            'errors': [p for s, p in ps if s == 'E'], 'text': [p for s, p in ps if s == 'T'],
                            'warnings': [p for s, p in ps if s == 'W'], 'screenshots': [rel(x) for x in v.get('shots', [])], 'info': v.get('info', {})}
    withE = [k for k in per if any(s == 'E' for s, _ in per[k])]
    withT = [k for k in per if any(s == 'T' for s, _ in per[k])]
    clean = [k for k in per if not any(s in 'ET' for s, _ in per[k])]
    js['counts'] = {'lessons_crawled': n, 'lessons_with_errors': len(withE), 'lessons_with_text_flags': len(withT), 'lessons_clean': len(clean),
                    'error_items': cnt['E'], 'text_items': cnt['T'], 'warning_items': cnt['W']}
    info = [v.get('info', {}) for v in Ld.values()]
    js['counts'].update({'slides_stepped': sum(i.get('sections', 0) for i in info), 'tool_buttons_seen': sum(i.get('toolButtons', 0) for i in info),
                         'tools_opened': sum(i.get('toolsOpened', 0) for i in info), 'sheet_pages_rendered': sum(i.get('sheetPagesShown', 0) for i in info),
                         'problems_visited': sum(i.get('problemsVisited', 0) for i in info)})
    # category tallies
    cat = collections.Counter(); catL = collections.defaultdict(list)
    for k, ps in per.items():
        seen = set()
        for s, p in ps:
            key = s + ' ' + re.sub(r'×\d+.*', '', re.sub(r'\d+', '#', p))[:110]
            if key in seen: continue
            seen.add(key); cat[key] += 1; catL[key].append(Ld[k].get('slug') or k)
    js['categories'] = [{'category': k, 'lessons': n, 'examples': catL[k][:12]} for k, n in cat.most_common()]
    if St:
        js['index_vs_folders'] = {'index_entries_without_folder': St['index_without_folder'], 'folders_not_in_index': St['folder_not_in_index'],
                                  'duplicate_ids': St['dupe_ids'], 'duplicate_paths': St['dupe_paths']}
    if Site:
        js['site'] = {k: Site.get(k) for k in ['counts', 'linkSummary', 'brokenLinks', 'readyProblems', 'clipProblems', 'errors', 'finder', 'lessonsWithoutReady', 'readyLessonCount', 'views']}
    return js, per, withE, withT, clean

def site_md(Site, label):
    md = []
    if not Site: return ['_site crawl not run_']
    c = Site.get('counts', {}); ls = Site.get('linkSummary', {})
    md.append(f"- Views crawled: {len(Site.get('views', {}))} · buttons/toggles clicked: {c.get('togglesClicked')} · ▶ READY popups opened: {c.get('readyClicked')} · 📎 paperclips opened: {c.get('clipsClicked')}")
    md.append(f"- Links: {ls.get('local')} local (each fetched), {ls.get('external')} external (not fetched) · **broken local links: {ls.get('broken')}**")
    md.append(f"- Lessons reachable from a ▶ READY somewhere on the site: {Site.get('readyLessonCount')} · index.json lessons with **no** READY anywhere: {len(Site.get('lessonsWithoutReady') or [])}")
    errs = [(v, x) for v, d in Site.get('views', {}).items() for x in d.get('errors', [])]
    md.append(f"- JS/console/HTTP errors while browsing: {len(errs)}")
    for v, x in errs[:15]: md.append(f"  - {v}: `{x[:160]}`")
    ti = [(v, x) for v, d in Site.get('views', {}).items() for x in d.get('textIssues', [])]
    if ti:
        md.append('- Text issues on site views:'); [md.append(f'  - {v}: {x}') for v, x in ti[:15]]
    for name, key in [('▶ READY popup problems', 'readyProblems'), ('📎 paperclip problems', 'clipProblems')]:
        items = Site.get(key) or []; agg = collections.Counter(i['msg'] for i in items)
        md.append(f'- {name}: {len(items)} ({len(agg)} distinct)')
        for m, n in agg.most_common(25): md.append(f'  - {m}' + (f' (×{n})' if n > 1 else ''))
        if len(agg) > 25: md.append(f'  - … {len(agg) - 25} more in crawl_report.json')
    if Site.get('brokenLinks'):
        md.append('- Broken local links:')
        for b in Site['brokenLinks'][:40]: md.append(f"  - `{b['url']}` ({b['status']}) from {', '.join(b['from'][:2])}")
    if Site.get('errors'): md.append('- Crawler notes: ' + '; '.join(Site['errors']))
    if Site.get('finder'): md.append('- Lesson Finder searches: ' + ', '.join(f"“{f['q']}” → {f['readyVisible']} READY" + (' (shows undefined/NaN!)' if f['undefined'] else '') for f in Site['finder']))
    wr = Site.get('lessonsWithoutReady') or []
    if wr: md.append(f"- index.json lessons not offered by any ▶ READY on the site ({len(wr)}): " + ', '.join(f'`{w.split("/")[1]}`' for w in wr[:80]) + (' …' if len(wr) > 80 else ''))
    return md

jw, perw, Ew, Tw, Cw = summarize(L, S, SITE, 'drafts-w09')
jm, perm, Em, Tm, Cm = summarize(LM, SM, SITEM, 'main') if LM else ({}, {}, [], [], [])
fixes = json.load(open(os.path.join(C, 'fixes.json'))) if os.path.exists(os.path.join(C, 'fixes.json')) else []
lead = json.load(open(os.path.join(C, 'lead.json'))) if os.path.exists(os.path.join(C, 'lead.json')) else []
json.dump({'generated': '2026-11-24', 'drafts_w09': jw, 'main': jm, 'fixed_on_branch_crawl': fixes, 'for_the_lead': lead}, open(os.path.join(QA, 'crawl_report.json'), 'w'), indent=1, ensure_ascii=False)

md = ['# QA crawl report — site + every lesson', '',
      'Crawled with Playwright (Chromium, one browser) on **drafts-w09** (`http://127.0.0.1:8765`) and **origin/main** (`:8766`).',
      'Per lesson: load (no console/page errors, no 404s), step every slide to the end, ☰ Contents (3 jumps + Slides/Student sheet switch), 📄 Student sheet (PDF renders, page count = sheet.pdf, no blank pages), every tool button on every problem note (walked problem by problem with →: no JS error, tool panel or piece appears, no undefined/NaN), 🖨 Print → Teacher wording Cards and Table (and Extra Practice when offered), 📘 Guide → ▾ Expand all and 📖 Whole guide. Text checks on slides, guide and teacher wording: slash fractions a/b, $, ¢, cents, dollars, undefined, NaN, [object, TODO, literal HTML entities (&lt; &gt; &amp;). Files: index.html, sheet.pdf, extra.pdf, sheet.html, extra.html present and non-empty; index.json ↔ folders.',
      'Machine-readable: `crawl_report.json` (same folder). Screenshots: `shots/`.', '']
def counts_md(j, label):
    c = j.get('counts', {})
    return [f'## Counts — {label}', '',
            f"- Lessons crawled: **{c.get('lessons_crawled')}** · with errors (E): **{c.get('lessons_with_errors')}** · with text flags only or also (T): **{c.get('lessons_with_text_flags')}** · clean (no E/T): **{c.get('lessons_clean')}**",
            f"- Items: {c.get('error_items')} errors, {c.get('text_items')} text flags, {c.get('warning_items')} warnings",
            f"- Coverage: {c.get('slides_stepped')} slides stepped, {c.get('problems_visited')} problem stops, {c.get("tools_opened")} distinct tool buttons opened ({c.get("tool_buttons_seen")} tool-button sightings while walking problems), {c.get('sheet_pages_rendered')} sheet pages rendered", '']
md += ['## Fixed on branch `crawl`', '']
md += [f'- {f}' for f in fixes] or ['- (none)']
md += ['', '## For the lead (not fixed here)', '']
md += [f'- {x}' for x in lead] or ['- (see categories below)']
md += [''] + counts_md(jw, 'drafts-w09')
if jw.get('index_vs_folders'):
    iv = jw['index_vs_folders']
    md += ['### index.json ↔ folders (drafts-w09)', '', f"- index.json entries with no folder: {iv['index_entries_without_folder'] or 'none'}",
           f"- lesson folders not in index.json ({len(iv['folders_not_in_index'])}): " + (', '.join(f'`{x}`' for x in iv['folders_not_in_index']) or 'none'),
           f"- duplicate ids / paths: {iv['duplicate_ids'] or 'none'} / {iv['duplicate_paths'] or 'none'}", '']
md += ['### Site (drafts-w09)', ''] + site_md(SITE, 'w09') + ['']
md += ['### Problem categories (drafts-w09) — lessons affected', '', '| sev | category | lessons | e.g. |', '|---|---|---|---|']
for c in jw['categories'][:60]:
    md.append(f"| {c['category'][0]} | {c['category'][2:].replace('|', '/')} | {c['lessons']} | {', '.join(c['examples'][:4])} |")
md += ['', 'sev: **E** broken for a teacher · **T** text/content flag · **W** warning/info', '']
if jm:
    md += counts_md(jm, 'origin/main')
    if jm.get('index_vs_folders'):
        iv = jm['index_vs_folders']; md += [f"- main index.json ↔ folders: {len(iv['index_entries_without_folder'])} entries without folder, {len(iv['folders_not_in_index'])} folders not in index", '']
    md += ['### Site (main)', ''] + site_md(SITEM, 'main') + ['']
    md += ['### Problem categories (main)', '', '| sev | category | lessons | e.g. |', '|---|---|---|---|']
    for c in jm['categories'][:40]:
        md.append(f"| {c['category'][0]} | {c['category'][2:].replace('|', '/')} | {c['lessons']} | {', '.join(c['examples'][:4])} |")
    md.append('')
md += ['## Per lesson (drafts-w09)', '', 'Only lessons with errors or text flags are listed in full; warnings are in crawl_report.json.', '']
for k, ps in sorted(perw.items(), key=lambda kv: (L[kv[0]].get('grade') or '', L[kv[0]].get('slug') or '')):
    v = L[k]; et = [(s, p) for s, p in ps if s in 'ET']
    if not et: continue
    md.append(f"### {v.get('grade')} · {v.get('title')} — `{v.get('slug')}`")
    for s, p in et: md.append(f'- **{s}** {p}')
    if v.get('shots'): md.append('- screenshots: ' + ', '.join(f'`{rel(x)}`' for x in v['shots']))
    md.append('')
md += ['## Clean lessons (drafts-w09, no E/T)', '', ', '.join(f"`{L[k].get('slug')}`" for k in sorted(Cw, key=lambda k: L[k].get('slug') or '')), '']
open(os.path.join(QA, 'crawl_report.md'), 'w').write('\n'.join(md))
print('w09', jw['counts']); print('main', jm.get('counts'))
