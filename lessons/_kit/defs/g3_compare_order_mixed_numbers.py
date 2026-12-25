"""G3 · Compare and order mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of whole bars of the same length (so the
mixed numbers line up), < > circles, mixed number cards with write-in order rows and a number line from 1 to 3."""
from lessons import SBOX, BOX, choices, _gd as _gd_old  # noqa: F401
from defs._yb18 import nc, gd as _gd, upgrade, Wm, wq, calc as wcalc
from defs._yb24 import finish as yfinish, fwords
from lessons import coins_svg
import svg as SV
from defs._w09_g3g4 import M, O, mbars, cmp, nl, xeq, cards2, order_row, bubble, says_t, ord_boxes, row, col
from defs._g4_fractions import barsm


def cmp(a, b, fs=42, sym=None):
    """a ○ b with a BIG write-in circle (yb27): the circle is 2 × the digit size, so the sheet sizes the picture by
    the circle and two comparisons can share a row."""
    from defs._g4_fractions import _tok, _tok_w
    import svg as _s
    r = fs * 1.0
    wa, wb = _tok_w(a, fs), _tok_w(b, fs)
    cy = fs * 1.3 + 4
    x = 8
    body = _tok(x, cy, a, fs); x += wa + 14
    body += f'<circle cx="{x + r:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="#222" stroke-width="2.8"/>'
    if sym:
        body += f'<text x="{x + r:.1f}" y="{cy + fs*0.36:.1f}" font-family="Andika, sans-serif" font-size="{fs*1.05:.0f}" font-weight="700" text-anchor="middle">{sym}</text>'
    x += 2 * r + 14
    body += _tok(x, cy, b, fs); x += wb
    out = _s._svg(round(x + 8), round(cy + fs * 1.3 + 6), body)
    return out if sym else out.replace('<svg ', '<svg data-write="1" ', 1)


CMPI = lambda a, b, fs=46: cmp(a, b, fs=fs)
ORD = lambda items, asc=True: col(cards2(items, fs=34, write=False, ch=96), ord_boxes(len(items), sym="<" if asc else ">", asc=asc), gap=10)

