"""Decision 7: the weekly quiz card's color. Option 1 the unit's color, Option 2 yellow, side by side, with W13 shown as
"this week" (the site's yellow week label) so the clash shows. Reuses build_1.py's pieces. Run from the repo root:
    python3 handoff/mockups/decisions/src/build_7.py"""
import os, re
SRC = os.path.dirname(os.path.abspath(__file__))
code = open(os.path.join(SRC, 'build_1.py')).read()
code = '\n'.join(l for l in code.split('\n') if not l.startswith('write('))
code = code.replace('ll-c0', 'll-c4')       # Fractions A's real unit color on the site (maUnitColors: ll-c4)
g = {'__file__': os.path.join(SRC, 'build_1.py'), '__name__': 'b1'}
exec(compile(code, 'build_1.py', 'exec'), g)
UNITQ = ('<style>.mk-unitq{--q:#A2346F;--q-bg:#F6EBF1;--q-ink:#A2346F;--q-line:#E3C2D4;--q-edge:#A2346F}'
         '.mk-unitq .mk-quiz .as-num,.mk-unitq .as-b.mk-q{color:#fff !important}'
         '.mk-cols{display:flex;gap:24px;align-items:flex-start}.mk-cols>.mk-panel{flex:1 1 0;min-width:0}'
         '.mk-fact{margin:14px 0 0;font-size:17px;line-height:1.45;color:#1A1614}.mk-fact b{font-weight:800}'
         '.mk-ask7{margin-top:6px;border:2px solid #1A1614;border-radius:14px;background:#fff;padding:14px 20px;font-size:19px;line-height:1.45}</style>')
def tl():
    w12 = [g['unit_card']()] + [g['lesson'](l) for l in g['WK']['W12']] + [g['quiz_card']('W12')]
    w13 = [g['lesson'](l) for l in g['WK']['W13']] + [g['stop_card'](), g['quiz_card']('W13')]
    return '<div class="ll-tl">' + g['week']('W12', w12) + g['week']('W13', w13, '', 'now') + '</div>'
def col(cls, hc, title, note, fact, extra=''):
    return (f'<section class="mk-panel {cls} {extra}"><div class="mk-h {hc}">{title}</div><div class="mk-site">'
            f'<p class="mk-note">{note}</p>{tl()}<p class="mk-fact">{fact}</p></div></section>')
a = col('mk-pa', 'mk-ha', 'Option 1: the unit\'s color <span class="mk-pick">my pick</span>',
        'The Weekly quiz card takes the color of its unit (here Unit: Fractions A). W13 is <b>this week</b>: its label is the site\'s yellow.',
        '<b>Why:</b> the style guide says the Weekly quiz is shown in the unit\'s color, like the unit assessments. Yellow stays only for "this week". '
        '<b>The catch:</b> the quiz card and the unit\'s lessons share one color, so the words "Weekly quiz" and the Q badge set it apart.', 'mk-unitq')
b = col('mk-po', 'mk-ho', 'Option 2: yellow',
        'The Weekly quiz card is yellow in every unit, as in the first mockup. W13 is <b>this week</b>: its label is the same yellow.',
        '<b>Why:</b> the quiz looks the same in every unit and stands out from the lessons. '
        '<b>The catch:</b> yellow already means "this week" on the timeline, the glance strip and the domain buttons, so a yellow quiz card can read as "this week". It also differs from the style guide.')
body = UNITQ + f'<div class="mk-cols">{a}{b}</div><div class="mk-ask7"><b>The question:</b> which color should the Weekly quiz card use, the unit\'s color (my pick) or yellow?</div>'
g['W'] = 2650
g['write']('7-quiz-card-color', body, 'Decision 7: the Weekly quiz card color',
           'Pacing timeline, week by week · Grade 5 · Unit: Fractions A · W12 and W13 (this week) · Standard pacing')
