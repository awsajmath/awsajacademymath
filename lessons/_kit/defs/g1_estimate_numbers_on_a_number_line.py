"""G1 · Estimate numbers on a number line.
Sources: WRM Y2 Autumn Block 1 Step 11 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: one big 0 to 100 number line marked in 10s (all 10s labeled
at first, then only 0, 50 and 100), red halfway marks, orange arrows and a paint splash."""
import svg
import re
from lessons import BOX, SBOX, coins_svg, lines, yes_no, choices, _gd as _gd0
from defs._w07_g1 import nl, eq, eqs, towers, clock, paint_line, shape_row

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

W = dict(W=700, fs=22)
T = dict(labels="all", **W)            # 0 to 100, every 10 labelled
H = dict(labels=[0, 50, 100], **W)     # 0 to 100, only 0, 50 and 100 labelled
ABOUT = "It is between {S} and {S}. It is about {B}."

L = dict(
    id="G1_Estimate_numbers_on_a_number_line", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "cube"],
    grade="Grade 1",
    title="Estimate numbers on a number line",
    ican="I can estimate where a number goes on a number line.",
    ccss="1.NBT.A.1, 2.MD.B.6",
    wrm="WRM Year 2 · Autumn Block 1 · Step 11",
    warm_domains=["Money", "Length", "Subtract", "Time"],
    warm=[
        dict(low=dict(q=f'How many 1 dh coins make 10 dh?<p class="big">{SBOX}</p>', a="10", slide="How many 1 dh coins make 10 dh?"),
             high=dict(q=f'10 dh and 4 dh is<p class="big">{SBOX} dh</p>', a="14", slide="10 dh and 4 dh is ___ dh")),
        dict(low=dict(q=f'Which tower is <b>taller</b>? <div class="vis">{towers([5, 8], unit=9, w=34)}</div>{choices(["A", "B"])}', a="B", slide="Which tower is taller, A or B?"),
             high=dict(q=f'Which tower is the <b>shortest</b>? <div class="vis">{towers([7, 4, 9], unit=8, w=32, gap=26)}</div>{choices(["A", "B", "C"])}', a="B", slide="Which tower is the shortest: A, B or C?")),
        dict(low=dict(q=f'<p class="big">10 − 6 = {SBOX}</p>', a="4", slide="10 − 6 = ___"),
             high=dict(q=f'<p class="big">15 − 7 = {SBOX}</p>', a="8", slide="15 − 7 = ___")),
        dict(low=dict(q=f'What time is it? <div class="vis">{clock(3, r=44)}</div>{choices(["3 o\'clock", "12 o\'clock"])}', a="3 o'clock", slide="What time is it? 3 o'clock or 12 o'clock?"),
             high=dict(q=f'What time is it? <div class="vis">{clock(7, 30, r=44)}</div>{choices(["half past 7", "half past 6"])}', a="half past 7", slide="What time is it? Half past 7 or half past 6?")),
    ],
    prereq=[
        dict(q=f'Is 9 closer to 0 or 10?<div class="vis">{nl(0, 10, 10, labels="all", W=460, fs=20)}</div>{choices([0, 10])}', a="10", slide="Is 9 closer to 0 or 10?"),
        dict(q=f'What number is halfway between 0 and 10?<div class="vis">{nl(0, 10, 10, labels="ends", W=460, fs=20)}</div><p class="frame">Halfway is {BOX}</p>', a="5", slide="What number is halfway between 0 and 10?"),
        dict(q=f'What number is the arrow pointing to?<div class="vis">{nl(0, 100, 10, labels=[0, 50, 100], arrows=[(30, "")], W=460, fs=20)}</div><p class="frame">It is {BOX}</p>', a="30",
             slide="0 to 100 in 10s. What number is the arrow pointing to?"),
    ],
    intro=dict(
        vocab=[("estimate", "a careful guess"), ("halfway", "the middle"), ("closer to", "nearer to")],
        svg=nl(0, 100, 10, labels="all", arrows=[(45, "45")], abw=56, W=620, fs=21),
        rule="Find the two 10s it is between. Find halfway. Is it closer to the first 10 or the next 10?",
        stem="___ is between ___ and ___. It is closer to ___.",
    ),
    ido=[
        dict(prompt="Estimate where 45 goes.", svg=nl(0, 100, 10, room=58, draw=True, **T), work=eq("45 is between {S} and {S}."),
             a="Halfway between 40 and 50.",
             notes="THINK ALOUD: '45 has 4 tens, so it is after 40. It is before 50.' Put a finger on 40 and 50. SAY: '5 is halfway to 10, so 45 is halfway between 40 and 50.' Draw the arrow in the middle."),
        dict(prompt="Estimate the number the arrow points to.", svg=nl(0, 100, 10, arrows=[(58, "")], **T), work=eq(ABOUT),
             a="Between 50 and 60. About 58 (57, 58 or 59).",
             notes="ASK: 'Which two 10s?' (50 and 60). 'Where is halfway?' (55). 'Is the arrow before or past halfway?' (past). SAY: 'It is closer to 60. It is about 58.' ASK: 'Could it be 57? Yes, a good estimate.'"),
    ],
    wedo=[
        dict(prompt="Alex says the arrow is on 28. Dora says 22. Who is correct?", svg=nl(0, 100, 10, arrows=[(28, "")], **T),
             work=choices(["Alex", "Dora"]) + eq("The arrow is closer to {S}."), a="Alex. The arrow is past halfway, closer to 30.",
             notes="ASK: 'Which two 10s? Is it before or past halfway?' Partners decide, then share: 'It is closer to 30, so 28 is a better estimate.'"),
        dict(prompt="Draw arrows to estimate 43, 97 and sixty-one.", svg=nl(0, 100, 10, room=58, draw=True, **T),
             a="43: just past 40. 97: close to 100. 61: just past 60.",
             notes="Write 61 for sixty-one first. For each: 'Which two 10s? Closer to which?' Partners compare arrows: 'Both close? Both fine.'"),
        dict(prompt="Estimate the number the arrow points to.", svg=nl(30, 40, 1, arrows=[(35, None)], **W), work=eq("It is about {B}."),
             a="About 35 (halfway between 30 and 40).",
             notes="SAY: 'This line is only 30 to 40.' ASK: 'Where is halfway between 30 and 40?' (35). 'The arrow is in the middle.' Watch for 50: 'Read the start and end first.'"),
        dict(prompt="Mo says the arrow shows 35. True or false?", svg=nl(0, 100, 10, arrows=[(25, "")], **T),
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + eq("It is about {B}."),
             a="False. It is halfway between 20 and 30, about 25.",
             notes="ASK: 'Which two 10s is the arrow between?' (20 and 30). 'Can it be 35?' (No: 35 is between 30 and 40.) Cold call one student to explain."),
    ],
    youdo=[
        dict(stars=1, prompt="Estimate the number the arrow points to.", svg=nl(0, 10, 1, arrows=[(8, None)], red=[5], red_labels=True, **W), work=eq("It is about {B}."),
             a="About 8 (7, 8 or 9)."),
        dict(stars=1, prompt="Draw arrows to estimate 15, 55 and 95.", svg=nl(0, 100, 10, room=58, draw=True, **T),
             a="15: halfway between 10 and 20. 55: halfway between 50 and 60. 95: halfway between 90 and 100."),
        dict(stars=1, prompt="Which 10 is it closer to?", svg=svg.stack(nl(30, 40, 1, red=[35], red_labels=True, W=560, fs=22), nl(60, 70, 1, red=[65], red_labels=True, W=560, fs=22), gap=18),
             work=eqs("38 is closer to {S}.", "62 is closer to {S}."), a="40 · 60"),
        dict(stars=2, prompt="Estimate the number the arrow points to.", svg=nl(0, 100, 10, arrows=[(33, None)], **H), work=eq(ABOUT),
             a="Between 30 and 40. About 33 (31 to 34)."),
        dict(stars=2, prompt="The letters show 36, 63 and 84. Match them.", svg=nl(0, 100, 10, arrows=[(36, "C"), (63, "A"), (84, "B")], abw=50, **H),
             work=eq("36 is {S} &nbsp; 63 is {S} &nbsp; 84 is {S}"), a="36 is C · 63 is A · 84 is B"),
        dict(stars=2, prompt="Draw arrows to estimate 23, thirty-one and 98.", svg=nl(0, 100, 10, room=58, draw=True, **H),
             a="23: just past 20. 31: just past 30. 98: very close to 100."),
        dict(stars=3, prompt="Kim spills paint on a number on the line. What could the number be?", svg=paint_line(),
             work=eq("It could be {B} or {B}."), a="Any 2 numbers between 40 and 60, e.g. 45 and 52."),
        dict(stars=3, prompt="Ron and Ben estimate where 57 goes. Can they both be correct?",
             svg=svg.stack(nl(0, 100, 10, arrows=[(56, "Ron")], abw=64, **T), nl(0, 100, 10, arrows=[(58, "Ben")], abw=64, **T), gap=14),
             work=yes_no() + lines(1), a="Yes. Both arrows are just past halfway between 50 and 60. Both are good estimates."),
    ],
    exit=[
        dict(wide=True, prompt="Draw an arrow to estimate 65.", svg=nl(0, 100, 10, room=58, draw=True, **T), work=eq("65 is between {S} and {S}."),
             a="Halfway between 60 and 70."),
        dict(wide=True, prompt="Estimate the number the arrow points to.", svg=nl(0, 100, 10, arrows=[(42, None)], **T), work=eq("It is about {B}."),
             a="About 42 (41 to 43)."),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 11 · Estimate numbers on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1YxAlJSSMGTIEDRyWBFaFbqpwLz0dK_Lz/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number can sit between the marks, so we estimate: find the two 10s it is between, find halfway, then decide which 10 it is closer to: “___ is between ___ and ___. It is closer to ___.”</p>
<div class="dnm"><b>Do not miss:</b> an estimate is a careful guess. Two arrows that are both close can both be correct.</div>
<h4>Key model</h4><p>A 0 to 100 line marked in 10s. Mark halfway, then ask “before or past halfway?”</p>
<h4>Avoid</h4><p>Demanding one exact point. Marking a close arrow wrong.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, shape, 10s and 1s, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>9 is closer to 10 than to 0.</li><li>Halfway between 0 and 10 is 5.</li><li>Read a 0 to 100 line in 10s: 30.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say what each interval is worth, they cannot estimate. Label a 0 to 100 line in 10s together first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>estimate</b> = a careful guess</li><li><b>halfway</b> = the middle</li><li><b>closer to</b> = nearer to</li></ul>
<h4>Teacher words</h4><ul><li>“Which two 10s is it between?”</li><li>“Where is halfway? Is it before or past halfway?”</li><li>“Why can we only estimate this number?”</li></ul>
<h4>Routine</h4><p>Find the two 10s, mark halfway, decide closer to which, then place or read. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: 9 is closer to 10, 1 is closer to 0.</li><li>Place 45: between 40 and 50, at halfway.</li><li>Read an arrow: two 10s, halfway, closer to.</li><li>Say it: 87 is past halfway, so it is closer to 90.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts numbers only on a mark:</b> “Numbers live between the marks too. Show me about where.”</li><li><b>Guesses with no plan:</b> “Mark halfway first. Before or past?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A places the arrow, partner B says the stem. Compare: “Are both arrows close? Then both are fine.”</p>
<h4>Watch for</h4><ul><li><b>“My arrow is not the same as my partner's, so I am wrong”:</b> “You both estimated. Both can be close enough.”</li><li><b>Reads a 30 to 40 line as 0 to 100 (says 50):</b> “Read the start and the end first.”</li></ul>
<h4>If stuck</h4><p>Give the two 10s; ask only “before or past halfway?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Accept any estimate in a small range. Keep a long 0 to 100 line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: between two 10s, halfway, closer to. Leave Ron and Ben and the paint until placing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>65: halfway between 60 and 70. Shows: places using halfway.</li><li>The arrow is about 42. Shows: estimates a value; accept 41 to 43.</li></ul>
<h4>Show call</h4><p>Show an arrow halfway between 70 and 80 on a 0 to 100 line. “Sam says it shows 85. True or false? How do you know?” (False, about 75.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is between ___ and ___. It is closer to ___.” “It is about ___.”</p><h4>Support</h4><p>A long 0 to 100 line and a 100 square on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, coins and a number line.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: estimate, halfway, closer to.", point="Find the two 10s, find halfway, then decide which 10 it is closer to.",
                       ell="Pre-teach 3 words only: estimate, halfway, closer to. Hands apart for the two 10s; one hand in the middle for halfway.",
                       student="“45 is between 40 and 50. It is halfway.” Rehearse: choral, partner, on your own.",
                       tier2="Mark halfway in red on a printed line before placing any arrow.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find which number 9 is closer to.", point="Closer to: count the jumps to each end.", say="“How many jumps from 9 to 10? From 9 to 0?”", ell="Frame: “9 is closer to ___.”",
        tier2="Point and count the jumps on the line.", watch="Choosing 0. Response: “1 jump to 10, 9 jumps to 0. Which is closer?”"),
    _gd(intro="In this problem we find halfway between 0 and 10.", point="Halfway is the middle.", say="“Which number is in the middle of 0 and 10?”", ell="Show halfway with a hand in the middle.",
        tier2="Fold a 0 to 10 paper strip in half.", watch="Saying 10 or 50. Response: “Fold it. Where is the fold?”"),
    _gd(intro="In this problem we read the number at the arrow.", point="Read a 0 to 100 line in 10s.", say="“Count the marks in 10s.”", ell="Choral count: 10, 20, 30.",
        tier2="Write the 10s under the marks.", watch="Writing 3. Response: “Each jump is 10. Count in 10s.”",
        stuck="Gate: if students cannot say what each interval is worth, label a 0 to 100 line together first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we estimate where 45 goes.", point="Place a number exactly halfway between two 10s.", say="“45 is between 40 and 50. 5 is half of 10.”", student="“45 is halfway between 40 and 50.”",
        ell="Point to 40, then 50, then the middle.", tier2="Mark the halfway point in red first.",
        watch="Arrow on 40 or 50. Response: “45 is between the marks. Show me about where.”"),
    _gd(intro="In this problem we estimate the number at the arrow.", point="Estimate the value at an arrow.", say="“Before or past halfway? Closer to 50 or 60?”", student="“It is between 50 and 60. It is about 58.”",
        ell="Frame: “It is between ___ and ___.”", tier2="Forced choice: “Is it 52 or 58?”",
        watch="Saying 50 or 60 only. Response: “It is between the marks. About what number?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we choose the better estimate: 28 or 22.", point="Choose the better estimate.", say="“Is the arrow closer to 20 or to 30?”", student="“Alex is correct. The arrow is closer to 30.”",
        ell="Frame: “___ is correct because it is closer to ___.”", tier2="Mark halfway (25) in red.",
        watch="Choosing Dora because 22 has a 2. Response: “Where is 22? Where is the arrow?”"),
    _gd(intro="In this problem we draw arrows for 43, 97 and 61.", point="Place several numbers, words too.", say="“Which two 10s? Closer to which?”", student="“97 is very close to 100.”",
        ell="Read “sixty-one” and write 61 together.", tier2="Do one number at a time.",
        watch="All three arrows on marks. Response: “Is 43 a 10? Then it sits between the marks.”"),
    _gd(intro="In this problem we estimate on a line from 30 to 40.", point="A short line: read the start and end first.", say="“The line goes from 30 to 40. Where is halfway?”", student="“It is about 35.”",
        ell="Point to 30 and 40; say “start”, “end”.", tier2="Fold a paper strip to find halfway.",
        watch="Saying 50 (reads it as 0 to 100). Response: “Read the start and end.”"),
    _gd(intro="In this problem we check Mo. Mo says the arrow shows 35.", point="Check a claim using the two 10s.", say="“Which two 10s is the arrow between? Can it be 35?”", student="“False. It is about 25.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Point to 20 and 30 first.",
        watch="Saying true. Response: “35 is between 30 and 40. Where is the arrow?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we estimate on a line from 0 to 10.", point="Estimate on a 0 to 10 line.", steps="1. Start 0, end 10. 2. Halfway is 5 (red). 3. The arrow is past 5, close to 10. 4. Write about 8.",
        tell="“Past the red mark means more than 5.”", ell="Frame: “It is about ___.”", tier2="Forced choice: 3 or 8?",
        watch="Writing 80. Response: “The line ends at 10.”"),
    _gd(intro="In this problem we draw arrows for 15, 55 and 95.", point="Place numbers halfway between two 10s.", steps="1. 15 is between 10 and 20. 2. Arrow in the middle. 3. Do the same for 55 and 95.",
        tell="“A 5 in the ones means halfway.”", ell="Frame: “15 is halfway between 10 and 20.”", tier2="Mark the halfway points in red first.",
        watch="Arrow on 50 for 55. Response: “55 is past 50. It is between 50 and 60.”"),
    _gd(intro="In this problem we find which 10 a number is closer to.", point="Closer to: use the red halfway mark.", steps="1. Find 38 on the top line. 2. Is it past the red 35? 3. Then it is closer to 40. 4. Do the same for 62.",
        tell="“Past halfway: closer to the end. Before halfway: closer to the start.”", ell="Frame: “38 is closer to ___.”", tier2="Count the jumps to each end.",
        watch="Writing 30 for 38. Response: “38 to 40 is 2 jumps. 38 to 30 is 8 jumps. Which is closer?”"),
    _gd(intro="In this problem we estimate the number at the arrow.", point="★★ Estimate with fewer labels.", steps="1. Count the 10s from 0: 10, 20, 30, 40. 2. The arrow is between 30 and 40. 3. Before halfway, so closer to 30. 4. Write about 33.",
        tell="“Count in 10s along the marks first.”", ell="Frame: “It is between ___ and ___. It is about ___.”", tier2="Write the 10s under the marks.",
        watch="Writing 3. Response: “Each mark is 10. Count in 10s.”"),
    _gd(intro="In this problem we match 36, 63 and 84 to the letters.", point="★★ Match numbers to estimates.", steps="1. 36: between 30 and 40. 2. 63: between 60 and 70. 3. 84: between 80 and 90. 4. Match each to its letter.",
        tell="“36 and 63 use the same digits. Look at the tens.”", ell="Read each number aloud with its tens: “36, 3 tens.”", tier2="Write the 10s under the marks.",
        watch="Swapping 36 and 63. Response: “How many tens in 63?”"),
    _gd(intro="In this problem we draw arrows for 23, 31 and 98.", point="★★ Place numbers and words.", steps="1. Write thirty-one as 31. 2. For each number find the two 10s. 3. Decide closer to which. 4. Draw the arrow.",
        tell="“Count the 10s along the line first.”", ell="Read the words aloud together.", tier2="Write the 10s under the marks.",
        watch="Arrow for 98 on 90. Response: “98 is very close to 100.”"),
    _gd(intro="In this problem we find numbers under the paint.", point="★★★ Reason about a hidden number.", steps="1. The paint starts after 40. 2. It ends before 60. 3. The number is between 40 and 60. 4. Write 2 numbers.",
        tell="“Any number under the paint works.”", ell="Frame: “It could be ___.”", tier2="Count in 10s to the paint first.",
        watch="Writing 40 or 70. Response: “Is 70 under the paint?”", reveals="Uses the 10s around a region. Skip if overloaded."),
    _gd(intro="In this problem we check Ron and Ben. They estimate 57.", point="★★★ Two close estimates can both be correct.", steps="1. 57 is between 50 and 60. 2. It is past halfway. 3. Ron and Ben are both past halfway. 4. Both are good.",
        tell="“An estimate does not have to be exact.”", ell="Frame: “Yes, because both are between ___ and ___.”", tier2="Mark 55 in red on both lines.",
        watch="Saying only one can be right. Response: “Is either arrow far from 57?”", reveals="Accepts a range. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw an arrow for 65.", point="Place a number using halfway.", reveals="65 drawn about halfway between 60 and 70.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Arrow on 60 or 70. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we estimate the number at the arrow.", point="Estimate the value at an arrow.", reveals="About 42; accept 41 to 43.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 40 or 4. Note it for the warm-up tomorrow."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q='<p class="big">10 − 6 =</p>', a="4", slide="10 − 6 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Count the corners.<div class="vis">{shape_row(["square"], s=90)}</div><p class="frame">{BOX} corners</p>', a="4",
         slide="How many corners does a square have?", strand="Shape", when="last term", calc=False),
    dict(q=f'What number is the arrow pointing to?<div class="vis">{nl(60, 70, 10, arrows=[(64, "")], W=440, fs=20)}</div><p class="frame">It is {BOX}</p>', a="64",
         slide="60 to 70 in 1s. What number is the arrow pointing to?", strand="Number line", when="last week", calc=False),
    dict(q=f'How much money?{coins_svg([10, 10, 5, 1], grade="Grade 1")}<p class="frame">{BOX} dh</p>', a="26 dh", slide="How much money? 10 dh, 10 dh, 5 dh, 1 dh.",
         strand="Money", when="last month", calc=False),
]
for k in ("ido", "wedo", "youdo"):        # 0 to 100 lines need the whole width of the page
    for p in L[k]:
        if ">100<" in p.get("svg", ""):
            p["wide"] = True
L["student_intro"] = "In this lesson we will estimate where numbers go on a number line."
