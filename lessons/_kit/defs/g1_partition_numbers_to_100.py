"""G1 · Partition numbers to 100 (support block, W12).
Sources: WRM Y2 Autumn Block 1 Step 5 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures redrawn for SPED/ELL: base 10 beside a big part-whole model. Standard partition only
(tens and ones); flexible partitioning (63 = 50 + 13) is a later step."""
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
    dict(q=f'Count on.{vis(trk([108, 109, None], cell=70, h=60, fs=28))}', a="110", slide="Count on: 108, 109, ___",
         strand="Counting", when="last month"),
    dict(q=f'Circle the <b>longer</b> line.{vis(svg.two_lines(long_first=False))}', a="the bottom line",
         slide="Which line is longer: the top line or the bottom line?", strand="Length", when="last term"),
    dict(q=big("45 − 12 = {B}"), a="33", slide="45 − 12 = ___", strand="Subtract", when="last week", calc=True),
])

L = dict(
    id="G1_Partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["partwhole", "bundles", "pvchart", "rod", "cube"],
    grade="Grade 1",
    title="Partition numbers to 100",
    ican="I can partition a number into tens and ones.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 5",
    warm_domains=["Add", "Counting", "Length", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'What number is shown?{vis(svg.base10(3, 5, s=10))}{big("{B}")}', a="35", slide="3 tens and 5 ones. What number is shown?"),
        dict(q=f'How many tens are in 67?{big("{B} tens")}', a="6", slide="How many tens are in 67?"),
        dict(q=f'Find the missing part.{vis(PW(17, [None, 5], r=30))}', a="12", slide="The whole is 17. One part is 5. What is the other part?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("tens", "groups of 10: a rod"), ("ones", "single cubes")],
        svg=svg.side_by_side(svg.base10(6, 3, s=13), PW(63, [60, 3], r=36), gap=40),
        rule="Partition a number into tens and ones. 63 = 60 + 3.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="Partition 25.", svg=BPW(2, 5, 25, [None, None]), a="20 and 5 (25 = 20 + 5)",
             notes="DO: Point to the rods: “2 tens is 20.” Point to the cubes: “5 ones is 5.” Write 20 and 5 in the parts. SAY: “The tens are one part. The ones are the other part.”"),
        dict(prompt="Partition 63. Write the parts as numbers.", svg=PW(63, ["6 tens", "3 ones"]), work=frs("6 tens = {B}", "3 ones = {B}"), a="60 · 3 (63 = 60 + 3)",
             notes="SAY: “6 tens. What is that worth? Sixty.” “3 ones is 3.” Swap the words for numbers: 60 and 3. ASK: “Does 60 + 3 make 63?”"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=svg.side_by_side(svg.base10(4, 8, s=17), PW(48, [None, None], r=48), gap=24).replace("<svg ", '<svg data-write="1" ', 1), a="40 · 8",
             notes="ASK: “How many tens? How many ones?” Partners say the stem. Write 40, not 4: 4 tens is worth 40."),
        dict(prompt="Complete the sentence.", work=fr("79 has {B} tens and {B} ones."), a="7 tens and 9 ones (79 = 70 + 9)",
             notes="ASK: “Which digit is the tens? What is it worth?” Show it on a place value chart: T 7, O 9."),
        dict(prompt="Tiny partitions 32 into 3 and 2. Is Tiny right?", svg=PW(32, [3, 2]), work=yes_no() + fr("32 = {B} + 2"), a="No. 32 = 30 + 2",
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
        dict(stars=2, prompt="Tiny says the whole is 39. Is Tiny right?", svg=PW("39", [90, 3]), work=yes_no() + fr("The whole is {B}."), a="No. 90 + 3 = 93"),
        dict(stars=3, wide=True, prompt="Circle the models that show 45.",
             svg=models([(45, ["4 tens", "5 ones"]), (45, [40, 5]), (45, [50, 4]), (45, ["5 ones", "4 tens"])], r=44),
             work=choices(["A", "B", "C", "D"]), a="A, B and D"),
        dict(stars=3, prompt="Use 2 cards. Make a number. Partition it.", svg=svg.digit_cards([1, 5, 9], w=58, h=66),
             work=fr("{B} = {B} + {B}"), a="15 = 10 + 5, 19 = 10 + 9, 51 = 50 + 1, 59 = 50 + 9, 91 = 90 + 1 or 95 = 90 + 5"),
    ],
    exit=[
        dict(wide=True, calc=False, prompt="Partition 74.", work=frs("74 has {B} tens and {B} ones.", "74 = {B} + {B}"), a="7 tens and 4 ones · 70 + 4"),
        dict(wide=True, calc=False, prompt="Find the number.", work=fr("{B} has 5 tens and 8 ones."), a="58"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 5 · Partition numbers to 100"
L["guide_url"] = "https://drive.google.com/file/d/1nun28JREJMfA-5YMxVS1YSUUstcJ9bhm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 2-digit number splits into its tens and its ones: “There are ___ tens and ___ ones. The number is ___.” 63 = 60 + 3.</p>
<div class="dnm"><b>Do not miss:</b> write the tens part as its value (60), not the digit (6). The order of the parts does not change the whole.</div>
<h4>Key model</h4><p>Base 10, then the part-whole model, then the place value chart (T | O).</p>
<h4>Avoid</h4><p>Flexible partitioning (63 = 50 + 13): a later step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, counting, length, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a number from base 10: 35.</li><li>Tens in a number: 67 has 6 tens.</li><li>A missing part: 17 = 12 + 5.</li></ul>
<div class="dnm"><b>Gate:</b> if reading tens and ones from base 10 is not secure, run the TA pre-teach first (build 23 and 28, numbers to 50).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>partition</b> = split a number into parts</li><li><b>tens</b> = groups of 10: a rod</li><li><b>ones</b> = single cubes</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens? How many ones?”</li><li>“6 tens: what is that worth? Say sixty.”</li><li>“The whole goes on top. The parts go below.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the number from base 10.</li><li>Put the whole in the top circle.</li><li>Tens in one part, ones in the other.</li><li>Say the stem.</li><li>Swap words (6 tens) for numbers (60).</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 6 for 6 tens:</b> “6 and 3 make 9, not 63. 6 tens is worth 60.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the tens and says the value; B points to the ones. Swap.</p>
<h4>Watch for</h4><ul><li><b>Swaps tens and ones (57 as 7 tens 5 ones):</b> “Which place is the tens? Point on the chart.”</li><li><b>Tiny's 3 and 2:</b> rebuild 32 with base 10.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a part-whole mat on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read, partition into tens and ones, say the stem. Leave the digit cards until base 10 and the model are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>74 has 7 tens and 4 ones; 74 = 70 + 4. Shows: partitions into tens and ones.</li><li>5 tens and 8 ones is 58. Shows: puts the parts back together.</li></ul>
<h4>Show call</h4><p>Show a model with whole 39 and parts 90 and 3. “What mistake is here?” (90 + 3 = 93.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ tens and ___ ones. The number is ___.” “___ tens is worth ___.”</p><h4>Support</h4><p>Base 10 rods and cubes, a part-whole mat, a T | O place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 106, "to": 110, "hide": [110], "marker": 108}, {"k": "numberline", "from": 30, "to": 45, "jumps": [[45, 35, "−10"], [35, 33, "−2"]]}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud; point to the key word (longer, count on).",
    tier2="Read every box aloud. Allow cubes, a 120 chart and base 10.",
    watch="Box 2: writing 200 after 109. Response: “After 109 comes 110.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a number from base 10.",
        steps=["Count the rods in tens: 10, 20, 30.", "Count on the cubes: 31 ... 35.", "Write 35."],
        tools=[T_B(35), T_PV(35)],
        point="Count the tens, then the ones.", say="“How many tens? How many ones?”",
        ell="Point: “rod, ten” and “cube, one”.", tier2="Build 35 with real rods and cubes.",
        watch="Writing 8 (counting every piece as 1). Response: “Each rod is 10. Count in tens.”",
        stuck="Gate: if this is not secure, run the TA pre-teach (numbers to 50) first."),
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
L["learn_guide"] = _gd(intro="In this part we learn 3 words: partition, tens, ones.",
    steps=["Point to the rods: “6 tens is 60.”", "Point to the cubes: “3 ones is 3.”", "Say: “63 = 60 + 3.”"],
    tools=[T_B(63), T_PW(63, [60, 3])],
    point="The tens are one part and the ones are the other part, because the rods and the cubes together make the whole number.",
    ell="Pre-teach 3 words: partition, tens, ones. Hold up a rod (“ten”) and a cube (“one”).",
    student="“There are ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
    tier2="Build on a part-whole mat: move the rods into one part, the cubes into the other.",
    watch="Saying “6” for 6 tens. Response: “6 tens: count them, 10, 20 ... 60.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we partition 25 into tens and ones.",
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
    _gd(intro="In this problem we partition 48.",
        steps=["Count 4 rods: 40.", "Count 8 cubes: 8.", "Write 40 and 8.", "Say: “48 = 40 + 8.”"],
        tools=[T_B(48), T_PW(48, ["?", "?"])],
        point="Base 10 shows the 2 parts.", say="“How many tens? What are they worth?”",
        student="“There are 4 tens and 8 ones.”", ell="Partners: A says the tens, B says the ones.",
        tier2="Build 48 and split it on a mat.", watch="Writing 4 and 8. Response: “4 tens is worth 40.”"),
    _gd(intro="In this problem we partition 79 with no picture.",
        steps=["The tens digit is 7: 7 tens.", "The ones digit is 9: 9 ones.", "Say: “79 = 70 + 9.”"],
        tools=[T_PV(79), T_PW(79, [70, 9])],
        point="The digits tell the tens and ones; the tens are worth 70.", say="“Which digit is the tens?”",
        student="“79 has 7 tens and 9 ones.”", ell="Point to each digit on a T | O chart.",
        tier2="Build 79 with base 10 first.", watch="9 tens and 7 ones. Response: “Tens are on the left.”"),
    _gd(intro="In this problem we check Tiny's parts.",
        steps=["Add Tiny's parts: 3 + 2 = 5.", "5 is not 32: Tiny is wrong.", "3 tens is worth 30.", "Write 32 = 30 + 2."],
        tools=[T_B(32), T_PW(32, [30, 2])],
        point="The parts must add back to the whole.", say="“Do 3 and 2 make 32?”",
        student="“Tiny is wrong. 3 tens is 30.”", ell="Frame: “Tiny is wrong because ___.”",
        tier2="Build 32. Point to the rods: 10, 20, 30.", watch="Agreeing with Tiny. Response: “Add the parts. Do they make 32?”"),
    _gd(intro="In this problem we find the parts of 87.",
        steps=["87 has 8 tens: 80.", "87 has 7 ones: 7.", "Circle 80 + 7."],
        tools=[T_PV(87), T_PW(87, [80, 7])],
        point="80 + 7 is the tens and the ones of 87.", say="“Is 8 + 7 the same as 87?”",
        student="“87 = 80 + 7.”", ell="Read each choice aloud.", tier2="Forced choice: 80 + 7 or 8 + 7 only.",
        watch="Circling 70 + 8. Response: “Which digit is the tens in 87?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we partition 34.",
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
    _gd(intro="In this problem we partition 93 and build 85 from its parts.",
        steps=["93: 9 tens and 3 ones.", "8 tens and 5 ones: 80 + 5.", "Write 85."],
        tools=[T_PV(93), T_B(85)],
        point="★★ Partition, then put back together.", tell="“The second line goes backwards: build the number.”",
        ell="Read both lines aloud first.", tier2="Build each number with base 10.",
        watch="Writing 58. Response: “8 tens comes first: eighty-five.”"),
    _gd(intro="In this problem we find the whole from 50 and 9.",
        steps=["The parts are 50 and 9.", "50 is 5 tens, 9 is 9 ones.", "The whole is 59."],
        tools=[T_PW("?", [50, 9]), T_B(59)],
        point="★★ Put the tens and ones together.", tell="“The whole is a 2-digit number.”",
        ell="Frame: “50 and 9 make ___.”", tier2="Build 5 rods and 9 cubes; count.",
        watch="Writing 509. Response: “5 tens and 9 ones: fifty-nine, 59.”"),
    _gd(intro="In this problem we check Tiny's whole.",
        steps=["90 is 9 tens. 3 is 3 ones.", "9 tens and 3 ones is 93.", "Tiny is wrong: write 93."],
        tools=[T_PW("?", [90, 3]), T_B(93)],
        point="★★ The tens part decides the tens digit.", tell="“Look out: which part is the tens?”",
        ell="Frame: “Tiny is wrong. The whole is ___.”", tier2="Build 9 rods and 3 cubes.",
        watch="Agreeing with 39. Response: “Is 90 the tens or the ones?”", reveals="Knows the value of each part."),
    _gd(intro="In this problem we find every model that shows 45.",
        steps=["45 is 4 tens and 5 ones: 40 and 5.", "Check each model.", "The order of the parts does not matter.", "Circle A, B and D."],
        tools=[T_PW(45, [40, 5]), T_B(45)],
        point="★★★ Words or numbers, either order: the parts still make 45.",
        tell="“Look out: the parts can swap places.”",
        ell="Read each model aloud.", tier2="Check one model at a time with base 10.",
        watch="Leaving out D (parts swapped). Response: “Does 4 tens and 5 ones still make 45?”", stuck="Skip if overloaded."),
    _gd(intro="In this problem we make a number with 2 cards and partition it.",
        steps=["Pick 2 cards: a tens digit and a ones digit.", "Say the number.", "Write it as tens + ones."],
        tools=[T_PV(59), T_PW(59, [50, 9])],
        point="★★★ The place of a digit gives its value.", tell="“The first card is the tens.”",
        ell="Frame: “___ = ___ + ___.”", tier2="Build the number with base 10.",
        watch="59 = 5 + 9. Response: “5 tens is worth 50.”", reveals="Partitions any 2-digit number. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we partition 74.",
        steps=["7 tens and 4 ones.", "7 tens is 70.", "Write 74 = 70 + 4."],
        tools=[T_B(74), T_PW(74, [70, 4])],
        point="Partitions into tens and ones.", ell="Read aloud.", tier2="Allow base 10.",
        watch="74 = 7 + 4. Note it; do not correct during the exit ticket.", reveals="70 + 4: knows the value of the tens."),
    _gd(intro="In this problem we find the number with 5 tens and 8 ones.",
        steps=["5 tens is 50.", "8 ones is 8.", "Write 58."],
        tools=[T_B(58), T_PV(58)],
        point="Puts the parts back together.", ell="Read aloud.", tier2="Allow base 10.",
        watch="Writing 85 or 13. Note it for tomorrow.", reveals="58: recombines tens and ones."),
]): p["guide"] = g

L["student_intro"] = "In this lesson we will partition a number into tens and ones."
