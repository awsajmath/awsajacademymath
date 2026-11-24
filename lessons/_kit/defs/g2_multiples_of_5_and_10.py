"""G2 · Multiples of 5 and 10.
Sources: WRM Y3 Autumn Block 3 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a 5s number line lined up over a
10s number line, big number tracks, a 1 to 50 square, number cards and US coins (5¢ and 10¢, the school uses US money)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g2_mult import (track4, jumps, hsq, coins, cards, sort_rows, roomy, pw, vis, frame, SP, F)


def yn(t):
    return f'<p class="frame">{t} <span class="pick">Yes</span> <span class="pick">No</span></p>'


def tf(t):
    return f'<p class="frame">{t} <span class="pick">True</span> <span class="pick">False</span></p>'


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
    warm_domains=["Shapes", "Length", "Fractions", "Time"],
    warm=[
        dict(low=dict(q=f'A shape with 8 sides is a…{choices(["hexagon", "octagon"])}', a="octagon", slide="A shape with 8 sides is a hexagon or an octagon?"),
             high=dict(q=f'A triangle-based pyramid has {SBOX} vertices.', a="4", slide="A triangle-based pyramid has ___ vertices.")),
        dict(low=dict(q=f'A desk is 70 {SBOX} tall. cm or m?', a="cm", slide="A desk is 70 ___ tall. cm or m?"),
             high=dict(q=f'A wall is 3 {SBOX} tall. cm or m?', a="m", slide="A wall is 3 ___ tall. cm or m?")),
        dict(low=dict(q=f'Half of 6 = {SBOX}', a="3", slide="Half of 6 = ___"),
             high=dict(q=f'2 thirds + {SBOX} third = 1 whole', a="1", slide="2 thirds + ___ third = 1 whole")),
        dict(low=dict(q=f"1 hour after 3 o'clock is {SBOX} o'clock.", a="4", slide="1 hour after 3 o'clock is ___ o'clock."),
             high=dict(q=f'1 hour after half past 8 is half past {SBOX}.', a="9", slide="1 hour after half past 8 is half past ___.")),
    ],
    prereq=[
        dict(q=f'Count in 5s.<p class="big">15, 20, 25, {SBOX}</p>', a="30", slide="Count in 5s: 15, 20, 25, ___"),
        dict(q=f'Count in 10s.<p class="big">50, 60, 70, {SBOX}</p>', a="80", slide="Count in 10s: 50, 60, 70, ___"),
        dict(q=f'What is the <b>ones</b> digit in 45?{choices([4, 5])}', a="5", slide="What is the ones digit in 45?  4 or 5?"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in that times-table"), ("ones digit", "the last digit"), ("both", "in the 5s and the 10s")],
        svg=FIVE_TEN,
        rule="Multiples of 5 end in 5 or 0. Multiples of 10 end in 0. Every multiple of 10 is also a multiple of 5.",
        stem="A multiple of ___ has a ___ in the ones column.",
    ),
    ido=[
        dict(prompt="How much money? Count in 5s.", svg=coins([5, 5, 5, 5, 5, 5]),
             work=frame(f'{BOX} ¢') + frame(f'6 × 5 = {BOX}'), a="30¢. 6 × 5 = 30",
             notes="DO: Touch each coin and count in 5s: 5, 10, 15, 20, 25, 30. SAY: '6 coins of 5 cents. 6 lots of 5. 6 × 5 = 30.' ASK: 'Look at the numbers we said. What is the last digit each time?' (5 or 0)."),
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
             work=frame(f'A multiple of 10 has a {BOX} in the ones column.'), a="Shade 5, 10, 15 … 50. Circle 10, 20, 30, 40, 50. 0",
             notes="Count in 5s together while students shade. Then count in 10s and circle. ASK: 'What do you notice?' (two columns shaded: the 5 column and the 0 column; the circles are all in the 0 column)."),
        dict(prompt="Count back. Fill in the tracks.",
             svg=svg.stack(track4(["100", "", "", "70", "60"]), track4(["320", "325", "", "", ""]), gap=14),
             work="", a="90, 80 · 330, 335, 340",
             notes="ASK: 'Is it going up or down? In 5s or 10s?' Track 1 counts back in 10s. Track 2 counts on in 5s. Partners say each number aloud as they write."),
        dict(prompt="True or false?",
             work=tf("All multiples of 10 are multiples of 5.") + tf("All multiples of 5 are multiples of 10."),
             a="True · False (25 ends in 5, so it is not a multiple of 10)",
             notes="Partners decide, then justify. ASK: 'Can you find a multiple of 5 that is NOT a multiple of 10?' (15, 25, 35). Show the two number lines again."),
        dict(prompt="How much money?", svg=coins([10, 10, 10, 10, 5, 5, 5, 5]), work=frame(f'{BOX} ¢'), a="60¢ (40¢ + 20¢)",
             notes="ASK: 'Which coins will you count first?' Count the 10s: 10, 20, 30, 40. Then count on in 5s: 45, 50, 55, 60."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 5s. Fill in the missing numbers.", svg=track4(["5", "10", "15", "", "", "30", "", ""], per_row=4),
             work="", a="20, 25, 35, 40"),
        dict(stars=1, prompt="Count in 10s. Fill in the missing numbers.", svg=track4(["10", "20", "", "40", "", "", "70", ""], per_row=4),
             work="", a="30, 50, 60, 80"),
        dict(stars=1, prompt="Complete.",
             work=frame(f'A multiple of 10 has a {BOX} in the ones column.') + frame(f'A multiple of 5 has a {BOX} or a {BOX} in the ones column.'),
             a="0 · 5 or 0"),
        dict(stars=2, prompt="Circle the multiples of 5.", svg=cards([15, 22, 40, 53, 65, 90], per_row=3),
             work=frame(f'Which are also multiples of 10? {BOX} {BOX}'), a="15, 40, 65, 90 · 40 and 90"),
        dict(stars=2, prompt="Aisha counts in 5s. Circle Aisha's mistake.", svg=cards([455, 460, 465, 469, 475], w=62, gap=10),
             work=frame(f'It should be {BOX}'), a="469 should be 470"),
        dict(stars=2, prompt="How much money?", svg=coins([10, 10, 10, 5, 5]), work=frame(f'{BOX} ¢'), a="40¢"),
        dict(stars=3, prompt="Sort the numbers: 35, 60, 82, 100, 45, 17", svg=sort_rows(["5s, not 10s", "5s and 10s", "neither"]),
             work="", a="35, 45 · 60, 100 · 82, 17"),
        dict(stars=3, prompt="Two numbers add to 65. One is a multiple of 5 but not 10. The other is a multiple of 10. Find two pairs.",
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
    "Title": """<h4>Lesson in one sentence</h4><p>A multiple of 5 ends in 5 or 0, a multiple of 10 ends in 0, and every multiple of 10 is also a multiple of 5: “A multiple of 5 has a 5 or 0 in the ones column; a multiple of 10 has a 0.”</p>
