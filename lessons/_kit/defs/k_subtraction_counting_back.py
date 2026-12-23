"""Kindergarten · Subtraction - counting back.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 7 teaching slides (cookies 15 − 4, stars
13 − 5, 20 − 7), worksheet, true or false, answers and its Guide D teaching guide (Curriculum Hub). Kindergarten
support-block lesson: circle the start, jump back 1 at a time, the number you land on is the answer; a missing part by
counting the jumps (13 − ? = 8). CCSS test format added: "Start at __. Count back __. Where do you end?" (1.OA.C.5).
Pictures are our own: big number lines (a stretch of 0 to 20) with the start circled and red jumps going left.
Year build yb33.
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step counts back within
20 (Grade 1); every problem is now within 10 (K.OA.A.2), same problem types, same number line model."""
from lessons import _gd
import svg
from defs._k_w09 import trk, tfn
from defs._yb01 import (w4, wcount, wshape, warrow, dbl_frame, nl10, group, vis, big, fr, frs, choices, TF, MINUS)
from defs._yb33 import gurl

M = MINUS
T = dict(cell=62, h=58, fs=27)
TC = dict(cell=44, h=46, fs=24)   # smaller tracks so the 3 checks share page 1 (QA qw1: page 1 overflowed)


def sub(a, b):
    return fr(f"{a} {M} {b} = {{B}}")


def line(lo, hi, start, back=0, rings=None):
    return nl10(lo=lo, hi=hi, start=start, back=back, rings=rings if rings is not None else (start,), unit=64, fs=32)


def P(a, b, lo, hi, drawn=True, prompt=None, **kw):
    """a − b on a number line lo..hi: the jumps drawn (I Do, ★) or left for the student to draw."""
    lo, hi = max(0, a - b - 1), min(20, a + 1)
    d = dict(prompt=prompt or ("Count back on the number line. Complete." if drawn else "Circle the start. Draw the jumps back. Complete."),
             svg=line(lo, hi, a, b if drawn else 0, rings=(a,) if drawn else ()), work=sub(a, b), a=f"{a} {M} {b} = {a - b}")
    d.update(kw)
    return d


NL = lambda lo, hi, a, b: {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": [a],
                           "jumps": [[a - i, a - i - 1, ""] for i in range(b)]}


def note(a, b, lo, hi, you=True, **kw):
    steps = [f"Find {a}. Circle it.", f"Jump back 1, {b} times: count “1, 2 …”.", f"I land on {a - b}.", f"Write {a - b}."]
    d = dict(intro=f"In this problem we find {a} {M} {b} by counting back.", steps=steps, tools=[NL(lo, hi, a, b)],
             point=f"Subtract means take away, so we move back. Each jump back is 1 less. {b} jumps back from {a} lands on {a - b}.",
             ell=f"Frame: “Start at {a}. Count back {b}. I land on {a - b}.” Point to each jump as you count.",
             tier2=f"Walk it on a floor number line: stand on {a}, step back {b} times. Or a number track and a counter.",
             watch=f"Counting the start as jump 1 (lands on {a - b + 1}). Response: “The jump moves you. Count the jumps, not the numbers.”")
    if you:
        d["tell"] = "“Circle the start. Count the jumps, not the start.”"
    d.update(kw)
    return d


