"""Weekly quiz pilot: Grade 2 Counting and Place Value, unit G2.NBT.1 Place Value, Week 1 (W01), Standard pacing.
Paper and key (HTML) plus items JSON for the student walkthrough. Blank items and keys only, no student data.

    cd lessons/_kit && python3 ../../handoff/weekly-quiz-pilot/build_week1_quiz.py

Paper rules (Tim, 4 Dec; handoff/README.md "Choices", "Answer box sizes" on claude/keen-feynman-ve68yu):
- one answer box per digit; commas and decimal points printed between boxes; G1 and G2 boxes 1.5 cm;
  shrink only to stay on one line; the key uses the same boxes with the answer digits in red;
- choices: blue letter circles A, B, C, bare numbers, one choice per line as a list at the bottom of the card (option 5);
  room to work in the middle;
- each card sized to its content plus work room; a card whose words describe a picture shows it;
- no read-aloud buttons (no quality voice yet); the read-aloud text stays in week1-items.json.

Week 1 lessons (Standard): Represent numbers to 100, Partition numbers to 100, Hundreds, Represent numbers to 1000.
Spaced review: Week 1 is the first unit of Grade 2, so the 2 review questions come from the Grade 1
Counting and Place Value unit (G1.NBT.1): Compare numbers and 10 more, 10 less.
"""
import os, sys, base64, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, '..', '..', 'lessons', '_kit')
sys.path.insert(0, KIT)
import svg

TEAL, BLUE, RED = '#0F7C7A', '#1F4E8C', '#B3261E'
BOX_MM = 15            # Grade 2: 1.5 cm


def font(w):
    return base64.b64encode(open(os.path.join(KIT, 'fonts', f'andika-latin-{w}-normal.woff'), 'rb').read()).decode()


def boxes(ans, key):
    """One box per digit; commas and points printed between boxes; key mode writes the digit in red."""
    out = ''
    for ch in str(ans):
        if ch.isdigit() or ch in '<>=':
            out += f'<span class="dbox">{html.escape(ch) if key else ""}</span>'
        else:
            out += f'<span class="punct">{html.escape(ch)}</span>'
    return f'<span class="dgroup">{out}</span>'


def frame(text, answers, key):
    """text with {} for each answer; each {} becomes its digit boxes."""
    parts = text.split('{}')
    s = parts[0]
    for a, p in zip(answers, parts[1:]):
        s += boxes(a, key) + p
    return s


