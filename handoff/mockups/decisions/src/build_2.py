"""Decision 2: Form pictures for the PK, Grade 4 and Grade 5 unit assessments. Four options, one comparison PNG
(2-form-pictures.png) and one PNG per option (2a..2d). Static HTML, then PNG through assess-wiring/src/render.py.
Run from the repo root:  python3 handoff/mockups/decisions/src/build_2.py
Mockups only: nothing here is loaded by the site and nothing under lessons/ is written.
The sample is real: Grade 5, Unit: Fractions A, Standard post-assessment, question 1 (items.json, its drawn picture in
img/, and a paper cut-out made here from standard-post.html by cutout_2.py). The counts are read from every
lessons/tests/(pk|g4|g5)-*/items.json each time this runs."""
import glob, hashlib, html, json, os, re, shutil, subprocess, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.abspath(os.path.join(OUT, '..', '..', '..'))
TESTS = os.path.join(ROOT, 'lessons', 'tests')
RENDER = os.path.join(ROOT, 'handoff', 'mockups', 'assess-wiring', 'src', 'render.py')
COPY = '/mnt/project-files/mockups/decisions'
sys.path.insert(0, SRC)
import cutout_2
E = html.escape


# ---------------------------------------------------------------- counts (PK, G4, G5 unit folders)
def sig(it, n=False):
    s = (it['prompt'], str(it.get('answer')), str(it.get('choices')), it['source_lesson']['id'], it['source_lesson'].get('problem'))
    return s + ((it['n'],) if n else ())

C = dict(units=0, items=0, std=0, uniq=0, uniq_n=0, part1=0, other=0, other_twin=0, img=0)
imgs = set()
for d in sorted(glob.glob(os.path.join(TESTS, '*'))):
    if not re.match(r'(pk|g4|g5)-', os.path.basename(d)) or not os.path.isfile(os.path.join(d, 'items.json')): continue
    j = json.load(open(os.path.join(d, 'items.json'), encoding='utf-8')); V = j.get('versions') or {}
    C['units'] += 1
    a, b, s = set(), set(), set()
    for tr, v in V.items():
        for f, x in v['forms'].items():
            for it in x['items']:
                C['items'] += 1; a.add(sig(it)); b.add(sig(it, True))
                if tr == 'standard': C['std'] += 1; s.add(sig(it))
    for tr, v in V.items():
        if tr == 'standard': continue
        for f, x in v['forms'].items():
            for it in x['items']: C['other'] += 1; C['other_twin'] += sig(it) in s
    C['uniq'] += len(a); C['uniq_n'] += len(b); C['part1'] += len((j.get('part1') or {}).get('items') or [])
    for p in glob.glob(os.path.join(d, 'img', '*.png')): C['img'] += 1; imgs.add(hashlib.md5(open(p, 'rb').read()).hexdigest())
C['img_uniq'] = len(imgs)
C['k3_paper'] = len(glob.glob(os.path.join(TESTS, '*', 'paper', '*.png')))
ALL = C['items'] + C['part1']                      # one cut-out per question, as K to 3 are made today
SH_LO, SH_HI = C['uniq'] + C['part1'], C['uniq_n'] + C['part1']     # shared: number off the picture / number kept
STD = C['std'] + C['part1']
NOPIC = C['other'] - C['other_twin']
def r10(n): return f'{round(n / 10) * 10:,}'
def n(x): return f'{x:,}'
print('counts', C, 'all', ALL, 'shared', SH_LO, SH_HI, 'standard only', STD, 'no picture', NOPIC)

# ---------------------------------------------------------------- the sample question
U = json.load(open(os.path.join(TESTS, 'g5-fractions-a', 'items.json'), encoding='utf-8'))
Q = U['versions']['standard']['forms']['post']['items'][0]
uses = [(tr, f, it['n']) for tr, v in U['versions'].items() for f, x in v['forms'].items() for it in x['items'] if sig(it) == sig(Q)]
B = json.load(open(os.path.join(TESTS, 'g5-fractions-b', 'items.json'), encoding='utf-8'))
QB = B['versions']['essential']['forms']['pre']['items'][1]          # on Essential only: no Standard twin
assert QB['form_prompt'].startswith('Use the grid') and Q['prompt'].startswith('The whole is 9/10')

PAPER = os.path.join(SRC, '2-cutout-paper.png')                      # the paper look, 7 mm blue circled number
cutout_2.cut(os.path.join(TESTS, 'g5-fractions-a', 'standard-post.html'), 'youdo-0', PAPER)
DRAWN = os.path.join(SRC, '2-drawn.png')                             # the drawn-only picture that is already in the repo
shutil.copyfile(os.path.join(ROOT, Q['image'].lstrip('/')), DRAWN)


