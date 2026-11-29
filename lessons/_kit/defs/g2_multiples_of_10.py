"""G2 · Multiples of 10.
Sources: WRM Y3 Spring Block 1 Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn for SPED/ELL: boxes of 10, tens counters on ten frames,
big number tracks and lines, 10 dh coins (Qatari money)."""
import svg
from lessons import BOX, SBOX, choices, coins_svg
from defs._yb18 import gd as _gd
from defs._g2_w09 import tf10, track, nl, coins, cards, sort_box, groups, frame, eqn, vis, story, roomy, WR

L = dict(
    id="G2_Multiples_of_10", warm_h=30, check_h=46,
    tools=["tenframe", "pv10", "numberline", "hundred", "counters"],
    grade="Grade 2",
    title="Multiples of 10",
    ican="I can find multiples of 10 and multiply by 10.",
    ccss="2.NBT.A.2, 3.NBT.A.3",
    wrm="WRM Year 3 · Spring Block 1 · Step 1",
    prereq=[
        dict(q=f'Count in 10s.<div class="vis">{track(["10", "20", "", "40", ""], w=58, h=44)}</div>', a="30, 50", slide="Count in 10s: 10, 20, ___, 40, ___"),
        dict(q=f'<div class="vis">{svg.rod(10, 13)}</div><p class="big">1 ten =</p><p class="big">{SBOX} ones</p>', a="10", slide="1 ten = ___ ones"),
        dict(q=f'<div class="vis">{tf10(7, cell=26)}</div><p class="big">7 tens = {SBOX}</p>', a="70", slide="7 tens = ___"),
    ],
    intro=dict(
        vocab=[("multiple of 10", "a number made of only tens; it ends in 0"), ("tens", "groups of 10"), ("10 times", "10 of them: 3 × 10 = 30")],
        svg=tf10(3, cell=40),
        rule="A multiple of 10 is made of only tens. It always ends in 0.",
        stem="I know ___ is a multiple of 10 because it ends in 0. ___ × 10 = ___",
    ),
    ido=[
        dict(prompt="There are 10 eggs in each box.", svg=groups(3, 10, r=10, color="#f6d98a", shape="box"),
             work=frame(f'1 box: {BOX} eggs') + frame(f'2 boxes: {BOX} eggs') + frame(f'3 boxes: {BOX} eggs'),
             a="10 · 20 · 30. 10, 20 and 30 are multiples of 10",
             notes="DO: Point to one box: 'How many eggs?' (10). Add a box: '10, 20.' Then '10, 20, 30.' SAY: 'We counted in tens. 10, 20 and 30 are multiples of 10. They are made of only tens.' ASK: 'What digit is at the end of each one?' (0)."),
        dict(prompt="16 × 10. Use the ten frames.", svg=tf10(16, cell=34),
             work=eqn("10 × 10 = {B}") + eqn("6 × 10 = {B}") + eqn("16 × 10 = {B}"),
             a="100 · 60 · 160",
             notes="DO: Count the full frame in tens to 100. SAY: '10 tens is 100.' Then the 6 tens: 60. SAY: '16 tens is 100 and 60. 16 × 10 = 160.' Point to the 16 tens counters. ASK: 'Did we multiply only the 6?' (No, all 16 tens.)"),
        dict(prompt="Sort the numbers.", svg=cards([1, 30, 501, 200, 89, 90], w=72, h=54),
             work=frame("Multiples of 10:" + "&nbsp;" * 30) + frame("Not multiples of 10:"),
             a="Multiples of 10: 30, 200, 90. Not: 1, 501, 89",
             notes="For each card ASK: 'Does it end in 0?' SAY: '30 ends in 0. It is 3 tens. It is a multiple of 10.' For 501: 'It ends in 1. Not a multiple of 10.' Model the stem for 200 and 89."),
    ],
    wedo=[
        dict(prompt="Count in 10s. Fill the track.", svg=track(["50", "60", "", "80", "", "100", ""]),
             work="", a="70, 90, 110",
             notes="Count together with a clap on each 10. Slow down at 100: '90, 100, 110.' ASK: 'What comes after 100 when we count in tens?'"),
        dict(prompt="Fill in the number line.", svg=nl(90, 150, 6, labels=[90, 140, 150], boxes=[100, 110, 120, 130], W=430, fs=24),
             work="", a="100, 110, 120, 130",
             notes="Finger on 90. Count each mark in tens. ASK: 'Each jump is how much?' (10.) Check from the end: 150, 140, so before it is 130."),
        dict(prompt="18 × 10. Use the ten frames.", svg=tf10(18, cell=32),
             work=eqn("10 × 10 = {B}") + eqn("8 × 10 = {B}") + eqn("18 × 10 = {B}"),
             a="100 · 80 · 180",
             notes="Partners count the full frame (100), then the 8 tens (80). SAY together: '18 × 10 = 180. 18 tens is 180.' Watch for 80 (only the 8)."),
        dict(prompt="Pencils come in packs of 10. A class has 40 pencils. How many packs?", svg=groups(4, 10, r=8, color="#f2c300", shape="box", per_row=4),
             work=eqn("10 × {B} = 40") + frame(f'There are {BOX} packs.'),
             a="10 × 4 = 40. 4 packs",
             notes="ASK: 'How many tens make 40?' Count the packs: 10, 20, 30, 40. SAY: '4 packs. 40 is 4 tens.' Link: 4 × 10 = 40, so 40 makes 4 packs of 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 10s. Fill the track.", svg=track(["200", "210", "", "230", "", "", "260"]),
             work="", a="220, 240, 250"),
        dict(stars=1, prompt="How much money?", svg=coins_svg([10, 10, 10, 10, 10, 10]),
             work=eqn("6 × 10 = {B} dh"), a="60 dh"),
        dict(stars=1, prompt="Circle the multiples of 10.", svg=cards([50, 65, 700, 120, 243, 510, 91, 302], w=70, per_row=4),
             work=frame(f'I know {BOX} is a multiple of 10 because {BOX}'), a="50, 700, 120, 510"),
        dict(stars=2, prompt="27 × 10. Use the ten frames.", svg=tf10(27, cell=30),
             work=eqn("10 × 10 = {B}") + eqn("10 × 10 = {B}") + eqn("7 × 10 = {B}") + eqn("27 × 10 = {B}"),
             a="100 · 100 · 70 · 270"),
        dict(stars=2, prompt="Fill in the number line.", svg=nl(300, 400, 10, labels=[300, 310, 400], boxes=[330, 350, 370], W=440, fs=22),
             work="", a="330, 350, 370"),
        dict(stars=2, prompt="Complete.", svg="",
             work=eqn("42 × 10 = {B}") + eqn("10 × 35 = {B}") + eqn("{B} = 28 × 10"), a="420 · 350 · 280"),
        dict(stars=3, prompt="Fill in the missing numbers.", svg="",
             work=eqn("{B} × 10 = 230") + eqn("10 × {B} = 580"), a="23 · 58"),
        dict(stars=3, prompt="Omar saves 10 dh each week. How many weeks to save 120 dirhams?", svg="",
             work=eqn("10 × {B} = 120") + frame(f'{BOX} weeks'), a="10 × 12 = 120. 12 weeks"),
    ],
    exit=[
        dict(wide=True, prompt="Use the ten frames. Complete.",
             work=vis(tf10(24, cell=40, per_row=1)) + eqn("24 × 10 = {B}") + frame(f'24 tens is {BOX}'),
             a="240 · 24 tens is 240"),
        dict(wide=True, prompt="Circle the multiples of 10. How do you know?",
             work=vis(cards([70, 55, 300, 806], w=80)) + frame(f'I know {BOX} is a multiple of 10 because {BOX}'),
             a="70 and 300. They end in 0 (they are made of only tens)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 1 · Multiples of 10"
L["guide_url"] = "https://drive.google.com/file/d/1-QpIA2sHU_BHcmrTXTKgj2avvxQGjx5o/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiple of 10 is made of only tens and ends in 0; × 10 makes a number 10 times the size: “___ × 10 = ___”.</p>
<div class="dnm"><b>Do not miss:</b> 16 × 10 is ALL 16 tens: 100 + 60 = 160. Do not multiply only the ones.</div>
<h4>Key model</h4><p>Tens counters on ten frames, then a count-in-10s track and number line.</p>
<h4>Avoid</h4><p>Teaching “just add a zero” with no meaning.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, shapes, mass, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7 tens = 70.</li><li>Count in 10s.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 10s past 100 is not secure, stay on the track and number line. The whole lesson rests on “a multiple of 10 is a whole number of tens”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple of 10</b> = made of only tens, ends in 0</li><li><b>tens</b> = groups of 10</li><li><b>10 times</b> = 10 of them</li></ul>
<h4>Teacher words</h4><ul><li>“What number is shown? How many tens?”</li><li>“Is it a multiple of 10? How do you know?”</li><li>“16 × 10: how many tens is that?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say “___ tens”, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count boxes of 10.</li><li>Build a number from tens counters and name it.</li><li>Rule: only tens, so it ends in 0.</li><li>Sort: multiple or not.</li></ol>
<h4>Watch for</h4><ul><li><b>16 × 10 = 60:</b> “16 = 10 + 6. 100 + 60 = 160.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the tens, partner B says “___ × 10 = ___”; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounts past 100:</b> “Finger on each mark: 90, 100, 110.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep tens counters and ten frames out.</p>
<h4>Skip if overloaded</h4><p>Protect: spot multiples of 10 and × 10 with the model. Leave the ★★★ missing numbers and the savings problem until × 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>24 × 10 = 240 (24 tens). Shows: × 10 with meaning.</li><li>Circle 70 and 300; they end in 0. Shows: spots and justifies.</li></ul>
<h4>Show call</h4><p>Show 110 and 101. “Which is a multiple of 10? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I know ___ is a multiple of 10 because it ends in 0.” “___ × 10 = ___.” “___ tens is ___.”</p><h4>Support</h4><p>Tens counters, ten frames, 10 dh coins and a hundred square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock, a can (cylinder) and real coins on the table.")
L["learn_guide"] = _gd(point="A multiple of 10 is made of only tens. It ends in 0.",
                       ell="Pre-teach 3 words: multiple of 10, tens, 10 times. Hold up 3 tens counters: “3 tens is 30.”",
                       student="“I know ___ is a multiple of 10 because it ends in 0.” Choral, partner, alone.",
                       tier2="Build with tens counters on a ten frame before writing any × 10.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 10s.", say="“10, 20, keep going.”",
        ell="Clap and count together. Frame: “After 20 comes ___.”",
        tier2="Count along a hundred square column with a finger.",
        watch="Writing 21 after 20 (counting in ones). Response: “We jump 10 each time: 20, 30.”"),
    _gd(point="A ten is worth 10 ones.", say="“How many ones in one ten?”",
        ell="Long hand for “ten”, one finger for “one”. Frame: “1 ten = 10 ones.”",
        tier2="Lay 10 cubes next to a rod. Count the cubes.",
        watch="Writing 1. Response: “Count the cubes in the rod.”"),
    _gd(point="Count tens counters: 7 tens is 70.", say="“Count in tens: 10, 20, 30 …”",
        ell="Frame: “7 tens is ___.” Point to each counter.",
        tier2="Touch each counter as you say the ten.",
        watch="Writing 7. Response: “Each counter is 10. Count in tens.”",
        stuck="Gate: if counting in 10s is not secure, run the TA pre-teach (3 ones vs 3 tens) first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="10, 20, 30 are multiples of 10: made of tens.", say="“10, 20, 30. What digit is at the end?”",
        student="“30 is 3 tens. It is a multiple of 10.”",
        ell="Point to each box: “one ten, two tens, three tens.”",
        tier2="Use 3 egg cartons or cups of 10 cubes.",
        watch="Counting every egg in ones. Response: “Each box is 10. Count the boxes in tens.”"),
    _gd(point="16 × 10 is 16 tens: 100 and 60, so 160.", say="“10 tens is 100. 6 tens is 60. 160.”",
        student="“16 multiplied by 10 is equal to 160.”",
        ell="Frame: “___ tens is ___.” Point to the full frame, then the 6.",
        tier2="Build it with real tens counters. Cover the 6 tens, count the full frame first.",
        steps="1. Count the full frame: 100. 2. Count the rest: 60. 3. Put them together: 160.",
        watch="Writing 60 (only the 6). Response: “Did you count the full frame? 100 and 60.”"),
    _gd(point="Sort: ends in 0 means a multiple of 10.", say="“Does it end in 0?”",
        student="“I know 90 is a multiple of 10 because it ends in 0.”",
        ell="Forced choice first: “Ends in 0: yes or no?” Then the stem.",
        tier2="Give the 6 cards to place in the two columns.",
        watch="Putting 501 in multiples (it has a 0). Response: “Look at the LAST digit. It is 1.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count in 10s past 100.", say="“90, 100, then?”",
        ell="Choral count with claps. Frame: “After 100 comes ___.”",
        tier2="Use a hundred square and a 101 to 120 strip.",
        watch="Writing 200 after 100. Response: “We add 1 ten: 100, 110.”"),
    _gd(point="A number line in 10s: each mark is 10 more.", say="“Each jump is 10.”",
        ell="Teach “mark” by pointing. Frame: “This mark is ___.”",
        tier2="Jump a finger along each mark while counting aloud.",
        watch="Writing 91, 92. Response: “The ends are 90 and 150. Each mark is a ten.”"),
    _gd(point="18 × 10 = 100 + 80 = 180.", say="“How many full frames? How many more tens?”",
        student="“18 tens is 180.”",
        ell="Partners: one counts, one says the stem.",
        tier2="Count the full frame first, then cover it and count 8 tens.",
        watch="Writing 80. Response: “Count the full frame too: 100 and 80.”"),
    _gd(point="Reverse it: how many tens make 40?", say="“10 × what = 40?”",
        student="“40 is 4 tens. There are 4 packs.”",
        ell="Teach “pack” with a real pack of pencils. Frame: “There are ___ packs.”",
        tier2="Give 4 bundles of 10 straws. Count the bundles.",
        watch="Answering 40. Response: “40 is the pencils. How many packs?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count in 10s from 200.",
        steps="1. Read the first numbers. 2. Say “200, 210, 220”. 3. Write each ten.",
        tell="“The tens digit goes up by 1 each time. The hundreds stays 2.”",
        ell="Frame: “After 210 comes ___.”",
        tier2="Point to each box and count aloud with a partner.",
        watch="Writing 2100 for 210 or 300 for 220. Response: “Say it: two hundred and twenty.”"),
    _gd(point="Each coin is 10 dh, so count in tens.",
        steps="1. Touch each coin. 2. Count “10, 20, 30 …”. 3. Write dh.",
        tell="“Each coin is 10 dirhams. Count in tens.”",
        ell="Pre-teach “dirham”. Frame: “6 coins of 10 dh is ___ dirhams.”",
        tier2="Give 6 plain 10 dh coins to move as you count.",
        watch="Writing 6 dh. Response: “Each coin is 10 dh. Count in tens.”"),
    _gd(point="A multiple of 10 ends in 0.",
        steps="1. Look at the last digit. 2. Is it 0? Circle it. 3. Write the stem for one.",
        tell="“Look only at the LAST digit. 302 has a 0, but it ends in 2.”",
        ell="Frame: “I know ___ is a multiple of 10 because it ends in 0.”",
        tier2="Cover all but the last digit with a finger.",
        watch="Circling 302 or 91. Response: “What is the last digit?”"),
    _gd(point="27 × 10 = 100 + 100 + 70 = 270.",
        steps="1. Each full frame is 100. 2. Count the last tens: 70. 3. Add: 270.",
        tell="“Each full frame is 100. Count ALL the tens.”",
        ell="Frame: “27 tens is ___.”",
        tier2="Build with tens counters; count frame by frame.",
        watch="Writing 70 or 207. Response: “Two hundreds and 7 tens: 270.”"),
    _gd(point="A number line in 10s from 300.",
        steps="1. Read the ends. 2. Count each mark in tens. 3. Write in the boxes.",
        tell="“Each mark is 10 more. Count from 300.”",
        ell="Frame: “This mark is ___.”",
        tier2="Count every mark aloud with a finger on the line.",
        watch="Writing 33 or 3,300. Response: “Say it: three hundred and thirty.”"),
    _gd(point="× 10: the number of tens.",
        steps="1. Say “42 tens”. 2. 40 tens is 400, 2 tens is 20. 3. Write 420.",
        tell="“× 10 makes it 10 times the size. 42 tens is 420.”",
        ell="Frame: “___ multiplied by 10 is equal to ___.”",
        tier2="Use tens counters for the first one.",
        watch="Writing 4210 or 402. Response: “42 tens: 400 and 20.”"),
    _gd(point="Missing factor: how many tens?",
        steps="1. Read 230. 2. Ask “how many tens is 230?” 3. Write 23.",
        tell="“230 is 23 tens.”",
        ell="Frame: “___ tens is 230.”",
        tier2="Build 230 with tens counters on ten frames and count them.",
        watch="Writing 230 or 2300. Response: “What times 10 is 230? How many tens?”",
        reveals="Whether × 10 can be reversed."),
    _gd(point="120 dirhams is 12 tens: 12 weeks.",
        steps="1. Each week is 10 dh. 2. Count in tens to 120. 3. Count the weeks.",
        tell="“Each 10 is one week. 120 is 12 tens.”",
        ell="Pre-teach “saves” and “week”. Frame: “It takes ___ weeks.”",
        tier2="Put one tens counter down for each week while counting 10, 20 … 120.",
        watch="Answering 120 dirhams. Response: “The question asks how many weeks.”",
        reveals="Uses × 10 in a money story."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="24 × 10 = 240 with meaning.",
        ell="Read aloud. Point to “tens”.",
        tier2="Allow tens counters.",
        watch="Writing 48 or 204. Response: “Count the tens: 24 tens.”",
        reveals="Multiplies a 2-digit number by 10 with meaning."),
    _gd(point="Spot multiples of 10 and say why.",
        ell="Frame: “I know ___ is a multiple of 10 because it ends in 0.”",
        tier2="Cover all but the last digit.",
        watch="Circling 806. Response: “What is the last digit?”",
        reveals="Identifies and justifies multiples of 10."),
]): p["guide"] = g

# ---------- yb19 upgrade (24 Nov): 4-box spaced warm-up, student line, intro and tools on every problem ----------
from defs._yb19 import upgrade, E, calc, Wm, wq, big  # noqa: E402

WARM4 = [
    calc("63 + 20 =", "83", "Addition", "fluency"),
    Wm(big("2 × 6 = {B}"), "12", "2 × 6 = ___", "Multiplication", "last week"),
    Wm(big("An octagon has {B} vertices."), "8", "An octagon has ___ vertices.", "Shape", "last month"),
    Wm(big("Half past 7 is 7:{B}"), "30", "Half past 7 is 7:___", "Time", "last term"),
]
TF = lambda n: {"k": "tenframe", "count": 10, "frames": 2}
HS = {"k": "hundred", "multiples": 10}
MC = {"k": "multchart", "col": 10}
NL = lambda a, b: {"k": "numberline", "from": a, "to": b, "step": 10, "labels": "all"}
upgrade(L, {
    "prereq": [E("In this problem we count in 10s.", NL(0, 60)), E("In this problem we count the ones in 1 ten.", {"k": "bundles", "tens": 1, "ones": 0}),
               E("In this problem we change tens into a number.", {"k": "bundles", "tens": 7, "ones": 0})],
    "ido": [E("In this problem we count eggs in boxes of 10.", {"k": "equalgroups", "groups": 3, "each": 10, "item": "eggs"}, MC),
            E("In this problem we multiply 16 by 10.", {"k": "bundles", "tens": 16, "ones": 0}, MC),
            E("In this problem we sort multiples of 10.", HS)],
    "wedo": [E("In this problem we count in 10s on a track.", NL(50, 120)), E("In this problem we fill a number line.", NL(90, 150)),
             E("In this problem we multiply 18 by 10.", {"k": "bundles", "tens": 18, "ones": 0}),
             E("In this problem we find how many packs.", {"k": "equalgroups", "groups": 4, "each": 10, "item": "pencils"})],
    "youdo": [E("In this problem we count in 10s past 200.", NL(200, 260)), E("In this problem we count 10 dh coins.", {"k": "coins", "coins": [10, 10, 10, 10, 10, 10]}),
              E("In this problem we circle the multiples of 10.", HS), E("In this problem we multiply 27 by 10.", {"k": "bundles", "tens": 27, "ones": 0}),
              E("In this problem we fill a number line.", NL(300, 400)), E("In this problem we complete × 10 facts.", MC),
              E("In this problem we find the missing number.", MC), E("In this problem Omar saves money each week.", NL(0, 120), MC)],
    "exit": [E("In this problem we use ten frames.", {"k": "bundles", "tens": 24, "ones": 0}), E("In this problem we circle multiples of 10.", HS)],
}, WARM4, "In this lesson we will find multiples of 10. A multiple of 10 is made of only tens, so it ends in 0.",
   "Use rods for 63 + 20; draw 6 groups of 2; trace an octagon and count; show half past 7 on a clock.")


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _x10(n, extra=None):
    """support card: n × 10 as n tens."""
    h, t = divmod(n, 10)
    fr = f"{h} full ten frame{'s' if h > 1 else ''} of tens counters ({h * 100})" if h else ""
    return _S([f"Put {n} tens counters (or rods) on ten frames.", f"Count: {fr + ' and ' if fr else ''}{t} more tens ({t * 10}).", f"{n} tens is {n * 10}."],
              [f"Draw {n} tens as sticks: ring each 10 sticks as 100.", f"Count the hundreds, then the tens: {n * 10}."],
              f"“× 10 makes {n} into {n} tens. {n} tens is {n * 10}.”", [{"k": "bundles", "tens": n, "ones": 0}, MC], extra)


def _cnt(a, b, step=10):
    return _S([f"Lay rods in a line and count in tens from {a}.", "Say each number as you touch a rod."], [f"Draw a number line {a} to {b}. Jump 10 each time.", "Write a number at each jump."],
              "“Each jump is 1 more ten.”", [NL(a, b), HS])


def _mult(nums, yes):
    return _S([f"Build each number with rods and cubes: {', '.join(map(str, nums))}.", "Only rods, no loose cubes? It is a multiple of 10."],
              ["Ring the last digit of each number.", "A 0 at the end: a multiple of 10."], "“Only tens, so no ones left: it ends in 0.”",
              [{"k": "hundred", "multiples": 10, "shade": yes}])


L["warm4_guides"] = [
    _G(intro="In this box we add 20 to 63.", steps=["20 is 2 tens.", "Count on 2 tens: 73, 83.", "Write 83."],
       point="Adding tens changes only the tens digit: the 3 ones stay.", ell="Frame: “63 + 20 = ___.”", tier2="6 rods, 3 cubes, add 2 rods.",
       watch="Writing 65 (adds 2 ones). Response: “20 is 2 tens.”", tools=[{"k": "bundles", "tens": 6, "ones": 3}],
       support=_S(["Show 63: 6 rods, 3 cubes.", "Add 2 rods: 8 rods, 3 cubes.", "Read 83."], ["Draw a line 63 to 83.", "Jump +10, +10."], "“20 is 2 tens.”",
                  [{"k": "bundles", "tens": 6, "ones": 3}, {"k": "numberline", "from": 60, "to": 90, "step": 1, "jumps": [[63, 73, "+10"], [73, 83, "+10"]]}])),
    _G(intro="In this box we multiply 2 by 6.", steps=["6 groups of 2.", "Count in 2s: 2, 4, 6, 8, 10, 12.", "Write 12."],
       point="2 × 6 is 6 groups of 2, so we count in 2s 6 times.", ell="Frame: “6 groups of 2 is ___.”", tier2="Counters in pairs.",
       watch="Writing 8 (adds). Response: “× means groups of.”", tools=[{"k": "array", "rows": 6, "cols": 2}],
       support=_S(["Make 6 pairs of cubes.", "Count in 2s: 12."], ["Draw 6 rows of 2 dots.", "Count each row: 2, 4 ... 12."], "“6 groups of 2 is 12.”",
                  [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}])),
    _G(intro="In this box we count the vertices of an octagon.", steps=["Find a vertex: where 2 sides meet.", "Count each vertex once: 8.", "Write 8."],
       point="An octagon has 8 sides, and each side meets the next at a vertex, so 8 vertices.", ell="Frame: “An octagon has ___ vertices.”", tier2="A cut-out octagon.",
       watch="Writing 6. Response: “Mark each vertex as you count.”", tools=[{"k": "shapes2d", "shape": "octagon", "show": ["vertices"]}],
       support=_S(["Hold a paper octagon.", "Put a counter on each corner: 8 counters."], ["Draw an octagon. Dot each vertex.", "Count the dots: 8."], "“A vertex is where 2 sides meet.”",
                  [{"k": "shapes2d", "shape": "octagon", "show": ["vertices"]}])),
    _G(intro="In this box we write half past 7.", steps=["Half past: the long hand on 6.", "That is 30 minutes.", "Write 7:30."],
       point="Half past means half an hour, 30 minutes, after 7.", ell="Frame: “Half past 7 is 7:___.”", tier2="A real clock.",
       watch="Writing 7:6. Response: “Count the minutes in 5s to the 6.”", tools=[{"k": "clock", "time": "7:30"}],
       support=_S(["Set a clock to 7 o’clock.", "Turn the long hand half way round, to 6.", "Count in 5s: 30 minutes."], ["Draw a clock. Shade half of it.", "Write 7:30."],
                  "“Half an hour is 30 minutes.”", [{"k": "clock", "time": "7:30"}])),
]

