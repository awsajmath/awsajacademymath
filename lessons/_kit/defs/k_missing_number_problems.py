"""Kindergarten · Missing number problems.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 10 teaching slides, worksheet, TA pre-teach,
true or false, answers and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: numbers
within 10. Pictures are our own: part-whole models with counters, First, Then, Now rows, 0 to 10 number lines with
jumps and thought clouds. Year build yb01."""
import svg
from lessons import BOX, _gd
from defs._k_w09 import tfn, trk
from defs._k_w11 import pwc, crow
from defs._k_w13 import nline, think, RED
from defs.k_number_bonds_to_10 import wtowers
from defs.k_number_bonds_to_10 import wlines
from defs._yb01 import (warrow, w4, wcount, wtrack, wtens, take_row, plain_row, nl10, vis, big, fr, choices, TF, beside, MINUS)

M = MINUS


def eq(t):
    """a number sentence: [] is a box."""
    return fr(t.replace("[]", "{B}").replace("-", M))


T = dict(cell=62, h=58, fs=27)
# QA g6: Check B as one picture (the given fact over the one to complete), so the check row stays on page 1
FACTS = svg._svg(200, 130, '<text x="10" y="46" font-family="Andika, sans-serif" font-size="40">9 − 4 = 5</text>'
                 '<text x="10" y="112" font-family="Andika, sans-serif" font-size="40">9 − 5 =</text>'
                 '<rect x="138" y="72" width="56" height="52" fill="white" stroke="#222" stroke-width="2.5"/>').replace('<svg ', '<svg data-write="1" ', 1)
STEM = "If ___ is the whole and ___ is a part, then the other part must be ___."

W4, WARM = w4([
    wcount(8),
    dict(q=f'Circle the <b>longer</b> line.{vis(wlines(210, 120))}', a="the top line", slide="Circle the longer line.", strand="Length", when="last term"),
    wtrack("Count in 10s.", [40, 50, 60, None], 70),
    warrow(90),
])

