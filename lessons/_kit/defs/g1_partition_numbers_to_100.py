"""G1 · Break apart numbers to 100 (support block, W12).
Sources: WRM Y2 Autumn Block 1 Step 5 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures redrawn for SPED/ELL: base 10 beside a big part-whole model. Standard way to break apart only
(tens and ones); breaking apart in different ways (63 = 50 + 13) is a later step."""
import svg
from lessons import _gd, yes_no
from defs._k_w09 import trk
from defs._cc_b1 import fr, frs, choices, vis, big, w4


def choices(items):
    """choice chips; the inline margin keeps them apart on the slides too (the player has no .ch style)."""
    return '<p class="choices">' + "".join(f'<span class="ch" style="margin:0 .45em">{n}</span>' for n in items) + '</p>'

STEM = "There are {B} tens and {B} ones."


def PW(whole, parts, r=40):
    """part-whole model; data-write only when there is an empty circle to write in."""
    s = svg.part_whole(whole, parts, r=r, gap=34)
    return s if (whole is None or None in parts) else s.replace(' data-write="1"', '', 1)


def BPW(t, o, whole, parts, r=52):
    """base 10 for the number, beside its part-whole model."""
    s = svg.stack(svg.base10(t, o, s=17), PW(whole, parts, r=r), gap=14)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if (whole is None or None in parts) else s


def _letter(ch):
    return svg._svg(40, 34, f'<text x="20" y="28" {svg._F} font-size="26" font-weight="700" text-anchor="middle">{ch}</text>')


def models(items, r=36):
    """small part-whole models labeled A, B, C ... in a row, to circle."""
    return svg.side_by_side(*[svg.stack(_letter("ABCD"[i]), PW(w, p, r=r), gap=2) for i, (w, p) in enumerate(items)], gap=22)


