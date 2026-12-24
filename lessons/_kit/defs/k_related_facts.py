"""Kindergarten · Related facts.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 9 teaching slides, worksheet, TA pre-teach,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two ten frames,
part-whole models and bar models (whole on top, 2 parts below) for fact families within 20."""
import svg
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, TF
from defs._k_w13 import miss, sub_sent, two_col, MINUS
from defs._yb26 import finish, W, big, bar2, nowrite, tf_rows

M = MINUS
T = lambda f: {"k": "tenframe", "count": f[0], "count2": f[1]}


def add(a=None, b=None, c=None, eq_first=False):
    return miss(a, b, c, eq_first=eq_first, bx=SBOX)


def sub(w=None, a=None, b=None, eq_first=False):
    return sub_sent(w, a, b, eq_first=eq_first, bx=SBOX)


def fam4(w, a, b):
    """the 4 related facts: 2 add (left), 2 subtract (right); answers to write."""
    bw = '<span class="box" style="min-width:calc(1.5 * var(--ah) * var(--k) + 4mm)"></span>'
    return two_col(miss(a, b, bx=bw) + miss(b, a, bx=bw), sub_sent(w, a, bx=bw) + sub_sent(w, b, bx=bw))


def fam2(w, a, b):
    """1 add fact and 1 subtract fact, stacked (fits a half-width Kindergarten cell)."""
    return add(b, a) + sub(w, a)


def pwm(whole, parts, r=34):
    return svg.part_whole(whole, parts, r=r)


def PW(w, a, b):
    return {"k": "partwhole", "whole": w, "parts": [a, b]}


def BM(w, a, b):
    return {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, b]}


STEM = "___ and ___ make ___. ___ + ___ = ___. ___ − ___ = ___."

