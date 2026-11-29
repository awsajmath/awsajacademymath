"""G1 · Subtract a 1-digit number from a 2-digit number (across a 10).
Sources: WRM Y2 Autumn Block 2 Step 12 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a part-whole that splits the number
taken away, a ones number line with 2 jumps that stop on the ten (the ten is ringed), and base 10 in a Tens / Ones chart."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, fit
from defs.g1_mixed_addition_and_subtraction import jline
from defs._g1_w10 import bridge_line as _bridge_line, digit_row, eq, eqs, two_steps


def bridge_line(*a, **k):
    """the W10 ones number line with bigger numbers (easier to read when the cell shrinks it)."""
    s = _bridge_line(*a, **k).replace('font-size="22"', 'font-size="26"').replace('r="19"', 'r="21"')
    if not k.get("hops") and len(a) < 3:          # no jumps drawn: crop the empty band above the line (the picture grows)
        import re
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"', s)
        if m:
            h = float(m.group(2)) - 56
            s = s.replace(m.group(0), f'viewBox="0 56 {m.group(1)} {h:g}" width="{m.group(3)}" height="{h:g}"', 1)
    return s


def pad_top(s, d=20):
    """give a number line room above a long jump, so its label is not cut off."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"', s)
    w, h = m.group(1), float(m.group(2)) + d
    return s.replace(m.group(0), f'viewBox="0 {-d} {w} {h:g}" width="{w}" height="{h:g}"', 1)


def pw(n, a=None, b=None):
    return svg.part_whole(n, [a, b], r=34, gap=22)


