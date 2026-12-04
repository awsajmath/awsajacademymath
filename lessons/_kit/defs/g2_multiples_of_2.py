"""G2 · Multiples of 2 (intervention strand).
Sources: WRM Y3 Autumn Block 3 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a number line with jumps of 2,
big number tracks, pairs of counters, a 1 to 30 square and number cards."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g2_mult import (F, groups, jumps, track4, hsq, cards, sort_rows, label, roomy, pw, vis, frame, BLUE, RED, GRN, YEL)


def ones_card(n):
    """a number card with the ones digit in red and the column names underneath."""
    d = str(n); cw = 50
    W = cw * len(d) + 20
    body = f'<rect x="3" y="3" width="{W}" height="76" rx="8" fill="#dbeafb" stroke="#222" stroke-width="2.2"/>'
    names = ["H", "T", "O"][-len(d):]
    for i, ch in enumerate(d):
        x = 13 + i * cw + cw / 2
        last = i == len(d) - 1
        body += (f'<text x="{x}" y="58" {F} font-size="46" text-anchor="middle" fill="{RED if last else "#222"}"'
                 f'{" font-weight=\"700\"" if last else ""}>{ch}</text>'
                 f'<text x="{x}" y="104" {F} font-size="18" text-anchor="middle" fill="{RED if last else "#666"}">{names[i]}</text>')
    return svg._svg(W + 6, 112, body)


def yn(t):
    return f'<p class="frame">{t} <span class="pick">Yes</span> <span class="pick">No</span></p>'


L = dict(
    id="G2_Multiples_of_2", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "counters", "multchart"],
    grade="Grade 2",
    title="Multiples of 2",
    ican="I can find multiples of 2 and tell if a number is even.",
    ccss="2.OA.C.3, 2.OA.C.4",
    wrm="WRM Year 3 · Autumn Block 3 · Step 3",
    warm_domains=["Number", "Add", "Time", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">6 tens and 8 ones = {SBOX}</p>', a="68", slide="6 tens and 8 ones = ___"),
             high=dict(q=f'<p class="big">700 + 5 = {SBOX}</p>', a="705", slide="700 + 5 = ___")),
        dict(low=dict(q=f'<p class="big">52 + 34 = {SBOX}</p>', a="86", slide="52 + 34 = ___"),
             high=dict(q=f'<p class="big">68 + 27 = {SBOX}</p>', a="95", slide="68 + 27 = ___")),
        dict(low=dict(q=f'Half past 9 is 9:{SBOX}', a="30", slide="Half past 9 is 9:___"),
             high=dict(q=f'Quarter to 5 is 4:{SBOX}', a="45", slide="Quarter to 5 is 4:___")),
        dict(low=dict(q=f'A ruler is 30 {SBOX} long. cm or m?', a="cm", slide="A ruler is 30 ___ long. cm or m?"),
             high=dict(q=f'Circle the best guess. A bed is about…{choices(["2 cm", "2 m", "20 m"])}', a="2 m", slide="A bed is about 2 cm, 2 m or 20 m long?")),
    ],
    prereq=[
        dict(q=f'<p class="big">2 + 2 + 2 = {SBOX}</p>', a="6", slide="2 + 2 + 2 = ___"),
        dict(q=f'Count in 2s.<p class="big">24, 26, 28, {SBOX}</p>', a="30", slide="Count in 2s: 24, 26, 28, ___"),
        dict(q=f'How many groups of 2?<div class="vis">{groups(4, 2, r=8)}</div><p class="big">{SBOX} groups</p>', a="4", slide="How many groups of 2?"),
    ],
    intro=dict(
        vocab=[("multiple of 2", "a number we land on counting in 2s"), ("even", "splits into 2 equal groups"), ("ones digit", "the last digit")],
        svg=jumps(2, 10, unit=50),
        rule="Count in 2s: 0, 2, 4, 6, 8, 10 … Multiples of 2 are even. Their ones digit is 0, 2, 4, 6 or 8.",
        stem="The ones digit is ___, so ___ is / is not a multiple of 2.",
    ),
    ido=[
        dict(prompt="Count in 2s. Fill in the number line.", wide=True, svg=jumps(2, 10, blanks={6, 7, 8, 9, 10}, unit=62),
             work="", a="12, 14, 16, 18, 20",
             notes="DO: Jump with your finger and say each number: 0, 2, 4 … 10. Then keep going and write 12, 14, 16, 18, 20. SAY: 'Every number we land on is a multiple of 2.' ASK: 'What is the ones digit each time?' (0, 2, 4, 6, 8)."),
        dict(prompt="16 counters. How many groups of 2?", svg=groups(8, 2, r=11, per_row=4, color=RED),
             work=frame(f'{BOX} groups of 2') + frame(f'{BOX} × 2 = 16'), a="8 groups of 2. 8 × 2 = 16. 16 is a multiple of 2",
             notes="SAY: '16 splits into groups of 2 with none left over. 8 × 2 = 16. So 16 is a multiple of 2. It is even.' ASK: 'Could we split 15 into 2s with none left?' (No, 1 left.)"),
        dict(prompt="Is 194 a multiple of 2? Look at the ones digit.", svg=ones_card(194),
             work=frame(f'The ones digit is {BOX}.') + yes_no(), a="The ones digit is 4. Yes, 194 is a multiple of 2",
             notes="THINK ALOUD: Cover the hundreds and tens. '194: the ones digit is 4. 4 is even, so 194 is a multiple of 2.' Then write 37: 'The ones digit is 7. 7 is odd. Not a multiple of 2.'"),
    ],
    wedo=[
        dict(prompt="Count on, then back, in 2s. Fill in the tracks.", wide=True,
             svg=roomy(svg.stack(track4(["68", "70", "72", "", "", "", "", "82"]), track4(["108", "106", "", "", "", "98"]), gap=14)),
             work="", a="74, 76, 78, 80 · 104, 102, 100",
             notes="ASK: 'Going up or down?' Count on together for track 1, back for track 2. Partners say each number aloud as they write."),
        dict(prompt="What is the next multiple of 2? What is the one before?", svg=cards([198], w=110, h=70),
             work=frame(f'Next: {BOX}{"&nbsp;" * 6}Before: {BOX}'), a="200 · 196",
             notes="ASK: 'Count on 2 from 198.' (199, 200: 200.) 'Count back 2.' (197, 196: 196.) Cold call for the stem: 'The next multiple of 2 is 200.'"),
        dict(prompt="Shade the multiples of 2.", wide=True, svg=roomy(hsq(30, write=True)),
             work=frame(f'They end in {BOX}, {BOX}, {BOX}, {BOX} or {BOX}.'), a="2, 4, 6 … 30. They end in 0, 2, 4, 6 or 8",
             notes="Count in 2s while students shade. ASK: 'What do you notice?' (every other column: the 2, 4, 6, 8 and 10 columns). SAY: 'Multiples of 2 end in 0, 2, 4, 6 or 8.'"),
        dict(prompt="Sort the numbers: 52, 9, 772, 200, 39, 261", svg=sort_rows(["even", "odd"], w=330, lw=90, h=62),
             work="", a="Even: 52, 772, 200 · Odd: 9, 39, 261",
             notes="Partner A reads the ones digit, partner B says even or odd. ASK: 'How do you know 772 is even?' (ones digit 2)."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 2s. Fill in the missing numbers.", svg=track4(["2", "4", "6", "", "", "12", "", ""], per_row=4),
             work="", a="8, 10, 14, 16"),
        dict(stars=1, prompt="Count back in 2s. Fill in the missing numbers.", svg=track4(["18", "16", "", "12", "", "", "6", ""], per_row=4),
             work="", a="14, 10, 8, 4"),
        dict(stars=1, prompt="How many groups of 2?", svg=groups(6, 2, r=11, per_row=3, color=GRN),
             work=frame(f'{BOX} × 2 = {BOX}'), a="6 × 2 = 12"),
        dict(stars=2, prompt="Circle the multiples of 2.", svg=cards([38, 23, 102, 249, 636, 47], per_row=3), work="", a="38, 102, 636"),
        dict(stars=2, prompt="Write three multiples of 2 between 80 and 100.", work=frame(f'{BOX}{"&nbsp;" * 4}{BOX}{"&nbsp;" * 4}{BOX}'),
             a="Any three even numbers from 82 to 98, e.g. 82, 84, 86"),
        dict(stars=2, prompt="Whitney knows 2 × 5 = 10 and 2 × 10 = 20. Use these facts.",
             work=frame(f'2 × 6 = 10 + {BOX} = {BOX}') + frame(f'2 × 15 = 20 + {BOX} = {BOX}'), a="2 × 6 = 10 + 2 = 12 · 2 × 15 = 20 + 10 = 30"),
        dict(stars=3, prompt="Ron says: when you add two odd numbers, the answer is a multiple of 2. Try it.",
             work=frame(f'3 + 5 = {BOX}') + frame(f'7 + 9 = {BOX}') + yn("Is Ron correct?"), a="8 · 16 · Yes, both answers are even"),
        dict(stars=3, prompt="Three multiples of 2 between 0 and 20 add to 38. Find one way.",
             work=frame(f'{BOX} + {BOX} + {BOX} = 38'), a="e.g. 18 + 14 + 6, 18 + 12 + 8, 16 + 12 + 10"),
    ],
    exit=[
        dict(wide=True, prompt="Write the next multiple of 2 after 30, and the one before 30.",
             work=vis(track4(["", "30", ""], w=80, h=60)) + frame(f'Next: {BOX}') + frame(f'Before: {BOX}'), a="32 · 28"),
        dict(wide=True, prompt="Is 354 a multiple of 2? How do you know?",
             work=vis(cards([354], w=120, h=70)) + frame(f'The ones digit is {BOX}.') + yes_no(), a="Yes. The ones digit is 4, so it is even"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 3 · Multiples of 2"
L["guide_url"] = "https://drive.google.com/file/d/1k7SwoTgasIFc0qg-QqSJ4b5namC1ehk3/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiples of 2 are the numbers we land on counting in 2s; they are even, and the ones digit tells you: “I count in 2s… The ones digit is ___, so it is / is not a multiple of 2.”</p>
<div class="dnm"><b>Do not miss:</b> multiples of 2 = counting in 2s = even numbers. Look at the ones digit: 0, 2, 4, 6 or 8.</div>
<h4>Key model</h4><p>A number line in 2s, then the 1 to 30 square (every other column), then the ones digit.</p>
<h4>Avoid</h4><p>Reciting the 2 times-table without linking multiple, even and the ones digit.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, time, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Repeated addition of 2.</li><li>Count on in 2s from 24.</li><li>Groups of 2.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count in 2s, use the TA pre-teach first (counting stick in 2s; link to the 2 times-table).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple of 2</b> = a number we land on counting in 2s</li><li><b>even</b> = splits into 2 equal groups</li><li><b>ones digit</b> = the last digit</li></ul>
<h4>Teacher words</h4><ul><li>“What is the next multiple of 2? The one before?”</li><li>“Which digit tells you if it is a multiple of 2?”</li><li>“Can it split into groups of 2 with none left over?”</li></ul>
<h4>Routine</h4><p>Jump in 2s, read the ones digit, say even or odd, justify. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on and back in 2s on the number line.</li><li>Fill missing multiples (+2, -2).</li><li>Link: multiples of 2 split into groups of 2 (even).</li><li>The shortcut: look at the ones digit.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts in 1s:</b> “Jump 2 each time. Say the number you land on.”</li><li><b>Checks the wrong digit</b> (194 “odd” because of the 9): cover the tens and hundreds.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A reads the ones digit, partner B says even or odd and why; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounts going back in 2s:</b> point to each box and say the number.</li><li><b>Only checks small numbers:</b> “The ones digit works for any size.”</li></ul>
<h4>If stuck</h4><p>Start with small multiples (2, 4, 6) and forced choice: “Even or odd?” before bigger numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the number line in 2s visible.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 2s, find multiples, link to even, the ones-digit rule. Leave Whitney's facts and the ★★★ problems until the core is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>After 30: 32. Before 30: 28. Shows: finds multiples with +2 and -2.</li><li>354 is a multiple of 2: the ones digit is 4. Shows: uses the even ones-digit rule.</li></ul>
<h4>Show call</h4><p>“Is 68 an even number? How do you know?” (Yes, the ones digit is 8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I count in 2s.” “The ones digit is ___, so ___ is / is not a multiple of 2.” “The next multiple of 2 is ___.”</p><h4>Support</h4><p>Number line in 2s, hundred square and counters on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, a clock and a meter stick on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Repeated addition of 2.", say="“2 + 2 + 2? Count in 2s.”",
        ell="Read the sum aloud together: “2 plus 2 plus 2.” Frame: “Three 2s is ___.”",
        tier2="Use pairs of counters and touch each pair.",
        watch="2 + 2 + 2 = 4 (adding two 2s). Response: “How many 2s can you see? Touch each one.”"),
    _gd(point="Count on in 2s from 24.", say="“24, 26, 28… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 28 comes ___.”",
        tier2="Count along a number line in 2s.",
        watch="29 (adding 1). Response: “Each step is 2. 28 and 2 more is…?”",
        stuck="Gate: if counting in 2s is not secure, use the TA pre-teach (counting stick in 2s) first."),
    _gd(point="Count groups of 2.", say="“How many groups of 2?”",
        ell="Point to each plate: “one group of 2…” Frame: “There are ___ groups.”",
        tier2="Students touch each plate and tally one mark per plate.",
        watch="Answering 8 (the total). Response: “That is the counters. How many plates?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Multiples of 2 are the numbers we land on counting in 2s. They are even.",
                       ell="Pre-teach 3 words only: multiple of 2, even, ones digit. Say each word, students repeat, point to the number line.",
                       student="“The ones digit is ___, so ___ is / is not a multiple of 2.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: jump in 2s on the number line and split counters into 2s before stating the rule.")
for p, g in zip(L["ido"], [
    _gd(point="Count on in 2s on a number line.", say="“What is the next multiple of 2?”", student="“I count in 2s: 12, 14, 16, 18, 20.”",
        ell="Say “jump” with a hop of the hand. Students echo each number.",
        tier2="Hop a finger along the line.",
        watch="Counting in 1s (writing 11 after 10). Response: “Each jump is 2. 10 and 2 more is 12.”"),
    _gd(point="Multiples of 2 split into groups of 2 with none left: they are even.", say="“Can it split into 2s with none left over?”",
        student="“16 is 8 groups of 2. 16 is a multiple of 2.”",
        ell="Gesture: two fingers for each group of 2. Pre-teach “left over”.",
        tier2="Give 16 real counters to pair up on the table.",
        watch="Answering 16 for the number of groups. Response: “16 is the counters. How many pairs?”"),
    _gd(point="Use the ones digit only.", say="“Which digit tells you if it is a multiple of 2?”", student="“The ones digit is 4, so 194 is a multiple of 2.”",
        ell="Point to the ones place and say “ones digit” together. Frame: “The ones digit is ___.”",
        tier2="Cover the hundreds and tens so only the ones digit shows.",
        watch="Judging by the 9 in 194. Response: “Cover it up. Only the ones digit matters.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count on and back in 2s.", say="“Going up or down?”",
        ell="Gesture up (hand rises) for count on and down for count back. Students say “on” or “back”.",
        tier2="Say each number aloud with a partner; give a number line from 60 to 110.",
        watch="Miscounting back in 2s (105). Response: “Back means take 2. 106 take 2 is…?”"),
    _gd(point="Next and previous multiple of 2.", say="“What is the next multiple of 2? The one before?”", student="“The next multiple of 2 is 200. The one before is 196.”",
        ell="Pre-teach “next” (point forward) and “before” (point back).",
        tier2="Show 194 to 202 on a short number line and hop 2 each way.",
        watch="Writing 199 (adding 1). Response: “Is 199 a multiple of 2? Look at the ones digit.”"),
    _gd(point="Shade the multiples of 2: every other column.", say="“What do you notice?”", student="“Multiples of 2 end in 0, 2, 4, 6 or 8.”",
        ell="Pre-teach “shade” and “column”. Frame: “They end in ___.”",
        tier2="Count aloud in 2s while shading. Tap 1, shade 2.",
        watch="Shading the odd numbers. Response: “Start at 2. Is 1 a multiple of 2?”"),
    _gd(point="Sort by the ones digit: even or odd.", say="“How do you know 772 is even?”", student="“The ones digit is 2, so it is even.”",
        ell="Point to “even” and “odd” labels. Students say “even” or “odd” for each card.",
        tier2="Cover all but the ones digit on each number.",
        watch="Sorting 261 as even because of the 2. Response: “Look at the ones digit only: 1.”",
        stuck="Forced choice: “Even or odd?” for each ones digit first."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count on in 2s.",
        steps="1. Read the numbers given. 2. Add 2 each time. 3. Check with the 12.",
        tell="“Every step is 2. Use the 12 to check.”",
        ell="Count aloud: “2, 4, 6, ___.” Point to each box.",
        tier2="Number line in 2s or pairs of counters.",
        watch="Missing 8 after 6. Response: “6 and 2 more is…?”"),
    _gd(point="Count back in 2s.",
        steps="1. Read the numbers given. 2. Take away 2 each time. 3. Check with the 12 and the 6.",
        tell="“The numbers get smaller. Take 2 each time.”",
        ell="Gesture down for “back”. Frame: “___ take away 2 is ___.”",
        tier2="Number line in 2s; hop backwards with a finger.",
        watch="Writing 15 after 16. Response: “Back in 2s, not 1s. 16 take 2 is…?”"),
    _gd(point="Groups of 2 to a × fact.",
        steps="1. Count the groups. 2. Each group has 2. 3. Count in 2s to the total. 4. Write “groups × 2”.",
        tell="“The first box is how many groups. The last box is all the counters.”",
        ell="Frame: “6 groups of 2 is ___.” Say it, then write it.",
        tier2="Pairs of real counters.",
        watch="Writing 6 as the total. Response: “6 is the groups. Count all the counters in 2s.”"),
    _gd(point="★★ The ones digit for big numbers.",
        steps="1. Find the ones digit. 2. Is it 0, 2, 4, 6 or 8? 3. If yes, circle it.",
        tell="“Look at the last digit only. Ignore the rest.”",
        ell="Point to the ones digit on each card. Frame: “The ones digit is ___, so it is / is not.”",
        tier2="Cover the hundreds and tens with a finger. Give a 0, 2, 4, 6, 8 card to check against.",
        watch="Circling 23 or 249 because of an even tens digit. Response: “Which digit is the ones digit?”",
        reveals="Whether the student reads the ones digit only."),
    _gd(point="★★ Find even numbers in a range.",
        steps="1. Start after 80. 2. Count in 2s: 82, 84… 3. Stop before 100. 4. Write three.",
        tell="“Between means do not use 80 or 100.”",
        ell="Pre-teach “between” with two hands and a gap. Frame: “___ is between 80 and 100.”",
        tier2="Give a number line from 80 to 100 to circle on.",
        watch="Writing 80 or 100 (not between), or an odd number. Response: “Is it after 80 and before 100? Check the ones digit.”",
        reveals="Uses the ones-digit rule to generate numbers."),
    _gd(point="★★ Use known 2s facts: 2 × 6 = 2 × 5 + 2.", say="“2 × 5 = 10. One more 2?”",
        steps="1. Start with the fact you know. 2. How many more 2s? 3. Add them on.",
        tell="“Use the fact you know. 6 is one more than 5, so add one more 2.”",
        ell="Frame: “2 × 5 is 10. One more 2 is ___.”",
        tier2="Build 5 pairs, then add 1 pair. For 15, build 10 pairs and 5 pairs.",
        watch="Adding 1 or 5 instead of 2 or 10. Response: “One more group of 2. How much is that?”",
        reveals="Deriving facts. Skip if overloaded."),
    _gd(point="★★★ Test a general statement with examples.", student="“Ron is right. 3 + 5 = 8 and 7 + 9 = 16. Both are even.”",
        steps="1. Add each pair. 2. Check the ones digit of the answer. 3. Even? Then Ron is correct.",
        tell="“Try it, then check if each answer is even.”",
        ell="Pre-teach “odd” and “correct”. Frame: “Ron is correct because ___.”",
        tier2="Build 3 and 5 as pairs of cubes; the two odd ones pair up.",
        watch="Thinking odd + odd is odd. Response: “Look at 8. Is the ones digit even?”",
        reveals="Reasoning about odd and even. Skip if overloaded."),
    _gd(point="★★★ Three even numbers to 38.",
        steps="1. Pick a big even number, like 18. 2. Find what is left: 38 - 18 = 20. 3. Split 20 into two even numbers.",
        tell="“All three numbers must be even and under 20. Check the total is 38.”",
        ell="Frame: “___ + ___ + ___ = 38.”",
        tier2="Give even number cards from 2 to 18 to try. Start with 18.",
        watch="Using an odd number or a number over 20. Response: “Check: is it even? Is it less than 20?”",
        reveals="Working systematically with multiples of 2. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Next and previous multiple of 2.",
        ell="Point to “next” and “before” in the frames.",
        tier2="Allow a number line in 2s.",
        watch="Writing 31 and 29. Response: “Count in 2s, not 1s.”",
        reveals="Finds multiples with +2 and -2. Students who write 31 and 29 are counting in 1s."),
    _gd(point="Is 354 a multiple of 2?",
        ell="Students say the stem: “The ones digit is ___, so ___.”",
        tier2="Allow them to cover the 3 and 5.",
        watch="Judging by the 3 or 5. Response: “Only the ones digit tells you.”",
        reveals="Uses the even ones-digit rule to justify."),
]): p["guide"] = g
# sheet order: the two full rows (tracks, 1 to 30 square) first, then next/before beside the sort
L["wedo"] = [L["wedo"][i] for i in (0, 2, 1, 3)]


# ---------- 24 Nov design upgrade (year batch yb29): spaced warm-up, student lines, tools, test formats, the WHY in the notes ----------
from defs._yb02 import upall, W, calc, picks as _picks
from lessons import coins_svg

L["student_intro"] = "In this lesson we will find multiples of 2. We count in 2s and look at the ones digit."
L["warm4"] = [
    W(calc("8 + 7"), "15", "8 + 7 = ___", "Add", "fluency", calc=True),
    W(f'Circle the multiples of 10.{_picks(30, 45, 70)}', "30 and 70", "Circle the multiples of 10: 30, 45, 70.", "Multiply", "last week"),
    W(f'<p class="big">60 + {BOX} = 100</p>', "40", "60 + ___ = 100", "Add and subtract", "last month"),
    W(f'How much money?{coins_svg([25, 25, 10], grade="Grade 2")}<p class="frame">{BOX} dirhams</p>', "60 dirhams",
      "25 dh + 25 dh + 10 dh = ___ dirhams", "Money", "last term"),
]
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Have base ten and dirham coins on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: multiple of 2, even, ones digit.", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[i, i + 2, "+2"] for i in range(0, 20, 2)]}]) + L["learn_guide"]

# CCSS test formats (true / false equations, Explain why): the ★★★ sum problem becomes a true / false item with a reason.
L["youdo"][7] = dict(stars=3, prompt="True or false? Circle. Explain why.",
                     work=(f'<p class="frame">2 × 8 = 16 <span class="pick">True</span> <span class="pick">False</span></p>'
                           f'<p class="frame">2 × 9 = 19 <span class="pick">True</span> <span class="pick">False</span></p>'
                           f'<p class="frame">19 is {BOX}, so it is not a multiple of 2.</p>'),
                     a="True · False (2 × 9 = 18) · 19 is odd, so it is not a multiple of 2",
                     guide=_gd(point="★★★ A multiple of 2 is always even: 19 ends in 9, so it cannot be 2 × 9. 9 groups of 2 is 18.",
                               steps="1. Count in 2s: 8 jumps of 2 is 16. 2. 9 jumps of 2 is 18, not 19. 3. Look at the ones digit of 19: 9 is odd. 4. Write “odd”.",
                               tell="“A multiple of 2 is even. Check the ones digit of each answer.”",
                               ell="Pre-teach “true” and “false” with thumbs up and down. Frame: “19 is odd, so it is not a multiple of 2.”",
                               tier2="Build 9 pairs of counters and count them: 18. Compare with 19.",
                               watch="Circling True for 2 × 9 = 19. Response: “Is 19 even? Can 2s ever land on 19?”",
                               reveals="Uses even / odd to check a fact. Skip if overloaded."))

NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all"}, **k)
J2 = lambda a, b: [[i, i + 2, "+2"] for i in range(a, b, 2)]
upall(L, {
    "prereq": [
        dict(intro="In this problem we add three 2s.", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}], steps=["Count in 2s: 2, 4, 6.", "Write 6."]),
        dict(intro="In this problem we count on in 2s from 24.", tools=[{"k": "numbertrack", "from": 24, "to": 30, "hide": [30]}], steps=["Say 24, 26, 28.", "Add 2 more: 30."]),
        dict(intro="In this problem we count the groups of 2.", tools=[{"k": "equalgroups", "groups": 4, "each": 2, "total": 8}], steps=["Touch each plate.", "Count the plates: 4."]),
    ],
    "ido": [
        dict(intro="In this problem we count in 2s on a number line.", tools=[NL(0, 20, jumps=J2(0, 20))],
             steps=["Start at 0.", "Jump 2 each time.", "Say the number you land on.", "Write 12, 14, 16, 18, 20."],
             say="“Every number we land on is a multiple of 2. The ones digits go 0, 2, 4, 6, 8 again and again, because each jump adds 2 ones.”"),
        dict(intro="In this problem we put 16 counters in groups of 2.", tools=[{"k": "equalgroups", "groups": 8, "each": 2, "total": 16}, {"k": "counters", "n": 16}],
             steps=["Make pairs.", "Count the pairs: 8.", "None are left over.", "8 × 2 = 16."],
             point="16 splits into groups of 2 with none left over, so 16 is even and a multiple of 2."),
        dict(intro="In this problem we check 194.", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 194}],
             steps=["Cover the hundreds and tens.", "The ones digit is 4.", "4 is even.", "194 is a multiple of 2."],
             point="Hundreds and tens always split into 2s with none left (10 is 5 twos), so only the ones digit can leave 1 over."),
    ],
    "wedo": [
        dict(intro="In this problem we count on and back in 2s.", tools=[{"k": "numbertrack", "from": 68, "to": 82, "hide": [74, 76, 78, 80]}, {"k": "numbertrack", "from": 108, "to": 98, "hide": [104, 102, 100]}],
             steps=["Track 1: add 2 each time.", "Track 2: take 2 each time.", "Check with the last number."]),
        dict(intro="In this problem we shade the multiples of 2.", tools=[{"k": "hundred", "end": 100, "window": [1, 30], "multiples": 2}],
             steps=["Count in 2s and shade.", "Look at the columns.", "Write the ones digits: 0, 2, 4, 6, 8."],
             point="The shaded numbers make columns because every 10 has five 2s, so the pattern repeats each row."),
        dict(intro="In this problem we find the multiples of 2 next to 198.", tools=[NL(194, 202, jumps=[[198, 200, "+2"], [198, 196, "−2"]])],
             steps=["Count on 2: 200.", "Count back 2: 196."]),
        dict(intro="In this problem we sort even and odd numbers.", tools=[{"k": "counters", "n": 9}],
             steps=["Read the ones digit.", "0, 2, 4, 6 or 8: even.", "1, 3, 5, 7 or 9: odd.", "Write it in the row."],
             point="Odd numbers always have 1 left over when we make pairs; the ones digit shows it."),
    ],
    "youdo": [
        dict(intro="In this problem we count on in 2s.", tools=[{"k": "numbertrack", "from": 2, "to": 16, "hide": [8, 10, 14, 16]}]),
        dict(intro="In this problem we count back in 2s.", tools=[{"k": "numbertrack", "from": 18, "to": 4, "hide": [14, 10, 8, 4]}]),
        dict(intro="In this problem we count groups of 2.", tools=[{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}]),
        dict(intro="In this problem we circle all the multiples of 2.", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 636}]),
        dict(intro="In this problem we find multiples of 2 between 80 and 100.", tools=[NL(80, 100, step=2)]),
        dict(intro="In this problem we use 2s facts we know.", tools=[{"k": "multchart"}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}]),
        dict(intro="In this problem we add two odd numbers.", tools=[{"k": "counters", "n": 8}]),
        dict(intro="In this problem we decide true or false.", tools=[NL(0, 20, jumps=J2(0, 18))]),
    ],
    "exit": [
        dict(intro="In this problem we find the multiples of 2 next to 30.", steps=["Count on 2: 32.", "Count back 2: 28."]),
        dict(intro="In this problem we explain if 354 is a multiple of 2.", steps=["Look at the ones digit: 4.", "4 is even.", "Yes: 354 is a multiple of 2."]),
    ],
})

# yb29 layout fixes: check A as a calculation cell; bigger next / before pictures; wide rows for the 2-line frames.
L["prereq"][0].update(q=calc("2 + 2 + 2"), calc=True)
L["exit"][0]["work"] = vis(track4(["", "30", ""], w=80, h=70)) + frame(f'Next: {BOX}') + frame(f'Before: {BOX}')
for p in L["wedo"]:
    if p["prompt"].startswith("What is the next multiple"):
        p["svg"] = ones_card(198)
L["youdo"][5]["wide"] = True
L["youdo"][7]["wide"] = True
L["prereq"][0].update(q=f'Add the 2s.<p class="frame">2 + 2 + 2 = {SBOX}</p>', calc=False)
L["exit"][0]["work"] = frame(f'Next: {BOX}') + frame(f'Before: {BOX}')
L["exit"][0]["a"] = "32 · 28"
_TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
L["youdo"][7]["work"] = (f'<p class="big">2 × 8 = 16</p>{_TF}<p class="big">2 × 9 = 19</p>{_TF}'
                         f'<p class="frame">19 is {BOX}, so it is not a multiple of 2.</p>')


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, TF, HUND, MONEY, PV, CNT, TRACK, MCH, PW


def _ones(n):
    o = n % 10
    ev = o % 2 == 0
    return S([f"Build {n} with base 10.", f"Look only at the ones: {o} cubes.", f"Put the {o} cubes in pairs: " + ("no cube left over." if ev else "1 left over.")],
             [f"Draw {o} dots in pairs.", "Hundreds and tens always make pairs. Only the ones decide."],
             f"“The ones digit is {o}. " + ("It is even, so it is a multiple of 2.”" if ev else "It is odd, so it is not a multiple of 2.”"),
             [PV(n), CNT(o, 2) if o else PV(n)])


def _jumps(a, b):
    return [[x, x + 2, "+2"] for x in range(a, b, 2)]


sup(L, {
    "prereq": [
        S(["Make 3 pairs of counters.", "Count in 2s: 2, 4, 6."], ["Draw 3 jumps of 2 on a number line."], "“3 twos is 6.”", [EQ(3, 2), NL(0, 8, jumps=_jumps(0, 6))]),
        S(["Hop a counter on a number track from 24 in 2s.", "26, 28, 30."], ["Draw jumps of 2 from 24 on a number line."], "“2 more each time.”",
          [TRACK(24, 30, hide=[30]), NL(24, 30, jumps=_jumps(24, 30))]),
        S(["Put the 8 objects in pairs.", "Count the pairs: 4."], ["Draw 8 dots. Loop them in 2s. Count the loops."], "“4 groups of 2 is 8.”", [EQ(4, 2), CNT(8, 2)]),
    ],
    "ido": [
        S(["Hop a counter along a number line in 2s from 0.", "Say each number you land on: 2, 4 ... 20."], ["Draw jumps of 2. Write each number under a jump."],
          "“Count in 2s: skip one number each time.”", [NL(0, 20, jumps=_jumps(0, 20)), HUND(window=[1, 20], multiples=2)]),
        S(["Put 16 counters into pairs.", "Count the pairs: 8. No counter is left over."], ["Draw 16 dots in 2 rows of 8.", "8 columns of 2: 8 × 2 = 16."],
          "“8 groups of 2 is 16. 16 is a multiple of 2.”", [EQ(8, 2), ARR(8, 2)]),
        _ones(194),
    ],
    "wedo": [
        S(["Hop on a number track in 2s from 72: 74, 76, 78, 80.", "Hop back in 2s from 106: 104, 102, 100."], ["Draw jumps of 2 forwards, then backwards."],
          "“On: add 2. Back: take 2.”", [TRACK(68, 82, hide=[74, 76, 78, 80]), TRACK(108, 98, hide=[104, 102, 100])]),
        S(["Put a counter on every 2nd square of a 1 to 30 square.", "Look down the columns: the counters line up."], ["Shade 2, 4, 6 ... 30. Look at the last digit."],
          "“They end in 0, 2, 4, 6 or 8.”", [HUND(window=[1, 30], multiples=2)]),
        S(["Put a counter on 198 on a number line.", "Jump 2 on: 200. Jump 2 back: 196."], ["Draw 196, 198, 200 with jumps of 2."],
          "“The next one is 2 more. The one before is 2 less.”", [NL(194, 202, jumps=[[198, 200, "+2"], [198, 196, "−2"]])]),
        S(["Write each number on a card.", "Look at the ones digit. Make pairs of cubes for it.", "No cube left: even. 1 left: odd."], ["Draw 2 boxes: even and odd. Put each card in a box."],
          "“The ones digit tells us.”", [PV(772), CNT(9, 2)]),
    ],
    "youdo": [
        S(["Hop on a number track in 2s from 2.", "Say the missing numbers: 8, 10, 14, 16."], ["Draw jumps of 2 from 2 to 16."], "“2 more each time.”",
          [TRACK(2, 16, hide=[8, 10, 14, 16]), NL(0, 16, jumps=_jumps(2, 16))]),
        S(["Hop back on a number track in 2s from 18.", "Say the missing numbers: 14, 10, 8, 4."], ["Draw jumps of 2 back from 18 to 4."], "“2 less each time.”",
          [TRACK(18, 4, hide=[14, 10, 8, 4]), NL(0, 18, jumps=[[x, x - 2, "−2"] for x in range(18, 4, -2)])]),
        S(["Put 12 counters into pairs.", "Count the pairs: 6."], ["Draw 12 dots. Loop them in 2s. 6 loops."], "“6 groups of 2 is 12.”", [EQ(6, 2), ARR(6, 2)]),
        S(["Write each number on a card. Look at its ones digit.", "Build the ones with cubes. Pairs, none left: a multiple of 2."], ["Circle the ones digit of each number: 8, 3, 2, 9, 6, 7."],
          "“Even ones digit: a multiple of 2.”", [PV(636), CNT(8, 2)]),
        S(["Hop on a number line from 80 in 2s: 82, 84, 86.", "Stop before 100."], ["Draw 80 to 100. Mark the 2s."], "“Every 2nd number is a multiple of 2.”",
          [NL(80, 100, 2, labels="all"), HUND(window=[81, 100], multiples=2)]),
        S(["Make 5 pairs: 10. Add 1 more pair: 12.", "Make 10 pairs: 20. Add 5 more pairs: 30."], ["Draw 6 groups of 2: 5 groups and 1 more.", "Draw 15 groups: 10 groups and 5 more."],
          "“Use a fact you know. Add the extra groups.”", [EQ(6, 2), MCH(2, 6)]),
        S(["Make 3 and 5 with cubes in pairs. Each has 1 left over.", "Put them together: the 2 left over make a pair. 8 is even."], ["Draw 3 dots and 5 dots in pairs.", "Join the 2 single dots."],
          "“2 odd numbers: the 2 spares make a pair.”", [CNT(8, 2), CNT(16, 2)]),
        S(["Make 8 pairs of cubes: 16.", "Make 9 pairs: 18, not 19."], ["Count in 2s on a number line to 18.", "19 is not on a jump."],
          "“19 is odd. It is not in the 2s.”", [NL(0, 20, jumps=_jumps(0, 18)), MCH(2, 9)]),
    ],
    "exit": [
        S(["Put a counter on 30 on a number line.", "Jump 2 on: 32. Jump 2 back: 28."], ["Draw 28, 30, 32 with jumps of 2."], "“2 more and 2 less.”",
          [NL(26, 34, jumps=[[30, 32, "+2"], [30, 28, "−2"]])]),
        _ones(354),
    ],
})

warm(L, [
    W("In this box we add 8 and 7.", ["Make 10 first: 8 + 2 = 10.", "7 is 2 and 5.", "10 + 5 = 15."],
      "Make 10 first, then add the rest.", "Frame: “8 and 2 make 10. 10 and 5 is 15.”", "Use 2 ten frames.",
      "Writing 14 (counting slip). Response: “Fill the ten frame first.”", [TF(8, 7)],
      S(["Put 8 counters in a ten frame and 7 in another.", "Move 2 to fill the first: 10 and 5."], ["Draw a number line. Jump 2 to 10, then 5 to 15."],
        "“Make 10 first.”", [TF(8, 7), NL(0, 20, jumps=[[8, 10, "+2"], [10, 15, "+5"]])])),
    W("In this box we find multiples of 10.", ["Count in 10s: 10, 20, 30 ... 70.", "30 and 70 are in the count.", "45 is not."],
      "Multiples of 10 end in 0.", "Frame: “___ is a multiple of 10. It ends in 0.”", "Count in 10s on a 100 square.",
      "Circling 45. Response: “Count in 10s. Do we say 45?”", [HUND(multiples=10)],
      S(["Count rods of 10: 3 rods is 30, 7 rods is 70.", "45 needs 5 single cubes."], ["Shade the 10s column on a 100 square.", "30 and 70 are shaded."],
        "“Multiples of 10 end in 0.”", [HUND(multiples=10), BUN(70)])),
    W("In this box we find the bond to 100.", ["60 is 6 tens.", "10 tens make 100.", "6 tens and 4 tens: 40."],
      "Bonds to 10 help: 6 + 4 = 10, so 60 + 40 = 100.", "Frame: “60 and ___ make 100.”", "Use 10 rods. Hide 6.",
      "Writing 50 or 4. Response: “6 and 4 make 10, so 60 and 40 make 100.”", [PW(100, [60, "?"], answer=40), BUN(100)],
      S(["Lay 10 rods. Cover 6 of them.", "Count the rods you can see: 4 tens, 40."], ["Draw a bar of 100. Mark 60. The rest is 40."],
        "“6 tens and 4 tens make 10 tens.”", [PW(100, [60, "?"], answer=40), NL(0, 100, 10, jumps=[[60, 100, "+40"]])])),
    W("In this box we count the dirhams.", ["Start with 25: 25, 50.", "Count on 10: 60.", "Write 60 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 3 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[25, 25, 10])],
      S(["Lay out 25 dh, 25 dh and 10 dh.", "Count on: 25, 50, 60."], ["Draw the 3 coins. Jump on a number line: 25, 50, 60."],
        "“Big coins first. Count on.”", [MONEY(coins=[25, 25, 10]), NL(0, 60, 5, marks=[25, 50, 60])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Jumps of 2 first, then groups of 2, then the 100 square pattern.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
        [{"k": "hundred", "multiples": 10}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 100, "+40"]]}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25, 50, 60]}, {"k": "pvchart", "digits": 25}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "hundred", "shade": [2, 4, 6], "window": [1, 10]}],
        [{"k": "numberline", "from": 24, "to": 30, "step": 1, "labels": "all", "jumps": [[24, 26, "+2"], [26, 28, "+2"], [28, 30, "+2"]]}, {"k": "hundred", "shade": [24, 26, 28, 30], "window": [21, 30]}, {"k": "numbertrack", "from": 24, "to": 30, "hide": [30]}],
        [{"k": "numberline", "from": 0, "to": 8, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}, {"k": "counters", "n": 8, "rows": 2}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "equalgroups", "groups": 10, "each": 2, "total": "?", "answer": 20}, {"k": "hundred", "window": [1, 20], "multiples": 2}],
        [{"k": "numberline", "from": 0, "to": 16, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}, {"k": "equalgroups", "groups": 8, "each": 2, "total": 16}, {"k": "counters", "n": 16}],
        [{"k": "counters", "n": 4, "rows": 2}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 194}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 68, "to": 82, "step": 1, "labels": "all", "marks": [74, 76, 78, 80]}, {"k": "numbertrack", "from": 68, "to": 82, "hide": [74, 76, 78, 80]}],
        [{"k": "hundred", "end": 100, "window": [1, 30], "multiples": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "countingstick", "step": 2}],
        [{"k": "numberline", "from": 194, "to": 202, "step": 1, "labels": "all", "jumps": [[198, 200, "+2"], [198, 196, "−2"]]}, {"k": "pvchart", "digits": 198}],
        [{"k": "sorter", "items": [52, 9, 772, 200, 39, 261], "groups": ["even", "odd"], "sort": "even"}, {"k": "counters", "n": 9}, {"k": "pvchart", "digits": 772}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": "all", "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}, {"k": "hundred", "shade": [2, 4, 6, 8, 10, 12, 14, 16], "window": [1, 20]}, {"k": "numbertrack", "from": 2, "to": 16, "hide": [8, 10, 14, 16]}],
        [{"k": "numberline", "from": 0, "to": 18, "step": 1, "labels": "all", "jumps": [[18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"], [10, 8, "−2"], [8, 6, "−2"], [6, 4, "−2"]]}, {"k": "hundred", "shade": [4, 6, 8, 10, 12, 14, 16, 18], "window": [1, 20]}, {"k": "numbertrack", "from": 18, "to": 4, "hide": [14, 10, 8, 4]}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "countingstick", "step": 2, "ask": [6]}],
        [{"k": "counters", "n": 8, "rows": 2}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 636}],
        [{"k": "numberline", "from": 80, "to": 100, "step": 2, "labels": "all"}, {"k": "hundred", "window": [81, 100], "multiples": 2}, {"k": "countingstick", "step": 2, "from": 80}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "countingstick", "step": 2, "ask": [6]}],
        [{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"]]}, {"k": "equalgroups", "groups": 9, "each": 2, "total": "?", "answer": 18}, {"k": "hundred", "shade": [2, 4, 6, 8, 10, 12, 14, 16, 18], "window": [1, 20]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 26, "to": 34, "step": 1, "labels": "all", "jumps": [[30, 32, "+2"], [30, 28, "−2"]]}, {"k": "hundred", "shade": [28, 30, 32], "window": [21, 40]}, {"k": "pvchart", "digits": 30}],
        [{"k": "counters", "n": 4, "rows": 2}, {"k": "pvchart", "digits": 354}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "hundred", "multiples": 10}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25, 50, 60]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}),
        ({"k": "numberline", "from": 24, "to": 30, "step": 1, "labels": "all", "jumps": [[24, 26, "+2"], [26, 28, "+2"], [28, 30, "+2"]]}, {"k": "numbertrack", "from": 24, "to": 30, "hide": [30]}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "counters", "n": 8, "rows": 2}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 10, "each": 2, "total": "?", "answer": 20}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}),
        ({"k": "counters", "n": 16}, {"k": "array", "rows": 8, "cols": 2, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 194}, {"k": "counters", "n": 4, "rows": 2}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 68, "to": 82, "step": 1, "labels": "all", "marks": [74, 76, 78, 80]}, {"k": "numbertrack", "from": 68, "to": 82, "hide": [74, 76, 78, 80]}),
        ({"k": "hundred", "window": [1, 30], "multiples": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}),
        ({"k": "numberline", "from": 194, "to": 202, "step": 1, "labels": "all", "jumps": [[198, 200, "+2"], [198, 196, "−2"]]}, {"k": "pvchart", "digits": 198}),
        ({"k": "cube", "towers": [5, 4]}, {"k": "pvchart", "digits": 772}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": "all", "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"]]}, {"k": "numbertrack", "from": 2, "to": 16, "hide": [8, 10, 14, 16]}),
        ({"k": "numberline", "from": 0, "to": 18, "step": 1, "labels": "all", "jumps": [[18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"], [10, 8, "−2"], [8, 6, "−2"], [6, 4, "−2"]]}, {"k": "numbertrack", "from": 18, "to": 4, "hide": [14, 10, 8, 4]}),
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 636}, {"k": "counters", "n": 8, "rows": 2}),
        ({"k": "numberline", "from": 80, "to": 100, "step": 2, "labels": "all"}, {"k": "hundred", "window": [81, 100], "multiples": 2}),
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": "?", "answer": 12}, {"k": "multchart", "col": 2, "hit": [6, 2]}),
        ({"k": "cube", "towers": [4, 4]}, {"k": "counters", "n": 8, "rows": 2}),
        ({"k": "equalgroups", "groups": 9, "each": 2, "total": "?", "answer": 18}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"]]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 26, "to": 34, "step": 1, "labels": "all", "jumps": [[30, 32, "+2"], [30, 28, "−2"]]}, {"k": "pvchart", "digits": 30}),
        ({"k": "pvchart", "digits": 354}, {"k": "counters", "n": 4, "rows": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says them (or points to them): 30 and 70', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 100, 'parts': [60, '?'], 'answer': 40}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 2 + 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 8, 'step': 1, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 24, 'to': 30, 'step': 1, 'labels': 'all', 'jumps': [[24, 26, '+2'], [26, 28, '+2'], [28, 30, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 2 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 0, 'to': 8, 'step': 2, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 12, 14, 16, 18, 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 groups of 2. 8 × 2 = 16. 16 is a multiple of 2', tool={'k': 'numberline', 'from': 0, 'to': 16, 'step': 2, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2']]}),
        dict(mode='say', prompt='Tell me your answer.', frame='The ones digit is 4, so 194 is a multiple of ___.', correct_when='Says it (or points while the adult says it): The ones digit is 4. Yes, 194 is a multiple of 2', tool={'k': 'counters', 'n': 4, 'rows': 2}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 74, 76, 78, 80 · 104, 102, 100', tool={'k': 'numberline', 'from': 68, 'to': 82, 'step': 1, 'labels': 'all', 'marks': [74, 76, 78, 80]}),
        dict(mode='build', prompt='Use the 100 square to show the multiples of 2.', correct_when='Builds it: 2, 4, 6 … 30. They end in 0, 2, 4, 6 or 8', tool={'k': 'hundred', 'end': 100, 'window': [1, 30], 'multiples': 2}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': '200 and ___.', 'choices': [195, 196, 197], 'answer': 196, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 200 · 196', tool={'k': 'numberline', 'from': 194, 'to': 202, 'step': 1, 'labels': 'all', 'jumps': [[198, 200, '+2'], [198, 196, '−2']]}),
        dict(mode='say', prompt='Tell me your answer.', frame='The ones digit is ___ so it is even.', correct_when='Says it (or points while the adult says it): Even: 52, 772, 200 · Odd: 9, 39, 261', tool={'k': 'sorter', 'items': [52, 9, 772, 200, 39, 261], 'groups': ['even', 'odd'], 'sort': 'even'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 8, 10, 14, 16', tool={'k': 'numberline', 'from': 0, 'to': 16, 'step': 1, 'labels': 'all', 'jumps': [[2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 14, 10, 8, 4', tool={'k': 'numberline', 'from': 0, 'to': 18, 'step': 1, 'labels': 'all', 'jumps': [[18, 16, '−2'], [16, 14, '−2'], [14, 12, '−2'], [12, 10, '−2'], [10, 8, '−2'], [8, 6, '−2'], [6, 4, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Show how many groups of 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 6 × 2 = 12', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 2, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [37, 38, 39], 'answer': 38, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [101, 102, 103], 'answer': 102, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [635, 636, 637], 'answer': 636, 'card': 'number'}], correct_when='Says them (or points to them): 38, 102, 636', tool={'k': 'counters', 'n': 8, 'rows': 2}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): Any three even numbers from 82 to 98, e.g. 82, 84, 86', tool={'k': 'numberline', 'from': 80, 'to': 100, 'step': 2, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 15 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 2 × 6 = 10 + 2 = 12 · 2 × 15 = 20 + 10 = 30', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 2, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 + 5 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 · 16 · Yes, both answers are even', tool={'k': 'counters', 'n': 8}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True · False (2 × 9 = 18) · 19 is odd, so it is not a multiple of 2', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [31, 32, 33], 'answer': 32, 'card': 'number'}, {'prompt': '32 and ___.', 'choices': [27, 28, 29], 'answer': 28, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 32 · 28', tool={'k': 'numberline', 'from': 26, 'to': 34, 'step': 1, 'labels': 'all', 'jumps': [[30, 32, '+2'], [30, 28, '−2']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: how do you know?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. The ones digit is 4, so it is even', tool={'k': 'counters', 'n': 4, 'rows': 2}),
    ],
})
