"""G2 · Multiples of 5 and 10.
Sources: WRM Y3 Autumn Block 3 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a 5s number line lined up over a
10s number line, big number tracks, a 1 to 50 square, number cards and generic dirham coins (5 dh and 10 dh: plain circles)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._g2_mult import (track4, jumps, hsq, cards, sort_rows, roomy, pw, vis, frame, SP, F)
from defs._yb03 import W, eq, calc, picks, poly, upgrade


def coins(vals):
    return coins_svg(vals, grade="Grade 2")


def yn(t):
    return f'<p>{t}</p>' + picks("Yes", "No")


def tf(t):
    return f'<p>{t}</p>' + picks("True", "False")


def tagged(tag, pic):
    """a big '5s' or '10s' tag to the left of a picture."""
    import re
    h = float(re.search(r'height="([\d.]+)"', pic).group(1))
    lab = svg._svg(56, h, f'<text x="4" y="{h/2+9}" {F} font-size="24" font-weight="700">{tag}</text>')
    return svg.side_by_side(lab, pic, gap=4)


FIVE_TEN = svg.stack(tagged("5s", jumps(5, 8, unit=52)), tagged("10s", jumps(10, 4, unit=104)), gap=6)

L = dict(
    id="G2_Multiples_of_5_and_10", warm_h=30, check_h=48,
    tools=["hundred", "numberline", "counters", "multchart"],
    grade="Grade 2",
    title="Multiples of 5 and 10",
    ican="I can find multiples of 5 and 10 and explain how I know.",
    ccss="2.NBT.A.2, 2.OA.C.4",
    wrm="WRM Year 3 · Autumn Block 3 · Step 4",
    warm_domains=["Subtract", "Shapes", "Length", "Fractions"],
    prereq=[
        dict(q='Count in 5s.' + eq("20, 25, {B}"), a="30", slide="Count in 5s: 20, 25, ___"),
        dict(q='Count in 10s.' + eq("60, 70, {B}"), a="80", slide="Count in 10s: 60, 70, ___"),
        dict(q=f'What is the <b>ones</b> digit in 45?{choices([4, 5])}', a="5", slide="What is the ones digit in 45?  4 or 5?"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in that times-table"), ("ones digit", "the last digit"), ("both", "in the 5s and the 10s")],
        svg=FIVE_TEN,
        rule="Multiples of 5 end in 5 or 0. Multiples of 10 end in 0. Every multiple of 10 is also a multiple of 5.",
        stem="A multiple of ___ has a ___ in the ones place.",
    ),
    ido=[
        dict(prompt="Count the money in 5s.", svg=coins([5, 5, 5, 5, 5, 5]),
             work=frame(f'{BOX} dirhams') + frame(f'6 × 5 = {BOX}'), a="30 dirhams. 6 × 5 = 30",
             notes="DO: Touch each coin and count in 5s: 5, 10, 15, 20, 25, 30. SAY: '6 coins of 5 dirhams. 6 groups of 5. 6 × 5 = 30.' ASK: 'Look at the numbers we said. What is the last digit each time?' (5 or 0)."),
        dict(prompt="Count in 5s and in 10s. Fill in the tracks.", wide=True,
             svg=roomy(svg.stack(tagged("5s", track4(["30", "35", "40", "", "", "", "", ""])),
                                 tagged("10s", track4(["30", "40", "50", "", "", "", "", ""])), gap=12)),
             work="", a="5s: 45, 50, 55, 60, 65 · 10s: 60, 70, 80, 90, 100",
             notes="DO: Count on in 5s together, then in 10s. Write each number. ASK: 'Which numbers are on both tracks?' (30, 40, 50, 60). SAY: 'They all end in 0. Every multiple of 10 is also a multiple of 5.'"),
        dict(prompt="Look at the ones digit. Which are multiples of 10?", svg=cards([35, 70, 42, 90]),
             work=frame(f'Multiples of 10: {BOX} and {BOX}'), a="70 and 90 (ones digit 0). 35 is a multiple of 5, not 10. 42 is neither.",
             notes="THINK ALOUD: Cover the tens digit with your finger. '35: the ones digit is 5. A multiple of 5, but not 10. 70: the ones digit is 0. A multiple of 10, and of 5. 42: ones digit 2. Neither.'"),
    ],
    wedo=[
        dict(prompt="Shade the multiples of 5. Circle the multiples of 10.", wide=True, svg=roomy(hsq(50, write=True)),
             work=frame(f'A multiple of 10 has a {BOX} in the ones place.'), a="Shade 5, 10, 15 … 50. Circle 10, 20, 30, 40, 50. 0",
             notes="Count in 5s together while students shade. Then count in 10s and circle. ASK: 'What do you notice?' (two columns shaded: the 5 column and the 0 column; the circles are all in the 0 column)."),
        dict(prompt="Find the jump. Fill in the tracks.",
             svg=svg.stack(track4(["100", "", "", "70", "60"]), track4(["320", "325", "", "", ""]), gap=14),
             work="", a="90, 80 · 330, 335, 340",
             notes="ASK: 'Is it going up or down? In 5s or 10s?' Track 1 counts back in 10s. Track 2 counts on in 5s. Partners say each number aloud as they write."),
        dict(prompt="True or false?",
             work=tf("All multiples of 10 are multiples of 5.") + tf("All multiples of 5 are multiples of 10."),
             a="True · False (25 ends in 5, so it is not a multiple of 10)",
             notes="Partners decide, then justify. ASK: 'Can you find a multiple of 5 that is NOT a multiple of 10?' (15, 25, 35). Show the two number lines again."),
        dict(prompt="Count the money.", svg=coins([10, 10, 10, 10, 5, 5, 5, 5]), work=frame(f'{BOX} dirhams'), a="60 dirhams (40 + 20)",
             notes="ASK: 'Which coins will you count first?' Count the 10s: 10, 20, 30, 40. Then count on in 5s: 45, 50, 55, 60."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 5s. Fill in the missing numbers.", svg=track4(["5", "10", "15", "", "", "30", "", ""], per_row=4),
             work="", a="20, 25, 35, 40"),
        dict(stars=1, prompt="Count in 10s. Fill in the missing numbers.", svg=track4(["10", "20", "", "40", "", "", "70", ""], per_row=4),
             work="", a="30, 50, 60, 80"),
        dict(stars=1, prompt="Complete.",
             work=frame(f'A multiple of 10 has a {BOX} in the ones place.') + frame(f'A multiple of 5 has a {BOX} or a {BOX} in the ones place.'),
             a="0 · 5 or 0"),
        dict(stars=2, prompt="Circle the multiples of 5.", svg=cards([15, 22, 40, 53, 65, 90], per_row=3),
             work=frame(f'Which are also multiples of 10? {BOX} {BOX}'), a="15, 40, 65, 90 · 40 and 90"),
        dict(stars=2, prompt="Aisha counts in 5s. Circle Aisha's mistake.", svg=cards([455, 460, 465, 469, 475], w=62, gap=10),
             work=frame(f'It should be {BOX}'), a="469 should be 470"),
        dict(stars=2, prompt="Count the money.", svg=coins([10, 10, 10, 5, 5]), work=frame(f'{BOX} dirhams'), a="40 dirhams"),
        dict(stars=3, prompt="Sort the numbers: 35, 60, 82, 100, 45, 17", svg=sort_rows(["5s, not 10s", "5s and 10s", "neither"]),
             work="", a="35, 45 · 60, 100 · 82, 17"),
        dict(stars=3, multistep=False, prompt="Two numbers add to 65. One is a multiple of 5 but not 10. The other is a multiple of 10. Find two pairs.",
             work=frame(f'{BOX} + {BOX} = 65') + frame(f'{BOX} + {BOX} = 65'),
             a="Any two of: 5 + 60, 15 + 50, 25 + 40, 35 + 30, 45 + 20, 55 + 10"),
    ],
    exit=[
        dict(wide=True, prompt="Is 90 a multiple of 5? Is it a multiple of 10? How do you know?",
             work=yn("Multiple of 5?") + yn("Multiple of 10?") + frame(f'The ones digit is {BOX}.'),
             a="Yes and yes. The ones digit is 0."),
        dict(wide=True, prompt="Circle the multiples of 5: 45, 52, 70, 63.",
             work=vis(cards([45, 52, 70, 63], per_row=2)) + frame(f'{BOX} and {BOX}'),
             a="45 and 70"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 4 · Multiples of 5 and 10"
L["guide_url"] = "https://drive.google.com/file/d/1cUldrSAxEGXsTSgxxdVGGijH4Bx6Cb_c/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiple of 5 ends in 5 or 0, a multiple of 10 ends in 0, and every multiple of 10 is also a multiple of 5: “A multiple of 5 has a 5 or 0 in the ones place; a multiple of 10 has a 0.”</p>
<div class="dnm"><b>Do not miss:</b> the ones digit tells you. 5 or 0: a multiple of 5. Only 0: a multiple of 10. All 10s are 5s, not the other way round.</div>
<h4>Key model</h4><p>Number lines counting in 5s and in 10s, lined up; then the 1 to 50 square.</p>
<h4>Avoid</h4><p>“Ends in 5 or 0” as a trick with no counting model behind it. Saying multiples of 5 are even.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, shapes, length, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 5s from 20.</li><li>Count on in 10s from 60.</li><li>Find the ones digit: 45.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s and 10s is not fluent, stay here. Run the instructional assistant pre-teach: complete a number line in 5s, then in 10s, and notice which numbers are on both.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = a number in that times-table</li><li><b>ones digit</b> = the last digit</li><li><b>both</b> = in the 5s and the 10s</li></ul>
<h4>Teacher words</h4><ul><li>“What is the ones digit? Is it 5, 0, or something else?”</li><li>“Which numbers come when we count in 5s and in 10s?”</li><li>“Is every multiple of 10 also a multiple of 5? Is it true the other way?”</li></ul>
<h4>Routine</h4><p>Jump it (+5 or +10), read the ones digit, say the rule, sort and justify. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count coins in 5s: 6 × 5 = 30.</li><li>Fill a 5s track and a 10s track. Which numbers are on both?</li><li>Look at the ones digit: 5s end in 5 or 0; 10s end in 0.</li></ol>
<h4>Watch for</h4><ul><li><b>“All multiples of 5 are multiples of 10”:</b> “Is 25 a multiple of 10? It ends in 5.”</li><li><b>Reads the wrong digit:</b> cover the tens. “Only look at the ones digit.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the ones digit, partner B says “multiple of 5”, “of 10”, “both” or “neither”; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounts in 5s</b> (465, 469): “After 465, jump +5. The ones digit must be 0 or 5.”</li><li><b>Says multiples of 5 are even:</b> “45 ends in 5. Is it even?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “5, 0, or other?” before explaining. Stay under 50 on the square.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the number lines and the 1 to 50 square on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 5s and 10s, the ones-digit rule, and the overlap (all 10s are 5s). Leave the ★★★ sort and the 65 pairs, and 3-digit numbers, until the 2-digit rule is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>90 is a multiple of 5 and of 10: the ones digit is 0. Shows: uses the ones-digit rule.</li><li>Circle 45 and 70. Shows: applies “ends in 5 or 0”.</li></ul>
<h4>Show call</h4><p>Show 85 and 40. “Is 85 a multiple of 10? Is 40 a multiple of 5? How do you know?” (85: no, the ones digit is 5. 40: yes, it ends in 0, and every multiple of 10 is a multiple of 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“A multiple of 5 has a 5 or a 0 in the ones place.” “A multiple of 10 has a 0 in the ones place.” “I know ___ is a multiple of ___ because…”</p><h4>Support</h4><p>Hundred square and 5 dh and 10 dh coins on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have shape cards, a ruler and fraction strips on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 5s.", say="“20, 25… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 25 comes ___.”",
        tier2="Count along a number line in 5s, or hold up one hand per 5.",
        watch="Adding 1 (26) instead of 5. Response: “Each step is 5. 25 and 5 more is…?”",
        stuck="Gate: if counting in 5s and 10s is not fluent, run the instructional assistant pre-teach: number line in 5s, then in 10s."),
    _gd(point="Count on in 10s.", say="“60, 70… keep going.”",
        ell="Students say the count together, then a partner says it alone. Frame: “After 70 comes ___.”",
        tier2="Count on a hundred square, one row down each time.",
        watch="71 (adding 1). Response: “Count in 10s. Go one row down on the hundred square.”"),
    _gd(point="The ones digit is the last digit.", say="“Point to the ones digit in 45.”",
        ell="Say “ones” and point to the last digit; students repeat.",
        tier2="Show 45 on a place value chart with tens and ones places.",
        watch="Choosing 4 (the tens). Response: “The ones digit is the last one, on the right.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: multiple, ones digit, both.", point="Count in 5s and 10s on lined-up number lines. The 10s numbers are all on the 5s line too, because 2 jumps of 5 make 1 jump of 10.",
                       ell="Pre-teach 3 words only: multiple, ones digit, both. Say each word, students repeat, point to the lines.",
                       student="“A multiple of ___ has a ___ in the ones place.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: draw the jumps on the number line before stating the rule. Keep both lines visible.")
for p, g in zip(L["ido"], [
    _gd(point="Counting in 5s gives multiples of 5: 6 × 5 = 30.", say="“Count the coins in 5s with me.”", student="“6 groups of 5 is 30. 6 × 5 = 30.”",
        ell="Pre-teach “coin” and “dirhams”. Students echo “5, 10, 15…” as you touch each coin.",
        tier2="Use real or paper 5 dh coins; touch each one.",
        watch="Counting each coin as 1 (6 dirhams). Response: “Each coin is worth 5. Count in 5s.”"),
    _gd(point="Fill a 5s track and a 10s track; the 10s are on both.", say="“Which numbers come when we count in both 5s and 10s?”",
        student="“30, 40, 50, 60 are on both. They end in 0.”",
        ell="Point and say “both”. Frame: “___ is on both tracks.”",
        tier2="Put the two tracks one above the other and draw lines between the numbers that match.",
        watch="Losing the step after 40 on the 5s track. Response: “40 and 5 more. Use your hand: 5 fingers.”"),
    _gd(point="Use the ones digit: 5 or 0 is a multiple of 5; 0 is a multiple of 10.", say="“What is the ones digit? 5, 0, or something else?”",
        student="“70 is a multiple of 10 because it has a 0 in the ones place.”",
        ell="Point to the ones digit on each card. Students say “zero” or “five” or “neither”.",
        tier2="Cover the tens digit so only the ones digit shows.",
        watch="Choosing 35 as a multiple of 10. Response: “It ends in 5. A multiple of 10 ends in 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Shade the 5s, circle the 10s: two columns, and the circles sit inside the shading.", say="“What do you notice?”",
        student="“All the multiples of 10 are also multiples of 5.”",
        ell="Pre-teach “shade” and “circle” by doing one of each. Frame: “I notice ___.”",
        tier2="Count aloud in 5s as students shade.",
        watch="Shading every 5th square from the wrong start. Response: “Start at 5. Count on 5: 10.”"),
    _gd(point="Count back in 10s and on in 5s.", say="“Going up or down? In 5s or 10s?”",
        ell="Gesture down for “back” and up for “on”. Students say “back in 10s” or “on in 5s”.",
        tier2="Give a number line for each track.",
        watch="Continuing in 10s on the 5s track (330, 340). Response: “320 to 325. What is the jump?”",
        stuck="Point to the last two numbers: “What is the jump?”"),
    _gd(point="All 10s are 5s; not all 5s are 10s.", say="“Can you find a multiple of 5 that is not a multiple of 10?”",
        student="“False. 25 is a multiple of 5 but not 10.”",
        ell="Pre-teach “all”, “true” and “false” with thumbs up and down. Frame: “It is false because ___.”",
        tier2="Point to the shaded hundred square: “Is every shaded square circled?”",
        watch="Saying both are true (the WR-flagged reverse). Response: “Find 25. Is it circled?”"),
    _gd(point="Count 10s first, then count on in 5s.", say="“Which coins will you count first?”",
        ell="Students name each coin: “10 dirhams”, “5 dirhams”. Frame: “40 and 20 is ___.”",
        tier2="Sort the coins into 10 dh and 5 dh first.",
        watch="Counting all the coins in 10s (80 dirhams). Response: “Look at the small coins. How much is each?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count on in 5s.",
        steps="1. Read the numbers given. 2. Add 5 each time. 3. Check with the 30.",
        tell="“Every step is 5. The numbers end in 5 or 0.”",
        ell="Count aloud: “5, 10, 15, ___.” Point to each box.",
        tier2="Number line in 5s or the hundred square.",
        watch="Missing 25 after 20. Response: “20 and 5 more is…? Ends in 5 or 0?”"),
    _gd(point="Count on in 10s.",
        steps="1. Read the numbers given. 2. Add 10 each time. 3. Check with the 40 and 70.",
        tell="“Every step is 10. Every number ends in 0.”",
        ell="Count aloud: “10, 20, ___.” Point to each box.",
        tier2="Hundred square: go one row down each time.",
        watch="Counting in 5s by mistake (25). Response: “Does 25 end in 0? Count in 10s.”"),
    _gd(point="The ones-digit rule in words.",
        steps="1. Look at the 10s track: what do they end in? 2. Look at the 5s track: what do they end in? 3. Write the digits.",
        tell="“Write one digit in each box, not a whole number.”",
        ell="Read each sentence aloud together. Point to “ones place” on a place value chart.",
        tier2="Show the two tracks and circle the ones digits.",
        watch="Writing 10 in the first box. Response: “Just the ones digit. What is the last digit of 10?”"),
    _gd(point="★★ Circle multiples of 5, then pick out the 10s.",
        steps="1. Look at each ones digit. 2. Circle the 5s and 0s. 3. Of those, pick the ones ending in 0.",
        tell="“Look at the last digit only. A 5 in the tens does not count.”",
        ell="Frame: “The ones digit is ___, so it is / is not a multiple of 5.”",
        tier2="Cover the tens digit.",
        watch="Circling 53 (has a 5, but in the tens). Response: “Where is the 5? Is it the ones digit?”"),
    _gd(point="★★ Spot the mistake in a 5s count.",
        steps="1. Read each number. 2. Check the ones digit is 5 or 0. 3. Circle the one that is not. 4. Write the right number.",
        tell="“Every number in a 5s count ends in 5 or 0. Find the one that does not.”",
        ell="Pre-teach “mistake” = wrong. Frame: “___ is a mistake. It should be ___.”",
        tier2="Count in 5s aloud from 455 with a number line.",
        watch="Writing 468 or 469 as the fix. Response: “465 and 5 more is…?”",
        reveals="Whether the student checks the ones digit: 469 cannot be a multiple of 5."),
    _gd(point="★★ Mixed coins: 10s then 5s.",
        steps="1. Count the 10 dh coins in 10s. 2. Count on the 5 dh coins in 5s. 3. Write the total.",
        tell="“Start with the big coins. Then count on in 5s.”",
        ell="Students name each coin before counting. Frame: “30 and 10 is ___.”",
        tier2="Give paper coins to sort into 10 dh and 5 dh first.",
        watch="Counting the 5 dh coins as 10 dh (50 dirhams). Response: “How much is the small coin?”"),
    _gd(point="★★★ Sort by the ones digit.",
        steps="1. Look at the ones digit. 2. 5 goes in “5s, not 10s”. 3. 0 goes in “5s and 10s”. 4. Anything else is “neither”.",
        tell="“A number ending in 0 is in the 5s and the 10s.”",
        ell="Read each row label aloud and point to it. Frame: “___ goes in ___ because ___.”",
        tier2="Sort number cards first, covering the tens digit.",
        watch="Putting 60 in “5s, not 10s”. Response: “Ends in 0. Is it a multiple of 10 too?”",
        reveals="The overlap: 60 and 100 go in “both”. Skip if overloaded."),
    _gd(point="★★★ Reason: a 5-ending number plus a multiple of 10 makes 65.",
        steps="1. Pick a multiple of 10, like 60. 2. Find what is left: 65 − 60. 3. Check it ends in 5. 4. Try a different 10.",
        tell="“One number ends in 5, the other ends in 0.”",
        ell="Frame: “___ + ___ = 65.”",
        tier2="Give QR 10 and QR 5 notes to make 65 riyals two ways.",
        watch="Using two multiples of 10, or 60 + 5 and 5 + 60 as two pairs. Response: “Find a different 10 number.”",
        reveals="Working systematically. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="90 is a multiple of 5 and 10.",
        ell="Read the questions aloud. Students say the stem: “The ones digit is ___.”",
        tier2="Allow the 5s and 10s tracks.",
        watch="Saying no to multiple of 5. Response: “Does it end in 5 or 0?”",
        reveals="Uses the ones-digit rule: 0 means a multiple of 10 and of 5."),
    _gd(point="Circle the multiples of 5.",
        ell="Point to the ones digit on each card.",
        tier2="Allow them to cover the tens digits.",
        watch="Circling 52. Response: “The 5 is in the tens. Look at the ones.”",
        reveals="Applies “ends in 5 or 0”. Students who circle 52 or 63 are reading the tens digit."),
]): p["guide"] = g

L["warm4"] = [
    W(calc("17 − 8"), "9", "17 − 8 = ___", "Subtract", "fluency", calc=True),
    W(f'Count the vertices.<div class="vis">{poly(6)}</div>' + eq("{B} vertices"), "6 vertices", "Count the vertices of the shape. ___ vertices", "Shapes", "last term"),
    W("A desk is 70 ___ tall. Circle the unit." + picks("cm", "m"), "cm", "A desk is 70 ___ tall. cm or m?", "Length", "last month"),
    W(f'Find half of 8.<div class="vis">{svg.dots(8, per_row=4, r=13, gap=36)}</div>' + eq("Half of 8 = {B}"), "4", "Half of 8 = ___", "Fractions", "last week"),
]
L["student_intro"] = "In this lesson we will find multiples of 5 and 10. We will use the ones digit to explain how we know."

# Upgrade (24 Nov): a student-facing Introduce line on every note, a 'why' on the teaching point, tools set up with the numbers.
upgrade(L, {
    "prereq": [
        ("In this problem we count on in 5s from 20.", "Each jump adds 5, so the ones digit goes 5, 0, 5, 0.", [{"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": [20, 25], "marks": [{"at": 30, "show": "?"}], "answer": 30}]),
        ("In this problem we count on in 10s from 60.", "Each jump adds 1 ten, so the ones digit stays 0.", [{"k": "hundred", "end": 100, "multiples": 10}]),
        ("In this problem we find the ones digit in 45.", "The ones digit tells us how many ones are left after the tens.", [{"k": "pvchart", "cols": ["T", "O"], "digits": 45}]),
    ],
    "ido": [
        ("In this problem we count 5 dh coins in 5s.", "6 coins of 5 is 6 groups of 5, so counting in 5s and 6 × 5 give the same total.", [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "multchart", "col": 5, "hit": [6, 5]}]),
        ("In this problem we fill a 5s track and a 10s track.", "Two jumps of 5 make one jump of 10, so every 10s number is on the 5s track.", [{"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all"}]),
        ("In this problem we look at the ones digit to find multiples of 10.", "Counting in 10s from 0 always lands on a whole ten, so the ones digit is 0.", [{"k": "hundred", "end": 100, "multiples": 10}]),
    ],
    "wedo": [
        ("In this problem we shade the multiples of 5 and circle the multiples of 10.", "The circles sit inside the shading because 10 is two 5s.", [{"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}]),
        ("In this problem we count back in 10s and on in 5s.", "The jump size stays the same along a track.", [{"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all"}, {"k": "numberline", "from": 320, "to": 340, "step": 5, "labels": "all"}]),
        ("In this problem we decide true or false.", "A multiple of 5 that ends in 5 is half-way between two tens, so it is not a multiple of 10.", [{"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}]),
        ("In this problem we count 10 dh and 5 dh coins.", "Counting the bigger coins first makes fewer steps.", [{"k": "coins", "coins": [10, 10, 10, 10, 5, 5, 5, 5]}]),
    ],
    "youdo": [
        ("In this problem we count in 5s to fill the track.", None, [{"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": [5, 10, 15, 30]}]),
        ("In this problem we count in 10s to fill the track.", None, [{"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": [10, 20, 40, 70]}]),
        ("In this problem we write the ones digit rule.", "The rule comes from the tracks we counted.", [{"k": "hundred", "end": 100, "multiples": 5}]),
        ("In this problem we circle multiples of 5, then find the multiples of 10.", None, [{"k": "hundred", "end": 100, "multiples": 5}]),
        ("In this problem we find the mistake in a 5s count.", None, [{"k": "numberline", "from": 455, "to": 475, "step": 5, "labels": "all"}]),
        ("In this problem we count 10 dh and 5 dh coins.", None, [{"k": "coins", "coins": [10, 10, 10, 5, 5]}]),
        ("In this problem we sort numbers by the ones digit.", None, [{"k": "sorter"}]),
        ("In this problem we find 2 numbers that add to 65.", None, [{"k": "coins", "bills": [50, 10, 5], "coins": []}]),
    ],
    "exit": [
        ("In this problem we decide if 90 is a multiple of 5 and of 10.", None, [{"k": "hundred", "end": 100, "multiples": 5}]),
        ("In this problem we circle the multiples of 5.", None, [{"k": "hundred", "end": 100, "multiples": 5}]),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _cnt(start, step, n, back=False):
    """support card: count in steps on a track"""
    vals = [start - i * step if back else start + i * step for i in range(n)]
    lo, hi = min(vals), max(vals)
    return _S([f"Make towers of {step} cubes (or use {step} dh coins).", f"Add {'(take away) ' if back else ''}1 tower at a time. Say the total each time."],
              [f"Draw a number line from {lo} to {hi}.", f"Draw jumps of {step}. Write the number at each jump."],
              f"“Each jump is {step}. Look: the ones digit goes " + ("5, 0, 5, 0.”" if step == 5 else "0, 0, 0.”"),
              {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all"})


def _ones(nums, what="5"):
    return _S(["Build each number with rods and cubes.", "Look at the loose cubes (the ones). 0 or 5 cubes left? Then it is in the 5s."],
              ["Find each number on a 100 square with the 5s shaded.", "Is it in the shaded columns (5 and 0)?"],
              "“Counting in 5s lands on 5 or 0 in the ones, because 2 fives make a ten.”",
              {"k": "hundred", "end": 100, "multiples": 5, "shade": list(nums)})


def _money(coins):
    t = sum(coins)
    tens = [c for c in coins if c == 10]
    return _S(["Lay out the coins. Put the 10 dh coins first.", f"Count the 10s: {', '.join(str(10 * (i + 1)) for i in range(len(tens)))}. Count on the 5s."],
              ["Draw a number line. Jump 10s, then 5s.", f"Land on {t}."], "“Each coin is worth its number. 10s first, then count on in 5s.”",
              {"k": "coins", "coins": list(coins)}, {"k": "numberline", "from": 0, "to": t, "step": 5, "labels": "all"})


_sup(L, {
    "prereq": [_cnt(20, 5, 3), _cnt(60, 10, 3),
               _S(["Build 45: 4 rods and 5 cubes.", "The loose cubes are the ones: 5."], ["Draw 45 on a Tens | Ones chart.", "Ring the ones column."], "“The ones digit is the last digit: 5.”",
                  {"k": "pvchart", "cols": ["T", "O"], "digits": 45})],
    "ido": [_S(["Lay out 6 coins of 5 dh.", "Touch each one: 5, 10, 15, 20, 25, 30."], ["Draw 6 jumps of 5 on a number line.", "Write each landing number."],
               "“6 groups of 5 is 30. Every count ends in 5 or 0.”", {"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}),
            _S(["Make a cube train in towers of 5 from 30 to 65.", "Join every 2 towers of 5 to make a 10. Count in 10s to 100."], ["Draw a 5s line over a 10s line.", "Ring the numbers on both lines."],
               "“2 jumps of 5 make 1 jump of 10, so the 10s are on the 5s line too.”", {"k": "numberline", "from": 30, "to": 65, "step": 5, "labels": "all"}, {"k": "numberline", "from": 30, "to": 100, "step": 10, "labels": "all"}),
            _ones([35, 70, 42, 90])],
    "wedo": [_S(["Put a counter on every 5th square of a 1 to 50 square.", "Put a ring on every 10th square."], ["Shade the 5s. Circle the 10s.", "See the 2 columns."],
                "“The 10s are inside the 5s, because 10 is 2 fives.”", {"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}),
             _S(["Track 1: take away 1 ten rod at a time from 100.", "Track 2: add 5 cubes at a time from 320."], ["Draw jumps on 2 number lines.", "Write the missing numbers."],
                "“Find the jump first: the same jump every time.”", {"k": "numberline", "from": 60, "to": 100, "step": 10, "labels": "all"}, {"k": "numberline", "from": 320, "to": 340, "step": 5, "labels": "all"}),
             _ones([10, 20, 25, 30, 35]), _money([10, 10, 10, 10, 5, 5, 5, 5])],
    "youdo": [_cnt(5, 5, 8), _cnt(10, 10, 8),
              _S(["Count QR 5 notes: look at each total. Count QR 10 notes: look at each total."], ["Write the 5s and the 10s in 2 rows.", "Ring the last digit of each."],
                 "“The rule comes from counting: 5s end in 5 or 0, 10s end in 0.”", {"k": "hundred", "end": 100, "multiples": 5}),
              _ones([15, 22, 40, 53, 65, 90]),
              _S(["Count in 5s from 455 with cubes in towers of 5.", "Which card is not on your count?"], ["Draw jumps of 5 from 455 to 475.", "469 is not on a jump."],
                 "“Every 5s number ends in 5 or 0. 469 ends in 9.”", {"k": "numberline", "from": 455, "to": 475, "step": 5, "labels": "all"}),
              _money([10, 10, 10, 5, 5]),
              _S(["Write each number on a card.", "Build each with rods and cubes. Sort by the loose cubes: 5, 0 or other."], ["Draw 3 boxes: 5s not 10s, both, neither.", "Look at the ones digit of each."],
                 "“0 ones: in the 5s and the 10s. 5 ones: only the 5s.”", {"k": "sorter"}, {"k": "hundred", "end": 100, "multiples": 5, "shade": [35, 60, 82, 100, 45, 17]}),
              _S(["Make QR 65 with QR 10 and QR 5 notes.", "Put the 10s in one pile: 60. One QR 5 left: 5. So 60 + 5.", "Swap: 50 + 15, 40 + 25."],
                 ["Draw a bar of 65. Split it: a 10s part and a part ending in 5."], "“One part ends in 0, the other ends in 5.”",
                 {"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [60, 5]}, {"k": "coins", "bills": [10, 10, 10, 10, 10, 10, 5], "coins": []})],
    "exit": [_ones([90]), _ones([45, 52, 70, 63])],
})

L["warm4_guides"] = [
    _g0(intro="We subtract 8 from 17.", steps=["Count back 7 to 10.", "Count back 1 more: 9.", "Write 9."],
        point="Going back to 10 first makes the step easy, because 17 is 10 and 7.", ell="Frame: “17 take away 8 is ___.”", tier2="Use a ten frame: 17 counters, take 8.",
        watch="Writing 11 or 25. Response: “Take away means count back.”", tools=[{"k": "numberline", "from": 5, "to": 20, "step": 1, "labels": "all", "jumps": [[17, 10, "−7"], [10, 9, "−1"]]}],
        support=_S(["Put 17 counters on 2 ten frames.", "Take away 7 from the second frame, then 1 from the first.", "Count what is left: 9."], ["Draw 17 dots: a full 10 and 7.", "Cross out 8."],
                   "“17 take away 8 leaves 9.”", {"k": "tenframe", "count": 10, "frames": 2, "count2": 7})),
    _g0(intro="We count the vertices.", steps=["Put a finger on one corner.", "Count each corner once: 1 to 6.", "Write 6."],
        point="A vertex is a corner where 2 sides meet; a hexagon has 6.", ell="Frame: “The shape has ___ vertices.”", tier2="Put a counter on each corner.",
        watch="Counting the same corner twice. Response: “Mark each corner when you count it.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["vertices"]}],
        support=_S(["Hold a hexagon pattern block.", "Put a sticker on each corner. Count the stickers."], ["Draw the hexagon. Dot each corner and number it."],
                   "“Each corner is a vertex. 6 vertices.”", {"k": "patternblocks", "pieces": ["hexagon"]})),
    _g0(intro="We choose the unit.", steps=["Think: how tall is a desk?", "70 m is taller than a building.", "70 cm fits a desk: circle cm."],
        point="We pick the unit that makes sense: centimeters for small things, meters for big things.", ell="Frame: “A desk is 70 ___ tall.”", tier2="Show a meter stick next to a desk.",
        watch="Circling m. Response: “Is a desk taller than the classroom?”", tools=[{"k": "ruler", "unit": "cm", "length": 30}],
        support=_S(["Stand a meter stick next to a desk.", "The desk is less than 1 m: about 70 cm."], ["Draw a desk next to a 1 m bar.", "The desk is shorter than 1 m."],
                   "“1 m is 100 cm. A desk is less than 1 m, so we use cm.”", {"k": "ruler", "unit": "cm", "length": 30})),
    _g0(intro="We find half of 8.", steps=["Share 8 dots into 2 equal groups.", "Count 1 group: 4.", "Write 4."],
        point="Half means 2 equal parts; 4 and 4 make 8.", ell="Frame: “Half of 8 is ___.”", tier2="Share 8 counters into 2 cups.",
        watch="Writing 16 (doubled). Response: “Half: share into 2.”", tools=[{"k": "counters", "n": 8, "rows": 4}],
        support=_S(["Share 8 counters into 2 cups.", "Count 1 cup."], ["Draw a line through the middle of the 8 dots.", "Count 1 side."], "“2 equal parts of 8 are 4 each.”",
                   {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Jumps of 5 or 10 first, then the 100 square pattern, then the counting stick or coins.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 5, "to": 20, "step": 1, "labels": "all", "jumps": [[17, 10, "−7"], [10, 9, "−1"]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "partwhole", "whole": 17, "parts": [8, "?"], "answer": 9}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
        [{"k": "counters", "n": 8, "rows": 4}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}, {"k": "tenframe", "count": 8}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": [20, 25], "marks": [{"at": 30, "show": "?"}], "answer": 30}, {"k": "hundred", "shade": [30]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "numberline", "from": 60, "to": 80, "step": 10, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 10}, {"k": "countingstick", "step": 10}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 45}, {"k": "bundles", "tens": 4, "ones": 5}],
    ],
    "ido": [
        [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 30]}],
        [{"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5}, {"k": "countingstick", "step": 5, "from": 30}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}, {"k": "hundred", "end": 100, "multiples": 10}, {"k": "countingstick", "step": 10}],
    ],
    "wedo": [
        [{"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "countingstick", "step": 5}],
        [{"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 50}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "coins", "coins": [10, 10, 10, 10, 5, 5, 5, 5]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": [5, 10, 15, 30]}, {"k": "hundred", "multiples": 5, "window": [1, 40]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": [10, 20, 40, 70]}, {"k": "hundred", "multiples": 10}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "multiples": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "multiples": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "numberline", "from": 455, "to": 475, "step": 5, "labels": "all"}, {"k": "countingstick", "step": 5, "from": 455}],
        [{"k": "coins", "coins": [10, 10, 10, 5, 5]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 40]}],
        [{"k": "sorter"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "multiples": 5, "shade": [35, 60, 82, 100, 45, 17]}],
        [{"k": "numberline", "from": 50, "to": 65, "step": 5, "labels": [50, 60, 65], "jumps": [[50, 60, "+10"], [60, 65, "+5"]]}, {"k": "coins", "bills": [50, 10, 5], "coins": []}, {"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [60, 5]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "multiples": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "sorter", "items": [45, 52, 70], "groups": ["0", "5", "other"], "sort": "ones"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "end": 100, "multiples": 5}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "numberline", "from": 5, "to": 20, "step": 1, "labels": "all", "jumps": [[17, 10, "−7"], [10, 9, "−1"]]}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ([{"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 8, "rows": 4}], {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 20, "to": 30, "step": 5, "labels": "all"}, {"k": "hundred", "shade": [30]}),
        ({"k": "numberline", "from": 60, "to": 80, "step": 10, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 10}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 45}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}),
    ],
    "ido": [
        ({"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}),
        ({"k": "numberline", "from": 30, "to": 65, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5}),
        ({"k": "hundred", "end": 100, "multiples": 5, "shade": [35, 70, 42, 90]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
    ],
    "wedo": [
        ({"k": "hundred", "end": 100, "window": [1, 50], "multiples": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "hundred", "end": 100, "multiples": 5, "shade": [10, 20, 25, 30, 35]}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 5, 5, 5, 5]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 5, "to": 40, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 40]}),
        ({"k": "numberline", "from": 10, "to": 80, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}),
        ({"k": "hundred", "end": 100, "multiples": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "hundred", "end": 100, "multiples": 5, "shade": [15, 22, 40, 53, 65, 90]}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "numberline", "from": 455, "to": 475, "step": 5, "labels": "all"}, [{"k": "countingstick", "step": 5, "from": 455}, {"k": "numberline", "from": 455, "to": 475, "step": 5, "labels": "all"}]),
        ({"k": "coins", "coins": [10, 10, 10, 5, 5]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all"}),
        ({"k": "sorter"}, {"k": "hundred", "end": 100, "multiples": 5, "shade": [35, 60, 82, 100, 45, 17]}),
        ({"k": "coins", "bills": [50, 10, 5], "coins": []}, {"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [60, 5]}),
    ],
    "exit": [
        ({"k": "hundred", "end": 100, "multiples": 5, "shade": [90]}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "hundred", "end": 100, "multiples": 5, "shade": [45, 52, 70, 63]}, {"k": "sorter", "items": [45, 52, 70], "groups": ["0", "5", "other"], "sort": "ones"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 17 − 8 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 5, 'to': 20, 'step': 1, 'labels': 'all', 'jumps': [[17, 10, '−7'], [10, 9, '−1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 vertices (fingers or the 6 card): 6 vertices', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['vertices']}),
        dict(mode='hold_up', card='word', prompt='Show the card: cm or m?', choices=['cm', 'm'], answer='cm', correct_when='Shows cm: cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 8, 'rows': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 5, 'labels': [20, 25], 'marks': [{'at': 30, 'show': '?'}], 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[70, 80, 90], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'numberline', 'from': 60, 'to': 80, 'step': 10, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 45}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['20 dirhams', '30 dirhams', '40 dirhams'], answer='30 dirhams', correct_when='Points to or taps 30 dirhams: 30 dirhams. 6 × 5 = 30', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
        dict(mode='say', prompt='Tell me your answer.', frame='30, 40, 50, 60 are on both. They end in ___.', correct_when='Says it (or points while the adult says it): 5s: 45, 50, 55, 60, 65 · 10s: 60, 70, 80, 90, 100', tool={'k': 'numberline', 'from': 30, 'to': 100, 'step': 5, 'labels': 'all'}),
        dict(mode='point', prompt='Point to the one: which are multiples of 10?', correct_when='Points to 70 and 90 (ones digit 0). 35 is a multiple of 5, not 10. 42 is neither.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10'], [80, 90, '+10'], [90, 100, '+10']]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the multiples of 10.', correct_when='Points to Shade 5, 10, 15 … 50. Circle 10, 20, 30, 40, 50. 0', tool={'k': 'hundred', 'end': 100, 'window': [1, 50], 'multiples': 5}),
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 90, 80 · 330, 335, 340', tool={'k': 'numberline', 'from': 50, 'to': 100, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True · False (25 ends in 5, so it is not a multiple of 10)', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams (40 + 20)', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 5, 5, 5, 5]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 20, 25, 35, 40', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 5, 'labels': [5, 10, 15, 30]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 30, 50, 60, 80', tool={'k': 'numberline', 'from': 0, 'to': 80, 'step': 10, 'labels': [10, 20, 40, 70]}),
        dict(mode='hold_up', card='number', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): 0 · 5 or 0', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='say', prompt='Tell me the numbers.', frame='They are ___, ___, ___, ___.', correct_when='Says them (or points to them): 15, 40, 65, 90 · 40 and 90', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='point', prompt="Point to Aisha's mistake.", correct_when='Points to 469 should be 470', tool={'k': 'numberline', 'from': 455, 'to': 475, 'step': 5, 'labels': 'all'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['30 dirhams', '40 dirhams', '50 dirhams'], answer='40 dirhams', correct_when='Points to or taps 40 dirhams: 40 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10, 5, 5]}),
        dict(mode='say', prompt='Tell me the numbers.', frame='They are ___, ___, ___, ___.', correct_when='Says them (or points to them): 35, 45 · 60, 100 · 82, 17', tool={'k': 'sorter'}),
        dict(mode='point', prompt='Point to two pairs.', correct_when='Points to Any two of: 5 + 60, 15 + 50, 25 + 40, 35 + 30, 45 + 20, 55 + 10', tool={'k': 'numberline', 'from': 50, 'to': 65, 'step': 5, 'labels': [50, 60, 65], 'jumps': [[50, 60, '+10'], [60, 65, '+5']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: how do you know?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes and yes. The ones digit is 0.', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says them (or points to them): 45 and 70', tool={'k': 'sorter', 'items': [45, 52, 70], 'groups': ['0', '5', 'other'], 'sort': 'ones'}),
    ],
})
