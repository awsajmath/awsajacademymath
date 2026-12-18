"""G1 · Compare numbers.
Sources: WRM Y2 Autumn Block 1 Step 13 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: a short number line with both numbers marked by big dots,
and Tens | Ones tables side by side, so students compare the tens first, then the ones."""
import svg
import re
from lessons import BOX, SBOX, coins_svg, lines, choices, _gd as _gd0
from defs._w07_g1 import nl, eq, eqs, b10, to_tab, row_lab, ruler, pic_mix, shape_row

def _gd(**k):
    """steps written as one "1. ... 2. ..." string become a list (one step per line in the guide)."""
    st = k.get("steps")
    if isinstance(st, str) and st.startswith("1. "):
        parts, rest, n = [], st[3:], 2
        while True:
            m = re.search(rf"\s{n}\.\s+(?!\d\.\s)(?=\S)", rest)
            if not m: break
            parts.append(rest[:m.start()].strip()); rest = rest[m.end():]; n += 1
        k["steps"] = parts + [rest.strip()]
    return _gd0(**k)

SYM = "Write &lt;, &gt; or =."
W = dict(W=640, fs=22)
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def ph(a, b):
    """'a is less than / greater than / equal to b' with the phrases to circle."""
    picks = " ".join(f'<span class="pick">{w}</span>' for w in ("less than", "greater than", "equal to"))
    return f'<p class="frame">{a} is {picks} {b}.</p>'


def tabs(a, b):
    return row_lab([(to_tab(a), str(a)), (to_tab(b), str(b))], gap=70)