Q = [
    dict(n=1, lesson='Represent numbers to 100', prompt='Count the tens and ones. Write the number.', pic=svg.base10(4, 6),
         lines=[('{} tens &nbsp; {} ones', ['4', '6']), ('The number is {}.', ['46'])], ans='4 tens 6 ones; 46',
         read='Count the tens and ones. Write the number. There are blank tens and blank ones. The number is blank.',
         mistakes={'64': 'tens and ones swapped'}, reteach='Touch each rod: 10, 20, 30, 40. Then count on the ones.'),
    dict(n=2, lesson='Represent numbers to 100', prompt='7 tens and 3 ones. Circle the number.', pic=svg.base10(7, 3),
         choices=['37', '73', '703'], answer='73', work=True,
         read='7 tens and 3 ones. Circle the number. A, 37. B, 73. C, 703.',
         mistakes={'37': 'tens and ones swapped', '703': 'wrote 70 and 3 side by side'}),
    dict(n=3, lesson='Partition numbers to 100', prompt='Partition 58.', work=True,
         lines=[('58 = {} + {}', ['50', '8'])], ans='58 = 50 + 8',
         read='Partition 58. 58 equals blank plus blank.',
         mistakes={'5 + 8': 'digits, not values'}, reteach='Ask: "What is the 5 worth?" Build 58 with rods and cubes.'),
    dict(n=4, lesson='Partition numbers to 100', prompt='Find the missing part.', work=True,
         lines=[('83 = 70 + {}', ['13'])], ans='13',
         read='Find the missing part. 83 equals 70 plus blank.',
         mistakes={'3': 'forgot the 1 ten left over'}, reteach='Build 83. Take away 7 tens: 1 ten and 3 ones are left.'),
    dict(n=5, lesson='Hundreds', prompt='Count in 100s. Write the missing numbers.', wide=True,
         lines=[('100, &nbsp;200, &nbsp;{}, &nbsp;400, &nbsp;{}, &nbsp;600', ['300', '500'])], ans='300 and 500',
         read='Count in hundreds. Write the missing numbers. 100, 200, blank, 400, blank, 600.',
         mistakes={'201 or 210': 'counted in 1s or 10s'}, reteach='Count flats aloud: 1 hundred, 2 hundred, 3 hundred.'),
    dict(n=6, lesson='Represent numbers to 1000', prompt='What number is shown?', pic=svg.base10_hto(3, 2, 5), wide=True, side=True,
         lines=[('{} hundreds', ['3']), ('{} tens', ['2']), ('{} ones', ['5']), ('The number is {}.', ['325'])], ans='3 hundreds 2 tens 5 ones; 325',
         read='What number is shown? Count the hundreds, then the tens, then the ones.',
         mistakes={'10': 'counted every piece as 1'}, reteach='Ask: "What is one flat worth?"'),
    dict(n=7, lesson='Review: Compare numbers (Grade 1)', review=True, prompt='Write &lt;, &gt; or =.', work=True,
         lines=[('<span class="big">64 {} 46</span>', ['>'])], ans='64 &gt; 46',
         read='Write less than, greater than, or equal to. 64 and 46.',
         mistakes={'<': 'compared the ones digits first'}, reteach='Compare the tens first: 6 tens and 4 tens.'),
    dict(n=8, lesson='Review: 10 more, 10 less (Grade 1)', review=True, prompt='Complete the sentence.', work=True,
         lines=[('10 more than 34 is {}.', ['44'])], ans='44',
         read='Complete the sentence. 10 more than 34 is blank.',
         mistakes={'35': '1 more, not 10 more', '40': 'jumped to the next ten'}, reteach='Add or take 1 rod, not 1 cube.'),
]

CSS = """
@font-face{font-family:Andika;src:url(data:font/woff;base64,%(f4)s) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(data:font/woff;base64,%(f7)s) format('woff');font-weight:700}
@page{size:A4;margin:12mm}
*{box-sizing:border-box}
body{font-family:Andika,sans-serif;margin:0;background:#fff;color:#111;font-size:15pt}
.page{width:186mm;margin:0 auto;padding:6mm 0}
.top{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid %(teal)s;padding-bottom:3mm;margin-bottom:3mm}
.tag{background:%(teal)s;color:#fff;border-radius:6px;padding:1mm 4mm;font-weight:700}
h1{font-size:19pt;margin:0}.meta{font-size:12pt;color:#333}.name{font-size:13pt;margin-bottom:4mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-items:start}
.q{border:2px solid #333;border-radius:8px;padding:3mm 4mm;break-inside:avoid}
.q.wide{grid-column:span 2}.q.review{border-style:dashed}
.qh{display:flex;gap:3mm;align-items:baseline;margin-bottom:2mm}
.num{background:%(blue)s;color:#fff;border-radius:50%%;min-width:9mm;height:9mm;display:inline-flex;align-items:center;justify-content:center;font-weight:700;flex:none}
.pic{margin:1mm 0 2mm;text-align:center}.pic svg{max-width:100%%;height:auto;max-height:36mm}
.body.side{display:flex;align-items:center;gap:10mm;justify-content:center}.body.side .pic{flex:none;margin:0}.body.side .pic svg{max-height:30mm}
.line{margin:2mm 0;white-space:nowrap;display:flex;align-items:center;gap:1.5mm;flex-wrap:nowrap}
.dgroup{display:inline-flex;align-items:flex-end;gap:1mm;margin:0 1.5mm}
.dbox{display:inline-flex;align-items:center;justify-content:center;width:%(bx)smm;height:%(bx)smm;border:1.6px solid #111;border-radius:2px;background:#fff;
  color:%(red)s;font-weight:700;font-size:%(bf)smm;line-height:1}
.punct{font-size:%(bf)smm;line-height:1;margin:0 -0.5mm}
.work{height:14mm}
.choices{display:flex;flex-direction:column;gap:2mm;margin-top:2mm}
.ch{display:inline-flex;align-items:center;gap:3mm;font-size:20pt}
.let{display:inline-flex;align-items:center;justify-content:center;width:10mm;height:10mm;border:2px solid %(blue)s;border-radius:50%%;color:%(blue)s;font-weight:700;font-size:13pt}
.ch.key .let{background:%(red)s;border-color:%(red)s;color:#fff}
.big{font-size:20pt;display:flex;align-items:center}
.note{font-size:10.5pt;color:#222;margin-top:2mm;border-top:1px dotted #999;padding-top:1mm}
.note b{color:%(red)s}
.foot{font-size:11pt;color:#333;margin-top:4mm;border-top:1px solid #999;padding-top:2mm}
"""