L = dict(
    id="K_Related_facts", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "barmodel"],
    grade="Kindergarten",
    title="Related facts",
    ican="I can write 4 related facts for 2 parts and a whole.",
    ccss="K.OA.A.3, 1.OA.B.3, 1.OA.B.4",
    wrm="WRM Year 1 · Spring Block 2 · Step 9",
    warm_domains=["Number", "Shape", "Compare", "Count in 10s"],
    warm=[],
    prereq=[
        dict(q=f'4 + 5 = 9.<p class="big">5 + 4 = {SBOX}</p>', a="9", slide="4 + 5 = 9. 5 + 4 = ___"),
        dict(q=f'Find the whole.<div class="vis">{pwm(None, [3, 4], r=26)}</div>', a="7", slide="3 and 4 make ___"),
        dict(q=f'5 + 3 = 8.<p class="big">15 + 3 = {SBOX}</p>', a="18", slide="5 + 3 = 8. 15 + 3 = ___"),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("fact family", "the facts for the same 3 numbers")],
        svg=svg.side_by_side(nowrite(tfn(10, cell=34, add=4, frames=2, per=1)), pwm(14, [10, 4], r=40), gap=40),
        rule=f"10 and 4 make 14. 10 + 4 = 14 and 4 + 10 = 14. 14 {M} 10 = 4 and 14 {M} 4 = 10.",
        stem=f"___ and ___ make ___. ___ + ___ = ___. ___ {M} ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the fact family for the ten frames.",
             svg=svg.side_by_side(nowrite(tfn(10, cell=30, add=4, frames=2, per=1)), pwm(14, [10, 4], r=34), gap=30),
             work=fam4(14, 10, 4), a=f"10 + 4 = 14, 4 + 10 = 14, 14 {M} 10 = 4, 14 {M} 4 = 10",
             notes=f"DO: Point to the red, then the yellow. SAY: '10 and 4 make 14.' Write 10 + 4 = 14 and 4 + 10 = 14: the parts swap. "
                   f"Cover the yellow with your hand: '14 {M} 4 = 10.' Cover the red: '14 {M} 10 = 4.' The whole comes first in a subtraction."),
        dict(wide=True, prompt="Write the fact family for the bar model.", svg=bar2(17, 11, 6, unit=16),
             work=fam4(17, 11, 6), a=f"11 + 6 = 17, 6 + 11 = 17, 17 {M} 11 = 6, 17 {M} 6 = 11",
             notes=f"SAY: 'The top bar is the whole: 17. The 2 bars below are the parts: 11 and 6.' Point part, part, whole for each add fact, "
                   f"then whole, part, part for each subtract fact. ASK: 'Which number is biggest? Where does it go?'"),
    ],
    wedo=[
        dict(prompt="Write 2 facts.", svg=pwm(18, [10, 8], r=30), work=fam2(18, 10, 8),
             a=f"8 + 10 = 18, 18 {M} 10 = 8",
             notes="Partner A points to the parts, B says the add facts. Swap for the subtract facts: whole first."),
        dict(prompt="Find the whole. Then write 2 facts.", svg=bar2(None, 4, 8, unit=18, h=70),
             work=add(4, 8) + sub(12, 4), a=f"12. 4 + 8 = 12, 12 {M} 4 = 8",
             notes="ASK: 'The parts are 4 and 8. What is the whole?' Count on from 8: 9, 10, 11, 12. Write 12 in the top bar."),
        dict(prompt="Circle the 2 facts that match the ten frames.", svg=nowrite(tfn(15, cell=22, add=3, frames=2, per=1)),
             work=choices(["15 + 3 = 18", f"15 {M} 3 = 18", f"18 {M} 15 = 3", "18 + 3 = 15"]), a=f"15 + 3 = 18 and 18 {M} 15 = 3",
             notes="ASK: 'What is the whole? 18. What are the parts? 15 and 3.' Test each fact: does the whole come first in a subtract fact?"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 2 facts.", svg=pwm(16, [10, 6], r=30), work=fam2(16, 10, 6),
             a=f"6 + 10 = 16, 16 {M} 10 = 6"),
        dict(stars=1, prompt="9 + 4 = 13. Write 2 more facts.", svg=nowrite(tfn(9, cell=22, add=4, frames=2, per=1)),
             work=add(4, 9) + sub(13, 4), a=f"4 + 9 = 13, 13 {M} 4 = 9"),
        dict(stars=1, prompt="Complete.", work=big(f"5 + 3 = 8") + big(f"15 + 3 = {SBOX}"), a="18"),
        dict(stars=2, prompt="Write 2 facts for the bar model.", svg=bar2(18, 11, 7, unit=15), work=fam2(18, 11, 7),
             a=f"7 + 11 = 18, 18 {M} 11 = 7"),
        dict(stars=2, prompt="Complete. The whole comes first.", svg=bar2(19, 4, 15, unit=14),
             work=add(eq_first=True) + sub(eq_first=True), a=f"19 = 4 + 15 (or 15 + 4), 15 = 19 {M} 4 (or 4 = 19 {M} 15)"),
        dict(stars=2, prompt="Circle the facts that match. Circle all that match.", svg=pwm(17, [10, 7], r=28),
             work=choices(["10 + 7 = 17", f"17 {M} 7 = 10", f"7 {M} 17 = 10", "7 + 10 = 17"]), a=f"10 + 7 = 17, 17 {M} 7 = 10, 7 + 10 = 17"),
        dict(stars=3, prompt=f"Saad says: “13 {M} 9 = 4, so 9 {M} 13 = 4.” Is Saad right?", svg=pwm(13, [9, 4], r=28),
             work=yes_no() + sub(13, 4), a=f"No. The whole comes first: 13 {M} 4 = 9."),
        dict(stars=3, wide=True, prompt="Make your own. The whole is 20.", svg=pwm(20, [None, None], r=28),
             work=two_col(add() + add(), sub() + sub()), a=f"Any 2 parts that make 20, e.g. 15 + 5 = 20, 5 + 15 = 20, 20 {M} 15 = 5, 20 {M} 5 = 15"),
    ],
    exit=[
        dict(wide=True, prompt="Write the fact family.", svg=pwm(15, [10, 5], r=30), work=fam4(15, 10, 5),
             a=f"10 + 5 = 15, 5 + 10 = 15, 15 {M} 10 = 5, 15 {M} 5 = 10"),
        dict(wide=True, prompt="6 + 2 = 8. True or false?", work=tf_rows("2 + 6 = 8", f"8 {M} 6 = 2", f"6 {M} 8 = 2"), a="True · True · False"),
    ],
)