L = dict(
    id="G1_Compare_numbers", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "cube"],
    grade="Grade 1",
    title="Compare numbers",
    ican="I can compare two numbers using &lt;, &gt; and =.",
    ccss="1.NBT.B.3",
    wrm="WRM Year 2 · Autumn Block 1 · Step 13",
    warm_domains=["Subtract", "Length", "Data", "Shapes"],
    warm=[
        dict(low=dict(q=f'<p class="big">8 − 5 = {SBOX}</p>', a="3", slide="8 − 5 = ___"),
             high=dict(q=f'<p class="big">13 − 6 = {SBOX}</p>', a="7", slide="13 − 6 = ___")),
        dict(low=dict(q=f'How long is the ribbon?<div class="vis">{ruler(8, 6, u=30)}</div><p class="big">{SBOX} cm</p>', a="6", slide="How long is the ribbon? ___ cm"),
             high=dict(q=f'How long is the ribbon?<div class="vis">{ruler(10, 7, u=26, col="#2f6fd1", labels=(0, 5, 10))}</div><p class="big">{SBOX} cm</p>', a="7",
                       slide="How long is the ribbon? The ruler shows 0, 5 and 10. ___ cm")),
        dict(low=dict(q=f'How many bananas?<div class="vis">{pic_mix(["apple", "banana", "banana", "apple", "banana", "apple", "banana", "banana", "apple", "banana"], s=36)}</div> {SBOX}', a="6",
                      slide="How many bananas?"),
             high=dict(q=f'How many pieces of fruit in all?<div class="vis">{pic_mix(["apple", "banana", "banana", "apple", "banana", "apple", "banana", "banana", "apple", "banana"], s=36)}</div> {SBOX}', a="10",
                       slide="How many pieces of fruit in all?")),
        dict(low=dict(q=f'Which shape has <b>no</b> corners?{choices(["circle", "square"])}', a="circle", slide="Which shape has no corners: circle or square?"),
             high=dict(q=f'“I have 6 straight sides.” What shape am I?{choices(["triangle", "hexagon"])}', a="hexagon", slide="I have 6 straight sides. Triangle or hexagon?")),
    ],
    prereq=[
        dict(q=f'Write the tens and ones in 45.<div class="vis">{b10(45, s=10)}</div><p class="frame">{BOX} tens</p><p class="frame">{BOX} ones</p>', a="4 tens 5 ones", slide="45 = ___ tens ___ ones"),
        dict(q=f'Write the number the arrow points to.<div class="vis">{nl(30, 40, 10, labels="ends", arrows=[(33, "")], W=360, fs=28)}</div><p class="frame">It is {BOX}</p>', a="33",
             slide="30 to 40 in 1s. Write the number the arrow points to."),
        dict(q=f'Circle the <b>greater</b> number.<div class="vis">{row_lab([(b10(14, s=10), "14"), (b10(20, s=10), "20")], gap=50)}</div>{choices([14, 20])}', a="20",
             slide="14 and 20. Circle the greater number."),
    ],
    intro=dict(
        vocab=[("compare", "look at which is more"), ("greater than (>)", "more"), ("less than (<)", "fewer")],
        svg=tabs(63, 36),
        rule="Compare the tens first. If the tens are the same, compare the ones. The open side faces the greater number.",
        stem="___ is greater than ___. ___ > ___",
    ),
    ido=[
        dict(prompt=SYM, svg=tabs(65, 25), work=eq("65 {S} 25"), a="65 > 25",
             notes="SAY: 'Look at the tens column only. 6 tens and 2 tens.' THINK ALOUD: '6 tens is more, so 65 is greater. I do not need the ones.' Write &gt;; trace the open side towards 65."),
        dict(prompt="Wafa says: “18 is greater than 81, because 8 ones is more than 1 one.” Circle True or False.", svg=tabs(18, 81), work=TF + eq("81 {S} 18"),
             a="False. 81 has 8 tens, 18 has 1 ten. 81 > 18.",
             notes="ASK: 'What did Wafa compare?' (the ones). SAY: 'We compare the tens first. 8 tens is more than 1 ten.' Write 81 &gt; 18."),
    ],
    wedo=[
        dict(prompt="Find 41 and 38 on the number line. Compare them.", svg=nl(35, 45, 10, labels="all", dots=[41, 38], W=520, fs=30), work=ph(41, 38),
             a="41 is greater than 38. 41 > 38",
             notes="ASK: 'Which is further along?' Partners point, then say: '41 is greater than 38.' Then write it."),
        dict(prompt=SYM, work=eqs("47 {S} 91", "47 {S} 39", "47 {S} 45"), a="47 < 91 · 47 > 39 · 47 > 45",
             notes="ASK for each: 'Tens first. Same tens? Then the ones.' For 47 and 45: 'Same tens, so compare the ones: 7 and 5.' Choral after each."),
        dict(prompt=SYM, svg=tabs(54, 52), work=eq("54 {S} 52"), a="54 > 52",
             notes="ASK: 'Are the tens the same?' (yes). 'Then what do we compare?' (the ones: 4 and 2). Cold call: '54 is greater than 52.'"),
        dict(prompt=SYM, work=eqs("60 + 7 {S} 87", "5 tens 1 one {S} 2 tens 8 ones"), a="67 < 87 · 51 > 28",
             notes="SAY: 'First work out the number.' ASK: '60 + 7 is?' (67). '5 tens 1 one is?' (51). Partners write the symbol, then share."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 27 and 23 on the number line. Compare them.", svg=nl(20, 30, 10, labels="all", dots=[27, 23], W=520, fs=30), work=ph(27, 23),
             a="27 is greater than 23."),
        dict(stars=1, prompt="Circle the words that make each one true.", work=ph(31, 34) + ph(16, 6) + ph(70, 17), a="less than · greater than · greater than"),
        dict(stars=1, prompt=SYM, work=eqs("56 {S} 65", "71 {S} 70", "40 {S} 40"), a="56 < 65 · 71 > 70 · 40 = 40"),
        dict(stars=2, prompt=SYM, work=eqs("19 {S} 90", "8 tens {S} 9 ones", "30 ones {S} 3 tens"), a="19 < 90 · 80 > 9 · 30 = 30"),
        dict(stars=2, prompt="Write a number to make each one true. Some have more than one answer.", work=eqs("forty-eight &gt; {S}", "{S} &lt; 15", "6 tens = {S}"),
             a="Any number less than 48 · Any number less than 15 · 60"),
        dict(stars=2, wide=True, prompt=SYM, work=eqs("50 {S} 50 + 7", "40 + 5 {S} 45", "10 + 20 {S} 10 + 16"), a="50 < 57 · 45 = 45 · 30 > 26"),
        dict(stars=3, prompt="“I am greater than 32 and less than 35.” Write the numbers I could be.", svg=nl(30, 40, 10, labels="all", **W),
             work=eq("I could be {S} or {S}."), a="33 or 34"),
        dict(stars=3, prompt="Faisal says: “2 tens and 13 ones is less than 3 tens.” Circle True or False.", work=TF + lines(1),
             a="False. 2 tens and 13 ones is 33. 33 > 30."),
    ],
    exit=[
        dict(wide=True, prompt=SYM, work=eqs("93 {S} 39", "62 {S} 69"), a="93 > 39 · 62 < 69"),
        dict(wide=True, prompt="Circle the greater amount: 9 tens or 9 ones.", work=choices(["9 tens", "9 ones"]) + eq("{S} &gt; {S}"), a="9 tens. 90 > 9"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 13 · Compare numbers"
L["guide_url"] = "https://drive.google.com/file/d/1GmYoz3CYqqu60TwQVpCMLAnC4kgQ0J-b/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To compare two numbers, compare the tens first; if the tens are the same, compare the ones. Say it, then write it: “65 is greater than 25.” 65 &gt; 25.</p>
<div class="dnm"><b>Do not miss:</b> the open side of &lt; and &gt; faces the greater number. Read every symbol aloud as words.</div>
<h4>Key model</h4><p>A short number line (further right is greater) and Tens | Ones tables side by side.</p>
<h4>Avoid</h4><p>Comparing the ones first. Calling the symbols “the alligator” without the words.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shape, add, number line, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>45 is 4 tens and 5 ones.</li><li>Read a 30 to 40 line in 1s: 33.</li><li>14 &lt; 20 with base 10.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot split a number into tens and ones, build it with rods and cubes before comparing.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>compare</b> = look at which is more</li><li><b>greater than (&gt;)</b> = more</li><li><b>less than (&lt;)</b> = fewer</li></ul>
<h4>Teacher words</h4><ul><li>“Which number has more tens?”</li><li>“The tens are the same. What do we look at now?”</li><li>“Read it aloud: 65 is greater than 25.”</li></ul>
<h4>Routine</h4><p>Tens first, then ones. Say the sentence, then write the symbol. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap on a line: further right is greater.</li><li>65 and 25: the tens decide.</li><li>Wafa compares the ones: why it is wrong.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares the ones first:</b> “Tens first. Cover the ones.”</li><li><b>Reverses the symbol:</b> “The open side faces the greater number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the sentence, partner B writes the symbol. Swap each time.</p>
<h4>Watch for</h4><ul><li><b>Same tens, then stops:</b> “The tens are the same. Now look at the ones.”</li><li><b>Compares 60 + 7 with 87 as 60 and 87 only:</b> “Work out 60 + 7 first.”</li></ul>
<p>We Do 1 is partly worked: the tens are compared (7 tens is more than 3 tens). Students write the sign.</p>
<h4>If stuck</h4><p>Write both numbers in a Tens | Ones table.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 100 line and a Tens | Ones table on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: tens first, then ones, say the words, write the symbol. Leave the sums and the tens and ones words (★★) and the reasoning (★★★) until symbols are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>93 &gt; 39 and 62 &lt; 69. Shows: tens first, then ones when tens are the same.</li><li>9 tens is greater. Shows: compares tens and ones words.</li></ul>
<h4>Show call</h4><p>Show 74 and 77. “Which is less? How do you know?” (74, because the tens are the same and 4 ones is less than 7 ones.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than ___.” “___ is less than ___.” “___ is equal to ___.”</p><h4>Support</h4><p>A Tens | Ones table, a 0 to 100 line and rods and cubes on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, rods and a number line.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: compare, greater than, less than.", point="Compare the tens first. If the tens are the same, compare the ones.",
                       ell="Pre-teach 3 words only: compare, greater than, less than. Point to each symbol as you say the words.",
                       student="“63 is greater than 36.” Rehearse: choral, partner, on your own.",
                       tier2="Cover the ones column with a card first.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we split 45 into tens and ones.", point="Split a number into tens and ones.", say="“The first digit tells the tens.”", ell="Frame: “45 is ___ tens and ___ ones.”",
        tier2="Build 45 with rods and cubes.", watch="Writing 5 tens 4 ones. Response: “Which digit is the tens?”",
        stuck="Gate: if students cannot split a number, build it with rods and cubes first."),
    _gd(intro="In this problem we read the number at the arrow.", point="Read a short number line in 1s.", say="“Count on from 30.”", ell="Choral count: 31, 32, 33.",
        tier2="Touch each mark as you count.", watch="Writing 3. Response: “The line starts at 30.”"),
    _gd(intro="In this problem we compare 14 and 20 with base 10.", point="Compare with base 10: 2 tens is more than 1 ten.", say="“Who has more tens?”", ell="Frame: “20 is greater than 14.”",
        tier2="Count the rods.", watch="Circling 14 because it has more pieces. Response: “Count the tens.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 65 and 25. We look at the tens first.", point="The tens decide.", say="“6 tens is more than 2 tens.”", student="“65 is greater than 25.”",
        ell="Frame: “___ is greater than ___.”", tier2="Cover the ones column.",
        watch="Saying equal because both end in 5. Response: “Look at the tens.”"),
    _gd(intro="In this problem we check Wafa. Wafa compares 18 and 81.", point="Spot the error: comparing the ones first.", say="“What did Wafa compare? What should we compare?”", student="“False. 81 is greater than 18.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Build 18 and 81 with rods.",
        watch="Agreeing with Wafa. Response: “How many tens in 81?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare 41 and 38 on a number line.", point="Compare across a ten on a line.", say="“Which is further along?”", student="“41 is greater than 38.”",
        ell="Frame: “___ is greater than ___.”", tier2="Point to each dot.",
        watch="Choosing 38 because 8 &gt; 1. Response: “Which is further along?”"),
    _gd(intro="In this problem we compare 47 with 3 numbers.", point="Compare one number with three others.", say="“Tens first. Same tens? Then the ones.”", student="“47 is less than 91.”",
        ell="Say each sentence aloud before writing.", tier2="Do one row at a time.",
        watch="Writing &lt; for 47 and 45. Response: “Same tens. Compare 7 and 5.”"),
    _gd(intro="In this problem we compare 54 and 52. The tens are the same.", point="Same tens: compare the ones.", say="“The tens are the same. Look at the ones.”", student="“54 is greater than 52.”",
        ell="Point to the ones column.", tier2="Cover the tens column.",
        watch="Writing =. Response: “Are the ones the same?”"),
    _gd(intro="In this problem we work out each number. Then we compare.", point="Work out the number, then compare.", say="“60 + 7 is? 5 tens 1 one is?”", student="“67 is less than 87.”",
        ell="Read each part aloud with a partner.", tier2="Write the number above each part.",
        watch="Writing 2 tens 8 ones as greater because 8 &gt; 1. Response: “Tens first.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we compare 27 and 23 on a number line.", point="Compare on a number line.", steps="1. Find 27. 2. Find 23. 3. 27 is further right. 4. Circle greater than.",
        tell="“Further right is greater.”", ell="Frame: “27 is greater than 23.”", tier2="Point to each dot.",
        watch="Circling less than. Response: “Which is further along?”"),
    _gd(intro="In this problem we say each comparison in words.", point="Say the comparison in words.", steps="1. Read both numbers. 2. Compare the tens. 3. Same tens? Compare the ones. 4. Circle the words.",
        tell="“16 has 1 ten. 6 has no tens.”", ell="Read each sentence aloud.", tier2="Write each in a Tens | Ones table.",
        watch="Saying 70 is less than 17 because 0 &lt; 7. Response: “Tens first.”"),
    _gd(intro="In this problem we write &lt;, &gt; or = for 3 pairs.", point="Write the symbol.", steps="1. Compare the tens. 2. Same tens? Compare the ones. 3. Say the sentence. 4. Write &lt;, &gt; or =.",
        tell="“The open side faces the greater number.”", ell="Frame: “___ is less than ___.”", tier2="Draw an open mouth to help.",
        watch="Writing &gt; for 56 and 65. Response: “Which has more tens?”"),
    _gd(intro="In this problem we compare numbers and tens and ones.", point="★★ Compare numbers and tens and ones words.", steps="1. 19 and 90: tens first. 2. 8 tens is 80, 9 ones is 9. 3. 30 ones is 3 tens. 4. Write the symbols.",
        tell="“Write the number first.”", ell="Read each part aloud.", tier2="Build with rods and cubes.",
        watch="Writing &lt; for 8 tens and 9 ones. Response: “How many is 8 tens?”"),
    _gd(intro="In this problem we write a number to make each one true.", point="★★ Write a number to make it true.", steps="1. Write 48 for forty-eight. 2. Pick a number less than 48. 3. Pick a number less than 15. 4. 6 tens is 60.",
        tell="“Many answers can be correct.”", ell="Frame: “48 is greater than ___.”", tier2="Use the number line.",
        watch="Writing a number greater than 48. Response: “Read it: 48 is greater than ___.”"),
    _gd(intro="In this problem we work out each side. Then we compare.", point="★★ Work out each side, then compare.", steps="1. 50 + 7 is 57. 2. 40 + 5 is 45. 3. 10 + 20 is 30; 10 + 16 is 26. 4. Write the symbols.",
        tell="“Work out each side first.”", ell="Say each sum aloud.", tier2="Use rods and cubes for each side.",
        watch="Writing &gt; for 50 and 50 + 7. Response: “What is 50 + 7?”"),
    _gd(intro="In this problem we find a number between 32 and 35.", point="★★★ Find numbers between two numbers.", steps="1. Find 32 on the line. 2. Find 35. 3. The numbers between are 33 and 34. 4. Write them.",
        tell="“Greater than 32 means after 32.”", ell="Frame: “I could be ___.”", tier2="Point to each mark.",
        watch="Writing 32 or 35. Response: “Is 35 less than 35?”", reveals="Uses both conditions. Skip if overloaded."),
    _gd(intro="In this problem we check Faisal. Faisal talks about 2 tens and 13 ones.", point="★★★ Reason with extra ones.", steps="1. 13 ones is 1 ten and 3 ones. 2. 2 tens and 1 ten is 3 tens. 3. So it is 33. 4. 33 is greater than 30: false.",
        tell="“10 ones make a ten.”", ell="Frame: “False, because it is ___.”", tier2="Build with rods and cubes; swap 10 cubes for a rod.",
        watch="Saying true because 2 tens &lt; 3 tens. Response: “Make a ten from the 13 ones.”", reveals="Regroups ones into a ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 93 and 39. Then 62 and 69.", point="Compare: tens first, then ones.", reveals="93 &gt; 39 · 62 &lt; 69.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing &lt; for 93 and 39. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we compare 9 tens and 9 ones.", point="Compare tens and ones words.", reveals="9 tens: 90 &gt; 9.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Choosing 9 ones. Note it for the warm-up tomorrow."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q=f'Circle the shape with 4 sides.<div class="vis">{shape_row(["triangle", "circle", "square"], s=70)}</div>', a="the square (on the right)",
         slide="Circle the shape with 4 sides.", strand="Shape", when="last term", calc=False),
    dict(q='<p class="big">9 + 4 =</p>', a="13", slide="9 + 4 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Circle the ten that 38 is closer to.<div class="vis">{nl(30, 40, 10, labels=[30, 35, 38, 40], W=380, fs=28)}</div>{choices([30, 40])}', a="40",
         slide="Circle the ten that 38 is closer to: 30 or 40.", strand="Number line", when="last week", calc=False),
    dict(q=f'Count the tens and ones.{svg.base10(2, 5)}<p class="frame">{BOX}</p>', a="25", slide="Count the tens and ones: 2 tens and 5 ones.",
         strand="Place value", when="last month", calc=False),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]
L["student_intro"] = "In this lesson we will compare 2 numbers. We will use &lt;, &gt; and =."


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): tools on every problem, support card on every problem, warm-up guides ----------
def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd0(support=d)


B = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
CM = lambda a, b: {"k": "compare", "a": a, "b": b}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}


def _c(a, b):
    rel = "greater than" if a > b else ("less than" if a < b else "equal to")
    same = a // 10 == b // 10
    lo, hi = min(a, b) // 10 * 10, (max(a, b) // 10 + 1) * 10
    return dict(concrete=[f"Build {a} and {b} with rods and cubes.", "Count the rods in each." + (" Same rods: count the cubes." if same else ""),
                          f"{'More cubes' if same else 'More rods'} is greater."],
                visual=[f"Mark {a} and {b} on a number line {lo} to {hi}.", "The one further right is greater."],
                say=f"“{a} is {rel} {b}.” {'The tens are the same, so we compare the ones.' if same else 'We compare the tens first.'}",
                tools=[CM(a, b), B(a), B(b), {"k": "numberline", "from": lo, "to": hi, "step": 1 if hi - lo <= 20 else 10, "labels": "all" if hi - lo <= 20 else "ends", "marks": [a, b]}])


_settools(L["prereq"][0], [B(45), PV(45)])
_sup(L["prereq"][0], concrete=["Build 45 with rods and cubes.", "Count the rods: 4 tens. Count the cubes: 5 ones."], visual=["Write 45 in a tens and ones chart.", "4 under T, 5 under O."],
     say="“The first digit tells the tens.”", tools=[B(45), PV(45)])
