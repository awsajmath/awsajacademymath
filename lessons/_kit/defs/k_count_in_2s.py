"""Kindergarten · Count in 2s (support-block lesson).
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 1 "Count in 2s": teaching slides, worksheet,
TA pre-teach, answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: things
that come in pairs (socks, gloves, shoes, eyes, wheels on bikes), ten frames filled 2 at a time, number tracks,
a number line with jumps of 2 and hundred-square windows with every 2nd number shaded. Numbers stay within 30."""
import svg
from lessons import _gd
from defs._cc_b1 import w4, big, choices, vis, fr, frs
from defs._k_w09 import trk, hwin, tfn
from defs._yb14_b import pairs, tf2s, nl2, vstack

EVEN = tuple(range(2, 31, 2))
STEM = "There are ___ equal groups of 2. There are ___ altogether."


def T(vals, cell=64):
    """a big number track."""
    return trk(vals, cell=cell, h=58, fs=28)


def NL(a, b, frm=0, to=20):
    """numberline tool with jumps of 2 from a to b."""
    st = 2 if b > a else -2
    return {"k": "numberline", "from": frm, "to": to, "jumps": [[x, x + st, ("+2" if st > 0 else "−2")] for x in range(a, b, st)]}


def HS(last, start=1):
    return {"k": "hundred", "window": [start, last], "multiples": 2}


