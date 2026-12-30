#!/usr/bin/env python3
"""The last check before the site goes live (27 Dec 2026). Both publish workflows run it BEFORE they publish: when it stops, nothing is
published and the site keeps its last good version. It says in plain words which page, which question and what is wrong.

  python3 lessons/_kit/before_publish.py               all of it (about 8 minutes; the last three parts need Playwright)
  python3 lessons/_kit/before_publish.py --no-player   without the browser: run this before each merge
  python3 lessons/_kit/before_publish.py --only homework,copies     some parts: files, homework, order, copies, publish, pdf, player, numbers, tools

  files      every script can be read, every file that a page needs is there, the packed data opens      player_check.js --files
  homework   every homework, warm-up and Quick Facts answer that can be worked out is right               homework_answers.py
  order      adding and subtracting start with the smallest place in every explanation (15 seconds)       ones_first.py
  copies     every copy of a problem (sheet, key, Steps, Guide, test help, Mastery) says what its slide says   check_copies.py --check
  keys       the number in each box of a paper key is the one in its answer line (5 seconds)                 key_boxes.py
  publish    file count, size, packed files up to date, no marks of an unfinished join                    publish.py --check
  player     lessons of each grade, the home page, a sheet and a homework open, and Show answer works      player_check.js
The last three came after Audit 3.0 (29 Dec 2026), for serious faults that nothing here had seen:
  pdf        no two boxes meet in a PDF, and none runs off the page (30 seconds; needs PyMuPDF)                pdf_boxes.py
  numbers    no old answer stays on the slide after new numbers (Show answer, then Same)                      new_numbers_check.js
  tools      things in a tool stand where they belong, on a scale each on its own pan                         tool_place_check.js"""
import csv, json, os, re, subprocess, sys, tempfile, time

B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(B))
sys.path.insert(0, B)
PUSH = 'then push again. The site still shows the last good version.'
PARTS = ('files', 'homework', 'order', 'copies', 'keys', 'publish', 'pdf', 'player', 'numbers', 'tools')
SECTION = {'warm': 'Warm-up', 'pre': 'Check', 'ido': 'I Do', 'wedo': 'We Do', 'youdo': 'You Do', 'exit': 'Exit ticket', 'mastery': 'Mastery Practice'}
COPY = {'slide': 'the answer on the slide', 'boxes': 'the answer boxes on the slide', 'sheet': 'the student sheet', 'extra': 'the Extra Practice page', 'key': 'the printed answer key', 'steps': 'Steps', 'guide': 'the Guide note', 'tools': 'a Best tool',
        'help': 'its Show me', 'mastery': 'Mastery Practice', 'reteach': 'the Exit ticket corrections', 'pdf': 'the printed PDF'}
FILE = {'slide': 'lessons/{0}/index.html', 'boxes': 'lessons/{0}/index.html', 'guide': 'lessons/{0}/index.html', 'tools': 'lessons/{0}/index.html', 'sheet': 'lessons/{0}/sheet.html', 'extra': 'lessons/{0}/extra.html', 'key': 'lessons/{0}/sheet.html (or extra.html)',
        'steps': 'lessons/steps-write/{0}.json', 'help': 'lessons/tests/help/{0}.json', 'mastery': 'lessons/{0}/mastery.js (made by lessons/_kit/mastery/)', 'reteach': 'lessons/_kit/exit_corrections/words/', 'pdf': 'lessons/{0}/'}


