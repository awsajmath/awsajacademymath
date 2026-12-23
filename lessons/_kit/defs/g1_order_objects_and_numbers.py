"""G1 · Order objects and numbers.
Sources: WRM Y2 Autumn Block 1 Step 14 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: groups side by side with a name or letter underneath
(base 10, ten frames, bags of 10), a number line with big dots, and number cards.
Year build yb23 (24 Nov): spaced 4-box warm-up (no US coins), shorter answer frames (page cap 5), student line, intro and
tools on every problem."""
import svg
from lessons import SBOX, lines, choices
from defs._yb18 import gd as _gd   # notes remember their fields (the yb23 upgrade adds intro and tools)
from defs._w07_g1 import nl, eq, eqs, b10, tfn, bag, row_lab, cards, clock, balance

W = dict(W=640, fs=21)
ORDER3 = "{S}, {S}, {S}"


def slots(n):
    from defs._yb18 import slots as _sl
    return f'<div class="vis">{_sl(n, w=58, h=50, gap=20)}</div>'


L = dict(
    id="G1_Order_objects_and_numbers", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "cube"],
    grade="Grade 1",
    title="Order objects and numbers",
    ican="I can put groups of objects and numbers in order, from smallest to greatest and from greatest to smallest.",
    ccss="1.NBT.B.3",
    wrm="WRM Year 2 · Autumn Block 1 · Step 14",
    warm_domains=["Add", "Time", "Money", "Mass"],
    warm=[
        dict(low=dict(q=f'<p class="big">7 + 2 = {SBOX}</p>', a="9", slide="7 + 2 = ___"),
             high=dict(q=f'<p class="big">8 + 4 + 2 = {SBOX}</p>', a="14", slide="8 + 4 + 2 = ___")),
        dict(low=dict(q=f'What time is it? <div class="vis">{clock(11, r=44)}</div>{choices(["11 o\'clock", "1 o\'clock"])}', a="11 o'clock", slide="What time is it? 11 o'clock or 1 o'clock?"),
             high=dict(q=f'What time is it? <div class="vis">{clock(4, 30, r=44)}</div>{choices(["half past 4", "half past 5"])}', a="half past 4", slide="What time is it? Half past 4 or half past 5?")),
        dict(low=dict(q=f'Which coin is worth 1 dirham?{choices(["1 dh", "10 dh"])}', a="1 dh", slide="Which coin is worth 1 dirham?"),
             high=dict(q=f'3 coins of 1 dh and 1 coin of 5 dh<p class="big">{SBOX} dirhams</p>', a="8", slide="1 + 1 + 1 + 5 = ___ dirhams")),
        dict(low=dict(q=f'Which is <b>heavier</b>? <div class="vis">{balance(["apple"], ["banana"], 1)}</div>{choices(["apple", "banana"])}', a="apple", slide="Which is heavier: the apple or the banana?"),
             high=dict(q=f'The apple balances how many cubes? <div class="vis">{balance(["apple"], ["cube"] * 6, 0)}</div> {SBOX} cubes', a="6", slide="The apple balances ___ cubes.")),
    ],
    prereq=[
        dict(q=f'Circle the <b>smaller</b> number.{choices([45, 54])}', a="45", slide="Which is smaller: 45 or 54?"),
        dict(q=f'Circle the <b>greater</b> number.{choices([38, 83])}', a="83", slide="Which is greater: 38 or 83?"),
        dict(q=f'How many?<div class="vis">{b10(26, s=11)}</div><p class="big">{SBOX}</p>', a="26", slide="2 tens and 6 ones. How many?"),
    ],
    intro=dict(
        vocab=[("order", "put in a line by size"), ("smallest", "the least"), ("greatest", "the most")],
        svg=row_lab([(b10(12), "12"), (b10(25), "25"), (b10(31), "31")], gap=60),
        rule="Compare the tens to find the smallest and the greatest. If the tens are the same, compare the ones. Then write them in order.",
        stem="___ is the smallest. ___ is the greatest. In order: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Mona, Rami and Omar have bags of 10 balloons. Who has the most? Who has the fewest?",
             svg=row_lab([(bag(3, 5), "Mona"), (bag(3, 2), "Rami"), (bag(4, 0), "Omar")], gap=46),
             work=eqs("{S} has the most.", "{S} has the fewest."), a="Omar has the most (40). Rami has the fewest (32).",
             notes="THINK ALOUD: 'Count the bags first. Omar has 4 tens, the others have 3 tens. Omar has the most.' SAY: 'Mona and Rami have the same tens, so I compare the ones: 2 is less than 5. Rami has the fewest.'"),
        dict(prompt="Find 64, 58 and 68 on the number line. Write them from smallest to greatest.", svg=nl(55, 70, 15, labels="all", dots=[64, 58, 68], **W),
             work=eq(ORDER3), a="58, 64, 68",
             notes="SAY: 'Smallest is furthest left.' Point left to right: 58, 64, 68. ASK: 'Is the order the same as the tens and ones say?' (Yes: 5 tens first.)"),
        dict(prompt="Write 49, 45 and 47 in order.", work=eqs("{S} &lt; {S} &lt; {S}", "{S} &gt; {S} &gt; {S}"), a="45 &lt; 47 &lt; 49 · 49 &gt; 47 &gt; 45",
             notes="SAY: 'Same tens, so compare the ones: 5, 7, 9.' Model reading: '45 is less than 47, which is less than 49.' Then greatest first."),
    ],
    wedo=[
        dict(prompt="Which is the greatest? Which is the smallest?", svg=row_lab([(b10(54, s=11), "A"), (tfn(19, cell=17, per=1), "B"), (bag(5, 6), "C")], gap=40),
             work=eqs("A = {S} &nbsp; B = {S} &nbsp; C = {S}", "Greatest: {S} &nbsp; Smallest: {S}"), a="A = 54, B = 19, C = 56. Greatest: 56. Smallest: 19.",
             notes="SAY: 'Write how many first.' Partners count each picture. ASK: 'A and C both have 5 tens. What next?' (the ones)."),
        dict(prompt="Write from smallest to greatest.", work=f'<div class="vis">{cards([87, 78, 83])}</div>' + eq(ORDER3), a="78, 83, 87",
             notes="ASK: 'Which has the fewest tens?' (78). 'The other two both have 8 tens. Compare the ones.' Choral read the order."),
        dict(prompt="Write as numbers, then from smallest to greatest.", work=f'<p class="frame">forty-eight &nbsp; fourteen &nbsp; eighty-four</p>' + eq(ORDER3), a="14, 48, 84",
             notes="Write the digits under each word first. ASK: 'How many tens in fourteen?' (1). Partners order, then share."),
        dict(prompt="Write from smallest to greatest.", svg=__import__("defs._yb18", fromlist=["cards"]).cards([57, 12, 49, 75, 59], w=90, h=80, fs=40, gap=16), work=slots(5), a="12, 49, 57, 59, 75",
             notes="SAY: 'Find the smallest first, cross it out, then find the next.' ASK: '57 and 59 have the same tens. Which comes first?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write how many. Then write from smallest to greatest.", svg=row_lab([(bag(2, 2), "A"), (bag(1, 7), "B"), (bag(2, 6), "C")], gap=40),
             work=eqs("A = {S} &nbsp; B = {S} &nbsp; C = {S}", ORDER3), a="A = 22, B = 17, C = 26. 17, 22, 26"),
        dict(stars=1, prompt="Find 27, 22 and 30 on the number line. Write them from smallest to greatest.", svg=nl(20, 30, 10, labels="all", dots=[27, 22, 30], **W),
             work=eq(ORDER3), a="22, 27, 30"),
        dict(stars=1, prompt="Write in order.", work=f'<div class="vis">{cards([50, 15, 35])}</div>' + eqs("Greatest first: " + ORDER3, "Smallest first: " + ORDER3),
             a="50, 35, 15 · 15, 35, 50"),
        dict(stars=2, prompt="Write from greatest to smallest.", work=f'<div class="vis">{cards([68, 61, 64])}</div>' + eq(ORDER3), a="68, 64, 61"),
        dict(stars=2, prompt="Count each picture. Write the smallest number and the greatest number.", svg=__import__("defs._yb18", fromlist=["labeled"]).labeled([b10(23, s=14), b10(45, s=14), b10(55, s=14), b10(18, s=14)], gap=40),
             work=eqs("Smallest: {S} &nbsp; Greatest: {S}"), a="23, 45, 55, 18. Smallest: 18 (D). Greatest: 55 (C)."),
        dict(stars=2, prompt="Write from smallest to greatest.", svg=__import__("defs._yb18", fromlist=["cards"]).cards([31, 42, 29, 36, 9], w=90, h=80, fs=40, gap=16), work=slots(5), a="9, 29, 31, 36, 42"),
        dict(stars=3, prompt="Dhiyab says: “The number with more ones is always the greatest.” Always, sometimes or never?",
             work='<p class="frame"><span class="pick">Always</span> <span class="pick">Sometimes</span> <span class="pick">Never</span></p>' + lines(1),
             a="Sometimes. 24 &gt; 21 (more ones, same tens), but 19 &lt; 31 (more ones, fewer tens)."),
        dict(stars=3, prompt="Use two cards to make a number. Make 3 different numbers. Write them from smallest to greatest.", svg=cards([4, 9, 2]),
             work=eq(ORDER3), a="For example 24, 49, 92 (any 3 two-digit numbers from the cards, in order)."),
    ],
    exit=[
        dict(wide=True, prompt="Write from greatest to smallest: 73, 37, 70", work=eq(ORDER3), a="73, 70, 37"),
        dict(wide=True, prompt="Write from smallest to greatest: 58, 85, 8", work=eq(ORDER3), a="8, 58, 85"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 14 · Order objects and numbers"
L["guide_url"] = "https://drive.google.com/file/d/1sEkuzP6obu4rF-VVhlZ91GF-UIhb3Jak/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To order numbers, compare the tens to find the smallest and the greatest, use the ones when the tens are the same, then write them in a line: “___ is the smallest. ___ is the greatest.”</p>
<div class="dnm"><b>Do not miss:</b> read the instruction. “Smallest to greatest” and “greatest to smallest” give opposite orders.</div>
<h4>Key model</h4><p>Groups side by side as base 10 and bags of 10; a number line where the order is left to right.</p>
<h4>Avoid</h4><p>Ordering by the ones digit. Starting before reading which way to order.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: add, time, money, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>45 is smaller than 54.</li><li>83 is greater than 38.</li><li>Read base 10: 26.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot compare two numbers, compare pairs with rods before ordering three.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>order</b> = put in a line by size</li><li><b>smallest</b> = the least</li><li><b>greatest</b> = the most</li></ul>
<h4>Teacher words</h4><ul><li>“Which has the fewest tens? That is the smallest.”</li><li>“These have the same tens. What do we compare now?”</li><li>“Read the order aloud. Does it go up or down?”</li></ul>
<h4>Routine</h4><p>Read which way, find the smallest (or greatest), cross it out, find the next. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Balloons: most and fewest by counting bags of 10.</li><li>A number line: smallest is furthest left.</li><li>49, 45, 47: same tens, order by the ones, both ways.</li></ol>
<h4>Watch for</h4><ul><li><b>Orders by the ones:</b> “Tens first.”</li><li><b>Writes the wrong way:</b> “Read the instruction again. Smallest first?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the smallest, partner B finds the next. Swap. Read the whole order aloud together.</p>
<h4>Watch for</h4><ul><li><b>Misses a number in a list of 5:</b> “Cross out each number as you write it.”</li><li><b>Writes 4 for fourteen:</b> “Say it: four-teen. 1 ten and 4 ones.”</li></ul>
<h4>If stuck</h4><p>Put each number on a card and slide the cards into order.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep number cards, a 0 to 100 line and rods on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: tens first, smallest first, cross out as you go. Leave the lists of 4 or 5 (★★) and the reasoning (★★★) until ordering 3 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>73, 70, 37. Shows: orders greatest first; same tens.</li><li>8, 58, 85. Shows: a 1-digit number is the smallest.</li></ul>
<h4>Show call</h4><p>Show 26, 62, 6 and 60. “Write them from smallest to greatest.” (6, 26, 60, 62.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is the smallest. ___ is the greatest.” “In order: ___, ___, ___.”</p><h4>Support</h4><p>Number cards to slide, rods and cubes, and a 0 to 100 line on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point before they circle.")
L["learn_guide"] = _gd(point="Compare the tens to find the smallest and the greatest; use the ones when the tens are the same.",
                       ell="Pre-teach 3 words only: order, smallest, greatest. Line up 3 cube towers from smallest to greatest.",
                       student="“12 is the smallest. 31 is the greatest.” Rehearse: choral, partner, on your own.",
                       tier2="Give number cards to slide into order.")
for p, g in zip(L["prereq"], [
    _gd(point="Compare two numbers: 4 tens is less than 5 tens, so 45 is smaller.", say="“Which has more tens?”", ell="Frame: “45 is less than 54.”",
        tier2="Build both with rods.", watch="Circling 54 (bigger ones digit). Response: “Tens first. 4 tens or 5 tens?”",
        stuck="Gate: if students cannot compare two numbers, compare pairs with rods first."),
    _gd(point="Find the greater number.", say="“Tens first.”", ell="Frame: “___ is greater.”",
        tier2="Build both with rods.", watch="Choosing 38 because 8 &gt; 3. Response: “How many tens in 83?”"),
    _gd(point="Read base 10.", say="“Count the rods in 10s, then the ones.”", ell="Frame: “___ tens and ___ ones.”",
        tier2="Touch and count each rod.", watch="Writing 8. Response: “Each rod is 10.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Most and fewest in a story.", say="“Count the bags first.”", student="“Omar has the most. Rami has the fewest.”",
        ell="Teach “most” and “fewest” with cube towers.", tier2="Write the number under each picture first.",
        watch="Choosing Mona for the most because 5 ones. Response: “Who has more bags of 10?”"),
    _gd(point="Order on a number line.", say="“Smallest is furthest left.”", student="“58, 64, 68.”",
        ell="Point and say “left” and “right”.", tier2="Touch each dot from left to right.",
        watch="Writing 64 first. Response: “Which dot is furthest left?”"),
    _gd(point="Same tens: order by the ones, both ways.", say="“Same tens. Compare 5, 7 and 9.”", student="“45 is less than 47, which is less than 49.”",
        ell="Read each symbol aloud as words.", tier2="Write each number on a card.",
        watch="Using &lt; in the greatest first row. Response: “Greatest first means &gt;.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Order different pictures.", say="“Write how many first.”", student="“56 is the greatest. 19 is the smallest.”",
        ell="Frame: “___ is the greatest.”", tier2="Count each picture with a partner.",
        watch="Choosing A as greatest because it looks bigger. Response: “Count. Compare the ones.”"),
    _gd(point="Order three numbers with near digits.", say="“Fewest tens first. Same tens? Ones.”", student="“78, 83, 87.”",
        ell="Read the order aloud together.", tier2="Slide number cards.",
        watch="Writing 87, 83, 78. Response: “Smallest first.”"),
    _gd(point="Order numbers written as words.", say="“Write the digits first.”", student="“14, 48, 84.”",
        ell="Say each word slowly: four-teen, forty-eight.", tier2="Build each with rods.",
        watch="Writing 4 for fourteen. Response: “Fourteen is 1 ten and 4 ones.”"),
    _gd(point="Order five numbers.", say="“Find the smallest. Cross it out. Find the next.”", student="“12, 49, 57, 59, 75.”",
        ell="Frame: “The next is ___.”", tier2="Slide number cards.",
        watch="Missing a number. Response: “Cross out each one you write.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count, then order.", steps="1. Count A: 22. 2. Count B: 17. 3. Count C: 26. 4. Write 17, 22, 26.",
        tell="“Each bag is 10.”", ell="Frame: “___ is the smallest.”", tier2="Write each number under its picture first.",
        watch="Ordering A, B, C as shown. Response: “Which is the smallest?”"),
    _gd(point="Order on a number line.", steps="1. Find each dot. 2. The left dot is smallest. 3. Read left to right. 4. Write 22, 27, 30.",
        tell="“Smallest is furthest left.”", ell="Frame: “In order: ___, ___, ___.”", tier2="Touch each dot.",
        watch="Writing 27 first. Response: “Which dot is furthest left?”"),
    _gd(point="Order both ways.", steps="1. Find the greatest: 50. 2. Then 35, then 15. 3. Smallest first is the reverse. 4. Write 15, 35, 50.",
        tell="“Read which way first.”", ell="Point to “greatest first” and “smallest first”.", tier2="Slide number cards.",
        watch="Writing the same order twice. Response: “Smallest first or greatest first?”"),
    _gd(point="★★ Greatest first, same tens.", steps="1. All have 6 tens. 2. Compare the ones: 8, 4, 1. 3. Greatest first. 4. Write 68, 64, 61.",
        tell="“Same tens: look at the ones.”", ell="Frame: “___ is the greatest.”", tier2="Cover the tens.",
        watch="Writing 61 first. Response: “Greatest first.”"),
    _gd(point="★★ Find the smallest and greatest of four.", steps="1. Count each: 23, 45, 55, 18. 2. Fewest tens: 18. 3. Most tens: 55. 4. Write them.",
        tell="“Count the rods first.”", ell="Frame: “The smallest is ___.”", tier2="Write each number under its picture.",
        watch="Choosing B as greatest. Response: “B and C: compare the rods.”"),
    _gd(point="★★ Order five numbers.", steps="1. Smallest: 9. 2. Then 29. 3. Then 31, 36. 4. Greatest: 42.",
        tell="“A number with no tens is the smallest.”", ell="Frame: “The next is ___.”", tier2="Slide number cards.",
        watch="Putting 9 last because 9 is a big digit. Response: “How many tens in 9?”"),
    _gd(point="★★★ Always, sometimes or never.", steps="1. Try 24 and 21: more ones is greater. 2. Try 19 and 31: more ones is smaller. 3. So it is sometimes. 4. Write your examples.",
        tell="“Try it with numbers.”", ell="Frame: “Sometimes, because ___.”", tier2="Give two pairs to try.",
        watch="Saying always. Response: “Try 19 and 31.”", reveals="Knows the tens decide first. Skip if overloaded."),
    _gd(point="★★★ Make numbers, then order them.", steps="1. Make a number from 2 cards. 2. Make 2 more. 3. Compare the tens. 4. Write them smallest first.",
        tell="“The first card is the tens.”", ell="Frame: “I made ___.”", tier2="Give real cards to move.",
        watch="Using a card twice in one number. Response: “Each number uses 2 different cards.”", reveals="Builds and orders numbers. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Order greatest first.", reveals="73, 70, 37.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 37 first. Note it; do not correct during the exit ticket."),
    _gd(point="Order smallest first with a 1-digit number.", reveals="8, 58, 85.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Putting 8 last. Note it for the warm-up tomorrow."),
]): p["guide"] = g

# ---------- Year build yb23 (24 Nov): spaced warm-up, shorter frames (page cap 5), intro / tools ----------
from defs._yb18 import upgrade as _up, calc as _calc, Wm as _Wm, wq as _wq, big as _big, rect_parts as _rp
from defs._yb01 import nl100 as _nl100

L["ido"][2].update(work=eq("{S} &lt; {S} &lt; {S}"), a="45 &lt; 47 &lt; 49 (greatest first: 49, 47, 45)")
L["wedo"][0].update(prompt="Which is the greatest? Which is the smallest? Write the letters.", work=eqs("Greatest: {S} &nbsp; Smallest: {S}"),
                    a="C is the greatest (56). B is the smallest (19). A is 54.")
L["youdo"][0].update(prompt="Count each group. Write the numbers from smallest to greatest.", work=eq(ORDER3), a="A = 22, B = 17, C = 26. 17, 22, 26")
from defs._yb18 import cards as _bc
L["youdo"][2].update(svg=_bc([50, 15, 35], w=110, h=130, fs=56, gap=26), work=eqs("Greatest first: " + ORDER3), a="50, 35, 15")
L["youdo"][7]["svg"] = _bc([4, 9, 2], w=110, h=130, fs=56, gap=26)

WARM4 = [
    _calc("6 + 4 + 3 =", "13", "Addition", "fluency"),
    _Wm(_wq("How much is shaded?", _rp([1, 1, 1, 1], shaded=(0,), w=240, h=80), "{B} fourth"), "1 fourth", "How much is shaded?", "Fractions", "last week"),   # off-grade audit 27 Nov: was 1 third (thirds are 2.G.A.3; Grade 1 has halves and quarters, 1.G.A.3)
    _Wm(_big("8 + {B} = 10"), "2", "8 + ___ = 10", "Bonds to 10", "last month"),
    _Wm(_wq("What number is the arrow on?", _nl100(40), "{B}"), "40", "What number is the arrow on?", "Number line", "last term"),
]
BU = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
NL = lambda lo, hi, *m: {"k": "numberline", "from": lo, "to": hi, "marks": list(m)}
_up(L, {
    "prereq": [dict(intro="In this problem we find the smaller number.", tools=[BU(45), BU(54)]),
               dict(intro="In this problem we find the greater number.", tools=[BU(38), BU(83)]),
               dict(intro="In this problem we count tens and ones.", tools=[BU(26)])],
    "ido": [dict(intro="In this problem 3 children have bags of 10 balloons.", steps=["Count the bags: Omar has 4 tens.", "Mona and Rami have 3 tens.", "Compare the ones: 2 is less than 5.", "Omar has the most. Rami has the fewest."],
                 tools=[BU(35), BU(32), BU(40)]),
            dict(intro="In this problem we find 3 numbers on a number line.", steps=["Find 58, 64, 68 on the line.", "Smallest is furthest left.", "Write 58, 64, 68."], tools=[NL(55, 70, 64, 58, 68)]),
            dict(intro="In this problem the tens are the same.", steps=["All have 4 tens.", "Compare the ones: 5, 7, 9.", "Write 45 &lt; 47 &lt; 49."], tools=[NL(40, 50, 49, 45, 47)])],
    "wedo": [dict(intro="In this problem 3 pictures show numbers.", steps=["Count each: A 54, B 19, C 56.", "Fewest tens: B.", "A and C have 5 tens: compare the ones.", "C is the greatest."], tools=[BU(54), BU(19), BU(56)]),
             dict(intro="In this problem we order 3 number cards.", steps=["Fewest tens: 78.", "83 and 87 have 8 tens: compare the ones.", "Write 78, 83, 87."], tools=[NL(75, 90, 87, 78, 83)]),
             dict(intro="In this problem the numbers are words.", steps=["Write each as digits: 48, 14, 84.", "Compare the tens.", "Write 14, 48, 84."], tools=[BU(48), BU(14), BU(84)]),
             dict(intro="In this problem we order 5 numbers.", steps=["Find the smallest: 12. Cross it out.", "Next: 49, then 57, 59.", "Last: 75."], tools=[NL(10, 80, 57, 12, 49, 75, 59)])],
    "youdo": [dict(intro="In this problem we count bags of 10, then order.", tools=[BU(22), BU(17), BU(26)]),
              dict(intro="In this problem we use a number line.", tools=[NL(20, 30, 27, 22, 30)]),
              dict(intro="In this problem we order greatest first.", tools=[NL(10, 50, 50, 15, 35)]),
              dict(intro="In this problem the tens are the same.", tools=[NL(60, 70, 68, 61, 64)]),
              dict(intro="In this problem we count 4 pictures.", tools=[BU(23), BU(45), BU(55), BU(18)]),
              dict(intro="In this problem we order 5 numbers.", tools=[NL(0, 50, 31, 42, 29, 36, 9)]),
              dict(intro="In this problem we check Dhiyab's idea.", tools=[BU(24), BU(21), BU(19), BU(31)]),
              dict(intro="In this problem we make numbers from cards.", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 49}])],
    "exit": [dict(intro="In this problem we order greatest first.", steps=["Most tens: 73 and 70 (7 tens).", "73 is greater than 70.", "Write 73, 70, 37."]),
             dict(intro="In this problem we order smallest first.", steps=["8 has 0 tens: smallest.", "Then 58, then 85.", "Write 8, 58, 85."])],
}, WARM4, "In this lesson we will put numbers in order. We compare the tens first, then the ones.",
   "Make 10 first (6 + 4), then add 3; fold a strip into 3; fill a ten frame from 8; count in 10s along the line.",
   learn=dict(intro="In this part we learn 3 words: order, smallest, greatest.",
              point="Tens are worth more than ones, so the number with fewer tens is smaller. When the tens are the same, the ones decide."))


def _fix(sec, i, **kw):
    k = dict(L[sec][i]["guide"].kw); k.update(kw); L[sec][i]["guide"] = _gd(**k)


_fix("ido", 2, point="Same tens, so the ones decide: 5 ones is less than 7 ones, which is less than 9 ones.",
     watch="Writing 49 first. Response: “Smallest first. Which has the fewest ones?”")
_fix("wedo", 0, student="“C is the greatest. B is the smallest.”", ell="Frame: “___ is the greatest.” Point to the letter.")
_fix("youdo", 2, point="Greatest first: start with the most tens.", steps="1. Find the greatest: 50. 2. Then 35. 3. Then 15. 4. Write 50, 35, 15.",
     watch="Writing 15, 35, 50. Response: “Greatest first. Which is the most?”")


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, CMP, FB  # noqa: E402


def _ord(nums, big_first=False, say=None):
    s = sorted(nums, reverse=big_first)
    lo, hi = min(nums), max(nums)
    a, b = (lo // 10) * 10, ((hi // 10) + 1) * 10
    return S([f"Build {', '.join(map(str, nums))} with rods and cubes.", "Line them up. Compare the rods (tens) first.", "Same tens? Compare the cubes (ones)."],
             [f"Mark each number on a number line from {a} to {b}.", ("Read them from right to left: greatest first." if big_first else "Read them from left to right: smallest first.")],
             say or f"“{', '.join(map(str, s))}.”", [NL(a, b, marks=list(nums), step=1 if b - a <= 20 else 5, labels="all" if b - a <= 20 else None), HUND(list(nums))])


add_support(L, {
    "prereq": [
        S(["Build 45 and 54 with rods and cubes.", "45 has 4 rods. 54 has 5 rods.", "45 is smaller."], ["Find both on a hundred square.", "45 comes first."], "“Fewer tens: smaller.”",
          [CMP(45, 54), HUND([45, 54])]),
        S(["Build 38 and 83 with rods and cubes.", "83 has 8 rods. 38 has 3 rods.", "83 is greater."], ["Find both on a hundred square.", "83 comes later."], "“More tens: greater.”",
          [CMP(38, 83), HUND([38, 83])]),
        S(["Build 2 rods and 6 cubes.", "Count in 10s, then on: 26."], ["Write 2 under T and 6 under O."], "“2 tens and 6 ones is 26.”", [BUN(26), PV(26)]),
    ],
    "ido": [
        S(["Build Mona 35, Rami 32 and Omar 40 with rods and cubes.", "Omar has 4 rods: the most.", "Mona and Rami both have 3 rods. Rami has fewer cubes: the fewest."],
          ["Mark 32, 35 and 40 on a number line.", "Furthest right: most. Furthest left: fewest."], "“Compare the tens first. Then the ones.”",
          [BUN(35), BUN(32), BUN(40), NL(30, 40, marks=[32, 35, 40], labels="all")]),
        _ord([64, 58, 68]),
        _ord([49, 45, 47], say="“45 < 47 < 49. Same tens: compare the ones.”"),
    ],
    "wedo": [
        S(["Build A 54, B 19 and C 56 with rods and cubes.", "B has 1 rod: the smallest.", "A and C both have 5 rods. C has more cubes: the greatest."],
          ["Mark 19, 54 and 56 on a number line.", "Furthest right: greatest."], "“Tens first, then ones.”", [BUN(54), BUN(19), BUN(56), NL(10, 60, marks=[19, 54, 56], step=5)]),
        _ord([87, 78, 83]),
        S(["Say each word. Build it: forty-eight, fourteen, eighty-four.", "14 has 1 rod. 48 has 4. 84 has 8."], ["Write each as a number: 48, 14, 84.", "Mark them on a number line."],
          "“14, 48, 84.”", [BUN(48), BUN(14), BUN(84), HUND([14, 48, 84])]),
        _ord([57, 12, 49, 75, 59]),
    ],
    "youdo": [
        S(["Count each group: 22, 17, 26.", "Build them with rods and cubes.", "1 rod is the smallest. Then compare the 2-rod numbers."], ["Mark 17, 22 and 26 on a number line."],
          "“17, 22, 26.”", [BUN(22), BUN(17), BUN(26), NL(15, 30, marks=[17, 22, 26], labels="all")]),
        _ord([27, 22, 30]),
        _ord([50, 15, 35], big_first=True, say="“Greatest first: 50, 35, 15.”"),
        _ord([68, 61, 64], big_first=True, say="“Greatest first: 68, 64, 61.”"),
        S(["Count each picture: 23, 45, 55, 18.", "Build them with rods and cubes.", "Fewest rods: 18. Most rods: 55."], ["Mark the 4 numbers on a number line.", "Left end: smallest. Right end: greatest."],
          "“Smallest 18. Greatest 55.”", [BUN(18), BUN(55), NL(10, 60, marks=[18, 23, 45, 55], step=5)]),
        _ord([31, 42, 29, 36, 9]),
        S(["Build 24 and 21: same rods, 24 has more cubes. 24 is greater.", "Build 19 and 31: 19 has more cubes, but fewer rods. 31 is greater."], ["Draw both pairs as sticks and dots.", "Tens decide first."],
          "“More ones is only sometimes greater. Tens come first.”", [BUN(24), BUN(21), BUN(19), BUN(31)]),
        S(["Use cards 4, 9, 2.", "Make 3 numbers: for example 24, 49, 92.", "Build each with rods and cubes. Put them in order."], ["Write each number in a T and O chart.", "Order them by the tens digit."],
          "“Make 3 numbers. Order by the tens first.”", [PV(49), HUND([24, 49, 92])]),
    ],
    "exit": [
        _ord([73, 37, 70], big_first=True, say="“Greatest first: 73, 70, 37.”"),
        S(["Build 58, 85 and 8.", "8 has no rods: the smallest.", "85 has more rods than 58."], ["Mark 8, 58 and 85 on a hundred square."], "“8, 58, 85.”", [HUND([8, 58, 85]), BUN(58), BUN(85)]),
    ],
})

warm_guides(L, [
    W("In this box we add 6, 4 and 3.", ["Find 2 numbers that make 10: 6 and 4.", "10 + 3.", "Write 13."], "Make 10 first. Then add the last number.",
      "Frame: “6 and 4 make 10. 10 + 3 = ___.”", "Use a ten frame and counters.", "Writing 12 or 14. Response: “Make 10 first, then count on.”", [TF(10, 3)],
      S(["Put 6 and 4 counters on a ten frame: full.", "Put 3 on the next frame. Count: 13."], ["Draw 6, 4 and 3 dots.", "Loop 6 and 4. Then 10 + 3."], "“6 and 4 make 10.”", [TF(10, 3)])),
    W("In this box we name the shaded part.", ["Count the equal parts: 4.", "Count the shaded parts: 1.", "1 of 4 is 1 quarter."], "4 equal parts, 1 shaded: 1 quarter.",
      "Frame: “1 of 4 equal parts is shaded.”", "Fold a paper strip in half, then in half again.", "Writing 1 half. Response: “How many equal parts?”", [FB(4, 1)],
      S(["Fold a strip into 4 equal parts.", "Color 1 part."], ["Draw a bar in 4 equal parts.", "Shade 1."], "“4 equal parts. 1 is shaded: 1 quarter.”", [FB(4, 1)])),
    W("In this box we make 10 from 8.", ["Show 8 on a ten frame.", "Count the empty squares: 2.", "Write 2."], "8 and 2 make 10.",
      "Frame: “8 and ___ make 10.”", "Use a ten frame.", "Writing 18 (added). Response: “How many more to fill the frame?”", [TF(8), NL(0, 10, [8, 10, "+2"])],
      S(["Put 8 counters on a ten frame.", "Fill the empty squares: 2."], ["Draw a ten frame with 8 dots.", "Count the empty squares."], "“8 and 2 make 10.”", [TF(8)])),
    W("In this box we read a number line.", ["The line counts in 10s: 0, 10, 20 ...", "Follow the arrow down to a mark.", "Read the number: 40."], "This number line counts in 10s.",
      "Frame: “The arrow is on ___.”", "Put a finger on the arrow. Go straight down.", "Writing 30 or 50. Response: “Go straight down from the arrow.”", [NL(0, 100, step=10, marks=[40])],
      S(["Make a floor number line: 0, 10, 20 ... 100.", "Walk in 10s. Stop at 40."], ["Draw 4 sticks of 10.", "Count in 10s: 10, 20, 30, 40."], "“Count in 10s to the arrow: 40.”", [NL(0, 100, step=10, marks=[40])])),
])
L["warm4"][1]["a"] = "1 fourth"  # no slash fraction on the answer slide


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [6, 4, 3], "answer": 13}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[6, 10, "+4"], [10, 13, "+3"]]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "tenframe", "count": 8, "frames": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 10, "+2"]]}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "end": 100, "shade": [40]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 40, "to": 60, "marks": [45, 54]}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "numberline", "from": 30, "to": 90, "marks": [38, 83]}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 8}],
        [{"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}, {"k": "hundred", "end": 100, "shade": [26]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35, 40]}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}],
        [{"k": "numberline", "from": 55, "to": 70, "marks": [64, 58, 68]}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 4}],
        [{"k": "numberline", "from": 40, "to": 50, "marks": [49, 45, 47]}, {"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 9}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 10, "to": 60, "step": 5, "marks": [19, 54, 56]}, {"k": "base10", "a": 54, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 4}],
        [{"k": "numberline", "from": 75, "to": 90, "marks": [87, 78, 83]}, {"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 7}],
        [{"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}, {"k": "hundred", "shade": [14, 48, 84]}],
        [{"k": "numberline", "from": 10, "to": 80, "marks": [57, 12, 49, 75, 59]}, {"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 15, "to": 30, "labels": "all", "marks": [17, 22, 26]}, {"k": "base10", "a": 22, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 2}],
        [{"k": "numberline", "from": 20, "to": 30, "marks": [27, 22, 30]}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 7}],
        [{"k": "numberline", "from": 10, "to": 50, "marks": [50, 15, 35]}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "numberline", "from": 60, "to": 70, "marks": [68, 61, 64]}, {"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 8}],
        [{"k": "numberline", "from": 10, "to": 60, "step": 5, "marks": [18, 23, 45, 55]}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 3}],
        [{"k": "numberline", "from": 0, "to": 50, "marks": [31, 42, 29, 36, 9]}, {"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 1}],
        [{"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 4}, {"k": "hundred", "end": 100, "shade": [24]}],
        [{"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 4}, {"k": "hundred", "shade": [24, 49, 92]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 30, "to": 80, "step": 5, "marks": [73, 37, 70]}, {"k": "base10", "a": 73, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 3}],
        [{"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 8}, {"k": "hundred", "shade": [8, 58, 85]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "tenframe", "count": 10, "count2": 3, "frames": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "tenframe", "count": 8, "frames": 2}, {"k": "tenframe", "count": 8, "count2": 2}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40]}, {"k": "bundles", "tens": 4, "ones": 0}),
    ],
    "prereq": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [45, 54]}),
        ({"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [38, 83]}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}),
    ],
    "ido": [
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35, 40]}),
        ({"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 70, "step": 1, "labels": "all", "marks": [64, 58, 68]}),
        ({"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [49, 45, 47]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 54, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 60, "step": 5, "marks": [19, 54, 56]}),
        ({"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 70, "to": 90, "step": 1, "labels": "all", "marks": [87, 78, 83]}),
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "bundles", "tens": 1, "ones": 4}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 80, "step": 5, "marks": [57, 12, 49, 75, 59]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 22, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 15, "to": 30, "labels": "all", "marks": [17, 22, 26]}),
        ({"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": "all", "marks": [27, 22, 30]}),
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 60, "step": 5, "marks": [50, 15, 35]}),
        ({"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "all", "marks": [68, 61, 64]}),
        ({"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 60, "step": 5, "marks": [18, 23, 45, 55]}),
        ({"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "marks": [31, 42, 29, 36, 9]}),
        ({"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 4}),
        ({"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 49, "cols": ["T", "O"]}),
    ],
    "exit": [
        ({"k": "base10", "a": 73, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 80, "step": 5, "marks": [73, 37, 70]}),
        ({"k": "hundred", "shade": [8, 58, 85]}, {"k": "hundred", "end": 100, "shade": [58]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 4 + 3 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 8, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [40]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[45, 54], answer=45, correct_when='Points to or taps 45: 45', tool={'k': 'numberline', 'from': 40, 'to': 60, 'marks': [45, 54]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[38, 83], answer=83, correct_when='Points to or taps 83: 83', tool={'k': 'numberline', 'from': 30, 'to': 90, 'marks': [38, 83]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'base10', 'a': 26, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ has the most., ___ has the fewest.', correct_when='Says 40 and 32 (or holds up the cards): Omar has the most (40). Rami has the fewest (32).', tool={'k': 'numberline', 'from': 30, 'to': 40, 'labels': 'all', 'marks': [32, 35, 40]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [63, 64, 65], 'answer': 64, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [67, 68, 69], 'answer': 68, 'card': 'number'}], correct_when='Says 58, 64 and 68 (or holds up the cards): 58, 64, 68', tool={'k': 'numberline', 'from': 55, 'to': 70, 'marks': [64, 58, 68]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': '45 < ___ < ...', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}, {'prompt': '45 < 47 < ___.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}], correct_when='Says 45 < 47 < 49 (greatest first: 49, 47, 45) (or holds up the cards): 45 < 47 < 49 (greatest first: 49, 47 ...', tool={'k': 'numberline', 'from': 40, 'to': 50, 'marks': [49, 45, 47]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Greatest: ___ Smallest: ___', correct_when='Says 56, 19 and 54 (or holds up the cards): C is the greatest (56). B is the smallest (19). A is 54.', tool={'k': 'numberline', 'from': 10, 'to': 60, 'step': 5, 'marks': [19, 54, 56]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [77, 78, 79], 'answer': 78, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [82, 83, 84], 'answer': 83, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [86, 87, 88], 'answer': 87, 'card': 'number'}], correct_when='Says 78, 83 and 87 (or holds up the cards): 78, 83, 87', tool={'k': 'numberline', 'from': 75, 'to': 90, 'marks': [87, 78, 83]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [83, 84, 85], 'answer': 84, 'card': 'number'}], correct_when='Says 14, 48 and 84 (or holds up the cards): 14, 48, 84', tool={'k': 'base10', 'a': 48, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [58, 59, 60], 'answer': 59, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [74, 75, 76], 'answer': 75, 'card': 'number'}], correct_when='Says 12, 49, 57, 59 and 75 (or holds up the cards): 12, 49, 57, 59, 75', tool={'k': 'numberline', 'from': 10, 'to': 80, 'marks': [57, 12, 49, 75, 59]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___, ___, ___', correct_when='Says A = 22, B = 17, C = 26. 17, 22, 26 (or holds up the cards): A = 22, B = 17, C = 26. 17, 22, 26', tool={'k': 'numberline', 'from': 15, 'to': 30, 'labels': 'all', 'marks': [17, 22, 26]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [21, 22, 23], 'answer': 22, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 22, 27 and 30 (or holds up the cards): 22, 27, 30', tool={'k': 'numberline', 'from': 20, 'to': 30, 'marks': [27, 22, 30]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Greatest first: ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 50, 35 and 15 (or holds up the cards): 50, 35, 15', tool={'k': 'numberline', 'from': 10, 'to': 50, 'marks': [50, 15, 35]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [67, 68, 69], 'answer': 68, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [63, 64, 65], 'answer': 64, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [60, 61, 62], 'answer': 61, 'card': 'number'}], correct_when='Says 68, 64 and 61 (or holds up the cards): 68, 64, 61', tool={'k': 'numberline', 'from': 60, 'to': 70, 'marks': [68, 61, 64]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Smallest: ___ Greatest: ___', correct_when='Says 23, 45, 55, 18. Smallest: 18 (D). Greatest: 55 (C). (or holds up the cards): 23, 45, 55, 18. Smallest ...', tool={'k': 'numberline', 'from': 10, 'to': 60, 'step': 5, 'marks': [18, 23, 45, 55]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [28, 29, 30], 'answer': 29, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [30, 31, 32], 'answer': 31, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [41, 42, 43], 'answer': 42, 'card': 'number'}], correct_when='Says 9, 29, 31, 36 and 42 (or holds up the cards): 9, 29, 31, 36, 42', tool={'k': 'numberline', 'from': 0, 'to': 50, 'marks': [31, 42, 29, 36, 9]}),
        dict(mode='hold_up', card='word', prompt='Show always, sometimes or never.', choices=['always', 'sometimes', 'never'], answer='sometimes', correct_when='Shows sometimes: Sometimes. 24 > 21 (more ones, same tens), but 19 < 31 (more ones, fewer tens).', tool={'k': 'base10', 'a': 24, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [91, 92, 93], 'answer': 92, 'card': 'number'}], correct_when='Says 24, 49, 92 and 3 (or holds up the cards): For example 24, 49, 92 (any 3 two-digit numbers from the ...', tool={'k': 'base10', 'a': 24, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [72, 73, 74], 'answer': 73, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}], correct_when='Says 73, 70 and 37 (or holds up the cards): 73, 70, 37', tool={'k': 'numberline', 'from': 30, 'to': 80, 'step': 5, 'marks': [73, 37, 70]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}], correct_when='Says 8, 58 and 85 (or holds up the cards): 8, 58, 85', tool={'k': 'base10', 'a': 58, 'op': 'show', 'cols': ['T', 'O']}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_B10 = lambda n: {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}
# decision 7: a partly worked We Do 1 (the I Do 1 type): the most is found; students find the fewest (same tens, so the ones)
add_problem(L, "wedo", dict(prompt="Aisha, Noor and Hamad have bags of 10 balloons. Who has the most? Who has the fewest?",
                            svg=row_lab([(bag(3, 4), "Aisha"), (bag(4, 1), "Noor"), (bag(3, 8), "Hamad")], gap=46),
                            work=eq("Noor has 4 tens. Noor has the most.") + eq("{S} has the fewest."), a="Aisha has the fewest (34). Noor has the most (41).",
                            notes="Partly worked: the most is found (Noor, 4 tens). Students compare Aisha and Hamad: same tens, so the ones."),
            dict(intro="In this problem we finish the last step.", point="Noor has 4 tens: the most. Aisha and Hamad both have 3 tens, so we compare the ones: 4 is less than 8. Aisha has the fewest.",
                 steps=["Read the first line: Noor has the most.", "Aisha and Hamad have 3 tens each.", "Compare the ones: 4 and 8.", "Students write Aisha."],
                 say="“Noor has the most. Aisha and Hamad have the same tens. Compare the ones. Who has the fewest?”", student="“Aisha has the fewest.”",
                 ell="Frame: “___ has the fewest.”", tier2="Write the number under each picture first: 34, 41, 38.",
                 watch="Writing Hamad (looks at the bags only). Response: “The same bags. Count the loose balloons.”",
                 stuck="Reteach the prerequisite: compare 2 numbers with the same tens. Build 34 and 38 with rods and cubes. Same rods: count the cubes.",
                 tools=[BU(34), BU(41), BU(38)]),
            dict(concrete=["Build Aisha 34, Noor 41 and Hamad 38 with rods and cubes.", "Noor has 4 rods: the most.", "Aisha and Hamad both have 3 rods. Aisha has fewer cubes: the fewest."],
                 visual=["Mark 34, 38 and 41 on a number line.", "Furthest left: fewest."], say="“Compare the tens first. Then the ones.”",
                 tools=[BU(34), BU(38), NL(30, 45, marks=[34, 38, 41], labels="all")]),
            best=[NL(30, 45, marks=[34, 38, 41], labels="all"), _B10(34), BU(34)],
            tools=(_B10(34), NL(30, 45, marks=[34, 38, 41], labels="all")),
            nopencil=dict(mode='tap', card='word', prompt='Point to the child with the fewest.', choices=['Aisha', 'Noor', 'Hamad'], answer='Aisha',
                          correct_when='Points to or taps Aisha: Aisha has the fewest (34).', tool=NL(30, 45, marks=[34, 38, 41], labels="all")), at=0)


def _bags(groups, at):
    """decision 7: a ★ "count each group, then order" problem (the You Do 1 type)."""
    nums = [10 * t + o for t, o in groups]
    s = sorted(nums)
    lo, hi = (min(nums) // 10) * 10, (max(nums) // 10 + 1) * 10
    prob = dict(stars=1, prompt="Count each group. Write the numbers from smallest to greatest.",
                svg=row_lab([(bag(t, o), "ABC"[i]) for i, (t, o) in enumerate(groups)], gap=40), work=eq(ORDER3),
                a=f"A = {nums[0]}, B = {nums[1]}, C = {nums[2]}. {s[0]}, {s[1]}, {s[2]}")
    note = dict(intro="In this problem we count bags of 10, then order.", point="Count each group. Fewer tens is smaller. Same tens? Compare the ones.",
                steps=[f"Count A: {nums[0]}.", f"Count B: {nums[1]}.", f"Count C: {nums[2]}.", f"Write {s[0]}, {s[1]}, {s[2]}."],
                tell="“Each bag is 10.”", ell="Frame: “___ is the smallest.”", tier2="Write each number under its picture first.",
                watch="Ordering A, B, C as shown. Response: “Which is the smallest?”",
                stuck="Reteach the prerequisite: count bags of 10 and loose ones. Count the bags in 10s, then count on the loose ones.",
                tools=[BU(n) for n in nums])
    sup = dict(concrete=[f"Count each group: {', '.join(map(str, nums))}.", "Build them with rods and cubes.", "Fewest rods is the smallest. Same rods? Compare the cubes."],
               visual=[f"Mark {', '.join(map(str, s))} on a number line."], say=f"“{s[0]}, {s[1]}, {s[2]}.”",
               tools=[BU(n) for n in nums] + [NL(lo, hi, marks=s, labels="all")])
    add_problem(L, "youdo", prob, note, sup, best=[NL(lo, hi, marks=s, labels="all"), _B10(nums[0]), BU(nums[0])], tools=(_B10(nums[0]), NL(lo, hi, marks=s, labels="all")),
                nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                              steps=[{'prompt': f'Show the {k} number.', 'choices': [v - 1, v, v + 1], 'answer': v, 'card': 'number'} for k, v in zip(["1st", "2nd", "3rd"], s)],
                              correct_when=f'Shows {s[0]}, {s[1]}, {s[2]} (the number cards): {s[0]}, {s[1]}, {s[2]}', tool=NL(lo, hi, marks=s, labels="all")), at=at)


# decision 7: 3 ★ problems of one type in a row (count bags of 10, then order): 22, 17, 26 and new 36, 29, 43 and 51, 47, 55
_bags([(3, 6), (2, 9), (4, 3)], 1)
_bags([(5, 1), (4, 7), (5, 5)], 2)
_T = "Reteach the prerequisite: compare 2 numbers by the tens first. Build both with rods: fewer rods is smaller."
_O = "Reteach the prerequisite: compare 2 numbers with the same tens. Build both with rods and cubes. Same rods: count the cubes."
_L = "Reteach the prerequisite: on a number line, numbers get bigger to the right. Walk a floor number line from 0 to 20."
fill_teacher(L, {
    "prereq": [(None, None), (None, _T), (None, "Reteach the prerequisite: count rods in 10s, then count on the cubes: 10, 20, 21 ... 26.")],
    "ido": [(None, _O), (None, _L), (None, _O)],
    "wedo": [(None, None), (None, _O), (None, _T), (None, "Reteach the prerequisite: teen and tens words. Build fourteen and forty with rods: 1 ten or 4 tens."), (None, _T)],
    "youdo": [(None, "Reteach the prerequisite: count bags of 10 and loose ones. Count the bags in 10s, then count on the loose ones."),
              (None, None), (None, None), (None, _L), (None, _T), (None, _O), (None, _T), (None, _T), (None, _O),
              (None, "Reteach the prerequisite: the first digit is the tens. Put 2 digit cards on a T | O chart and read the number.")],
    "exit": [("“Read it yourself. Greatest first.”", _O), ("“Read it yourself. Smallest first.”", "Reteach the prerequisite: a 1-digit number has 0 tens. Build 8 with cubes only: no rods.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "count each group, then order" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