W4, WARM = w4([
    dict(q=big("5 + 5 = {B}"), a="10", slide="5 + 5 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'A full ten frame. How many?{vis(tfn(10, cell=22))}{big("{B}")}', a="10", slide="A full ten frame. How many?", strand="Place value", when="last month"),
    dict(q=f'Circle the <b>smaller</b> number.{choices([31, 13])}', a="13", slide="Circle the smaller number: 31 or 13.", strand="Compare", when="last term"),
    dict(q=f'Count in 10s.{vis(trk([10, 20, 30, None], cell=56, h=50, fs=26))}', a="40", slide="Count in 10s: 10, 20, 30, ___", strand="Counting", when="last week"),
])

L = dict(
    id="K_Count_in_2s", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "tenframe", "objects"],
    grade="Kindergarten",
    title="Count in 2s",
    ican="I can count in 2s.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 1 · Step 1",
    warm_domains=["Add", "Place value", "Compare", "Counting"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'10, 11, 12. What comes next? Circle it.{choices([13, 14])}', a="13", slide="10, 11, 12, ___"),
        dict(q=f'<b>2 more</b> than 6 is{vis(nl2(5, 10, unit=56, fs=28, write=False))}{big("{B}")}', a="8", slide="2 more than 6 is ___"),
        dict(q=f'How many socks in 1 pair?{vis(pairs(1, "sock", s=56))}{big("{B}")}', a="2", slide="How many socks in 1 pair?"),
    ],
    intro=dict(
        vocab=[("pair", "2 things that go together"), ("count in 2s", "add 2 each time"), ("altogether", "the whole amount")],
        svg=pairs(5, "sock", s=52, nums=[2, 4, 6, 8, 10]),
        rule="Count in 2s: add 2 each time. 2, 4, 6, 8, 10.",
        stem=STEM,
    ),
    ido=[
        dict(wide=True, prompt="Count in 2s. Write how many.", svg=tf2s([2, 4, 6, 8, 10], cell=26, gap=22, boxes=True, horiz=True, write=False),
             a="2, 4, 6, 8, 10",
             notes="DO: Put 2 counters in the frame at a time. SAY: “2. Add 2 more: 4. Add 2 more: 6.” Keep going to 10. ASK: “How much more each time?” (2)."),
        dict(wide=True, prompt="How many gloves?", svg=vstack(pairs(5, "glove", s=46), nl2(0, 10, 0, 5, unit=58, fs=26), gap=6, write=False),
             work=fr("There are {B} gloves altogether."), a="10 gloves",
             notes="DO: Touch each pair and jump 2 on the line: 2, 4, 6, 8, 10. SAY: “Each jump is one pair, so it is 2 more. We land on 10.”"),
    ],
    wedo=[
        dict(prompt="How many socks?", svg=pairs(6, "sock", s=46, per=3, pgap=22),
             work=fr("There are {B} socks altogether."), a="12 socks altogether (6 equal groups of 2)",
             notes="Partners: A touches each pair, B counts in 2s: 2, 4, 6 ... 12. ASK: “Is it 6 or 12?” (6 pairs, 12 socks)."),
        dict(prompt="The 2s are colored. Color the next 3.", svg=hwin(1, rows=2, cols=10, shade=(2, 4, 6, 8, 10, 12, 14), cell=40, fs=19),
             a="16, 18, 20",
             notes="Point to each colored number: “2, 4, 6 ...” ASK: “What do you notice?” (skip 1 number each time). Color 16, 18, 20."),
        dict(prompt="Count back in 2s. Complete the track.", svg=T([20, 18, None, 14, None, 10]), a="16, 12",
             notes="ASK: “Forwards or back?” (back). SAY: “2 less each time: 20, 18, 16, 14, 12, 10.” Walk back on the number line."),
        dict(prompt="Tiny counts back in 2s. Circle Tiny's mistake.", svg=T([20, 18, 16, 14, 13]), a="13. It should be 12.",
             notes="Count back together: 20, 18, 16, 14 ... ASK: “2 less than 14?” (12). SAY: “Tiny took 1 away, not 2.”"),
    ],
    youdo=[
        dict(stars=1, prompt="How many eyes?", svg=pairs(4, "eyes", s=66, per=2), work=fr("There are {B} eyes altogether."), a="8 eyes"),
        dict(stars=1, prompt="How many wheels?", svg=pairs(5, "bike", s=56, per=5, loops=False, pgap=14), work=fr("There are {B} wheels altogether."), a="10 wheels"),
        dict(stars=1, prompt="Count in 2s. Complete the track.", svg=T([2, 4, None, 8, None], cell=60), a="6, 10"),
        dict(stars=2, prompt="Complete the track.", svg=T([10, 12, None, 16, None], cell=54), a="14, 18"),
        dict(stars=2, prompt="How many shoes?", svg=pairs(8, "shoe", s=56, per=4, pgap=20),
             work=fr("There are {B} shoes altogether."), a="16 shoes altogether (8 equal groups of 2)"),
        dict(stars=2, wide=True, prompt="Count in 2s. Write the missing numbers.", svg=nl2(0, 20, 0, 10, unit=40, fs=26, blanks=(8, 14), every=2), a="8, 14"),
        dict(stars=3, prompt="Count back in 2s. Complete the track.", svg=T([30, 28, None, None, 22], cell=60), a="26, 24"),
        dict(stars=3, wide=True, prompt="Huda colors the 2s. Circle Huda's mistake.", svg=hwin(11, rows=2, cols=10, shade=(12, 14, 15, 18, 20, 22, 24, 26, 28, 30), cell=46, fs=21),
             a="15. Huda should color 16."),
    ],
    exit=[
        dict(wide=True, prompt="Count in 2s. Complete the track.", svg=T([8, 10, None, None, 16, None], cell=70), a="12, 14, 18"),
        dict(wide=True, prompt="Count back in 2s. Complete the track.", svg=T([20, 18, None, None, 12], cell=70), a="16, 14"),
    ],
)
L["student_intro"] = "In this lesson we will count in 2s: we add 2 each time."

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 1 · Count in 2s"
L["guide_url"] = "https://drive.google.com/file/d/1sl2IZ08soJSB8sBAYcSZdZ-6j18dDUHV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 2s means adding 2 each time (2, 4, 6, 8, 10): “There are ___ equal groups of 2. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> count the things, not the pairs: 7 pairs of socks is 14 socks. Each step forwards is 2 more; each step back is 2 less.</div>
<h4>Key model</h4><p>Ten frames filled 2 at a time, then a 0 to 20 number line with jumps of 2.</p>
<h4>Avoid</h4><p>The × sign, “times” or “multiply” (later). Counting the objects in 1s.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, compare, counting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 1s from 10.</li><li>2 more than 6.</li><li>A pair is 2.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say 2 more than a number, they cannot count in 2s. Stop and practice one jump of 2 on a 0 to 20 number line. Run the instructional assistant pre-teach: socks, gloves and cubes in pairs.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pair</b> = 2 things that go together</li><li><b>count in 2s</b> = add 2 each time</li><li><b>altogether</b> = the whole amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many are in each pair?”</li><li>“Let’s count in 2s. Add 2 each time.”</li><li>“What is 2 more? What is 2 less?”</li><li>“What do you notice about these numbers?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Chant 2, 4, 6, 8, 10: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fill ten frames 2 at a time: 2, 4, 6, 8, 10.</li><li>Gloves in pairs with jumps of 2 on the number line: 10.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts in 1s:</b> “Touch one pair. Say one number: 2, 4, 6.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each pair, B says the 2s. Swap and count back.</p>
<h4>Watch for</h4><ul><li><b>Says 6 for 6 pairs of socks:</b> “Count every sock: 2, 4, 6 ...”</li><li><b>Says 13 after 14 (Tiny):</b> “2 less than 14 is 12.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 20 number line and a hundred square with the 2s colored on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: pairs and forwards tracks to 20. Leave counting back from 30 and Huda's mistake until forwards is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8, 10, 12, 14, 16, 18. Shows: counts on in 2s from a given number.</li><li>20, 18, 16, 14, 12. Shows: counts back in 2s.</li></ul>
<h4>Show call</h4><p>“8 pairs of socks is 8 socks. True or false?” (False: 2, 4, 6 ... 16 socks.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ equal groups of 2. There are ___ altogether.” “There are ___ in each pair.”</p><h4>Support</h4><p>Socks, gloves or cubes in pairs; ten frames; a 0 to 20 number line; a hundred square with the 2s colored.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 5 + 5; touch and count each counter in the frame; find 13 and 31 on a hundred square; say the 10s together.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count on in 1s.", steps=["Say 10, 11, 12.", "Say the next number.", "Write 13."], tools=[{"k": "numbertrack", "from": 10, "to": 15, "hide": [13]}],
        point="Count on in 1s from 10.", say="“10, 11, 12, what comes next?”", ell="Count aloud together.", tier2="Point on a number track.",
        watch="Writing 14. Response: “Say each number. Point to each one.”"),
    _gd(intro="In this problem we find 2 more than 6.", steps=["Put a finger on 6.", "Jump 1: 7. Jump 1 more: 8.", "Write 8."], tools=[NL(6, 8, 0, 10)],
        point="2 more: 2 jumps forwards.", say="“Start at 6. 2 more.”", ell="Frame: “2 more than 6 is 8.”", tier2="Use the number line; jump with a finger.",
        watch="Writing 7 (1 more). Response: “2 more: jump 2 times.”", stuck="Gate: if 2 more is not secure, practice +2 on a 0 to 20 number line before the lesson."),
    _gd(intro="In this problem we count the socks in 1 pair.", steps=["Touch each sock.", "Count: 1, 2.", "Write 2."], tools=[{"k": "objects", "kind": "sock", "n": 2}],
        point="A pair is 2.", say="“How many socks in a pair?”", ell="Teach “pair” with real socks.", tier2="Hold 2 real socks.",
        watch="Writing 1 (one pair). Response: “Count each sock.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: pair, count in 2s and altogether.",
                       point="Counting in 2s adds 2 each time. We count the things, 2 at a time.",
                       ell="Pre-teach 3 words: pair, count in 2s, altogether. Hold up real pairs of socks.",
                       student="“There are ___ equal groups of 2. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put socks in pairs, touch each pair and say the 2s. Keep a number line with jumps of 2 on show.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we fill ten frames 2 at a time.", steps=["Put 2 counters in the frame: 2.", "Add 2 more: 4.", "Keep going: 6, 8, 10.", "Write each number in its box."],
        tools=[{"k": "tenframe", "count": 10}, NL(0, 10, 0, 10)], point="Each new row is 2 more.", say="“Add 2 more. How many now?”",
        student="“2, 4, 6, 8, 10. I add 2 each time.”", ell="Chant the 2s together as you point.", tier2="Real counters in a real ten frame.",
        watch="Counting the counters in 1s. Response: “Touch the 2 in a row. Say one number.”"),
    _gd(intro="In this problem we count gloves in 2s.", steps=["Touch the first pair: 2.", "Jump 2 on the line for each pair.", "Say 2, 4, 6, 8, 10.", "Write 10."],
        tools=[NL(0, 10, 0, 10), {"k": "objects", "kind": "sock", "n": 10}], point="One pair is one jump of 2.", say="“Each jump is 2 more.”",
        student="“There are 5 equal groups of 2. There are 10 altogether.”", ell="Point to each jump as you say the number.", tier2="Real gloves in pairs on the line.",
        watch="Writing 6 (the pairs). Response: “Count every glove: 2, 4, 6 ...”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count pairs of socks.", steps=["Count the pairs: 6.", "Count the socks in 2s: 2, 4 ... 12.", "Write 6 and 12."],
        tools=[{"k": "objects", "kind": "sock", "n": 12}, NL(0, 12)], point="Count the socks, not only the pairs.", say="“How many pairs? How many socks?”",
        student="“There are 6 equal groups of 2. There are 12 socks altogether.”", ell="Partners say the stem together.", tier2="Put a counter on each pair; count the counters in 2s on the line.",
        watch="Writing 6 for both. Response: “Count every sock.”"),
    _gd(intro="In this problem we color the 2s.", steps=["Read the colored numbers: 2, 4 ... 14.", "Skip 15.", "Color 16, 18 and 20."],
        tools=[HS(20)], point="The 2s are every 2nd number.", say="“What do you notice?”", student="“I skip a number each time.”",
        ell="Frame: “The next 2 is ___.”", tier2="Count in 1s; whisper the odd numbers, say the 2s loud.", watch="Coloring 15. Response: “Skip one. Color the next.”"),
    _gd(intro="In this problem we count back in 2s.", steps=["Start at 20.", "2 less: 18.", "2 less: 16. Write it.", "Keep going: 14, 12, 10."],
        tools=[NL(20, 10)], point="Count back: 2 less each time.", say="“What is 2 less?”", student="“20, 18, 16, 14, 12, 10.”",
        ell="Gesture: hand moves down for back.", tier2="Jump back on the number line.", watch="Writing 17 (1 less). Response: “2 less: jump back 2.”"),
    _gd(intro="In this problem we find Tiny's mistake.", steps=["Count back with Tiny: 20, 18, 16, 14.", "2 less than 14 is 12.", "Tiny wrote 13.", "Circle 13."],
        tools=[NL(20, 12)], point="Each step back is 2 less.", say="“2 less than 14?”", student="“Tiny's mistake is 13. It should be 12.”",
        ell="Frame: “The mistake is ___.”", tier2="Use the number line.", watch="Agreeing with Tiny. Response: “Jump back 2 from 14. Where do you land?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count eyes.", steps=["Touch one face: 2 eyes.", "Count in 2s: 2, 4, 6, 8.", "Write 8."], tools=[NL(0, 8, 0, 10)],
        point="★ Each face is a pair.", tell="“Each face has 2 eyes.”", ell="Point to your own eyes: “2 eyes.”", tier2="2 counters for each face.",
        watch="Writing 4 (the faces). Response: “Count the eyes.”"),
    _gd(intro="In this problem we count wheels.", steps=["Touch one bike: 2 wheels.", "Count in 2s: 2, 4, 6, 8, 10.", "Write 10."], tools=[NL(0, 10, 0, 10)],
        point="★ Each bike has 2 wheels.", tell="“Touch each wheel once.”", ell="Teach “wheel” with the picture.", tier2="Count in 1s first, then in 2s.",
        watch="Writing 5. Response: “How many wheels on each bike?”"),
    _gd(intro="In this problem we complete a track.", steps=["Read 2, 4.", "2 more than 4 is 6.", "2 more than 8 is 10."], tools=[NL(2, 10, 0, 10)],
        point="★ Add 2 each time.", tell="“Add 2 each time.”", ell="Chant 2, 4, 6, 8, 10.", tier2="Number line beside the track.",
        watch="Writing 5. Response: “2 more, not 1 more.”"),
    _gd(intro="In this problem we complete a track past 10.", steps=["Read 10, 12.", "2 more is 14.", "2 more than 16 is 18."], tools=[NL(10, 20)],
        point="★★ Count in 2s past 10.", tell="“Start at 10. Add 2 each time.”", ell="Frame: “2 more than 12 is 14.”", tier2="Hundred square with the 2s colored.",
        watch="Writing 13. Response: “2 more: jump 2.”"),
    _gd(intro="In this problem we count shoes.", steps=["Count the pairs: 8.", "Count the shoes in 2s: 2, 4 ... 16.", "Write 16."], tools=[NL(0, 16), {"k": "objects", "n": 16}],
        point="★★ Pairs and the total.", tell="“Count the pairs. Then count every shoe.”", ell="Say the stem with a partner.", tier2="Cross off each pair as you count.",
        watch="Writing 8 for the shoes. Response: “8 pairs. How many shoes?”"),
    _gd(intro="In this problem we find missing numbers on a number line.", steps=["Follow the jumps: 2, 4, 6.", "The next jump lands on 8.", "Keep going to 14."], tools=[NL(0, 20)],
        point="★★ Each jump is 2.", tell="“Read the numbers under the jumps.”", ell="Point to each jump: “+2.”", tier2="Count each tick in 1s, then the jumps in 2s.",
        watch="Writing 7 or 9. Response: “Look at the jump. Where does it land?”"),
    _gd(intro="In this problem we count back from 30.", steps=["Start at 30, 28.", "2 less: 26.", "2 less: 24.", "Check: 22."], tools=[NL(30, 22, 20, 30)],
        point="★★★ Count back past 30.", tell="“2 less each time.”", ell="Frame: “2 less than 28 is 26.”", tier2="Hundred square window 21 to 30.",
        watch="Writing 27. Response: “2 less: jump back 2.”", reveals="Counts back in 2s to 30. Skip if overloaded."),
    _gd(intro="In this problem we find Huda's mistake.", steps=["Read the colored numbers: 12, 14.", "The next 2 is 16.", "Huda colored 15.", "Circle 15."], tools=[HS(30, 11)],
        point="★★★ The 2s skip one number each time.", tell="“Check each colored number. Is it 2 more?”", ell="Frame: “Huda should color ___.”",
        tier2="Count the 2s aloud along the row.", watch="Missing the mistake. Response: “Say the colored numbers. Is 15 a 2?”", reveals="Sees the 2s pattern. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count on in 2s.", steps=["Read 8, 10.", "Write 12 and 14.", "Read 16. Write 18."], tools=[NL(8, 18)],
        point="Count on in 2s from a given number.", reveals="12, 14, 18.", ell="Read the prompt aloud.", tier2="Allow the number line.", watch="Counting in 1s. Note it for tomorrow."),
    _gd(intro="In this problem we count back in 2s.", steps=["Read 20, 18.", "Write 16 and 14.", "Check: 2 less is 12."], tools=[NL(20, 12)],
        point="Count back in 2s.", reveals="16, 14.", ell="Read the prompt aloud.", tier2="Allow the number line.", watch="Writing 17. Note it; practice counting back tomorrow."),
]): p["guide"] = g


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes, tools preloaded ----------
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(p, s):
    p["guide"] = p["guide"] + _gd(support=s)