_add_support(L, {
    "prereq": [_cnt(0, 50),
               _S(["Lay 10 cubes next to a rod.", "Count the cubes: 10."], ["Draw a rod split into 10 squares.", "Count them."], "“1 ten is 10 ones.”", [{"k": "bundles", "tens": 1, "ones": 0}]),
               _S(["Put 7 tens counters on a ten frame.", "Count in tens: 10, 20 ... 70."], ["Draw 7 sticks.", "Count in tens."], "“7 tens is 70.”", [{"k": "bundles", "tens": 7, "ones": 0}])],
    "ido": [_S(["Fill 3 cups with 10 cubes each.", "Count the cups in tens: 10, 20, 30."], ["Draw 3 boxes of 10 dots.", "Write 10, 20, 30 under them."], "“Each box is 1 ten.”",
               [{"k": "equalgroups", "groups": 3, "each": 10, "item": "eggs"}]),
            _x10(16), _mult([1, 30, 501, 200, 89, 90], [30, 90])],
    "wedo": [_cnt(50, 110), _cnt(90, 150), _x10(18),
             _S(["Take 40 pencils (or straws).", "Make bundles of 10: 4 bundles."], ["Draw 40 as 4 sticks of 10.", "Count the sticks: 4."], "“40 is 4 tens, so 4 packs.”",
                [{"k": "equalgroups", "groups": 4, "each": 10, "item": "pencils"}, {"k": "bundles", "tens": 4, "ones": 0}])],
    "youdo": [_cnt(200, 260),
              _S(["Lay 6 coins of 10 dh.", "Count in tens: 10, 20 ... 60."], ["Draw a line 0 to 60. Jump 10 six times."], "“6 tens is 60.”", [{"k": "coins", "coins": [10, 10, 10, 10, 10, 10]}]),
              _mult([50, 65, 700, 120, 243, 510, 91, 302], [50, 120]), _x10(27), _cnt(300, 400),
              _x10(42, "Then 35 tens (350) and 28 tens (280) the same way."),
              _S(["Put 230 as tens counters: count them in tens.", "There are 23 tens."], ["Draw 230 as 2 hundreds and 3 tens.", "2 hundreds are 20 tens. 20 + 3 = 23 tens."],
                 "“230 is 23 tens, so 23 × 10 = 230.”", [{"k": "bundles", "tens": 23, "ones": 0}, MC]),
              _S(["Put down 1 tens counter for each week.", "Count in tens to 120: 12 counters."], ["Draw a line 0 to 120. Jump 10 each week.", "Count the jumps: 12."],
                 "“Each week is 1 ten. 120 is 12 tens.”", [NL(0, 120), {"k": "coins", "coins": [10] * 12}])],
    "exit": [_x10(24), _mult([70, 55, 300, 806], [70])],
})
# the sheet places the full-width check first: keep the letters in order (A = 7 tens)
L["prereq"].insert(0, L["prereq"].pop(2))

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Jumps of 10 first, then tens bundles, then the 100 square column.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 6, "ones": 3}, {"k": "numberline", "from": 60, "to": 90, "step": 1, "jumps": [[63, 73, "+10"], [73, 83, "+10"]]}, {"k": "base10", "a": 63, "b": 20, "op": "+"}],
        [{"k": "array", "rows": 6, "cols": 2}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "grid", "cols": 2, "rows": 6}],
        [{"k": "shapes2d", "shape": "octagon", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "pvchart", "digits": 70}],
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "bundles", "tens": 1, "ones": 0}, {"k": "pvchart", "digits": 10}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}, {"k": "countingstick", "step": 10, "ask": [3]}, {"k": "equalgroups", "groups": 3, "each": 10, "item": "eggs"}],
        [{"k": "bundles", "tens": 16, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 50, "to": 120, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 50}],
        [{"k": "numberline", "from": 90, "to": 150, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 90}],
        [{"k": "bundles", "tens": 18, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "countingstick", "step": 10, "ask": [4]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 200, "to": 260, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 200}],
        [{"k": "coins", "coins": [10, 10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 60, "step": 5, "labels": [10, 20, 30, 40, 50, 60], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10}],
        [{"k": "bundles", "tens": 27, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 300}],
        [{"k": "bundles", "tens": 42, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "bundles", "tens": 23, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "numberline", "from": 0, "to": 120, "step": 10, "labels": "all"}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "multchart", "col": 10}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 24, "ones": 0}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 63, "b": 20, "op": "+"}, {"k": "bundles", "tens": 6, "ones": 3}], {"k": "numberline", "from": 60, "to": 90, "step": 1, "jumps": [[63, 73, "+10"], [73, 83, "+10"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}),
        ({"k": "shapes2d", "shape": "octagon", "show": ["vertices"]}, {"k": "dots"}),
        ({"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "bundles", "tens": 7, "ones": 0}),
        ({"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "bundles", "tens": 1, "ones": 0}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 10, "item": "eggs"}, {"k": "multchart", "col": 10}),
        ({"k": "bundles", "tens": 16, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "hundred", "multiples": 10, "shade": [30, 90]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 50, "to": 110, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "numberline", "from": 90, "to": 150, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "bundles", "tens": 18, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "equalgroups", "groups": 4, "each": 10, "item": "pencils"}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 200, "to": 260, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 60, "step": 5, "labels": [10, 20, 30, 40, 50, 60], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}),
        ({"k": "hundred", "multiples": 10, "shade": [50, 120]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
        ({"k": "bundles", "tens": 27, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "bundles", "tens": 42, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "bundles", "tens": 23, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]}, {"k": "numberline", "from": 0, "to": 120, "step": 10, "labels": "all"}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 24, "ones": 0}, {"k": "multchart", "col": 10}),
        ({"k": "hundred", "multiples": 10, "shade": [70]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 + 20 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'bundles', 'tens': 6, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'array', 'rows': 6, 'cols': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'shapes2d', 'shape': 'octagon', 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '7:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 30, 50', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 · 20 · 30. 10, 20 and 30 are multiples of 10', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100 · 60 · 160', tool={'k': 'bundles', 'tens': 16, 'ones': 0}),
        dict(mode='say', prompt='Tell me your answer.', frame='I know 90 is a multiple of 10 because it ends in ___.', correct_when='Says it (or points while the adult says it): Multiples of 10: 30, 200, 90. Not: 1, 501, 89', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10'], [80, 90, '+10'], [90, 100, '+10']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [109, 110, 111], 'answer': 110, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 70, 90, 110', tool={'k': 'numberline', 'from': 50, 'to': 120, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [109, 110, 111], 'answer': 110, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [119, 120, 121], 'answer': 120, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [129, 130, 131], 'answer': 130, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 100, 110, 120, 130', tool={'k': 'numberline', 'from': 90, 'to': 150, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100 · 80 · 180', tool={'k': 'bundles', 'tens': 18, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 10 × 4 = 40. 4 packs', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [219, 220, 221], 'answer': 220, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [239, 240, 241], 'answer': 240, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 220, 240, 250', tool={'k': 'numberline', 'from': 200, 'to': 260, 'step': 10, 'labels': 'all'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dh', '60 dh', '70 dh'], answer='60 dh', correct_when='Points to or taps 60 dh: 60 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [119, 120, 121], 'answer': 120, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [509, 510, 511], 'answer': 510, 'card': 'number'}], correct_when='Says them (or points to them): 50, 700, 120, 510', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10'], [80, 90, '+10'], [90, 100, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100 · 100 · 70 · 270', tool={'k': 'bundles', 'tens': 27, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [329, 330, 331], 'answer': 330, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [349, 350, 351], 'answer': 350, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [369, 370, 371], 'answer': 370, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 330, 350, 370', tool={'k': 'numberline', 'from': 300, 'to': 400, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 42 × 10 with your number cards.', choices=[410, 420, 430], answer=420, correct_when='Shows 420 (number cards, arrow cards or base ten): 420 · 350 · 280', tool={'k': 'bundles', 'tens': 42, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}, {'prompt': '23 and ___.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 23 · 58', tool={'k': 'bundles', 'tens': 23, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 10 × 12 = 120. 12 weeks', tool={'k': 'numberline', 'from': 0, 'to': 120, 'step': 10, 'labels': 'all'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 × 10 with your number cards.', choices=[230, 240, 250], answer=240, correct_when='Shows 240 (number cards, arrow cards or base ten): 240 · 24 tens is 240', tool={'k': 'bundles', 'tens': 24, 'ones': 0}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 70 and 300. They end in 0 (they are made of only tens)', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10'], [80, 90, '+10'], [90, 100, '+10']]}),
    ],
})