def run(*cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def broke(what, out, err):
    return [f'STOPPED. The check "{what}" could not finish: {((err or out).strip().split(chr(10)) or ["?"])[-1][:300]}. Look at the log above, mend it, {PUSH}']


def node(*a):
    code, out, err = run('node', os.path.join(B, 'player_check.js'), '--root', ROOT, *a)
    L = [x for x in out.split('\n') if x.startswith('STOPPED.')]
    print('\n'.join(x for x in out.split('\n') if x and not x.startswith('STOPPED.')))
    # nothing wrong counts only when the check came to its end: "files: ..." or "opened: ..." is its last line
    return L if L or not code and re.search(r'^(?:files|opened): [1-9]', out, re.M) else broke('does the site open', out, err)


def files(): return node('--files')
def player(): return node()


def page_check(what, script, last, mend):
    """a check that plays lessons in the browser: its lines "FAULT lesson slide n...: what" and its last line, which has to be there"""
    code, out, err = run('node', os.path.join(B, script)); L = [x for x in out.split('\n') if x.startswith('FAULT ')]
    print('\n'.join(x for x in out.split('\n') if x.startswith(last)))
    if not L and (code or not re.search(rf'^{last} [1-9]', out, re.M)): return broke(what, out, err)
    return [f'STOPPED. Lesson {x[6:].rstrip(".")}. {mend}, {PUSH}' for x in L]


def numbers(): return page_check('new numbers', 'new_numbers_check.js', 'numbers:', 'Open that slide, press Show answer, then + and Same, to see it. The code is lessons/player/newnums.js and magic.js. Mend it')
def tools(): return page_check('things in the tools', 'tool_place_check.js', 'tools:', "Open that problem's tool from Best tools, wait a second and press Next step, to see it. The code is lessons/player/tk/. Mend it")


def pdf():
    import pdf_boxes as PB
    try: import pymupdf
    except ImportError: return broke('boxes in the PDFs', '', 'PyMuPDF is not on this computer (pip install pymupdf)')
    L, n = PB.faults(); N = PB.new(L)
    print(f'pdf: {n["files"]} PDFs read, {n["pages"]} pages, {len(N)} new faults, {len(L) - len(N)} on the list to mend')
    if not n['frames']: return broke('boxes in the PDFs', '', 'no box was found in any PDF')
    return [f'STOPPED. {f}, page {i}: {w}. Print this PDF again so that each box has its own place, {PUSH}' for f, i, w in N]


def homework():
    import homework_answers as HA
    L, n = HA.faults()
    print(f'homework: {n["all"]} answers looked at ({n["worked out"]} worked out), {len(L)} wrong')
    if not n['all']: return broke('homework answers', '', 'no homework was found in lessons/papers')
    # every homework question has a reason and a Class echo for its Steps (homework_why.py)
    import homework_why as HW
    W = [(f, slug, it) for path, slug in HW.papers() for it in HW.items(json.load(open(path, encoding='utf-8'))) for f in HW.faults(it)]
    print(f'homework reasons: {len(W)} to mend')
    M = [f'STOPPED. Homework of {slug or "the quick facts"}, question {it.get("n") or it.get("id")}: {f}. Run python3 lessons/_kit/homework_why.py --write (its kinds are in homework_kinds.py), then python3 lessons/_kit/publish.py --write, {PUSH}' for f, slug, it in W]
    return ['STOPPED. ' + HA.message(f) + f'. Mend the key (and its steps), run python3 lessons/_kit/publish.py --write, {PUSH}' for f in L] + M


def order():
    import ones_first as OF
    L, n = OF.faults()
    print(f'order: {n} explanations read, {len(L)} add or take away a bigger place first')
    if not n: return broke('smallest place first', '', 'no explanation was found')
    return [f'STOPPED. {f["file"]}, {f["at"]}: a bigger place comes before a smaller one: "{f["says"][:160]}". Turn it round, run python3 lessons/_kit/publish.py --write, {PUSH}' for f in L]


def label(where, k):
    """youdo-3 of a lesson as a teacher sees it: You Do 4."""
    try:
        import check_copies as C
        return C.lesson_data(C.read(where, 'index.html'))['guideProblems'][k]['label'].replace('★', '').strip()
    except (KeyError, OSError, ValueError): pass
    m = re.match(r'([a-z]+)-(\d+)$', k)
    return f'{SECTION[m[1]]} {int(m[2]) + (m[1] != "mastery")}' if m and m[1] in SECTION else k


def copies():
    t = os.path.join(tempfile.mkdtemp(), 'copies.csv'); code, out, err = run(sys.executable, os.path.join(B, 'check_copies.py'), '--check', '--csv', t)
    print('\n'.join(x for x in out.split('\n') if x.startswith('copies:')))
    if not os.path.exists(t): return broke('do the copies match', out, err)
    L = []; one = lambda s, n: ' '.join(re.sub(r'<[^>]+>', ' ', s).split())[:n]
    for where, k, copy, why, slide, text in list(csv.reader(open(t, encoding='utf-8-sig')))[1:]:
        test = copy == 'help'; f = FILE.get(copy, 'lessons/{0}/').format(where)
        if k == 'page': L.append(f'STOPPED. Lesson {where}, {COPY.get(copy, copy)}: {one(why, 160)}. File: {f}. Mend it, {PUSH}'); continue
        L.append(f'STOPPED. {"Assessment" if test else "Lesson"} {where}, {k if test else label(where, k)}: {one(slide, 140)}. In {COPY.get(copy, copy)}: {one(why, 160)}.' + (f' It reads: "{one(text, 120)}".' if text else '')
                 + f' File: {f}. Mend it{"" if "not true" in why or copy in ("slide", "mastery", "reteach") else " so that it matches the slide"}{" and print its PDF again" if copy in ("sheet", "extra", "pdf") else ""}, run python3 lessons/_kit/check_copies.py, commit its copies.json too, {PUSH}')
    if L or not code and re.search(r'^copies: .* problems in [1-9]', out, re.M): return L
    return broke('do the copies match', out, err)                    # it stopped half way, or read no lesson


def keys():
    import key_boxes as KB
    n, L = KB.main(); WHY = {'answer': 'a box holds {0}, and the answer line does not', 'false': 'the boxes make a sum that is not true: {0}', 'repeat': 'the box only says the number again: {0}', 'missing': 'the box holds {0}',
           'sign': 'a number stands where + or − belongs: {0}', 'digit': 'a whole number stands where only its missing digits belong: {0}', 'letter': 'the answer line gives another number for the letter: {0}', 'place': 'the tens and ones do not make the number: {0}'}
    print(f'keys: {n} questions on paper keys read, {len(L)} with a wrong number in a box')
    if not n: return broke('numbers on the paper keys', '', 'no paper key was found')
    return [f'STOPPED. Paper key lessons/{p}.html, {label(p.split("/")[0], q)}: {WHY[k].format(v)}' + (f' ("{a[:120]}")' if a else '') + f'. Put the right number in lessons/_kit/key_fill/fixes.json and make the key again (lessons/_kit/key_fill/README.md), {PUSH}' for p, q, k, v, a in L]


def publish():
    code, out, err = run(sys.executable, os.path.join(B, 'publish.py'), '--check')
    print(out.strip())
    if not code: return []
    bad = [x for x in out.split('\n') if re.search(r'OUT OF DATE|LEFT IN|\bOVER$|left off the site', x)]
    return [f'STOPPED. {x.strip()}. Do that, {PUSH}' for x in bad] or broke('is the site ready to publish', out, err)


def main(A):
    only = A[A.index('--only') + 1].split(',') if '--only' in A else [p for p in PARTS if not (p in ('player', 'numbers', 'tools') and '--no-player' in A)]
    if not only or set(only) - set(PARTS): sys.exit(f'there is no part {", ".join(sorted(set(only) - set(PARTS)))}: choose from {", ".join(PARTS)}')
    faults, git = [], 'GITHUB_ACTIONS' in os.environ
    for p in PARTS:
        if p not in only: continue
        t = time.time()
        try: L = globals()[p]()
        except (Exception, SystemExit) as e:                              # a check that breaks is a stop, never a pass
            import traceback; traceback.print_exc(); L = broke(p, '', f'{type(e).__name__}: {e}')
        print(f'{p}: {"OK" if not L else str(len(L)) + " to mend"} ({time.time() - t:.0f} seconds)', flush=True); faults += L
    print()
    for f in faults: print(f)
    if git:
        for f in faults[:10]: print('::error title=Not published::' + f.replace('%', '%25'))
        with open(os.environ.get('GITHUB_STEP_SUMMARY', os.devnull), 'a', encoding='utf-8') as s:
            s.write('## Not published\n\n' + '\n'.join('- ' + f.replace('<', '&lt;') for f in faults[:200]) + '\n' if faults else 'Checked before publishing: all right.\n')
    print(f'NOT PUBLISHED: {len(faults)} thing{"s" if len(faults) > 1 else ""} to mend. The site still shows the last good version.' if faults else 'All right: this version can be published.')
    return 1 if faults else 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