L = dict(
    id="K_Missing_number_problems", warm_h=30, check_h=48,
    tools=["partwhole", "numberline", "counters", "tenframe"],
    grade="Kindergarten",
    title="Missing number problems",
    ican="I can find the missing number in a number sentence.",
    ccss="K.OA.A.1, 1.OA.D.8",
    wrm="WRM Year 1 · Spring Block 2 · Step 10",
    warm_domains=["Counting", "Length", "Count in 10s", "Number line"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Write 1 less than 6.{vis(crow(6, r=12, gap=28))}{big("{B}")}', a="5", slide="Find 1 less than 6."),
        dict(q=f'Count them all.{vis(crow(4, 2, r=13, gap=30, split=True))}{big("{B}")}', a="6", slide="4 red and 2 yellow. How many in all?"),
        dict(q=f'The parts are 3 and 4. Circle the whole.{choices([3, 7, 4])}', a="7", slide="The parts are 3 and 4. Circle the whole: 3, 7 or 4."),
    ],
    intro=dict(
        vocab=[("missing number", "the number in the box"), ("part", "some of it"), ("whole", "all of it")],
        svg=pwc(7, 4, 0, r=64),
        rule="The box is a part or the whole. Find the whole first. Then find the missing part.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="8 birds. Some fly away. Now there are 6. Find how many flew away.", svg=take_row(8, 2, "bird", s=50, gap=8),
             work=eq("8 - [] = 6"), a="2. 8 − 2 = 6",
             notes="The whole is 8. 6 are left: a part. The other part flew away: 2."),
        dict(prompt="Complete the part-whole model and the sentence.", svg=pwc(6, 4, 0),
             work=eq("4 + [] = 6"), a="2. 4 + 2 = 6",
             notes="The whole is 6. One part is 4. Draw counters to 6: 2 more."),
        dict(prompt="Use the number line. Find the missing number.", svg=nline(start=3, jumps=[(6, RED)], circles=(3, 9), unit=52, fs=28),
             work=eq("3 + [] = 9"), a="6. 3 + 6 = 9",
             notes="Start on 3. Count the jumps to 9: 6."),
    ],
    wedo=[
        dict(prompt="3 frogs. Some more jump in. Now there are 8. Find how many jumped in.", svg=plain_row(3, "frog", s=60),
             work=eq("3 + [] = 8"), a="5. 3 + 5 = 8",
             notes="The whole is 8. 3 were there first. Count on from 3 to 8: 5 jumped in."),
        dict(prompt="Complete the part-whole model and the sentence.", svg=pwc(9, 0, 5),
             work=eq("[] + 5 = 9"), a="4. 4 + 5 = 9",
             notes="The whole is 9. One part is 5. The other part: 4."),
        dict(prompt="5 + [] = 9. Majid says the missing number is 14. Circle True or False.".replace("[]", "___"), svg=pwc(9, 5, 0),
             work=TF, a="False. A part cannot be bigger than the whole. 5 + 4 = 9",
             notes="Majid added 5 and 9. The box is a part: 4."),
        dict(prompt="Esraa thinks of a number. Find the number.", svg=think("Esraa", "I add 3 to my number.|I get 8.", w=380),
             work=eq("[] + 3 = 8"), a="5. 5 + 3 = 8",
             notes="The whole is 8. 3 is a part. Esraa's number is the other part: 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model and the sentence.", svg=pwc(5, 3, 0),
             work=eq("3 + [] = 5"), a="2. 3 + 2 = 5"),
        dict(stars=1, prompt="Complete the part-whole model and the sentence.", svg=pwc(7, 0, 2),
             work=eq("[] + 2 = 7"), a="5. 5 + 2 = 7"),
        dict(stars=1, prompt="6 apples. Some are eaten. Now there are 4. Find how many were eaten.", svg=take_row(6, 2, "apple", s=50, gap=8),
             work=eq("6 - [] = 4"), a="2. 6 − 2 = 4"),
        dict(stars=2, wide=True, prompt="Use the number line. Find the missing number.", svg=nline(start=4, jumps=[(6, RED)], circles=(4, 10), unit=52, fs=28),
             work=eq("4 + [] = 10"), a="6. 4 + 6 = 10"),
        dict(stars=2, wide=True, prompt="Use the number line. Find the missing number.", svg=nl10(start=10, back=3, rings=(10,)),
             work=eq("10 - [] = 7"), a="3. 10 − 3 = 7"),
        dict(stars=2, wide=True, prompt="Use the number line. Find the missing number.", svg=nl10(),
             work=eq("[] - 2 = 5"), a="7. 7 − 2 = 5"),
        dict(stars=3, prompt="Khadija thinks of a number. Find the number.", svg=think("Khadija", "8 more than|my number is 10."),
             work=eq("[] + 8 = 10"), a="2. 2 + 8 = 10"),
        dict(stars=3, prompt="3 + ___ = 7. Esraa says the missing number is 10. Circle True or False.", svg=pwc(7, 3, 0),
             work=TF + eq("3 + [] = 7"), a="False. 3 + 4 = 7. 10 is bigger than the whole."),
    ],
    exit=[
        dict(wide=True, prompt="Use the number line. Find the missing number.", svg=nl10(),
             work=eq("2 + [] = 9"), a="7. 2 + 7 = 9"),
        dict(wide=True, prompt="9 birds. Some fly away. Now there are 7. Find how many flew away.", svg=plain_row(9, "bird", s=50, gap=8),
             work=eq("9 - [] = 7"), a="2. 9 − 2 = 7"),
    ],
)
L["student_intro"] = "In this lesson we will find the missing number in a number sentence. We find the whole and the parts."

# ---------- Guide D (Y1 Spr B2 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 10 · Missing number problems"
L["guide_url"] = "https://drive.google.com/file/d/1qFXjaiVhWC0cbpgsq7Dd2ykOpUerwtx0/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A missing-number box is a part or the whole: find the whole, then use the parts to find the box, not just add the numbers you can see: “If ___ is the whole and ___ is a part, then the other part must be ___.”</p>
<div class="dnm"><b>Do not miss:</b> ask “Is the box a part or the whole?” A part can never be bigger than the whole.</div>
<h4>Key model</h4><p>Part-whole model with counters, First, Then, Now stories, a 0 to 10 number line.</p>
<h4>Avoid</h4><p>Adding every number in sight (5 + 9 = 14 for 5 + ___ = 9). Kindergarten numbers stay within 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), length (last term), count in 10s (last month), number line to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 less than 6 is 5.</li><li>Add 2 groups: 4 and 2 make 6.</li><li>Circle the whole: 3 and 4 make 7.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot find the whole from 2 parts, stay with part-whole counters before any boxes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>missing number</b> = the number in the box</li><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li></ul>
<h4>Teacher words</h4><ul><li>“Is the box a part or the whole?”</li><li>“What is the whole? What part do we know?”</li><li>“Can a part be bigger than the whole?”</li></ul>
<h4>Routine</h4><p>Find the whole, find the part, say the stem, write the box, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Tell a First, Then, Now story with a missing middle.</li><li>Put the numbers on a part-whole model.</li><li>Say the stem: the other part must be ___.</li><li>Write the box. Check: does the sentence work?</li><li>Use a number line: count the jumps.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds all the numbers:</b> “Is the box a part or the whole? Point to it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A hides some counters from a whole. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Answer bigger than the whole (Majid's 14):</b> “Bigger than the whole? Then it cannot be right.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, part-whole mats and number lines on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: part-whole missing parts. Leave the ★★★ thinking problems until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 + ___ = 9: 7. Shows: finds a missing part by counting on.</li><li>9 − ___ = 7: 2. Shows: a First, Then, Now story to a missing part.</li></ul>
<h4>Show call</h4><p>“6 + ___ = 8. Saad says 14. Do you agree? How do you know?” (No: a part cannot be bigger than the whole. 6 + 2 = 8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If ___ is the whole and ___ is a part, then the other part must be ___.”</p><h4>Support</h4><p>Counters, part-whole mats and number lines on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “This line is longer.”",
    tier2="Touch each counter once; lay a pencil along each line; count in 10s on fingers; count the tens along the line: 10, 20, 30.")
PW = lambda w, a, b, ans=None: dict({"k": "partwhole", "whole": w, "parts": [a, b]}, **({"answer": ans} if ans is not None else {}))
NLF = lambda start, n, ans=None: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [start],
                                   "jumps": [[start + i, start + i + 1, ""] for i in range(n)]}