# ---------- Guide D (Y1 Spr B2 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 9 · Related facts"
L["guide_url"] = "https://drive.google.com/file/d/1AjlEu557gt8kPh2-W7f2SDZ52KxtrcBf/view"
L["guide"] = {
    "Title": f"""<h4>Lesson in one sentence</h4><p>The same 3 numbers make a fact family: 2 add facts and 2 subtract facts. “___ and ___ make ___.”</p>
<div class="dnm"><b>Do not miss:</b> in an add fact the parts can swap (10 + 4 = 4 + 10). In a subtract fact the whole comes first (14 {M} 4, never 4 {M} 14).</div>
<h4>Key model</h4><p>Two ten frames, then the part-whole model, then the bar model (whole on top, parts below).</p>
<h4>Avoid</h4><p>The word “commutative”. Numbers over 20.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The parts can swap: 4 + 5 = 5 + 4.</li><li>Find the whole from 2 parts.</li><li>5 + 3 = 8, so 15 + 3 = 18.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find a whole from 2 parts, stay there. Run the instructional assistant pre-teach: drop 5 counters on a part-whole mat and say the facts.</div>""",
    "Learn": f"""<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>fact family</b> = the facts for the same 3 numbers</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What are the parts?”</li><li>“Can you swap the parts?”</li><li>“Which number comes first when we take away?”</li></ul>
<h4>Routine</h4><p>Point part, part, whole (add). Point whole, part, part (subtract). Say each fact aloud.</p>""",
    "I Do": f"""<h4>Teaching route</h4><ol><li>Ten frames: 10 red and 4 yellow make 14.</li><li>Write 2 add facts: swap the parts.</li><li>Cover a part: write 2 subtract facts, whole first.</li><li>Same facts from a bar model: whole on top.</li></ol>
<h4>Watch for</h4><ul><li><b>4 {M} 14:</b> “Can we take 14 away from 4? The whole comes first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the parts, B says the add facts. Swap for the subtract facts.</p>
<h4>Watch for</h4><ul><li><b>Circles 15 − 3 = 18:</b> “In a subtract fact the answer is a part, smaller than the whole.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and a part-whole mat on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: the fact family from a part-whole model. Leave the whole-first facts, Saad and “make your own” until the 4 facts are secure.</p>""",
    "Exit": f"""<h4>Exit ticket (about 4 minutes)</h4><ul><li>15, 10, 5: all 4 facts. Shows: links add and subtract.</li><li>6 + 2 = 8: true, true, false. Shows: the whole comes first in a subtract fact.</li></ul>
<h4>Show call</h4><p>“12 {M} 5 = 7. Write an add fact for the same family. How do you know?” (5 + 7 = 12: the same 3 numbers.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ and ___ make ___.” “The whole is ___. The parts are ___ and ___.”</p><h4>Support</h4><p>Ten frames, two colors of counters and a part-whole mat.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we swap the parts: 4 + 5 and 5 + 4.", steps=["Read 4 + 5 = 9.", "The parts swap: 5 + 4.", "The whole is still 9."],
        tools=[T((4, 5))], point="The parts can swap; the whole stays the same.", say="“4 and 5 make 9. Do 5 and 4 make 9?”",
        ell="Frame: “5 and 4 make ___.”", tier2="4 red and 5 yellow counters: turn the frame around.", watch="Counting again from 1. Response: “Same counters, same whole.”"),
    _gd(intro="In this problem we find the whole. The parts are 3 and 4.", steps=["Put 3 counters and 4 counters.", "Push them together.", "Count: 7."],
        tools=[PW(7, 3, 4)], point="The whole is both parts together.", say="“3 and 4 make ___.”", ell="Point: part, part, whole.",
        tier2="Real counters on a part-whole mat.", watch="Writing 1 (4 − 3). Response: “The whole is all of them.”",
        stuck="Gate: if a whole from 2 parts is shaky, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we use 5 + 3 = 8 to find 15 + 3.", steps=["5 + 3 = 8.", "15 is 10 and 5.", "10 and 8 make 18."],
        tools=[T((10, 5))], point="15 + 3 is 10 more than 5 + 3.", say="“5 + 3 = 8. What is 10 more?”", ell="Frame: “15 + 3 = ___.”",
        tier2="A full ten frame and 5 more, then add 3.", watch="Writing 8. Response: “Is there a full ten too?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: part, whole and fact family.", point="The same 3 numbers give 2 add facts and 2 subtract facts.",
                       ell="Pre-teach part, whole, fact family. Hands apart for the parts, hands together for the whole.",
                       student="“___ and ___ make ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: counters on a part-whole mat; move them, then write.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write 4 facts for 10, 4 and 14.",
        steps=["Count: 10 red and 4 yellow make 14.", "Add facts: 10 + 4 = 14, 4 + 10 = 14.", f"Cover the yellow: 14 {M} 4 = 10.", f"Cover the red: 14 {M} 10 = 4."],
        tools=[T((10, 4)), PW(14, 10, 4)], point="2 parts and a whole give 4 facts: the parts swap in add facts.", say="“The whole comes first when we take away.”",
        student=f"“10 and 4 make 14. 14 {M} 4 = 10.”", ell="Point part, part, whole as you read each fact.", tier2="Students build it with 2 colors of counters.",
        watch=f"Writing 4 {M} 14. Response: “Which is the whole? It comes first.”"),
    _gd(intro="In this problem we write 4 facts from a bar model.",
        steps=["Top bar: the whole, 17.", "Bottom bars: the parts, 11 and 6.", "Add: 11 + 6 = 17, 6 + 11 = 17.", f"Subtract: 17 {M} 11 = 6, 17 {M} 6 = 11."],
        tools=[BM(17, 11, 6)], point="A bar model shows the whole on top and the parts below: the same fact family.",
        say="“Which bar is the whole? It is the long one.”", student=f"“11 and 6 make 17. 17 {M} 6 = 11.”", ell="Trace the whole bar, then each part bar.",
        tier2="Build 17 with cubes: 11 red, 6 blue. Lay them under one long tower.", watch="Writing 11 + 17. Response: “Point: part, part, whole.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we write an add fact and a subtract fact for 10, 8 and 18.", steps=["Whole: 18. Parts: 10 and 8.", "Add: 8 + 10 = 18.", f"Subtract, whole first: 18 {M} 10 = 8.", "Say the other 2 facts aloud."],
        tools=[PW(18, 10, 8)], point="Same 3 numbers, 4 facts.", say="“Point to the parts. Now the whole.”", student=f"“10 and 8 make 18. 18 {M} 8 = 10.”",
        ell="Partners say each fact before writing.", tier2="A full ten frame and 8 more.", watch="Writing 18 + 8. Response: “18 is the whole. Add the parts.”"),
    _gd(intro="In this problem we find the whole. Then we write 2 facts.", steps=["Parts: 4 and 8.", "Count on from 8: 9, 10, 11, 12.", "Write 12 in the top bar.", f"Write 4 + 8 = 12 and 12 {M} 4 = 8."],
        tools=[BM("?", 4, 8)], point="The whole is the parts together.", say="“The parts are 4 and 8. What is the whole?”", student=f"“4 and 8 make 12.”",
        ell="Frame: “The whole is ___.”", tier2="4 cubes and 8 cubes: join and count.", watch="Writing 4 (8 − 4). Response: “The whole is all of it.”"),
    _gd(intro="In this problem we circle the 2 facts that match.", steps=["Whole: 18. Parts: 15 and 3.", "Read each fact.", "Same 3 numbers, whole in the right place? Circle it."],
        tools=[T((15, 3))], point="A subtract fact starts with the whole and ends with a part.", say="“Does the whole come first in this one?”",
        student=f"“15 + 3 = 18 matches. 18 {M} 15 = 3 matches.”", ell="Read each fact chorally.", tier2="Test each one with the counters.",
        watch=f"Circling 15 {M} 3 = 18. Response: “Can you take away and get more?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write 2 facts for 10, 6 and 16.", steps=["Whole: 16. Parts: 10 and 6.", "Add: 6 + 10 = 16.", f"Subtract, whole first: 16 {M} 10 = 6."],
        tools=[PW(16, 10, 6)], point="★ Fact family from a part-whole model.", ell="Frame: “10 and 6 make 16.”", tier2="Counters on a part-whole mat.",
        tell="“Add: part + part. Subtract: whole first.”", watch=f"Writing 6 {M} 16. Response: “Whole first.”"),
    _gd(intro="In this problem we use 9 + 4 = 13 to write 2 more facts.", steps=["Swap the parts: 4 + 9 = 13.", f"Take away the yellow: 13 {M} 4 = 9."],
        tools=[T((9, 4))], point="★ One fact gives the others.", ell="Point to the red and yellow.", tier2="Cover the yellow with a hand.",
        tell="“Use the same 3 numbers.”", watch="Writing 9 + 4 again. Response: “Swap the parts.”"),
    _gd(intro="In this problem we use 5 + 3 = 8 to find 15 + 3.", steps=["5 + 3 = 8.", "15 + 3 has 10 more.", "10 and 8 make 18."],
        tools=[T((10, 5))], point="★ A fact within 10 helps a fact within 20.", ell="Frame: “15 + 3 = ___.”", tier2="A full ten frame and 5, then 3 more.",
        tell="“Look at the ones: 5 + 3.”", watch="Writing 8. Response: “Where is the 10?”"),
    _gd(intro="In this problem we write 2 facts from a bar model.", steps=["Top: 18. Bottom: 11 and 7.", "Add: 7 + 11 = 18.", f"Subtract, whole first: 18 {M} 11 = 7."],
        tools=[BM(18, 11, 7)], point="★★ Bar model: whole on top.", ell="Trace the whole bar.", tier2="Cubes: 11 and 7 under a tower of 18.",
        tell="“The long bar is the whole.”", watch="Writing 11 + 18. Response: “Parts are the short bars.”"),
    _gd(intro="In this problem the whole comes first in every fact.", steps=["The whole is 19.", "19 = 4 + 15.", f"15 = 19 {M} 4."],
        tools=[BM(19, 4, 15)], point="★★ = means “is the same as”: the whole can come first.", ell="Read “19 is the same as 4 plus 15.”",
        tier2="Give the first number of each fact.", tell="“Read the = as “is the same as”.”", watch="Writing 23 = 4 + 19. Response: “Which is the whole?”"),
    _gd(intro="In this problem we circle all the facts that match. Assessments ask it this way.", steps=["Whole: 17. Parts: 10 and 7.", "Check each fact.", "Circle every one that matches."],
        tools=[PW(17, 10, 7)], point="★★ More than one can be right.", ell="Teach “all”: every one.", tier2="Read each fact; point to the numbers on the model.",
        tell="“There is more than one answer.”", watch=f"Circling 7 {M} 17 = 10. Response: “Whole first.”"),
    _gd(intro=f"In this problem we check Saad. Is 9 {M} 13 = 4?", steps=["The whole is 13.", "The whole comes first.", f"13 {M} 9 = 4, not 9 {M} 13.", "Circle No."],
        tools=[PW(13, 9, 4)], point="★★★ The parts can swap in add facts, not in subtract facts.", ell="Frame: “Saad is wrong because ___.”",
        tier2="9 counters: can you take 13 away?", tell="“Can you take 13 away from 9?”", watch="Circling Yes. Response: “Try it with counters.”",
        reveals="Knows the whole comes first. Skip if overloaded."),
    _gd(intro="In this problem we choose 2 parts that make 20. Then we write 4 facts.", steps=["Choose 2 parts that make 20.", "Write them in the circles.", "Write 2 add and 2 subtract facts."],
        tools=[PW(20, "?", "?"), T((10, 10))], point="★★★ Any 2 parts that make 20 give a fact family.", ell="Frame: “___ and ___ make 20.”",
        tier2="Give 2 full ten frames: move some counters to make 2 parts.", tell="“Check: do your parts make 20?”",
        watch="Parts that make 19 or 21. Response: “Count both parts together.”", reveals="Makes own fact family. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 4 facts for 10, 5 and 15.", steps=["Whole 15, parts 10 and 5.", "2 add facts.", "2 subtract facts."],
        tools=[PW(15, 10, 5)], point="Fact family from a part-whole model.", reveals="All 4 facts. Students who write 5 − 15 need tomorrow's pre-teach.",
        ell="Read aloud.", tier2="Read aloud; allow counters.", watch="Whole last in a subtract fact. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we decide true or false.", steps=["6 and 2 make 8.", "Check each fact.", "Whole first in subtract facts."],
        tools=[PW(8, 6, 2)], point="The whole comes first in a subtract fact.", reveals="True, true, false.", ell="Teach “true” (thumbs up) and “false” (thumbs down).",
        tier2="Read aloud; allow counters.", watch=f"Circling True for 6 {M} 8 = 2. Note it for tomorrow."),
]): p["guide"] = g

from defs._k_w09 import tfn as _tfn  # noqa: E402
finish(L, "In this lesson we will write related facts. We use 2 parts and a whole.",
       [W(f'Count the counters.<div class="vis">{_tfn(9, cell=30)}</div><p class="big">{SBOX}</p>', "9", "Count the counters.", "Number", "fluency"),
        W(f'Circle the <b>circle</b>.<div class="vis">{wshapes("tri", "square", "circle")}</div>', "the circle (3rd shape)", "Circle the circle.", "Shape", "last term"),
        W(f'Circle the <b>smaller</b> number.{choices([17, 12])}', "12", "Circle the smaller number: 17 or 12.", "Compare", "last month"),
        W(f'Count in 10s.<div class="vis">{trk([30, 40, None, 60], cell=62, h=58, fs=27)}</div>', "50", "Count in 10s: 30, 40, ___, 60", "Count in 10s", "last week")],
       "count, shape, compare, count in 10s",
       "Read every box aloud. Let students point first. Help: touch each counter; trace each shape with a finger; find both numbers on a number track; count in 10s on fingers.",
       {})

# Page cap (K: 4 pages). Kindergarten number sentences with 2-digit numbers fill a half-width cell, so the sheet keeps
# 1 I Do (ten frames), the bar-model fact family as the first We Do (full width), and short problems first in You Do.
_i, _w, _y = L["ido"], L["wedo"], L["youdo"]
_bar = _i[1]
_bar["notes"] = _bar["notes"]
L["ido"] = [_i[0]]
_w[1]["work"] = add(4, 8)
_w[1]["a"] = "12. 4 + 8 = 12"
_w[1]["guide"] = _w[1]["guide"].replace(f"Write 4 + 8 = 12 and 12 {M} 4 = 8.", "Write 4 + 8 = 12.").replace("Then we write 2 facts.", "Then we write the add fact.")
_w[1]["prompt"] = "Find the whole. Then write the add fact."
L["wedo"] = [_bar, _w[2], _w[1], _w[0]]
L["youdo"] = [_y[2], _y[0], _y[1], _y[5], _y[3], _y[4], _y[6], _y[7]]
# short first ★ and first ★★ (they stay on the sheet), test-style choices
L["youdo"][0] = dict(stars=1, prompt="4 + 3 = 7. What is 14 + 3? Circle it.", work=choices([7, 11, 17]), a="17",
    guide=_gd(intro="In this problem we use 4 + 3 = 7 to find 14 + 3.", steps=["4 + 3 = 7.", "14 is 10 and 4.", "10 and 7 make 17.", "Circle 17."],
              tools=[T((10, 4))], point="★ A fact within 10 helps a fact within 20: 14 + 3 is 10 more than 4 + 3.", ell="Frame: “14 + 3 = ___.”",
              tier2="A full ten frame and 4, then 3 more.", tell="“Look at the ones: 4 + 3.”", watch="Circling 7. Response: “Where is the 10?”"))
L["youdo"].insert(3, dict(stars=2, prompt=f"10 + 7 = 17. What is 17 {M} 7? Circle it.", work=choices([7, 10, 24]), a="10",
    guide=_gd(intro=f"In this problem we use 10 + 7 = 17 to find 17 {M} 7.", steps=["The whole is 17.", "The parts are 10 and 7.", "Take away the part 7: the other part is left.", "Circle 10."],
              tools=[PW(17, 10, 7), T((10, 7))], point="★★ An add fact tells you the subtract fact: take away one part, the other part is left.",
              ell=f"Frame: “17 {M} 7 = ___.”", tier2="A full ten frame and 7 more: cover the 7.", tell="“Same 3 numbers. Which part is left?”",
              watch="Circling 24 (adding). Response: “Take away makes it smaller.”")))
L["exit"] = [L["exit"][1], L["exit"][0]]
# Extra Practice cap (2 pages): 6 You Do problems in all
_y = L["youdo"]
L["youdo"] = [_y[0], _y[1], _y[3], _y[4], _y[5], _y[7]]
_y = L["youdo"]
_y[1] = dict(stars=1, prompt=f"6 + 4 = 10. What is 10 {M} 4? Circle it.", svg=nowrite(tfn(6, cell=30, add=4)), work=choices([4, 6, 14]), a="6",
    guide=_gd(intro=f"In this problem we use 6 + 4 = 10 to find 10 {M} 4.", steps=["The whole is 10.", "The parts are 6 and 4.", "Take away the 4 yellow: 6 are left.", "Circle 6."],
              tools=[T((6, 4)), PW(10, 6, 4)], point="★ Take away one part: the other part is left.", ell=f"Frame: “10 {M} 4 = ___.”",
              tier2="Cover the yellow counters with a hand.", tell="“Which part is left?”", watch="Circling 14. Response: “Take away makes it smaller.”"))
L["youdo"] = [_y[0], _y[1], _y[2], _y[3], _y[5]]
L["exit"] = L["exit"][:1]          # Kindergarten: one exit problem (Extra Practice cap); the fact family is in I Do and We Do
L["guide"]["Exit"] = (f"<h4>Exit ticket (about 3 minutes)</h4><ul><li>6 + 2 = 8: true, true, false. Shows: same 3 numbers, and the whole comes first in a subtract fact.</li></ul>"
                      f"<h4>Show call</h4><p>“12 {M} 5 = 7. Write an add fact for the same family. How do you know?” (5 + 7 = 12: the same 3 numbers.)</p>")


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _fam(w, a, b, model="part-whole", which="all"):
    """support: the fact family for whole w, parts a and b."""
    con = [f"Put {a} red and {b} yellow counters on a part-whole mat (or ten frames).", f"Push them together: {a} and {b} make {w}.",
           f"Cover the yellow: {w} {M} {b} = {a}. Cover the red: {w} {M} {a} = {b}."]
    vis = [f"Draw a {'bar model: whole on top' if model == 'bar' else 'part-whole model'}: {w}, then {a} and {b}.",
           f"Add: point part, part, whole: {a} + {b} = {w}.", f"Subtract: point whole, part, part: {w} {M} {a} = {b}."]
    return dict(concrete=con, visual=vis, say=f"“{a} and {b} make {w}. The parts can swap when we add. The whole comes first when we take away.”",
                ideas="Build the whole as a cube tower in 2 colors; snap it apart for the subtract facts.",
                tools=[PW(w, a, b) if model != "bar" else BM(w, a, b), T((a, b) if a <= 10 else (10, w - 10))])


_SUP = {
    "prereq": [dict(_fam(9, 4, 5), concrete=["Put 4 red and 5 yellow counters in a line.", "Count: 9.", "Turn the line around: 5 and 4. Still 9."],
                    say="“4 and 5 make 9. 5 and 4 make 9. The parts swap, the whole stays.”"),
               dict(_fam(7, 3, 4), concrete=["Put 3 counters and 4 counters on the part circles.", "Slide them into the whole circle.", "Count: 7."],
                    say="“3 and 4 make 7. The whole is both parts.”"),
               dict(concrete=["Show 5 + 3 on a ten frame: 8.", "Add a full ten frame next to it.", "Now 10 and 8: 18."],
                    visual=["Draw a full frame and 5 dots, then 3 more.", "Count on from 10: 18."], say="“5 + 3 = 8, so 15 + 3 = 18. The 10 stays.”",
                    tools=[T((10, 5)), {"k": "numberline", "from": 10, "to": 20, "labels": "all", "jumps": [[15, 18, "+3"]]}])],
    "ido": [_fam(14, 10, 4)],
    "wedo": [_fam(17, 11, 6, "bar"),
             dict(_fam(18, 15, 3), visual=["Write the 3 numbers: 15, 3, 18.", "Check each card: same 3 numbers?", "Subtract cards must start with 18."],
                  say="“15 + 3 = 18 and 18 − 15 = 3 match. You cannot take away and get more.”"),
             dict(_fam(12, 4, 8, "bar"), concrete=["Put 4 red and 8 yellow cubes in a tower.", "Count on from 8: 9, 10, 11, 12.", "The whole is 12: 4 + 8 = 12."]),
             _fam(18, 10, 8)],
    "youdo": [dict(concrete=["Show 4 + 3 on a ten frame: 7.", "Add a full ten frame next to it.", "Now 10 and 7: 17."],
                   visual=["Draw a full frame, 4 dots and 3 more.", "Count on from 10: 17."], say="“4 + 3 = 7, so 14 + 3 = 17.”",
                   tools=[T((10, 4)), {"k": "numberline", "from": 10, "to": 20, "labels": "all", "jumps": [[14, 17, "+3"]]}]),
              dict(_fam(10, 6, 4), say="“6 and 4 make 10. Take away the 4 yellow: 6 are left.”"),
              dict(_fam(17, 10, 7), say="“10 and 7 make 17. Take away the 7: the 10 is left.”"),
              _fam(17, 10, 7, "bar"),
              dict(_fam(13, 9, 4), concrete=["Put 9 counters out.", "Try to take 13 away: you cannot.", "Start with the whole, 13. Take away 4: 9 left."],
                   say="“The whole comes first: 13 − 4 = 9. Saad is not right.”")],
    "exit": [dict(_fam(8, 6, 2), visual=["Draw the part-whole model: 8, then 6 and 2.", "Check each fact: same numbers, whole first when we take away.", "6 − 8 starts with a part: False."],
                  say="“2 + 6 = 8 true. 8 − 6 = 2 true. 6 − 8 = 2 false: the whole comes first.”")],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count counters on a ten frame.", steps=["Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Write 9."], point="1 box is empty: 9 is 1 less than 10.",
        ell="Frame: “There are 9 counters.”", tier2="Real counters on a ten frame.", watch="Writing 10. Response: “Is every box full?”", tools=[{"k": "tenframe", "count": 9}],
        support=dict(concrete=["Put 9 counters on a ten frame.", "Count on from 5."], visual=["Cross each dot as you count."], say="“5 and 4 more is 9.”", tools=[{"k": "tenframe", "count": 9}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round one.", "Circle it."], point="A circle is round with no corners.",
        ell="Frame: “This is a circle.”", tier2="Trace real shapes.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
        support=dict(concrete=["Give a triangle, square and circle block.", "Feel for corners: no corners is the circle."], visual=["Dot each corner. No dots: circle."],
                     say="“A circle is round.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Read 17 and 12.", "Both have 1 ten. Compare the ones: 7 and 2.", "Circle 12."], point="12 comes before 17, so 12 is smaller.",
        ell="Frame: “12 is smaller than 17.”", tier2="Find both on a number track.", watch="Circling 17. Response: “Which comes first when we count?”",
        tools=[{"k": "compare", "a": 17, "b": 12}],
        support=dict(concrete=["Make 17 and 12 with a full ten frame and loose counters.", "Compare the loose counters: 7 and 2."], visual=["Ring 12 and 17 on a track. 12 comes first."],
                     say="“12 is smaller than 17.”", tools=[{"k": "compare", "a": 17, "b": 12}, {"k": "numbertrack", "from": 10, "to": 18}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 30, 40.", "Add 1 more ten: 50.", "Check: then 60."], point="Counting in 10s adds a whole ten each time.",
        ell="Frame: “After 40 comes 50.”", tier2="Put out ten rods one at a time.", watch="Writing 41. Response: “1 more ten.”",
        tools=[{"k": "hundred", "window": [21, 70], "shade": [30, 40, 60]}],
        support=dict(concrete=["Put out 4 ten rods: 40.", "Add 1 more rod: 50."], visual=["Point down the 10s column of a hundred square: 30, 40, 50, 60."],
                     say="“30, 40, 50, 60.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Related facts with teen numbers (10 + 4 = 14, 14 - 10 = 4) are Grade 1 (1.OA.B.3, 1.OA.B.4, 1.OA.C.6)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The 4 related facts come from 1 part-whole: the fact family (part-whole model with its 4 facts, each tap-to-show)
# first; the two parts in two colours on ten frames (cover one colour to take it away) second; the bar model (when the
# page uses one) or the counters on a part-whole mat (planned partmat) third. "4 + 3 = 7, so 14 + 3": a full ten frame
# and the jump on a number line from 14.
from lessons import set_best, set_support_tools  # noqa: E402
FF = lambda w, a, b: {"k": "factfamily", "whole": w, "parts": [a, b]}
TF = lambda a, b: dict({"k": "tenframe", "count": a, "count2": b}, **({"frames": 2} if a + b > 10 else {}))
BM = lambda w, a, b, **k: dict({"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, b]}, **k)
PM = lambda w, a, b, **k: dict({"k": "partmat", "whole": w, "parts": [a, b], "start": "whole"}, **k)
TEN = lambda a, b: [{"k": "tenframe", "count": 10, "count2": a, "frames": 2}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "jumps": [[10 + a, 10 + a + b, f"+{b}"]], "marks": [{"at": 10 + a + b, "show": "?", "answer": 10 + a + b}]}, {"k": "rekenrek", "beads": 20, "show": 10 + a}]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 9}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "compare", "a": 17, "b": 12}, {"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 18, "marker": 12}],
        [{"k": "hundred", "window": [21, 70], "shade": [30, 40, 60], "hide": [50]}, {"k": "rod", "n": 5}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "marks": [30, 40, {"at": 50, "show": "?", "answer": 50}, 60]}],
    ],
    "prereq": [
        [TF(4, 5), FF(9, 4, 5), {"k": "cube", "towers": [4, 5]}],
        [{"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}, TF(3, 4), PM(7, 3, 4, start="parts")],
        TEN(5, 3),
    ],
    "ido": [[FF(14, 10, 4), TF(10, 4), PM(14, 10, 4)]],
    "wedo": [
        [BM(17, 11, 6), FF(17, 11, 6), TF(11, 6)],
        [FF(18, 15, 3), TF(15, 3), {"k": "equationbalance", "left": "18 + 3", "right": "15", "show": "numbers"}],
        [BM("?", 4, 8, answer=12), TF(4, 8), FF(12, 4, 8)],
        [FF(18, 10, 8), TF(10, 8), PM(18, 10, 8)],
    ],
    "youdo": [
        TEN(4, 3),
        [FF(10, 6, 4), TF(6, 4), PM(10, 6, 4, hide="part")],
        [FF(17, 10, 7), TF(10, 7), PM(17, 10, 7, hide="part")],
        [FF(17, 10, 7), TF(10, 7), BM(17, 10, 7)],
        [FF(13, 9, 4), TF(9, 4), PM(13, 9, 4)],
    ],
    "exit": [[FF(8, 6, 2), TF(6, 2), PM(8, 6, 2)]],
})
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"]}),
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 18, "marker": 12}),
        ({"k": "rod", "n": 5}, {"k": "hundred", "window": [21, 70], "shade": [30, 40, 50, 60]}),
    ],
    "prereq": [(TF(4, 5), FF(9, 4, 5)), (PM(7, 3, 4, start="parts"), FF(7, 3, 4)), ({"k": "tenframe", "count": 10, "count2": 8, "frames": 2}, TEN(5, 3)[1])],
    "ido": [(PM(14, 10, 4), FF(14, 10, 4))],
    "wedo": [(PM(17, 11, 6), BM(17, 11, 6)), (PM(18, 15, 3), FF(18, 15, 3)), ({"k": "cube", "towers": [4, 8]}, BM(12, 4, 8)), (PM(18, 10, 8), FF(18, 10, 8))],
    "youdo": [({"k": "tenframe", "count": 10, "count2": 4, "frames": 2}, TEN(4, 3)[1]), (PM(10, 6, 4), FF(10, 6, 4)), (PM(17, 10, 7), FF(17, 10, 7)),
              (PM(19, 4, 15), BM(19, 4, 15)), ({"k": "counters", "n": 13, "rows": 9}, FF(13, 9, 4))],
    "exit": [(PM(8, 6, 2), FF(8, 6, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the circle.', at=3, correct_when='Points to the circle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 12], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'compare', 'a': 17, 'b': 12}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[40, 50, 60], answer=50, correct_when='Shows the 50 card: 50', tool={'k': 'hundred', 'window': [21, 70], 'shade': [30, 40, 60], 'hide': [50]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 4, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': '?', 'parts': [3, 4], 'answer': 7}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='10 + 4 = 14, 4 + 10 = 14, 14 − 10 = 4, 14 − 4 = ___', correct_when='Says it (or points while the adult says it): 10 + 4 = 14, 4 + 10 = 14, 14 − 10 = 4, 14 − 4 = 10', tool={'k': 'factfamily', 'whole': 14, 'parts': [10, 4]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='11 + 6 = 17, 6 + 11 = 17, 17 − 11 = 6, 17 − 6 = ___', correct_when='Says it (or points while the adult says it): 11 + 6 = 17, 6 + 11 = 17, 17 − 11 = 6, 17 − 6 = 11', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 17, 'parts': [11, 6]}),
        dict(mode='point', prompt='Point to the 2 facts that match the ten frames.', correct_when='Points to 15 + 3 = 18 and 18 − 15 = 3', tool={'k': 'factfamily', 'whole': 18, 'parts': [15, 3]}),
        dict(mode='point', prompt='Point to the whole.', correct_when='Points to 12. 4 + 8 = 12', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [4, 8], 'answer': 12}),
        dict(mode='say', prompt='Say the number sentence.', frame='8 + 10 = 18, 18 − 10 = ___', correct_when='Says it (or points while the adult says it): 8 + 10 = 18, 18 − 10 = 8', tool={'k': 'factfamily', 'whole': 18, 'parts': [10, 8]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'factfamily', 'whole': 10, 'parts': [6, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'factfamily', 'whole': 17, 'parts': [10, 7]}),
        dict(mode='point', prompt='Point to the facts that match.', correct_when='Points to 10 + 7 = 17, 17 − 7 = 10, 7 + 10 = 17', tool={'k': 'factfamily', 'whole': 17, 'parts': [10, 7]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The whole comes first: 13 − 4 = 9.', tool={'k': 'factfamily', 'whole': 13, 'parts': [9, 4]}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True · True · False', tool={'k': 'factfamily', 'whole': 8, 'parts': [6, 2]}),
    ],
})