def T_PW(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": parts}


def T_B(n):
    return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def T_PV(n):
    return {"k": "pvchart", "cols": ["T", "O"], "digits": n}


W4, WARM = w4([
    dict(q=big("7 + 3 = {B}"), a="10", slide="7 + 3 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count on.{vis(trk([88, 89, None], cell=70, h=60, fs=28))}', a="90", slide="Count on: 88, 89, ___",   # 27 Nov: was 108, 109 (count to 120 is this grade)
        
         strand="Counting", when="last month"),
    dict(q=f'Circle the <b>longer</b> line.{vis(svg.two_lines(long_first=False))}', a="the bottom line",
         slide="Which line is longer: the top line or the bottom line?", strand="Length", when="last term"),
    dict(q=big("50 − 20 = {B}"), a="30", slide="50 − 20 = ___", strand="Subtract", when="last week", calc=True),
])

L = dict(
    id="G1_Partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["partwhole", "bundles", "pvchart", "rod", "cube"],
    grade="Grade 1",
    title="Break apart numbers to 100",
    ican="I can break apart a number into tens and ones.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 5",
    warm_domains=["Add", "Counting", "Length", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Write the number.{vis(svg.base10(3, 5, s=10))}{big("{B}")}', a="35", slide="3 tens and 5 ones. What number is shown?"),
        dict(q=f'Write the tens in 67.{big("67 has {B} tens")}', a="6", slide="How many tens are in 67?"),
        dict(q=f'Find the missing part.{vis(PW(17, [None, 5], r=30))}', a="12", slide="The whole is 17. One part is 5. What is the other part?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("tens", "groups of 10: a rod"), ("ones", "single cubes")],
        svg=svg.side_by_side(svg.base10(6, 3, s=13), PW(63, [60, 3], r=36), gap=40),
        rule="Break apart a number into tens and ones. 63 = 60 + 3.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="Break apart 25.", svg=BPW(2, 5, 25, [None, None]), a="20 and 5 (25 = 20 + 5)",
             notes="DO: Point to the rods: “2 tens is 20.” Point to the cubes: “5 ones is 5.” Write 20 and 5 in the parts. SAY: “The tens are one part. The ones are the other part.”"),
        dict(prompt="Break apart 63. Write the parts as numbers.", svg=PW(63, ["6 tens", "3 ones"]), work=frs("6 tens = {B}", "3 ones = {B}"), a="60 · 3 (63 = 60 + 3)",
             notes="SAY: “6 tens. What is that worth? Sixty.” “3 ones is 3.” Swap the words for numbers: 60 and 3. ASK: “Does 60 + 3 make 63?”"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=svg.side_by_side(svg.base10(4, 8, s=17), PW(48, [None, None], r=48), gap=24).replace("<svg ", '<svg data-write="1" ', 1), a="40 · 8",
             notes="ASK: “How many tens? How many ones?” Partners say the stem. Write 40, not 4: 4 tens is worth 40."),
        dict(prompt="Complete the sentence.", work=fr("79 has {B} tens and {B} ones."), a="7 tens and 9 ones (79 = 70 + 9)",
             notes="ASK: “Which digit is the tens? What is it worth?” Show it on a place value chart: T 7, O 9."),
        dict(prompt="Faisal breaks apart 32 into 3 and 2. Is Faisal right? Circle.", svg=PW(32, [3, 2]), work=yes_no() + fr("32 = {B} + 2"), a="No. 32 = 30 + 2",
             notes="SAY: “3 and 2 make 5, not 32.” Build 32: 3 rods are worth 30. The tens part is 30."),
        dict(prompt="Circle the one that makes 87.", work=choices(["8 + 7", "80 + 7", "70 + 8"]), a="80 + 7",
             notes="ASK: “87: how many tens? What are they worth?” (80.) 8 + 7 is only 15."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=BPW(3, 4, 34, [None, None]), a="30 · 4"),
        dict(stars=1, calc=False, prompt="Count the base 10.", svg=svg.base10(5, 2), work=frs(STEM, "The number is {B}."), a="5 tens and 2 ones · 52"),
        dict(stars=1, prompt="Find the missing part.", svg=PW(86, [80, None]), work=fr("86 = 80 + {B}"), a="6"),
        dict(stars=2, calc=False, prompt="Complete the sentences.", work=frs("93 has {B} tens and {B} ones.", "{B} has 8 tens and 5 ones."), a="9 tens and 3 ones · 85"),
        dict(stars=2, prompt="Find the whole.", svg=PW(None, [50, 9]), work=fr("50 + 9 = {B}"), a="59"),
        dict(stars=2, prompt="Dana says the whole is 39. Is Dana right? Circle.", svg=PW("39", [90, 3]), work=yes_no() + fr("The whole is {B}."), a="No. 90 + 3 = 93"),
        dict(stars=3, wide=True, prompt="Circle the models that show 45.",
             svg=models([(45, ["4 tens", "5 ones"]), (45, [40, 5]), (45, [50, 4]), (45, ["5 ones", "4 tens"])], r=44),
             work=choices(["A", "B", "C", "D"]), a="A, B and D"),
        dict(stars=3, prompt="Use 2 cards. Make a number. Break it apart.", svg=svg.digit_cards([1, 5, 9], w=58, h=66),
             work=fr("{B} = {B} + {B}"), a="15 = 10 + 5, 19 = 10 + 9, 51 = 50 + 1, 59 = 50 + 9, 91 = 90 + 1 or 95 = 90 + 5"),
    ],
    exit=[
        dict(wide=True, calc=False, prompt="Break apart 74.", work=frs("74 has {B} tens and {B} ones.", "74 = {B} + {B}"), a="7 tens and 4 ones · 70 + 4"),
        dict(wide=True, calc=False, prompt="Find the number.", work=fr("{B} has 5 tens and 8 ones."), a="58"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 5 · Break apart numbers to 100"
L["guide_url"] = "https://drive.google.com/file/d/1nun28JREJMfA-5YMxVS1YSUUstcJ9bhm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 2-digit number splits into its tens and its ones: “There are ___ tens and ___ ones. The number is ___.” 63 = 60 + 3.</p>
<div class="dnm"><b>Do not miss:</b> write the tens part as its value (60), not the digit (6). The order of the parts does not change the whole.</div>
<h4>Key model</h4><p>Base 10, then the part-whole model, then the place value chart (T | O).</p>
<h4>Avoid</h4><p>Breaking apart in different ways (63 = 50 + 13): a later step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, counting, length, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a number from base 10: 35.</li><li>Tens in a number: 67 has 6 tens.</li><li>A missing part: 17 = 12 + 5.</li></ul>
<div class="dnm"><b>Gate:</b> if reading tens and ones from base 10 is not secure, run the instructional assistant pre-teach first (build 23 and 28, numbers to 50).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split a number into parts</li><li><b>tens</b> = groups of 10: a rod</li><li><b>ones</b> = single cubes</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens? How many ones?”</li><li>“6 tens: what is that worth? Say sixty.”</li><li>“The whole goes on top. The parts go below.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the number from base 10.</li><li>Put the whole in the top circle.</li><li>Tens in one part, ones in the other.</li><li>Say the stem.</li><li>Swap words (6 tens) for numbers (60).</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 6 for 6 tens:</b> “6 and 3 make 9, not 63. 6 tens is worth 60.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the tens and says the value; B points to the ones. Swap.</p>
<h4>Watch for</h4><ul><li><b>Swaps tens and ones (57 as 7 tens 5 ones):</b> “Which place is the tens? Point on the chart.”</li><li><b>Faisal's 3 and 2:</b> rebuild 32 with base 10.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a part-whole mat on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read, break apart into tens and ones, say the stem. Leave the digit cards until base 10 and the model are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>74 has 7 tens and 4 ones; 74 = 70 + 4. Shows: breaks apart into tens and ones.</li><li>5 tens and 8 ones is 58. Shows: puts the parts back together.</li></ul>
<h4>Show call</h4><p>Show a model with whole 39 and parts 90 and 3. “What mistake is here?” (90 + 3 = 93.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ tens and ___ ones. The number is ___.” “___ tens is worth ___.”</p><h4>Support</h4><p>Base 10 rods and cubes, a part-whole mat, a T | O place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 86, "to": 90, "hide": [90], "marker": 88}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud; point to the key word (longer, count on).",
    tier2="Read every box aloud. Allow cubes, a hundred square and base 10.",
    watch="Box 2: writing 810 after 89. Response: “After 89 comes 90.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a number from base 10.",
        steps=["Count the rods in tens: 10, 20, 30.", "Count on the cubes: 31 ... 35.", "Write 35."],
        tools=[T_B(35), T_PV(35)],
        point="Count the tens, then the ones.", say="“How many tens? How many ones?”",
        ell="Point: “rod, ten” and “cube, one”.", tier2="Build 35 with real rods and cubes.",
        watch="Writing 8 (counting every piece as 1). Response: “Each rod is 10. Count in tens.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (numbers to 50) first."),
    _gd(intro="In this problem we find the tens in 67.",
        steps=["Say 67.", "The first digit is the tens: 6.", "Write 6 tens."],
        tools=[T_PV(67), T_B(67)],
        point="The tens digit tells how many tens.", say="“How many tens are in 67?”",
        ell="Frame: “67 has ___ tens.”", tier2="Build 67; count the rods.",
        watch="Writing 7. Response: “The ones are on the right. Which digit is the tens?”"),
    _gd(intro="In this problem we find a missing part.",
        steps=["The whole is 17.", "One part is 5.", "17 − 5 = 12."],
        tools=[T_PW(17, ["?", 5]), {"k": "tenframe", "count": 17}],
        point="whole − part = part.", say="“17 is the whole. 5 is a part. What is the other part?”",
        ell="Point and say: “whole”, “part”.", tier2="Build 17 counters; take 5 away.",
        watch="Writing 22. Response: “The parts are smaller than the whole.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: break apart, tens, ones.",
    steps=["Point to the rods: “6 tens is 60.”", "Point to the cubes: “3 ones is 3.”", "Say: “63 = 60 + 3.”"],
    tools=[T_B(63), T_PW(63, [60, 3])],
    point="The tens are one part and the ones are the other part, because the rods and the cubes together make the whole number.",
    ell="Pre-teach 3 words: break apart, tens, ones. Hold up a rod (“ten”) and a cube (“one”).",
    student="“There are ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
    tier2="Build on a part-whole mat: move the rods into one part, the cubes into the other.",
    watch="Saying “6” for 6 tens. Response: “6 tens: count them, 10, 20 ... 60.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we break apart 25 into tens and ones.",
        steps=["Count the rods: 2 tens is 20.", "Count the cubes: 5 ones.", "Write 20 and 5 in the parts.", "Say: “25 = 20 + 5.”"],
        tools=[T_B(25), T_PW(25, ["?", "?"])],
        point="The parts are the tens and the ones.", say="“2 tens is worth 20. 5 ones is worth 5.”",
        student="“There are 2 tens and 5 ones. The number is 25.”", ell="Point and say “tens”, “ones” for each piece.",
        tier2="Move the rods into one circle and the cubes into the other on a mat.",
        watch="Writing 2 and 5 in the parts. Response: “2 and 5 make 7. Count the rods in tens.”"),
    _gd(intro="In this problem we swap words for numbers: 6 tens is 60.",
        steps=["Read the parts: 6 tens, 3 ones.", "6 tens is worth 60.", "3 ones is worth 3.", "Say: “63 = 60 + 3.”"],
        tools=[T_PV(63), T_PW(63, [60, 3])],
        point="Write the value of the tens, not the digit.", say="“6 tens. Count in tens: 10, 20 ... 60.”",
        student="“6 tens is worth 60.”", ell="Frame: “___ tens is worth ___.”",
        tier2="Count 6 rods in tens aloud.",
        watch="Writing 63 = 6 + 3. Response: “Does 6 + 3 make 63? 6 tens is 60.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we break apart 48.",
        steps=["Count 4 rods: 40.", "Count 8 cubes: 8.", "Write 40 and 8.", "Say: “48 = 40 + 8.”"],
        tools=[T_B(48), T_PW(48, ["?", "?"])],
        point="Base 10 shows the 2 parts.", say="“How many tens? What are they worth?”",
        student="“There are 4 tens and 8 ones.”", ell="Partners: A says the tens, B says the ones.",
        tier2="Build 48 and split it on a mat.", watch="Writing 4 and 8. Response: “4 tens is worth 40.”"),
    _gd(intro="In this problem we break apart 79 with no picture.",
        steps=["The tens digit is 7: 7 tens.", "The ones digit is 9: 9 ones.", "Say: “79 = 70 + 9.”"],
        tools=[T_PV(79), T_PW(79, [70, 9])],
        point="The digits tell the tens and ones; the tens are worth 70.", say="“Which digit is the tens?”",
        student="“79 has 7 tens and 9 ones.”", ell="Point to each digit on a T | O chart.",
        tier2="Build 79 with base 10 first.", watch="9 tens and 7 ones. Response: “Tens are on the left.”"),
    _gd(intro="In this problem we check Faisal's parts.",
        steps=["Add Faisal's parts: 3 + 2 = 5.", "5 is not 32: Faisal is wrong.", "3 tens is worth 30.", "Write 32 = 30 + 2."],
        tools=[T_B(32), T_PW(32, [30, 2])],
        point="The parts must add back to the whole.", say="“Do 3 and 2 make 32?”",
        student="“Faisal is wrong. 3 tens is 30.”", ell="Frame: “Faisal is wrong because ___.”",
        tier2="Build 32. Point to the rods: 10, 20, 30.", watch="Agreeing with Faisal. Response: “Add the parts. Do they make 32?”"),
    _gd(intro="In this problem we find the parts of 87.",
        steps=["87 has 8 tens: 80.", "87 has 7 ones: 7.", "Circle 80 + 7."],
        tools=[T_PV(87), T_PW(87, [80, 7])],
        point="80 + 7 is the tens and the ones of 87.", say="“Is 8 + 7 the same as 87?”",
        student="“87 = 80 + 7.”", ell="Read each choice aloud.", tier2="Forced choice: 80 + 7 or 8 + 7 only.",
        watch="Circling 70 + 8. Response: “Which digit is the tens in 87?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we break apart 34.",
        steps=["Count the rods: 3 tens is 30.", "Count the cubes: 4.", "Write 30 and 4."],
        tools=[T_B(34), T_PW(34, ["?", "?"])],
        point="★ Tens in one part, ones in the other.", tell="“Write what the tens are worth, not just the digit.”",
        ell="Frame: “There are 3 tens and 4 ones.”", tier2="Build 34; move rods and cubes apart.",
        watch="Writing 3 and 4. Response: “3 rods: count in tens.”"),
    _gd(intro="In this problem we count base 10 and write the number.",
        steps=["Count the rods: 5 tens.", "Count the cubes: 2 ones.", "Write 52."],
        tools=[T_B(52), T_PV(52)],
        point="★ Tens and ones make the number.", tell="“Count the tens first, then the ones.”",
        ell="Use the stem: “There are ___ tens and ___ ones.”", tier2="Count rods in tens with a finger.",
        watch="Writing 25. Response: “Tens first: 5 tens is fifty.”"),
    _gd(intro="In this problem we find the ones in 86.",
        steps=["The whole is 86.", "One part is 80: the tens.", "The other part is the ones: 6."],
        tools=[T_PW(86, [80, "?"]), T_PV(86)],
        point="★ The missing part is the ones.", tell="“80 is the tens. What are the ones?”",
        ell="Frame: “86 = 80 + ___.”", tier2="Build 86; cover the rods.",
        watch="Writing 8. Response: “8 is the tens digit. Look at the ones.”"),
    _gd(intro="In this problem we break apart 93 and build 85 from its parts.",
        steps=["93: 9 tens and 3 ones.", "8 tens and 5 ones: 80 + 5.", "Write 85."],
        tools=[T_PV(93), T_B(85)],
        point="★★ Break apart, then put back together.", tell="“The second line goes backward: build the number.”",
        ell="Read both lines aloud first.", tier2="Build each number with base 10.",
        watch="Writing 58. Response: “8 tens comes first: eighty-five.”"),
    _gd(intro="In this problem we find the whole from 50 and 9.",
        steps=["The parts are 50 and 9.", "50 is 5 tens, 9 is 9 ones.", "The whole is 59."],
        tools=[T_PW("?", [50, 9]), T_B(59)],
        point="★★ Put the tens and ones together.", tell="“The whole is a 2-digit number.”",
        ell="Frame: “50 and 9 make ___.”", tier2="Build 5 rods and 9 cubes; count.",
        watch="Writing 509. Response: “5 tens and 9 ones: fifty-nine, 59.”"),
    _gd(intro="In this problem we check Dana's whole.",
        steps=["90 is 9 tens. 3 is 3 ones.", "9 tens and 3 ones is 93.", "Dana is wrong: write 93."],
        tools=[T_PW("?", [90, 3]), T_B(93)],
        point="★★ The tens part decides the tens digit.", tell="“Look out: which part is the tens?”",
        ell="Frame: “Dana is wrong. The whole is ___.”", tier2="Build 9 rods and 3 cubes.",
        watch="Agreeing with 39. Response: “Is 90 the tens or the ones?”", reveals="Knows the value of each part."),
    _gd(intro="In this problem we find every model that shows 45.",
        steps=["45 is 4 tens and 5 ones: 40 and 5.", "Check each model.", "The order of the parts does not matter.", "Circle A, B and D."],
        tools=[T_PW(45, [40, 5]), T_B(45)],
        point="★★★ Words or numbers, either order: the parts still make 45.",
        tell="“Look out: the parts can swap places.”",
        ell="Read each model aloud.", tier2="Check one model at a time with base 10.",
        watch="Leaving out D (parts swapped). Response: “Does 4 tens and 5 ones still make 45?”", stuck="Reteach the prerequisite: the parts can swap places. Put 4 rods in one circle and 5 cubes in the other, then swap them: still 45. Skip if overloaded."),
    _gd(intro="In this problem we make a number with 2 cards and break it apart.",
        steps=["Pick 2 cards: a tens digit and a ones digit.", "Say the number.", "Write it as tens + ones."],
        tools=[T_PV(59), T_PW(59, [50, 9])],
        point="★★★ The place of a digit gives its value.", tell="“The first card is the tens.”",
        ell="Frame: “___ = ___ + ___.”", tier2="Build the number with base 10.",
        watch="59 = 5 + 9. Response: “5 tens is worth 50.”", reveals="Breaks apart any 2-digit number. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we break apart 74.",
        steps=["7 tens and 4 ones.", "7 tens is 70.", "Write 74 = 70 + 4."],
        tools=[T_B(74), T_PW(74, [70, 4])],
        point="Breaks apart into tens and ones.", ell="Read aloud.", tier2="Allow base 10.",
        watch="74 = 7 + 4. Note it; do not correct during the exit ticket.", reveals="70 + 4: knows the value of the tens."),
    _gd(intro="In this problem we find the number with 5 tens and 8 ones.",
        steps=["5 tens is 50.", "8 ones is 8.", "Write 58."],
        tools=[T_B(58), T_PV(58)],
        point="Puts the parts back together.", ell="Read aloud.", tier2="Allow base 10.",
        watch="Writing 85 or 13. Note it for tomorrow.", reveals="58: recombines tens and ones."),
]): p["guide"] = g

L["student_intro"] = "In this lesson we will break apart a number into tens and ones."


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_part(n):
    """support card: break apart n into tens and ones with rods and cubes, then a part-whole sketch."""
    t, o = n // 10, n % 10
    return S([f"Build {n} with {t} ten rods and {o} one cubes.", "Put the rods in one part circle on a mat.", "Put the cubes in the other part circle.",
              f"Count the rods in tens: {', '.join(str(10 * i) for i in range(1, t + 1))}. Count the cubes: {o}."],
             [f"Draw a part-whole model with {n} on top.", f"Draw {t} sticks in one part. Write {t * 10}.", f"Draw {o} dots in the other part. Write {o}."],
             f"“{t} tens is worth {t * 10}. {t * 10} and {o} make {n} again: the parts make the whole.”",
             [T_B(n), T_PW(n, [t * 10, o]), T_PV(n)])


SUPPORT = {
    "prereq": [
        S(["Build 3 rods and 5 cubes.", "Count the rods: 10, 20, 30.", "Count on the cubes: 31 ... 35."], ["Draw 3 sticks and 5 dots.", "Write 10, 20, 30 under the sticks.", "Count on: 35."],
          "“Each rod is 10 cubes stuck together, so we count rods in tens.”", [T_B(35), T_PV(35)]),
        S(["Build 67 with rods and cubes.", "Count the rods: 6.", "Put the rods on the T side of a chart."], ["Draw a T | O chart.", "Write 6 under T and 7 under O.", "6 is the tens."],
          "“The tens digit tells how many rods: 6 tens.”", [T_PV(67), T_B(67)]),
        S(["Count out 17 counters.", "Move 5 to one side.", "Count the rest: 12."], ["Draw a part-whole model: 17 on top, 5 in a part.", "Draw a bar of 17. Mark off 5.", "The other part is 12."],
          "“The whole is 17. Take away the part we know: 12 is left.”", [T_PW(17, ["?", 5]), {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}]),
    ],
    "ido": [S_part(25), S_part(63)],
    "wedo": [S_part(48), S_part(79),
             S(["Build 32: 3 rods and 2 cubes.", "Count Faisal's parts: 3 cubes and 2 cubes is only 5.", "Count the rods: 10, 20, 30."],
               ["Draw 3 sticks and 2 dots.", "Write 30 under the sticks, 2 under the dots.", "Check: 30 + 2 = 32."],
               "“The parts must make the whole. 3 + 2 is 5, but 30 + 2 is 32.”", [T_B(32), T_PW(32, [30, 2])]),
             S(["Build 87: 8 rods and 7 cubes.", "Count the rods: 80.", "Find the card that says 80 + 7."], ["Draw 8 sticks and 7 dots.", "Write 80 and 7.", "Check 8 + 7: only 15."],
               "“8 tens is worth 80, not 8.”", [T_B(87), T_PW(87, [80, 7])])],
    "youdo": [S_part(34),
              S(["Build the picture: 5 rods and 2 cubes.", "Count in tens: 10 ... 50.", "Count on: 51, 52."], ["Draw 5 sticks and 2 dots.", "Write 50 + 2 = 52."],
                "“5 tens and 2 ones is fifty-two.”", [T_B(52), T_PV(52)]),
              S(["Build 86.", "Cover the 8 rods: that is the 80 part.", "Count the cubes left: 6."], ["Draw a bar of 86.", "Split it: 80 and ___.", "Write 6."],
                "“80 is the tens part. The ones part is 6.”", [T_PW(86, [80, "?"]), T_B(86)]),
              S(["Build 93: 9 rods, 3 cubes.", "Then build 8 rods and 5 cubes.", "Count it: 85."], ["Draw a T | O chart.", "Write 9 | 3, then 8 | 5.", "Read each number."],
                "“The rods tell the tens digit. The cubes tell the ones digit.”", [T_PV(93), T_PV(85), T_B(85)]),
              S(["Take 5 rods and 9 cubes.", "Count the rods: 50.", "Count on the cubes: 51 ... 59."], ["Draw a part-whole model: 50 and 9 in the parts.", "Draw 5 sticks and 9 dots.", "Write 59 on top."],
                "“Put the parts back together: 50 and 9 is 59.”", [T_PW("?", [50, 9]), T_B(59)]),
              S(["Take 9 rods (90) and 3 cubes.", "Count in tens: 10 ... 90.", "Count on: 91, 92, 93."], ["Draw 9 sticks and 3 dots.", "Write 93 on top.", "Compare with 39: 3 sticks and 9 dots."],
                "“90 is 9 tens, so the tens digit is 9: 93.”", [T_PW("?", [90, 3]), T_B(93), T_B(39)]),
              S(["Build 45: 4 rods, 5 cubes.", "Lay each model on a mat with the rods and cubes.", "Swap the 2 parts: still 45."], ["Draw 4 sticks and 5 dots.", "Write 40 and 5 or 4 tens and 5 ones.", "Check off each model that matches."],
                "“The order of the parts does not change the whole.”", [T_PW(45, [40, 5]), T_PW(45, [5, 40]), T_B(45)]),
              S(["Pick 2 digit cards, e.g. 5 and 9.", "Build 59: 5 rods, 9 cubes.", "Split into 50 and 9."], ["Draw a T | O chart.", "Put the first card in T, the second in O.", "Write tens + ones."],
                "“The first card is the tens, so it is worth tens.”", [T_PV(59), T_PW(59, [50, 9]), T_B(15)])],
    "exit": [S_part(74),
             S(["Take 5 rods and 8 cubes.", "Count in tens: 50.", "Count on: 51 ... 58."], ["Draw 5 sticks and 8 dots.", "Write 50 + 8 = 58."],
               "“5 tens and 8 ones is fifty-eight.”", [T_B(58), T_PV(58)])],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Start at 7.", "Count on 3: 8, 9, 10.", "Write 10."],
        point="7 and 3 is a number bond to 10: they fill a ten frame.", ell="Frame: “7 and 3 is ___.”", tier2="Fill a ten frame: 7 red, 3 yellow.",
        watch="Writing 9. Response: “Count on from 7, not from 1.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}],
        support=S(["Put 7 red counters on a ten frame.", "Add 3 yellow counters.", "The frame is full: 10."], ["Draw a ten frame.", "Draw 7 dots and 3 crosses.", "Write 7 + 3 = 10."],
                  "“7 and 3 fill the frame, so they make 10.”", [{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "rows": 5}])),
    _gd(intro="In this box we count on from 88.", steps=["Say 88, 89.", "Next is 90.", "Write 90."],
        point="After 89 the ones go back to 0 and we have 1 more ten: 90.", ell="Frame: “After 89 comes ___.”", tier2="Point along a hundred square.",
        watch="Writing 810 or 100. Response: “89 and 1 more is 90.”", tools=[{"k": "numbertrack", "from": 86, "to": 90, "hide": [90], "marker": 88}],
        support=S(["Show 89 with 8 rods and 9 cubes.", "Add 1 cube: 10 cubes make a new rod.", "Read 90."], ["Draw a number line 85 to 92.", "Jump 1 from 88 to 89, then to 90."],
                  "“10 ones make a new ten: 89 and 1 more is 90.”", [{"k": "numbertrack", "from": 86, "to": 92, "hide": [90]}, {"k": "hundred", "end": 100, "window": [81, 100], "shade": [88, 89, 90]}])),
    _gd(intro="In this box we find the longer line.", steps=["Look where the lines start.", "Look where they end.", "Circle the longer line."],
        point="Lines that start together: the one that goes further is longer.", ell="Frame: “The ___ line is longer.”", tier2="Lay 2 strips of paper on the lines.",
        watch="Circling the top line. Response: “Which one goes further?”", tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 8, "color": "blue"}]}],
        support=S(["Lay 2 strips of paper on the lines.", "Line up the starts.", "The strip that sticks out is longer."], ["Draw a start line.", "Count squares along each line.", "More squares: longer."],
                  "“Line up the starts, then look at the ends.”", [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 8, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we subtract 20 from 50.", steps=["50 is 5 tens.", "Take away 2 tens.", "3 tens is 30.", "Write 30."],
        point="We subtract tens like ones: 5 − 2 = 3, so 5 tens − 2 tens = 3 tens, 30.", ell="Frame: “5 tens take away 2 tens is ___ tens.”", tier2="Take 2 rods away from 5 rods.",
        watch="Writing 3. Response: “3 what? 3 tens is 30.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}],
        support=S(["Take 5 bundles of 10 straws.", "Take away 2 bundles.", "Count the rest in tens: 30."], ["Draw 5 sticks.", "Cross out 2 sticks.", "Count in tens: 10, 20, 30."],
                  "“5 tens take away 2 tens leaves 3 tens: 30.”", [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "answer": 30}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "numbertrack", "from": 86, "to": 90, "hide": [90], "marker": 88}, {"k": "hundred", "end": 100, "window": [81, 100], "shade": [88, 89, 90]}, {"k": "numberline", "from": 86, "to": 90, "marks": [88, 90]}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 8, "color": "blue"}]}, {"k": "numrods", "rods": [5, 8]}, {"k": "cube", "towers": [5, 8]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "answer": 30}],
    ],
    "prereq": [
        [{"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}, {"k": "arrowcards", "n": 35, "split": True}],
        [{"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "arrowcards", "n": 67, "split": True}],
        [{"k": "partwhole", "whole": 17, "parts": ["?", 5]}, {"k": "tenframe", "count": 17}, {"k": "partmat", "whole": 17, "parts": [12, 5], "start": "whole", "hide": "part"}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 25, "parts": ["?", "?"]}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}],
        [{"k": "partwhole", "whole": 63, "parts": [60, 3]}, {"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 48, "parts": ["?", "?"]}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}],
        [{"k": "partwhole", "whole": 79, "parts": [70, 9]}, {"k": "base10", "a": 79, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 9}],
        [{"k": "partwhole", "whole": 32, "parts": [30, 2]}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}],
        [{"k": "partwhole", "whole": 87, "parts": [80, 7]}, {"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 7}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 34, "parts": ["?", "?"]}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}],
        [{"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 2}, {"k": "arrowcards", "n": 52, "split": True}],
        [{"k": "partwhole", "whole": 86, "parts": [80, "?"]}, {"k": "base10", "a": 86, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 6}],
        [{"k": "base10", "a": 85, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 5}, {"k": "arrowcards", "n": 85, "split": True}],
        [{"k": "partwhole", "whole": "?", "parts": [50, 9]}, {"k": "base10", "a": 59, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 9}],
        [{"k": "partwhole", "whole": "?", "parts": [90, 3]}, {"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 3}],
        [{"k": "partwhole", "whole": 45, "parts": [40, 5]}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "partwhole", "whole": 59, "parts": [50, 9]}, {"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 74, "parts": [70, 4]}, {"k": "base10", "a": 74, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 4}],
        [{"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 8}, {"k": "arrowcards", "n": 58, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 7, "count2": 3}),
        ({"k": "base10", "a": 88, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 86, "to": 90, "marks": [88, 90]}),
        ({"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 8, "color": "blue"}], "units": True}, {"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 8, "color": "blue"}]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "answer": 30}),
    ],
    "prereq": [
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}),
        ({"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 67}),
        ({"k": "counters", "n": 17, "rows": 5}, {"k": "partwhole", "whole": 17, "parts": ["?", 5]}),
    ],
    "ido": [
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 25, "parts": [20, 5]}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 63, "parts": [60, 3]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 48, "parts": [40, 8]}),
        ({"k": "base10", "a": 79, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 79, "parts": [70, 9]}),
        ({"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}),
        ({"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 7}),
    ],
    "youdo": [
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 34, "parts": [30, 4]}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 2}),
        ({"k": "base10", "a": 86, "op": "show", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 86, "parts": [80, "?"]}),
        ({"k": "base10", "a": 85, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 93}),
        ({"k": "base10", "a": 59, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": "?", "parts": [50, 9]}),
        ({"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": "?", "parts": [90, 3]}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 45, "parts": [40, 5]}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 59}),
    ],
    "exit": [
        ({"k": "base10", "a": 74, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 74, "parts": [70, 4]}),
        ({"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 8}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'numbertrack', 'from': 86, 'to': 90, 'hide': [90], 'marker': 88}),
        dict(mode='point', prompt='Point to the longer line.', at='bottom', correct_when='Points to the bottom line', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 5, 'color': 'red'}, {'name': 'bottom', 'len': 8, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'base10', 'a': 35, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'base10', 'a': 67, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'partwhole', 'whole': 17, 'parts': ['?', 5]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 and ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 20, 5, 25, 20 and 5 (or holds up the cards): 20 and 5 (25 = 20 + 5)', tool={'k': 'partwhole', 'whole': 25, 'parts': ['?', '?']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 tens = ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '3 ones = ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 60, 3, 63, 60 and 3 (or holds up the cards): 60 · 3 (63 = 60 + 3)', tool={'k': 'partwhole', 'whole': 63, 'parts': [60, 3]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 40 and 8 (or holds up the cards): 40 · 8', tool={'k': 'partwhole', 'whole': 48, 'parts': ['?', '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '79 has ___ tens and ... ones.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '79 has 7 tens and ___ ones.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 7, 9, 79, 70 and 9 (or holds up the cards): 7 tens and 9 ones (79 = 70 + 9)', tool={'k': 'partwhole', 'whole': 79, 'parts': [70, 9]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 32 = 30 + 2', tool={'k': 'partwhole', 'whole': 32, 'parts': [30, 2]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['8 + 7', '80 + 7', '70 + 8'], answer='80 + 7', correct_when='Points to or taps 80 + 7: 80 + 7', tool={'k': 'partwhole', 'whole': 87, 'parts': [80, 7]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 30 and 4 (or holds up the cards): 30 · 4', tool={'k': 'partwhole', 'whole': 34, 'parts': ['?', '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ tens and ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'There are 5 tens and ___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [51, 52, 53], 'answer': 52, 'card': 'number'}], correct_when='Says 5, 2 and 52 (or holds up the cards): 5 tens and 2 ones · 52', tool={'k': 'base10', 'a': 52, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': 86, 'parts': [80, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '93 has ___ tens and ... ones.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '93 has 9 tens and ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ has 8 tens and 5 ones.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}], correct_when='Says 9, 3 and 85 (or holds up the cards): 9 tens and 3 ones · 85', tool={'k': 'base10', 'a': 85, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59', tool={'k': 'partwhole', 'whole': '?', 'parts': [50, 9]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 90 + 3 = 93', tool={'k': 'partwhole', 'whole': '?', 'parts': [90, 3]}),
        dict(mode='tap', card='word', prompt='Point to the models that show 45.', choices=['A', 'B', 'C', 'D'], answers=['A', 'B', 'D'], correct_when='Points to A, B and D', tool={'k': 'partwhole', 'whole': 45, 'parts': [40, 5]}),
        dict(mode='build', prompt='Make a number, using counters on the part-whole model.', correct_when='Builds it: 15 = 10 + 5, 19 = 10 + 9, 51 = 50 + 1, 59 = 50 + 9, 91 = 90 + 1 or 95 = 90 + 5', tool={'k': 'partwhole', 'whole': 59, 'parts': [50, 9]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '74 has ___ tens and ... ones.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '74 has 7 tens and ___ ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '74 = ___ + ...', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': '74 = 70 + ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 7, 4, 70 and 4 (or holds up the cards): 7 tens and 4 ones · 70 + 4', tool={'k': 'partwhole', 'whole': 74, 'parts': [70, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[57, 58, 59], answer=58, correct_when='Shows 58 (the number cards): 58', tool={'k': 'base10', 'a': 58, 'op': 'show', 'cols': ['T', 'O']}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_TENS = "Reteach the prerequisite: count rods in tens. Touch each rod: 10, 20, 30. The tens part is that number, not the digit."


def _bpw(n, sec, at, wedo=False):
    """break apart n with base 10 beside a part-whole model (the I Do 1 type). wedo: partly worked, the tens part is written."""
    t, o = n // 10, n % 10
    if wedo:
        prob = dict(prompt=f"Break apart {n}.", svg=BPW(t, o, n, [t * 10, None]), work=fr(f"{t} tens is {t * 10}. Now the ones."), a=f"{o} ({n} = {t * 10} + {o})",
                    notes=f"Partly worked: the tens part ({t * 10}) is written. Students count the ones and write {o}.")
        note = dict(intro="In this problem we finish the last step.", say=f"“{t} tens is {t * 10}. It is done. Count the ones. Write the other part.”",
                    student=f"“There are {t} tens and {o} ones. The number is {n}.”")
    else:
        prob = dict(stars=1, prompt="Complete the part-whole model.", svg=BPW(t, o, n, [None, None]), a=f"{t * 10} · {o}")
        note = dict(intro=f"In this problem we break apart {n}.", tell="“Write what the tens are worth, not just the digit.”")
    note.update(point=f"★ Tens in one part, ones in the other: {n} = {t * 10} + {o}." if not wedo else f"The tens are one part ({t * 10}). The ones are the other part ({o}).",
                steps=[f"Count the rods: {t} tens is {t * 10}.", f"Count the cubes: {o}.", f"Write {t * 10} and {o}."],
                ell=f"Frame: “There are {t} tens and {o} ones.”", tier2=f"Build {n}; move the rods and cubes apart on a mat.",
                watch=f"Writing {t} for the tens part. Response: “{t} rods: count in tens.”", stuck=_TENS, tools=[T_B(n), T_PW(n, ["?", "?"])])
    add_problem(L, sec, prob, note, S_part(n), best=[T_PW(n, [t * 10, o]), T_B(n), T_PV(n)], tools=(T_B(n), T_PW(n, [t * 10, o])),
                nopencil=dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[o - 1, o, o + 1], answer=o,
                              correct_when=f'Shows {o} (fingers or the {o} card): {o}', tool=T_PW(n, [t * 10, o])) if wedo else
                dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                     steps=[{'prompt': f'{n} = ___ + ...', 'choices': [t, t * 10, n], 'answer': t * 10, 'card': 'number'},
                            {'prompt': f'{n} = {t * 10} + ___.', 'choices': [o - 1, o, o + 1], 'answer': o, 'card': 'fingers'}],
                     correct_when=f'Shows {t * 10} and {o} (or holds up the cards): {t * 10} · {o}', tool=T_PW(n, [t * 10, o])), at=at)


_bpw(56, "wedo", 0, wedo=True)     # decision 7: a partly worked We Do 1 (the I Do 1 type)
_bpw(41, "youdo", 1)               # decision 7: 3 ★ "complete the part-whole model" problems in a row: 34, 41, 72
_bpw(72, "youdo", 2)
_D = "Reteach the prerequisite: the first digit is the tens. Put digit cards on a T | O chart and build the number with rods and cubes."
fill_teacher(L, {
    "prereq": [(None, None), (None, _D), (None, "Reteach the prerequisite: a part-whole model. Count out the whole, move one part away, count the rest.")],
    "ido": [(None, _TENS), (None, _TENS)],
    "wedo": [(None, None), (None, _TENS), (None, _D), (None, "Reteach the prerequisite: the parts add back to the whole. Build 32 with rods and cubes and count it."), (None, _TENS)],
    "youdo": [(None, _TENS), (None, None), (None, None), (None, "Reteach the prerequisite: count rods in tens, then count on the cubes: 10, 20 ... 50, 51, 52."),
              (None, _D), (None, _D), (None, "Reteach the prerequisite: put the parts back together. 5 rods and 9 cubes: count in tens, then on."),
              (None, _TENS), (None, None), (None, _D)],
    "exit": [("“Read it yourself. How many tens? How many ones?”", _TENS), ("“Read it yourself. Tens first.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "complete the part-whole model" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
