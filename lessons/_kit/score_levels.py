#!/usr/bin/env python3
"""The school's scale on every test key (27 Dec 2026): At Target 80% or more, Approaching 60 to 79%, Emerging 59% or less.
It took the place of Secure / Developing / Not yet / Beginning and the 50% line.

    python3 lessons/_kit/score_levels.py [--jobs N] [KEY.html ...]   put the scale on the keys and print their teacher notes again
    python3 lessons/_kit/score_levels.py --check          1 if a key still has the old words, or has no scale

Without a KEY it also puts the scale in each items.json. Only the teacher notes change (the last pages of a key). The answer pages of the PDF stay as they are. The builders
(render_unit_test, render_domain_exam, render_rung_test, render_strand_test, render_weekly_quiz) write the same words.
The rules that move a student stay: the step check exit bar (80% and every key skill), a strand grade (2 of 3) and its stop rule.
"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
SCALE = 'At Target 80% or more, Approaching 60 to 79%, Emerging 59% or less.'
BOLD = '<b>At Target</b> 80% or more, <b>Approaching</b> 60 to 79%, <b>Emerging</b> 59% or less.'
SCORE = '<b>Score:</b> 1 point per question; a question with 2 or more boxes scores 1 only when every box is right.'
TIGHT = '<style>table.kt td, table.nx td, .nxa td { padding-top: 0.8mm !important; padding-bottom: 0.8mm !important; }</style>'
HEAD = '<style>table.nx tr:first-child, table.kt tr:first-child { break-after: avoid; }</style>'   # no table head alone at the foot of a page
FORCE = '--print' in sys.argv   # print the notes again also when the words are right already
NOTES = re.compile(r'(<div class="knotes">)(.*)(</div>\s*(?:<script\b[^>]*>(?:(?!</script>).)*</script>\s*)*</body>)', re.S)
OLD = re.compile(r'\bSecure\b|\bDeveloping\b|\bBeginning\b|else Not yet|<th>Band</th>|(?<!At )(?:<b>)?Target(?:</b>)? 80%')


def words(n, folder):
    """the teacher notes with the scale; safe to run again."""
    n = n.replace('<b>Secure</b> 80% or more, <b>Developing</b> 50% or more, else <b>Beginning</b>.', BOLD)
    n = n.replace('Secure 80% or more, Developing 50% or more, else Beginning.', SCALE)
    n = n.replace('Secure 80% or more, Developing 50% or more, else Not yet.', SCALE).replace('<th>Band</th>', '<th>Level</th>')
    n = re.sub(r'(?<!At )(<b>)?Target(</b>)? 80%', r'\1At Target\2 80%', n)      # the first version of this scale said Target
    if folder.startswith(('quiz-', 'rung-')) and BOLD not in n:
        n = n.replace(SCORE + '</li>', SCORE + ' <b>Levels:</b> ' + BOLD + '</li>', 1)
    if folder.startswith('strand-'):
        n = n.replace('<b>Secure at</b> = the grade before it.', '<b>At Target through</b> = the grade before it.')
        n = n.replace('<th>Secure at</th>', '<th>At Target through</th>')
        if BOLD not in n:
            n = n.replace('0 or 1 right.</li><li><b>Stop rule:', f'0 or 1 right.</li><li>{SCORE} <b>Levels</b> (the whole score): {BOLD} The levels do not change the start grade.</li><li><b>Stop rule:', 1)
        if BOLD not in n:
            n = n.replace(' <b>Stop rule:</b>', f' {SCORE} <b>Levels</b> (the whole score): {BOLD} The levels do not change the start grade. <b>Stop rule:</b>', 1)
    return n


def keys():
    return sorted(p for p in glob.glob(os.path.join(ROOT, 'lessons/tests/*/*-key.html')) if '/minimal/' not in p and '/diagnostic/' not in p)


def bands():
    """the same scale in the items.json beside the keys (it had secure 0.8 and developing 0.5)."""
    for p in sorted(glob.glob(os.path.join(ROOT, 'lessons/tests/*/items.json'))):
        t = open(p, encoding='utf-8', newline='').read()
        s = re.sub(r'"secure":( ?0\.8,\s*)"developing":( ?)0\.5', r'"target":\1"approaching":\g<2>0.6', t)
        if s != t: open(p, 'w', encoding='utf-8', newline='').write(s); print(os.path.relpath(p, ROOT), 'levels')


def build(p):
    import key_actions as KA, render_test as RT
    from pypdf import PdfReader, PdfWriter
    from weasyprint.text.fonts import FontConfiguration
    h = open(p, encoding='utf-8').read(); m = NOTES.search(h)
    if not m: return p, 'STOP: no teacher notes found'
    folder = os.path.basename(os.path.dirname(p)); pdf = p[:-5] + '.pdf'
    body = words(m[2], folder)
    if re.match(r'(domain|strand|pk|k|g\d)-', folder): body = KA.add(body, KA.kind_of(p), folder)
    if body == m[2] and not FORCE: return p, 'no change'
    n = len(PdfReader(p.replace('-key.html', '.pdf')).pages); old = PdfReader(pdf)
    sq = lambda s: re.sub(r'\W+', '', s)
    title = sq(__import__('html').unescape(re.sub(r'<small.*?</small>|<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', body, re.S)[1])))
    if title[:30] not in sq(old.pages[n].extract_text()): return p, 'STOP: the notes do not start after the answer pages'
    tmp, fc = pdf + '.n.tmp', FontConfiguration()
    for pre in ('', TIGHT):
        RT.render_notes(HEAD + pre + body, tmp, fc); k = len(PdfReader(tmp).pages)
        if k <= len(old.pages) - n: break
    w = PdfWriter(); w.append(pdf, pages=(0, n)); w.append(tmp); w.write(pdf + '.tmp'); os.replace(pdf + '.tmp', pdf); os.remove(tmp)
    if body != m[2]: open(p, 'w', encoding='utf-8', newline='').write(h[:m.start(2)] + body + h[m.end(2):])
    o = len(old.pages) - n
    return p, f'notes {o} -> {k}' + (' tight' if pre else '') + (' PAGES CHANGED' if k != o else '')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--print']; jobs = 4
    if a[:1] == ['--jobs']: jobs = int(a[1]); a = a[2:]
    if a == ['--check']:
        bad = [p for p in keys() for t in [open(p, encoding='utf-8').read()]
               if OLD.search(re.sub(r'<svg.*?</svg>', '', t, flags=re.S)) or (SCALE not in t and BOLD not in t)]
        for p in bad: print(os.path.relpath(p, ROOT))
        print(len(bad), 'of', len(keys()), 'keys need score_levels.py'); sys.exit(1 if bad else 0)
    if not a: bands()
    from multiprocessing import Pool
    import key_actions, render_test, weasyprint, weasyprint.text.fonts, pypdf   # load once, before the 4 workers (this takes the longest)
    with Pool(jobs) as P:
        for p, msg in P.imap_unordered(build, [os.path.abspath(x) for x in a] or keys()): print(os.path.relpath(p, ROOT), msg, flush=True)