NLB = lambda start, n: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [start],
                        "jumps": [[start - i, start - i - 1, ""] for i in range(n)]}
CT = lambda n: {"k": "counters", "n": n}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 1 less than 6.", steps=["Count the counters: 6.", "1 less: count back 1.", "Write 5."], tools=[{"k": "numbertrack", "from": 5, "to": 7, "hide": [5]}, {"k": "tenframe", "count": 6}],
        point="1 less is the number before.", ell="Frame: “1 less than 6 is 5.”", tier2="Count back on fingers.",
        watch="Writing 7. Response: “Less means before. Count back.”"),
    _gd(intro="In this problem we count 4 red and 2 yellow.", steps=["Count the red: 4.", "Count on the yellow: 5, 6.", "Write 6."], tools=[PW("?", 4, 2, 6), CT(6)],
        point="Two parts together make the whole.", ell="Frame: “There are 6 in all.”", tier2="Touch each counter once.",
        watch="Writing 4. Response: “Count the yellow too.”"),
    _gd(intro="In this problem the parts are 3 and 4. We circle the whole.", steps=["The parts are 3 and 4.", "Count on from 4: 5, 6, 7.", "The whole is 7: the biggest. Circle 7."], tools=[PW("?", 3, 4, 7)],
        point="The whole is the 2 parts together.", ell="Big circle gesture for “whole”. Frame: “The whole is 7.”", tier2="Build 3 and 4 with counters; push them together.",
        watch="Circling 4 (a part). Response: “The whole is all of it. Put the parts together.”",
        stuck="Gate: if finding the whole is not secure, use part-whole counters before boxes."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: missing number, part, whole.",
                       point="The box is a part or the whole. Find the whole first, then the missing part: the parts together must make the whole.",
                       ell="Pre-teach 3 words. Point to an empty box: “missing number”. Big circle gesture for “whole”.",
                       student="“If ___ is the whole and ___ is a part, then the other part must be ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put the numbers on a part-whole mat with counters, then write the sentence.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 8 birds. Some fly away. 6 are left.",
        steps=["The whole is 8: first.", "Now there are 6: a part.", "8 and 6: the other part is 2.", "Write 2. Check: 8 − 2 = 6."],
        tools=[PW(8, 6, "?", 2), CT(8)],
        point="The birds that flew away are the missing part: the whole minus the part left.", say="“If 8 is the whole and 6 is a part, then the other part must be 2.”", student="“2 flew away.”",
        ell="Act it out: 8 students, 2 walk away.", tier2="8 counters; cover 6; count the rest.",
        watch="Writing 14 (adding 8 and 6). Response: “Is the box a part or the whole?”"),
    _gd(intro="In this problem the whole is 6 and one part is 4.",
        steps=["The whole is 6.", "One part is 4.", "Draw counters: count on from 4 to 6.", "2 more. Write 2."],
        tools=[PW(6, 4, "?", 2), {"k": "tenframe", "count": 4}],
        point="Count on from the part to the whole: the counters we add are the missing part.", say="“4 and how many more make 6?”", student="“The other part must be 2.”",
        ell="Frame: “4 plus 2 is equal to 6.”", tier2="Real counters on the mat.",
        watch="Writing 10. Response: “Is 10 bigger than the whole?”"),
    _gd(intro="In this problem 3 + ___ = 9 on a number line.",
        steps=["Start on 3.", "Count the jumps to 9: 1, 2, 3, 4, 5, 6.", "6 jumps. Write 6.", "Check: 3 + 6 = 9."],
        tools=[NLF(3, 6)],
        point="The jumps from the part to the whole are the missing part.", say="“How many jumps from 3 to 9?”", student="“3 + 6 = 9.”",
        ell="Count the jumps aloud together.", tier2="Hop a counter and count the hops.",
        watch="Writing 9 or 12. Response: “Count the jumps, not the numbers.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 3 frogs. Some more jump in. Now 8.",
        steps=["First 3 frogs: a part.", "Now 8: the whole.", "Count on from 3 to 8: 4, 5, 6, 7, 8.", "That is 5 more. Write 5."],
        tools=[PW(8, 3, "?", 5), {"k": "tenframe", "count": 8}],
        point="The new frogs are the missing part: from 3 to 8.", say="“If 8 is the whole and 3 is a part …”",
        ell="Partners say the stem together.", tier2="Count on from 3 on the ten frame.",
        watch="Writing 11. Response: “Now there are 8. Can a part be 11?”"),
    _gd(intro="In this problem the whole is 9 and one part is 5.",
        steps=["The whole is 9.", "One part is 5.", "5 and ___ make 9: 4.", "Write 4 in the box."],
        tools=[PW(9, "?", 5, 4), CT(9)],
        point="The box comes first, but it is still a part.", say="“Is the box a part or the whole?”",
        ell="Frame: “4 plus 5 is equal to 9.”", tier2="Counters on the model.",
        watch="Writing 14. Response: “The box is a part. 14 is bigger than 9.”"),
    _gd(intro="In this problem Majid says 5 + ___ = 9 is 14.",
        steps=["The whole is 9.", "Can a part be 14? No.", "Circle False.", "Say: “5 and 4 make 9. The part is 4.”"],
        tools=[PW(9, 5, "?", 4)],
        point="A part is never bigger than the whole: check the answer against the whole.", say="“Is 14 bigger than the whole?”",
        ell="Thumbs down for false. Frame: “Majid is wrong. The part is 4.”", tier2="9 counters: can you find 14 in them?",
        watch="Agreeing with Majid. Response: “Majid added the numbers. Is the box the whole?”"),
    _gd(intro="In this problem we find Esraa's number.",
        steps=["Esraa gets 8: the whole.", "3 is a part.", "3 and ___ make 8: 5.", "Esraa's number is 5."],
        tools=[PW(8, "?", 3, 5), CT(8)],
        point="“I get 8” tells us the whole.", say="“What is the whole? What part do we know?”",
        ell="Read the cloud twice. Frame: “Esraa's number is 5.”", tier2="8 counters; take 3; count the rest.",
        watch="Writing 11. Response: “Esraa gets 8. Is 11 the whole?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem the whole is 5 and one part is 3.", point="Find the other part of 5.",
        steps=["The whole is 5.", "One part is 3.", "3 and ___ make 5: 2.", "Draw 2 counters. Write 2."], tools=[PW(5, 3, "?", 2)],
        tell="“The box is a part. It is smaller than 5.”", ell="Frame: “The other part must be 2.”", tier2="Counters on the model.",
        watch="Writing 8. Response: “Is 8 bigger than the whole?”"),
    _gd(intro="In this problem the whole is 7 and one part is 2.", point="The box is the first part.",
        steps=["The whole is 7.", "One part is 2.", "___ and 2 make 7: 5.", "Write 5."], tools=[PW(7, "?", 2, 5)],
        tell="“Find the whole first.”", ell="Frame: “5 plus 2 is equal to 7.”", tier2="7 counters; take 2 away.",
        watch="Writing 9. Response: “The box is a part.”"),
    _gd(intro="In this problem 6 apples. Some are eaten. 4 are left.", point="The eaten apples are the missing part.",
        steps=["The whole is 6.", "4 are left: a part.", "6 and 4: the other part is 2.", "Write 2."], tools=[PW(6, 4, "?", 2), CT(6)],
        tell="“The crossed-out apples were eaten.”", ell="Frame: “2 were eaten.”", tier2="Count the crossed-out apples.",
        watch="Writing 4. Response: “4 are left. How many were eaten?”"),
    _gd(intro="In this problem 4 + ___ = 10 on a number line.", point="★★ Count the jumps from 4 to 10.",
        steps=["Start on 4.", "Count the jumps to 10: 6.", "Write 6.", "Check: 4 + 6 = 10."], tools=[NLF(4, 6)],
        tell="“Count jumps, not numbers.”", ell="Count the jumps aloud.", tier2="Hop a counter along the line.",
        watch="Writing 7 (counting 4). Response: “Do not count where you start.”"),
    _gd(intro="In this problem 10 − ___ = 7 on a number line.", point="★★ The jumps back from 10 to 7 are taken away.",
        steps=["Start on 10.", "Count the jumps back to 7: 3.", "Write 3.", "Check: 10 − 3 = 7."], tools=[NLB(10, 3)],
        tell="“The box is how many jumps.”", ell="Frame: “10 take away 3 is 7.”", tier2="10 counters; take some away to leave 7.",
        watch="Writing 17. Response: “Take away makes fewer. Count the jumps.”"),
    _gd(intro="In this problem ___ − 2 = 5. The box is the whole.", point="★★ The box is the whole: the 2 parts together.",
        steps=["The box is the start: the whole.", "The parts are 2 and 5.", "2 and 5 make 7.", "Write 7. Check: 7 − 2 = 5."], tools=[PW("?", 2, 5, 7), NLB(7, 2)],
        tell="“Here the box is the whole. It is the biggest number.”", ell="Frame: “The whole is 7.”", tier2="Put 2 and 5 counters together.",
        watch="Writing 3. Response: “Is the box a part or the whole?”"),
    _gd(intro="In this problem we find Khadija's number.", point="★★★ “8 more than my number is 10”: 10 is the whole, 8 is a part.", reveals="Reads a missing-number story. Skip if overloaded.",
        steps=["The whole is 10.", "8 is a part.", "8 and ___ make 10: 2.", "Khadija's number is 2."], tools=[PW(10, "?", 8, 2), {"k": "tenframe", "count": 8}],
        tell="“Find the whole first: the biggest number.”", ell="Read the cloud twice. Frame: “Khadija's number is 2.”", tier2="Ten frame: 8 red; how many empty?",
        watch="Writing 18. Response: “Is 18 bigger than the whole?”"),
    _gd(intro="In this problem Esraa says 3 + ___ = 7 is 10.", point="★★★ Check against the whole: 10 is bigger than 7.", reveals="Checks a part against the whole. Skip if overloaded.",
        steps=["The whole is 7.", "10 is bigger than 7. Circle False.", "3 and ___ make 7: 4.", "Write 4."], tools=[PW(7, 3, "?", 4)],
        tell="“A part is never bigger than the whole.”", ell="Frame: “Esraa is wrong. The part is 4.”", tier2="7 counters: take 3, count the rest.",
        watch="Circling True. Response: “Is 10 a part of 7?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem 2 + ___ = 9.", steps=["Start on 2.", "Count on to 9: 7 jumps.", "Write 7."], tools=[NLF(2, 7)],
        point="Find a missing part by counting on.", reveals="7. Students who write 11 added the numbers.", ell="Read the sentence aloud.",
        tier2="Read aloud; allow a number line.", watch="Writing 11. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem 9 birds. Some fly away. 7 are left.", steps=["The whole is 9.", "7 are left.", "The other part is 2. Write 2."], tools=[PW(9, 7, "?", 2)],
        point="A First, Then, Now story to a missing part.", reveals="2. Students who write 16 added; who write 7 copied the part.",
        ell="Read the story aloud.", tier2="Read aloud; allow counters.", watch="Writing 16. Note it for tomorrow."),
]): p["guide"] = g
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
_remove(L, "ido", [1])            # K cap: the part-whole model is shown in Learn and practised in We Do 2
_remove(L, "youdo", [1, 4, 7])    # K cap: a second part-whole, 10 − ___ = 7 and a second true or false (as We Do 3)


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def PART(w, a, b):
    """the missing part b of whole w with known part a, the hands-on and picture way."""
    return S([f"Count {w} counters into the whole of a part-whole mat.", f"Move {a} into one part.", f"Move the rest into the other part. Count them: {b}."],
             [f"Draw the model: {w} on top, {a} below.", f"Draw {w} dots. Cross out {a}. Count the rest: {b}."],
             f"“If {w} is the whole and {a} is a part, then the other part must be {b}.”", [PW(w, a, "?", b), CT(w)])


