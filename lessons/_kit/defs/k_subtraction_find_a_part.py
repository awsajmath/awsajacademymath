"""Kindergarten · Subtraction - find a part.
Sources: WRM Y1 Autumn Block 2 Step 12 teaching slides (bonds and cubes recap; balloons: 2 + 4 = 6 and 6 − 2 = 4;
the subtraction symbol; fish tanks 5 − 3 = 2; the labelled part-whole model whole − part = part; 8 − 4 = 4 on its
side; scarves not blue; socks), the worksheet (children with hats, ice creams, shapes, missing parts in turned
models), the TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: part-whole models,
counters and simple objects, big and uncluttered for SPED/ELL Kindergarten students. The − symbol is new here."""
from lessons import _gd
from defs._cc_b1 import w4, fr, big, choices, vis, MINUS
from defs._k_addition import RED, GRN, BLU
from defs._k_w11 import pwc
from defs._k_w13 import pw_side, pw_up
from defs.k_number_bonds_to_10 import wshapes, wpencils
import svg
from defs._yb14_a import prow, pgrid, pw_lab, pw_small, sent_labels, side, stack, vtower, _F

M = MINUS
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
STEM = "___ minus ___ is ___."


def sub(w="{B}", a="{B}", b="{B}"):
    """a subtraction frame: whole − part = part ({B} = box)."""
    return fr(f"{w} {M} {a} = {b}")


def PW(whole, parts):
    """the part-whole tool; a missing part (None) is a "?" that shows its answer on a tap."""
    d = {"k": "partwhole", "whole": whole, "parts": ["?" if x is None else x for x in parts]}
    if None in parts:
        d["answer"] = whole - sum(x for x in parts if x is not None)
    return d


W4, WARM = w4([
    dict(q=f'Circle the <b>triangle</b>.{vis(wshapes("square", "tri", "circle"))}', a="the triangle (2nd shape)",
         slide="Circle the triangle.", strand="Shape", when="last term"),
    dict(q=f'Circle the <b>longer</b> pencil.{vis(wpencils(140, 220))}', a="the bottom pencil", slide="Circle the longer pencil.",
         strand="Length", when="last term"),
    dict(q=f'Circle the <b>smaller</b> number.{choices([14, 11])}', a="11", slide="Circle the smaller number: 14 or 11.",
         strand="Compare", when="last month"),
    dict(q=f'Count backwards.{big("12, 11, {B}")}', a="10", slide="Count backwards: 12, 11, ___",
         strand="Counting", when="last month"),
])

