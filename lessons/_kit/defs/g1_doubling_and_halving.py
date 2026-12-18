"""G1 · Doubling and halving (support block).
Sources: WRM Y2 Spring Block 2 Step 11 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: ten frames with the first
amount in red and the same amount again in yellow (double), counters dealt into 2 equal boxes (half), cubes and tens
rods. Drawing helpers come from the G2 lesson of the same step (defs/g2_doubling_and_halving.py)."""
import svg
from lessons import yes_no, _gd, coins_svg
from defs.g2_doubling_and_halving import tframes as _tf, pair, halves, two_way, cubes_box, rods, labelled, two_groups
from defs._yb03 import eq, eqs, calc, picks, vis, W, _w, shown


def tframes(*a, **k):
    return shown(_tf(*a, **k))


L = dict(
    id="G1_Doubling_and_halving", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "equalgroups", "bundles", "numberline"],
    grade="Grade 1",
    title="Doubling and halving",
    ican="I can double a number and halve a number.",
    ccss="2.OA.C.3, 3.OA.A.1, 3.OA.A.2",
    wrm="WRM Year 2 · Spring Block 2 · Step 11",
    warm_domains=["Add", "Place value", "Place value", "Time"],
    prereq=[
        dict(q=calc("5 + 5"), a="10", slide="5 + 5 = ___", calc=True),
        dict(q=calc("4 × 2"), a="8", slide="4 × 2 = ___", calc=True),
        dict(q=f'Are the 2 parts <b>equal</b>?<div class="vis">{two_groups(4, 2)}</div>{yes_no()}',
             a="No (4 and 2)", slide="Are the 2 parts equal? 4 counters and 2 counters."),
    ],
    intro=dict(
        vocab=[("double", "the same amount again (× 2)"), ("half", "one of 2 equal parts (÷ 2)"), ("equal parts", "parts that are the same")],
        svg=two_way(tframes(5), tframes(5, 5)),
        rule="Double: the same amount again. Double 5 = 5 + 5 = 10. Half: 2 equal parts. Half of 10 = 5.",
        stem="Double ___ is ___.  Half of ___ is ___.",
    ),
    ido=[
        dict(prompt="Find double 3.", svg=pair(tframes(3), tframes(3, 3), "double", v=True),
             work=eqs("3 + 3 = {B}", "3 × 2 = {B}"),
             a="3 + 3 = 6, 3 × 2 = 6, double 3 = 6",
             notes="DO: Point to the 3 red counters. Add 3 yellow, one at a time. SAY: 'The same amount again. 3 + 3 = 6. 2 groups of 3: 3 × 2 = 6. Double 3 is 6.'"),
        dict(prompt="Find half of 10.", svg=pair(tframes(10), halves(10), "halve", v=True),
             work=eqs("10 ÷ 2 = {B}"),
             a="10 ÷ 2 = 5 (half of 10 = 5)",
             notes="DO: Deal 10 counters into 2 boxes: 'one for you, one for you.' SAY: 'The 2 parts are equal: 5 and 5. Half of 10 is 5. 10 ÷ 2 = 5.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Which picture shows doubling? Circle A or B.",
             svg=svg.stack(labelled("A", pair(tframes(4), tframes(4, 2))), labelled("B", pair(tframes(4), tframes(4, 4))), gap=18),
             work=picks("A", "B"), a="B (4 and 4 more = 8). A only adds 2.",
             notes="ASK: 'In A, how many red? How many yellow? The same amount again?' (No, only 2.) 'In B?' (4 and 4.) Students say: 'B shows doubling.'"),
        dict(prompt="Find double 5.", svg=pair(tframes(5), tframes(5, 5), "double", v=True),
             work=eqs("5 + 5 = {B}", "5 × 2 = {B}"), a="5 + 5 = 10, 5 × 2 = 10, double 5 = 10",
             notes="Partners: A says 'double 5 is 5 + 5', B says 'that is 5 × 2'. Count the counters to check: 10."),
        dict(wide=True, prompt="Which picture shows halving? Circle A or B.",
             svg=svg.stack(labelled("A", pair(tframes(8), halves(8))), labelled("B", pair(tframes(8), two_groups(5, 3))), gap=18),
             work=picks("A", "B"), a="A (4 and 4: 2 equal parts). B is 5 and 3, not equal.",
             notes="ASK: 'Count each part. Are the 2 parts equal?' A: 4 and 4, yes. B: 5 and 3, no. SAY: 'Half means 2 equal parts.'"),
        dict(wide=True, prompt="Double 2 is 4. Find double 20.", svg=pair(rods(2, s=16), rods(4, s=16), "double"),
             work=eq("2 + 2 = {B}{SP}20 + 20 = {B}"), a="2 + 2 = 4, so 20 + 20 = 40 (double 20 = 40)",
             notes="SAY: '2 tens. Double it: 4 tens. 4 tens is 40.' ASK: 'Double 3 is 6. So double 30 is?' (60)."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the double. Complete.", svg=pair(cubes_box(4), cubes_box(0, w=280), write=True, v=True),
             work=eq("4 + 4 = {B}"), a="Draw 4 more cubes (8 in all). 4 + 4 = 8"),
        dict(stars=1, prompt="Double 6. Complete.", svg=pair(tframes(6), tframes(6, 6), "double", v=True),
             work=eqs("6 + 6 = {B}"), a="6 + 6 = 12"),
        dict(stars=1, prompt="Draw counters to show half of 8.", svg=pair(tframes(8), halves(8, show=False), "halve", write=True, v=True),
             work=eq("8 ÷ 2 = {B}"), a="4 in each box. 8 ÷ 2 = 4"),
        dict(stars=2, prompt="Majid says half of 12 is 10. Is Majid correct? Circle Yes or No.",
             svg=svg.stack(svg.speech("Majid", "Half of 12 is 10.", 200), tframes(12), gap=10),
             work=yes_no() + eq("12 ÷ 2 = {B}"), a="No. Majid took away 2. Half of 12 = 6"),
        dict(stars=2, prompt="Complete.", svg=pair(tframes(16), halves(16, r=11, gap=28, show=False), "halve", write=True, v=True),
             work=eqs("16 ÷ 2 = {B}"), a="8"),
        dict(stars=2, wide=True, prompt="Double 3. Then double 30.", svg=pair(rods(3, s=16), rods(6, s=16), "double", write=True),
             work=eq("3 + 3 = {B}{SP}30 + 30 = {B}"), a="6 · 60"),
        dict(stars=3, prompt="Is Amir correct? Circle Yes or No.",
             svg=svg.stack(svg.speech("Khadija", "Half of my number is 6.", 230), svg.speech("Amir", "Khadija's number is 3.", 200), gap=8),
             work=yes_no() + eq("Khadija's number is {B}."), a="No. Amir halved 6. Double 6 = 12, so Khadija's number is 12"),
        dict(stars=3, wide=True, prompt="Find the missing numbers.",
             work=eqs("Double {B} = 14", "Half of {B} = 5"), a="7 · 10"),
    ],
    exit=[
        dict(wide=True, prompt="Find double 9.", svg=pair(tframes(9), tframes(9, 9), "double"), work=eq("9 + 9 = {B}{SP}Double 9 = {B}"),
             a="9 + 9 = 18, double 9 = 18"),
        dict(wide=True, prompt="Draw counters to show half of 14.", svg=pair(tframes(14), halves(14, r=11, gap=28, show=False), "halve", write=True), work=eq("Half of 14 = {B}"),
             a="7 in each box. Half of 14 = 7"),
    ],
)