def pairs_card(n, thing, things):      # n pairs of a thing: count in 2s to 2n
    seq = ", ".join(str(2 * i) for i in range(1, n + 1))
    return _S([f"Make {n} pairs: {n} towers of 2 cubes, one tower for each pair of {things}.", "Touch one tower at a time.", f"Say one number for each pair: {seq}.",
               f"Check: count every cube in 1s. Same answer: {2 * n}."],
              [f"Ring each pair with a loop: {n} loops.", f"Write the 2s under the loops: {seq}.", f"Show the jumps of 2 on a number line to {2 * n}."],
              f"“Each pair is 2 {things}, so each pair is 2 more. {n} pairs make {2 * n} {things}.”",
              [{"k": "objects", "kind": "sock" if thing in ("sock", "glove", "shoe") else "cube", "n": 2 * n}, NL(0, 2 * n, 0, max(10, 2 * n))])


def track_card(vals, ans, back=False):  # complete a track counting in 2s
    a, b = vals[0], vals[-1]
    st = "2 less" if back else "2 more"
    return _S([f"Build a cube tower for {a}, or put {a} counters on ten frames.", f"{'Take away' if back else 'Add'} 2 cubes each time and say the number.",
               f"Write the missing numbers: {ans}."],
              [f"Draw a number line from {min(a, b)} to {max(a, b)}.", f"Draw jumps of 2 {'back' if back else 'forwards'} from {a}.", f"Each jump lands on the next number: {st}."],
              f"“Counting in 2s {'back' if back else 'on'} is {st} each time. We skip 1 number.”", [NL(a, b, min(a, b) - (min(a, b) % 10), max(10, max(a, b) + (-max(a, b)) % 10))])