L = dict(
    id="K_Subtraction_find_a_part", warm_h=30, check_h=48,
    tools=["partwhole", "counters", "tenframe", "barmodel"],
    grade="Kindergarten",
    title="Subtraction - find a part",
    ican="I can write a subtraction to find a part.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 12",
    warm_domains=["Shape", "Length", "Compare", "Counting"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Find the other part.{vis(pw_small(6, [4, None], r=48, fs=40))}', a="2", slide="The whole is 6. One part is 4. What is the other part?"),
        dict(q=f'Circle the <b>whole</b>.{vis(pw_small(9, [5, 4]))}{choices([9, 5, 4])}', a="9", slide="Which number is the whole: 9, 5 or 4?"),
        dict(q=f'Count the green cubes.{vis(vtower(2, 3, s=40))}{big("{B}")}', a="3", slide="Count the green cubes. How many?"),
    ],
    intro=dict(
        vocab=[(f"minus {M}", "take a part away"), ("whole", "all of it"), ("part", "some of it")],
        svg=side(pw_lab(7, [4, 3]), sent_labels(7, 4, 3), gap=40),
        rule="Start with the whole. Minus 1 part. The answer is the other part.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="6 balloons. 2 are red. How many are not red?",
             svg=stack(pgrid([("balloon", RED), ("balloon", GRN), ("balloon", RED), ("balloon", GRN), ("balloon", GRN), ("balloon", GRN)], s=70),
                       svg._svg(300, 64, f'<text x="150" y="50" {_F} font-size="30" font-weight="700" text-anchor="middle">2 + 4 = 6</text>'), gap=18),
             work=sub(6, 2), a=f"4. 6 {M} 2 = 4",
             notes="DO: Count all 6 balloons: the whole. Point to the 2 red: a part. Cover them. SAY: “The other part is 4.” "
                   f"Read: “2 plus 4 is equal to 6.” Then: “6 minus 2 is equal to 4.” Write 4. Same picture, 2 sentences."),
        dict(prompt="Write the subtraction. Start with the whole.", svg=pw_lab(8, [5, 3]),
             work=sub(8, 5), a=f"3. 8 {M} 5 = 3",
             notes="POINT: the whole is 8 (top circle), the parts are 5 and 3. TRACE with a finger: whole, minus a part, the other part. "
                   f"SAY: “8 minus 5 is 3.” Write 3. ASK: “Can we write 8 {M} 3? What is it?” (5)"),
    ],
    wedo=[
        dict(prompt="5 tanks. 3 have fish. How many do not have fish?",
             svg=pgrid(["tank", "tankfish", "tankfish", "tank", "tankfish"], s=84),
             work=sub(5, 3), a=f"2. 5 {M} 3 = 2",
             notes="ASK: “How many tanks in total? That is the whole: 5. How many have fish? That is a part: 3.” "
                   "Partners point to the tanks with no fish. Say together: “5 minus 3 is 2.”"),
        dict(prompt="Circle the right subtraction.", svg=pw_small(5, [2, 3], r=40, fs=34),
             work=choices([f"5 {M} 2 = 3", f"2 {M} 5 = 3"]), a=f"5 {M} 2 = 3 (the whole comes first)",
             notes="ASK: “Which number is the whole? 5. Does it go first or last?” Put 2 counters down: can you take 5 away? "
                   "No. “The whole comes first.”"),
        dict(prompt="Find the other part.", svg=pw_side(8, [4, None], r=44, fs=38),
             work=sub(8, 4), a=f"4. 8 {M} 4 = 4",
             notes="The model is on its side. ASK: “Which circle is the whole? The one with 2 lines.” "
                   "Partners use 8 counters: take 4 away, look at the other part. “8 minus 4 is 4.”"),
        dict(prompt="6 shirts. 4 are blue. How many are not blue?",
             svg=pgrid([("shirt", BLU), ("shirt", RED), ("shirt", BLU), ("shirt", BLU), ("shirt", RED), ("shirt", BLU)], s=70),
             work=sub(6, 4), a=f"2. 6 {M} 4 = 2",
             notes="ASK: “What is the whole? 6 shirts. Which part do we know? 4 blue.” Point to the shirts that are not blue. "
                   "Say: “6 minus 4 is 2.”"),
    ],
    youdo=[
        dict(stars=1, prompt="5 children. 2 have hats. How many do not have hats?",
             svg=pgrid(["kid", "kidhat", "kid", "kidhat", "kid"], s=76), work=sub(5, 2), a=f"3. 5 {M} 2 = 3"),
        dict(stars=1, prompt="7 ice creams. 4 have sprinkles. How many do not have sprinkles?",
             svg=pgrid(["icesp", "ice", "icesp", "icesp", "ice", "icesp", "ice"], per=4, s=64), work=sub(7, 4), a=f"3. 7 {M} 4 = 3"),
        dict(stars=1, prompt="Find the other part.", svg=pwc(6, 4, 0, r=50), work=sub(6, 4), a=f"2. 6 {M} 4 = 2"),
        dict(stars=2, prompt="Find the missing part.", svg=pw_small(8, [7, None]), work=sub(8, 7), a=f"1. 8 {M} 7 = 1"),
        dict(stars=2, prompt="Find the missing part.", svg=pw_up(10, [3, None], r=40, fs=34), work=sub(10, 3), a=f"7. 10 {M} 3 = 7"),
        dict(stars=2, prompt="Write a subtraction for the shapes.",
             svg=pgrid([("tri", RED)] * 5 + [("square", BLU)] * 3, per=4, s=50), work=sub(8),
             a=f"8 {M} 5 = 3 (or 8 {M} 3 = 5)"),
        dict(stars=3, prompt="Write 2 subtractions.", svg=pw_small(9, [6, 3]), work=sub() + sub(),
             a=f"9 {M} 6 = 3 and 9 {M} 3 = 6"),
        dict(stars=3, prompt=f"Circle True or False. Tiny writes 2 {M} 5 = 3.", svg=pw_small(5, [2, 3], r=40, fs=34),
             work=TF + sub("{B}", 2, 3), a=f"False. The whole comes first: 5 {M} 2 = 3"),
    ],
    exit=[
        dict(wide=True, prompt="Find the other part.", svg=pw_small(6, [2, None], r=40, fs=34), work=sub(6, 2),
             a=f"4. 6 {M} 2 = 4"),
        dict(wide=True, prompt="The whole is 5. One part is 3. Write the subtraction.", svg=pw_small(5, [3, None], r=40, fs=34),
             work=sub(), a=f"5 {M} 3 = 2"),
    ],
)
L["student_intro"] = "In this lesson we will use minus to find a part: start with the whole, take a part away, and find the other part."

