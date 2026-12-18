"""G1 · Subtract from a 10.
Sources: WRM Y2 Autumn Block 2 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: full ten frames with the
taken-away counters crossed out, and a big ones number line from the multiple of 10."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_w10 import tf_take, bridge_line as _bridge_line, packs10, eq, eqs


def if_then(a=None, b=None, c=None, d=None, e=None):
    """the bond fact, then the fact it helps with, one short line each (fits a half-width cell): 10 − a = b, c − d = e."""
    v = lambda x: SBOX if x is None else str(x)
    return f'<p class="frame">10 − {v(a)} = {v(b)}</p><p class="frame">{v(c)} − {v(d)} = {v(e)}</p>'


def bridge_line(*a, **k):
    """the W10 ones number line; with no jumps drawn, the empty band above the line is cropped so the picture grows."""
    s = _bridge_line(*a, **k)
    if not k.get("hops"):
        import re
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"', s)
        if m:
            h = float(m.group(2)) - 56
            s = s.replace(m.group(0), f'viewBox="0 56 {m.group(1)} {h:g}" width="{m.group(3)}" height="{h:g}"', 1)
    return s

L = dict(
    id="G1_Subtract_from_a_10", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numberline", "rod", "cube"],
    grade="Grade 1",
    title="Subtract from a 10",
    ican="I can use a bond to 10 to subtract from 10, 20, 30 and more.",
    ccss="1.OA.C.6, 2.NBT.B.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 11",
    warm_domains=["Time", "Money", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'What day comes before <b>Thursday</b>?{choices(["Wednesday", "Friday"])}', a="Wednesday", slide="What day comes before Thursday? Wednesday or Friday?"),
             high=dict(q=f'1 hour after 4 o’clock is<p class="big">{SBOX} o’clock</p>', a="5 o’clock", slide="1 hour after 4 o’clock is ___ o’clock")),
        dict(low=dict(q=f'Which coin is worth more?{choices(["5 dh", "1 dh"])}', a="5 dh", slide="Which coin is worth more: 5 dh or 1 dh?"),
             high=dict(q=f'2 coins of 5 dh =<p class="big">{SBOX} dirhams</p>', a="10", slide="2 coins of 5 dh = ___ dirhams")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["a spoon", "a bus"])}', a="a bus", slide="Which is longer: a spoon or a bus?"),
             high=dict(q=f'Put a bus, a pen and a table in order, shortest first. Which is in the <b>middle</b>?{choices(["a bus", "a pen", "a table"])}', a="a table (pen, table, bus)", slide="Put a bus, a pen and a table in order, shortest first. Which is in the middle?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>. <div class="vis">{svg.shapes_row()}</div>', a="the triangle", slide="Circle the triangle."),
             high=dict(q=f'A square has {SBOX} corners.', a="4", slide="A square has ___ corners.")),
    ],
    prereq=[
        dict(q=f'<p class="big">4 + {SBOX} = 10</p>', a="6", slide="4 + ___ = 10"),
        dict(q=f'<div class="vis">{tf_take(1, 0, cell=34)}</div><p class="big">10 − 5 = {SBOX}</p>', a="5", slide="10 − 5 = ___"),
        dict(q=f'<p class="big">50 = {SBOX} tens</p>', a="5", slide="How many tens in 50?"),
    ],
    intro=dict(
        vocab=[("bond to 10", "2 numbers that make 10"), ("multiple of 10", "10, 20, 30, 40 ..."), ("ten fewer", "1 ten less")],
        svg=tf_take(2, 4, cell=40),
        rule="Use the bond to 10 for the ones. There is 1 ten fewer. 20 − 4 = 16.",
        stem="If 10 − ___ = ___, then ___ − ___ = ___.",
    ),
    ido=[
        dict(prompt="Use the ten frames. Work out 20 − 1.", svg=tf_take(2, 1, cell=34, per=1),
             work=if_then(1, None, 20, 1, None), a="If 10 − 1 = 9, then 20 − 1 = 19.",
             notes="SAY: 'The ten frames show 20. Cross out 1.' ASK: 'How many are left in this frame? 9. And a full ten.' Mo says: 'I used my bonds to 10.' 10 − 1 = 9, so 20 − 1 = 19."),
        dict(prompt="Use the ten frames. Use 10 − 4 to work out 20 − 4.", svg=tf_take(2, 4, cell=34, per=1),
             work=if_then(4, None, 20, 4, None), a="If 10 − 4 = 6, then 20 − 4 = 16.",
             notes="THINK ALOUD: '4 and 6 make 10. So 10 − 4 = 6.' Point to the full frame: 'one ten stays.' '20 − 4 = 16. The ones come from the bond. There is one ten fewer.'"),
        dict(prompt="What pattern do you spot?", work=eqs("10 − 4 = {B}", "20 − 4 = {B}", "30 − 4 = {B}"), a="6 · 16 · 26",
             notes="SAY: '10 − 4 = 6.' Add a full ten frame each time. ASK: 'What stays the same? The ones: 6. What changes? The tens go up by 1.' Next: 40 − 4 = 36."),
    ],
    wedo=[
        dict(prompt="Reem works out 80 − 4. Use 10 − 4 to help.", svg=bridge_line(70, 80, hops=[(80, 76)], unit=40),
             work=if_then(4, None, 80, 4, None), a="If 10 − 4 = 6, then 80 − 4 = 76.",
             notes="ASK: 'Could Reem use ten frames? Reem would need 8 frames. Too many!' Jump back 4 from 80. 'The bond 6 gives the ones. One ten fewer: 70s.' 76."),
        dict(prompt="Use the number line. Work out 80 − 6.", svg=bridge_line(70, 80, unit=40, write=True),
             work=eq("80 − 6 = {B}"), a="80 − 6 = 74",
             notes="Partners: A draws the jump back 6, B says 'If 10 − 6 = 4, then 80 − 6 = 74.' Swap roles for 80 − 3 = 77."),
        dict(prompt="Tamim says: “20 − 7 = 23 and 30 − 7 = 33.” What mistake has Tamim made? Write the answers.",
             work=eqs("20 − 7 = {B}", "30 − 7 = {B}"), a="Tamim forgot the tens. Take away makes it smaller: 13 and 23.",
             notes="ASK: '20 take away 7. Can the answer be more than 20?' (no). 'Tamim has not thought about the tens.' 10 − 7 = 3, so 20 − 7 = 13 and 30 − 7 = 23."),
        dict(prompt="Dana has 6 packs of 10 candies. Dana gives 3 to Jassim and 4 to Khadija. 1. Find how many Dana gives. 2. Find how many are left.", svg=packs10(6),
             work=True, a="3 + 4 = 7 given away. 60 − 7 = 53.",
             notes="ASK: 'How many candies? 60. How many given away? 3 and 4 is 7.' 'If 10 − 7 = 3, then 60 − 7 = 53.' ASK: 'Did everyone use the same method?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the ten frame.", svg=tf_take(1, 0, cell=34),
             work=eqs("10 − 2 = {S} &nbsp; 10 − 5 = {S}", "10 − 8 = {S} &nbsp; 10 − 3 = {S}"), a="8 · 5 · 2 · 7"),
        dict(stars=1, prompt="Use the ten frames.", svg=tf_take(2, 0, cell=30, per=1),
             work=eqs("20 − 2 = {S}", "20 − 8 = {S}"), a="18 · 12"),
        dict(stars=1, prompt="Use the number line.", svg=bridge_line(35, 40, unit=48),
             work=eqs("40 − 1 = {S}", "40 − 4 = {S}"), a="39 · 36"),
        dict(stars=2, prompt="Use the bond to 10. Work out 70 − 6.", work=if_then(6, None, 70, 6, None), a="10 − 6 = 4, so 70 − 6 = 64"),
        dict(stars=2, prompt="Complete. What do you notice?", work=eqs("10 − 3 = {B}", "20 − 3 = {B}", "30 − 3 = {B}", "40 − 3 = {B}"), a="7 · 17 · 27 · 37: the ones stay 7, the tens go up by 1."),
        dict(stars=2, prompt="Complete. What do you notice?", work=eqs("60 − 9 = {B}", "60 − 8 = {B}", "60 − 7 = {B}", "60 − 6 = {B}"), a="51 · 52 · 53 · 54: take 1 less, the answer is 1 more."),
        dict(stars=3, prompt="Amal says: “4 and 6 are a bond to 10, so 50 − 4 = 56.” What mistake has Amal made?",
             work=lines(1) + eq("50 − 4 = {B}"), a="Amal did not take away a ten. The answer must be smaller than 50. 50 − 4 = 46."),
        dict(stars=3, prompt="Pens come in boxes of 10. Rashid buys 5 boxes. Rashid gives 6 pens to Joud. 1. Find how many pens Rashid buys. 2. Find how many are left.", svg=packs10(5),
             work=True, a="5 boxes = 50 pens · 50 − 6 = 44 pens left"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 50 − 6. Use 10 − 6 to help.", svg=tf_take(5, 0, cell=32, per=3),
             work=if_then(6, None, 50, 6, None), a="If 10 − 6 = 4, then 50 − 6 = 44."),
        dict(wide=True, prompt="Badr writes 40 − 9 = 31 and 30 − 9 = 39. Which one is wrong? Why?",
             work='<p class="frame"><span class="pick">40 − 9 = 31</span> <span class="pick">30 − 9 = 39</span></p>' + eq("30 − 9 = {B}"),
             a="30 − 9 = 39 is wrong: the answer must be smaller than 30. 30 − 9 = 21."),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 11 · Subtract from a 10"
L["guide_url"] = "https://drive.google.com/file/d/1lXdF1E0oP5L03krvkI16doTeT-WXMhDV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A bond to 10 lets you subtract a 1-digit number from any multiple of 10: the ones come from the bond, the tens go down by 1: “If 10 − 6 = 4, then 50 − 6 = 44.”</p>
<div class="dnm"><b>Do not miss:</b> there is one ten fewer (50 − 6 = 44, not 56). Taking away makes the number smaller.</div>
<h4>Key model</h4><p>Full ten frames with the part crossed out, then a number line for bigger numbers.</p>
<h4>Avoid</h4><p>Counting back in ones for big numbers. Base 10 (a rod cannot be broken here). Column subtraction.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Each box reviews an earlier skill (last week, last month, last term, fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bond to 10: 4 + 6 = 10.</li><li>Subtract within 10: 10 − 5 = 5.</li><li>Tens in a multiple of 10: 50 = 5 tens.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not instant, stay here. Run the instructional assistant pre-teach: ten frame 10 − 3, then two ten frames 20 − 3.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bond to 10</b> = 2 numbers that make 10</li><li><b>multiple of 10</b> = 10, 20, 30 ...</li><li><b>ten fewer</b> = 1 ten less</li></ul>
<h4>Teacher words</h4><ul><li>“What is the bond to 10 for this number?”</li><li>“The ones come from the bond. There is one ten fewer.”</li><li>“Do we need to count in ones? Is there a quicker way?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say the bond, write the fact. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap the bond: 6 + 4 = 10, so 10 − 4 = 6.</li><li>Model 20 − 4 on ten frames.</li><li>Name the rule: ones from the bond, one ten fewer.</li><li>Say the pattern aloud: 10 − 4 = 6, 20 − 4 = 16, 30 − 4 = 26.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong bond:</b> back to the ten frame: fill 10, cross out the part, count what is left.</li><li><b>20 − 4 = 24:</b> “Take away. Bigger or smaller?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the bond, partner B says the “If ..., then ...” sentence. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts back in ones for 80 − 4:</b> “Use the bond: 10 − 4 = 6, so 80 − 4 = 76.”</li><li><b>Tamim's 20 − 7 = 23:</b> “Numbers get smaller when we take away. Think about the tens.”</li></ul>
<h4>If stuck</h4><p>Give the bond as a forced choice: “Is 6's partner 3 or 4?” Then finish 50 − 6.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and a 0 to 100 number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: bond for the ones, one ten fewer, for 10 − and 20 −. Leave the ★★★ mistake and the pens story until the bond strategy is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50 − 6: if 10 − 6 = 4, then 50 − 6 = 44. Shows: bond for the ones, tens down by 1.</li><li>Badr: 30 − 9 = 39 is wrong; it is 21. Shows: reasons about the tens.</li></ul>
<h4>Show call</h4><p>Show Badr's 90 − 3 = 93: “What mistake has Badr made? Fix it.” (87: one ten fewer)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If 10 − ___ = ___, then ___ − ___ = ___.”</p><h4>Support</h4><p>Ten frames, counters and a number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.", steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Know the bond to 10.", say="“4 and what make 10?”", ell="Frame: “4 and ___ make 10.” Choral, then partners.",
        tier2="Fill a ten frame with 4 counters and count the empty squares.", watch="Answering 14 (added). Response: “The whole is 10. What is the missing part?”"),
    _gd(point="Subtract from 10 on a ten frame.", say="“10 take away 5?”", ell="Point to the crossed counters: “taken away”. Frame: “10 take away 5 is ___.”",
        tier2="Cover the crossed counters and count the rest.", watch="Counting the crossed counters. Response: “Count only the ones that are left.”"),
    _gd(point="A multiple of 10 is a number of tens.", say="“How many tens make 50?”", ell="Count in 10s together, holding up a finger per ten.",
        tier2="Show 5 ten rods and count them in tens.", watch="Saying 50 or 0. Response: “Count the rods: 10, 20, 30, 40, 50. How many rods?”",
        stuck="Gate: if bonds to 10 are not instant, run the instructional assistant pre-teach (10 − 3, then 20 − 3 on ten frames) first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The bond to 10 gives the ones; there is one ten fewer.",
                       ell="Pre-teach 3 words only: bond to 10, multiple of 10, ten fewer. Point to the full frame for “a ten”.",
                       student="“If 10 − 4 = 6, then 20 − 4 = 16.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill 2 real ten frames, take 4 counters from one, keep the full ten.")
for p, g in zip(L["ido"], [
    _gd(point="Use 10 − 1 = 9 to work out 20 − 1.", say="“Mo used the bonds to 10.”", student="“If 10 − 1 = 9, then 20 − 1 = 19.”",
        ell="Point to each frame: “a full ten” and “9 left”. Students echo.", tier2="Students cross out 1 counter on real ten frames.",
        watch="Writing 21. Response: “We take away. Is 21 more or less than 20?”"),
    _gd(point="Ones from the bond, one ten fewer.", say="“4 and 6 make 10, so 10 − 4 = 6.”", student="“If 10 − 4 = 6, then 20 − 4 = 16.”",
        steps="1. Find the bond: 4 and 6. 2. 10 − 4 = 6. 3. One full ten is left. 4. 20 − 4 = 16.",
        ell="Teach “ten fewer” with 2 frames: take 1 frame away.", tier2="Cover the full frame with a card, work out 10 − 4, then uncover.",
        watch="Writing 26 (adding the ten back on). Response: “We started with 2 tens. Now there is 1 ten.”"),
    _gd(point="The pattern: ones stay, tens go up by 1.", say="“What stays the same? What changes?”", student="“The ones are 6 every time. The tens go up.”",
        ell="Frame: “The ones stay ___. The tens go up.”", tier2="Build each one with real ten frames, adding a full frame each time.",
        watch="Writing 6, 6, 6. Response: “How many full tens are left now?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="A number line for big numbers.", say="“Do we need 8 ten frames? Is there a quicker way?”", student="“If 10 − 4 = 6, then 80 − 4 = 76.”",
        ell="Point to 80, then the jump: “back 4”. Frame: “80 take away 4 is ___.”", tier2="Count back on the line with a finger: 79, 78, 77, 76.",
        watch="Landing on 84. Response: “Take away jumps go back, to the left.”"),
    _gd(point="Use the bond and check on the line.", say="“What is the bond to 10 for 6?”", ell="Partners: A draws, B says the sentence.",
        tier2="Forced choice: “Is 6's partner 3 or 4?”", watch="Writing 86 or 76. Response: “Jump back 6, one at a time. Where do you land?”"),
    _gd(point="Taking away makes the number smaller.", say="“20 take away 7. Can the answer be more than 20?”", student="“Tamim has not thought about the tens.”",
        ell="Pre-teach “mistake”. Frame: “Tamim is wrong because ___.”", tier2="Show 20 on 2 ten frames and take away 7.",
        watch="Agreeing with Tamim (23). Response: “Point to the minus sign. Bigger or smaller?”"),
    _gd(point="Solve a story: add what is given away, then subtract.", say="“How many altogether? How many given away?”", ell="Read the story twice. Teach “gives” and “left”.",
        tier2="Chunk it: first 3 + 4 = 7, then 60 − 7.", watch="Doing 60 − 3 only. Response: “Khadija got candies too. How many in all were given?”",
        stuck="Jump back 3, then 4, on the number line."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Subtract from 10 using the frame.", steps="1. Look at the full frame. 2. Cover the number you take away. 3. Count what is left. 4. Write it.",
        tell="“Use your bonds to 10. 2 and 8 make 10.”", ell="Frame: “10 take away 2 is ___.”", tier2="Put real counters on the frame and remove them.",
        watch="Writing 12 (added). Response: “Take away means fewer.”"),
    _gd(point="Subtract from 20: one full ten stays.", steps="1. Use the bond: 10 − 2 = 8. 2. One full ten stays. 3. Write 18.",
        tell="“The answers to Q1 help. Add a ten to each one.”", ell="Frame: “If 10 − 2 = 8, then 20 − 2 = 18.”",
        tier2="Cover the left frame and do the right frame first.", watch="Writing 8 (forgot the full ten). Response: “Is the left frame still there?”"),
    _gd(point="Count back from a ten on the line.", steps="1. Put your finger on 40. 2. Jump back 1 at a time. 3. Write where you land.",
        tell="“Go back, to the left. The answers are in the 30s.”", ell="Say each jump aloud: “39, 38 ...”", tier2="Use a real number line strip and a counter.",
        watch="Starting the count on 40 (40 − 2 = 39). Response: “Count the jumps, not the numbers.”"),
    _gd(point="★★ Use the If ... then sentence.", steps="1. Find the bond: 10 − 6 = 4. 2. The ones are 4. 3. One ten fewer: 70 is 60s. 4. 64.",
        tell="“The bond gives the ones. Check: is it smaller?”", ell="Read the sentence aloud with a partner before writing.",
        tier2="Give the bond first: “6 and 4 make 10.”", watch="Writing 74 or 76. Response: “70 take away 6. One ten fewer, so it is in the 60s.”"),
    _gd(point="★★ Spot the pattern across tens.", steps="1. Do 10 − 3 = 7. 2. Each line has one more ten. 3. Write 17, 27, 37.",
        tell="“The ones stay the same. Look at the tens.”", ell="Frame: “The ones stay 7. The tens go up by 1.”",
        tier2="Build each with ten frames.", watch="Writing 13, 23 (adding). Response: “Take away. Use 10 − 3 = 7.”"),
    _gd(point="★★ Take away 1 less, the answer is 1 more.", steps="1. 60 − 9: bond 10 − 9 = 1, so 51. 2. Next take away 8: 52. 3. Keep going.",
        tell="“Each time we take away 1 less. Look at the answers.”", ell="Frame: “I take away less, so I have more.”",
        tier2="Use the number line 50 to 60.", watch="Answers going down. Response: “We take away less each time. Is there more left or less?”",
        reveals="Sees the pattern. Skip if overloaded."),
    _gd(point="★★★ Find the mistake: one ten fewer.", steps="1. 10 − 4 = 6, so the ones are 6. 2. Take away makes it smaller than 50. 3. 50 − 4 = 46.",
        tell="“Check: is the answer smaller than 50?”", ell="Frame: “Amal is wrong because the answer must be smaller.”",
        tier2="Show 5 full ten frames and cross out 4.", watch="Agreeing with 56. Response: “You had a 10, then took some away. Bigger or smaller?”",
        reveals="Understands why the tens go down. Skip if overloaded."),
    _gd(point="★★★ Story: 5 boxes of 10, give away 6.", steps="1. 5 boxes of 10 is 50. 2. Give away 6: 50 − 6. 3. If 10 − 6 = 4, then 50 − 6 = 44.",
        tell="“First find how many pens. Then take away.”", ell="Read aloud twice. Teach “box of 10” and “left”.",
        tier2="Count the boxes in tens first.", watch="Answering 5 − 6 or 56. Response: “How many pens in 5 boxes?”",
        reveals="Uses the strategy in a story. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Bond for the ones, one ten fewer.", reveals="Uses the bond (4) and finds 44. Writing 56 shows the tens were not reduced.",
        ell="Read the question aloud. Point to the sentence frame.", tier2="Read aloud; allow ten frames.",
        watch="Writing 56. Note it; do not correct during the exit ticket."),
    _gd(point="Reason about the tens.", reveals="Spots 30 − 9 = 39 is too big and fixes it: 21.", ell="Teach “wrong” and “why” before they start.",
        tier2="Read aloud; allow a number line.", watch="Circling 40 − 9 = 31. Note it for tomorrow."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb29): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, calc as _calc, picks as _picks
from defs._yb01 import w4 as _w4
from lessons import coins_svg
L["student_intro"] = "In this lesson we will subtract from 10, 20, 30 and more. We use a bond to 10. There is 1 ten fewer."
L["warm4"], L["warm"] = _w4([
    W(f'<p class="big">4 + 4 = {BOX}</p>', "8", "4 + 4 = ___", "Add", "fluency"),
    W(f'What day comes after <b>Monday</b>?{_picks("Tuesday", "Sunday")}', "Tuesday", "What day comes after Monday? Tuesday or Sunday?", "Time", "last term"),
    W(f'How much money?{coins_svg([10, 10, 5], grade="Grade 1")}<p class="frame">{BOX} dirhams</p>', "25 dirhams", "10 dh + 10 dh + 5 dh = ___ dirhams", "Money", "last month"),
    W(_calc("47 + 6"), "53", "47 + 6 = ___", "Add", "last week", calc=True),
])
# yb29: fewer problems so the sheet keeps 5 pages and Extra Practice 2. Left out: I Do 20 − 1 and the 10 − 4 pattern, We Do 80 − 6,
# You Do 10 − ... and the two pattern sets (the same skills are in the problems kept).
L["ido"] = L["ido"][1:2]
L["wedo"] = [L["wedo"][0], L["wedo"][2], L["wedo"][3]]
_y = L["youdo"]
L["youdo"] = [_y[1], _y[2], _y[3], _y[6], _y[7]]
TF = lambda a, b=0: {"k": "tenframe", "count": a, "count2": b}
def NL(a, b, jumps=()):
    return {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "jumps": [[f, t, f"−{f - t}"] for f, t in jumps]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we find the bond to 10 for 4.", tools=[TF(4)], steps=["Show 4 on the ten frame.", "Count the empty squares: 6.", "Write 6."]),
        dict(intro="In this problem we take 5 from 10.", tools=[TF(10)], steps=["10 counters.", "Cross out 5.", "5 are left."]),
        dict(intro="In this problem we count the tens in 50.", tools=[{"k": "bundles", "tens": 5, "ones": 0}], steps=["Count the rods: 10, 20, 30, 40, 50.", "5 rods: 5 tens."]),
    ],
    "ido": [
        dict(intro="In this problem we work out 20 − 4.", tools=[TF(10, 10)], steps=["4 and 6 make 10.", "10 − 4 = 6.", "1 full ten stays.", "16."],
             say="“Only one frame changes. The other ten is still full, so 1 ten and 6 ones: 16.”"),
    ],
    "wedo": [
        dict(intro="In this problem Reem works out 80 − 4.", tools=[NL(70, 80, [(80, 76)])], steps=["10 − 4 = 6.", "One ten fewer: the 70s.", "76."]),
        dict(intro="In this problem we find Tamim's mistake.", tools=[TF(10, 10)], steps=["20 − 7: smaller than 20.", "10 − 7 = 3.", "One ten stays: 13."]),
        dict(intro="In this problem Dana gives candies away.", tools=[{"k": "bundles", "tens": 6, "ones": 0}, NL(50, 60, [(60, 57), (57, 53)])],
             steps=["Gives 3 + 4 = 7.", "60 − 7.", "10 − 7 = 3, so 53.", "Write both steps on the grid."]),
    ],
    "youdo": [
        dict(intro="In this problem we take away from 20.", tools=[TF(10, 10)]),
        dict(intro="In this problem we count back from 40.", tools=[NL(30, 40)]),
        dict(intro="In this problem we use a bond to 10.", tools=[NL(40, 70)]),
        dict(intro="In this problem we find Amal's mistake.", tools=[NL(40, 50, [(50, 46)])]),
        dict(intro="In this problem Rashid buys pens, then gives some away.", tools=[{"k": "bundles", "tens": 5, "ones": 0}, NL(40, 50, [(50, 44)])]),
    ],
    "exit": [
        dict(intro="In this problem we work out 50 − 6.", steps=["10 − 6 = 4.", "One ten fewer: the 40s.", "44."]),
        dict(intro="In this problem we find the wrong answer.", steps=["Take away makes it smaller.", "39 is more than 30: wrong.", "30 − 9 = 21."]),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, COINS, COL  # noqa: E402


def _from10(t, n, say=None):
    """t tens take away n (n < 10): break 1 ten, use the bond to 10."""
    r = t * 10 - n
    return S([f"Build {t * 10} with {t} rods.", f"Swap 1 rod for 10 cubes. Take away {n} cubes: {10 - n} left.", f"{t - 1} rods and {10 - n} cubes: {r}."],
             [f"Draw a number line from {t * 10 - 10} to {t * 10}.", f"Jump back {n} from {t * 10}: {r}."],
             say or f"“10 − {n} = {10 - n}, so {t * 10} − {n} = {r}. 1 ten is used.”", [BUN(t * 10), NL(t * 10 - 10, t * 10, [t * 10, r, f"−{n}"], labels="all"), TF(10)])


add_support(L, {
    "prereq": [
        S(["Put 4 counters on a ten frame.", "Fill the empty squares: 6."], ["Draw a ten frame with 4 dots.", "Count the empty squares."], "“4 and 6 make 10.”", [TF(4), NL(0, 10, [4, 10, "+6"])]),
        S(["Fill a ten frame.", "Take away 5. Count: 5."], ["Draw 10 dots. Cross out 5."], "“10 − 5 = 5.”", [TF(10), NL(0, 10, [10, 5, "−5"])]),
        S(["Build 50 with rods.", "Count the rods: 5."], ["Draw 5 sticks of 10.", "Count in 10s: 50."], "“50 is 5 tens.”", [BUN(50)]),
    ],
    "ido": [
        S(["Fill 2 ten frames: 20.", "Take 4 from one frame: 6 left on it.", "1 full frame and 6: 16."], ["Draw 2 full ten frames.", "Cross out 4 on one. Count: 10 and 6."],
          "“10 − 4 = 6, so 20 − 4 = 16.”", [TF(10, 10), NL(10, 20, [20, 16, "−4"], labels="all")]),
    ],
    "wedo": [
        _from10(8, 4),
        S(["Build 20 with 2 rods.", "Swap 1 rod for 10 cubes. Take 7: 3 left. 13.", "Do the same for 30: 23."], ["Draw a number line.", "Jump back 7 from 20 and from 30."],
          "“Take away makes it smaller. 13 and 23.”", [TF(10, 10), NL(10, 30, [20, 13, "−7"], [30, 23, "−7"], labels="all")]),
        S(["Build 6 rods: 60 candies.", "Dana gives 3 and 4: 7 cubes.", "Swap 1 rod for 10 cubes. Take 7: 53."], ["Draw a bar of 60.", "Mark 3 and 4. The rest is 53."],
          "“Add what she gives: 7. Then 60 − 7.”", [BUN(60), {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [3, 4, "?"]}, NL(50, 60, [60, 53, "−7"], labels="all")]),
    ],
    "youdo": [
        S(["Fill 2 ten frames: 20.", "Take 2 from one frame: 18.", "Fill them again. Take 8: 12."], ["Draw 2 full ten frames.", "Cross out 2. Then cross out 8."], "“10 − 2 = 8. 10 − 8 = 2.”",
          [TF(10, 10), NL(10, 20, [20, 18, "−2"], [20, 12, "−8"], labels="all")]),
        S(["Build 40 with 4 rods.", "Swap 1 rod for 10 cubes. Take 1: 39.", "Build 40 again. Take 4: 36."], ["Draw a number line 30 to 40.", "Jump back 1 and back 4 from 40."],
          "“1 ten is used. 39 and 36.”", [BUN(40), NL(30, 40, [40, 39, "−1"], [40, 36, "−4"], labels="all")]),
        _from10(7, 6),
        _from10(5, 4, "“The answer must be smaller than 50. 10 − 4 = 6, so 50 − 4 = 46.”"),
        S(["Build 5 rods: 50 pens.", "Swap 1 rod for 10 cubes. Give away 6.", "4 rods and 4 cubes: 44."], ["Draw 5 boxes of 10.", "Cross out 6 in the last box."], "“5 boxes of 10 is 50. 50 − 6 = 44.”",
          [BUN(50), NL(40, 50, [50, 44, "−6"], labels="all")]),
    ],
    "exit": [
        _from10(5, 6),
        S(["Build 30 with 3 rods.", "Swap 1 rod for 10 cubes. Take 9: 1 left.", "2 rods and 1 cube: 21, not 39."], ["Draw a number line 20 to 30.", "Jump back 9 from 30: 21."],
          "“Take away makes it smaller. 30 − 9 = 21.”", [BUN(30), NL(20, 40, [30, 21, "−9"], [40, 31, "−9"], labels="all")]),
    ],
})

warm_guides(L, [
    W("In this box we double 4.", ["4 + 4.", "Show 4 on each ten frame.", "Count: 8."], "Double 4 is 8.",
      "Frame: “4 + 4 = ___.”", "Use two ten frames.", "Writing 44 or 7. Response: “Show 4 and 4 more. Count them.”", [TF(4, 4)],
      S(["Put 4 counters on each ten frame.", "Count all: 8."], ["Draw 2 groups of 4 dots.", "Count: 8."], "“4 and 4 is 8.”", [TF(4, 4)])),
    W("In this box we find the day after Monday.", ["Say the days in order.", "Sunday, Monday, Tuesday.", "After Monday is Tuesday."], "The days come in the same order every week.",
      "Frame: “After Monday comes ___.”", "Point along a calendar row.", "Circling Sunday (before). Response: “After means next.”", [{"k": "calendar", "month": "November", "highlight": [2, 3]}],
      S(["Put 7 day cards in a row.", "Point to Monday. Step to the next card."], ["Draw the 7 days in a row.", "Circle the one after Monday."], "“The next day after Monday is Tuesday.”",
        [{"k": "calendar", "month": "November", "highlight": [2, 3]}])),
    W("In this box we count money.", ["Start with the biggest coin: 10.", "Count on 10: 20.", "Count on 5: 25."], "Start with the biggest coin. Count on.",
      "Frame: “It is ___ dirhams.”", "Use play coins.", "Writing 3 (counting coins). Response: “Count the value on each coin.”", [COINS([10, 10, 5]), NL(0, 30, [10, 20, "+10"], [20, 25, "+5"])],
      S(["Put out play coins: 10, 10, 5.", "Count on: 10, 20, 25."], ["Draw the coins with their values.", "Count on from 10."], "“Biggest coin first. Count on.”", [COINS([10, 10, 5])])),
    W("In this box we add 6 to 47.", ["47 needs 3 to make 50.", "6 is 3 and 3.", "50 + 3 = 53."], "Make the next ten first.",
      "Frame: “47 + 6 = ___.”", "Use rods and cubes or a number line.", "Writing 43 or 413. Response: “7 and 3 make 10. Then 3 more.”", [NL(45, 55, [47, 50, "+3"], [50, 53, "+3"], labels="all"), BUN(47)],
      S(["Build 47 with rods and cubes.", "Add 3 cubes: 10 ones, swap for a rod: 50.", "Add 3 more: 53."], ["Draw a number line 45 to 55.", "Jump 3 to 50, then 3 more."], "“Make 50 first.”",
        [BUN(47), NL(45, 55, [47, 50, "+3"], [50, 53, "+3"], labels="all")])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Subtracting a 1-digit number from 30, 50, 80 (80 - 4) is subtraction within 100, Grade 2 (2.NBT.B.5); Grade 1 subtracts within 20 and multiples of 10 (1.OA.C.6, 1.NBT.C.6)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 + 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'frames': 2, 'count2': 4}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['tuesday', 'sunday'], answer='tuesday', correct_when='Points to or taps tuesday: Tuesday', tool={'k': 'calendar', 'month': 'November', 'highlight': [2, 3]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 + 6 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'numberline', 'from': 45, 'to': 55, 'labels': 'all', 'jumps': [[47, 50, '+3'], [50, 53, '+3']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 4, 'count2': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 5 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 10, 'count2': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 − 4 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '20 − 4 = ___.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says If 10 − 4 = 6, then 20 − 4 = 16. (or holds up the cards): If 10 − 4 = 6, then 20 − 4 = 16.', tool={'k': 'tenframe', 'count': 10, 'count2': 10}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 − 4 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '80 − 4 = ___.', 'choices': [75, 76, 77], 'answer': 76, 'card': 'number'}], correct_when='Says If 10 − 4 = 6, then 80 − 4 = 76. (or holds up the cards): If 10 − 4 = 6, then 80 − 4 = 76.', tool={'k': 'numberline', 'from': 70, 'to': 80, 'step': 1, 'labels': 'all', 'jumps': [[80, 76, '−4']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '20 − 7 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': '30 − 7 = ___.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}], correct_when='Says 13 and 23 (or holds up the cards): Tamim forgot the tens. Take away makes it smaller: 13 and 23.', tool={'k': 'tenframe', 'count': 10, 'count2': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 after the steps: 3 + 4 = 7 given away. 60 − 7 = 53.', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '20 − 2 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': '20 − 8 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 18 and 12 (or holds up the cards): 18 · 12', tool={'k': 'tenframe', 'count': 10, 'count2': 10}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '40 − 1 = ___.', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}, {'prompt': '40 − 4 = ___.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}], correct_when='Says 39 and 36 (or holds up the cards): 39 · 36', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'all', 'jumps': []}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 − 6 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '70 − 6 = ___.', 'choices': [63, 64, 65], 'answer': 64, 'card': 'number'}], correct_when='Says 10 − 6 = 4, so 70 − 6 = 64 (or holds up the cards): 10 − 6 = 4, so 70 − 6 = 64', tool={'k': 'numberline', 'from': 40, 'to': 70, 'step': 1, 'labels': 'all', 'jumps': []}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 4 with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 after the steps: Amal did not take away a ten. The answer must be smaller than 50. 50 − 4 = 46.', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': 'all', 'jumps': [[50, 46, '−4']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ boxes = ... pens.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 boxes = ___ pens.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '___ − ... = ... pens left.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '50 − ___ = ... pens left.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '50 − 6 = ___ pens left.', 'choices': [43, 44, 45], 'answer': 44, 'card': 'number'}], correct_when='Says 5, 50, 50, 6 and 44 (or holds up the cards): 5 boxes = 50 pens · 50 − 6 = 44 pens left', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 − 6 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '50 − 6 = ___.', 'choices': [43, 44, 45], 'answer': 44, 'card': 'number'}], correct_when='Says If 10 − 6 = 4, then 50 − 6 = 44. (or holds up the cards): If 10 − 6 = 4, then 50 − 6 = 44.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 − 9 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 after the steps: 30 − 9 = 39 is wrong: the answer must be smaller than 30. 30 − 9 = 21.', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
    ],
})