L = dict(
    id="G3_Compare_and_order_mixed_numbers", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Compare and order mixed numbers",
    ican="I can compare the wholes first, then the fractions, to compare and order mixed numbers.",
    ccss="3.NF.A.3, 4.NF.A.2",
    wrm="WRM Year 4 · Spring Block 3 · Step 5",
    warm_domains=["Time", "Add", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'Half past 7.<p class="big">7:{SBOX}</p>', a="30", slide="Half past 7 = 7:___"),
             high=dict(q=f'Quarter to 5.<p class="big">4:{SBOX}</p>', a="45", slide="Quarter to 5 = 4:___")),
        dict(low=dict(q=f'<p class="big">46 + 38 = {SBOX}</p>', a="84", slide="46 + 38 = ___"),
             high=dict(q=f'<p class="big">345 + 278 = {SBOX}</p>', a="623", slide="345 + 278 = ___")),
        dict(low=dict(q=f'<p class="big">6 × 4 = {SBOX}</p>', a="24", slide="6 × 4 = ___"),
             high=dict(q=f'<p class="big">8 × 7 = {SBOX}</p>', a="56", slide="8 × 7 = ___")),
        dict(low=dict(q=f'2 quarters.<p class="big">{SBOX} ¢</p>', a="50¢", slide="2 quarters = ___ cents"),
             high=dict(q=f'3 quarters and 2 dimes.<p class="big">{SBOX} ¢</p>', a="95¢", slide="3 quarters and 2 dimes = ___ cents")),
    ],
    prereq=[
        dict(q=f'Write &lt; or &gt;. {cmp((3, 8), (5, 8), fs=26)}', a="3/8 < 5/8", slide="Write < or >: 3/8 ○ 5/8"),
        dict(q=f'Write &lt; or &gt;. <p class="big">7 ◯ 4</p>', a="7 > 4", slide="Write < or >: 7 ○ 4"),
        dict(q=f'{mbars([(2, 1)], 4, 3, unit=110, h=56, labels=False)}<p class="frame">{SBOX} wholes and {SBOX} quarter</p>', a="2 wholes and 1 quarter: 2 1/4",
             slide="What mixed number is shown?"),
    ],
    intro=dict(
        vocab=[("whole number", "the number before the fraction"), ("mixed number", "wholes and a fraction"),
               ("compare", "decide which is greater")],
        svg=col(nc(mbars([(2, 1), (1, 2)], 3, 3, unit=120)), cmp(M(2, 1, 3), M(1, 2, 3), sym="&gt;"), gap=8),
        rule="First compare the wholes. The greater whole wins. If the wholes are the same, compare the fractions.",
        stem="First I compare the wholes. ___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Which is greater, 2 1/3 or 1 2/3?", svg=col(nc(mbars([(2, 1), (1, 2)], 3, 3, unit=58, h=58, fs=28)), CMPI(M(2, 1, 3), M(1, 2, 3), fs=46), gap=8),
             a="2 1/3 > 1 2/3",
             notes="SAY: 'First I compare the wholes.' Point: 2 whole bars and 1 whole bar. '2 is greater than 1, so 2 1/3 is greater.' Show the bars: the blue row is longer. Write >."),
        dict(prompt="Which is smaller, 1 1/4 or 1 3/4?", svg=col(nc(mbars([(1, 1), (1, 3)], 4, 2, unit=80, h=58, fs=28)), CMPI(M(1, 1, 4), M(1, 3, 4), fs=46), gap=8),
             a="1 1/4 < 1 3/4",
             notes="ASK: 'Are the wholes the same?' (Yes, 1 and 1.) SAY: 'If they are the same, I compare the fractions.' Same denominator: 1 quarter is less than 3 quarters. Write <."),
        dict(prompt="Order from smallest to greatest.", svg=ORD([M(3, 4, 6), M(5, 2, 6), M(1, 1, 6), M(3, 3, 6)]),
             a="1 1/6, 3 3/6, 3 4/6, 5 2/6",
             notes="THINK ALOUD: 'Wholes first: 3, 5, 1, 3. The smallest whole is 1, so 1 1/6 is first. The greatest whole is 5, so 5 2/6 is last.' Two have 3 wholes: 'Same wholes, so compare the fractions: 3/6 before 4/6.'"),
    ],
    wedo=[
        dict(prompt="Write &lt; or &gt;.", svg=col(nc(mbars([(3, 2), (2, 4)], 5, 4, unit=56, h=58, fs=28)), CMPI(M(3, 2, 5), M(2, 4, 5), fs=46), gap=8),
             a="3 2/5 > 2 4/5",
             notes="Partner A says the wholes: '3 and 2.' Partner B decides: '3 is greater.' Both say: 'First I compare the wholes. 3 2/5 is greater than 2 4/5.' Check on the bars."),
        dict(prompt="The wholes are the same. Write &lt; or &gt;.", svg=col(cmp(M(4, 3, 8), M(4, 5, 8), fs=48), cmp(M(6, 7, 9), M(6, 2, 9), fs=48), gap=16),
             a="4 3/8 < 4 5/8 and 6 7/9 > 6 2/9",
             notes="ASK: 'Are the wholes the same?' (Yes.) 'So what do we compare?' (The fractions.) 'Same denominator: the greater numerator is greater.'"),
        dict(wide=True, prompt="Draw an arrow to each mixed number on the number line.", svg=col(cards2([M(2, 3, 4), M(1, 1, 4), M(2, 1, 4)], fs=30, write=False, ch=90), nl(4, 1, 3, w=560, fs=30, write=True), gap=12),
             a="1 1/4 is 1 step after 1; 2 1/4 is 1 step after 2; 2 3/4 is 3 steps after 2. Order: 1 1/4, 2 1/4, 2 3/4",
             notes="ASK: 'How many equal steps between 1 and 2?' (4: quarters.) Find the whole first, then count on the quarters. SAY: 'The further right, the greater.'"),
        dict(prompt="Amna says 3 1/10 is less than 2 9/10. Do you agree?", svg=bubble("Amna", [M(3, 1, 10), ("o", "&lt;"), M(2, 9, 10)], fs=46),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">I disagree because {SBOX}</p>', a="Disagree. 3 wholes is more than 2 wholes, so 3 1/10 > 2 9/10.",
             notes="Cold call: 'What did Amna compare first?' (The fractions.) SAY: 'Compare the wholes first. 3 wholes beats 2 wholes.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the mixed numbers. Write &lt; or &gt;.", svg=mbars([(3, 1), (2, 1)], 2, 4, unit=64, h=44, labels=False).replace("data-write=\"1\" ", ""),
             work=f'<p class="frame">{BOX} ◯ {BOX}</p>', a="3 1/2 > 2 1/2"),
        dict(stars=1, prompt="Write &lt; or &gt;.", svg=col(nc(mbars([(1, 4), (1, 2)], 5, 2, unit=80, h=58, fs=28)), CMPI(M(1, 4, 5), M(1, 2, 5), fs=46), gap=8),
             a="1 4/5 > 1 2/5"),
        dict(stars=1, prompt="Compare the wholes. Write &lt; or &gt;.", svg=col(cmp(M(7, 1, 4), M(5, 1, 4), fs=46), cmp(M(13, 1, 9), M(6, 8, 9), fs=46), gap=16),
             a="7 1/4 > 5 1/4 and 13 1/9 > 6 8/9"),
        dict(stars=2, prompt="The wholes are the same. Write &lt; or &gt;.", svg=col(cmp(M(6, 2, 7), M(6, 5, 7), fs=46), cmp(M(9, 4, 5), M(9, 3, 5), fs=46), gap=16),
             a="6 2/7 < 6 5/7 and 9 4/5 > 9 3/5"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=ORD([M(2, 4, 5), M(7, 1, 5), (4, 5), M(2, 1, 5)]),
             a="4/5, 2 1/5, 2 4/5, 7 1/5"),
        dict(stars=2, prompt="Order from greatest to smallest.", svg=ORD([M(3, 5, 8), M(1, 7, 8), M(3, 1, 8), M(2, 3, 8)], asc=False),
             a="3 5/8, 3 1/8, 2 3/8, 1 7/8"),
        dict(stars=3, prompt="Dana and Amir compare 3 2/5 and 1 4/5. Who is right?",
             work='<p class="frame"><b>Dana:</b> “4/5 is greater than 2/5, so 1 4/5 is greater.”</p><p class="frame"><b>Amir:</b> “3 is greater than 1, so 3 2/5 is greater.”</p>' + choices(["Dana", "Amir"]) + f'<p class="frame">because {SBOX}</p>', a="Amir. Compare the wholes first: 3 > 1."),
        dict(stars=3, prompt="Write a mixed number that makes this true.", svg=row(xeq([M(2, 3, 5), "&lt;"], fs=44), ord_boxes(1, cap=False, bw=110, bh=96), xeq(["&lt;", M(4, 1, 5)], fs=44), gap=4),
             a="Any mixed number between, e.g. 2 4/5, 3 1/5, 3 4/5 or 4 1/10"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Write &lt; or &gt;.", svg=row(cmp(M(2, 3, 5), M(2, 4, 5), fs=44), cmp(M(4, 1, 2), M(2, 1, 2), fs=44), gap=60),
             a="2 3/5 < 2 4/5 and 4 1/2 > 2 1/2"),
        dict(wide=True, work="", prompt="Order from smallest to greatest.", svg=ORD([M(1, 3, 4), M(2, 1, 4), M(1, 1, 4)]),
             a="1 1/4, 1 3/4, 2 1/4"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 5 · Compare and order mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1S393yYtiUF3nEUhWj4KHA5kn7mw72Zze/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To compare mixed numbers, compare the whole numbers first, and only if they are equal compare the fractions: “First I compare the wholes. If they are the same, I compare the fractions.”</p>
<div class="dnm"><b>Do not miss:</b> the greater whole wins. Equal wholes: the greater fraction wins (same denominator).</div>
<h4>Key model</h4><p>Rows of whole bars of the same length, or a number line: the longer row is greater.</p>
<h4>Avoid</h4><p>Different denominators. Converting to improper fractions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, add, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Compare proper fractions, same denominator: 3/8 &lt; 5/8.</li><li>Read &lt; and &gt;.</li><li>Read a mixed number: wholes and a part.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot compare 3/8 and 5/8, stay here. Run the instructional assistant pre-teach: bars of 3/8 and 5/8, the greater numerator is greater.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole number</b> = the number before the fraction</li><li><b>mixed number</b> = wholes and a fraction</li><li><b>compare</b> = decide which is greater</li></ul>
<h4>Teacher words</h4><ul><li>“Are the whole numbers the same?”</li><li>“Which is the greater whole number?”</li><li>“If the wholes are the same, what do you compare?”</li></ul>
<h4>Routine</h4><p>Read it, compare the wholes, (if equal) compare the fractions, write &lt; or &gt;, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Different wholes: the greater whole wins.</li><li>Same wholes: compare the fractions.</li><li>Order a set: sort by wholes, then by fractions.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares the fraction first (2 4/5 &gt; 3 1/5):</b> “Compare the wholes first. Is 2 or 3 bigger?”</li><li><b>&lt; and &gt; confused:</b> “The open mouth points to the bigger number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the wholes; partner B decides; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Agrees with Amna:</b> “3 wholes beats 2 wholes.”</li><li><b>Miscounts on the line:</b> count the steps between two wholes aloud first.</li></ul>
<h4>If stuck</h4><p>Compare two proper fractions on bars first, then return to the mixed numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: compare the wholes, then the fractions, then write &lt; or &gt;. Leave the ★★★ problems until pair comparison is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 3/5 &lt; 2 4/5 and 4 1/2 &gt; 2 1/2. Shows: same-whole and different-whole compare.</li><li>1 1/4, 1 3/4, 2 1/4. Shows: orders by wholes, then fractions.</li></ul>
<h4>Show call</h4><p>True or false: 3 5/8 &lt; 3 7/8? “How do you know?” Use same-denominator pairs only on the board.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I compare the wholes.” “If they are the same, I compare the fractions.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face and real coins.")
L["learn_guide"] = _gd(point="Wholes first. Only if the wholes are equal, compare the fractions.",
                       ell="Pre-teach 3 words: whole number, mixed number, compare. Point to the whole number on each card.",
                       student="“First I compare the wholes. If they are the same, I compare the fractions.” Rehearse: choral, partner, alone.",
                       tier2="Keep two rows of bars side by side. The longer row is greater.")
for p, g in zip(L["prereq"], [
    _gd(point="Same denominator: the greater numerator is greater.", say="“Same size parts. Which has more?”",
        ell="Frame: “5/8 is greater than 3/8.”", tier2="Shade 3/8 and 5/8 on two strips and compare.",
        watch="Writing 3/8 > 5/8. Response: “The open mouth eats the bigger number.”",
        stuck="Gate: run the instructional assistant pre-teach (3/8 and 5/8 on bars) before the lesson."),
    _gd(point="Read and write &lt; and &gt;.", say="“Read it: 7 is greater than 4.”",
        ell="Chorus: “greater than”, “less than”, with a hand mouth.", tier2="Forced choice: point to the bigger number, then open the mouth to it.",
        watch="Writing 7 &lt; 4. Response: “Which is bigger? The open side faces it.”"),
    _gd(point="A mixed number is wholes and a fraction.", say="“How many full bars? How many quarters more?”",
        ell="Frame: “___ wholes and ___ quarter.”", tier2="Touch each full bar and count: 1, 2. Then the part.",
        watch="Writing 9/4 or 2 1/3. Response: “Count the full bars, then the shaded parts of the last bar.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Different wholes: the greater whole wins.", say="“Which is the greater whole number?”",
        student="“First I compare the wholes. 2 is greater than 1, so 2 1/3 is greater.”",
        ell="Point to the 2 and the 1 as you say “wholes”.", tier2="Cover the fractions with a finger. Compare only the wholes.",
        steps="1. Find the wholes: 2 and 1. 2. The greater whole wins. 3. Write &gt;.",
        watch="Choosing 1 2/3 because 2/3 is bigger. Response: “Compare the wholes first.”"),
    _gd(point="Same wholes: compare the fractions.", say="“If the wholes are the same, what do you compare?”",
        student="“The wholes are the same. 1/4 is less than 3/4, so 1 1/4 is smaller.”",
        ell="Frame: “The wholes are the same, so I compare the fractions.”", tier2="Cover the wholes; compare the two fractions on the bars.",
        steps="1. Wholes: 1 and 1, the same. 2. Compare 1/4 and 3/4. 3. Write &lt;.",
        watch="Stopping because the wholes match. Response: “Same wholes, so look at the fractions.”"),
    _gd(point="Order a set: sort by wholes, then by fractions.", say="“Which has the smallest whole?”",
        student="“1 1/6 is the smallest because it has 1 whole.”",
        ell="Pre-teach “smallest, greatest”. Point left to right along the order row.", tier2="Give cards to move. Group by wholes first.",
        steps="1. Find the smallest whole. 2. Find the greatest whole. 3. Same wholes: compare fractions. 4. Write in order.",
        watch="Ordering by the fractions: 1/6, 2/6, 3/6, 4/6. Response: “Look at the wholes first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Different wholes on bars.", say="“Which row is longer?”", student="“3 2/5 is greater than 2 4/5.”",
        ell="Partner A: “The wholes are ___.” Partner B: “___ is greater.”", tier2="Count the full bars in each row.",
        watch="Choosing 2 4/5 because 4/5 &gt; 2/5. Response: “Count the whole bars first.”"),
    _gd(point="Same wholes: compare the numerators.", say="“Same denominator: the greater numerator is greater.”", student="“4 3/8 is less than 4 5/8.”",
        ell="Frame: “The wholes are the same, so I compare ___.”", tier2="Cover the wholes with a sticky note.",
        watch="Writing &gt; for the first pair. Response: “3 eighths or 5 eighths: which is more?”"),
    _gd(point="Place mixed numbers on a number line.", say="“Find the whole first, then count on.”", student="“2 3/4 is 3 steps after 2.”",
        ell="Frame: “___ is ___ steps after ___.”", tier2="Count the steps between 1 and 2 aloud: 4 quarters.",
        steps="1. Find the whole. 2. Count on the quarters. 3. Draw the arrow.",
        watch="Counting the tick marks from 1 including the start. Response: “Count the jumps, not the lines.”"),
    _gd(point="Amna compared the fractions, not the wholes.", say="“What did Amna compare first?”", student="“I disagree. 3 wholes is more than 2 wholes.”",
        ell="Thumbs up or down for agree. Frame: “I disagree because ___.”", tier2="Draw 3 and 2 whole bars quickly.",
        watch="Agreeing because 9/10 is big. Response: “3 wholes beats 2 wholes.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read mixed numbers from bars, then compare.",
        steps="1. Count the full bars. 2. Count the halves in the last bar. 3. Write both. 4. Write &lt; or &gt;.",
        tell="“Count the full bars first. Is the last bar full?”", ell="Frame: “___ wholes and 1 half.”",
        tier2="Check off each full bar as you count it.", watch="Writing 7/2. Response: “Write it as wholes and a half.”"),
    _gd(point="Same wholes on bars: compare the fractions.",
        steps="1. Wholes: 1 and 1. 2. Compare 4/5 and 2/5. 3. Write &gt;.",
        tell="“The wholes are the same. Look at the last bar.”", ell="Frame: “The wholes are the same, so I compare ___.”",
        tier2="Cover the full bars; compare only the last bars.", watch="Writing &lt;. Response: “Which last bar is longer?”"),
    _gd(point="Different wholes: the fraction does not matter.",
        steps="1. Circle the wholes. 2. The greater whole wins. 3. Write the sign.",
        tell="“Look at 13 1/9 and 6 8/9. Do not be tricked by 8/9.”", ell="Point to the whole numbers. Say: “13 is greater than 6.”",
        tier2="Cover the fractions with a finger.", watch="Writing &lt; for 13 1/9 ○ 6 8/9. Response: “Compare the wholes first.”"),
    _gd(point="★★ Same wholes: compare numerators.",
        steps="1. Wholes the same? Yes. 2. Compare the numerators. 3. Write the sign.",
        tell="“Check the wholes, then the top numbers.”", ell="Frame: “6 2/7 is less than 6 5/7.”",
        tier2="Draw two quick bars for the fractions.", watch="Swapping the signs. Response: “The open mouth faces the bigger number.”"),
    _gd(point="★★ Order a mixed set with a proper fraction.",
        steps="1. 4/5 has 0 wholes: first. 2. Sort by wholes. 3. Same wholes: compare fractions. 4. Write in order.",
        tell="“A fraction with no whole is the smallest.”", ell="Pre-teach “smallest, greatest”.",
        tier2="Give cards to move.", watch="Putting 4/5 last. Response: “How many wholes does 4/5 have? 0.”"),
    _gd(point="★★ Order from greatest to smallest.",
        steps="1. Greatest whole first. 2. Two have 3 wholes: compare 5/8 and 1/8. 3. Write in order.",
        tell="“Start with the greatest. Read the arrow.”", ell="Frame: “The greatest is ___.”",
        tier2="Give cards to move.", watch="Ordering smallest first. Response: “Read the caption: greatest first.”"),
    _gd(point="★★★ Judge two reasons.", student="“I agree with Amir. Compare the wholes first.”",
        steps="1. Read both. 2. Compare the wholes: 3 and 1. 3. Choose who is right.",
        tell="“Who compared the wholes first?”", ell="Frame: “I agree with ___ because ___.”",
        tier2="Draw 3 bars and 1 bar.", watch="Choosing Dana. Response: “4/5 is less than 1 whole. 3 wholes is more.”",
        reveals="Whether the student puts the wholes before the fractions."),
    _gd(point="★★★ Find a mixed number between.", student="“3 1/5 is greater than 2 3/5 and less than 4 1/5.”",
        steps="1. Look at both ends: 2 and 4 wholes. 2. Try 3 wholes and a fraction. 3. Check both signs.",
        tell="“Any mixed number with 3 wholes works.”", ell="Frame: “___ is between ___ and ___.”",
        tier2="Use a number line from 2 to 5.", watch="Writing 2 1/5 (too small). Response: “Is 2 1/5 greater than 2 3/5?”",
        reveals="Uses wholes first to reason about a range."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Same-whole and different-whole compare.", ell="Read the prompt aloud. Frame: “___ is less than ___.”",
        tier2="Allow fraction strips.", watch="Comparing 4 1/2 and 2 1/2 by the fractions (equal). Response: “Compare the wholes.”",
        reveals="Compares the wholes first."),
    _gd(point="Order using wholes, then fractions.", ell="Frame: “The smallest is ___.”",
        tier2="Allow cards to move.", watch="1 3/4, 1 1/4, 2 1/4. Response: “Same wholes: compare 1/4 and 3/4.”",
        reveals="Sorts by wholes, then fractions."),
]): p["guide"] = g


# ---------- Year build yb27 (25 Nov): spaced 4-box warm-up (Qatari money), student line, intro / steps / tools on every
# problem, the WHY (wholes are worth more than any proper fraction), test formats (true or false, circle all that apply,
# explain why). Teacher wording has no slash fractions (yfinish). ----------
FL = lambda marks, den, to=3: {"k": "fractionlines", "dens": [den], "to": to, "marks": marks}
MX = lambda w, n, d: {"k": "mixedfrac", "whole": w, "num": n, "den": d}
NLd = lambda d, lo, hi: {"k": "numberline", "from": lo, "to": hi, "den": d, "labels": "all"}
TFP = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'

L["wedo"][1] = dict(prompt="True or false? Circle one.", svg=xeq([M(6, 7, 9), "&lt;", M(6, 2, 9)], fs=50), work=TFP,
                    a="False. The wholes are the same (6). 7/9 is greater than 2/9, so 6 7/9 > 6 2/9.")
L["youdo"][3] = dict(stars=2, prompt="Circle all the numbers greater than 3 2/4.",
                     work=choices(["3 3/4", "2 3/4", "4 1/4", "3 1/4"]), a="3 3/4 and 4 1/4")

WARM4 = [
    wcalc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("Write the time.", SV.clock(4, 45, r=70), "{B}"), "4:45", "Write the time: the hour hand is near 5, the minute hand on 9.", "Time", "last term"),
    Wm(wq("Count the money.", coins_svg([100, 25, 25]), "QR {B} and {B} dh"), "QR 1 and 50 dh",
       "Count the money: a QR 1 note, 25 dh, 25 dh. QR ___ and ___ dh", "Money", "last month"),
    wcalc("345 + 278 =", "623", "Addition", "last week"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we compare 3 eighths and 5 eighths.", tools=[{"k": "fractionlines", "dens": [8], "marks": ["3/8", "5/8"]}],
             steps=["The parts are the same size: eighths.", "3 eighths is fewer parts than 5 eighths.", "Write &lt;."],
             point="Same denominator means same-size parts, so more parts is more: 3 eighths &lt; 5 eighths."),
        dict(intro="In this problem we read &lt; and &gt;.", tools=[{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4, 7]}],
             steps=["Which is greater: 7 or 4?", "The open side faces 7.", "Write &gt;. Say “7 is greater than 4.”"],
             point="7 is further along the number line than 4, so 7 is greater."),
        dict(intro="In this problem we read a mixed number from bars.", tools=[MX(2, 1, 4)],
             steps=["Count the full bars: 2 wholes.", "Count the shaded parts in the last bar: 1 quarter.", "Write 2 1/4."]),
    ],
    "ido": [
        dict(intro="In this problem we compare 2 1/3 and 1 2/3.", tools=[FL(["2 1/3", "1 2/3"], 3), MX(2, 1, 3)],
             point="A fraction part is always less than 1 whole, so 2 wholes and a bit is more than 1 whole and a bit: the wholes decide."),
        dict(intro="In this problem the wholes are the same.", tools=[FL(["1 1/4", "1 3/4"], 4, 2)],
             point="Same wholes: the difference is only in the last bar, so we compare the fractions. 1 quarter &lt; 3 quarters."),
        dict(intro="In this problem we order 4 mixed numbers.", tools=[FL(["3 4/6", "5 2/6", "1 1/6", "3 3/6"], 6, 6)]),
    ],
    "wedo": [
        dict(intro="In this problem we compare 3 2/5 and 2 4/5 on bars.", tools=[FL(["3 2/5", "2 4/5"], 5, 4)],
             steps=["Count the whole bars: 3 and 2.", "3 wholes is more.", "Write &gt;."],
             point="2 4/5 is less than 3: it needs 1 more fifth to reach 3. So any 3 and a bit is greater."),
        dict(intro="In this problem we decide if a sentence is true or false.", tools=[FL(["6 7/9", "6 2/9"], 9, 7)],
             point="True or false: compare first, then check the sign. Same wholes (6), so 7 ninths &gt; 2 ninths: the sentence is false.",
             steps=["Wholes: 6 and 6, the same.", "Compare 7 ninths and 2 ninths: 7 ninths is greater.", "The sentence says less than: circle False."],
             say="“Read it: 6 and 7 ninths is less than 6 and 2 ninths. Is that true?”", student="“It is false. 6 7/9 is greater.”",
             ell="Pre-teach “true” (right) and “false” (wrong) with thumbs up and down.", tier2="Cover the 6s. Compare only the fractions on fraction strips.",
             watch="Circling True because the sign looks right. Response: “Work it out first. Which is greater?”"),
        dict(intro="In this problem we mark mixed numbers on a number line.", tools=[NLd(4, 1, 3)],
             point="On a number line the whole number tells us which part of the line; the fraction tells us how far past it. Further right is greater."),
        dict(intro="In this problem we check what Amna says.", tools=[FL(["3 1/10", "2 9/10"], 10, 4)],
             steps=["Find the wholes: 3 and 2.", "3 wholes is more than 2 and 9 tenths.", "Circle Disagree. Write why."],
             point="2 9/10 is 1 tenth less than 3, so it is still less than 3 1/10."),
    ],
    "youdo": [
        dict(intro="In this problem we read the bars and compare.", tools=[MX(3, 1, 2), FL(["3 1/2", "2 1/2"], 2, 4)]),
        dict(intro="In this problem the wholes are the same.", tools=[FL(["1 4/5", "1 2/5"], 5, 2)]),
        dict(intro="In this problem the wholes are different.", tools=[NLd(4, 5, 8)],
             point="Different wholes: the greater whole wins, even when the other fraction looks big (8 ninths is still less than 1 whole)."),
        dict(intro="In this problem we circle every number greater than 3 2/4.", tools=[FL(["3 2/4", "3 3/4", "2 3/4", "4 1/4", "3 1/4"], 4, 5)],
             point="Circle all that apply: test each number. Compare the wholes first, then the quarters.",
             steps="1. Look at each number. 2. Wholes: is it 3, more or less? 3. 4 wholes: greater. 2 wholes: less. 4. 3 wholes: compare the quarters with 2 quarters. 5. Circle 3 3/4 and 4 1/4.",
             tell="“There may be more than one answer. Check every number.”",
             ell="Frame: “___ is greater than 3 2/4 because ___.”", tier2="Mark 3 2/4 on a number line in quarters; circle the numbers to its right.",
             watch="Circling only one, or circling 3 1/4. Response: “Check each number. 1 quarter or 2 quarters: which is more?”"),
        dict(intro="In this problem we order from smallest to greatest.", tools=[FL(["2 4/5", "7 1/5", "4/5", "2 1/5"], 5, 7)]),
        dict(intro="In this problem we order from greatest to smallest.", tools=[FL(["3 5/8", "1 7/8", "3 1/8", "2 3/8"], 8, 4)]),
        dict(intro="In this problem we decide who is right and explain why.", tools=[FL(["3 2/5", "1 4/5"], 5, 4)]),
        dict(intro="In this problem we find a number between two mixed numbers.", tools=[NLd(5, 2, 5)]),
    ],
    "exit": [
        dict(intro="In this problem we compare two pairs.", tools=[FL(["2 3/5", "2 4/5"], 5)],
             steps=["Compare the wholes.", "If they are the same, compare the fractions.", "Write &lt; or &gt;."]),
        dict(intro="In this problem we order 3 mixed numbers.", tools=[FL(["1 3/4", "2 1/4", "1 1/4"], 4)],
             steps=["Find the smallest whole.", "Same wholes: compare the quarters.", "Write in order."]),
    ],
}, WARM4, "In this lesson we will compare and order mixed numbers. We look at the whole numbers first.",
   "Multiplication chart for 7 × 6; a clock to move; a QR 1 note and 25 dh coins; the column grid for 345 + 278.",
   learn=dict(intro="In this part we learn 3 words: whole number, mixed number, compare.",
              point="The fraction in a mixed number is always less than 1 whole, so the whole numbers decide first. Only when the wholes are the same do the fractions decide."))