L["warm4"] = [
    W(calc("9 + 5"), "14", "9 + 5 = ___", "Add", "fluency", calc=True),
    W(f'Count the tens and ones. Write the number.<div class="vis">{svg.base10(4, 3)}</div>' + eq("{B}"), "43",
      "Count the tens and ones. Write the number. ___", "Place value", "last month"),
    W(f'Count the tens and ones.<div class="vis">{svg.base10(1, 7)}</div>' + eq("{B}"), "17",
      "Count the tens and ones: 1 ten and 7 ones.", "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
    W(f'Write the time.<div class="vis">{svg.clock(4, 0, r=96)}</div>' + eq("{B} o’clock"), "4 o’clock",
      "Write the time. ___ o’clock (the hour hand points to 4)", "Time", "last week"),
]
L["student_intro"] = "In this lesson we will double a number and halve a number. Double means the same again. Half means 2 equal parts."

# ---------- Guide D (Y2 Spr B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 11 · Doubling and halving"
L["guide_url"] = "https://drive.google.com/file/d/1HKzE47va5dWHzDhqmRlJIZN-eDhxWxvd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Double means the same amount again (× 2); half means 2 equal parts (÷ 2); halving undoes doubling: “Double ___ is ___.” “Half of ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> doubling is NOT adding 2, and halving is NOT taking away 2. The 2 parts of a half must be equal.</div>
<h4>Key model</h4><p>Ten frames: fill the same amount again to double; deal into 2 equal boxes to halve.</p>
<h4>Avoid</h4><p>Halving odd numbers. Calling unequal parts “half”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, tens and ones, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add a number to itself: 5 + 5.</li><li>Count in 2s.</li><li>Are the 2 parts equal?</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot add a number to itself or see equal parts, run the instructional assistant pre-teach first: build 4 and 4 on a ten frame; split 8 cubes into 2 equal towers.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same amount again (× 2)</li><li><b>half</b> = one of 2 equal parts (÷ 2)</li><li><b>equal parts</b> = parts that are the same</li></ul>
<h4>Teacher words</h4><ul><li>“Does this show doubling? How do you know?”</li><li>“Doubling is the same amount again. Is that adding 2?”</li><li>“Are the 2 parts equal? Then it is half.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stems: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Double: the same amount again on a ten frame.</li><li>Write it as + and as × 2.</li><li>Half: deal into 2 equal boxes.</li><li>Write it as ÷ 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Double 3 = 5</b> (adding 2): “Show 3. Now 3 more.”</li><li><b>Half of 10 = 8</b> (taking 2): “Share into 2 equal boxes.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “double ___ is ___ + ___”, partner B says the × 2 fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Choosing the +2 picture:</b> count the red and the yellow.</li><li><b>Unequal parts called half:</b> count each part.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Doubling or adding 2?” “Halving or taking 2?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Ten frames and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: double with a picture, half with a picture, Majid's mistake. Leave double 30 and Khadija's number until the model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Double 9 = 9 + 9 = 18. Shows: doubling is the same amount again.</li><li>Half of 14 = 7. Shows: halving makes 2 equal parts.</li></ul>
<h4>Show call</h4><p>Show “Double ___ = 16”. “How can halving help you find the missing number?” (Half of 16 is 8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___. It is ___ × 2.” “Half of ___ is ___. It is ___ ÷ 2.”</p><h4>Support</h4><p>Ten frames, two-color counters and 2 sharing boxes on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have counters, base ten, rods and cubes and a clock on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: double, half, equal parts.",
    point="Double is the same amount again, so the amount gets 2 times bigger. Half is 2 equal parts, so it undoes double.",
    ell="Pre-teach 3 words only. Gesture: two hands showing the same amount for “double”; one hand cutting down the middle for “half”.",
    student="“Double ___ is ___.” “Half of ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Model first: build 5 on a ten frame, then 5 more. Deal 10 counters into 2 boxes. Keep both on the board.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 5 and 5.", steps=["Show 5 fingers. Show 5 more.", "Count all: 10."],
        tools=[{"k": "tenframe", "count": 5, "count2": 5, "frames": 2}],
        point="Adding a number to itself is the start of doubling.", say="“5 and 5 more. How many?”",
        ell="Frame: “5 and 5 is ___.”", tier2="Two hands, 5 fingers each. Count all.",
        watch="Writing 55. Response: “5 fingers and 5 fingers. Count them.”",
        stuck="Gate: if this is not secure, build 4 and 4 on a ten frame before the lesson."),
    _gd(intro="In this problem we find 4 × 2. It is 4 groups of 2.", steps=["Read 4 × 2 as 4 groups of 2.", "Count in 2s: 2, 4, 6, 8.", "Write 8."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "multchart", "col": 2, "hit": [4, 2]}],
        point="× 2 facts: double and half build on them.", say="“4 groups of 2. Count in 2s.”",
        ell="Read “×” as “groups of”. Frame: “4 groups of 2 is ___.”", tier2="Count in 2s on fingers: 2, 4, 6, 8.",
        watch="Writing 6 (4 + 2). Response: “Times means groups. 4 groups of 2.”"),
    _gd(intro="In this problem we look at 2 parts. Are they equal?", steps=["Count the top part: 4.", "Count the bottom part: 2.", "4 and 2 are not the same. Circle No."],
        tools=[{"k": "counters", "n": 6, "rows": 4}],
        point="Equal parts have the same number in each part.", say="“Count each part. Are they the same?”",
        ell="Pre-teach “equal” with two hands level. Frame: “The parts are / are not equal.”", tier2="Line the counters up one to one: 2 have no partner.",
        watch="Saying yes because there are 2 parts. Response: “2 parts, yes. But are they the same?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we double 3.",
        steps=["Show 3 red counters.", "Add 3 yellow: the same amount again.", "Count all: 6.", "Write 3 + 3 = 6 and 3 × 2 = 6. Say “Double 3 is 6.”"],
        tools=[{"k": "tenframe", "count": 3}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}],
        point="Double is the same amount again, so 3 + 3 and 2 groups of 3 (3 × 2) show the same thing.", say="“3 and the same again. Is that adding 2?”",
        student="“Double 3 is 6. It is 3 × 2.”",
        ell="Point to red, then yellow: “3 … and 3 again.” Students echo the stem twice.",
        tier2="Students copy it on their own ten frame with real counters.",
        watch="Double 3 = 5 (adding 2). Response: “Show 3. Now 3 more, not 2.”"),
    _gd(intro="In this problem we find half of 10.",
        steps=["Show 10 counters.", "Deal them into 2 boxes: one for you, one for you.", "Count one box: 5.", "Write 10 ÷ 2 = 5. Say “Half of 10 is 5.”"],
        tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "tenframe", "count": 10}],
        point="Half means 2 equal parts. Dealing one at a time keeps the parts equal.", say="“Are the 2 parts equal? How many in one part?”",
        student="“Half of 10 is 5. It is 10 ÷ 2.”",
        ell="Gesture “half”: a hand cutting down the middle. Frame: “Half of 10 is ___.”",
        tier2="Give 10 real counters and 2 paper plates to deal onto.",
        watch="Half of 10 = 8 (taking 2). Response: “Share into 2 equal boxes. How many in each?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the picture that shows doubling.",
        steps=["Look at A: 4 red, then 2 yellow.", "Look at B: 4 red, then 4 yellow.", "The same amount again is B. Circle B."],
        tools=[{"k": "tenframe", "count": 4, "count2": 4, "frames": 2}],
        point="Double adds the same amount again, not 2.", say="“Is the yellow the same as the red?”",
        student="“B shows doubling. 4 and 4 more.”",
        ell="Partners point and say: “4 red. 4 yellow. The same.”", tier2="Cover the red, count the yellow, then compare.",
        watch="Circling A. Response: “Count the yellow. Is it 4, the same as the red?”"),
    _gd(intro="In this problem we double 5.",
        steps=["Show 5 red.", "Add 5 yellow.", "Count all: 10.", "Write 5 + 5 = 10 and 5 × 2 = 10."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        point="Double 5 fills the ten frame: 5 and 5 more is 10.", say="“Double 5 is 5 + 5. What is that as × 2?”",
        student="“Double 5 is 10. It is 5 × 2.”",
        ell="Partners say the stem together, then one alone.", tier2="Show 5 fingers on each hand.",
        watch="Writing 5 × 2 = 7. Response: “2 groups of 5. Count them: 10.”"),
    _gd(intro="In this problem we find the picture that shows halving.",
        steps=["Count the 2 parts in A: 4 and 4.", "Count the 2 parts in B: 5 and 3.", "Equal parts is A. Circle A."],
        tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
        point="Half means 2 EQUAL parts. 5 and 3 is 2 parts, but not halves.", say="“Count each part. Are they equal?”",
        student="“A shows halving. 4 and 4 are equal.”",
        ell="Frame: “The parts are equal / not equal.”", tier2="Match the counters one to one across the 2 parts.",
        watch="Circling B. Response: “5 and 3. Is that the same in each?”"),
    _gd(intro="In this problem we use double 2 to find double 20.",
        steps=["2 + 2 = 4.", "20 is 2 tens.", "2 tens + 2 tens = 4 tens.", "4 tens is 40."],
        tools=[{"k": "bundles", "tens": 2, "ones": 0}, {"k": "bundles", "tens": 4, "ones": 0}],
        point="Doubling tens works like doubling ones: double 2 tens is 4 tens.", say="“2 tens. Double it. How many tens?”",
        student="“Double 2 is 4, so double 20 is 40.”",
        ell="Point to each rod: “1 ten, 2 tens.” Frame: “Double ___ tens is ___ tens.”", tier2="Use real tens rods or bundles of 10 straws.",
        watch="20 + 20 = 22. Response: “20 is 2 tens. Double the tens.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw the double of 4 cubes.",
        steps=["Count the cubes: 4.", "Draw 4 cubes in the empty box.", "Count all: 8.", "Write 4 + 4 = 8. Say “Double 4 is 8.”"],
        tools=[{"k": "tenframe", "count": 4, "count2": 4, "frames": 2}],
        point="Double is the same amount again: 4 cubes and 4 more cubes, so 4 + 4.", tell="“Draw the same number of cubes, not 2 more.”",
        ell="Frame: “Double 4 is ___.”", tier2="Build it with real cubes first.",
        watch="Drawing 2 cubes. Response: “Count the top box: 4. Draw 4.”"),
    _gd(intro="In this problem we double 6.",
        steps=["Count the red: 6.", "Count the yellow: 6 more.", "Count all: 12.", "Write 6 + 6 = 12."],
        tools=[{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}],
        point="Double 6 is 6 and the same 6 again, so 6 + 6 = 12: the yellow matches the red.", tell="“The second number is the same as the first.”",
        ell="Read the sentence aloud before writing.", tier2="Count the yellow counters with a finger.",
        watch="Writing 6 + 2. Response: “The same amount again. How many yellow?”"),
    _gd(intro="In this problem we draw half of 8.",
        steps=["Deal 8 counters into the 2 boxes: one, one.", "Check each box has the same.", "Count one box: 4.", "Write 8 ÷ 2 = 4. Say “Half of 8 is 4.”"],
        tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
        point="Half is 2 equal parts. Dealing 1 to each box keeps the parts equal: 4 and 4.", tell="“Draw one in each box, then one in each box again.”",
        ell="Say “one for you, one for you” while drawing.", tier2="Deal real counters first, then draw.",
        watch="5 and 3 in the boxes. Response: “Are the boxes equal? Move one.”"),
    _gd(intro="In this problem we check Majid's answer: half of 12.",
        steps=["Deal 12 into 2 equal parts.", "Count one part: 6.", "Majid says 10. 10 is 12 take away 2.", "Circle No. Write 12 ÷ 2 = 6."],
        tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "tenframe", "count": 12}],
        point="★★ Half is not taking away 2.", tell="“Half means 2 equal parts. Is 10 and 10 equal to 12?”",
        ell="Pre-teach “correct”. Frame: “Majid is not correct. Half of 12 is ___.”", tier2="Give 12 counters to deal.",
        watch="Agreeing with Majid. Response: “Double 10 is 20, not 12. Try again.”"),
    _gd(intro="In this problem we find half of 16.",
        steps=["Look at the 2 boxes.", "Count one box: 8.", "Write 16 ÷ 2 = 8. Say “Half of 16 is 8.”"],
        tools=[{"k": "equalgroups", "groups": 2, "each": 8, "total": 16}],
        point="★★ Half of 16 is 2 equal parts of 8; ÷ 2 means share into 2 equal parts, so it is the same thing.", tell="“Count only one box for the answer.”",
        ell="Read “÷ 2” as “shared into 2 equal parts”.", tier2="Cover one box with a hand.",
        watch="Writing 16. Response: “That is both boxes. How many in one box?”"),
    _gd(intro="In this problem we use double 3 to find double 30.",
        steps=["3 + 3 = 6.", "30 is 3 tens.", "3 tens + 3 tens = 6 tens: 60."],
        tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "bundles", "tens": 6, "ones": 0}],
        point="★★ Double tens like ones: 3 tens doubled is 6 tens.", tell="“Count the rods in tens.”",
        ell="Frame: “Double 3 tens is ___ tens.”", tier2="Use bundles of 10 straws.",
        watch="30 + 30 = 33. Response: “Double the tens: 3 tens and 3 tens.”"),
    _gd(intro="In this problem we find Khadija's number. Half of it is 6.",
        steps=["Half of Khadija's number is 6.", "So the 2 equal parts are 6 and 6.", "6 + 6 = 12.", "Amir halved 6. Circle No."],
        tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}],
        point="★★★ Doubling undoes halving: double 6 is 12.", tell="“6 is one half. Find the whole number.”",
        ell="Frame: “Half of 12 is 6, so Khadija's number is 12.”", tier2="Put 6 counters in each of 2 boxes. Count all.",
        watch="Agreeing 3. Response: “Half of 3 is not 6. Check: what is half of 12?”",
        reveals="Uses the inverse. Skip if overloaded."),
    _gd(intro="In this problem we find the missing numbers.",
        steps=["Double what is 14? Half of 14 is 7.", "Check: 7 + 7 = 14.", "Half of what is 5? Double 5 is 10.", "Check: half of 10 is 5."],
        tools=[{"k": "tenframe", "count": 14}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        point="★★★ Use halving to find a double, and doubling to find a half.", tell="“Check your answer: does it work?”",
        ell="Frame: “Double ___ is 14.”", tier2="Use counters: build 14, deal into 2 boxes.",
        watch="Double ___ = 14 answered 28. Response: “Double 28 is more than 14. Halve 14.”",
        reveals="Double and half undo each other. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we double 9.", steps=["Count the red: 9.", "9 yellow: the same again.", "9 + 9 = 18."],
        tools=[{"k": "tenframe", "count": 9, "count2": 9, "frames": 2}],
        point="Double 9 is 9 and the same 9 again: 9 + 9 = 18.", ell="Read the prompt aloud.", tier2="Allow counters on a ten frame.",
        watch="Writing 11 (9 + 2). Response: “The same amount again: 9 more.”",
        reveals="Doubling is the same amount again, not adding 2."),
    _gd(intro="In this problem we find half of 14.", steps=["Draw 14 counters into 2 boxes, one at a time.", "Check the boxes are equal.", "Count one box: 7."],
        tools=[{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}],
        point="Half of 14 is 2 equal parts of 7.", ell="Frame: “Half of 14 is ___.”", tier2="Allow 14 real counters.",
        watch="Writing 12 (taking 2). Response: “Share into 2 equal boxes.”",
        reveals="Halving makes 2 equal parts."),
]): p["guide"] = g


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, EQG, CNT, COINS, CLOCK  # noqa: E402