<div class="dnm"><b>Do not miss:</b> the ones digit tells you. 5 or 0: a multiple of 5. Only 0: a multiple of 10. All 10s are 5s, not the other way round.</div>
<h4>Key model</h4><p>Number lines counting in 5s and in 10s, lined up; then the 1 to 50 square.</p>
<h4>Avoid</h4><p>“Ends in 5 or 0” as a trick with no counting model behind it. Saying multiples of 5 are even.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: shapes, length, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 5s from 15.</li><li>Count on in 10s from 50.</li><li>Find the ones digit: 45.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s and 10s is not fluent, stay here. Run the TA pre-teach: complete a number line in 5s, then in 10s, and notice which numbers are on both.</div>""",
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“A multiple of 5 has a 5 or a 0 in the ones column.” “A multiple of 10 has a 0 in the ones column.” “I know ___ is a multiple of ___ because…”</p><h4>Support</h4><p>Hundred square and 5¢ / 10¢ coins on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a pyramid shape, a ruler and a clock on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 5s.", say="“15, 20, 25… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 25 comes ___.”",
        tier2="Count along a number line in 5s, or hold up one hand per 5.",
        watch="Adding 1 (26) instead of 5. Response: “Each step is 5. 25 and 5 more is…?”",
        stuck="Gate: if counting in 5s and 10s is not fluent, run the TA pre-teach: number line in 5s, then in 10s."),
    _gd(point="Count on in 10s.", say="“50, 60, 70… keep going.”",
        ell="Students say the count together, then a partner says it alone. Frame: “After 70 comes ___.”",
        tier2="Count on a hundred square, one row down each time.",
        watch="71 (adding 1). Response: “Count in 10s. Go one row down on the hundred square.”"),
    _gd(point="The ones digit is the last digit.", say="“Point to the ones digit in 45.”",
        ell="Say “ones” and point to the last digit; students repeat.",
        tier2="Show 45 on a place value chart with tens and ones columns.",
        watch="Choosing 4 (the tens). Response: “The ones digit is the last one, on the right.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Count in 5s and 10s on lined-up number lines. The 10s numbers are all on the 5s line too.",
                       ell="Pre-teach 3 words only: multiple, ones digit, both. Say each word, students repeat, point to the lines.",
                       student="“A multiple of ___ has a ___ in the ones column.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: draw the jumps on the number line before stating the rule. Keep both lines visible.")
for p, g in zip(L["ido"], [
    _gd(point="Counting in 5s gives multiples of 5: 6 × 5 = 30.", say="“Count the coins in 5s with me.”", student="“6 lots of 5 is 30. 6 × 5 = 30.”",
        ell="Pre-teach “coin” and “cents”. Students echo “5, 10, 15…” as you touch each coin.",
        tier2="Use real or paper 5¢ coins; touch each one.",
        watch="Counting each coin as 1 (6 cents). Response: “Each coin is worth 5. Count in 5s.”"),
    _gd(point="Fill a 5s track and a 10s track; the 10s are on both.", say="“Which numbers come when we count in both 5s and 10s?”",
        student="“30, 40, 50, 60 are on both. They end in 0.”",
        ell="Point and say “both”. Frame: “___ is on both tracks.”",
        tier2="Put the two tracks one above the other and draw lines between the numbers that match.",
        watch="Losing the step after 40 on the 5s track. Response: “40 and 5 more. Use your hand: 5 fingers.”"),
    _gd(point="Use the ones digit: 5 or 0 is a multiple of 5; 0 is a multiple of 10.", say="“What is the ones digit? 5, 0, or something else?”",
        student="“70 is a multiple of 10 because it has a 0 in the ones column.”",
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
        ell="Students name each coin: “10 cents”, “5 cents”. Frame: “40 and 20 is ___.”",
        tier2="Sort the coins into 10¢ and 5¢ first.",
        watch="Counting all the coins in 10s (80¢). Response: “Look at the small coins. How much is each?”"),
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
        ell="Read each sentence aloud together. Point to “ones column” on a place value chart.",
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
        steps="1. Count the 10¢ coins in 10s. 2. Count on the 5¢ coins in 5s. 3. Write the total.",
        tell="“Start with the big coins. Then count on in 5s.”",
        ell="Students name each coin before counting. Frame: “30 and 10 is ___.”",
        tier2="Give paper coins to sort into 10¢ and 5¢ first.",
        watch="Counting the 5¢ coins as 10¢ (50¢). Response: “How much is the small coin?”"),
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
        tier2="Give 10¢ and 5¢ coins to make 65¢ two ways.",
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
