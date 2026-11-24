"""G3 · Compare and order mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of whole bars of the same length (so the
mixed numbers line up), < > circles, mixed number cards with write-in order rows and a number line from 1 to 3."""
from lessons import SBOX, BOX, choices, _gd
from defs._w09_g3g4 import M, O, mbars, cmp, nl, xeq, cards2, order_row, bubble, says_t, ord_boxes, row, col
from defs._g4_fractions import barsm

ORD = lambda items, asc=True: col(cards2(items, fs=34, write=False, ch=96), ord_boxes(len(items), sym="<" if asc else ">", asc=asc), gap=10)

L = dict(
    id="G3_Compare_and_order_mixed_numbers", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Compare and order mixed numbers",
    ican="I can compare the wholes first, then the fractions, to compare and order mixed numbers.",
    ccss="3.NF.A.3, 4.NF.A.2",
    wrm="WRM Year 4 · Spring Block 3 · Step 5",
    warm_domains=["Fractions", "Add", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'What fraction is shaded? {barsm(5, 3, w=200, h=36)}<p class="frame">{SBOX} out of {SBOX}</p>', a="3/5", slide="What fraction is shaded?"),
             high=dict(q=f'How many fifths make 1 whole?<p class="big">{SBOX} fifths</p>', a="5", slide="How many fifths make 1 whole?")),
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
        vocab=[("whole number", "the number before the fraction"), ("mixed number", "wholes and a fraction, like 2 1/3"),
               ("compare", "decide which is greater")],
        svg=col(mbars([(2, 1), (1, 2)], 3, 3, unit=120), cmp(M(2, 1, 3), M(1, 2, 3), sym="&gt;"), gap=8),
        rule="First compare the wholes. The greater whole wins. If the wholes are the same, compare the fractions.",
        stem="First I compare the wholes. ___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Which is greater, 2 1/3 or 1 2/3?", svg=col(mbars([(2, 1), (1, 2)], 3, 3, unit=120, h=64, fs=32), cmp(M(2, 1, 3), M(1, 2, 3)), gap=10),
             a="2 1/3 > 1 2/3",
             notes="SAY: 'First I compare the wholes.' Point: 2 whole bars and 1 whole bar. '2 is greater than 1, so 2 1/3 is greater.' Show the bars: the blue row is longer. Write >."),
        dict(prompt="Which is smaller, 1 1/4 or 1 3/4?", svg=col(mbars([(1, 1), (1, 3)], 4, 2, unit=170, h=64, fs=32), cmp(M(1, 1, 4), M(1, 3, 4)), gap=10),
             a="1 1/4 < 1 3/4",
             notes="ASK: 'Are the wholes the same?' (Yes, 1 and 1.) SAY: 'If they are the same, I compare the fractions.' Same denominator: 1 quarter is less than 3 quarters. Write <."),
        dict(prompt="Order from smallest to greatest.", svg=ORD([M(3, 4, 6), M(5, 2, 6), M(1, 1, 6), M(3, 3, 6)]),
             a="1 1/6, 3 3/6, 3 4/6, 5 2/6",
             notes="THINK ALOUD: 'Wholes first: 3, 5, 1, 3. The smallest whole is 1, so 1 1/6 is first. The greatest whole is 5, so 5 2/6 is last.' Two have 3 wholes: 'Same wholes, so compare the fractions: 3/6 before 4/6.'"),
    ],
    wedo=[
        dict(prompt="Write &lt; or &gt;.", svg=col(mbars([(3, 2), (2, 4)], 5, 4, unit=96, h=60, fs=30), cmp(M(3, 2, 5), M(2, 4, 5)), gap=10),
             a="3 2/5 > 2 4/5",
             notes="Partner A says the wholes: '3 and 2.' Partner B decides: '3 is greater.' Both say: 'First I compare the wholes. 3 2/5 is greater than 2 4/5.' Check on the bars."),
        dict(prompt="The wholes are the same. Write &lt; or &gt;.", svg=col(cmp(M(4, 3, 8), M(4, 5, 8), fs=48), cmp(M(6, 7, 9), M(6, 2, 9), fs=48), gap=16),
             a="4 3/8 < 4 5/8 and 6 7/9 > 6 2/9",
             notes="ASK: 'Are the wholes the same?' (Yes.) 'So what do we compare?' (The fractions.) 'Same denominator: the greater numerator is greater.'"),
        dict(wide=True, prompt="Draw an arrow to each mixed number on the number line.", svg=col(cards2([M(2, 3, 4), M(1, 1, 4), M(2, 1, 4)], fs=30, write=False, ch=90), nl(4, 1, 3, w=560, fs=30, write=True), gap=12),
             a="1 1/4 is 1 step after 1; 2 1/4 is 1 step after 2; 2 3/4 is 3 steps after 2. Order: 1 1/4, 2 1/4, 2 3/4",
             notes="ASK: 'How many equal steps between 1 and 2?' (4: quarters.) Find the whole first, then count on the quarters. SAY: 'The further right, the greater.'"),
        dict(prompt="Tiny says 3 1/10 is less than 2 9/10. Do you agree?", svg=bubble("Tiny", [M(3, 1, 10), ("o", "&lt;"), M(2, 9, 10)], fs=46),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">I disagree because {SBOX}</p>', a="Disagree. 3 wholes is more than 2 wholes, so 3 1/10 > 2 9/10.",
             notes="Cold call: 'What did Tiny compare first?' (The fractions.) SAY: 'Compare the wholes first. 3 wholes beats 2 wholes.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the mixed numbers. Write &lt; or &gt;.", svg=mbars([(3, 1), (2, 1)], 2, 4, unit=80, h=60, labels=False),
             work=f'<p class="frame">{BOX} ◯ {BOX}</p>', a="3 1/2 > 2 1/2"),
        dict(stars=1, prompt="Write &lt; or &gt;.", svg=col(mbars([(2, 3), (2, 4)], 5, 3, unit=110, h=60, fs=30), cmp(M(2, 3, 5), M(2, 4, 5)), gap=10),
             a="2 3/5 < 2 4/5"),
        dict(stars=1, prompt="Compare the wholes. Write &lt; or &gt;.", svg=col(cmp(M(7, 1, 4), M(5, 1, 4), fs=46), cmp(M(13, 1, 9), M(6, 8, 9), fs=46), gap=16),
             a="7 1/4 > 5 1/4 and 13 1/9 > 6 8/9"),
        dict(stars=2, prompt="The wholes are the same. Write &lt; or &gt;.", svg=col(cmp(M(6, 2, 7), M(6, 5, 7), fs=46), cmp(M(9, 4, 5), M(9, 3, 5), fs=46), gap=16),
             a="6 2/7 < 6 5/7 and 9 4/5 > 9 3/5"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=ORD([M(2, 4, 5), M(7, 1, 5), (4, 5), M(2, 1, 5)]),
             a="4/5, 2 1/5, 2 4/5, 7 1/5"),
        dict(stars=2, prompt="Order from greatest to smallest.", svg=ORD([M(3, 5, 8), M(1, 7, 8), M(3, 1, 8), M(2, 3, 8)], asc=False),
             a="3 5/8, 3 1/8, 2 3/8, 1 7/8"),
        dict(stars=3, prompt="Dora and Amir compare 3 2/5 and 1 4/5. Who is right?",
             work='<p class="frame"><b>Dora:</b> “4/5 is greater than 2/5, so 1 4/5 is greater.”</p><p class="frame"><b>Amir:</b> “3 is greater than 1, so 3 2/5 is greater.”</p>' + choices(["Dora", "Amir"]) + f'<p class="frame">because {SBOX}</p>', a="Amir. Compare the wholes first: 3 > 1."),
        dict(stars=3, prompt="Write a mixed number that makes this true.", svg=row(xeq([M(2, 3, 5), "&lt;"], fs=44), ord_boxes(1, cap=False, bw=110, bh=96), xeq(["&lt;", M(4, 1, 5)], fs=44), gap=4),
             a="Any number between, e.g. 3, 3 1/5, 3 4/5, 2 4/5 or 4"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, add, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Compare proper fractions, same denominator: 3/8 &lt; 5/8.</li><li>Read &lt; and &gt;.</li><li>Read a mixed number: wholes and a part.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot compare 3/8 and 5/8, stay here. Run the TA pre-teach: bars of 3/8 and 5/8, the greater numerator is greater.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole number</b> = the number before the fraction</li><li><b>mixed number</b> = wholes and a fraction</li><li><b>compare</b> = decide which is greater</li></ul>
<h4>Teacher words</h4><ul><li>“Are the whole numbers the same?”</li><li>“Which is the greater whole number?”</li><li>“If the wholes are the same, what do you compare?”</li></ul>
<h4>Routine</h4><p>Read it, compare the wholes, (if equal) compare the fractions, write &lt; or &gt;, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Different wholes: the greater whole wins.</li><li>Same wholes: compare the fractions.</li><li>Order a set: sort by wholes, then by fractions.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares the fraction first (2 4/5 &gt; 3 1/5):</b> “Compare the wholes first. Is 2 or 3 bigger?”</li><li><b>&lt; and &gt; confused:</b> “The open mouth points to the bigger number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the wholes; partner B decides; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Agrees with Tiny:</b> “3 wholes beats 2 wholes.”</li><li><b>Miscounts on the line:</b> count the steps between two wholes aloud first.</li></ul>
<h4>If stuck</h4><p>Compare two proper fractions on bars first, then return to the mixed numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: compare the wholes, then the fractions, then write &lt; or &gt;. Leave the ★★★ problems until pair comparison is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 3/5 &lt; 2 4/5 and 4 1/2 &gt; 2 1/2. Shows: same-whole and different-whole compare.</li><li>1 1/4, 1 3/4, 2 1/4. Shows: orders by wholes, then fractions.</li></ul>
<h4>Show call</h4><p>True or false: 3 5/8 &lt; 3 5/6? “How do you know?” Use same-denominator pairs only on the board.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I compare the wholes.” “If they are the same, I compare the fractions.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real coins for the money row.")
L["learn_guide"] = _gd(point="Wholes first. Only if the wholes are equal, compare the fractions.",
                       ell="Pre-teach 3 words: whole number, mixed number, compare. Point to the whole number on each card.",
                       student="“First I compare the wholes. If they are the same, I compare the fractions.” Rehearse: choral, partner, alone.",
                       tier2="Keep two rows of bars side by side. The longer row is greater.")
for p, g in zip(L["prereq"], [
    _gd(point="Same denominator: the greater numerator is greater.", say="“Same size parts. Which has more?”",
        ell="Frame: “5/8 is greater than 3/8.”", tier2="Shade 3/8 and 5/8 on two strips and compare.",
        watch="Writing 3/8 > 5/8. Response: “The open mouth eats the bigger number.”",
        stuck="Gate: run the TA pre-teach (3/8 and 5/8 on bars) before the lesson."),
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
    _gd(point="Tiny compared the fractions, not the wholes.", say="“What did Tiny compare first?”", student="“I disagree. 3 wholes is more than 2 wholes.”",
        ell="Thumbs up or down for agree. Frame: “I disagree because ___.”", tier2="Draw 3 and 2 whole bars quickly.",
        watch="Agreeing because 9/10 is big. Response: “3 wholes beats 2 wholes.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read mixed numbers from bars, then compare.",
        steps="1. Count the full bars. 2. Count the halves in the last bar. 3. Write both. 4. Write &lt; or &gt;.",
        tell="“Count the full bars first. Is the last bar full?”", ell="Frame: “___ wholes and 1 half.”",
        tier2="Tick each full bar as you count it.", watch="Writing 7/2. Response: “Write it as wholes and a half.”"),
    _gd(point="Same wholes on bars: compare the fractions.",
        steps="1. Wholes: 2 and 2. 2. Compare 3/5 and 4/5. 3. Write &lt; or &gt;.",
        tell="“The wholes are the same. Look at the last bar.”", ell="Frame: “The wholes are the same, so I compare ___.”",
        tier2="Cover the full bars; compare only the last bars.", watch="Writing &gt;. Response: “Which last bar is longer?”"),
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
        tier2="Draw 3 bars and 1 bar.", watch="Choosing Dora. Response: “4/5 is less than 1 whole. 3 wholes is more.”",
        reveals="Whether the student puts the wholes before the fractions."),
    _gd(point="★★★ Find a number between.", student="“3 1/5 is greater than 2 3/5 and less than 4 1/5.”",
        steps="1. Look at both ends: 2 and 4 wholes. 2. Try 3 wholes. 3. Check both signs.",
        tell="“Any number with 3 wholes works.”", ell="Frame: “___ is between ___ and ___.”",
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