_settools(L["prereq"][1], [{"k": "numberline", "from": 30, "to": 40, "labels": "ends", "marks": [{"at": 33, "show": "?"}], "answer": 33}])
_sup(L["prereq"][1], concrete=["Make a track of 10 cubes from 30 to 40.", "Count on 1 cube at a time: 31, 32, 33."], visual=["Write every number under the marks.", "Read the mark under the arrow: 33."],
     say="“Each interval is 1. Count on from 30.”", tools=[{"k": "numberline", "from": 30, "to": 40, "labels": "ends", "marks": [{"at": 33, "show": "?"}], "answer": 33}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 30}])
_settools(L["prereq"][2], [CM(14, 20), B(14), B(20)])
_sup(L["prereq"][2], **_c(14, 20))
_settools(L["ido"][0], [CM(65, 25), PV(65), PV(25)])
_sup(L["ido"][0], **_c(65, 25))
_settools(L["ido"][1], [CM(81, 18), B(18), B(81)])
_sup(L["ido"][1], **_c(81, 18) | dict(say="“81 has 8 tens. 18 has 1 ten. Wafa compared the ones first, so Wafa is wrong.”"))
_settools(L["wedo"][0], [{"k": "numberline", "from": 35, "to": 45, "labels": "all", "marks": [38, 41]}, CM(41, 38)])
_sup(L["wedo"][0], **_c(41, 38))
_settools(L["wedo"][1], [CM(47, 91), CM(47, 39), CM(47, 45)])
_sup(L["wedo"][1], concrete=["Build 47 with rods and cubes.", "Build 91, 39 and 45 one at a time next to it.", "Compare the rods first, then the cubes."],
     visual=["Mark 39, 45, 47 and 91 on a 0 to 100 line.", "Further right is greater."], say="“Tens first. Same tens? Then the ones.”",
     tools=[CM(47, 91), CM(47, 39), CM(47, 45), {"k": "numberline", "from": 30, "to": 100, "step": 10, "labels": "all", "marks": [39, 45, 47, 91]}])
