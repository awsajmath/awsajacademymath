"""Weekly quiz pilot: Grade 2 Counting and Place Value, unit G2.NBT.1 Place Value, Week 1 (W01), Standard pacing.
Builds a paper and a key (HTML) for the student walkthrough. Blank items and keys only, no student data.

    cd lessons/_kit && python3 ../../handoff/weekly-quiz-pilot/build_week1_quiz.py

Week 1 lessons (Standard): Represent numbers to 100, Partition numbers to 100, Hundreds, Represent numbers to 1000.
Spaced review: Week 1 is the first unit of the Grade 2 year, so the 2 review questions come from the Grade 1
Counting and Place Value unit (G1.NBT.1): Compare numbers and 10 more, 10 less.
"""
import os, sys, base64
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, '..', '..', 'lessons', '_kit')
sys.path.insert(0, KIT)
import svg

TEAL = '#0F7C7A'
B = '<span class="box"></span>'
def font(w):
    p = os.path.join(KIT, 'fonts', f'andika-latin-{w}-normal.woff')
    return base64.b64encode(open(p, 'rb').read()).decode()

# Each item: n, lesson (source), prompt, picture (svg or ''), frame (answer line), choices, answer, read (read-aloud), key note
Q = [
    dict(lesson='Represent numbers to 100', prompt='Count the tens and ones. Write the number.', pic=svg.base10(4, 6),
         frame=f'{B} tens {B} ones<br>The number is {B}.', answer='4 tens 6 ones. 46.',
         read='Count the tens and ones. Write the number.',
         note='Mistake to watch: 64 (tens and ones swapped). Reteach: touch each rod, "10, 20, 30, 40", then count on the ones.'),
    dict(lesson='Represent numbers to 100', prompt='7 tens and 3 ones. Circle the number.', pic='',
         choices=['37', '73', '703'], answer='73',
         read='7 tens and 3 ones. Circle the number. 37, 73, 703.',
         note='37 = tens and ones swapped. 703 = wrote 70 and 3 side by side. Each wrong choice is a common mistake.'),
    dict(lesson='Partition numbers to 100', prompt='Partition 58.', pic='',
         frame=f'58 = {B} + {B}', answer='50 + 8',
         read='Partition 58. 58 equals blank plus blank.',
         note='Mistake to watch: 5 + 8 (digits, not values). Ask: "What is the 5 worth?"'),
    dict(lesson='Partition numbers to 100', prompt='Find the missing part.', pic='',
         frame=f'83 = 70 + {B}', answer='13',
         read='Find the missing part. 83 equals 70 plus blank.',
         note='Mistake to watch: 3 (forgets the 1 ten left over). Build 83, take away 7 tens: 1 ten and 3 ones are left.'),
    dict(lesson='Hundreds', prompt='Count in 100s. Write the missing numbers.', pic='',
         frame='<div class="track">' + ''.join(f'<span>{c}</span>' if c else B for c in ['100', '200', '', '400', '', '600']) + '</div>', answer='300 and 500',
         read='Count in hundreds. Write the missing numbers.',
         note='Mistake to watch: 201 or 210 (counts in 1s or 10s). Count the hundreds aloud with flats: 1 hundred, 2 hundred, 3 hundred.'),
    dict(lesson='Represent numbers to 1000', prompt='What number is shown?', pic=svg.base10_hto(3, 2, 5),
         frame=f'{B} hundreds<br>{B} tens<br>{B} ones<br>The number is {B}.', answer='3 hundreds 2 tens 5 ones. 325.',
         read='What number is shown? Count the hundreds, then the tens, then the ones.',
         note='Mistake to watch: 10 (counts every piece as 1). Ask: "What is one flat worth?"'),
    dict(lesson='Review: Compare numbers (Grade 1)', review=True, prompt='Write &lt;, &gt; or =.', pic='',
         frame=f'<span class="big">64 {B} 46</span>', answer='64 &gt; 46',
         read='Write less than, greater than, or equal to. 64 and 46.',
         note='Mistake to watch: &lt; (reads the ones digit first). Compare the tens first: 6 tens and 4 tens.'),
    dict(lesson='Review: 10 more, 10 less (Grade 1)', review=True, prompt='Complete the sentences.', pic='',
         frame=f'10 more than 34 is {B}.<br>10 less than 34 is {B}.', answer='44 and 24',
         read='Complete the sentences. 10 more than 34 is blank. 10 less than 34 is blank.',
         note='Mistake to watch: 35 and 33 (1 more, 1 less). Add or take 1 rod, not 1 cube.'),
]

