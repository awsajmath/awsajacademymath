"""G1 · Fact families - addition and subtraction bonds within 20 (support block, W12).
Sources: WRM Y2 Autumn Block 2 Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures redrawn for SPED/ELL: two big ten frames (red, then yellow counters), big part-whole
models and one bar model. One move every time: find the whole, find the 2 parts, then write 2 add and 2 subtract facts."""
import svg
from lessons import _gd, yes_no, coins_svg
from defs._k_w09 import tfn, trk
from defs._cc_b1 import fr, frs, choices, vis, big, w4


def choices(items):
    """choice chips; the inline margin keeps them apart on the slides too (the player has no .ch style)."""
    return '<p class="choices">' + "".join(f'<span class="ch" style="margin:0 .45em">{n}</span>' for n in items) + '</p>'

def PW(whole, parts, r=40):
    """part-whole model; data-write only when there is an empty circle to write in."""
    s = svg.part_whole(whole, parts, r=r, gap=34)
    return s if (whole is None or None in parts) else s.replace(' data-write="1"', '', 1)
TF = lambda red, yel, cell=34: tfn(red, add=yel, per=2, cell=cell, frames=2)
def FAM(w, a, b):
    """the 4 facts of a family with the first numbers given: a + ___ = w, b + ___ = w, w − a = ___, w − b = ___."""
    S = " &nbsp;&nbsp; "
    return frs(f"{a} + {{B}} = {w}{S}{b} + {{B}} = {w}", f"{w} − {a} = {{B}}{S}{w} − {b} = {{B}}")