_settools(L["wedo"][2], [CM(54, 52), PV(54), PV(52)])
_sup(L["wedo"][2], **_c(54, 52))
_settools(L["wedo"][3], [CM(67, 87), CM(51, 28), B(67), B(51)])
_sup(L["wedo"][3], concrete=["Build 60 + 7: 6 rods and 7 cubes: 67. Build 87.", "Build 5 tens 1 one: 51. Build 2 tens 8 ones: 28.", "Compare the rods."],
     visual=["Write the number above each part first: 67, 51, 28.", "Then compare tens first."], say="“Work out the number first. Then compare.”", tools=[CM(67, 87), CM(51, 28), B(67), B(51)])
_settools(L["youdo"][0], [{"k": "numberline", "from": 20, "to": 30, "labels": "all", "marks": [23, 27]}, CM(27, 23)])
_sup(L["youdo"][0], **_c(27, 23))
_settools(L["youdo"][1], [CM(31, 34), CM(16, 6), CM(70, 17)])
_sup(L["youdo"][1], concrete=["Build each pair with rods and cubes.", "6 has no rods. 70 has 7 rods, 17 has 1 rod."], visual=["Write each pair in a tens and ones chart.", "Compare the tens column first."],
     say="“Tens first. 16 has 1 ten, 6 has no tens.”", tools=[CM(31, 34), CM(16, 6), CM(70, 17)])
_settools(L["youdo"][2], [CM(56, 65), CM(71, 70), CM(40, 40)])
_sup(L["youdo"][2], **_c(56, 65) | dict(ideas="71 and 70: same tens, 1 one more. 40 and 40: equal."))
_settools(L["youdo"][3], [CM(19, 90), CM(80, 9), CM(30, 30)])
_sup(L["youdo"][3], concrete=["Build 8 tens (8 rods) and 9 ones (9 cubes).", "Build 30 ones and swap each 10 cubes for a rod: 3 rods."], visual=["Write the number for each part: 80 and 9, 30 and 30.", "Compare."],
     say="“Write the number first. 8 tens is 80.”", tools=[CM(19, 90), B(80), {"k": "bundles", "tens": 0, "ones": 30}])
_settools(L["youdo"][4], [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [15, 48, 60]}, B(48)])
_sup(L["youdo"][4], concrete=["Build 48 with rods and cubes. Take some away: any number left is less.", "Build 6 rods: 60."], visual=["Mark 48 on a number line. Any mark to the left is less.", "Mark 15. Pick a number before it."],
     say="“Many answers can be right. Check: is it true?”", tools=[{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [15, 48, 60]}, B(48)])
_settools(L["youdo"][5], [CM(50, 57), CM(45, 45), CM(30, 26)])
_sup(L["youdo"][5], concrete=["Build each side with rods and cubes.", "50 + 7: 5 rods and 7 cubes: 57.", "10 + 16: 1 rod, then 1 rod and 6 cubes: 26."],
     visual=["Write each side's total above it.", "Then compare the 2 totals."], say="“Work out each side first.”", tools=[CM(50, 57), CM(45, 45), CM(30, 26)])
_settools(L["youdo"][6], [{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35]}])
_sup(L["youdo"][6], concrete=["Put counters on 32 and 35 on a number track.", "Point to the boxes between them: 33, 34."], visual=["Shade from 32 to 35 on the number line.", "The marks between are the answers."],
     say="“Greater than 32 means after 32. Less than 35 means before 35.”", tools=[{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35]}, {"k": "numbertrack", "from": 30, "to": 40}])
_settools(L["youdo"][7], [{"k": "bundles", "tens": 2, "ones": 13}, CM(33, 30)])
_sup(L["youdo"][7], concrete=["Build 2 rods and 13 cubes.", "Swap 10 cubes for 1 rod: 3 rods and 3 cubes, 33.", "Build 3 tens: 30. 33 is more."],
     visual=["Draw 2 sticks and 13 dots. Ring 10 dots: a new stick.", "Write 33 and 30. Compare."], say="“10 ones make a ten. 33 is greater than 30, so it is False.”",
     tools=[{"k": "bundles", "tens": 2, "ones": 13}, CM(33, 30)])