CSS = """
@font-face{font-family:Andika;src:url(data:font/woff;base64,%s) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(data:font/woff;base64,%s) format('woff');font-weight:700}
@page{size:A4;margin:12mm}
body{font-family:Andika,sans-serif;margin:0;background:#fff;color:#111;font-size:15pt}
.page{width:186mm;margin:0 auto;padding:6mm 0}
.top{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid %s;padding-bottom:3mm;margin-bottom:4mm}
.tag{background:%s;color:#fff;border-radius:6px;padding:1mm 4mm;font-weight:700}
h1{font-size:19pt;margin:0}
.meta{font-size:12pt;color:#333}
.name{font-size:13pt}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.q{border:2px solid #333;border-radius:8px;padding:3mm;min-height:52mm;display:flex;flex-direction:column;break-inside:avoid}
.q.review{border-style:dashed}
.qh{display:flex;gap:3mm;align-items:baseline}
.num{background:%s;color:#fff;border-radius:50%%;min-width:9mm;height:9mm;display:inline-flex;align-items:center;justify-content:center;font-weight:700}
.play{margin-left:auto;font-size:11pt;color:#555}
.pic{margin:2mm 0;text-align:center}.pic svg{max-width:100%%;height:auto;max-height:34mm}
.ans{margin-top:auto;line-height:2.1}
.box{display:inline-block;width:15mm;height:11mm;border:1.5px solid #111;vertical-align:middle;margin:0 1mm;background:#fff}
.ch{display:inline-block;border:2px solid #333;border-radius:20px;padding:1mm 6mm;margin:0 2mm;font-size:17pt}
.big{font-size:20pt}
.track{display:flex;flex-wrap:wrap;gap:1mm;align-items:center}.track span{display:inline-flex;align-items:center;justify-content:center;width:12mm;height:11mm;border:1.5px solid #111;font-size:15pt}.track .box{margin:0;width:12mm}
.keyans{color:#B3261E;font-weight:700;font-size:15pt}
.note{font-size:11pt;color:#222;margin-top:1mm}
.src{font-size:10pt;color:#666}
.foot{font-size:11pt;color:#333;margin-top:4mm;border-top:1px solid #999;padding-top:2mm}
"""

def card(i, q, key):
    rv = ' review' if q.get('review') else ''
    pic = f'<div class="pic">{q["pic"]}</div>' if q['pic'] else ''
    if q.get('choices'):
        body = ''.join(f'<span class="ch">{c}</span>' for c in q['choices'])
    else:
        body = q.get('frame', '')
    extra = ''
    if key:
        extra = (f'<div class="keyans">Answer: {q["answer"]}</div><div class="note">{q["note"]}</div>'
                 f'<div class="src">{q["lesson"]} · Read aloud: "{q["read"]}"</div>')
    return (f'<div class="q{rv}"><div class="qh"><span class="num">{i}</span><b>{q["prompt"]}</b>'
            f'<span class="play" title="read aloud">&#128264;</span></div>{pic}<div class="ans">{body}</div>{extra}</div>')

def page(key):
    title = 'Weekly quiz: Week 1' + (' (key)' if key else '')
    cards = ''.join(card(i + 1, q, key) for i, q in enumerate(Q))
    foot = ('Students may point, say or write each answer. Read every question aloud. Questions 1 to 6: this week. '
            'Questions 7 and 8 (dashed): spaced review from Grade 1. Score 1 point each, 8 in all. '
            'Record in the assessment record, not on the site.' if key else
            'Questions 7 and 8 are review.')
    css = CSS % (font(400), font(700), TEAL, TEAL, TEAL)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>{css}</style></head><body><div class="page">'
            f'<div class="top"><div><h1>{title}</h1><div class="meta">Grade 2 · Place Value (G2.NBT.1) · Standard pacing · about 10 minutes</div></div>'
            f'<span class="tag">Weekly quiz</span></div>'
            f'<div class="name">Name: ______________________ &nbsp; Date: ____________</div><br>'
            f'<div class="grid">{cards}</div><div class="foot">{foot}</div></div></body></html>')

for key, fn in ((False, 'week1-quiz.html'), (True, 'week1-key.html')):
    open(os.path.join(HERE, fn), 'w', encoding='utf-8').write(page(key))
print('wrote', HERE)