# ---------------------------------------------------------------- pieces
def form(img_html, title='Fractions A: unit post-assessment', sub='Grade 5 · Standard pacing', q=None, head=True):
    q = q or Q
    return (f'<div class="gf">' + (f'<div class="gf-head"><b>{E(title)}</b><span>{E(sub)}</span></div>' if head else '') +
            f'<div class="gf-q"><div class="gf-t"><div class="t">{E(q["form_prompt"])}</div><div class="p">1 point</div></div>'
            f'{img_html}<div class="gf-ans">Your answer</div></div></div>')

IMG_PAPER = f'<div class="gf-img paper"><img src="{PAPER}"></div>'
IMG_DRAWN = f'<div class="gf-img drawn"><img src="{DRAWN}"></div>'

def strip(pace, cls, form_btn, note=''):
    """the real stop strip of the pacing timeline (index.html stopCard: maStep(3, 'stop', ...)), plus Print and Google Form"""
    return (f'<div class="pace">Class pacing <i class="{cls}">{pace}</i></div>'
            '<div class="ll-ue ll-c0"><div class="as-strip mk-1"><div class="as-step as-stop">'
            '<div class="as-when"><span class="as-num">3</span>Last day · STOP</div>'
            '<div class="as-what">End of Unit: Fractions A. Unit post-assessment</div>'
            '<div class="as-btns"><a class="as-b as-r">Unit post-assessment</a><a class="as-b as-sl">Slides</a>'
            f'<a class="as-b as-key">Key</a><a class="as-b as-key as-print">Print</a>{form_btn}</div>{note}</div></div></div>')

GF_BTN = '<a class="as-b as-r as-form mk-new">Google Form</a>'
PACE = dict(standard=('Standard', ''), priority=('Priority', 'pp'), essential=('Essential', 'pe'))
use_chips = ''.join(f'<span class="on">{PACE[t][0]} {f}: number {k}</span>' for t, f, k in uses)