# ---------- Guide D (Y1 Aut B2 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 12 · Subtraction - find a part"
L["guide_url"] = "https://drive.google.com/file/d/1ZBSw4a-0iyj0i4vdCR8F0ERvnhRQayS7/view"
L["guide"] = {
    "Title": f"""<h4>Lesson in one sentence</h4><p>The same part-whole can be written with the minus sign: whole {M} part = part. “___ minus ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the whole always comes first. 5 {M} 2 = 3 is right; 2 {M} 5 does not work, because we cannot take 5 away from 2. Order matters, unlike adding.</div>
<h4>Key model</h4><p>The labeled part-whole model (whole on top, 2 parts below) beside the subtraction sentence; counters in a closed hand for the hidden part.</p>
<h4>Avoid</h4><p>Take-away and counting-back methods (later steps). The bond still does the work: “6 is 4 and 2.”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shape, length, compare, counting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a part: 4 + ___ = 6 (Step 11).</li><li>Point to the whole in a model.</li><li>Count one part of a cube tower.</li></ul>
<div class="dnm"><b>Gate:</b> this step is Step 11 written a new way. If finding a part is not secure, run the instructional assistant pre-teach first: hide counters in 2 hands, write each part in the model, stay with 3 + ___ = 5.</div>""",
    "Learn": f"""<h4>Teach 3 words only</h4><ul><li><b>minus {M}</b> = take a part away</li><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What is one of the parts?”</li><li>“What is the addition sentence? What is the subtraction sentence?”</li><li>“We start at the whole, then take a part away.”</li><li>“Does 2 {M} 5 make sense? Which number is the whole?”</li></ul>
<h4>Routine</h4><p>Read it, model it, say the structure (“whole minus part”), write it. Show {M} beside + and =: “plus”, “minus”, “is equal to”.</p>""",
    "I Do": f"""<h4>Teaching route</h4><ol><li>Balloons: write 2 + 4 = 6, then 6 {M} 2 = 4 from the same picture.</li><li>A completed model: trace whole, part, part; write 8 {M} 5 = 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds instead (6 {M} 2 = 8):</b> “This is minus. We take a part away.”</li></ul>""",
    "We Do": f"""<h4>Partner talk</h4><p>Hide-a-part with counters: A shows the whole, hides a part in one hand. B says “___ minus ___ is ___.” Open to check. Swap.</p>
<h4>Watch for</h4><ul><li><b>Puts the part first (3 {M} 5):</b> point to the model: “Whole {M} part = part.”</li><li><b>Recounts every time:</b> “Use the bond: 6 is 4 and 2.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep part-whole mats and counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: read the minus sign and write whole minus part from a model (★ and ★★). Leave the 2 subtractions and Tiny's true or false until writing one subtraction is secure.</p>""",
    "Exit": f"""<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 {M} 2 = 4. Shows: reads {M} and finds the part.</li><li>Whole 5, part 3: 5 {M} 3 = 2. Shows: the whole goes first.</li></ul>
<h4>Show call</h4><p>Show a model: whole 7, parts 2 and 5. “Write 2 subtraction sentences.” (7 {M} 2 = 5, 7 {M} 5 = 2: the whole first.)</p>""",
    "Sheet": f"""<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ minus ___ is ___.” “___ {M} ___ = ___.” “The whole comes first, then I take a part.”</p><h4>Support</h4><p>Part-whole mats, counters, 2 hands to hide a part, ten frames.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: trace each shape with a finger; line up 2 real pencils; find 11 and 14 on a number track; count backwards on a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the other part of 6.", steps=["The whole is 6.", "One part is 4.", "4 and 2 make 6.", "Write 2."],
        tools=[PW(6, [4, None]), {"k": "counters", "n": 6}],
        point="Find a part with a bond (Step 11).", say="“What goes with 4 to make 6?”", ell="Frame: “4 and 2 make 6.”",
        tier2="Put 6 counters on the whole. Move 4 to a part. Count the rest.", watch="Writing 10 (adding 4 and 6). Response: “6 is the whole. Can a part be 10?”",
        stuck="Gate: run the instructional assistant pre-teach (counters hidden in 2 hands) before the lesson."),
    _gd(intro="In this problem we find the whole.", steps=["Point to the top circle.", "It is joined to both parts.", "Circle 9."],
        point="The whole is all of it: the circle joined to both parts.", say="“Point to the whole. Point to the parts.”", ell="Point and chorus: “whole, part, part”.",
        tier2="Put 9 counters on the whole, then split them 5 and 4.", watch="Circling 5 (the first number read). Response: “The whole is all of it. Which is the biggest?”"),
    _gd(intro="In this problem we count one part of a tower.", steps=["Find the green cubes.", "Touch and count: 1, 2, 3.", "Write 3."],
        tools=[{"k": "counters", "n": 5}], point="A tower of 5 has 2 parts: red and green.", say="“How many are green?”", ell="Name the colors first: red, green.",
        tier2="Build the tower with real cubes. Snap off the green part.", watch="Writing 5 (counts all). Response: “Count only the green cubes.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro=f"In this part we learn 3 words: minus, whole and part.",
                       point=f"The part-whole model gives an add sentence and a subtract sentence. Subtract: whole {M} part = part, so the whole goes first.",
                       ell=f"Pre-teach 3 words: minus, whole, part. Show {M} beside + and =. Say “minus” and “is equal to”; students echo.",
                       student="“___ minus ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2=f"Model before symbols: counters on a part-whole mat. Trace whole, then part, then part with a finger while you say 7 {M} 4 = 3.",
                       watch=f"Thinking {M} works both ways (2 {M} 5). Response: “Which number is the whole? The whole comes first.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write an add sentence and a subtract sentence for the balloons.",
        steps=["Count all 6: the whole.", "2 are red: a part.", "The other part is 4.", "Read 2 + 4 = 6.", f"Write 6 {M} 2 = 4."],
        tools=[PW(6, [2, 4]), {"k": "counters", "n": 6}],
        point="Same picture, 2 sentences: the parts make the whole, and the whole minus a part is the other part.",
        say="“6 minus 2 is equal to 4.”", student="“6 minus 2 is 4.”", ell="Pre-teach “not red”: point to each balloon, “red”, “not red”.",
        tier2="Give 2 red and 4 green counters. Cover the red: what is left?", watch="Writing 8 (adding 6 and 2). Response: “This is minus. Is the part bigger than the whole?”"),
    _gd(intro="In this problem we read a part-whole model and write the subtraction.",
        steps=["Point to the whole: 8.", "Point to one part: 5.", "Say: 8 minus 5.", "The other part is 3. Write 3."],
        tools=[PW(8, [5, 3]), {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, 3]}],
        point=f"whole {M} part = part: the model tells us the order.", say="“Start at the whole, then take a part away.”",
        student="“8 minus 5 is 3.”", ell="Point to the words whole, part, part on the model; students echo.",
        tier2="Trace with a finger: whole, then a part, then the other part.", watch=f"Writing 5 {M} 8. Response: “The whole comes first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the tanks with no fish.", steps=["Count all the tanks: 5.", "Count the tanks with fish: 3.", "5 is 3 and 2.", f"Write 5 {M} 3 = 2."],
        tools=[PW(5, [3, 2]), {"k": "counters", "n": 5}],
        point="The whole is all the tanks; the fish tanks are one part.", say="“How many tanks altogether? How many have fish?”",
        student="“5 minus 3 is 2.”", ell="Pre-teach “tank” and “fish” with the picture.", tier2="Put a counter on each tank: red for fish, yellow for no fish.",
        watch="Writing 3 (copies the part with fish). Response: “3 have fish. How many do not?”"),
    _gd(intro="In this problem we check the order of a subtraction.", steps=["Find the whole: 5.", "The whole comes first.", f"Circle 5 {M} 2 = 3."],
        point=f"Subtraction is not like adding: 5 {M} 2 = 3, but 2 {M} 5 does not work.", say="“Which number is the whole? Where does it go?”",
        student="“The whole comes first, then I take a part.”", ell=f"Forced choice: “Is it 5 {M} 2 or 2 {M} 5?”",
        tier2="Give 2 counters. “Take 5 away.” They cannot. Then give 5, take 2 away.", watch=f"Circling 2 {M} 5 (thinks order does not matter). Response: “Can you take 5 away from 2?”"),
    _gd(intro="In this problem the model is on its side.", steps=["Find the whole: the circle with 2 lines.", "The whole is 8. One part is 4.", "8 is 4 and 4.", "Write 4."],
        tools=[PW(8, [4, None]), {"k": "tenframe", "count": 8}],
        point="The whole can be on the side; it is still first in the subtraction.", say="“Which circle is the whole?”",
        student="“8 minus 4 is 4.”", ell="Gesture: 2 hands joined for the whole, then apart for the parts.", tier2="Turn the sheet so the whole is on top.",
        watch="Writing 12 (adding). Response: “8 is the whole. The parts are smaller.”"),
    _gd(intro="In this problem we find the shirts that are not blue.", steps=["Count all the shirts: 6.", "Count the blue shirts: 4.", "6 is 4 and 2.", f"Write 6 {M} 4 = 2."],
        tools=[PW(6, [4, 2]), {"k": "counters", "n": 6}],
        point="“Not blue” is the other part.", say="“What is the whole? Which part do we know?”", student="“6 minus 4 is 2.”",
        ell="Pre-teach “shirt” and “not blue”.", tier2="Use 4 blue and 2 red cubes. Hide the blue: what is left?",
        watch="Writing 4 (copies the blue part). Response: “4 are blue. How many are not blue?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the children with no hat.", steps=["Count all the children: 5.", "Count the hats: 2.", "5 is 2 and 3.", "Write 3."],
        tools=[PW(5, [2, 3]), {"k": "counters", "n": 5}],
        point="★ Story to subtraction: whole 5, part 2.", tell="“Start with all the children. Take away the ones with hats.”",
        ell="Frame: “5 minus 2 is 3.”", tier2="Put a counter on each child; move the 2 with hats away.", watch="Writing 2 (copies the hats). Response: “How many do not have hats?”"),
    _gd(intro="In this problem we find the ice creams with no sprinkles.", steps=["Count all the ice creams: 7.", "Count the ones with sprinkles: 4.", "7 is 4 and 3.", "Write 3."],
        tools=[PW(7, [4, 3]), {"k": "counters", "n": 7}],
        point="★ Story to subtraction: whole 7, part 4.", tell="“Look for the ones with no sprinkles.”", ell="Pre-teach “sprinkles” with the picture.",
        tier2="Cross out the 4 with sprinkles on the sheet; count the rest.", watch="Writing 11 (adding). Response: “There are only 7. Can a part be 11?”"),
    _gd(intro="In this problem we draw the other part.", steps=["The whole is 6.", "Count the counters: 4.", "Draw counters to make 6: 2.", "Write 2."],
        tools=[PW(6, [4, None]), {"k": "tenframe", "count": 4}],
        point="★ Counters in the model show the part.", tell="“Draw counters in the empty part. Do the parts make 6?”", ell="Frame: “6 minus 4 is 2.”",
        tier2="Show 4 on a ten frame; count on to 6.", watch="Drawing 6 counters. Response: “6 is the whole. How many more go with 4?”"),
    _gd(intro="In this problem we find the missing part.", steps=["The whole is 8.", "One part is 7.", "8 is 7 and 1.", "Write 1."],
        tools=[PW(8, [7, None]), {"k": "counters", "n": 8}],
        point="★★ No picture: the bond does the work.", tell="“There is nothing to count. Use the bond.”", ell=f"Read it: “8 minus 7 is ___.”",
        tier2="Count on from 7 to 8 on fingers.", watch=f"Writing 7 {M} 8 order or 15. Response: “The whole is 8. It comes first.”"),
    _gd(intro="In this problem the model is upside down.", steps=["Find the whole: at the bottom, 10.", "One part is 3.", "10 is 3 and 7.", "Write 7."],
        tools=[PW(10, [3, None]), {"k": "tenframe", "count": 3}],
        point="★★ The whole can be at the bottom.", tell="“Find the circle joined to both parts. That is the whole.”", ell="Point and say: “whole, part, part”.",
        tier2="Turn the sheet upside down. Show 3 on a ten frame and count the empty squares.", watch=f"Writing 3 {M} 10. Response: “Which is the whole? It goes first.”"),
    _gd(intro="In this problem we write a subtraction for the shapes.", steps=["Count all the shapes: 8.", "Count the triangles: 5.", "The squares are the other part: 3.", f"Write 8 {M} 5 = 3."],
        tools=[PW(8, [5, 3]), {"k": "counters", "n": 8}],
        point=f"★★ The whole, 8, is given. Choose a part: 8 {M} 5 = 3 or 8 {M} 3 = 5.", tell="“8 is all the shapes. Take away the triangles or the squares.”", ell="Name the shapes first: triangle, square.",
        tier2="Give a part-whole mat: write 8, 5 and 3 in it first.", watch=f"Writing 8 {M} 8 or 8 {M} 2. Response: “Count only the triangles. That is the part we take away.”",
        reveals="Builds a sentence from a picture. Both answers are right."),
    _gd(intro="In this problem we write 2 subtractions from one model.", steps=["The whole is 9.", "Take away 6: 3.", "Take away 3: 6.", f"Write 9 {M} 6 = 3 and 9 {M} 3 = 6."],
        tools=[PW(9, [6, 3]), {"k": "counters", "n": 9}],
        point="★★★ One model, 2 subtractions: take away either part.", tell="“Both start with 9.”", ell="Frame: “9 minus 6 is 3. 9 minus 3 is 6.”",
        tier2="9 counters: cover 6, then cover 3.", watch=f"Writing 6 {M} 9. Response: “The whole comes first.”",
        reveals="Sees both parts as answers. Skip if overloaded."),
    _gd(intro="In this problem we check Tiny's subtraction.", steps=["Find the whole: 5.", "Tiny starts with 2: wrong.", "Circle False.", f"Write 5 {M} 2 = 3."],
        tools=[PW(5, [2, 3]), {"k": "counters", "n": 5}],
        point=f"★★★ {M} is not like +: the order matters.", tell="“Check: is the whole first?”", ell="Forced choice: “True or false?” then “False, because the whole comes first.”",
        tier2="Give 2 counters: try to take 5 away.", watch="Circling True (2, 5 and 3 are the right numbers). Response: “Right numbers, wrong order. Which is the whole?”",
        reveals="Knows the whole comes first. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the other part of 6.", steps=["The whole is 6.", "Take away 2.", "6 is 2 and 4.", "Write 4."],
        tools=[PW(6, [2, None])], point=f"Read {M} and find the part.", reveals="Writes 4 and says “6 minus 2 is 4”.",
        ell="Read the prompt aloud.", tier2="Counters allowed on the model.", watch="Writing 8 (adding). Note it: more model work tomorrow."),
    _gd(intro="In this problem we write a whole subtraction.", steps=["Write the whole first: 5.", "Minus the part: 3.", "Write the other part: 2."],
        tools=[PW(5, [3, None])], point=f"whole {M} part = part: the order.", reveals=f"Writes 5 {M} 3 = 2 with the whole first.",
        ell="Read the prompt aloud.", tier2="Allow fingers.", watch=f"Writing 3 {M} 5 or 3 + 2 = 5. Note it; reteach “the whole comes first”."),
]): p["guide"] = g

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
BM = lambda w, part: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [part, "?"], "answer": w - part}
NT = lambda a, b, **k: {"k": "numbertrack", "from": a, "to": b, **k}

# problems with no tool yet: pre-load one (tools row first in the note)
L["prereq"][1]["guide"] = _gd(tools=[PW(9, [5, 4])]) + str(L["prereq"][1]["guide"])
L["wedo"][1]["guide"] = _gd(tools=[PW(5, [2, 3]), BM(5, 2)]) + str(L["wedo"][1]["guide"])

def card(w, part, thing="counters"):
    """the standard hands-on and picture way for whole − part = part."""
    o = w - part
    return (["Put " + str(w) + " " + thing + " on the whole of a part-whole mat.", "Move " + str(part) + " to one part.", "Count the rest: " + str(o) + "."],
            ["Draw " + str(w) + " dots. Ring " + str(part) + " of them.", "Count the dots not ringed: " + str(o) + ".", "Write " + str(w) + " − " + str(part) + " = " + str(o) + "."])


def C(w, part, say, thing="counters", extra=()):
    c, v = card(w, part, thing)
    return S(c, v, say, [PW(w, [part, None]), DC(part, w - part), *extra])


add_support(L, {
    "prereq": [
        C(6, 4, "“4 and 2 make 6, so the other part is 2.”"),
        S(["Put 9 counters on the top circle of a mat.", "Split them: 5 in one part, 4 in the other.", "The 9 is all of them: the whole."], ["Draw the model.", "Color the top circle: it joins both parts."],
          "“The whole is all of it. It is the biggest number.”", [PW(9, [5, 4]), DC(5, 4)]),
        S(["Build a tower: 2 red cubes and 3 green cubes.", "Snap off the green part. Count: 3."], ["Draw the tower.", "Tick each green cube as you count: 3."], "“Count only the green part: 3.”",
          [{"k": "objects", "items": [{"kind": "cube", "n": 2, "color": "red"}, {"kind": "cube", "n": 3, "color": "green"}]}]),
    ],
    "ido": [
        S(["Put 2 red and 4 green counters: 6 balloons.", "Cover the 2 red with your hand.", "Count what you see: 4."], ["Draw 6 circles. Color 2 red.", "Count the ones not red: 4.", "Write 6 − 2 = 4."],
          "“6 is 2 and 4. 6 minus 2 is 4.”", [PW(6, [2, None]), DC(2, 4)]),
        C(8, 5, "“Start at the whole, 8. Take away the part, 5. The other part is 3.”", extra=[BM(8, 5)]),
    ],
    "wedo": [
        C(5, 3, "“5 tanks, 3 with fish. 5 minus 3 is 2 with no fish.”", thing="counters (tanks)"),
        S(["Hold 2 counters. Try to take 5 away: you cannot.", "Hold 5 counters. Take 2 away: 3 are left."], ["Draw the model 5, 2, 3.", "Trace: whole, then part, then part. Write 5 − 2 = 3."],
          "“We start with the whole. The whole comes first.”", [PW(5, [2, None]), BM(5, 2)]),
        C(8, 4, "“The whole is the circle with 2 lines: 8. 8 minus 4 is 4.”", extra=[{"k": "tenframe", "count": 8}]),
        S(["Put 4 blue and 2 red cubes: 6 shirts.", "Hide the 4 blue. Count the rest: 2."], ["Draw 6 shirts. Color 4 blue.", "Count the ones not blue: 2.", "Write 6 − 4 = 2."],
          "“Not blue is the other part: 6 minus 4 is 2.”", [PW(6, [4, None]), DC(4, 2)]),
    ],
    "youdo": [
        C(5, 2, "“5 children, 2 with hats. 5 minus 2 is 3 with no hats.”", thing="counters (children)"),
        C(7, 4, "“7 ice creams, 4 with sprinkles. 7 minus 4 is 3.”", thing="counters (ice creams)"),
        C(6, 4, "“The parts must make 6. 4 and 2 make 6.”", extra=[{"k": "tenframe", "count": 4}]),
        C(8, 7, "“8 is 7 and 1. 8 minus 7 is 1.”", extra=[NT(5, 10, marker=7)]),
        C(10, 3, "“The whole is at the bottom: 10. 10 minus 3 is 7.”", extra=[{"k": "tenframe", "count": 10}]),
        S(["Put 5 red and 3 blue cubes: 8 shapes.", "Take away the 5 red. Count the rest: 3."], ["Draw 8 shapes: 5 triangles, 3 squares.", "Cross out the triangles. Count: 3.", "Write 8 − 5 = 3."],
          "“8 is all the shapes. Take away the triangles: 3 squares are left.”", [PW(8, [5, None]), DC(5, 3)]),
        S(["Put 9 counters on a mat: 6 and 3.", "Cover 6: 3 are left. Cover 3: 6 are left."], ["Draw 9 dots: 6 red, 3 blue.", "Write 9 − 6 = 3 and 9 − 3 = 6."],
          "“Both start with the whole, 9. Take away either part.”", [PW(9, [6, 3]), DC(6, 3)]),
        S(["Hold 2 counters. Try to take 5 away: you cannot.", "Hold 5 counters. Take 2 away: 3 are left."], ["Draw the model 5, 2, 3.", "Ring the whole. Write it first: 5 − 2 = 3."],
          "“Tiny has the right numbers in the wrong order. The whole comes first.”", [PW(5, [2, 3]), BM(5, 2)]),
    ],
    "exit": [
        C(6, 2, "“6 minus 2 is 4.”"),
        C(5, 3, "“Write the whole first: 5 minus 3 is 2.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the sides: 3 is a triangle.", "Circle it."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"], "hideNames": True}],
        support=S(["Hold a square, a triangle and a circle tile.", "Put a counter on each side. Find the one with 3."], ["Draw the 3 shapes.", "Number the sides. Ring the one with 3."],
                  "“3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
    _gd(intro="In this box we find the longer pencil.", steps=["Look at the 2 pencils.", "Line up the ends.", "Circle the longer one."],
        point="When the ends line up, the longer pencil goes further.", ell="Frame: “This pencil is longer.”", tier2="Lay cubes along each pencil. More cubes is longer.",
        watch="Circling the shorter one. Response: “Which one goes further?”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 5, "color": "red"}, {"name": "bottom pencil", "len": 8, "color": "blue"}]}],
        support=S(["Put 2 real pencils side by side.", "Line up the ends. Which one goes further?"], ["Draw the 2 pencils from the same start.", "Ring the one that goes further."],
                  "“Line up the ends. The longer one goes further.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 5, "color": "red"}, {"name": "bottom pencil", "len": 8, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we find the smaller number.", steps=["Find 14 and 11 on a track.", "11 comes first.", "Circle 11."],
        point="Both have 1 ten. 11 has 1 one, 14 has 4 ones, so 11 is smaller.", ell="Frame: “11 is smaller than 14.”", tier2="Build 11 and 14 with cubes.",
        watch="Circling 14. Response: “Which has fewer ones?”", tools=[{"k": "compare", "a": 14, "b": 11}, NT(10, 15)],
        support=S(["Build 11: a ten frame full and 1. Build 14: a ten frame full and 4.", "Compare the ones: 1 is fewer."], ["Draw 2 cube towers: 11 and 14.", "Ring the shorter: 11."],
                  "“Same tens. Fewer ones makes 11 smaller.”", [{"k": "tenframe", "frames": 2, "count": 10, "count2": 1}, {"k": "compare", "a": 14, "b": 11}])),
    _gd(intro="In this box we count backwards from 12.", steps=["Say 12, 11.", "1 less each time.", "Write 10."],
        point="Counting back, each number is 1 less: after 11 comes 10.", ell="Frame: “12, 11, 10.”", tier2="Point back along a number track.",
        watch="Writing 1 or 01. Response: “1 less than 11 is 10.”", tools=[NT(12, 8, hide=[10], marker=11)],
        support=S(["Build a tower of 12 cubes.", "Take 1 off: 11. Take 1 off: 10."], ["Draw the track 12, 11, ___.", "Hop back 1 box: 10."], "“Back 1 box is 1 less.”", [NT(12, 8, hide=[10], marker=11)])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Subtraction finds a part: the part-whole model with the whole and one part known (the lesson's model; the whole
# comes first in the sentence) first; the counters moved out of the whole onto one part of a mat and the rest counted
# (planned partmat) second; the two parts in two colours on a ten frame (cover the known part, count what is left) third.
from lessons import set_best, set_support_tools  # noqa: E402
PQ = lambda w, a: {"k": "partwhole", "whole": w, "parts": [a, "?"], "answer": w - a}
PM = lambda w, a, **k: dict({"k": "partmat", "whole": w, "parts": [a, w - a], "start": "whole"}, **k)
TF = lambda w, a: {"k": "tenframe", "count": a, "count2": w - a}
DC = lambda w, a: {"k": "dotcards", "n": w, "layout": "frame", "parts": [a, w - a]}
FP = lambda w, a: [PQ(w, a), PM(w, a), TF(w, a)]
ORDER = lambda w, a: [{"k": "partwhole", "whole": w, "parts": [a, w - a]}, {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, "?"], "answer": w - a}, {"k": "equationbalance", "left": f"{a} − {w}", "right": f"{w - a}", "show": "numbers"}]
set_best(L, {
    "warm": [
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 5, "color": "red"}, {"name": "bottom pencil", "len": 8, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 8, "mode": "lengths"}],
        [{"k": "compare", "a": 14, "b": 11}, {"k": "tenframe", "frames": 2, "count": 10, "count2": 1}, {"k": "numbertrack", "from": 10, "to": 15, "marker": 11}],
        [{"k": "numbertrack", "from": 12, "to": 8, "hide": [10], "marker": 11}, {"k": "cube", "n": 12}, {"k": "numberline", "from": 8, "to": 12, "jumps": [[12, 11, "-1"], [11, 10, "-1"]]}],
    ],
    "prereq": [FP(6, 4), [{"k": "partwhole", "whole": 9, "parts": [5, 4]}, PM(9, 5, start="parts"), DC(9, 5)], [{"k": "cube", "towers": [2, 3]}, {"k": "objects", "items": [{"kind": "cube", "n": 2, "color": "red"}, {"kind": "cube", "n": 3, "color": "green"}]}, {"k": "countmat", "n": 3, "kind": "cube", "layout": "line"}]],
    "ido": [[PQ(6, 2), TF(6, 2), {"k": "storymat", "scene": "park", "item": "balloon", "start": 6, "change": 2, "action": "together", "unknown": "part", "answer": 4}], FP(8, 5)],
    "wedo": [FP(5, 3), ORDER(5, 2), FP(8, 4), FP(6, 4)],
    "youdo": [FP(5, 2), FP(7, 4), FP(6, 4), [PQ(8, 7), TF(8, 7), {"k": "numbertrack", "from": 5, "to": 10, "marker": 7}], [PQ(10, 3), {"k": "tenframe", "count": 3}, PM(10, 3)],
              [PQ(8, 5), TF(8, 5), {"k": "objects", "items": [{"kind": "cube", "n": 5, "color": "red"}, {"kind": "cube", "n": 3, "color": "blue"}]}],
              [{"k": "factfamily", "whole": 9, "parts": [6, 3]}, TF(9, 6), PM(9, 6)], ORDER(5, 2)],
    "exit": [FP(6, 2), FP(5, 3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}),
        ({"k": "matchline", "a": 5, "b": 8, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 5, "color": "red"}, {"name": "bottom pencil", "len": 8, "color": "blue"}], "units": True}),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 1}, {"k": "cube", "towers": [11, 14]}),
        ({"k": "cube", "n": 12}, {"k": "numbertrack", "from": 12, "to": 10, "hide": [10]}),
    ],
    "prereq": [(PM(6, 4), DC(6, 4)), (PM(9, 5, start="parts"), {"k": "partwhole", "whole": 9, "parts": [5, 4]}), ({"k": "cube", "towers": [2, 3]}, {"k": "objects", "items": [{"kind": "cube", "n": 2, "color": "red"}, {"kind": "cube", "n": 3, "color": "green"}]})],
    "ido": [(TF(6, 2), DC(6, 2)), (PM(8, 5), DC(8, 5))],
    "wedo": [(PM(5, 3), DC(5, 3)), ({"k": "counters", "n": 5, "rows": 5}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}), (PM(8, 4), DC(8, 4)), ({"k": "cube", "towers": [4, 2]}, DC(6, 4))],
    "youdo": [(PM(5, 2), DC(5, 2)), (PM(7, 4), DC(7, 4)), (PM(6, 4), DC(6, 4)), (PM(8, 7), DC(8, 7)), (PM(10, 3), DC(10, 3)),
              ({"k": "cube", "towers": [5, 3]}, DC(8, 5)), (PM(9, 6, hide="part"), DC(9, 6)), ({"k": "counters", "n": 5, "rows": 5}, {"k": "partwhole", "whole": 5, "parts": [2, 3]})],
    "exit": [(PM(6, 2), DC(6, 2)), (PM(5, 3), DC(5, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the longer pencil.', at='bottom', correct_when='Points to the bottom pencil', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top pencil', 'len': 5, 'color': 'red'}, {'name': 'bottom pencil', 'len': 8, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 11], answer=11, correct_when='Points to or taps 11: 11', tool={'k': 'compare', 'a': 14, 'b': 11}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numbertrack', 'from': 12, 'to': 8, 'hide': [10], 'marker': 11}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?'], 'answer': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 5, 4], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'cube', 'towers': [2, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 6 − 2 = 4', tool={'k': 'partwhole', 'whole': 6, 'parts': [2, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 8 − 5 = 3', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, '?'], 'answer': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 5 − 3 = 2', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, '?'], 'answer': 2}),
        dict(mode='point', prompt='Point to the right subtraction.', correct_when='Points to 5 − 2 = 3 (the whole comes first)', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 8 − 4 = 4', tool={'k': 'partwhole', 'whole': 8, 'parts': [4, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 6 − 4 = 2', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?'], 'answer': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 5 − 2 = 3', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 7 − 4 = 3', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 6 − 4 = 2', tool={'k': 'partwhole', 'whole': 6, 'parts': [4, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1. 8 − 7 = 1', tool={'k': 'partwhole', 'whole': 8, 'parts': [7, '?'], 'answer': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 10 − 3 = 7', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, '?'], 'answer': 7}),
        dict(mode='say', prompt='Say the answer.', frame='8 − 5 = ___', correct_when='Says it (or points while the adult says it): 8 − 5 = 3 (or 8 − 3 = 5)', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 9 − 6 = 3 and 9 − 3 = 6', tool={'k': 'factfamily', 'whole': 9, 'parts': [6, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The whole comes first: 5 − 2 = 3', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, 3]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 6 − 2 = 4', tool={'k': 'partwhole', 'whole': 6, 'parts': [2, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 5 − 3 = 2', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, '?'], 'answer': 2}),
    ],
})