# Visual / concrete support card for every problem (26 Nov). Fractions in words (fwords stacks any left).
S = lambda concrete, visual, say, ideas, tools: _gd_old(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
_SUP = {
    "prereq": [
        S(["Take 2 fraction strips cut into eighths.", "Shade 3 eighths on one, 5 eighths on the other.", "Lay them side by side."], ["Draw 2 bars of 8 equal parts.", "Shade 3 and 5 parts.", "The longer shading is greater."],
          "“Same size parts. 5 parts is more than 3 parts.”", "Use 8 cubes: 3 red, then 5 red.", [{"k": "fractionlines", "dens": [8], "marks": ["3/8", "5/8"]}]),
        S(["Make a tower of 7 cubes and a tower of 4 cubes.", "Put the open hand mouth toward the taller tower."], ["Draw a number line 0 to 10.", "Mark 4 and 7. 7 is further right."],
          "“7 is greater than 4. The open side faces 7.”", "Read it aloud with a partner.", [{"k": "compare", "a": 7, "b": 4}]),
        S(["Take 3 paper strips cut into quarters.", "Shade 2 whole strips and 1 quarter.", "Count: 2 wholes and 1 quarter."], ["Check off each full bar.", "Count the parts in the last bar."],
          "“Full bars are wholes. The last bar shows the fraction.”", "Say it: “2 and 1 quarter.”", [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}]),
    ],
    "ido": [
        S(["Make 2 and 1 third with fraction strips: 2 full strips and 1 third.", "Make 1 and 2 thirds below it.", "Line them up: the top row is longer."],
          ["Draw the 2 rows of bars.", "Circle the whole bars in each row.", "2 wholes beats 1 whole."], "“Any fraction is less than 1 whole, so the wholes decide.”",
          "Cover the fractions and compare 2 and 1.", [{"k": "fractionlines", "dens": [3], "to": 3, "marks": ["2 1/3", "1 2/3"]}]),
        S(["Make 1 and 1 quarter and 1 and 3 quarters with strips.", "The 1 whole strips match.", "Compare the last strips: 1 quarter and 3 quarters."],
          ["Draw the 2 rows.", "Cross out the 2 whole bars: they are the same.", "Compare the shaded quarters."], "“Same wholes, so the fractions decide.”",
          "Use 4 cubes: 1 red, then 3 red.", [{"k": "fractionlines", "dens": [4], "to": 2, "marks": ["1 1/4", "1 3/4"]}]),
        S(["Write the 4 numbers on cards.", "Sort the cards by the whole number: 1, 3, 3, 5.", "The two 3s: compare 3 sixths and 4 sixths."],
          ["Draw a number line 0 to 6.", "Mark each number near its whole.", "Read them from left to right."], "“Wholes first. Same wholes: compare the sixths.”",
          "Order only 1 and 1 sixth, and 5 and 2 sixths first.", [{"k": "fractionlines", "dens": [6], "to": 6, "marks": ["3 4/6", "5 2/6", "1 1/6", "3 3/6"]}]),
    ],
    "wedo": [
        S(["Make 3 and 2 fifths and 2 and 4 fifths with fifth strips.", "Line them up at the start.", "Which row is longer?"], ["Count the whole bars: 3 and 2.", "Write the sign."],
          "“2 and 4 fifths needs 1 more fifth to make 3. So it is less.”", "Count on in fifths from 2 and 4 fifths to 3.", [{"k": "fractionlines", "dens": [5], "to": 4, "marks": ["3 2/5", "2 4/5"]}]),
        S(["Make 6 and 7 ninths and 6 and 2 ninths: 6 cubes each, then 7 and 2 red cubes.", "The 6s match.", "7 ninths is more."], ["Draw 2 bars of 9 parts.", "Shade 7 and 2.", "Is the sentence right?"],
          "“Work it out first. Then check the sign.”", "Say the sentence aloud: “6 and 7 ninths is less than 6 and 2 ninths.” Is it true?", [{"k": "fractionlines", "dens": [9], "to": 7, "marks": ["6 7/9", "6 2/9"]}]),
        S(["Make a floor number line from 1 to 3 with tape.", "Mark 4 equal steps between each whole.", "Stand on 1 and 1 quarter, 2 and 1 quarter, 2 and 3 quarters."],
          ["Draw the line from 1 to 3.", "Find the whole first.", "Count on the quarters and draw the arrow."], "“The whole tells us where to start. The quarters tell us how far.”",
          "Mark the halfway point between 1 and 2 first.", [{"k": "numberline", "from": 1, "to": 3, "den": 4, "labels": "all"}]),
        S(["Make 3 and 1 tenth: 3 full strips and 1 tenth.", "Make 2 and 9 tenths: 2 full strips and 9 tenths.", "Line them up: 3 and 1 tenth is longer."],
          ["Draw 3 bars and a bit, and 2 bars and almost 1 more.", "Compare the wholes."], "“Amna compared the tenths. We compare the wholes first.”",
          "2 and 9 tenths is 1 tenth less than 3.", [{"k": "fractionlines", "dens": [10], "to": 4, "marks": ["3 1/10", "2 9/10"]}]),
    ],
    "youdo": [
        S(["Make each row with half strips.", "Count the full strips, then the half."], ["Check off each full bar.", "Write wholes and 1 half for each row.", "Compare the wholes."],
          "“3 and 1 half. 2 and 1 half. 3 wholes is more.”", "Say each number aloud before you write.", [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 2}]),
        S(["Make 1 and 4 fifths and 1 and 2 fifths with strips.", "The 1 whole strips match.", "Compare 4 fifths and 2 fifths."], ["Cover the whole bars.", "Compare the last bars."],
          "“Same wholes: 4 fifths is more than 2 fifths.”", "Count the shaded parts in each last bar.", [{"k": "fractionlines", "dens": [5], "to": 2, "marks": ["1 4/5", "1 2/5"]}]),
        S(["Make 7 and 5 with cubes.", "Make 13 and 6 with cubes.", "The fractions are less than 1 cube each."], ["Circle the wholes: 7 and 5, 13 and 6.", "The greater whole wins."],
          "“8 ninths is less than 1 whole. 13 wholes beats 6 wholes.”", "Cover the fractions with a finger.", [{"k": "compare", "a": 13, "b": 6}]),
        S(["Make 3 and 2 quarters with strips.", "Make each other number and lay it under.", "Longer than 3 and 2 quarters: circle it."], ["Draw a number line 2 to 5 in quarters.", "Mark 3 and 2 quarters.", "Numbers to the right are greater."],
          "“Check every number. There can be more than one answer.”", "Start with 4 and 1 quarter: 4 wholes.", [{"k": "fractionlines", "dens": [4], "to": 5, "marks": ["3 2/4", "3 3/4", "2 3/4", "4 1/4", "3 1/4"]}]),
        S(["Write the 4 numbers on cards.", "4 fifths has 0 wholes: it goes first.", "Sort by wholes. The two 2s: compare 1 fifth and 4 fifths."], ["Draw a number line 0 to 8.", "Mark each number.", "Read left to right."],
          "“A fraction with no whole is the smallest.”", "Order the two 2s first.", [{"k": "fractionlines", "dens": [5], "to": 7, "marks": ["2 4/5", "7 1/5", "4/5", "2 1/5"]}]),
        S(["Write the 4 numbers on cards.", "Greatest whole first: the two 3s.", "Compare 5 eighths and 1 eighth."], ["Draw a number line 0 to 4.", "Mark each number.", "Read right to left."],
          "“Greatest first. Same wholes: compare the eighths.”", "Point to the arrow: greatest to smallest.", [{"k": "fractionlines", "dens": [8], "to": 4, "marks": ["3 5/8", "1 7/8", "3 1/8", "2 3/8"]}]),
        S(["Make 3 and 2 fifths and 1 and 4 fifths with strips.", "Line them up.", "Which row is longer?"], ["Draw 3 bars and a bit, and 1 bar and a bit.", "Circle the wholes."],
          "“4 fifths is less than 1 whole. 3 wholes is more than 1 whole and 4 fifths.”", "Read Amir's words aloud: do they compare the wholes?", [{"k": "fractionlines", "dens": [5], "to": 4, "marks": ["3 2/5", "1 4/5"]}]),
        S(["Make a floor number line from 2 to 5.", "Stand on 2 and 3 fifths, then on 4 and 1 fifth.", "Step anywhere between them: say the number."], ["Draw a number line from 2 to 5 in fifths.", "Mark both ends.", "Pick a point between."],
          "“Any mixed number with 3 wholes is between them.”", "Try 3 and 1 fifth first.", [{"k": "numberline", "from": 2, "to": 5, "den": 5, "labels": "all", "marks": ["2 3/5", "4 1/5"]}]),
    ],
    "exit": [
        S(["Make each pair with fraction strips.", "Compare the wholes. Same wholes: compare the fractions."], ["Draw the pair as bars.", "Which row is longer?"],
          "“Wholes first. Then the fractions.”", "Exit ticket: support only after the student tries alone.", [{"k": "fractionlines", "dens": [10], "to": 5, "marks": ["2 3/5", "2 4/5", "4 1/2", "2 1/2"]}]),
        S(["Write the 3 numbers on cards.", "Sort by wholes: 1, 1, 2.", "The two 1s: compare 1 quarter and 3 quarters."], ["Draw a number line 1 to 3 in quarters.", "Mark each number."],
          "“Smallest whole first. Same wholes: compare the quarters.”", "Exit ticket: support only after the student tries alone.", [{"k": "fractionlines", "dens": [4], "to": 3, "marks": ["1 3/4", "2 1/4", "1 1/4"]}]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd_old(intro="In this box we multiply 7 by 6.", steps=["Read 7 × 6.", "Use 5 × 6 = 30.", "Add 2 more 6s: 42."],
            point="7 × 6 is 7 groups of 6: 5 sixes and 2 more sixes.", ell="Frame: “7 × 6 = ___.”", tier2="Multiplication chart, 6s column.",
            watch="Writing 13 (adds). Response: “7 groups of 6, not 7 add 6.”", tools=[{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
            support=dict(concrete=["Make 7 rows of 6 counters.", "Count in 6s: 6, 12 ... 42."], visual=["Draw 7 rows of 6 dots.", "Ring 5 rows: 30. Add 2 rows: 12."],
                         say="“7 × 6 is 5 sixes and 2 more sixes.”", ideas="Start with 6 × 6 = 36, then add 6.", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}])),
    _gd_old(intro="In this box we read the time.", steps=["The minute hand is on 9: 45 minutes.", "The hour hand is just before 5: still 4.", "Write 4:45."],
            point="The hour hand has not reached 5, so the hour is still 4. The minute hand on 9 is 45 minutes past.", ell="Frame: “It is ___ : ___.”", tier2="A clock to move. Count in 5s round to 9.",
            watch="Writing 5:45. Response: “Has the hour hand reached 5?”", tools=[{"k": "clock", "time": "4:45"}],
            support=dict(concrete=["Use a real clock.", "Move the minute hand round in 5s to 9: 45.", "Look at the hour hand: before 5."], visual=["Draw the clock.", "Write 5, 10, 15 ... round the edge."],
                         say="“Quarter to 5 is 4:45.”", ideas="Show 4:00 first, then move to 4:45.", tools=[{"k": "clock", "time": "4:45"}])),
    _gd_old(intro="In this box we count the money.", steps=["The note is QR 1.", "25 dh + 25 dh = 50 dh.", "Write QR 1 and 50 dh."],
            point="QR 1 is 100 dh. The coins make 50 dh, half a riyal.", ell="Frame: “It is QR ___ and ___ dh.”", tier2="Real or paper QR 1 note and 25 dh coins.",
            watch="Writing QR 3 (counts each piece as 1). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25], "bills": [1]}],
            support=dict(concrete=["Put down a QR 1 note and 2 coins of 25 dh.", "Count the coins: 25, 50.", "Say: QR 1 and 50 dh."], visual=["Draw the note and 2 coins.", "Write 25 on each coin.", "Add the coins."],
                         say="“Count the note first, then the coins.”", ideas="Show that 4 coins of 25 dh make QR 1.", tools=[{"k": "coins", "coins": [25, 25], "bills": [1]}])),
    _gd_old(intro="In this box we add 345 and 278.", steps=["Ones: 5 + 8 = 13. Exchange 10 ones.", "Tens: 4 + 7 + 1 = 12. Exchange 10 tens.", "Hundreds: 3 + 2 + 1 = 6. Answer 623."],
            point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange.", ell="Frame: “345 + 278 = ___.”", tier2="Base 10 blocks on a place value mat.",
            watch="Writing 5113 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 345, "b": 278}, {"k": "pvchart", "digits": 345}],
            support=dict(concrete=["Make 345 and 278 with base 10 blocks.", "Put the ones together: exchange 10 ones.", "Put the tens together: exchange 10 tens.", "Count: 623."],
                         visual=["Draw a place value chart.", "Draw dots for each number.", "Ring 10 ones and 10 tens."], say="“We exchange when a place has 10 or more.”",
                         ideas="Round first: 350 + 280 = 630, so the answer is near 630.", tools=[{"k": "column", "op": "+", "a": 345, "b": 278}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

yfinish(L)
for _w in L["warm4"]: _w["guide"] = fwords(_w["guide"])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Mixed numbers are Grade 4 (4.NF.B.3c)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