L = dict(
    id="G1_Subtract_1digit_from_2digit_across_10", warm_h=30, check_h=46,
    tools=["numberline", "rod", "cube", "tenframe", "pvchart"],
    grade="Grade 1",
    title="Subtract a 1-digit number from a 2-digit number (across a 10)",
    ican="I can subtract a 1-digit number by jumping back to the ten first.",
    ccss="1.OA.C.6, 2.NBT.B.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 12",
    warm_domains=["Time", "Data", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'What day comes after <b>Friday</b>?{choices(["Saturday", "Thursday"])}', a="Saturday", slide="What day comes after Friday? Saturday or Thursday?"),
             high=dict(q=f'Lunch is at 11 o’clock. Play is 1 hour later. What time is play?<p class="big">{SBOX} o’clock</p>', a="12 o’clock", slide="Lunch is at 11 o’clock. Play is 1 hour later. What time is play? ___ o’clock")),
        dict(low=dict(q=f'Class vote. How many ✓? {SBOX}<p class="big">✓ ✓ ✗ ✓ ✗ ✓ ✓ ✓</p>', a="6", slide="Class vote. How many ✓? ✓ ✓ ✗ ✓ ✗ ✓ ✓ ✓"),
             high=dict(q=f'Which has more votes, ✓ or ✗? {SBOX}<p class="big">✓ ✗ ✗ ✓ ✗ ✓ ✗ ✗ ✓</p>', a="✗ (5 ✗, 4 ✓)", slide="Which has more votes, ✓ or ✗? ✓ ✗ ✗ ✓ ✗ ✓ ✗ ✗ ✓")),
        dict(low=dict(q=f'Circle the <b>shorter</b> line. <div class="vis">{svg.two_lines(True)}</div>', a="the bottom line", slide="Circle the shorter line."),
             high=dict(q=f'How many cubes long? <div class="vis">{svg.pencil_cubes(9)}</div> {SBOX} cubes', a="9 cubes", slide="How many cubes long is the pencil?")),
        dict(low=dict(q=f'Circle the shape with <b>no</b> corners. <div class="vis">{svg.shapes_row()}</div>', a="the circle", slide="Circle the shape with no corners."),
             high=dict(q=f'A pentagon has {SBOX} sides.', a="5", slide="A pentagon has ___ sides.")),
    ],
    prereq=[
        dict(q=f'Circle the answer.<p class="big">40 − 6</p>{choices([34, 36, 46])}', a="34", slide="40 − 6: circle 34, 36 or 46."),
        dict(q=f'Split 8.<div class="vis">{svg.part_whole(8, [6, None], r=26)}</div>', a="2", slide="8 is 6 and ___"),
        dict(q=f'<p class="big">15 − 5 = {SBOX}</p>', a="10", slide="15 − 5 = ___"),
    ],
    intro=dict(
        vocab=[("partition", "split into parts"), ("cross a ten", "stop on the ten on the way"), ("exchange", "swap 1 ten for 10 ones")],
        svg=svg.side_by_side(svg.part_whole(7, [5, 2], r=34), bridge_line(27, 37, hops=[(35, 30), (30, 28)], ring=30, unit=40), gap=30),
        rule="Split the number you take away. Jump back to the ten first. Then take away the rest. 35 − 7: 35 − 5 = 30, 30 − 2 = 28.",
        stem="I subtract ___ to reach the ten, then subtract another ___.",
    ),
    ido=[
        dict(prompt="Mo works out 45 − 8. Split 8 to reach the ten.", svg=bridge_line(37, 45, hops=[(45, 40), (40, 37)], ring=40, unit=46),
             work=two_steps(45, 8, 5, 3), a="8 = 5 and 3 · 45 − 5 = 40 · 40 − 3 = 37",
             notes="THINK ALOUD: 'How many to get back to 40? 5.' Split 8 into 5 and 3. '45 − 5 = 40. Stop on the ten. Now 3 more: 40 − 3 = 37.' SAY: 'I subtract 5 to reach the ten, then subtract another 3.'"),
        dict(prompt="Tiny works out 23 − 7 with base 10. “I do not have enough ones!” Write the answer.", svg=fit(to_chart([(1, 13)], cross=[(0, 7)], ghost={0: 1}, s=13, cs=21), 300),
             work=eq("23 − 7 = {B}"), a="Exchange 1 ten for 10 ones: 1 ten and 13 ones. 13 − 7 = 6. 23 − 7 = 16",
             notes="SAY: '3 ones. Not enough to take 7. Exchange 1 ten for 10 ones: 1 ten and 13 ones.' Cross out 7: 6 ones left. '1 ten and 6 ones is 16.' ASK: 'Which way do you prefer: base 10 or the number line?'"),
    ],
    wedo=[
        dict(prompt="Work out 43 − 7. Split 7 into 3 and 4.", svg=bridge_line(34, 44, ring=40, unit=40, write=True),
             work=eqs("43 − 3 = {S}", "40 − 4 = {S}"), a="7 = 3 and 4 · 43 − 3 = 40 · 40 − 4 = 36",
             notes="ASK: 'How many to get from 43 back to 40?' (3). 'So 7 is 3 and ...?' (4). Partners draw the 2 jumps and say: 'I subtract 3 to reach the ten, then subtract another 4.'"),
        dict(prompt="Use the number line.", svg=bridge_line(26, 32, unit=50),
             work=eqs("32 − 2 = {S}", "32 − 5 = {S}"), a="30 · 27",
             notes="SAY: '32 − 2 lands on the ten: 30.' ASK: 'What about 32 − 5? 2 back lands on 30, then 3 more: 29, 28, 27.' Watch for 37: 'Going back from 30 comes 29.'"),
        dict(prompt="What do you notice? What comes next?", work=eqs("43 − 5 = {S} &nbsp; 53 − 5 = {S}", "63 − 5 = {S} &nbsp; {S} − 5 = {S}"), a="38 · 48 · 58 · 73 − 5 = 68",
             notes="ASK: 'What stays the same? The ones answer is 8 each time. The tens go up by 1.' Next: 73 − 5 = 68."),
        dict(prompt="Find the missing number.", svg=pad_top(bridge_line(23, 33, hops=[(30, 23)], unit=36)),
             work=eq("32 − {B} = 30 − 7"), a="30 − 7 = 23, so 32 − 9 = 23. The missing number is 9.",
             notes="ASK: 'What is 30 − 7?' (23). 'So 32 take away what lands on 23?' Count the jumps from 32 back to 23: 9. Or: 32 is 2 more than 30, so take 2 more: 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line.", svg=bridge_line(16, 22, unit=50),
             work=eqs("22 − 2 = {S}", "22 − 7 = {S}"), a="20 · 15"),
        dict(stars=1, prompt="Split 9. Work out 12 − 9.", svg=pw(9, 2, None),
             work=eqs("12 − 2 = {S}", "10 − {S} = {S}"), a="9 = 2 and 7 · 12 − 2 = 10 · 10 − 7 = 3"),
        dict(stars=1, prompt="Split 8. Work out 16 − 8.", svg=pw(8),
             work=eqs("16 − {S} = 10", "10 − {S} = {S}"), a="8 = 6 and 2 · 16 − 6 = 10 · 10 − 2 = 8"),
        dict(stars=2, prompt="Use base 10. Work out 31 − 4.", svg=fit(to_chart([(3, 1)], s=13, cs=21, write=True), 300),
             work=eq("31 − 4 = {B}"), a="Exchange: 2 tens and 11 ones. 11 − 4 = 7. 31 − 4 = 27"),
        dict(stars=2, prompt="Complete the subtractions.", work=eqs("14 − 9 = {S} &nbsp; 17 − 8 = {S}", "15 − 7 = {S} &nbsp; 12 − 3 = {S}"), a="5 · 9 · 8 · 9"),
        dict(stars=2, prompt="Complete the subtractions.", work=eqs("31 − 7 = {S} &nbsp; 64 − 9 = {S}", "32 − 8 = {S} &nbsp; 74 − 9 = {S}"), a="24 · 55 · 24 · 65"),
        dict(stars=3, prompt="Tiny says: “34 − 7 = 33, because 7 − 4 = 3.” Is Tiny correct? Circle.", svg=bridge_line(26, 34, ring=30, unit=40, write=True),
             work=yes_no() + eq("34 − 7 = {B}"), a="No. Tiny took 4 from 7. 34 − 4 = 30, 30 − 3 = 27."),
        dict(stars=3, prompt="Use the digit cards to make a subtraction: 2-digit − 1-digit.", svg=digit_row([6, 7, 2]),
             work=eq("{B}{B} − {B} = {B}") + eq("Greatest answer: {B}") + eq("Smallest answer: {B}"),
             a="e.g. 76 − 2 = 74 (greatest) · 26 − 7 = 19 (smallest)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 36 − 8. Show the 2 steps.", svg=bridge_line(27, 37, ring=30, unit=40, write=True),
             work=two_steps(36, 8), a="8 = 6 and 2 · 36 − 6 = 30 · 30 − 2 = 28"),
        dict(wide=True, prompt="Work out 46 − 9. Circle the method you used. Explain why.",
             work=eq("46 − 9 = {B}") + '<p class="frame"><span class="pick">base 10</span> <span class="pick">number line</span></p>' + lines(1),
             a="46 − 9 = 37 (46 − 6 = 40, 40 − 3 = 37)"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 12 · Subtract a 1-digit number from a 2-digit number (across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1gptPXNciR3ngEWbg76VhsgQf1B2kPHqi/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract across a 10, split the number you take away, jump back to the ten first, then take away the rest: “I subtract ___ to reach the ten, then subtract another ___.”</p>
<div class="dnm"><b>Do not miss:</b> 36 − 8: split 8 into 6 and 2, 36 − 6 = 30, 30 − 2 = 28. Stop on the ten.</div>
<h4>Key model</h4><p>Part-whole (split the number taken away) and a 2-jump number line; base 10 for the exchange.</p>
<h4>Avoid</h4><p>Column subtraction and borrowing notation. One big uncontrolled jump.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Each box reviews an earlier skill (last week, last month, last term, fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Subtract from a multiple of 10: 40 − 6 = 34.</li><li>Partition: 8 is 6 and 2.</li><li>Reach the ten: 15 − 5 = 10.</li></ul>
<div class="dnm"><b>Gate:</b> bridging fails if students cannot reach the ten. Secure “how many to get to the ten?” first (32 to 30 is 2). Use the TA pre-teach number line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>partition</b> = split into parts</li><li><b>cross a ten</b> = stop on the ten on the way</li><li><b>exchange</b> = swap a ten for ten ones</li></ul>
<h4>Teacher words</h4><ul><li>“How many do we subtract to get to the ten?”</li><li>“Split the number. What are the two parts?”</li><li>“Now subtract what is left. Where do we land?”</li><li>“Not enough ones? What can we exchange?”</li></ul>
<h4>Routine</h4><p>Find the ten, split, jump to the ten, jump the rest, say it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count back across a ten (33 − 5); link to 13 − 5.</li><li>Find how many to get to the ten (45 to 40 is 5).</li><li>Split the number taken away (8 = 5 and 3).</li><li>Jump to the ten, then the rest.</li><li>Show the base 10 exchange; compare methods.</li></ol>
<h4>Watch for</h4><ul><li><b>“Can't take 7 from 3”:</b> “You can. Cross the ten. Jump to 20 first.”</li><li><b>Splits the wrong number:</b> “Split the number we take away.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says how many to reach the ten, partner B says the rest. Swap.</p>
<h4>Watch for</h4><ul><li><b>Gets to 30 then says 39:</b> “Going back from 30 comes 29.” Point along the line.</li><li><b>One jump past the ten:</b> “First stop on the ten, then finish.”</li></ul>
<h4>If stuck</h4><p>Give the small fact first (13 − 5), then add a ten and repeat (23 − 5).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10, part-whole mats and 0 to 100 number lines on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: split, jump to the ten, subtract the rest. Leave base 10 (★★) and the bigger numbers until bridging is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>36 − 8: 8 = 6 and 2, 30, 28. Shows: partitions and bridges the ten.</li><li>46 − 9 = 37 and a method choice. Shows: chooses an efficient method.</li></ul>
<h4>Show call</h4><p>Show 53 − 6: “How do we split 6 to reach 50? Where do we land?” (3 and 3, 50, 47)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I subtract ___ to reach the ten, then subtract another ___.”</p><h4>Support</h4><p>Base 10, part-whole mats and number lines on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.", steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Subtract from a multiple of 10 (yesterday).", say="“If 10 − 6 = 4, then 40 − 6 = ?”", ell="Frame: “If 10 − 6 = 4, then 40 − 6 = ___.”",
        tier2="Give the bond first: 6 and 4 make 10.", watch="Writing 46. Response: “Take away. One ten fewer: it is in the 30s.”"),
    _gd(point="Split a number into 2 parts.", say="“8 is 6 and what?”", ell="Point to the whole, then the parts. Frame: “8 is 6 and ___.”",
        tier2="Break a stick of 8 cubes into 6 and the rest.", watch="Writing 14 (added). Response: “8 is the whole. The parts are smaller.”"),
    _gd(point="Take away the ones to land on the ten.", say="“15 take away 5 lands on?”", ell="Frame: “15 take away 5 is 10.”",
        tier2="Show 15 on a ten frame plus 5; remove the 5.", watch="Writing 20 or 11. Response: “Take away all 5 ones. What is left?”",
        stuck="Gate: if reaching the ten is not secure, practice “32 to 30 is 2” on the TA pre-teach number line."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Split the number you take away so the first jump lands on the ten.",
                       ell="Pre-teach 3 words only: partition, cross a ten, exchange. Point to the ringed ten on the line.",
                       student="“I subtract 5 to reach the ten, then subtract another 2.” Rehearse: choral, partner, on your own.",
                       tier2="Model with a real number line and 2 colored jumps. Keep the part-whole beside it.")
for p, g in zip(L["ido"], [
    _gd(point="Split to reach the ten, then subtract the rest.", say="“How many to get back to 40?”", student="“I subtract 5 to reach the ten, then subtract another 3.”",
        steps="1. How many to reach 40? 5. 2. Split 8: 5 and 3. 3. 45 − 5 = 40. 4. 40 − 3 = 37.",
        ell="Point to the ringed 40: “the ten”. Students repeat the stem.", tier2="Use 2 colors for the 2 jumps.",
        watch="Splitting 45 instead of 8. Response: “Split the number we take away.”"),
    _gd(point="Base 10: exchange a ten when there are not enough ones.", say="“3 ones. Can we take 7?”", student="“I exchange 1 ten for 10 ones. 13 − 7 = 6.”",
        ell="Act out “not enough”: try to take 7 cubes from 3.", tier2="Swap a real rod for 10 cubes.",
        watch="Saying “Can't do it”. Response: “You can. Exchange a ten, or cross the ten on the line.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Split 7 into 3 and 4 to reach 40.", say="“How many from 43 back to 40?”", student="“I subtract 3 to reach the ten, then subtract another 4.”",
        ell="Partners: A says the first jump, B the second.", tier2="Give the first part (3); they find the second.",
        watch="Landing on 44 or 30. Response: “Stop on 40 first. Then 4 more back.”"),
    _gd(point="Land on the ten, then cross it.", say="“32 − 2 lands on the ten. What about 32 − 5?”", ell="Frame: “32 take away 5 is ___.”",
        tier2="Finger on 32; count back aloud.", watch="Saying 39 after 30. Response: “Going back from 30 comes 29.”"),
    _gd(point="Pattern: the ones answer stays, the tens go up.", say="“What stays the same? What comes next?”", student="“The answer always ends in 8.”",
        ell="Frame: “The ones are 8. The tens go up by 1.”", tier2="Do 13 − 5 = 8 first, then add a ten each time.",
        watch="Writing 48, 58 for 43 − 5. Response: “Did we cross the ten? 43 − 3 = 40, then 2 more.”"),
    _gd(point="Find a missing number with 2 number lines.", say="“What is 30 − 7? So 32 take away what?”", ell="Teach “missing” and “equal”: both sides are the same.",
        tier2="Work out 30 − 7 = 23 first, then count from 32 back to 23.", watch="Writing 7. Response: “32 is 2 more than 30. Take 2 more.”",
        stuck="Count the jumps from 32 to 23 on the line."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count back on a number line across 20.", steps="1. Finger on 22. 2. Jump back 1 at a time. 3. Write where you land.",
        tell="“After 20 comes 19, not 29.”", ell="Say each jump aloud with a partner.", tier2="Use a counter on the printed line.",
        watch="Writing 25 for 22 − 7 (counting forward). Response: “Take away jumps go back, to the left.”"),
    _gd(point="Split 9 to make 10 first.", steps="1. 12 − 2 = 10. 2. 9 is 2 and 7. 3. 10 − 7 = 3.",
        tell="“First get to 10. Then take away the rest.”", ell="Frame: “9 is 2 and ___.”", tier2="Use 12 counters on 2 ten frames.",
        watch="Writing 21. Response: “Take away makes it smaller.”"),
    _gd(point="Split 8 to reach 10.", steps="1. How many from 16 to 10? 6. 2. 8 is 6 and 2. 3. 16 − 6 = 10. 4. 10 − 2 = 8.",
        tell="“How many to get back to 10? That is the first part.”", ell="Frame: “I subtract 6 to reach 10, then subtract another 2.”",
        tier2="Give the first part (6).", watch="Splitting 8 into 4 and 4. Response: “Which part gets you to 10?”"),
    _gd(point="★★ Base 10: exchange a ten.", steps="1. 1 one: not enough to take 4. 2. Exchange 1 ten: 2 tens and 11 ones. 3. 11 − 4 = 7. 4. 27.",
        tell="“Check the ones first. Not enough? Exchange.”", ell="Frame: “There are not enough ones, so I exchange.”",
        tier2="Build 31 with real base 10.", watch="Doing 4 − 1 = 3 (33). Response: “Take 4 from 1. Can we? Exchange.”"),
    _gd(point="★★ Teen numbers: cross 10.", steps="1. Go back to 10. 2. Take away the rest. 3. Write the answer.",
        tell="“Every answer is less than 10.”", ell="Read each one aloud with a partner.", tier2="Use 2 ten frames.",
        watch="14 − 9 = 15. Response: “14 − 4 = 10, then 5 more back: 5.”"),
    _gd(point="★★ 2-digit numbers: jump to the ten.", steps="1. Jump back to the ten (31 − 1 = 30). 2. Take away the rest (30 − 6 = 24).",
        tell="“The answer is in the tens below.”", ell="Frame: “I subtract ___ to reach the ten, then another ___.”",
        tier2="Draw a quick number line for each.", watch="31 − 7 = 36 or 34. Response: “Stop on 30 first.”",
        reveals="Bridges with bigger numbers. Skip if overloaded."),
    _gd(point="★★★ Tiny took the wrong ones away.", steps="1. 34 − 4 = 30. 2. 7 is 4 and 3. 3. 30 − 3 = 27. 4. Tiny is wrong.",
        tell="“Take 7 from 34. Do not take 4 from 7.”", ell="Frame: “Tiny is not correct because ___.”",
        tier2="Draw the 2 jumps on the line.", watch="Agreeing with 33. Response: “Count back 7 on the line. Where do you land?”",
        reveals="Spots the flipped-ones error. Skip if overloaded."),
    _gd(point="★★★ Make subtractions with digit cards.", steps="1. Pick 2 cards for the 2-digit number. 2. The last card is the 1-digit number. 3. Work it out. 4. Try other ways.",
        tell="“Biggest start number and smallest take away gives the greatest answer.”", ell="Teach “greatest” and “smallest” with hand heights.",
        tier2="Give digit cards to move. Try 76 − 2 first.", watch="Using a card twice. Response: “Each card once.”",
        reveals="Reasons about size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Partition and bridge the ten.", reveals="Splits 8 into 6 and 2, lands on 30, then 28.", ell="Read the question aloud. Point to the ringed 30.",
        tier2="Read aloud; allow a part-whole mat.", watch="One big jump to 27 or 29. Note it; do not correct during the exit ticket."),
    _gd(point="Choose an efficient method.", reveals="Finds 37 and explains a choice.", ell="Teach “choose” and “why”. Frame: “I chose ___ because ___.”",
        tier2="Read aloud; allow base 10.", watch="46 − 9 = 43 (9 − 6). Note it for tomorrow."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb29): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, calc as _calc, picks as _picks
from defs._yb01 import w4 as _w4
from lessons import coins_svg
L["student_intro"] = "In this lesson we will subtract a 1-digit number from a 2-digit number. We jump back to the ten first, then take away the rest."
L["warm4"], L["warm"] = _w4([
    W(_calc("9 − 3"), "6", "9 − 3 = ___", "Subtract", "fluency", calc=True),
    W(f'Circle the shape with <b>no</b> corners. <div class="vis">{svg.shapes_row()}</div>', "the circle", "Circle the shape with no corners.", "Shapes", "last term"),
    W(f'Count the money.{coins_svg([25, 5], grade="Grade 1")}<p class="frame">{BOX} dirhams</p>', "30 dirhams", "25 dh + 5 dh = ___ dirhams", "Money", "last month"),
    W(_calc("8 + 7"), "15", "8 + 7 = ___", "Add", "last week", calc=True),
])
# yb29: fewer problems so the sheet keeps 5 pages and Extra Practice 2 (the pattern and missing-number
# We Do, the second split, the teen set and the digit cards are left out: the same skills are in the problems kept).
L["wedo"] = L["wedo"][:2]
_y = L["youdo"]
L["youdo"] = [_y[0], _y[1], _y[3], _y[5], _y[6]]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
def NL(a, b, jumps=()):
    """number line from a to b (b > a), with jumps [from, to] drawn back."""
    return {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "jumps": [[f, t, f"−{f - t}"] for f, t in jumps]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we take 6 from 40.", tools=[NL(30, 40, [(40, 34)])], steps=["10 − 6 = 4.", "One ten fewer: the 30s.", "Circle 34."]),
        dict(intro="In this problem we split 8.", tools=[{"k": "partwhole", "whole": 8, "parts": [6, "?"]}], steps=["8 is the whole.", "6 is a part.", "The other part is 2."]),
        dict(intro="In this problem we land on the ten.", tools=[{"k": "tenframe", "count": 10, "count2": 5}], steps=["15 is 10 and 5.", "Take away the 5.", "10 is left."]),
    ],
    "ido": [
        dict(intro="In this problem Mo works out 45 − 8.", tools=[NL(35, 45, [(45, 40), (40, 37)]), {"k": "partwhole", "whole": 8, "parts": [5, 3]}],
             steps=["45 to 40 is 5.", "Split 8: 5 and 3.", "45 − 5 = 40.", "40 − 3 = 37."],
             say="“40 is easy to subtract from, so I stop there first. 8 is still 8: 5 and 3.”"),
        dict(intro="In this problem Tiny uses base 10 for 23 − 7.", tools=[PV(23), {"k": "bundles", "tens": 2, "ones": 3}],
             steps=["3 ones: not enough to take 7.", "Exchange 1 ten: 1 ten and 13 ones.", "13 − 7 = 6.", "Write 16."],
             point="Not enough ones: swap 1 ten for 10 ones. The number is still 23, so the answer is right."),
    ],
    "wedo": [
        dict(intro="In this problem we work out 43 − 7.", tools=[NL(34, 44, [(43, 40), (40, 36)])], steps=["43 to 40 is 3.", "7 is 3 and 4.", "43 − 3 = 40.", "40 − 4 = 36."]),
        dict(intro="In this problem we take away from 32.", tools=[NL(26, 32)], steps=["32 − 2 = 30.", "5 is 2 and 3.", "30 − 3 = 27."],
             point="Before 30 comes 29: crossing the ten changes the tens digit."),
    ],
    "youdo": [
        dict(intro="In this problem we count back from 22.", tools=[NL(14, 22)]),
        dict(intro="In this problem we split 9.", tools=[{"k": "partwhole", "whole": 9, "parts": [2, "?"]}]),
        dict(intro="In this problem we exchange a ten.", tools=[PV(31), {"k": "bundles", "tens": 3, "ones": 1}]),
        dict(intro="In this problem we jump back to the ten.", tools=[NL(20, 34)]),
        dict(intro="In this problem we check what Tiny says.", tools=[NL(25, 35, [(34, 30), (30, 27)])]),
    ],
    "exit": [
        dict(intro="In this problem we work out 36 − 8.", steps=["36 to 30 is 6.", "8 is 6 and 2.", "36 − 6 = 30.", "30 − 2 = 28."]),
        dict(intro="In this problem we choose a method.", steps=["46 − 6 = 40.", "40 − 3 = 37.", "Say why you chose it."]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_br(a, b):
    """support card: a − b across a ten: split b to reach the ten, base 10 and a 2-jump number line."""
    t = a // 10 * 10
    p1, p2 = a - t, b - (a - t)
    r = a - b
    return S([f"Build {a}: {a // 10} ten rods and {a % 10} cubes.", f"Take away the {p1} cube{'s' if p1 > 1 else ''}: {t} is left.",
              f"Exchange 1 rod for 10 cubes. Take away {p2} more.", f"Count what is left: {r}."],
             [f"Draw a part-whole: {b} split into {p1} and {p2}.", f"Draw a number line {r - 1} to {a + 1}. Ring {t}.", f"Jump back {p1} to {t}, then {p2} to {r}."],
             f"“{b} is {p1} and {p2}. {p1} takes us to the ten, {t}. Then {p2} more: {r}.”",
             [NL(r - 1, a + 1, [(a, t), (t, r)]), {"k": "partwhole", "whole": b, "parts": [p1, p2]}, {"k": "bundles", "tens": a // 10, "ones": a % 10}])


SUPPORT = {
    "prereq": [S(["Build 40 with 4 rods.", "Exchange 1 rod for 10 cubes.", "Take away 6 cubes: 3 rods and 4 cubes, 34."], ["Draw a number line 30 to 40.", "Jump back 6 from 40."],
                 "“10 − 6 = 4, so 40 − 6 is 34: one ten fewer and 4 ones.”", [NL(30, 40, [(40, 34)]), {"k": "bundles", "tens": 4, "ones": 0}]),
               S(["Make a stick of 8 cubes.", "Break off 6.", "Count the rest: 2."], ["Draw a part-whole: 8 on top, 6 in one part.", "Write 2 in the other part."],
                 "“8 is the whole. 6 and 2 are its parts.”", [{"k": "partwhole", "whole": 8, "parts": [6, "?"]}, {"k": "counters", "n": 8}]),
               S(["Put 15 counters on 2 ten frames.", "Take away the 5 on the second frame.", "1 full frame is left: 10."], ["Draw 1 stick and 5 dots.", "Cross out the 5 dots."],
                 "“Taking away the ones lands on the ten.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}])],
    "ido": [S_br(45, 8),
            S(["Build 23: 2 rods and 3 cubes.", "Try to take 7 cubes: only 3.", "Exchange 1 rod for 10 cubes: 1 rod and 13 cubes.", "Take away 7: 1 rod and 6 cubes, 16."],
              ["Draw a T | O chart with 2 sticks and 3 dots.", "Cross out 1 stick. Draw 10 more dots.", "Cross out 7 dots. Count: 16."],
              "“Exchanging does not change the number: 1 ten and 13 ones is still 23.”", [PV(23), {"k": "bundles", "tens": 2, "ones": 3}, NL(15, 24, [(23, 20), (20, 16)])])],
    "wedo": [S_br(43, 7),
             S(["Put a counter on 32 on a number track.", "Move back 2: 30.", "Move back 3 more: 29, 28, 27."], ["Draw a number line 26 to 32.", "Jump back 2 to 30, then 3 to 27."],
               "“After 30, going back, comes 29: we cross into the 20s.”", [NL(26, 32, [(32, 30), (30, 27)]), {"k": "numbertrack", "from": 32, "to": 26}])],
    "youdo": [S(["Put a counter on 22 on a number track.", "Move back 2: 20.", "Move back 5 more: 15."], ["Draw a number line 14 to 22.", "Jump back 2 to 20, then 5 to 15."],
                "“After 20, going back, comes 19.”", [NL(14, 22, [(22, 20), (20, 15)]), {"k": "numbertrack", "from": 22, "to": 14}]),
              S_br(12, 9),
              S(["Build 31: 3 rods and 1 cube.", "Only 1 cube: exchange 1 rod for 10 cubes.", "2 rods and 11 cubes. Take away 4: 2 rods and 7 cubes, 27."],
                ["Draw 3 sticks and 1 dot.", "Cross out 1 stick, draw 10 dots.", "Cross out 4 dots. Count: 27."], "“Not enough ones, so we exchange a ten.”",
                [PV(31), {"k": "bundles", "tens": 3, "ones": 1}, NL(26, 32, [(31, 30), (30, 27)])]),
              S_br(31, 7),
              S(["Build 34. Take away 4 cubes: 30.", "Exchange a rod. Take away 3 more: 27.", "Tiny took 4 from 7: that is not 34 − 7."], ["Draw a number line 25 to 35.", "Jump back 4 to 30, then 3 to 27."],
                "“We take 7 away from 34. Count back 7: we land on 27, not 33.”", [NL(25, 35, [(34, 30), (30, 27)]), {"k": "partwhole", "whole": 7, "parts": [4, 3]}])],
    "exit": [S_br(36, 8), S_br(46, 9)],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we subtract 3 from 9.", steps=["Start at 9.", "Count back 3: 8, 7, 6.", "Write 6."], point="Take away 3 from 9 leaves 6: 6 and 3 make 9.",
        ell="Frame: “9 take away 3 is ___.”", tier2="9 counters: take 3 away.", watch="Writing 12. Response: “Take away makes it smaller.”",
        tools=[{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 6, "−3"]]}],
        support=S(["Put 9 counters on a ten frame.", "Take 3 away.", "Count what is left: 6."], ["Draw 9 dots.", "Cross out 3.", "Count the rest."], "“9 take away 3 leaves 6.”",
                  [{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 9, "parts": [3, "?"]}])),
    _gd(intro="In this box we find the shape with no corners.", steps=["Look at each shape.", "Run a finger round it.", "Circle the circle."],
        point="A corner is where 2 straight sides meet. A circle has a curved edge and no corners.", ell="Frame: “The circle has no corners.”",
        tier2="Hold real shape tiles.", watch="Circling a shape with corners. Response: “Feel for a corner.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}],
        support=S(["Hold a circle, a square and a triangle tile.", "Feel each edge for a corner.", "The circle has none."], ["Draw a dot on every corner of each shape.", "The circle has no dots."],
                  "“A curve has no corners.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we count the money.", steps=["Start with the 25 dh coin.", "Add 5: 30.", "Write 30 dirhams."], point="We count the value of each coin, not the number of coins: 25 and 5 is 30.",
        ell="Frame: “There are ___ dirhams.”", tier2="Count real 25 dh and 5 dh coins.", watch="Writing 2 (the coins). Response: “What is each coin worth?”",
        tools=[{"k": "coins", "coins": [25, 5]}],
        support=S(["Lay a 25 dh coin and a 5 dh coin.", "Start at 25. Count on 5: 26 ... 30."], ["Draw a number line 20 to 30.", "Jump 5 from 25."], "“25 and 5 more is 30 dirhams.”",
                  [{"k": "coins", "coins": [25, 5]}, {"k": "numberline", "from": 20, "to": 30, "jumps": [[25, 30, "+5"]]}])),
    _gd(intro="In this box we add 8 and 7.", steps=["8 needs 2 to make 10.", "7 is 2 and 5.", "10 and 5 is 15.", "Write 15."], point="Make 10 first: 8 + 2 = 10, then 5 more is 15.",
        ell="Frame: “8 and 7 is ___.”", tier2="2 ten frames: 8, then add 7, filling the first frame.", watch="Writing 14. Response: “Count the second frame.”",
        tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 5, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}],
        support=S(["Put 8 counters on a ten frame.", "Add 7: 2 fill the frame, 5 go on the next.", "10 and 5 is 15."], ["Draw a number line 5 to 20.", "Jump 2 to 10, then 5 to 15."],
                  "“Make 10 first, then add the rest.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 7, "parts": [2, 5]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Subtracting a 1-digit number from a 2-digit number (45 - 8) is Grade 2 (2.NBT.B.5)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the shape with no corners.', correct_when='Points to the circle', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['vertices']}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dirhams', tool={'k': 'coins', 'coins': [25, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[33, 34, 35], answer=34, correct_when='Points to or taps 34: 34', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'all', 'jumps': [[40, 34, '−6']]}),
        dict(mode='build', prompt='Split 8, using counters on the part-whole model.', correct_when='Builds it: 2', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '45 − 5 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '___ − 3 = ...', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '40 − 3 = ___.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}], correct_when='Says 8 = 5 and 3 · 45 − 5 = 40 · 40 − 3 = 37 (or holds up the cards): 8 = 5 and 3 · 45 − 5 = 40 · 40 − 3 = 37', tool={'k': 'numberline', 'from': 35, 'to': 45, 'step': 1, 'labels': 'all', 'jumps': [[45, 40, '−5'], [40, 37, '−3']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 23 − 7 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 after the steps: Exchange 1 ten for 10 ones: 1 ten and 13 ones. 13 − 7 = 6. 23 − 7 = 16', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 23}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='43 − 3 = ___, 40 − 4 = ___', correct_when='Says 7 = 3 and 4 · 43 − 3 = 40 · 40 − 4 = 36 (or holds up the cards): 7 = 3 and 4 · 43 − 3 = 40 · 40 − 4 = 36', tool={'k': 'numberline', 'from': 34, 'to': 44, 'step': 1, 'labels': 'all', 'jumps': [[43, 40, '−3'], [40, 36, '−4']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '32 − 2 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '32 − 5 = ___.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}], correct_when='Says 30 and 27 (or holds up the cards): 30 · 27', tool={'k': 'numberline', 'from': 26, 'to': 32, 'step': 1, 'labels': 'all', 'jumps': []}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '22 − 2 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '22 − 7 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 20 and 15 (or holds up the cards): 20 · 15', tool={'k': 'numberline', 'from': 14, 'to': 22, 'step': 1, 'labels': 'all', 'jumps': []}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='12 − 2 = ___, 10 − ___ = ___', correct_when='Says 9 = 2 and 7 · 12 − 2 = 10 · 10 − 7 = 3 (or holds up the cards): 9 = 2 and 7 · 12 − 2 = 10 · 10 − 7 = 3', tool={'k': 'partwhole', 'whole': 9, 'parts': [2, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 31 − 4 with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 after the steps: Exchange: 2 tens and 11 ones. 11 − 4 = 7. 31 − 4 = 27', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 31}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '31 − 7 = ___ 64 − 9 = ...', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': '31 − 7 = 24 64 − 9 = ___.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}, {'prompt': '32 − 8 = ___ 74 − 9 = ...', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': '32 − 8 = 24 74 − 9 = ___.', 'choices': [64, 65, 66], 'answer': 65, 'card': 'number'}], correct_when='Says 24, 55, 24 and 65 (or holds up the cards): 24 · 55 · 24 · 65', tool={'k': 'numberline', 'from': 20, 'to': 34, 'step': 1, 'labels': 'all', 'jumps': []}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tiny took 4 from 7. 34 − 4 = 30, 30 − 3 = 27.', tool={'k': 'numberline', 'from': 25, 'to': 35, 'step': 1, 'labels': 'all', 'jumps': [[34, 30, '−4'], [30, 27, '−3']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '8 = ___ and ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '8 = 6 and ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '36 − ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '36 − 6 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '30 − ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '30 − 2 = ___.', 'choices': [27, 28, 29], 'answer': 28, 'card': 'number'}], correct_when='Says 8 = 6 and 2 · 36 − 6 = 30 · 30 − 2 = 28 (or holds up the cards): 8 = 6 and 2 · 36 − 6 = 30 · 30 − 2 = 28', tool={'k': 'numberline', 'from': 27, 'to': 37, 'step': 1, 'labels': 'all', 'jumps': [[36, 30, '−6'], [30, 28, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 − 9 with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 after the steps: 46 − 9 = 37 (46 − 6 = 40, 40 − 3 = 37)', tool={'k': 'numberline', 'from': 36, 'to': 47, 'step': 1, 'labels': 'all', 'jumps': [[46, 40, '−6'], [40, 37, '−3']]}),
    ],
})
