"""Builds the static HTML for mockups 5 to 8 (the strand ladder page) and renders each to PNG.
Run from the repo root:  python3 handoff/mockups/assess-wiring/src/build_5_8.py
Mockups only: nothing here is loaded by the site."""
import os, subprocess, sys

ROOT = '/home/claude/awsajacademymath'
SRC = ROOT + '/handoff/mockups/assess-wiring/src'
OUT = ROOT + '/handoff/mockups/assess-wiring'
STRAND = 'Fractions, Decimals and Percentages'
W = 2900

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="{ROOT}/home/fonts.css">
<link rel="stylesheet" href="{ROOT}/lessons/tests/assess.css">
<link rel="stylesheet" href="{ROOT}/home/lessonlist.css">
<link rel="stylesheet" href="{ROOT}/lessons/intervention/ladder.css">
<link rel="stylesheet" href="{SRC}/mock_5_8.css">
</head><body>'''


# ---------- small builders (the site's own classes) ----------
def b(label, cls=''):
    return f'<span class="as-b{" " + cls if cls else ""}">{label}</span>'


def paper(label, v='', key_label='Key', pr=True):
    """a paper's full set, as the site shows it: paper, Slides, key, Key slides (+ Print in After)"""
    return (b(label, v) + b('Slides', 'as-sl') + b(key_label, 'as-key') + b('Key slides', 'as-sl')
            + (b('Print', 'as-key as-print') if pr else ''))


def step(num, kind, when, what, html, extra=''):
    return (f'<div class="as-step as-{kind}{" " + extra if extra else ""}"><div class="as-when"><span class="as-num">{num}</span>{when}</div>'
            + (f'<div class="as-what">{what}</div>' if what else '') + f'<div class="as-btns">{html}</div></div>')


CHEV = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'
UPDOWN = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 15l5 5 5-5 M7 9l5-5 5 5"/></svg>'


def ck(n):
    return f'<span class="as-ck">Checklist <b>0/{n}</b></span>'


def fold(n):
    return f'<div class="pwl-fold">{UPDOWN}<span>{n} lessons <small>· open to see them, in order</small></span></div>'


def more(n):
    return f'<div class="as-more"><span class="mk-sum">▸ More assessments: grade level rung assessments ({n})</span></div>'


def rung(g, gname, i, n_les, crit, conn, chain, top, mid, bottom, n_ck=3, n_more=1):
    """one grade card: rail, card (kicker, name, counts, `top`), then `mid` (fold etc.), then `bottom` (STOP)"""
    return (f'<section class="ll-wk pwl-wk pw-rung pwl-g{g}"><div class="rail"><b class="mono pwl-mk">{g}</b><small>{n_les} lessons</small></div><div class="ll-items">'
            f'<div class="ll-ub pwl-card pwl-g{g}"><div class="k"><span>Grade rung {i} of 6 · First day to Last day</span>{ck(n_ck)}</div>'
            f'<div class="pw-rh"><span class="pwl-h"><span>{gname}</span></span><span class="pw-chev">{CHEV}</span></div>'
            f'<div class="s"><b>{n_les} lessons</b> · {crit} critical + {conn} connections · {chain} in the full chain</div>'
            f'{top}{more(n_more)}</div>{mid}{bottom}</div></section>')


def page(title, sub, before, after, changes, after_title='After (proposed)', note_before='', note_after=''):
    li = ''.join(f'<li>{c}</li>' for c in changes)
    return (HEAD % title + f'<h1 class="mk-title">{title}</h1><p class="mk-sub">{sub}</p>'
            f'<div class="mk-cols"><div class="mk-col"><div class="mk-ch mk-before">Before (today)</div><div class="mk-screen"><div class="pwl" data-view="full">{before}</div></div>{note_before}</div>'
            f'<div class="mk-col"><div class="mk-ch mk-after">{after_title}</div><div class="mk-screen"><div class="pwl" data-view="full">{after}</div></div>{note_after}</div></div>'
            f'<div class="mk-what"><h2>What changes</h2><ul>{li}</ul></div></body></html>')


def note(html):
    return f'<div class="mk-note">{html}</div>'


# ---------- today's pieces ----------
def start_before():
    btns = (b('Form A', 'as-v') + b('Slides', 'as-sl') + b('Form B', 'as-v') + b('Slides', 'as-sl')
            + b('Form A key', 'as-key') + b('Key slides', 'as-sl') + b('Form B key', 'as-key') + b('Key slides', 'as-sl'))
    return ('<section class="ll-wk pwl-wk pwl-strand"><div class="rail"><b class="mono pwl-mk">Start</b><small>Before each unit</small></div><div class="ll-items">'
            f'<div class="ll-ub pwl-before pwl-strand"><div class="k">Strand assessment · {STRAND}</div>'
            f'<div class="as-strip">{step(1, "strand", "Before the unit", "Strand assessment: " + STRAND, btns)}</div>'
            '<p class="n">Alternate the forms from unit to unit: Form A before one unit, Form B before the next. The result tells you which grade below each student starts at.</p></div></div></section>')


def first_before():
    return f'<div class="as-strip">{step(2, "unit", "First day", "Rung pre-assessment", paper("Rung pre-assessment", pr=False))}</div>'


def stop_before(g, gname):
    return (f'<div class="ll-ue pwl-g{g} mk-old"><div class="as-strip">'
            + step(3, 'stop', 'Last day · STOP', f'End of {gname}. Rung post-assessment', paper('Rung post-assessment', pr=False)) + '</div></div>')


def g3_before():
    return rung('G3', 'Grade 3', 4, 25, 3, 2, 25, first_before(), fold(25), stop_before('G3', 'Grade 3'))


# ---------- proposed pieces ----------
def start_after():
    rows = (f'<div class="mk-row"><b class="mk-lab">Form A</b>{paper("Form A", "as-v")}</div>'
            f'<div class="mk-row"><b class="mk-lab">Form B</b>{paper("Form B", "as-v")}</div>')
    rule = ('<div class="mk-rule"><div class="mk-rh">Where does each student go?</div>'
            '<p><b>3 or more grades below:</b> usually the pathway. The teacher decides.</p>'
            '<p><b>Within 2 grades:</b> back to grade level.</p></div>')
    return ('<section class="ll-wk pwl-wk pwl-strand"><div class="rail"><b class="mono pwl-mk">Start</b><small>Once per strand</small></div><div class="ll-items">'
            f'<div class="ll-ub pwl-before pwl-strand"><div class="k">Placement check · {STRAND}</div>'
            f'<div class="as-strip">{step(1, "strand", "Once · at the first domain block that uses this strand", "Placement check: " + STRAND, rows, "mk-rows")}</div>'
            f'{rule}<p class="n">Placement is for one domain at a time. A student can be on the pathway in this domain and at grade level in another.</p></div></div></section>')


def first_after(part=''):
    return f'<div class="as-strip">{step(1, "unit", "First day", "Step check: Before" + part, paper("Before"))}</div>'


def weeks(n, num=2):
    wk = ''.join(f'<span class="mk-wk">Week {i}</span>' for i in range(1, n + 1))
    return (f'<div class="mk-review"><div class="as-when">{f'<span class="as-num">{num}</span>' if num else ''}Review day · each week</div>'
            '<div class="as-what">Pathway quiz: the week\'s 3 new lessons, 2 questions each</div>'
            f'<div class="mk-wks">{wk}</div><p class="mk-hint">Tap a week to open its quiz, Key, Slides and Print.</p></div>')


EXIT = ('<div class="mk-exit"><div class="mk-et"><b>Exit:</b> 80% overall <u>and</u> every key skill passed (1 of 2 right)</div>'
        + b('Tally sheet', 'as-key') + '</div>')


def stop_after(g, gname, num=3):
    return (f'<div class="ll-ue pwl-g{g} mk-stop"><div class="as-strip">'
            + step(num, 'stop', 'Last day · STOP', f'End of {gname}. Step check: After A', paper('After A'))
            + EXIT
            + '<div class="as-step as-stop mk-missed"><div class="as-when">Only for students who missed</div>'
              '<div class="as-what">Redo the missed key skills, then After B</div>'
              f'<div class="as-btns">{paper("After B")}</div></div>'
            + '</div></div>')


def g3_after():
    return rung('G3', 'Grade 3', 4, 25, 3, 2, 25, first_after(), fold(25) + weeks(9), stop_after('G3', 'Grade 3'), n_ck=4)


def cell(kind, when, what, label, extra=''):
    return (f'<div class="as-step as-{kind}{" " + extra if extra else ""}"><div class="as-when">{when}</div><div class="as-what">{what}</div>'
            f'<div class="as-btns mk-two"><div class="mk-row">{b(label)}{b("Slides", "as-sl")}{b("Print", "as-key as-print")}</div>'
            f'<div class="mk-row">{b("Key", "as-key")}{b("Key slides", "as-sl")}</div></div></div>')


def three(title=''):
    """one strip with the three forms side by side"""
    t = f'<div class="mk-part">{title}</div>' if title else ''
    return (f'{t}<div class="as-strip mk-three">'
            + cell('unit', 'First day', 'Before', 'Before')
            + cell('stop', 'Last day · STOP', 'After A', 'After A')
            + cell('stop', 'Only if missed', 'Redo missed key skills, then After B', 'After B', 'mk-missed')
            + '</div>')


def slim_stop(g, gname, text=None):
    text = text or f'End of {gname}. Give After A (at the top of this grade).'
    return (f'<div class="ll-ue pwl-g{g} mk-slim"><div class="as-strip"><div class="as-step as-stop"><div class="as-when">Last day · STOP</div>'
            f'<div class="as-what">{text}</div><div class="as-btns">{b("Go to the step check", "as-key")}</div></div></div></div>')


EXIT_IN = ('<div class="mk-exit mk-exit-in"><div class="mk-et"><b>Exit:</b> 80% overall <u>and</u> every key skill passed (1 of 2 right)</div>'
           + b('Tally sheet', 'as-key') + '</div>')

# ---------- the five mockups ----------
P = {}

P['5-pathway-placement-before-after'] = (W, page(
    '5. Strand ladder page: the Start card becomes the Placement check',
    f'Strand: {STRAND}. The card at the top of the ladder, above the grade rungs.',
    start_before(), start_after(),
    ['The name changes from "Strand assessment" to <b>"Placement check"</b>.',
     'It is given <b>once per strand</b>, at the first domain block that uses the strand. Not before every unit, so "alternate the forms" goes away.',
     'Each form gets its own row: the paper, Slides, Key, Key slides and Print together. Today the two forms and their keys are mixed in one row.',
     'The <b>placement rule</b> is on the card in two short lines, with a line that placement is per domain.',
     'The left marker says "Once per strand" in place of "Before each unit". The at a glance line and the "When to give the assessments" box need the same new words.',
     'Open question for Tim: with one sitting per strand, when is Form B used (for example a student who joins later)? One short line on the card could say it.']))

P['6-pathway-rung-before-after'] = (W, page(
    '6. Strand ladder page: one grade rung with step checks and review day quizzes',
    f'Strand: {STRAND}. The Grade 3 rung (25 steps), lessons folded, Full chain view.',
    g3_before(), g3_after(),
    ['"Rung pre-assessment" becomes <b>"Step check: Before"</b> (first day). "Rung post-assessment" becomes <b>"Step check: After A"</b> (last day).',
     'New: <b>After B</b> shows for the first time (the file exists today, but no button). It sits under After A with the words "Only for students who missed: redo the missed key skills, then After B".',
     'New: the <b>exit bar</b> in plain words between After A and After B, with a <b>Tally sheet</b> button.',
     'New: a <b>Review day</b> line with one button per week (25 lessons, 3 a week, so Week 1 to Week 9). A week button opens that week\'s pathway quiz with its Key, Slides and Print. When the lessons are open, the same button can also sit after each week\'s third lesson.',
     'Every paper has the same five buttons in the same order: paper, Slides, Key, Key slides, Print.',
     'The numbers restart at 1 on each rung (1 First day, 2 Review day, 3 Last day), because the Placement check is no longer given before every unit. The Checklist counts 4 items.']))

g4_before = rung('G4', 'Grade 4', 5, 51, 18, 3, 51, first_before(), fold(51), stop_before('G4', 'Grade 4'), n_more=3)
g4_top = three('Part 1: Fractions') + three('Part 2: Decimals and Percents') + EXIT_IN
g4_after = rung('G4', 'Grade 4', 5, 51, 18, 3, 51, g4_top, fold(51) + weeks(17, num=None),
                slim_stop('G4', 'Grade 4', 'End of Grade 4. Give After A for the part you just finished (at the top of this grade).'), n_ck=6, n_more=3)
P['7-pathway-g4-two-checks-before-after'] = (W, page(
    '7. Strand ladder page: the Grade 4 rung has two step checks',
    f'Strand: {STRAND}. The Grade 4 rung (51 steps), lessons folded, Full chain view. Grade 5 works the same way.',
    g4_before, g4_after,
    ['Today only the <b>Fractions</b> step check shows on the Grade 4 rung. The <b>Decimals and Percents</b> step check is built, but it never shows.',
     'After: the rung card shows both, as two labeled rows: <b>Part 1: Fractions</b> and <b>Part 2: Decimals and Percents</b>. Each row has Before, After A and After B, left to right in teaching order.',
     'Part 1 ends in the middle of the rung, so its After A is not a "last day of the rung" paper. That is why both parts sit together on the card, and the bottom keeps only a slim STOP reminder.',
     'One exit bar line and one Tally sheet button serve both parts. The Review day line shows Week 1 to Week 17 (51 lessons, 3 a week).',
     '<b>Needs a small pathway.js change:</b> the Decimals and Percents files are filed under the strand id <code>decimals-percents</code>, which is not a strand on the pathway, so the page does not find them. The Grade 4 and Grade 5 rungs of this strand must also look up that id (or the index must list those files under this strand).',
     'Later option: split the lessons fold into Part 1 and Part 2, so each part can have its own Before at the top and its own STOP at the bottom.'],
    note_before=note('<b>Mockup note:</b> the missing part today. The files in <code>rung-decimals-percents-g4</code> (Before, After A, After B and keys) have no button anywhere on this page.')))

REC_A = ('<b>Recommended: Option A.</b> It reads top to bottom in teaching order, like the grade level pathway, so an instructional assistant does not need to learn a new pattern. '
         'On the first day only Before is in view, so After A is not handed out by mistake. On the last day After A is right where the lessons end: no extra click and no scrolling back up.')
REC_B = ('<b>Not recommended (Option A is).</b> Option B puts all three forms in one place and makes the bottom slimmer, but on the last day the forms are far above the lessons '
         '(one extra click on "Go to the step check"), and After A sits next to Before on the first day. Use this shape only where a rung has two parts (Grade 4 and Grade 5, mockup 7).')

P['8a-step-check-option-split'] = (W, page(
    '8a. How the three step check forms show on a rung: Option A, split (teaching order)',
    f'Strand: {STRAND}. The Grade 3 rung. Before at the top of the rung; After A and After B together in the STOP card at the bottom.',
    g3_before(), rung('G3', 'Grade 3', 4, 25, 3, 2, 25, first_after(), fold(25), stop_after('G3', 'Grade 3', num=2), n_ck=3),
    ['<b>Before</b> stays at the top of the rung, where "Rung pre-assessment" is today (first day).',
     '<b>After A</b> and <b>After B</b> sit together in the red STOP card at the bottom, where "Rung post-assessment" is today (last day).',
     'The exit bar and the Tally sheet button sit between After A and After B, at the moment the teacher decides who passed.',
     'After B has a white background and the words "Only for students who missed", so it does not look like a paper for everyone.',
     REC_A],
    after_title='After (proposed): Option A, split'))

opt_b = rung('G3', 'Grade 3', 4, 25, 3, 2, 25, three() + EXIT_IN, fold(25), slim_stop('G3', 'Grade 3'), n_ck=3)
P['8b-step-check-option-strip'] = (W, page(
    '8b. How the three step check forms show on a rung: Option B, one strip',
    f'Strand: {STRAND}. The Grade 3 rung. One strip at the top of the rung with all three forms; only a slim STOP reminder at the bottom.',
    g3_before(), opt_b,
    ['All three forms sit side by side in <b>one strip at the top</b> of the rung: Before, After A, After B.',
     'The exit bar and the Tally sheet button sit under the strip.',
     'The red STOP card at the bottom becomes a <b>slim reminder</b> with one button that jumps back up to the strip.',
     'The same number of buttons as Option A, but all of them are in view on the first day.',
     REC_B],
    after_title='After (proposed): Option B, one strip'))

if __name__ == '__main__':
    only = sys.argv[1:]
    for name, (w, html) in P.items():
        if only and not any(o in name for o in only):
            continue
        src = f'{SRC}/{name}.html'
        open(src, 'w').write(html)
        subprocess.run(['python3', f'{SRC}/render.py', src, f'{OUT}/{name}.png', str(w)], check=True, cwd=ROOT)