add_support(L, {
    "prereq": [
        S(["Build a tower of 6 cubes.", "Take 1 cube off.", "Count what is left: 5."], ["Draw a track 4 to 7.", "Ring 6. Hop back 1: 5."], "“1 less is the number before: 5.”",
          [{"k": "numbertrack", "from": 4, "to": 7, "marker": 6}, {"k": "tenframe", "count": 6}]),
        S(["Put 4 red and 2 yellow counters in a row.", "Push them together.", "Count all: 6."], ["Draw 4 dots and 2 dots.", "Count all: 6."], "“4 and 2 make 6 in all.”",
          [PW("?", 4, 2, 6), CT(6)]),
        S(["Put 3 counters and 4 counters on the parts of a mat.", "Push them into the whole.", "Count: 7. 7 is the biggest."], ["Draw the model: 3 and 4 below.", "Write 7 in the whole."],
          "“The whole is all of it: 3 and 4 make 7.”", [PW("?", 3, 4, 7), CT(7)]),
    ],
    "ido": [
        S(["Put 8 counters for the birds.", "Take some away until 6 are left.", "Count the ones you took: 2."], ["Draw 8 birds as dots.", "Cross out dots until 6 are left. Count the crossed ones: 2."],
          "“8 is the whole, 6 are left, so 2 flew away.”", [PW(8, 6, "?", 2), CT(8)]),
        S(["Put a counter on 3 on a floor number line.", "Hop it to 9. Count the hops: 6."], ["Draw a number line 0 to 10.", "Draw jumps from 3 to 9. Count them: 6."],
          "“The jumps from 3 to 9 are the missing part: 6.”", [NLF(3, 6), PW(9, 3, "?", 6)]),
    ],
    "wedo": [
        S(["Put 3 counters for the frogs.", "Add counters one at a time, counting on: 4, 5, 6, 7, 8.", "Count the new counters: 5."], ["Draw 3 dots.", "Draw more dots to 8. Count the new ones: 5."],
          "“3 and 5 more make 8. 5 frogs jumped in.”", [PW(8, 3, "?", 5), {"k": "tenframe", "count": 8}]),
        PART(9, 5, 4),
        S(["Count 9 counters into the whole.", "Move 5 into one part. 4 are left.", "Try to find 14 counters in 9: you can not."], ["Draw 9 dots. Ring 5. Count the rest: 4."],
          "“A part is never bigger than the whole. The part is 4, not 14.”", [PW(9, 5, "?", 4), CT(9)]),
        S(["Count 8 counters: Esraa gets 8.", "Take away the 3 Esraa added.", "Count the rest: 5."], ["Draw 8 dots.", "Cross out 3. Count the rest: 5."],
          "“8 is the whole and 3 is a part, so Esraa's number is 5.”", [PW(8, "?", 3, 5), CT(8)]),
    ],
    "youdo": [
        PART(5, 3, 2),
        S(["Put 6 counters for the apples.", "Take some away until 4 are left.", "Count the ones you took: 2."], ["Draw 6 dots.", "Cross out dots until 4 are left. Count the crossed ones: 2."],
          "“6 is the whole, 4 are left, so 2 were eaten.”", [PW(6, 4, "?", 2), CT(6)]),
        S(["Put a counter on 4 on a floor number line.", "Hop it to 10. Count the hops: 6."], ["Draw a number line 0 to 10.", "Draw jumps from 4 to 10. Count them: 6."],
          "“The jumps from 4 to 10 are the missing part: 6.”", [NLF(4, 6), {"k": "tenframe", "count": 4}]),
        S(["Put 2 counters and 5 counters on the parts of a mat.", "Push them into the whole: 7.", "Take 2 away again: 5 are left."], ["Draw 2 dots and 5 dots.", "Count all: 7. Write 7 − 2 = 5."],
          "“The box is the whole. 2 and 5 make 7.”", [PW("?", 2, 5, 7), NLB(7, 2)]),
        S(["Put 8 counters on a ten frame.", "Fill the frame: count the counters you add.", "2 more make 10."], ["Draw a ten frame with 8 dots.", "Count the empty squares: 2."],
          "“10 is the whole and 8 is a part, so Khadija's number is 2.”", [PW(10, "?", 8, 2), {"k": "tenframe", "count": 8}]),
    ],
    "exit": [
        S(["Put a counter on 2 on a floor number line.", "Hop it to 9. Count the hops: 7."], ["Draw a number line 0 to 10.", "Draw jumps from 2 to 9. Count them: 7."],
          "“The jumps from 2 to 9 are the missing part: 7.”", [NLF(2, 7)]),
        S(["Put 9 counters for the birds.", "Take some away until 7 are left.", "Count the ones you took: 2."], ["Draw 9 dots.", "Cross out dots until 7 are left. Count the crossed ones: 2."],
          "“9 is the whole, 7 are left, so 2 flew away.”", [PW(9, 7, "?", 2), CT(9)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count.", steps=["Touch each one once.", "Say one number for each.", "Write the last number: 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8.”", tier2="Put a counter on each one as you count.",
        watch="Counting one twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters in a line.", "Move each one as you count: 1 to 8."], ["Draw 8 dots.", "Tick each dot as you count."],
                  "“The last number tells how many: 8.”", [{"k": "tenframe", "count": 8}, CT(8)])),
    _gd(intro="In this box we find the longer line.", steps=["Look at the left ends: they line up.", "Look at the right ends.", "Circle the one that goes further."],
        point="When the ends line up, the longer line goes further at the other end.", ell="Frame: “The top line is longer.”",
        tier2="Lay a pencil along each line.", watch="Choosing the lower one. Response: “Look at the ends.”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 9, "color": "red"}, {"name": "bottom line", "len": 5, "color": "blue"}], "unit": "cubes"}],
        support=S(["Cut 2 paper strips like the lines.", "Line up the left ends.", "Touch the end that sticks out: longer."], ["Draw 2 lines from one start line.", "Ring the one that goes further."],
                  "“Line up the ends. The longer one goes further.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 9, "color": "red"}, {"name": "bottom line", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 40, 50, 60.", "Say the next ten.", "Write 70."],
        point="Counting in 10s adds 1 ten each time: 6 tens, then 7 tens.", ell="Frame: “40, 50, 60, 70.”", tier2="Count bundles of 10 straws: 4, 5, 6, 7 bundles.",
        watch="Writing 61. Response: “We count in 10s, not 1s.”", tools=[{"k": "hundred", "multiples": 10, "shade": [40, 50, 60]}],
        support=S(["Lay out 4 bundles of 10 straws: say 40.", "Add a bundle each time: 50, 60.", "Add 1 more bundle: 70."], ["Point down the last column of the hundred square: 40, 50, 60.", "The next one: 70."],
                  "“1 more ten each time: 70.”", [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10}])),
    _gd(intro="In this box we read a number line to 100.", steps=["Find the tens on the line: 10, 20, 30 …", "Find where the arrow points.", "Write 90."],
        point="Each big step on the line is 10. The arrow is on 9 tens: 90.", ell="Frame: “The arrow is on 90.”", tier2="Count the tens along the line with a finger.",
        watch="Writing 9. Response: “Each step is 10. Count in 10s.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [{"at": 90, "show": "?"}]}],
        support=S(["Lay 10 bundles of 10 straws in a line.", "Count in 10s to the 9th bundle: 90."], ["Draw a line with 10 jumps of 10.", "Write 10, 20, 30 … under the jumps to 90."],
                  "“9 jumps of 10 is 90.”", [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [90]}, {"k": "bundles", "tens": 9, "ones": 0}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The missing number is a missing part (or whole) of a part-whole: the part-whole model (or the page's number line) first,
# then the story acted out (planned storymat) or the counters with one part hidden under a cup (planned partmat), then the
# ten frame / number line view of counting on to the whole. Warm-ups: their own skill.
from lessons import set_best, set_support_tools  # noqa: E402
PW = lambda w, a, b, ans: {"k": "partwhole", "whole": w, "parts": [a, b], "answer": ans}
PM = lambda w, a, b, **k: {x: y for x, y in dict({"k": "partmat", "whole": w, "parts": [a, b], "start": "whole", "hide": "part"}, **k).items() if y is not None}
ST = lambda scene, item, start, action, ans: {"k": "storymat", "scene": scene, "item": item, "start": start, "change": "?", "action": action, "show": "sentence", "answer": ans}
NLon = lambda a, b: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [a], "jumps": [[i, i + 1, ""] for i in range(a, b)]}
NLbk = lambda a, b: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [a], "jumps": [[i, i - 1, ""] for i in range(a, b, -1)]}
TF = lambda a, b=None: dict({"k": "tenframe", "count": a}, **({"count2": b} if b else {}))
EB = lambda left, right, ans: dict({"k": "equationbalance", "left": left, "right": right, "show": "cubes"}, **({"answer": ans} if ans is not None else {}))
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "countmat", "n": 8, "kind": "cube", "layout": "line"}, {"k": "fingers", "n": 8}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 9, "color": "red"}, {"name": "bottom line", "len": 5, "color": "blue"}], "unit": "cubes"}, {"k": "matchline", "a": 9, "b": 5, "mode": "lengths"}],
        [{"k": "hundred", "multiples": 10, "shade": [40, 50, 60], "hide": [70]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40, 50, 60, {"at": 70, "show": "?", "answer": 70}]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [{"at": 90, "show": "?", "answer": 90}]}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "hundred", "multiples": 10}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 4, "to": 7, "marker": 6, "hide": [5]}, {"k": "cube", "n": 6}, TF(6)],
        [PW("?", 4, 2, 6), TF(4, 2), {"k": "counters", "n": 6}],
        [PW("?", 3, 4, 7), PM(7, 3, 4, start="parts", hide=None), TF(3, 4)],
    ],
    "ido": [
        [PW(8, 6, "?", 2), ST("tree", "bird", 8, "leave", 2), PM(8, 6, 2)],
        [NLon(3, 9), PW(9, 3, "?", 6), TF(3, 6)],
    ],
    "wedo": [
        [PW(8, 3, "?", 5), ST("pond", "frog", 3, "join", 5), TF(3, 5)],
        [PW(9, "?", 5, 4), PM(9, 4, 5), EB("? + 5", "9", 4)],
        [PW(9, 5, "?", 4), EB("5 + 14", "9", None), TF(5, 4)],
        [PW(8, "?", 3, 5), PM(8, 5, 3), NLbk(8, 5)],
    ],
    "youdo": [
        [PW(5, 3, "?", 2), PM(5, 3, 2), {"k": "fingers", "n": 5}],
        [PW(6, 4, "?", 2), ST("plate", "apple", 6, "leave", 2), PM(6, 4, 2)],
        [NLon(4, 10), TF(4), PW(10, 4, "?", 6)],
        [NLbk(7, 5), PW("?", 2, 5, 7), EB("? − 2", "5", 7)],
        [PW(10, "?", 8, 2), TF(8), {"k": "fingers", "n": 10}],
    ],
    "exit": [
        [NLon(2, 9), PW(9, 2, "?", 7), TF(2, 7)],
        [PW(9, 7, "?", 2), ST("tree", "bird", 9, "leave", 2), {"k": "counters", "n": 9}],
    ],
})
P2 = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 8}, {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "matchline", "a": 9, "b": 5, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 9, "color": "red"}, {"name": "bottom line", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10, "shade": [40, 50, 60]}),
        ({"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [90]}),
    ],
    "prereq": [({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 4, "to": 7, "marker": 6}),
               (PM(6, 4, 2, start="parts", hide=None), {"k": "dotcards", "n": 6, "layout": "line", "parts": [4, 2]}),
               (PM(7, 3, 4, start="parts", hide=None), P2(7, 3, 4))],
    "ido": [(ST("tree", "bird", 8, "leave", 2), P2(8, 6, 2)), ({"k": "numbertrack", "from": 0, "to": 10, "marker": 3}, NLon(3, 9))],
    "wedo": [(ST("pond", "frog", 3, "join", 5), TF(3, 5)), (PM(9, 4, 5), P2(9, 4, 5)), (PM(9, 5, 4), {"k": "dotcards", "n": 9, "layout": "line", "parts": [5, 4]}),
             (PM(8, 5, 3), {"k": "dotcards", "n": 8, "layout": "line", "parts": [5, 3]})],
    "youdo": [(PM(5, 3, 2), P2(5, 3, 2)), (ST("plate", "apple", 6, "leave", 2), {"k": "dotcards", "n": 6, "layout": "line", "parts": [4, 2]}),
              ({"k": "numbertrack", "from": 0, "to": 10, "marker": 4}, NLon(4, 10)),
              (PM(7, 2, 5, start="parts", hide=None), {"k": "dotcards", "n": 7, "layout": "line", "parts": [2, 5]}),
              (TF(8), TF(8))],
    "exit": [({"k": "numbertrack", "from": 0, "to": 10, "marker": 2}, NLon(2, 9)), (ST("tree", "bird", 9, "leave", 2), {"k": "dotcards", "n": 9, "layout": "line", "parts": [7, 2]})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top line', 'len': 9, 'color': 'red'}, {'name': 'bottom line', 'len': 5, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[60, 70, 80], answer=70, correct_when='Shows the 70 card: 70', tool={'k': 'hundred', 'multiples': 10, 'shade': [40, 50, 60], 'hide': [70]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[89, 90, 91], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'ends', 'marks': [{'at': 90, 'show': '?', 'answer': 90}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 4, 'to': 7, 'marker': 6, 'hide': [5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 2], 'answer': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': '?', 'parts': [3, 4], 'answer': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many flew with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 8 − 2 = 6', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. 3 + 6 = 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [3], 'jumps': [[3, 4, ''], [4, 5, ''], [5, 6, ''], [6, 7, ''], [7, 8, ''], [8, 9, '']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many jumped with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. 3 + 5 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, '?'], 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 4 + 5 = 9', tool={'k': 'partwhole', 'whole': 9, 'parts': ['?', 5], 'answer': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A part cannot be bigger than the whole. 5 + 4 = 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. 5 + 3 = 8', tool={'k': 'partwhole', 'whole': 8, 'parts': ['?', 3], 'answer': 5}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 3 + 2 = 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many were with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 6 − 2 = 4', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. 4 + 6 = 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [4], 'jumps': [[4, 5, ''], [5, 6, ''], [6, 7, ''], [7, 8, ''], [8, 9, ''], [9, 10, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 7 − 2 = 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [7], 'jumps': [[7, 6, ''], [6, 5, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 2 + 8 = 10', tool={'k': 'partwhole', 'whole': 10, 'parts': ['?', 8], 'answer': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 2 + 7 = 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [2], 'jumps': [[2, 3, ''], [3, 4, ''], [4, 5, ''], [5, 6, ''], [6, 7, ''], [7, 8, ''], [8, 9, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many flew with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 9 − 2 = 7', tool={'k': 'partwhole', 'whole': 9, 'parts': [7, '?'], 'answer': 2}),
    ],
})