def _dbl(n, say=None):
    return S([f"Make {n} with cubes.", f"Make {n} more, the same.", f"Push them together and count: {2 * n}."], [f"Draw {n} dots. Draw {n} more below.", f"Count all: {2 * n}."],
             say or f"“Double {n} is {n} and {n} more: {2 * n}.”", [TF(n, n) if n <= 10 else EQG(2, n, total=2 * n), EQG(2, n, total=2 * n)])


def _half(n, say=None):
    return S([f"Count out {n} counters.", "Share them onto 2 plates: 1 for you, 1 for you.", f"Count 1 plate: {n // 2}."], ["Draw 2 circles.", f"Draw dots in each, 1 at a time, until {n}."],
             say or f"“Half of {n} is {n // 2}. 2 equal groups.”", [EQG(2, n // 2, total=n), CNT(n)])


add_support(L, {
    "prereq": [
        _dbl(5, "“5 and 5 make 10.”"),
        S(["Make 4 pairs of cubes.", "Count in 2s: 2, 4, 6, 8."], ["Draw 4 rings with 2 dots each.", "Count in 2s: 8."], "“4 groups of 2 is 8.”", [EQG(4, 2, total=8)]),
        S(["Put 4 counters on one plate and 2 on the other.", "Line them up in 2 rows.", "One row is longer: not equal."], ["Draw the 2 rows of dots.", "Match them 1 to 1. 2 are left over."],
          "“Equal means the same number.”", [CNT(6, rows=4)]),
    ],
    "ido": [
        _dbl(3, "“3 + 3 = 6. 3 × 2 = 6. Double 3 is 6.”"),
        _half(10, "“10 ÷ 2 = 5. Half of 10 is 5.”"),
    ],
    "wedo": [
        S(["Make 4 cubes. Add 4 more (B).", "Make 4 cubes. Add 2 more (A).", "Double means the same again: B."], ["Draw both pictures.", "Which one has 2 groups the same?"],
          "“Double means the same number again.”", [TF(4, 4), TF(4, 2)]),
        _dbl(5, "“5 + 5 = 10. 5 × 2 = 10. Double 5 is 10.”"),
        S(["Make 8 counters. Split into 4 and 4 (A).", "Split 8 into 5 and 3 (B).", "Halving needs 2 equal parts: A."], ["Draw both splits.", "Match the dots 1 to 1."],
          "“Half means 2 equal parts.”", [EQG(2, 4, total=8)]),
        S(["Make 2 cubes and 2 more: 4.", "Make 2 rods and 2 more rods: 4 rods, 40."], ["Draw 2 sticks and 2 sticks.", "4 sticks of 10: 40."], "“Double 2 is 4, so double 2 tens is 4 tens: 40.”",
          [BUN(20), BUN(40)]),
    ],
    "youdo": [
        _dbl(4),
        _dbl(6),
        _half(8),
        S(["Count out 12 counters.", "Share them onto 2 plates: 6 each.", "Taking away 2 gives 10, not half."], ["Draw 2 circles.", "Deal 12 dots: 6 in each."],
          "“Half means 2 equal groups. Half of 12 is 6.”", [EQG(2, 6, total=12), TF(10, 2)]),
        _half(16),
        S(["Double 3 cubes: 6.", "Double 3 rods: 6 rods, 60."], ["Draw 3 dots and 3 dots.", "Draw 3 sticks and 3 sticks: 60."], "“Double 3 is 6, so double 3 tens is 6 tens.”", [BUN(30), BUN(60)]),
        S(["Khadija's half is 6: put 6 counters on 1 plate.", "The other plate is the same: 6.", "Both plates: 12."], ["Draw 2 circles with 6 dots each.", "Count all: 12."],
          "“Half is 6. The whole is double 6: 12.”", [EQG(2, 6, total=12)]),
        S(["Double 7: make 7 and 7 more. 14.", "Half of 10: share 10 onto 2 plates. 5."], ["Draw 7 dots and 7 dots: 14.", "Draw 2 circles with 5 dots: 10."],
          "“Double and half are opposites.”", [TF(7, 7), EQG(2, 5, total=10)]),
    ],
    "exit": [
        _dbl(9, "“9 and 9 more: 18.”"),
        _half(14),
    ],
})

warm_guides(L, [
    W("In this box we add 9 and 5.", ["Show 9 on a ten frame.", "Move 1 from the 5 to fill it.", "10 and 4 is 14."], "Make 10 first: 5 is 1 and 4.",
      "Frame: “9 + 5 = ___.”", "Use two ten frames.", "Writing 13 or 15. Response: “Fill the frame. How many are left?”", [TF(9, 5)],
      S(["Put 9 and 5 counters on two ten frames.", "Move 1 to fill the first frame.", "10 and 4 is 14."], ["Draw a number line 0 to 20.", "Jump 1 to 10, then 4 more."],
        "“Make 10. 10 and 4 is 14.”", [TF(9, 5), NL(0, 20, [9, 10, "+1"], [10, 14, "+4"])])),
    W("In this box we count tens and ones.", ["Count the rods in 10s: 10, 20, 30, 40.", "Count on the cubes: 41, 42, 43.", "Write 43."], "4 tens and 3 ones is 43.",
      "Frame: “4 tens and 3 ones is ___.”", "Build it with rods and cubes.", "Writing 34 or 7. Response: “Count the rods in 10s.”", [BUN(43), PV(43)],
      S(["Build 4 rods and 3 cubes.", "Count in 10s, then on: 43."], ["Write 4 under T and 3 under O.", "Read it: 43."], "“4 tens and 3 ones is 43.”", [BUN(43), PV(43)])),
    W("In this box we count tens and ones.", ["Count the rod: 10.", "Count on the ones: 11, 12 ... 17.", "Write 17."], "A rod is 1 ten. Count the ten first, then count on the ones.",
      "Frame: “1 ten and 7 ones is 17.”", "Lay real rods and cubes on the picture.", "Counting every cube in the rod as 1. Response: “A rod is 1 ten. Say 10, then count on.”", [{"k": "bundles", "tens": 1, "ones": 7}],
      S(["Take 1 ten rod and 7 cubes.", "Say 10, then count on the cubes: 11 to 17."], ["Draw 1 stick and 7 dots.", "Count 10, then the dots."], "“1 ten and 7 ones is 17.”", [{"k": "bundles", "tens": 1, "ones": 7}])),   # off-grade audit 27 Nov: was a money box
    W("In this box we tell the time.", ["Find the minute hand: it points to 12.", "Find the hour hand: it points to 4.", "It is 4 o’clock."], "Minute hand on 12 means o’clock.",
      "Frame: “It is ___ o’clock.”", "Use a clock with hands.", "Writing 12 o’clock. Response: “Read the short hand, the hour hand.”", [CLOCK("4:00")],
      S(["Set a toy clock to 4 o’clock.", "Point to the short hand: 4. The long hand: 12."], ["Draw a clock face.", "Draw the short hand to 4 and the long hand to 12."], "“The hour hand points to 4.”",
        [CLOCK("4:00")])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "digits": 43, "cols": ["T", "O"]}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 17}],
        [{"k": "clock", "time": "4:00"}, {"k": "clock", "time": "4:00", "digital": True}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 5, "count2": 5, "frames": 2}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
        [{"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "tenframe", "count": 6}, {"k": "counters", "n": 6, "rows": 4}, {"k": "dotcards", "n": 6, "layout": "scatter"}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 3}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}],
        [{"k": "tenframe", "count": 10}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 4, "count2": 4, "frames": 2}, {"k": "partwhole", "whole": 8, "parts": [4, 4]}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "tenframe", "count": 10}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 20}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 4, "count2": 4, "frames": 2}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
        [{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        [{"k": "tenframe", "count": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
        [{"k": "tenframe", "count": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 8, "total": 16}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 30}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}],
        [{"k": "tenframe", "count": 14}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 9, "count2": 9, "frames": 2}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 9, "total": 18}],
        [{"k": "tenframe", "count": 14, "frames": 2}, {"k": "sharemat", "total": 14, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 7}),
        ({"k": "clock", "time": "4:00"}, {"k": "clock", "time": "4:00", "digital": True}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 5, "frames": 2, "count2": 5}, {"k": "counters", "n": 10, "rows": 5}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8}, {"k": "counters", "n": 8, "rows": 5}),
        ({"k": "counters", "n": 6, "rows": 4}, {"k": "dotcards", "n": 6, "layout": "scatter"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 3, "frames": 2, "count2": 3}, {"k": "dotcards", "n": 3, "layout": "frame"}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 10, "layout": "frame"}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 4, "frames": 2, "count2": 4}, {"k": "tenframe", "count": 4, "frames": 2, "count2": 2}),
        ({"k": "tenframe", "count": 5, "frames": 2, "count2": 5}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "counters", "n": 8, "rows": 5}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}),
        ({"k": "bundles", "tens": 2, "ones": 0}, {"k": "bundles", "tens": 4, "ones": 0}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 4, "frames": 2, "count2": 4}, {"k": "counters", "n": 8, "rows": 5}),
        ({"k": "tenframe", "count": 6, "frames": 2, "count2": 6}, {"k": "counters", "n": 12, "rows": 5}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}),
        ({"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "counters", "n": 16}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "bundles", "tens": 6, "ones": 0}),
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "counters", "n": 14, "rows": 5}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 9, "frames": 2, "count2": 9}, {"k": "counters", "n": 18, "rows": 5}),
        ({"k": "sharemat", "total": 14, "groups": 2, "mode": "share"}, {"k": "counters", "n": 14}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 5 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 9, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'bundles', 'tens': 1, 'ones': 7}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["3 o'clock", "4 o'clock", "5 o'clock"], answer="4 o'clock", correct_when="Points to or taps 4 o'clock: 4 o’clock", tool={'k': 'clock', 'time': '4:00'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 + 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 × 2 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No (4 and 2)', tool={'k': 'tenframe', 'count': 6}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='3 + 3 = ___, 3 × 2 = ___', correct_when='Says 3 + 3 = 6, 3 × 2 = 6, double 3 = 6 (or holds up the cards): 3 + 3 = 6, 3 × 2 = 6, double 3 = 6', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 10 ÷ 2 = 5 (half of 10 = 5)', tool={'k': 'tenframe', 'count': 10}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the one that is right.', at=2, correct_when='Points to B (4 and 4 more = 8). A only adds 2.', tool={'k': 'tenframe', 'count': 4, 'count2': 4, 'frames': 2}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='5 + 5 = ___, 5 × 2 = ___', correct_when='Says 5 + 5 = 10, 5 × 2 = 10, double 5 = 10 (or holds up the cards): 5 + 5 = 10, 5 × 2 = 10, double 5 = 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to A or B.', correct_when='Points to A (4 and 4: 2 equal parts). B is 5 and 3, not equal.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 2 = ___ 20 + 20 = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '2 + 2 = 4 20 + 20 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 2 + 2 = 4, so 20 + 20 = 40 (double 20 = 40) (or holds up the cards): 2 + 2 = 4, so 20 + 20 = 40 (double ...', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: Draw 4 more cubes (8 in all). 4 + 4 = 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: 6 + 6 = 12', tool={'k': 'tenframe', 'count': 6, 'count2': 6, 'frames': 2}),
        dict(mode='build', prompt='Put counters to show half of 8.', correct_when='Builds it: 4 in each box. 8 ÷ 2 = 4', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Majid took away 2. Half of 12 = 6', tool={'k': 'tenframe', 'count': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '3 + 3 = ___ 30 + 30 = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '3 + 3 = 6 30 + 30 = ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 6 and 60 (or holds up the cards): 6 · 60', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amir correct?', choices=['yes', 'no'], answer='no', correct_when="Shows no: No. Amir halved 6. Double 6 = 12, so Khadija's number is 12", tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': '?', 'answer': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Double ___ = 14.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'Half of ___ = 5.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 7 and 10 (or holds up the cards): 7 · 10', tool={'k': 'tenframe', 'count': 14}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '9 + 9 = ___ Double 9 = ...', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': '9 + 9 = 18 Double 9 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 9, 9, 18, 9 and 18 (or holds up the cards): 9 + 9 = 18, double 9 = 18', tool={'k': 'tenframe', 'count': 9, 'count2': 9, 'frames': 2}),
        dict(mode='build', prompt='Put counters to show half of 14.', correct_when='Builds it: 7 in each box. Half of 14 = 7', tool={'k': 'tenframe', 'count': 14, 'frames': 2}),
    ],
})