_settools(L["exit"][0], [CM(93, 39), CM(62, 69)])
_sup(L["exit"][0], **_c(93, 39) | dict(ideas="62 and 69: same tens, so compare the ones."))
_settools(L["exit"][1], [B(90), {"k": "bundles", "tens": 0, "ones": 9}, CM(90, 9)])
_sup(L["exit"][1], concrete=["Lay down 9 rods. Lay down 9 cubes.", "Count: 90 and 9."], visual=["Draw 9 sticks and 9 dots.", "Write 90 > 9."],
     say="“9 tens is 90. 90 is greater than 9.”", tools=[B(90), {"k": "bundles", "tens": 0, "ones": 9}, CM(90, 9)])

L["warm4_guides"] = [
    _gd0(intro="In this box we find the shape with 4 sides.", steps=["Count the sides of each shape.", "The square has 4.", "Circle it."], point="A square has 4 straight sides.",
         ell="Frame: “It has ___ sides.”", tier2="Trace each side.", watch="Circling the triangle. Response: “Count the sides: 1, 2, 3.”",
         tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}],
         support=dict(concrete=["Give card shapes.", "Run a finger along each side and count."], visual=["Tally the sides of each shape.", "Circle the one with 4."],
                      say="“4 sides: the square.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}])),
    _gd0(intro="In this box we add 9 and 4.", steps=["Show 9 on a ten frame.", "Move 1 from the 4 to make 10.", "10 and 3 is 13."], point="Make 10 first: 4 is 1 and 3.",
         ell="Frame: “9 + 4 = ___.”", tier2="Use two ten frames.", watch="Writing 12 or 14. Response: “Fill the frame first.”",
         tools=[{"k": "tenframe", "count": 9, "count2": 4}],
         support=dict(concrete=["Put 9 and 4 counters on two ten frames.", "Move 1 to fill the first frame.", "10 and 3 is 13."], visual=["Draw a number line 0 to 20.", "Jump 1 to 10, then 3 more."],
                      say="“Make 10. 10 and 3 is 13.”", tools=[{"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}])),
    _gd0(intro="In this box we find the ten that 38 is closer to.", steps=["Find 38 on the line.", "Count to 40: 2 jumps. Count to 30: 8 jumps.", "Circle 40."], point="The closer ten is fewer jumps away.",
         ell="Frame: “38 is closer to ___.”", tier2="Count the jumps with a finger.", watch="Circling 30 (first digit 3). Response: “Count the jumps to each ten.”",
         tools=[{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [38], "jumps": [[38, 40, "+2"]]}],
         support=dict(concrete=["Make a 30 to 40 track with cubes.", "Put a counter on 38.", "Count the cubes to 40 (2) and to 30 (8)."], visual=["Draw both jumps on the line.", "The shorter jump wins."],
                      say="“38 is 2 from 40 and 8 from 30. It is closer to 40.”", tools=[{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [38], "jumps": [[38, 40, "+2"], [38, 30, "−8"]]}])),
    _gd0(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "Count on the ones to 25.", "Write 25."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 5 ones is 25.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 5}],
        support=dict(concrete=["Take 2 ten rods and 5 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 2 sticks and 5 dots.", "Count 10, 20, then the dots."],
                     say="“2 tens and 5 ones is 25.”", tools=[{"k": "bundles", "tens": 2, "ones": 5}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 4], "answer": 13}],
        [{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [38], "jumps": [[38, 40, "+2"]]}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 38}, {"k": "base10", "a": 38, "b": 2, "op": "+", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
    ],
    "prereq": [
        [{"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "end": 100, "shade": [45]}],
        [{"k": "numberline", "from": 30, "to": 40, "labels": "ends", "marks": [{"at": 33, "show": "?"}], "answer": 33}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 30}],
        [{"k": "compare", "a": 14, "b": 20}, {"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 4}],
    ],
    "ido": [
        [{"k": "compare", "a": 65, "b": 25}, {"k": "base10", "a": 65, "b": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 5}],
        [{"k": "compare", "a": 81, "b": 18}, {"k": "base10", "a": 81, "b": 18, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 8}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 35, "to": 45, "labels": "all", "marks": [38, 41]}, {"k": "compare", "a": 41, "b": 38}, {"k": "base10", "a": 41, "b": 38, "op": "show", "cols": ["T", "O"]}],
        [{"k": "compare", "a": 47, "b": 91}, {"k": "base10", "a": 47, "b": 91, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}],
        [{"k": "compare", "a": 54, "b": 52}, {"k": "base10", "a": 54, "b": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 4}],
        [{"k": "compare", "a": 67, "b": 87}, {"k": "base10", "a": 67, "b": 87, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 7}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 20, "to": 30, "labels": "all", "marks": [23, 27]}, {"k": "compare", "a": 27, "b": 23}, {"k": "base10", "a": 27, "b": 23, "op": "show", "cols": ["T", "O"]}],
        [{"k": "compare", "a": 31, "b": 34}, {"k": "base10", "a": 31, "b": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 1}],
        [{"k": "compare", "a": 56, "b": 65}, {"k": "base10", "a": 56, "b": 65, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}],
        [{"k": "compare", "a": 19, "b": 90}, {"k": "base10", "a": 19, "b": 90, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 0}],
        [{"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [15, 48, 60]}],
        [{"k": "compare", "a": 50, "b": 57}, {"k": "base10", "a": 50, "b": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35]}, {"k": "numbertrack", "from": 30, "to": 40}],
        [{"k": "compare", "a": 33, "b": 30}, {"k": "base10", "a": 33, "b": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 13}],
    ],
    "exit": [
        [{"k": "compare", "a": 93, "b": 39}, {"k": "base10", "a": 93, "b": 39, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 3}],
        [{"k": "compare", "a": 90, "b": 9}, {"k": "base10", "a": 90, "b": 9, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 0}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}),
        ({"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}),
        ({"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [38], "jumps": [[38, 40, "+2"], [38, 30, "−8"]]}, {"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [38], "jumps": [[38, 40, "+2"]]}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}),
    ],
    "prereq": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "numberline", "from": 30, "to": 40, "labels": "ends", "marks": [{"at": 33, "show": "?"}], "answer": 33}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 30}),
        ({"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 30, "step": 1, "labels": "all", "marks": [14, 20]}),
    ],
    "ido": [
        ({"k": "base10", "a": 65, "b": 25, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 70, "step": 10, "labels": "ends", "marks": [65, 25]}),
        ({"k": "base10", "a": 81, "b": 18, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 90, "step": 10, "labels": "ends", "marks": [81, 18]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 41, "b": 38, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "step": 1, "labels": "all", "marks": [41, 38]}),
        ({"k": "base10", "a": 47, "b": 91, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 47, "b": 91}),
        ({"k": "base10", "a": 54, "b": 52, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [54, 52]}),
        ({"k": "base10", "a": 67, "b": 87, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 67, "b": 87}),
    ],
    "youdo": [
        ({"k": "base10", "a": 27, "b": 23, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [27, 23]}),
        ({"k": "base10", "a": 31, "b": 34, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 31, "b": 34}),
        ({"k": "base10", "a": 56, "b": 65, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 70, "step": 1, "labels": "all", "marks": [56, 65]}),
        ({"k": "base10", "a": 19, "b": 90, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 19, "b": 90}),
        ({"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [15, 48, 60]}),
        ({"k": "base10", "a": 50, "b": 57, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 50, "b": 57}),
        ({"k": "numbertrack", "from": 30, "to": 40}, {"k": "numberline", "from": 30, "to": 40, "labels": "all", "marks": [32, 35]}),
        ({"k": "base10", "a": 33, "b": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 13}),
    ],
    "exit": [
        ({"k": "base10", "a": 93, "b": 39, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 100, "step": 10, "labels": "ends", "marks": [93, 39]}),
        ({"k": "base10", "a": 90, "b": 9, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 0}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the shape with 4 sides.', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 4 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 9, 'count2': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[30, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 30, 'to': 40, 'labels': 'all', 'marks': [38], 'jumps': [[38, 40, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens ___ ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 4 and 5 (or holds up the cards): 4 tens 5 ones', tool={'k': 'base10', 'a': 45, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[32, 33, 34], answer=33, correct_when='Points to or taps 33: 33', tool={'k': 'numberline', 'from': 30, 'to': 40, 'labels': 'ends', 'marks': [{'at': 33, 'show': '?'}], 'answer': 33}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 20], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'compare', 'a': 14, 'b': 20}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: 65 > 25', tool={'k': 'compare', 'a': 65, 'b': 25}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 81 has 8 tens, 18 has 1 ten. 81 > 18.', tool={'k': 'compare', 'a': 81, 'b': 18}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['less than', 'greater than', 'equal to'], answer='greater than', correct_when='Shows greater than: 41 is greater than 38. 41 > 38', tool={'k': 'numberline', 'from': 35, 'to': 45, 'labels': 'all', 'marks': [38, 41]}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='47 is ___ 91.', correct_when='Says it (or shows the sign cards): 47 < 91 · 47 > 39 · 47 > 45', tool={'k': 'compare', 'a': 47, 'b': 91}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: 54 > 52', tool={'k': 'compare', 'a': 54, 'b': 52}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='60 + 7 is ___ 87.', correct_when='Says it (or shows the sign cards): 67 < 87 · 51 > 28', tool={'k': 'compare', 'a': 67, 'b': 87}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['less than', 'greater than', 'equal to'], answer='greater than', correct_when='Shows greater than: 27 is greater than 23.', tool={'k': 'numberline', 'from': 20, 'to': 30, 'labels': 'all', 'marks': [23, 27]}),
        dict(mode='hold_up', card='word', prompt='Show less than, greater than or equal to for each one, one at a time.', steps=[{'prompt': '31 is ___ 34.', 'choices': ['less than', 'greater than', 'equal to'], 'answer': 'less than', 'card': 'word'}, {'prompt': '16 is ___ 6.', 'choices': ['less than', 'greater than', 'equal to'], 'answer': 'greater than', 'card': 'word'}, {'prompt': '70 is ___ 17.', 'choices': ['less than', 'greater than', 'equal to'], 'answer': 'greater than', 'card': 'word'}], correct_when='Says: less than · greater than · greater than', tool={'k': 'compare', 'a': 31, 'b': 34}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='56 is ___ 65.', correct_when='Says it (or shows the sign cards): 56 < 65 · 71 > 70 · 40 = 40', tool={'k': 'compare', 'a': 56, 'b': 65}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='19 is ___ 90.', correct_when='Says it (or shows the sign cards): 19 < 90 · 80 > 9 · 30 = 30', tool={'k': 'compare', 'a': 19, 'b': 90}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'forty-eight > ___.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}, {'prompt': '___ < 15.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '6 tens = ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 48, 15 and 60 (or holds up the cards): Any number less than 48 · Any number less than 15 · 60', tool={'k': 'base10', 'a': 48, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='50 is ___ 50 + 7.', correct_when='Says it (or shows the sign cards): 50 < 57 · 45 = 45 · 30 > 26', tool={'k': 'compare', 'a': 50, 'b': 57}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'I could be ___ or ....', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': 'I could be 33 or ___.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}], correct_when='Says 33 and 34 (or holds up the cards): 33 or 34', tool={'k': 'numberline', 'from': 30, 'to': 40, 'labels': 'all', 'marks': [32, 35]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 2 tens and 13 ones is 33. 33 > 30.', tool={'k': 'compare', 'a': 33, 'b': 30}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='93 is ___ 39.', correct_when='Says it (or shows the sign cards): 93 > 39 · 62 < 69', tool={'k': 'compare', 'a': 93, 'b': 39}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='9 tens 9 ones, ___ > ___', correct_when='Says 9, 90 and 9 (or holds up the cards): 9 tens. 90 > 9', tool={'k': 'compare', 'a': 90, 'b': 9}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _sym(a, b):
    """a "Write <, > or =." pair with Tens | Ones tables: its best tools, support tools and No writing way."""
    sg = ">" if a > b else ("<" if a < b else "=")
    return dict(best=[CM(a, b), {"k": "base10", "a": a, "b": b, "op": "show", "cols": ["T", "O"]}, B(a)],
                tools=({"k": "base10", "a": a, "b": b, "op": "show", "cols": ["T", "O"]},
                       {"k": "numberline", "from": min(a, b) // 10 * 10, "to": (max(a, b) // 10 + 1) * 10, "step": 10, "labels": "ends", "marks": [a, b]}),
                nopencil=dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer=sg,
                              correct_when=f'Shows {sg}: {a} {sg} {b}', tool=CM(a, b)))


# decision 7: a partly worked We Do 1 (the I Do 1 type): the tens are compared; students write the sign
add_problem(L, "wedo", dict(prompt=SYM, svg=tabs(73, 37), work=eq("Tens: 7 and 3. 7 tens is more.") + eq("73 {S} 37"), a="73 > 37",
                            notes="Partly worked: the tens are compared. Students write the sign."),
            dict(intro="In this problem we finish the last step.", point="The tens are compared: 7 tens is more than 3 tens, so 73 is greater. Students write &gt;.",
                 steps=["Read the done line together: tens 7 and 3.", "7 tens is more, so 73 is greater.", "Students write &gt;. The open side faces 73."],
                 say="“7 tens is more than 3 tens. Which number is greater? Write the sign.”", student="“73 is greater than 37.”",
                 ell="Frame: “___ is greater than ___.”", tier2="Build 73 and 37 with rods and cubes.",
                 watch="Writing &lt; (looked at the ones: 3 and 7). Response: “Tens first. 7 tens or 3 tens?”",
                 stuck="Reteach the prerequisite: more tens is more. Build 73 and 37 with rods and count the rods in each.",
                 tools=[CM(73, 37), PV(73), PV(37)]),
            _c(73, 37), at=0, **_sym(73, 37))
# decision 7: 3 ★ "Write <, > or =." in a row (new 42 and 24, new 36 and 39, then the 3 pairs); the number line and words follow
move(L, "youdo", 2, 0)
for _a, _b, _at in ((42, 24, 0), (36, 39, 1)):
    _same = _a // 10 == _b // 10
    _w = ">" if _a > _b else "<"
    add_problem(L, "youdo", dict(stars=1, prompt=SYM, svg=tabs(_a, _b), work=eq(f"{_a} {{S}} {_b}"), a=f"{_a} {_w} {_b}"),
                dict(intro=f"In this problem we compare {_a} and {_b}.", point="★ " + ("The tens are the same, so compare the ones." if _same else "The tens decide."),
                     steps=[f"Tens: {_a // 10} and {_b // 10}." + (" The same." if _same else ""), *([f"Ones: {_a % 10} and {_b % 10}."] if _same else []),
                            f"{_a} is {'greater' if _a > _b else 'less'} than {_b}.", f"Write {_w}."],
                     tell="“Tens first. Same tens? Then the ones.”", ell=f"Frame: “{_a} is {'greater' if _a > _b else 'less'} than {_b}.”", tier2="Cover the ones column first.",
                     watch=(f"Writing &gt; or =. Response: “Same tens. Compare the ones: {_a % 10} and {_b % 10}.”" if _same else
                            f"Writing &lt; (looked at the ones). Response: “Tens first. {_a // 10} tens or {_b // 10} tens?”"),
                     stuck="Reteach the prerequisite: " + ("same tens, then compare the ones. Build both with rods and cubes and count the cubes." if _same else
                                                           "more tens is more. Build both with rods and count the rods."),
                     tools=[CM(_a, _b), PV(_a), PV(_b)]),
                _c(_a, _b), at=_at, **_sym(_a, _b))
_T = "Reteach the prerequisite: more tens is more. Build both numbers with rods and count the rods."
_O = "Reteach the prerequisite: same tens, then compare the ones. Build both with rods and cubes and count the cubes."
_N = "Reteach the prerequisite: further right on a number line is greater. Walk along a floor number line."
_W = "Reteach the prerequisite: write the number first. 6 tens and 7 ones is 67: build it with rods and cubes."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count on in 1s from a 10 on a number track: 31, 32, 33."), (None, _T)],
    "ido": [(None, _T), (None, _T)],
    "wedo": [(None, None), (None, _N), (None, _O), (None, _O), (None, _W)],
    "youdo": [(None, None), (None, None), (None, _O), (None, _N), (None, _T), (None, _W), (None, _N), (None, _W), (None, _N),
              (None, "Reteach the prerequisite: 10 ones make 1 ten. Swap 10 cubes for a rod.")],
    "exit": [("“Read it yourself. Tens first, then ones.”", _O), ("“Read it yourself. How many is 9 tens?”", _W)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write <, > or =." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