def T_PW(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": parts}


def T_TF(red, yel):
    return {"k": "tenframe", "count": red, "count2": yel}


def T_BAR(whole, parts):
    return {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}


W4, WARM = w4([
    dict(q=f'Count in 5s.{vis(trk([5, 10, 15, None], cell=64, h=58, fs=28))}', a="20", slide="Count in 5s: 5, 10, 15, ___",
         strand="Counting", when="last month"),
    dict(q=f'Circle the <b>greater</b> number.{choices([47, 74])}', a="74", slide="Circle the greater number: 47 or 74.",
         strand="Compare", when="last month"),
    dict(q=f'Count the sides.{vis(svg.side_by_side(svg.triangle(), gap=0))}{big("{B} sides")}', a="3",
         slide="How many sides does a triangle have?", strand="Shapes", when="last term"),
    dict(q=f'Count the tens and ones.{svg.base10(2, 5)}{big("{B}")}', a="25", slide="Count the tens and ones: 2 tens and 5 ones.",
         strand="Place value", when="last week"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
])

L = dict(
    id="G1_Fact_families_addition_and_subtraction_bonds_within_20", warm_h=30, check_h=46,
    tools=["partwhole", "tenframe", "barmodel", "rekenrek", "counters"],
    grade="Grade 1",
    title="Fact families - addition and subtraction bonds within 20",
    ican="I can write the 4 facts in a fact family.",
    ccss="1.OA.B.3, 1.OA.B.4, 1.OA.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 2",
    warm_domains=["Counting", "Compare", "Shapes", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Find the missing part.{vis(PW(10, [6, None], r=30))}', a="4", slide="The whole is 10. One part is 6. What is the other part?"),
        dict(q=f'Find the whole.{vis(PW(None, [8, 2], r=30))}', a="10", slide="The parts are 8 and 2. What is the whole?"),
        dict(calc=False, q=f'Take away.{big("10 − 7 =")}{big("{B}")}', a="3", slide="10 − 7 = ___"),
    ],
    intro=dict(
        vocab=[("whole", "all of it: the top circle"), ("part", "some of the whole"), ("fact family", "3 numbers, 4 facts")],
        svg=svg.side_by_side(TF(8, 6, cell=30), PW(14, [8, 6], r=34), gap=40),
        rule="3 numbers make 4 facts. part + part = whole. whole − part = part.",
        stem="The whole is ___. The parts are ___ and ___.",
    ),
    ido=[
        dict(prompt="Write the fact family.", svg=TF(8, 6),
             work=frs("8 + 6 = {B} &nbsp;&nbsp; 6 + 8 = {B}", "14 − 6 = {B} &nbsp;&nbsp; 14 − 8 = {B}"), a="14 · 14 · 8 · 6",
             notes="DO: Count the red (8) and the yellow (6). SAY: “The whole is 14. The parts are 8 and 6.” Write 2 add facts, then 2 subtract facts. The whole comes first when we subtract."),
        dict(prompt="Reem writes a fact family for 3, 6 and 9. Cross out the wrong facts.",
             work=choices(["3 + 6 = 9", "3 + 9 = 6", "9 − 3 = 6", "6 − 3 = 9"]), a="Cross out 3 + 9 = 6 and 6 − 3 = 9.",
             notes="SAY: “Check each fact with the model.” 3 + 9 = 6: the parts are 3 and 6, not 9. 6 − 3 = 9: we start with the whole, 9."),
    ],
    wedo=[
        dict(prompt="Complete the facts.", svg=TF(13, 7), work=frs("13 + 7 = {B}", "20 − 7 = {B}"), a="20 · 13",
             notes="ASK: “How many red? How many yellow? The whole?” Partners say the stem, then write. 20 − 7: start at the whole, take the 7 yellow."),
        dict(prompt="Use the bond to 10.", work=frs("4 + 6 = 10", "14 + {B} = 20"), a="6",
             notes="SAY: “4 + 6 = 10. 14 is 10 more than 4. So 14 + 6 = 20.” Show it on 2 ten frames: 1 full frame and 4, then 6 more."),
        dict(prompt="Write the fact family.", svg=svg.bar_model([7, 5], whole=12, unit=14), work=FAM(12, 7, 5), a="5 · 7 · 5 · 7",
             notes="ASK: “Which number is the whole?” (12.) Write the 2 add facts first. Then the 2 subtract facts, the whole first."),
        dict(prompt="There are 6 girls and 9 boys in a class. How many children?", svg=svg.bar_model([6, 9], whole="?", unit=22),
             work=frs("6 + 9 = {B}", "15 − 9 = {B}"), a="15 · 6",
             notes="ASK: “What is the whole? What are the parts?” Whole missing: add, 6 + 9 = 15. Then 15 − 9 = 6: the same family."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the facts.", svg=TF(16, 4), work=frs("16 + 4 = {B}", "4 + 16 = {B}"), a="20 · 20"),
        dict(stars=1, prompt="Complete the facts.", svg=PW(11, [5, 6]), work=frs("5 + 6 = {B}", "11 − 6 = {B}"), a="11 · 5"),
        dict(stars=1, calc=False, prompt="Complete the fact family for 2, 15 and 17.", work=frs("2 + 15 = {B}", "17 − 15 = {B}", "17 − 2 = {B}"), a="17 · 2 · 15"),
        dict(stars=2, prompt="Faisal says 2 − 17 = 15 is in the fact family. Is Faisal right?",
             work=yes_no() + fr("17 − {B} = 15"), a="No. 17 − 2 = 15 (the whole comes first)."),
        dict(stars=2, wide=True, prompt="Cross out the wrong facts.", work=choices(["3 + 7 = 10", "10 = 7 + 3", "7 − 3 = 10", "3 − 10 = 7"]),
             a="Cross out 7 − 3 = 10 and 3 − 10 = 7."),
        dict(stars=2, prompt="Use the bond to 10.", work=frs("3 + 7 = 10", "13 + 7 = {B}", "20 − 7 = {B}"), a="20 · 13"),
        dict(stars=3, prompt="Use 3 cards. Make an add fact.", svg=svg.digit_cards([5, 2, 7, 13, 6], w=58, h=66),
             work=fr("{B} + {B} = {B}"), a="5 + 2 = 7, 2 + 5 = 7, 7 + 6 = 13 or 6 + 7 = 13"),
        dict(stars=3, prompt="Write the fact family for the bar model.", svg=svg.bar_model([11, 7], whole=18, unit=10),
             work=FAM(18, 11, 7), a="7 · 11 · 7 · 11"),
    ],
    exit=[
        dict(wide=True, prompt="Write the fact family for 9, 8 and 17.", work=FAM(17, 9, 8),
             a="9 + 8 = 17 · 8 + 9 = 17 · 17 − 9 = 8 · 17 − 8 = 9"),
        dict(wide=True, prompt="Find the missing numbers.", work=frs("13 + {B} = 15", "15 − {B} = 13"), a="2 · 2"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 2 · Fact families - addition and subtraction bonds within 20"
L["guide_url"] = "https://drive.google.com/file/d/1fPMxRQnoeh78v-JpTjDERvvvWXaZhStl/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The same 3 numbers make a fact family of 4 facts, 2 add and 2 subtract: “part + part = whole; whole − part = part.”</p>
<div class="dnm"><b>Do not miss:</b> add facts can go in either order (8 + 6 = 6 + 8). Subtract facts always start with the whole (14 − 6, never 6 − 14).</div>
<h4>Key model</h4><p>Two ten frames (red, then yellow), then the part-whole model, then the 4 facts.</p>
<h4>Avoid</h4><p>Demanding instant recall: a quick working-out strategy is enough. The word “commutative”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting, compare, shapes, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 10: 6 + 4 = 10.</li><li>Parts make the whole: 8 and 2 make 10.</li><li>Subtract a part: 10 − 7 = 3.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are shaky, stay there: build them on one ten frame first (instructional assistant pre-teach), then go to 20.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it: the top circle</li><li><b>part</b> = some of the whole</li><li><b>fact family</b> = 3 numbers, 4 facts</li></ul>
<h4>Teacher words</h4><ul><li>“Which number is the whole? Which are the parts?”</li><li>“Can you write that fact another way?”</li><li>“In a subtract fact, which number comes first?”</li></ul>
<h4>Routine</h4><p>See it on the ten frames, put it in the part-whole model, say the stem, write the 4 facts. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count the red and yellow on the ten frames: the parts.</li><li>Count all: the whole.</li><li>Write 2 add facts (either order).</li><li>Write 2 subtract facts (the whole first).</li><li>Check facts against the model (Reem).</li></ol>
<h4>Watch for</h4><ul><li><b>6 − 3 = 9:</b> “Start with the whole. 9 − 3 = 6.”</li><li><b>3 + 9 = 6:</b> “The parts are 3 and 6. Together they make 9.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the whole and says the stem. B writes one fact. Swap for each fact.</p>
<h4>Watch for</h4><ul><li><b>Adds 10 to both parts (14 + 16 = 20):</b> “Add 10 to one part only: 4 + 6 = 10, so 14 + 6 = 20.”</li><li><b>Writes only 1 or 2 facts:</b> “3 numbers, 4 facts. Which is missing?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and a part-whole mat on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: part-whole model, 2 add facts, 2 subtract facts. Leave the number cards and the bar model family until one family is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>9 + 8 = 17, 8 + 9 = 17, 17 − 9 = 8, 17 − 8 = 9. Shows: builds all 4 facts.</li><li>13 + 2 = 15 and 15 − 2 = 13. Shows: finds a missing part in a family.</li></ul>
<h4>Show call</h4><p>Show a family with “5 − 12 = 7” in it. “What mistake is here?” (The whole, 12, comes first: 12 − 5 = 7.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is ___. The parts are ___ and ___.” “part + part = whole.” “whole − part = part.”</p><h4>Support</h4><p>Two ten frames, red and yellow counters, a part-whole mat.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 5, "to": 20, "hide": [20], "marker": 5}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud; point to the key word (greater, sides).",
    tier2="Read every box aloud. Allow cubes, a number track and base 10.",
    watch="Box 2: circling 47 because 7 is big. Response: “Look at the tens first: 7 tens is more than 4 tens.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the part that makes 10 with 6.",
        steps=["Show 6 on a ten frame.", "Count the empty boxes: 4.", "Write 4."],
        tools=[{"k": "tenframe", "count": 6}, T_PW(10, [6, "?"])],
        point="Bonds to 10: the empty boxes show the missing part.", say="“What makes 10 with 6?”",
        ell="Frame: “6 and ___ make 10.”", tier2="Fill a ten frame with 6 counters; count the empty boxes.",
        watch="Writing 16 (added 10 and 6). Response: “The whole is 10. 6 is a part. Find the other part.”",
        stuck="Gate: if bonds to 10 are shaky, practice them on one ten frame before the lesson."),
    _gd(intro="In this problem we find the whole from 2 parts.",
        steps=["Point to the parts: 8 and 2.", "Put them together: 8 + 2.", "Write the whole: 10."],
        tools=[T_PW("?", [8, 2]), {"k": "counters", "n": 10, "rows": 5}],
        point="The parts make the whole.", say="“The parts are 8 and 2. What is the whole?”",
        ell="Point and say: “whole” (top), “part” (bottom).", tier2="Build 8 red and 2 yellow counters; count all.",
        watch="Writing 6 (subtracted). Response: “The whole is all of it. Put the parts together.”"),
    _gd(intro="In this problem we take a part away from the whole.",
        steps=["Start at the whole: 10.", "Take away 7.", "Count what is left: 3."],
        tools=[{"k": "tenframe", "count": 10}, T_PW(10, [7, "?"])],
        point="whole − part = part.", say="“10 take away 7 leaves ...?”",
        ell="Frame: “10 take away 7 is ___.”", tier2="Cover 7 counters on a full ten frame; count the rest.",
        watch="Writing 17. Response: “Subtract means take away. Is the answer more or less than 10?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, part, fact family.",
    steps=["Point to the ten frames: 8 red, 6 yellow.", "Say: “The whole is 14. The parts are 8 and 6.”", "Read the rule together."],
    tools=[T_TF(8, 6), T_PW(14, [8, 6])],
    point="The same 3 numbers give 4 facts because the parts always make the same whole, in either order.",
    ell="Pre-teach 3 words: whole, part, fact family. Gesture: hands apart for parts, hands together for the whole.",
    student="“The whole is ___. The parts are ___ and ___.” Rehearse: choral, partner, on your own.",
    tier2="Build it first with counters on a part-whole mat, then write.",
    watch="Calling the biggest number a part. Response: “The whole is all of it. Is it the top circle?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write 4 facts from one picture.",
        steps=["Count 8 red and 6 yellow: the parts.", "Count all: the whole is 14.", "Write 8 + 6 and 6 + 8.", "Write 14 − 6 and 14 − 8: the whole first."],
        tools=[T_TF(8, 6), T_PW(14, [8, 6])],
        point="Add facts in either order. Subtract facts start with the whole.",
        say="“8 + 6 = 14 and 6 + 8 = 14: the same parts, the same whole. 14 − 6 = 8: I take the yellow away.”",
        student="“part + part = whole. whole − part = part.”",
        ell="Color-code: say “whole” and point to 14 each time it comes first.",
        tier2="Cover the 6 yellow with a hand to show 14 − 6 = 8.",
        watch="Writing 6 − 14. Response: “Can we take 14 from 6? Start with the whole.”"),
    _gd(intro="In this problem we check Reem's facts with the model.",
        steps=["Find the whole: 9. The parts: 3 and 6.", "Read each fact.", "Ask: “Do the parts make the whole?”", "Cross out 3 + 9 = 6 and 6 − 3 = 9."],
        tools=[T_PW(9, [3, 6]), {"k": "counters", "n": 9, "rows": 9}],
        point="Every fact must match the model: parts add to the whole, subtraction starts at the whole.",
        say="“3 + 9 = 6? 3 and 9 make 12, not 6. Cross it out.”",
        student="“Reem is wrong. The whole comes first: 9 − 3 = 6.”",
        ell="Frame: “This fact is right / wrong because ___.”",
        tier2="Build 9 counters; act out each fact.",
        watch="Thinking 6 − 3 = 9 is right because 6, 3, 9 are all there. Response: “Start with 6 counters. Take 3. Do you get 9?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find a bond to 20 on 2 ten frames.",
        steps=["Count 13 red and 7 yellow.", "Both frames are full: the whole is 20.", "Write 13 + 7 = 20.", "Write 20 − 7 = 13."],
        tools=[T_TF(13, 7), {"k": "rekenrek", "beads": 20, "show": 13}],
        point="2 full ten frames show 20, so 13 and 7 is a bond to 20.",
        say="“Both frames are full. How many is that?”", student="“13 and 7 make 20.”",
        ell="Frame: “___ and ___ make 20.”", tier2="Slide 13 beads on a rekenrek, then 7 more.",
        watch="Counting every counter from 1. Response: “1 full frame is 10. Count on from 10.”"),
    _gd(intro="In this problem we use 4 + 6 = 10 to find 14 + 6.",
        steps=["Read 4 + 6 = 10.", "14 is 10 more than 4.", "So 14 + 6 is 10 more than 10: 20."],
        tools=[T_TF(14, 6), {"k": "rekenrek", "beads": 20, "show": 14}],
        point="A bond to 10 gives a bond to 20: add 10 to one part and to the whole.",
        say="“4 + 6 = 10. 1 more ten: 14 + 6 = 20.”", student="“I know 4 + 6, so I know 14 + 6.”",
        ell="Frame: “4 + 6 = 10, so 14 + 6 = ___.”", tier2="Show 1 full frame and 4, then add 6.",
        watch="Writing 16 (10 added to both parts). Response: “Add 10 to one part only: 4 became 14. 6 stays 6.”"),
    _gd(intro="In this problem we write all 4 facts for 12, 7 and 5.",
        steps=["Find the whole: 12.", "Write 7 + 5 and 5 + 7.", "Write 12 − 5 and 12 − 7."],
        tools=[T_PW(12, [7, 5]), T_TF(7, 5)],
        point="3 numbers, 4 facts.", say="“Which number is the whole?”",
        student="“The whole is 12. The parts are 7 and 5.”",
        ell="Partners: A says the stem, B writes one fact; swap.", tier2="Reveal one line at a time; add facts first.",
        watch="Writing 7 − 5 = 12. Response: “Point to the whole. The whole starts every subtract fact.”"),
    _gd(intro="In this problem we use a bar model for a class.",
        steps=["Parts: 6 girls, 9 boys.", "The whole is missing: add 6 + 9.", "Then write 15 − 9 = 6."],
        tools=[T_BAR("?", [6, 9]), T_PW("?", [6, 9])],
        point="A bar model shows the same whole and parts as a part-whole model.",
        say="“The top bar is the whole. The bottom bars are the parts.”", student="“There are 15 children.”",
        ell="Pre-teach “girls”, “boys”, “children” (all of them).", tier2="Make the bars with cubes: 6 and 9.",
        watch="Writing 9 − 6 = 3. Response: “15 is the whole. Start with 15.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find a bond to 20.",
        steps=["Count 16 red and 4 yellow.", "Both frames are full: 20.", "Write 20 twice: either order."],
        tools=[T_TF(16, 4), {"k": "rekenrek", "beads": 20, "show": 16}],
        point="★ Add in either order: the whole stays 20.", tell="“Both frames are full. What is the whole?”",
        ell="Frame: “16 and 4 make ___.”", tier2="Count on from 16: 17, 18, 19, 20.",
        watch="Writing 19 (missed one counter). Response: “Are both frames full? Then it is 20.”"),
    _gd(intro="In this problem we add and subtract with 11, 5 and 6.",
        steps=["The whole is 11. The parts are 5 and 6.", "5 + 6 = 11.", "11 − 6 = 5: the whole first."],
        tools=[T_PW(11, [5, 6]), T_TF(5, 6)],
        point="★ The model gives both facts.", tell="“Look at the top circle. That is the whole.”",
        ell="Frame: “The whole is ___.”", tier2="Build 11 counters; cover 6.",
        watch="11 − 6 = 17. Response: “Take away makes it smaller. Start at 11, take 6.”"),
    _gd(intro="In this problem we finish a fact family for 2, 15 and 17.",
        steps=["Find the whole: 17.", "2 + 15 = 17.", "17 − 15 = 2 and 17 − 2 = 15."],
        tools=[T_PW(17, [2, 15]), {"k": "rekenrek", "beads": 20, "show": 15}],
        point="★ No picture: find the whole first.", tell="“The biggest number is the whole. It starts each subtract fact.”",
        ell="Point to 17: “whole”.", tier2="Draw a part-whole model first: 17 on top.",
        watch="17 − 15 = 15. Response: “Take 15 away. How many are left?”"),
    _gd(intro="In this problem we check Faisal's fact.",
        steps=["The whole is 17.", "Can we start with 2 and take 17? No.", "Circle No. Write 17 − 2 = 15."],
        tools=[T_PW(17, [2, 15]), {"k": "counters", "n": 17, "rows": 10}],
        point="★★ Subtraction does not go in either order: the whole comes first.",
        tell="“Look out: which number must come first when we subtract?”",
        ell="Frame: “Faisal is wrong. The whole comes first.”", tier2="Give 2 counters. Ask: “Can you take 17 away?”",
        watch="Circling Yes because the numbers are in the family. Response: “Act it out: 2 take away 17. Can you?”",
        reveals="Knows subtraction is not like addition: the order matters."),
    _gd(intro="In this problem we find 2 wrong facts.",
        steps=["Find the whole: 10.", "Check each fact: do the parts make the whole?", "Check: does the subtract fact start at 10?", "Cross out 7 − 3 = 10 and 3 − 10 = 7."],
        tools=[T_PW(10, [3, 7]), {"k": "tenframe", "count": 3, "count2": 7}],
        point="★★ 10 = 7 + 3 is right: = means “the same as”, the whole can be on either side.",
        tell="“Look out: the = can come first. 10 = 7 + 3 is still right.”",
        ell="Read = as “is the same as”.", tier2="Show 3 red and 7 yellow on one ten frame; test each fact.",
        watch="Crossing out 10 = 7 + 3. Response: “Is 10 the same as 7 and 3? Yes. It is right.”"),
    _gd(intro="In this problem we use 3 + 7 = 10 for a bond to 20.",
        steps=["Read 3 + 7 = 10.", "13 is 10 more than 3: 13 + 7 = 20.", "Then 20 − 7 = 13."],
        tools=[T_TF(13, 7), {"k": "rekenrek", "beads": 20, "show": 13}],
        point="★★ Add 10 to one part, and the whole goes up by 10.", tell="“Use the first fact. Add 10 to one part only.”",
        ell="Frame: “3 + 7 = 10, so 13 + 7 = ___.”", tier2="Show 1 full ten frame and 3, then 7 more.",
        watch="Writing 30. Response: “Only one part got 10 more. So the whole gets 10 more: 20.”"),
    _gd(intro="In this problem we choose 3 cards that make an add fact.",
        steps=["Pick 2 cards. Add them.", "Is the total a card? Then it works.", "Try 5 + 2 = 7, or 7 + 6 = 13."],
        tools=[T_PW("?", [5, 2]), T_PW("?", [7, 6])],
        point="★★★ The 3 numbers of a fact family: 2 parts and their whole.",
        tell="“Test it: do the 2 parts make the third card?”",
        ell="Frame: “___ and ___ make ___.”", tier2="Give the 5 cards to move; try pairs with counters.",
        watch="Using a number not on the cards. Response: “Only use these 5 numbers.”",
        reveals="Sees 3 numbers as parts and a whole. Skip if overloaded."),
    _gd(intro="In this problem we write a fact family from a bar model.",
        steps=["The whole is 18. The parts are 11 and 7.", "Write 2 add facts.", "Write 2 subtract facts: 18 first."],
        tools=[T_BAR(18, [11, 7]), T_PW(18, [11, 7])],
        point="★★★ The bar model and the part-whole model show the same family.",
        tell="“The top bar is the whole. Use it in both subtract facts.”",
        ell="Frame: “The whole is ___. The parts are ___ and ___.”", tier2="Copy the numbers into a part-whole model first.",
        watch="Writing 11 − 7 = 4. Response: “Is 11 the whole? Find the top bar.”", stuck="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write the fact family for 9, 8 and 17.",
        steps=["Find the whole: 17.", "Write 2 add facts.", "Write 2 subtract facts: 17 first."],
        tools=[T_PW(17, [9, 8]), T_TF(9, 8)],
        point="Builds all 4 facts from 3 numbers.", ell="Read the numbers aloud first.",
        tier2="Allow the part-whole mat and counters.",
        watch="Only 2 facts, or 8 − 17. Note it; do not correct during the exit ticket.",
        reveals="All 4 facts, the whole first in each subtract fact."),
    _gd(intro="In this problem we find a missing part.",
        steps=["The whole is 15. One part is 13.", "13 + 2 = 15.", "15 − 2 = 13."],
        tools=[T_PW(15, [13, "?"]), T_TF(13, 2)],
        point="Finds a missing part in a family.", ell="Read the facts aloud.",
        tier2="Count on from 13 to 15 on a number track.",
        watch="Writing 28. Note it for tomorrow.", reveals="2 and 2: sees both facts in one family."),
]): p["guide"] = g

L["student_intro"] = "In this lesson we will write the 4 facts in a fact family."

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def FF(w, a, b, sub=True):
    """support card for one family: a + b = w, built with 2 colors of counters on 2 ten frames, then a part-whole model."""
    c = [f"Put {a} red counters on 2 ten frames, then {b} yellow.", f"Count all: {w}. That is the whole."]
    if sub: c.append(f"Take the {b} yellow away: {a} are left. So {w} − {b} = {a}.")
    return S(c, [f"Draw a part-whole model: {w} on top, {a} and {b} below.", "Point: part + part = whole.", "Point: whole − part = part."],
             f"“The parts are {a} and {b}. Together they make {w}. If we take one part away, the other part is left.”",
             [T_TF(a, b), T_PW(w, [a, b])])


SUP = {
    "prereq": [
        S(["Put 6 counters in a ten frame.", "Count the empty boxes: 4.", "6 and 4 fill the frame: 10."], ["Draw 10 boxes. Color 6.", "Count the white boxes."], "“The empty boxes are the missing part.”",
          [{"k": "tenframe", "count": 6}, T_PW(10, [6, "?"])]),
        S(["Put 8 red and 2 yellow counters on a part-whole mat.", "Push them together into the top circle.", "Count: 10."], ["Draw 8 dots and 2 dots.", "Ring them all: 10."], "“The parts together make the whole.”",
          [T_PW("?", [8, 2]), T_TF(8, 2)]),
        S(["Fill a ten frame: 10.", "Take away 7.", "Count what is left: 3."], ["Draw 10 dots. Cross out 7.", "Count the rest."], "“10 is the whole. Take a part away: the other part is left.”",
          [{"k": "tenframe", "count": 10}, T_PW(10, [7, "?"])]),
    ],
    "ido": [FF(14, 8, 6),
            S(["Make 9 with 3 red and 6 yellow counters.", "Act out each fact: can 3 and 9 make 6? No.", "Start with 6, take 3: is 9 left? No."], ["Draw a part-whole model: 9 on top, 3 and 6 below.", "Tick a fact if it matches the model."],
              "“Each fact must match the model: parts make the whole; take away starts at the whole.”", [T_PW(9, [3, 6]), T_TF(3, 6)])],
    "wedo": [FF(20, 13, 7),
             S(["Show 4 red and 6 yellow on 1 ten frame: 10.", "Put a full ten frame in front of the 4: now 14 and 6.", "Both frames are full: 20."], ["Draw 4 + 6 = 10 as a bar.", "Add a 10 to the 4: 14 + 6 = 20."],
               "“10 more in one part makes 10 more in the whole.”", [T_TF(14, 6), {"k": "rekenrek", "beads": 20, "show": 14}]),
             FF(12, 7, 5),
             S(["Make a cube tower of 6 (girls) and a tower of 9 (boys).", "Join them: 15 children.", "Take the 9 off: 6 left."], ["Draw the bar model: 6 and 9 under a whole bar.", "Write 15 in the whole bar."],
               "“The whole is missing, so we add the parts.”", [T_BAR("?", [6, 9]), T_PW("?", [6, 9])])],
    "youdo": [FF(20, 16, 4, False), FF(11, 5, 6), FF(17, 15, 2),
              S(["Give 2 counters. Ask: can you take 17 away? No.", "Give 17 counters. Take 2 away: 15 left."], ["Draw 17 on top of a part-whole model.", "Subtract from the top number."],
                "“We can only take a part away from the whole. The whole comes first.”", [T_PW(17, [2, 15]), {"k": "counters", "n": 17, "rows": 10}]),
              S(["Put 3 red and 7 yellow in a ten frame.", "Test each fact with the counters.", "10 = 7 + 3 works: = means “the same as”."], ["Draw the part-whole model: 10, 3, 7.", "Cross out facts that do not match."],
                "“10 is the same as 7 and 3, so 10 = 7 + 3 is right.”", [T_PW(10, [3, 7]), T_TF(3, 7)]),
              S(["Show 3 red and 7 yellow on 1 frame: 10.", "Add a full ten frame to the 3: 13 + 7 = 20.", "Take the 7 away: 13 left."], ["Draw 3 + 7 = 10 as a bar.", "Make the 3 into 13: the whole is 20."],
                "“10 more in one part makes 10 more in the whole.”", [T_TF(13, 7), {"k": "rekenrek", "beads": 20, "show": 13}]),
              S(["Make each card with cubes.", "Join 2 towers. Is it as tall as a third card?", "5 and 2 make 7; 7 and 6 make 13."], ["Draw a part-whole model.", "Put 2 cards as parts, the third as the whole."],
                "“3 numbers in a family: 2 parts and the whole.”", [T_PW(7, [5, 2]), T_PW(13, [7, 6])]),
              FF(18, 11, 7)],
    "exit": [FF(17, 9, 8),
             S(["Put 13 counters on 2 ten frames.", "Add counters until there are 15: 2.", "Take the 2 away: 13."], ["Draw a number line 13 to 15.", "Jump 2 to 15. Jump back 2 to 13."],
               "“13 and 2 make 15, so 15 − 2 = 13.”", [T_PW(15, [13, "?"]), {"k": "numberline", "from": 10, "to": 20, "jumps": [[13, 15, "+2"]]}])],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "5 more is 20."], point="Counting in 5s adds 5 each time: the ones digit goes 5, 0, 5, 0.",
        ell="Count aloud together with a clap on each number.", tier2="Show 5 fingers for each count.", watch="Writing 16. Response: “Count 5 more.”",
        tools=[{"k": "numbertrack", "from": 5, "to": 20, "hide": [20], "marker": 5}],
        support=dict(concrete=["Hold up hands: 5 fingers for each count.", "Count the hands: 5, 10, 15, 20."], visual=["Draw a number line in 5s.", "Jump 5 from 15: 20."],
                     say="“Each hand is 5 more.”", tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[15, 20, "+5"]]}, {"k": "hundred", "multiples": 5}])),
    _gd(intro="In this box we compare 47 and 74.", steps=["Look at the tens.", "47 has 4 tens. 74 has 7 tens.", "Circle 74."], point="Compare the tens first: 7 tens is more than 4 tens.",
        ell="Frame: “74 is greater than 47.”", tier2="Build both with rods and cubes.", watch="Circling 47 because 7 is big. Response: “Look at the tens first.”",
        tools=[{"k": "compare", "a": 47, "b": 74}],
        support=dict(concrete=["Build 47: 4 rods, 7 cubes. Build 74: 7 rods, 4 cubes.", "Line up the rods: 7 rods is longer."], visual=["Mark 47 and 74 on a 0 to 100 line.", "The one further right is greater."],
                     say="“More tens means a greater number.”", tools=[{"k": "compare", "a": 47, "b": 74}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [47, 74]}])),
    _gd(intro="In this box we count the sides of a triangle.", steps=["Put a finger on one side.", "Go round: 1, 2, 3.", "Write 3."], point="A side is a straight edge; a triangle has 3.",
        ell="Frame: “A triangle has 3 sides.”", tier2="Trace each side of a triangle tile.", watch="Counting a side twice. Response: “Stop at your start.”",
        tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}],
        support=dict(concrete=["Hold a triangle tile.", "Run a finger along each side: 1, 2, 3."], visual=["Tick each side of the drawing.", "Count the ticks."],
                     say="“Tri means 3: 3 sides.”", tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "Count on the ones to 25.", "Write 25."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 5 ones is 25.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 5}],
        support=dict(concrete=["Take 2 ten rods and 5 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 2 sticks and 5 dots.", "Count 10, 20, then the dots."],
                     say="“2 tens and 5 ones is 25.”", tools=[{"k": "bundles", "tens": 2, "ones": 5}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "numbertrack", "from": 5, "to": 20, "hide": [20], "marker": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[15, 20, "+5"]]}, {"k": "hundred", "multiples": 5}],
        [{"k": "compare", "a": 47, "b": 74}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [47, 74]}, {"k": "base10", "a": 47, "b": 74, "op": "show", "cols": ["T", "O"]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 10, "parts": [6, "?"]}, {"k": "tenframe", "count": 6}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole", "hide": "part"}],
        [{"k": "partwhole", "whole": "?", "parts": [8, 2]}, {"k": "tenframe", "count": 8, "count2": 2}, {"k": "partmat", "whole": 10, "parts": [8, 2], "start": "whole"}],
        [{"k": "partwhole", "whole": 10, "parts": [7, "?"]}, {"k": "tenframe", "count": 10}, {"k": "partmat", "whole": 10, "parts": [7, 3], "start": "whole"}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 14, "parts": [8, 6]}, {"k": "tenframe", "count": 8, "count2": 6}, {"k": "partmat", "whole": 14, "parts": [8, 6], "start": "whole"}],
        [{"k": "partwhole", "whole": 9, "parts": [3, 6]}, {"k": "tenframe", "count": 3, "count2": 6}, {"k": "partmat", "whole": 9, "parts": [3, 6], "start": "whole"}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 20, "parts": [13, 7]}, {"k": "tenframe", "count": 13, "count2": 7}, {"k": "partmat", "whole": 20, "parts": [13, 7], "start": "whole"}],
        [{"k": "partwhole", "whole": 20, "parts": [14, 6]}, {"k": "tenframe", "count": 14, "count2": 6}, {"k": "partmat", "whole": 20, "parts": [14, 6], "start": "parts"}],
        [{"k": "partwhole", "whole": 12, "parts": [7, 5]}, {"k": "tenframe", "count": 7, "count2": 5}, {"k": "partmat", "whole": 12, "parts": [7, 5], "start": "whole"}],
        [{"k": "partwhole", "whole": "?", "parts": [6, 9]}, {"k": "tenframe", "count": 6, "count2": 9, "frames": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9]}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 20, "parts": [16, 4]}, {"k": "tenframe", "count": 16, "count2": 4}, {"k": "partmat", "whole": 20, "parts": [16, 4], "start": "whole"}],
        [{"k": "partwhole", "whole": 11, "parts": [5, 6]}, {"k": "tenframe", "count": 5, "count2": 6}, {"k": "partmat", "whole": 11, "parts": [5, 6], "start": "whole"}],
        [{"k": "partwhole", "whole": 17, "parts": [2, 15]}, {"k": "tenframe", "count": 15, "count2": 2}, {"k": "partmat", "whole": 17, "parts": [2, 15], "start": "whole"}],
        [{"k": "partwhole", "whole": 17, "parts": [2, 15]}, {"k": "tenframe", "count": 2, "count2": 15, "frames": 2}, {"k": "partmat", "whole": 17, "parts": [2, 15], "start": "whole"}],
        [{"k": "partwhole", "whole": 10, "parts": [3, 7]}, {"k": "tenframe", "count": 3, "count2": 7}, {"k": "partmat", "whole": 10, "parts": [3, 7], "start": "whole"}],
        [{"k": "partwhole", "whole": 20, "parts": [13, 7]}, {"k": "tenframe", "count": 13, "count2": 7}, {"k": "partmat", "whole": 20, "parts": [13, 7], "start": "parts"}],
        [{"k": "partwhole", "whole": "?", "parts": [5, 2]}, {"k": "tenframe", "count": 5, "count2": 2}, {"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [11, 7]}, {"k": "partwhole", "whole": 18, "parts": [11, 7]}, {"k": "tenframe", "count": 11, "count2": 7}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 17, "parts": [9, 8]}, {"k": "tenframe", "count": 9, "count2": 8}, {"k": "partmat", "whole": 17, "parts": [9, 8], "start": "whole"}],
        [{"k": "partwhole", "whole": 15, "parts": [13, "?"]}, {"k": "tenframe", "count": 13, "count2": 2}, {"k": "partmat", "whole": 15, "parts": [13, 2], "start": "whole", "hide": "part"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[15, 20, "+5"]]}, {"k": "numberline", "from": 5, "to": 20, "marks": [5, 20]}),
        ({"k": "base10", "a": 47, "b": 74, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 47, "b": 74}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, "?"]}),
        ({"k": "partmat", "whole": 10, "parts": [8, 2], "start": "whole"}, {"k": "dotcards", "n": 10, "layout": "scatter"}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 8, "count2": 6}, {"k": "partwhole", "whole": 14, "parts": [8, 6]}),
        ({"k": "counters", "n": 9, "rows": 9}, {"k": "partwhole", "whole": 9, "parts": [3, 6]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 13, "count2": 7}, {"k": "partwhole", "whole": 20, "parts": [13, 7]}),
        ({"k": "tenframe", "count": 14, "count2": 6}, {"k": "rekenrek", "beads": 20, "show": 14}),
        ({"k": "tenframe", "count": 7, "count2": 5}, {"k": "partwhole", "whole": 12, "parts": [7, 5]}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 16, "count2": 4}, {"k": "partwhole", "whole": 20, "parts": [16, 4]}),
        ({"k": "tenframe", "count": 5, "count2": 6}, {"k": "partwhole", "whole": 11, "parts": [5, 6]}),
        ({"k": "tenframe", "count": 15, "count2": 2}, {"k": "partwhole", "whole": 17, "parts": [15, 2]}),
        ({"k": "counters", "n": 17, "rows": 10}, {"k": "partwhole", "whole": 17, "parts": [2, 15]}),
        ({"k": "tenframe", "count": 3, "count2": 7}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
        ({"k": "tenframe", "count": 13, "count2": 7}, {"k": "rekenrek", "beads": 20, "show": 13}),
        ({"k": "cube", "towers": [5, 2]}, {"k": "partwhole", "whole": 7, "parts": [5, 2]}),
        ({"k": "tenframe", "count": 11, "count2": 7}, {"k": "partwhole", "whole": 18, "parts": [11, 7]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 9, "count2": 8}, {"k": "partwhole", "whole": 17, "parts": [9, 8]}),
        ({"k": "tenframe", "count": 13, "count2": 2}, {"k": "numberline", "from": 10, "to": 20, "jumps": [[13, 15, "+2"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numbertrack', 'from': 5, 'to': 20, 'hide': [20], 'marker': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[47, 74], answer=74, correct_when='Points to or taps 74: 74', tool={'k': 'compare', 'a': 47, 'b': 74}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'partwhole', 'whole': '?', 'parts': [8, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 7 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 10, 'parts': [7, '?']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '8 + 6 = ___ 6 + 8 = ...', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': '8 + 6 = 14 6 + 8 = ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': '14 − 6 = ___ 14 − 8 = ...', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '14 − 6 = 8 14 − 8 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 14, 14, 8 and 6 (or holds up the cards): 14 · 14 · 8 · 6', tool={'k': 'partwhole', 'whole': 14, 'parts': [8, 6]}),
        dict(mode='tap', card='word', prompt='Point to the 2 wrong facts for 3, 6 and 9.', choices=['3 + 6 = 9', '3 + 9 = 6', '9 − 3 = 6', '6 − 3 = 9'], answers=['3 + 9 = 6', '6 − 3 = 9'], correct_when='Points to 3 + 9 = 6 and 6 − 3 = 9: cross them out', tool={'k': 'partwhole', 'whole': 9, 'parts': [3, 6]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '13 + 7 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 − 7 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 20 and 13 (or holds up the cards): 20 · 13', tool={'k': 'partwhole', 'whole': 20, 'parts': [13, 7]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': 20, 'parts': [14, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '7 + ___ = 12 5 + ... = 12.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '7 + 5 = 12 5 + ___ = 12.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '12 − 7 = ___ 12 − 5 = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '12 − 7 = 5 12 − 5 = ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 5, 7, 5 and 7 (or holds up the cards): 5 · 7 · 5 · 7', tool={'k': 'partwhole', 'whole': 12, 'parts': [7, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 + 9 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '15 − 9 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 15 and 6 (or holds up the cards): 15 · 6', tool={'k': 'partwhole', 'whole': '?', 'parts': [6, 9]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '16 + 4 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '4 + 16 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 20 and 20 (or holds up the cards): 20 · 20', tool={'k': 'partwhole', 'whole': 20, 'parts': [16, 4]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + 6 = ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': '11 − 6 = ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 11 and 5 (or holds up the cards): 11 · 5', tool={'k': 'partwhole', 'whole': 11, 'parts': [5, 6]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 15 = ___.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}, {'prompt': '17 − 15 = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '17 − 2 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 17, 2 and 15 (or holds up the cards): 17 · 2 · 15', tool={'k': 'partwhole', 'whole': 17, 'parts': [2, 15]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 17 − 2 = 15 (the whole comes first).', tool={'k': 'partwhole', 'whole': 17, 'parts': [2, 15]}),
        dict(mode='tap', card='word', prompt='Point to the 2 wrong facts for 3, 7 and 10.', choices=['3 + 7 = 10', '10 = 7 + 3', '7 − 3 = 10', '3 − 10 = 7'], answers=['7 − 3 = 10', '3 − 10 = 7'], correct_when='Points to 7 − 3 = 10 and 3 − 10 = 7: cross them out', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, 7]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '13 + 7 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 − 7 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 20 and 13 (or holds up the cards): 20 · 13', tool={'k': 'partwhole', 'whole': 20, 'parts': [13, 7]}),
        dict(mode='build', prompt='Use 3 of the cards 5, 2, 7, 13 and 6: make an add fact on the part-whole model.', correct_when='Builds it: 5 + 2 = 7, 2 + 5 = 7, 7 + 6 = 13 or 6 + 7 = 13', tool={'k': 'partwhole', 'whole': '?', 'parts': ['?', '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '11 + ___ = 18 7 + ... = 18.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '11 + 7 = 18 7 + ___ = 18.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': '18 − 11 = ___ 18 − 7 = ...', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '18 − 11 = 7 18 − 7 = ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 7, 11, 7 and 11 (or holds up the cards): 7 · 11 · 7 · 11', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 18, 'parts': [11, 7]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '9 + ___ = 17 8 + ... = 17.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '9 + 8 = 17 8 + ___ = 17.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '17 − 9 = ___ 17 − 8 = ...', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '17 − 9 = 8 17 − 8 = ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 9 + 8 = 17 · 8 + 9 = 17 · 17 − 9 = 8 · 17 − 8 = 9 (or holds up the cards): 9 + 8 = 17 · 8 + 9 = 17 · 17 ...', tool={'k': 'partwhole', 'whole': 17, 'parts': [9, 8]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '13 + ___ = 15.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '15 − ___ = 13.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 2 and 2 (or holds up the cards): 2 · 2', tool={'k': 'partwhole', 'whole': 15, 'parts': [13, '?']}),
    ],
})