for p, s in zip(L["prereq"], [
    _S(["Line up number cards 10 to 15.", "Touch and say: 10, 11, 12 ...", "Turn over the next card: 13."], ["Number track 10 to 15: step 1 right from 12."],
       "“Counting on in 1s, each number is 1 more: 12, 13.”", [{"k": "numbertrack", "from": 10, "to": 15, "hide": [13]}]),
    _S(["Put 6 cubes in a tower.", "Add 1 cube: 7. Add 1 more: 8."], ["Number line 0 to 10: from 6, draw 2 small jumps: 7, 8.", "Then 1 big jump of 2 from 6 to 8."],
       "“2 more is 1 more and 1 more again: 6, 7, 8.”", [NL(6, 8, 0, 10), {"k": "tenframe", "count": 6, "count2": 2}]),
    _S(["Hold up 2 real socks.", "Count each sock: 1, 2."], ["Draw 2 socks and a loop around them: 1 pair."], "“A pair is 2 things that go together.”",
       [{"k": "objects", "kind": "sock", "n": 2}]),
]): _add(p, s)
for p, s in zip(L["ido"], [
    _S(["Put 2 counters in a ten frame: say 2.", "Add 2 more counters: say 4.", "Keep going: 6, 8, 10."],
       ["Draw a ten frame. Fill 2 boxes at a time.", "Write the total under each step: 2, 4, 6, 8, 10."],
       "“We add 2 each time, so we say every 2nd number: 2, 4, 6, 8, 10.”", [{"k": "tenframe", "count": 10}, NL(0, 10, 0, 10)]),
    pairs_card(5, "glove", "gloves"),
]): _add(p, s)
for p, s in zip(L["wedo"], [
    pairs_card(6, "sock", "socks"),
    _S(["Line up number cards 1 to 20.", "Put a cube on every 2nd card: 2, 4 ... 14.", "Keep going: 16, 18, 20."],
       ["On the hundred square, say the numbers in 1s: whisper the white ones, say the colored ones loud.", "The next loud numbers are 16, 18, 20."],
       "“The 2s skip 1 number each time. After 14 we skip 15 and color 16.”", [HS(20), {"k": "numcards", "from": 1, "to": 20}]),
    track_card([20, 18, 16, 14, 12, 10], "16 and 12", back=True),
    _S(["Build a tower of 20 cubes in 2s.", "Take away 2 at a time: 18, 16, 14.", "Take 2 more: 12. Tiny wrote 13."],
       ["Number line: jump back 2 from 14. You land on 12, not 13."], "“Count back in 2s is 2 less. 13 is only 1 less than 14.”", [NL(20, 12)]),
]): _add(p, s)
for p, s in zip(L["youdo"], [
    pairs_card(4, "eye", "eyes"), pairs_card(5, "wheel", "wheels"),
    track_card([2, 4, 6, 8, 10], "6 and 10"), track_card([10, 12, 14, 16, 18], "14 and 18"),
    pairs_card(8, "shoe", "shoes"),
    _S(["Lay a 0 to 20 number track. Hop a counter 2 boxes at a time from 0.", "Say where it lands: 2, 4, 6, 8 ... 14."],
       ["On the number line, read the jumps: +2 each time.", "The missing numbers are 8 and 14."], "“Each jump is 2 more, so after 6 comes 8, and after 12 comes 14.”", [NL(0, 20)]),
    track_card([30, 28, 26, 24, 22], "26 and 24", back=True),
    _S(["Lay number cards 11 to 30. Put a cube on 12, 14, then every 2nd card.", "Look at the cubes: 16 has a cube, 15 does not."],
       ["Say the colored numbers: 12, 14, 15 ... 15 is only 1 more than 14.", "Ring 15. The 2 should be 16."], "“The 2s are every 2nd number: 12, 14, 16. 15 is not a 2.”", [HS(30, 11)]),
]): _add(p, s)
for p, s in zip(L["exit"], [track_card([8, 10, 12, 14, 16, 18], "12, 14 and 18"), track_card([20, 18, 16, 14, 12], "16 and 14", back=True)]): _add(p, s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 5 and 5.", steps=["Show 5 fingers on one hand.", "Show 5 on the other hand.", "Count them all: 10.", "Write 10."],
        point="5 and 5 make 10: 2 full hands fill a ten frame.", ell="Frame: “5 and 5 make ___.”", tier2="Use 2 hands of fingers.",
        watch="Writing 55. Response: “Show both hands. How many fingers?”", tools=[{"k": "fingers", "n": 10}],
        support=_S(["Put 5 red counters and 5 yellow counters on a ten frame.", "Count them all: 10."], ["Draw 5 dots on the top row and 5 on the bottom row of a ten frame."],
                   "“5 and 5 fill the frame. A full frame is 10.”", [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "fingers", "n": 10}])),
    _gd(intro="In this box we count a full ten frame.", steps=["Count the top row: 5.", "Count on the bottom row: 6 to 10.", "Write 10."],
        point="A full ten frame is always 10.", ell="Frame: “A full frame is ___.”", tier2="Fill a real ten frame with counters.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 10}],
        support=_S(["Fill a ten frame with 10 counters.", "Count each one as you put it in."], ["Count the top row (5) and the bottom row (5): 5 and 5 is 10."],
                   "“A full ten frame has 10. We can know it without counting.”", [{"k": "tenframe", "count": 10}])),
    _gd(intro="In this box we circle the smaller number.", steps=["Read 31 and 13.", "13 is 1 ten and 3 ones. 31 is 3 tens and 1 one.", "Circle 13."],
        point="The tens tell more: 1 ten is less than 3 tens, so 13 is smaller.", ell="Frame: “13 is smaller than 31.”", tier2="Find both on a hundred square.",
        watch="Circling 31 (sees a 1). Response: “How many tens in each?”", tools=[{"k": "compare", "a": 31, "b": 13}],
        support=_S(["Build 13: 1 ten rod and 3 cubes. Build 31: 3 ten rods and 1 cube.", "Put them side by side: 13 is smaller."],
                   ["Find 13 and 31 on a hundred square: 13 comes first."], "“13 has 1 ten. 31 has 3 tens. Fewer tens means smaller.”",
                   [{"k": "compare", "a": 31, "b": 13}, {"k": "bundles", "tens": 1, "ones": 3}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next ten: 40.", "Write 40."],
        point="Counting in 10s adds 1 ten each time.", ell="Frame: “After 30 comes ___.”", tier2="Count ten rods: 10, 20, 30, 40.",
        watch="Writing 31. Response: “We count in tens, not ones.”", tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}],
        support=_S(["Lay down ten rods one at a time.", "Say 10, 20, 30, then 40."], ["Draw 4 long lines (tens). Write 10, 20, 30, 40 under them."],
                   "“Each rod is 10. One more rod is 10 more.”", [{"k": "bundles", "tens": 4, "ones": 0}])),
]
L["prereq"][0]["guide"] = L["prereq"][0]["guide"].replace("<li>Write 13.</li>", "<li>Circle 13.</li>")   # check A is now circle 1 of 2 (page 1 fit)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Counting in 2s is Grade 2 (even numbers, 2.OA.C.3); Kindergarten counts by 1s and 10s only (K.CC.A.1)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}, {"k": "flashdots", "n": 10, "style": "fingers", "seconds": 2}],
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "numberline", "from": 0, "to": 40, "labels": "all", "marks": [31, 13, 31]}, {"k": "compare", "a": 31, "b": 13}, {"k": "bundles", "tens": 3, "ones": 1}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}, {"k": "hundred", "window": [1, 50]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 10, "to": 15, "hide": [13]}, {"k": "numberline", "from": 10, "to": 15, "labels": "all", "marks": [{"at": 13, "show": "?", "answer": 13}]}, {"k": "numcards", "from": 10, "to": 15, "hide": [13]}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 8, "+2"]]}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 10}],
        [{"k": "equalgroups", "groups": 1, "each": 2, "total": "?", "answer": 2, "item": "socks"}, {"k": "objects", "kind": "sock", "n": 2}, {"k": "countingstick", "step": 2, "from": 0, "ask": [1]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 10}, {"k": "countingstick", "step": 2, "from": 0, "ask": [1]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10]}],
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10, "item": "gloves"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [5]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 6, "each": 2, "total": "?", "answer": 12, "item": "socks"}, {"k": "numberline", "from": 0, "to": 12, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [6]}],
        [{"k": "hundred", "window": [1, 20], "multiples": 2}, {"k": "countingstick", "step": 2, "from": 0, "ask": [8]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [8]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14, 16]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"]]}, {"k": "countingstick", "step": 2, "from": 0}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8, "item": "eyes"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [4]}],
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10, "item": "wheels"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [5]}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [3]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [7]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14, 16, 18]}],
        [{"k": "equalgroups", "groups": 8, "each": 2, "total": "?", "answer": 16, "item": "shoes"}, {"k": "numberline", "from": 0, "to": 16, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [8]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [4]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14]}],
        [{"k": "numberline", "from": 20, "to": 30, "jumps": [[30, 28, "−2"], [28, 26, "−2"], [26, 24, "−2"], [24, 22, "−2"]]}, {"k": "countingstick", "step": 2, "from": 0}, {"k": "hundred", "window": [1, 30], "shade": [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]}],
        [{"k": "hundred", "window": [11, 30], "multiples": 2}, {"k": "countingstick", "step": 2, "from": 0}, {"k": "numberline", "from": 0, "to": 16, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [6]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14, 16, 18]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [8]}, {"k": "hundred", "window": [1, 20], "shade": [2, 4, 6, 8, 10, 12, 14, 16]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 5}, {"k": "fingers", "n": 10}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "bundles", "tens": 3, "ones": 1}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "marks": [31, 13, 31]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}),
    ],
    "prereq": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numbertrack", "from": 10, "to": 15}),
        ({"k": "cube", "n": 6}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 8, "+2"]]}),
        ({"k": "fingers", "n": 2}, {"k": "matchline", "a": 2, "b": 1, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 2}, {"k": "tenframe", "count": 10}),
        ({"k": "cube", "towers": [5, 5, 2]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [6, 6, 2]}, {"k": "numberline", "from": 0, "to": 12, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}),
        ({"k": "cube", "n": 1}, {"k": "hundred", "window": [1, 20], "multiples": 2}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"]]}),
        ({"k": "cube", "n": 20}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"]]}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [4, 4, 2]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}),
        ({"k": "cube", "towers": [5, 5, 2]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}),
        ({"k": "tenframe", "count": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}),
        ({"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}),
        ({"k": "cube", "towers": [8, 8, 2]}, {"k": "numberline", "from": 0, "to": 16, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}),
        ({"k": "numbertrack", "from": 0, "to": 20}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}),
        ({"k": "tenframe", "count": 30, "frames": 3}, {"k": "numberline", "from": 20, "to": 30, "jumps": [[30, 28, "−2"], [28, 26, "−2"], [26, 24, "−2"], [24, 22, "−2"]]}),
        ({"k": "cube", "n": 11}, {"k": "hundred", "window": [11, 30], "multiples": 2}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"]]}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 18, "−2"], [18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'fingers', 'n': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 13], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numberline', 'from': 0, 'to': 40, 'labels': 'all', 'marks': [31, 13, 31]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10']]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numbertrack', 'from': 10, 'to': 15, 'hide': [13]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[6, 8, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many socks with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 1, 'each': 2, 'total': '?', 'answer': 2, 'item': 'socks'}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the answer.', frame='2, 4, 6, 8, ___', correct_when='Says it (or points while the adult says it): 2, 4, 6, 8, 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many gloves with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 gloves', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': '?', 'answer': 10, 'item': 'gloves'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many socks.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12 socks altogether (6 equal groups of 2)', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': '?', 'answer': 12, 'item': 'socks'}),
        dict(mode='build', prompt='Use a counter on the hundred square to show the next 3.', correct_when='Builds it: 16, 18, 20', tool={'k': 'hundred', 'window': [1, 20], 'multiples': 2}),
        dict(mode='say', prompt='Say the answer.', frame='16, ___', correct_when='Says it (or points while the adult says it): 16, 12', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[20, 18, '−2'], [18, 16, '−2'], [16, 14, '−2'], [14, 12, '−2'], [12, 10, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 13, 15], answer=13, correct_when='Shows the 13 card: 13. It should be 12.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[20, 18, '−2'], [18, 16, '−2'], [16, 14, '−2'], [14, 12, '−2']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many eyes with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 eyes', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8, 'item': 'eyes'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many wheels with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 wheels', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': '?', 'answer': 10, 'item': 'wheels'}),
        dict(mode='say', prompt='Say the answer.', frame='6, ___', correct_when='Says it (or points while the adult says it): 6, 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2']]}),
        dict(mode='say', prompt='Say the answer.', frame='14, ___', correct_when='Says it (or points while the adult says it): 14, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many shoes.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16 shoes altogether (8 equal groups of 2)', tool={'k': 'equalgroups', 'groups': 8, 'each': 2, 'total': '?', 'answer': 16, 'item': 'shoes'}),
        dict(mode='say', prompt='Say the numbers.', frame='8, ___', correct_when='Says it (or points while the adult says it): 8, 14', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='say', prompt='Say the answer.', frame='26, ___', correct_when='Says it (or points while the adult says it): 26, 24', tool={'k': 'numberline', 'from': 20, 'to': 30, 'jumps': [[30, 28, '−2'], [28, 26, '−2'], [26, 24, '−2'], [24, 22, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15. Huda should color 16.', tool={'k': 'hundred', 'window': [11, 30], 'multiples': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the answer.', frame='12, 14, ___', correct_when='Says it (or points while the adult says it): 12, 14, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2']]}),
        dict(mode='say', prompt='Say the answer.', frame='16, ___', correct_when='Says it (or points while the adult says it): 16, 14', tool={'k': 'numberline', 'from': 0, 'to': 20, 'jumps': [[20, 18, '−2'], [18, 16, '−2'], [16, 14, '−2'], [14, 12, '−2']]}),
    ],
})