def card(q, key):
    cls = 'q' + (' wide' if q.get('wide') else '') + (' review' if q.get('review') else '')
    pic = f'<div class="pic">{q["pic"]}</div>' if q.get('pic') else ''
    lines = ''.join(f'<div class="line">{frame(t, a, key)}</div>' for t, a in q.get('lines', []))
    body = f'<div class="body side">{pic}<div>{lines}</div></div>' if q.get('side') else pic + lines
    if q.get('work'):
        body += '<div class="work"></div>'
    if q.get('choices'):
        L = 'ABCD'
        body += '<div class="choices">' + ''.join(
            f'<span class="ch{" key" if key and c == q["answer"] else ""}"><span class="let">{L[i]}</span>{c}</span>'
            for i, c in enumerate(q['choices'])) + '</div>'
    if key:
        mk = '; '.join(f'{k} = {v}' for k, v in q['mistakes'].items())
        ans = q.get('ans') or q.get('answer')
        if q.get('choices'):
            ans = f'{"ABCD"[q["choices"].index(q["answer"])]} ({q["answer"]})'
        body += (f'<div class="note"><b>Answer: {ans}</b>. Mistakes: {mk}.'
                 + (f' Reteach: {q["reteach"]}' if q.get('reteach') else '') + f' <i>({q["lesson"]})</i></div>')
    return (f'<div class="{cls}"><div class="qh"><span class="num">{q["n"]}</span><b>{q["prompt"]}</b></div>{body}</div>')


def page(key):
    title = 'Weekly quiz: Week 1' + (' (key)' if key else '')
    foot = ('Read every question aloud. Students may point, say or write each answer. Questions 1 to 6: this week. '
            'Questions 7 and 8 (dashed): spaced review from Grade 1. 1 point each, 8 in all. '
            'Record in the assessment record, not on the site.' if key else 'Questions 7 and 8 are review.')
    css = CSS % dict(f4=font(400), f7=font(700), teal=TEAL, blue=BLUE, red=RED, bx=BOX_MM, bf=round(BOX_MM * 0.62, 1))
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>{css}</style></head><body><div class="page">'
            f'<div class="top"><div><h1>{title}</h1><div class="meta">Grade 2 · Place Value (G2.NBT.1) · Standard pacing · about 10 minutes</div></div>'
            f'<span class="tag">Weekly quiz</span></div>'
            f'<div class="name">Name: ______________________ &nbsp; Date: ____________</div>'
            f'<div class="grid">{"".join(card(q, key) for q in Q)}</div><div class="foot">{foot}</div></div></body></html>')


for key, fn in ((False, 'week1-quiz.html'), (True, 'week1-key.html')):
    open(os.path.join(HERE, fn), 'w', encoding='utf-8').write(page(key))
items = [dict(n=q['n'], lesson=q['lesson'], review=bool(q.get('review')), prompt=html.unescape(q['prompt']),
              kind='choice' if q.get('choices') else 'number', choices=q.get('choices', []),
              answer=q.get('answer') or [a for _, al in q['lines'] for a in al], mistakes=q['mistakes'],
              read_aloud=q['read'], answer_modes=['point', 'say', 'write']) for q in Q]
json.dump(dict(unit='G2.NBT.1', grade='G2', strand='Counting and Place Value', pacing='standard', week='W01',
               about='Weekly quiz pilot: blank items and keys only, no student data.', items=items),
          open(os.path.join(HERE, 'week1-items.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', HERE)