W4, WARM = w4([
    dict(q=f'Count the dots.{vis(svg.dots(9, per_row=5, r=14, gap=38))}{big("{B}")}', a="9", slide="Count the dots.", strand="Counting", when="fluency"),
    dict(q=f'Double 5 is{big("5 + 5 = {B}")}', a="10", slide="Double 5 is 5 + 5 = ___", strand="Doubles", when="last week"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (2nd shape)"),
    warrow(60),
])

L = dict(
    id="K_Subtraction_counting_back", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "counters", "tenframe"],
    grade="Kindergarten",
    title="Subtraction - counting back",
    ican="I can subtract by counting back on a number line.",
    ccss="K.OA.A.2, K.OA.A.1",
    wrm="WRM Year 1 · Spring Block 2 · Step 7",
    warm_domains=["Counting", "Doubles", "Shape", "Number line"],
    warm4=W4, warm=WARM,
    student_intro="In this lesson we will subtract by counting back on a number line.",
    prereq=[
        dict(q=f'Count back.{fr("9, 8, 7, {B}")}', a="6", slide="Count back: 9, 8, 7, ___"),
        dict(q=f'Find 1 less.{big("1 less than 5 is {B}")}', a="4", slide="1 less than 5 is ___"),
        dict(q=f'Cross out 3. Count how many are left.{vis(group("counter", 8, s=34, per=4))}{big("{B}")}', a="5", slide="8 counters. Cross out 3. How many are left?"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line"), ("count back", "jump back 1 each time"), ("subtract", "take away: −")],
        svg=line(3, 10, 9, 4),
        rule="Circle the first number. Jump back 1 for each one we take away. The number you land on is the answer.",
        stem="Start at ___. Count back ___. I land on ___.",
    ),
    ido=[
        P(9, 4, 4, 10, prompt="There are 9 cookies. 4 are eaten. Count back. Complete."),
        P(8, 5, 2, 9, prompt="There are 8 stars. 5 go away. Count back. Complete."),
        P(10, 6, 3, 10),
    ],
    wedo=[
        P(7, 2, 4, 8, drawn=False),
        P(10, 3, 6, 10, drawn=False),
        dict(prompt="Majid finds 8 − 3. Majid says: “8, 7, 6. I land on 6.” Circle True or False.", svg=line(4, 9, 8, 0),
             work=TF + sub(8, 3), a="False. Majid counted the start. Jump back 3: 7, 6, 5. 8 − 3 = 5."),
        dict(prompt="Count the jumps from 9 to 5. Complete.", svg=nl10(lo=4, hi=10, start=9, back=4, rings=(9, 5), unit=64, fs=32),
             work=fr(f"9 {M} {{B}} = 5"), a="4 (4 jumps back from 9 to 5)"),
    ],
    youdo=[
        P(9, 3, 0, 10, stars=1),
        P(6, 2, 3, 7, stars=1),
        P(7, 4, 2, 8, drawn=False, stars=1),
        P(10, 5, 4, 10, drawn=False, stars=2),
        dict(stars=2, prompt="Start at 8. Count back 5. Where do you end?", svg=line(2, 9, 8, 0, rings=()), work=fr("I end on {B}."),
             a="3 (8 − 5 = 3)"),
        P(9, 5, 3, 10, drawn=False, stars=2),
        dict(stars=3, prompt="Draw the jumps from 10 back to 4. Count them. Complete.", svg=nl10(lo=3, hi=10, start=10, back=0, rings=(10, 4), unit=64, fs=32),
             work=fr(f"10 {M} {{B}} = 4"), a="6 (6 jumps back from 10 to 4)"),
        P(8, 3, 4, 9, drawn=False, stars=3, prompt="There are 8 birds. 3 fly away. Count back. How many are left?"),
    ],
    exit=[
        P(10, 7, 2, 10, drawn=False, prompt="Use the number line. Find 10 − 7."),
        dict(prompt="Draw the jumps from 8 back to 4. Count them. Complete.", svg=nl10(lo=3, hi=9, start=None, back=0, rings=(8, 4), unit=64, fs=32),
             work=fr(f"8 {M} {{B}} = 4"), a="4"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 7 · Subtraction - counting back (adapted: within 10)"
L["guide_url"] = gurl("K", 5, 7)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We can subtract by counting back on a number line: start on the first number, take 1 jump back for each one we take away: “Start at ___. Count back ___. I land on ___.”</p>
<div class="dnm"><b>Do not miss:</b> circle the start. The first jump lands on the number before it (9 to 8), so we never count the start as 1.</div>
<h4>Key model</h4><p>A 0 to 10 number line (a stretch of it, big): the start circled, red jumps going left, one at a time.</p>
<h4>Avoid</h4><p>Numbers past 10 (subtracting within 20 is Grade 1). One big jump for the whole amount. Counting the start number.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), doubles (last week), shape (last term), number line to 100 (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count back from 9.</li><li>1 less than 5 is 4.</li><li>Take away 3 from 8: 5 left.</li></ul>
<div class="dnm"><b>Gate:</b> if counting back is shaky, run the instructional assistant pre-teach: a 0 to 10 line, circle 7, take 3 jumps back, one at a time.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = numbers in order on a line</li><li><b>count back</b> = jump back 1 each time</li><li><b>subtract</b> = take away</li></ul>
<h4>Teacher words</h4><ul><li>“Where do we start? Circle it.”</li><li>“How many jumps back?”</li><li>“Where did you land?”</li></ul>
<h4>Routine</h4><p>Circle, jump, count the jumps aloud, say the landing number. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Story: 9 cookies, 4 are eaten.</li><li>Circle 9.</li><li>4 jumps back, counting “1, 2, 3, 4”.</li><li>Land on 5: “9 subtract 4 is equal to 5.”</li><li>Stars 8 − 5, then 10 − 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting the start:</b> “The jump moves you. Count the jumps.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the start and the jumps; B draws the jumps and says where they land. Swap. Stem: “Start at ___. Count back ___. I land on ___.”</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Majid:</b> “Is 8 a jump? Where is the first jump?”</li><li><b>Missing part:</b> count the jumps from 9 to 5, not the numbers.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number tracks and counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: jumps drawn, count the jumps, write the landing number. Leave the missing number and the birds (★★★) until counting back is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>10 − 7 = 3. Shows: counts back the right number of jumps.</li><li>8 − ___ = 4: 4. Shows: finds a missing part by counting the jumps.</li></ul>
<h4>Show call</h4><p>Show Majid's 8 − 3 = 6: “True or false? Where is the first jump?” (False: 7, 6, 5. 8 − 3 = 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Start at ___. Count back ___. I land on ___.” “___ subtract ___ is equal to ___.”</p><h4>Support</h4><p>A floor number line, number tracks, counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “The arrow is on ___.”",
    tier2="Touch each counter once; build double 5 on a ten frame; trace each shape; count in 10s along the line.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number line, count back, subtract.",
    point="Subtract means some go away, so the number gets smaller: we move back along the line. Each jump is 1 less.",
    ell="Pre-teach number line, count back, subtract. Walk back on a floor number line as you say “count back”.",
    student="“Start at 9. Count back 4. I land on 5.” Choral, partner, on your own.",
    tier2="Stand on 9 on a floor number line; take 4 steps back, counting each step.",
    watch="Students who count 9 as 1. Response: “Stand on 9. Now step. That is 1.”")

notes = {
    "prereq": [
        _gd(intro="In this problem we count back.", steps=["Say 9, 8, 7.", "What comes next going back?", "Write 6."], tools=[{"k": "numbertrack", "from": 1, "to": 10, "marks": [7]}],
            point="Counting back says the numbers in order, each 1 less.", ell="Chant back together from 9.", tier2="Point to each number on a track.",
            watch="Writing 8. Response: “Going back: 7, then?”"),
        _gd(intro="In this problem we find 1 less than 5.", steps=["Find 5.", "Go back 1.", "Write 4."], tools=[{"k": "numbertrack", "from": 1, "to": 10, "marks": [5]}],
            point="1 less is the number just before.", ell="Frame: “1 less than 5 is 4.”", tier2="5 cubes, take 1 away, count.",
            watch="Writing 6. Response: “Less: go back.”", stuck="Gate: if 1 less is shaky, run the instructional assistant pre-teach first."),
        _gd(intro="In this problem we take away 3 counters.", steps=["Cross out 3 counters.", "Count the ones left.", "Write 5."], tools=[{"k": "counters", "n": 8}],
            point="Subtract means take away: 8 take away 3 leaves 5.", ell="Frame: “8 take away 3 is 5.”", tier2="Real counters: push 3 away.",
            watch="Counting the crossed ones too. Response: “Count only the ones left.”"),
    ],
    "ido": [note(9, 4, 4, 10, you=False, say="“Circle 9. Jump: 1, 8. 2, 7. 3, 6. 4, 5.”"),
            note(8, 5, 2, 9, you=False, say="“Start at 8. 5 jumps back.”"),
            note(10, 6, 3, 10, you=False, say="“Start at 10. 6 jumps back. Count each jump.”")],
    "wedo": [note(7, 2, 4, 8, you=False), note(10, 3, 6, 10, you=False),
             _gd(intro="In this problem Majid finds 8 − 3.", steps=["Circle 8.", "Jump back 3: 7, 6, 5.", "Majid said 6: false.", "Write 5."],
                 tools=[NL(3, 9, 8, 3)], point="Majid counted 8 as the first jump. The first jump lands on 7, so 8 − 3 = 5.",
                 ell="Thumbs down for false. Frame: “Majid counted the start.”", tier2="Floor number line: stand on 8 and step back 3.",
                 watch="Agreeing with Majid. Response: “Is 8 a jump, or the start?”"),
             _gd(intro="In this problem we find the missing number: 9 − ___ = 5.", steps=["Start at 9.", "Count the jumps to 5: 1, 2, 3, 4.", "Write 4."],
                 tools=[NL(4, 10, 9, 4)], point="The jumps from 9 to 5 are the part we took away: 4.",
                 ell="Frame: “From 9 to 5 is 4 jumps.”", tier2="Put a counter on each jump as you count.",
                 watch="Writing 5 or 9. Response: “How many jumps?”")],
    "youdo": [note(9, 3, 0, 10), note(6, 2, 3, 7), note(7, 4, 2, 8), note(10, 5, 4, 10),
              _gd(intro="In this problem we start at 8 and count back 5.", steps=["Circle 8.", "Jump back 5 times.", "I end on 3.", "Write 3."],
                  tools=[NL(2, 9, 8, 5)], tell="“Circle the start first.”", point="★★ Start at 8, 5 jumps back: 8 − 5 = 3. This is the assessment format: “Where do you end?”",
                  ell="Frame: “I start at 8. I count back 5. I end on 3.”", tier2="A number track and a counter: move it 5 times.",
                  watch="Ending on 4 (counted the start). Response: “Count the jumps, not the numbers.”"),
              note(9, 5, 3, 10),
              _gd(intro="In this problem we find 10 − ___ = 4.", steps=["Circle 10.", "Draw the jumps back to 4.", "Count them: 6 jumps. Write 6."],
                  tools=[NL(3, 10, 10, 6)], tell="“Count the jumps from 10 to 4.”", point="★★★ The jumps between 10 and 4 are the missing part: 6.",
                  ell="Frame: “From 10 to 4 is ___ jumps.”", tier2="Draw each jump and count them.", watch="Writing 4. Response: “How many jumps?”",
                  reveals="Finds a missing part. Skip if overloaded."),
              note(8, 3, 4, 9, intro="In this problem 8 birds, 3 fly away.", reveals="Story to number line. Skip if overloaded.",
                   ell="Frame: “3 fly away. 5 are left.” Act it out with 8 counters.")],
    "exit": [note(10, 7, 2, 10, you=False, reveals="3: counts back the right number of jumps."),
             _gd(intro="In this problem we find 8 − ___ = 4.", steps=["Circle 8.", "Draw the jumps back to 4.", "Count them: 4. Write 4."], tools=[NL(3, 9, 8, 4)],
                 point="Count the jumps between 8 and 4.", reveals="4: finds a missing part.", ell="Read it aloud.", tier2="Read aloud; allow a number track.",
                 watch="Writing 8. Note it for tomorrow.")],
}
for sec, lst in notes.items():
    for p, g in zip(L[sec], lst):
        p["guide"] = g if isinstance(g, str) else _gd(**g)

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
# The notes are plain _gd strings, so each card (_gd(support=...) alone) is added at the end of its note.
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def CB(a, b, ideas=None):
    """support card: a − b by counting back."""
    lo, hi = max(0, a - b - 1), min(20, a + 1)
    return S([f"Stand on {a} on a floor number line.", f"Step back 1 at a time, {b} steps, counting “1, 2 …”.", f"You stand on {a - b}."]
             + ([f"Or: make a tower of {a} cubes, take {b} off one at a time, count what is left: {a - b}."] if a <= 12 else []),
             [f"Circle {a} on the line.", f"Draw {b} small jumps to the left, one for each number we take away.", f"Write the number you land on: {a - b}."],
             f"“Start at {a}. Count back {b}. I land on {a - b}.”", [NL(lo, hi, a, b), {"k": "numbertrack", "from": hi, "to": lo, "marker": a}], ideas)


def GAP(a, c, ideas=None):
    """support card: a − ___ = c by counting the jumps."""
    b = a - c
    return S([f"Stand on {a} on a floor number line.", f"Step back to {c}, counting each step: {', '.join(str(i) for i in range(1, b + 1))}.", f"{b} steps: the missing number is {b}."],
             [f"Circle {a} and {c}.", f"Draw the jumps from {a} back to {c}.", f"Count the jumps: {b}."],
             f"“From {a} to {c} is {b} jumps. {a} − {b} = {c}.”", [NL(max(0, c - 1), min(20, a + 1), a, b), {"k": "counters", "n": a}], ideas)


_cards = {
    "prereq": [S(["Walk back on a floor number track: 9, 8, 7.", "One more step back: 6."], ["Point to 9, 8, 7 on a number track.", "The box before 7 is 6."],
                 "“Count back: each number is 1 less.”", [{"k": "numbertrack", "from": 10, "to": 1, "marker": 7}]),
               S(["Make a tower of 5 cubes.", "Take 1 off. Count: 4."], ["Find 5 on a number track.", "Step 1 back: 4."], "“1 less than 5 is 4.”",
                 [{"k": "numbertrack", "from": 1, "to": 10, "marker": 5}, {"k": "counters", "n": 5}]),
               S(["Put 8 counters on a ten frame.", "Push 3 away.", "Count the ones left: 5."], ["Cross out 3 counters.", "Count the ones not crossed out: 5."],
                 "“8 take away 3 leaves 5.”", [{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}])],
    "ido": [CB(9, 4, "Act it out: 9 cookie cards, 4 are eaten."), CB(8, 5, "Act it out: 8 star cards, 5 go away."), CB(10, 6)],
    "wedo": [CB(7, 2), CB(10, 3),
             S(["Stand on 8. Do not step yet: that is the start.", "Step back 3: 7, 6, 5.", "You stand on 5, not 6."],
               ["Circle 8.", "Draw 3 jumps: land on 7, 6, 5.", "Majid counted 8 as a jump: False."], "“The start is not a jump.”", [NL(4, 9, 8, 3)]),
             GAP(9, 5)],
    "youdo": [CB(9, 3), CB(6, 2), CB(7, 4), CB(10, 5), CB(8, 5), CB(9, 5), GAP(10, 4), CB(8, 3, "Act it out: 8 counters are birds, 3 fly away.")],
    "exit": [CB(10, 7), GAP(8, 4)],
}
for _sec, _lst in _cards.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _c in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_c)

L["warm4_guides"] = [
    _gd(intro="Count the dots.", steps=["Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Write 9."], point="The last number we say tells how many.",
        ell="Frame: “There are 9 dots.”", tier2="Put a counter on each dot.", watch="Counting a dot twice. Response: “Touch each one once.”",
        tools=[{"k": "dotcards", "n": 9, "layout": "frame"}],
        support=S(["Put 9 counters on a ten frame.", "Count: 5 on top, then 6, 7, 8, 9."], ["Cross off each dot as you count it."], "“5, then count on.”",
                  [{"k": "tenframe", "count": 9}])),
    _gd(intro="Double 5.", steps=["Show 5 fingers on one hand.", "Show 5 on the other hand.", "Count all: 10.", "Write 10."], point="Double means the same again: 5 and 5.",
        ell="Frame: “Double 5 is 10.”", tier2="Use 2 rows of 5 counters.", watch="Writing 6 (1 more). Response: “Double means the same again.”",
        tools=[{"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}],
        support=S(["Put 5 red and 5 yellow counters on a ten frame.", "The frame is full: 10."], ["Draw 5 dots and 5 dots.", "Count all: 10."],
                  "“Double 5 is 5 and 5 more: 10.”", [{"k": "fingers", "n": 10}])),
    _gd(intro="Find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Hold a real triangle block.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        support=S(["Feel a triangle, a circle and a square block.", "Count the sides of each."], ["Trace the triangle. Number its sides 1, 2, 3."],
                  "“A triangle has 3 sides.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="What number is the arrow on?", steps=["The line counts in 10s.", "Count the marks: 10, 20, 30, 40, 50, 60.", "Write 60."],
        point="Each mark on this line is 10 more.", ell="Frame: “The arrow is on 60.”", tier2="Count in 10s on fingers.",
        watch="Writing 6. Response: “The line counts in 10s.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [{"at": 60, "show": "?"}], "answer": 60}],
        support=S(["Lay down bundles of 10 straws along the line, one per mark.", "Count in 10s to the arrow: 60."], ["Write 10, 20, 30 ... under each mark.", "Read the number under the arrow: 60."],
                  "“Count in 10s to the arrow.”", [{"k": "bundles", "tens": 6, "ones": 0}])),
]

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): within 10, on the
# Kindergarten calendar again (qa/OFFGRADE_27nov.md, "Restored and adapted").

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Subtracting by counting back: the number line with the start ringed and one jump back for each one taken away (the
# lesson's model; the start is not a jump) first; the number track counted back (the floor track: one step per box)
# second; the take-away the jumps stand for (a tower of cubes, or the rekenrek beads slid back) third.
from lessons import set_best, set_support_tools  # noqa: E402
NB = lambda a, b, lo=None: {"k": "numberline", "from": lo if lo is not None else max(0, a - b - 3), "to": min(20, a + 1), "step": 1, "labels": "all", "marks": [a, {"at": a - b, "show": "?", "answer": a - b}], "jumps": [[a - i, a - i - 1, ""] for i in range(b)]}
NC = lambda a, b: dict(NB(a, b), marks=[a, a - b])
TB = lambda a, b: {"k": "numbertrack", "from": a, "to": max(0, a - b - 2), "marker": a, "hide": [a - b]}
CT = lambda a: {"k": "cube", "n": a}
RK = lambda a: {"k": "rekenrek", "beads": 20, "show": a}
CB = lambda a, b, story=None: [NB(a, b), TB(a, b), {"k": "tenframe", "count": a}]
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 9}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "fingers", "n": 10}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [{"at": 60, "show": "?", "answer": 60}]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "multiples": 10}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 10, "to": 1, "marker": 7, "hide": [6]}, NB(9, 3, 3), CT(9)],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 5, "hide": [4]}, CT(5), NB(5, 1, 0)],
        [{"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}, NB(8, 3, 0)],
    ],
    "ido": [
        [NB(9, 4), {"k": "storymat", "scene": "plate", "item": "cookie", "start": 9, "change": 4, "action": "leave", "answer": 5}, TB(9, 4)],
        [NB(8, 5), TB(8, 5), RK(8)],
        CB(10, 6),
    ],
    "wedo": [
        CB(7, 2),
        CB(10, 3),
        [NB(8, 3), TB(8, 3), RK(8)],
        [NC(9, 4), {"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}, {"k": "numbertrack", "from": 9, "to": 3, "marker": 9}],
    ],
    "youdo": [
        CB(9, 3), CB(6, 2), CB(7, 4), CB(10, 5), CB(8, 5), CB(9, 5),
        [NC(10, 6), {"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}, {"k": "numbertrack", "from": 10, "to": 2, "marker": 10}],
        [NB(8, 3), {"k": "storymat", "scene": "tree", "item": "bird", "start": 8, "change": 3, "action": "leave", "answer": 5}, TB(8, 3)],
    ],
    "exit": [CB(10, 7), [NC(8, 4), {"k": "partwhole", "whole": 8, "parts": [4, "?"], "answer": 4}, {"k": "numbertrack", "from": 8, "to": 2, "marker": 8}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "fingers", "n": 10}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}),
    ],
    "prereq": [({"k": "numbertrack", "from": 10, "to": 1, "marker": 7}, {"k": "numbertrack", "from": 9, "to": 4, "marker": 7}),
               (CT(5), {"k": "numbertrack", "from": 1, "to": 10, "marker": 5}), ({"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5})],
    "ido": [(TB(9, 4), NB(9, 4)), (TB(8, 5), NB(8, 5)), (TB(10, 6), NB(10, 6))],
    "wedo": [([TB(7, 2), CT(7)], NB(7, 2)), (TB(10, 3), NB(10, 3)), (TB(8, 3), NB(8, 3)), (TB(9, 4), NB(9, 4))],
    "youdo": [([TB(9, 3), CT(9)], NB(9, 3)), ([TB(6, 2), CT(6)], NB(6, 2)), (TB(7, 4), NB(7, 4)), (TB(10, 5), NB(10, 5)), ([TB(8, 5), CT(8)], NB(8, 5)),
              (TB(9, 5), NB(9, 5)), (TB(10, 6), NB(10, 6)), (TB(8, 3), NB(8, 3))],
    "exit": [(TB(10, 7), NB(10, 7)), (TB(8, 4), NB(8, 4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'frame'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[59, 60, 61], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [{'at': 60, 'show': '?', 'answer': 60}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 10, 'to': 1, 'marker': 7, 'hide': [6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 5, 'hide': [4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 8}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 9 − 4 = 5', tool={'k': 'numberline', 'from': 2, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 8 − 5 = 3', tool={'k': 'numberline', 'from': 0, 'to': 9, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 10 − 6 = 4', tool={'k': 'numberline', 'from': 1, 'to': 11, 'step': 1, 'labels': 'all', 'marks': [10, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, '']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 7 − 2 = 5', tool={'k': 'numberline', 'from': 2, 'to': 8, 'step': 1, 'labels': 'all', 'marks': [7, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 10 − 3 = 7', tool={'k': 'numberline', 'from': 4, 'to': 11, 'step': 1, 'labels': 'all', 'marks': [10, {'at': 7, 'show': '?', 'answer': 7}], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, '']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Majid counted the start. Jump back 3: 7, 6, 5. 8 − 3 = 5.', tool={'k': 'numberline', 'from': 2, 'to': 9, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (4 jumps back from 9 to 5)', tool={'k': 'numberline', 'from': 2, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, 5], 'jumps': [[9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, '']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 9 − 3 = 6', tool={'k': 'numberline', 'from': 3, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 6, 'show': '?', 'answer': 6}], 'jumps': [[9, 8, ''], [8, 7, ''], [7, 6, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 6 − 2 = 4', tool={'k': 'numberline', 'from': 1, 'to': 7, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[6, 5, ''], [5, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 7 − 4 = 3', tool={'k': 'numberline', 'from': 0, 'to': 8, 'step': 1, 'labels': 'all', 'marks': [7, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 10 − 5 = 5', tool={'k': 'numberline', 'from': 2, 'to': 11, 'step': 1, 'labels': 'all', 'marks': [10, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (8 − 5 = 3)', tool={'k': 'numberline', 'from': 0, 'to': 9, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 9 − 5 = 4', tool={'k': 'numberline', 'from': 1, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many jumps with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 (6 jumps back from 10 to 4)', tool={'k': 'numberline', 'from': 1, 'to': 11, 'step': 1, 'labels': 'all', 'marks': [10, 4], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 8 − 3 = 5', tool={'k': 'numberline', 'from': 2, 'to': 9, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, '']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 10 − 7 = 3', tool={'k': 'numberline', 'from': 0, 'to': 11, 'step': 1, 'labels': 'all', 'marks': [10, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 1, 'to': 9, 'step': 1, 'labels': 'all', 'marks': [8, 4], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, '']]}),
    ],
})