OPTS = [
 dict(key='a', pick=True, h='Option 1: one shared file per picture (my pick)', sub='Same question on another pacing or form: same file.',
      files=f'About {r10(SH_LO)} to {r10(SH_HI)} new site files', files2=f'About half of the {r10(ALL)} that one file per question would add.',
      catch='The circled number is part of the picture. This question is number 1 on Standard and number 2 on Priority and Essential, '
            f'so it needs 2 files (about {r10(SH_HI)} in all), or the number comes off the picture (about {r10(SH_LO)}).',
      a=form(IMG_PAPER),
      a_ann=f'The paper look, as Kindergarten to Grade 3 have now. <b>This one question is on {len(uses)} of the unit\'s 6 Forms:</b>'
            f'<div class="mk-uses">{use_chips}</div>',
      b=strip('Standard', '', GF_BTN),
      b_ann='The same Google Form button on all 3 pacings. Every question has its picture.'),
 dict(key='b', h='Option 2: drawn pictures', sub='The question\'s diagram only. No paper look.',
      files=f'About {r10(C["img_uniq"])} new site files', files2=f'Nothing to make: {n(C["img"])} drawn pictures are already in the repo (not on the live site). '
            f'Many are the same picture, so shared files bring it to about {r10(C["img_uniq"])}.',
      catch='It does not look like the paper: no circled number, no question words, no standard code. '
            'A question with no diagram gets only its numbers as a picture.',
      a=form(IMG_DRAWN),
      a_ann='The drawn picture this question already has. The words are in the Form question only.',
      b=strip('Standard', '', GF_BTN),
      b_ann='The same Google Form button on all 3 pacings. Every question has its picture.'),
 dict(key='c', h='Option 3: keep them in Google Drive', sub='Paper cut-outs, kept in a Drive folder, not in the site.',
      files='0 new site files', files2=f'About {r10(ALL)} pictures in one Google Drive folder instead (or about {r10(SH_LO)} if shared as in Option 1).',
      catch='Two places to keep in step: when a paper is rebuilt, its pictures must be uploaded to Drive again. '
            'The Form maker must be allowed to read the folder, and the pictures are no longer saved with the site.',
      a=form(IMG_PAPER),
      a_ann='Looks the same to the student as Option 1. Only where the file is kept changes.',
      b=strip('Standard', '', GF_BTN),
      b_ann='The same Google Form button on all 3 pacings. Nothing about the pictures shows on the site.'),
 dict(key='d', h='Option 4: Standard pacing only', sub='Cut-outs for Standard. Priority and Essential reuse them or have none.',
      files=f'About {r10(STD)} new site files', files2=f'{n(C["std"])} Standard questions + {n(C["part1"])} Part 1 questions (Part 1 is the same on all 3 pacings).',
      catch=f'On Priority and Essential, {n(C["other_twin"])} of {n(C["other"])} questions are also on Standard and reuse its picture. '
            f'The other {n(NOPIC)} have no picture, and some cannot be answered without one. Numbers can differ, as in Option 1.',
      a=form(IMG_PAPER) + '<div class="gf-cap">Essential pacing, Unit: Fractions B, pre-assessment. This question is not on Standard:</div>' +
        form('<div class="gf-none">No picture. On paper this question has a grid to shade.</div>', q=QB, head=False),
      a_ann='Standard looks the same as Option 1. A question that is only on Priority or Essential has no picture.',
      b=strip('Standard', '', GF_BTN) + strip('Essential', 'pe', GF_BTN, '<span class="as-none">Some questions have no picture. Use the paper for those.</span>'),
      b_ann='Standard: the same button. Priority and Essential: the button needs a warning line.'),
]

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ROOT}/home/fonts.css">
<link rel="stylesheet" href="{ROOT}/home/lessonlist.css">
<link rel="stylesheet" href="{ROOT}/lessons/tests/assess.css">
<link rel="stylesheet" href="{SRC}/2-mock.css">
</head><body>'''
TOP = ('<div class="mk-top"><h1>Decision 2: Form pictures for PK, Grade 4 and Grade 5 unit assessments</h1>'
       '<p>A Form picture is a picture of one question that sits on its Google Form question, so the Form looks like the paper. '
       'Kindergarten to Grade 3 have them. PK, Grade 4 and Grade 5 have none yet.</p>'
       f'<p class="mk-ctx"><b>The numbers:</b> PK, Grade 4 and Grade 5 have {C["units"]} units with {n(C["items"])} questions on the pre and post forms of the 3 pacings, '
       f'plus {n(C["part1"])} Part 1 questions. One file per question, as Kindergarten to Grade 3 are made today ({n(C["k3_paper"])} files), would add about <b>{r10(ALL)} files</b>. '
       'The site stops deploying at 19,000 files. <b>Sample below:</b> a real question, Grade 5, Unit: Fractions A, post-assessment, question 1.</p></div>')
FOOT = ('<p class="mk-foot">Yellow outline = the Google Form button, added to the strip the site has today (Unit post-assessment, Slides, Key, Print). '
        'The paper picture shows the 7 mm blue circled question number.</p>')

def col(o):
    return (f'<div class="mk-col{" mk-pick" if o.get("pick") else ""}"><div class="mk-h">{E(o["h"])}<small>{E(o["sub"])}</small></div><div class="mk-body">'
            f'<div class="mk-facts"><div class="mk-f mk-files"><b class="k">Files it adds</b><span class="n">{E(o["files"])}</span>{E(o["files2"])}</div>'
            f'<div class="mk-f"><b class="k">The catch</b>{E(o["catch"])}</div></div>'
            f'<div class="mk-lab"><span>a</span>What a student sees in the Google Form</div>{o["a"]}<p class="mk-ann">{o["a_ann"]}</p>'
            f'<div class="mk-lab"><span>b</span>The link on the site (pacing timeline)</div><div class="site">{o["b"]}</div><p class="mk-ann">{o["b_ann"]}</p>'
            '</div></div>')

def write(name, body, width):
    p = os.path.join(SRC, name + '.html'); open(p, 'w', encoding='utf-8').write(HEAD + body + '</body></html>')
    png = os.path.join(OUT, name + '.png')
    subprocess.run([sys.executable, RENDER, p, png, str(width)], check=True)
    if os.path.isdir(os.path.dirname(COPY)) or os.path.isdir('/mnt/project-files'):
        os.makedirs(COPY, exist_ok=True); shutil.copyfile(png, os.path.join(COPY, name + '.png'))
    return png

write('2-form-pictures', TOP + '<div class="mk-cols">' + ''.join(col(o) for o in OPTS) + '</div>' + FOOT, 2880)
for o in OPTS:
    write(f'2{o["key"]}-form-pictures-option-{OPTS.index(o) + 1}', '<div class="mk-cols">' + col(o) + '</div>', 800)
