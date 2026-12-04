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
    warm_domains=["Place value", "Length", "Subtract", "Time"],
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
        dict(prompt="Amir says: “The arrow is on 28.” Noor says: “The arrow is on 22.” Who is right? Circle the name.", svg=nl(0, 100, 10, arrows=[(28, "")], **T),
             work=choices(["Amir", "Noor"]) + eq("The arrow is closer to {S}."), a="Amir. The arrow is past halfway, closer to 30.",
             notes="ASK: 'Which two 10s? Is it before or past halfway?' Partners decide, then share: 'It is closer to 30, so 28 is a better estimate.'"),
        dict(prompt="Draw arrows to estimate 43, 97 and sixty-one.", svg=nl(0, 100, 10, room=58, draw=True, **T),
             a="43: just past 40. 97: close to 100. 61: just past 60.",
             notes="Write 61 for sixty-one first. For each: 'Which two 10s? Closer to which?' Partners compare arrows: 'Both close? Both fine.'"),
        dict(prompt="Estimate the number the arrow points to.", svg=nl(30, 40, 1, arrows=[(35, None)], **W), work=eq("It is about {B}."),
             a="About 35 (halfway between 30 and 40).",
             notes="SAY: 'This line is only 30 to 40.' ASK: 'Where is halfway between 30 and 40?' (35). 'The arrow is in the middle.' Watch for 50: 'Read the start and end first.'"),
        dict(prompt="Hamad says: “The arrow shows 35.” Circle True or False.", svg=nl(0, 100, 10, arrows=[(25, "")], **T),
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
        dict(stars=3, prompt="Salma spills paint on the number line. The paint covers a number. What can the number be?", svg=paint_line(),
             work=eq("It could be {B} or {B}."), a="Any 2 numbers between 40 and 60, e.g. 45 and 52."),
        dict(stars=3, prompt="Rami and Omar estimate where 57 goes. Are both arrows good estimates? Circle Yes or No. Then write why.",
             svg=svg.stack(nl(0, 100, 10, arrows=[(56, "Rami")], abw=64, **T), nl(0, 100, 10, arrows=[(58, "Omar")], abw=64, **T), gap=14),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), shape (last term), time (last week), tens and ones (last month).</p>""",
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
<h4>Skip if overloaded</h4><p>Protect: between two 10s, halfway, closer to. Leave Rami and Omar and the paint until placing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>65: halfway between 60 and 70. Shows: places using halfway.</li><li>The arrow is about 42. Shows: estimates a value; accept 41 to 43.</li></ul>
<h4>Show call</h4><p>Show an arrow halfway between 70 and 80 on a 0 to 100 line. “Sam says it shows 85. True or false? How do you know?” (False, about 75.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is between ___ and ___. It is closer to ___.” “It is about ___.”</p><h4>Support</h4><p>A long 0 to 100 line and a 100 square on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, rods and a number line.")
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
    _gd(intro="In this problem we choose the better estimate: 28 or 22.", point="Choose the better estimate.", say="“Is the arrow closer to 20 or to 30?”", student="“Amir is correct. The arrow is closer to 30.”",
        ell="Frame: “___ is correct because it is closer to ___.”", tier2="Mark halfway (25) in red.",
        watch="Choosing Noor because 22 has a 2. Response: “Where is 22? Where is the arrow?”"),
    _gd(intro="In this problem we draw arrows for 43, 97 and 61.", point="Place several numbers, words too.", say="“Which two 10s? Closer to which?”", student="“97 is very close to 100.”",
        ell="Read “sixty-one” and write 61 together.", tier2="Do one number at a time.",
        watch="All three arrows on marks. Response: “Is 43 a 10? Then it sits between the marks.”"),
    _gd(intro="In this problem we estimate on a line from 30 to 40.", point="A short line: read the start and end first.", say="“The line goes from 30 to 40. Where is halfway?”", student="“It is about 35.”",
        ell="Point to 30 and 40; say “start”, “end”.", tier2="Fold a paper strip to find halfway.",
        watch="Saying 50 (reads it as 0 to 100). Response: “Read the start and end.”"),
    _gd(intro="In this problem we check Hamad. Hamad says the arrow shows 35.", point="Check a claim using the two 10s.", say="“Which two 10s is the arrow between? Can it be 35?”", student="“False. It is about 25.”",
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
    _gd(intro="In this problem we check Rami and Omar. They estimate 57.", point="★★★ Two close estimates can both be correct.", steps="1. 57 is between 50 and 60. 2. It is past halfway. 3. Rami and Omar are both past halfway. 4. Both are good.",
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
    dict(q=f'What time is it? <div class="vis">{clock(7, 30, r=50)}</div>{choices(["half past 7", "half past 6"])}', a="half past 7",
         slide="What time is it? Half past 7 or half past 6?", strand="Time", when="last week", calc=False),
    dict(q=f'Count the tens and ones.{svg.base10(2, 6)}<p class="frame">{BOX}</p>', a="26", slide="Count the tens and ones: 2 tens and 6 ones.",
         strand="Place value", when="last month", calc=False),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]
for k in ("ido", "wedo", "youdo"):        # 0 to 100 lines need the whole width of the page
    for p in L[k]:
        if ">100<" in p.get("svg", ""):
            p["wide"] = True
L["student_intro"] = "In this lesson we will estimate where numbers go on a number line."

# 26 Nov (Tim): tools pre-loaded with each problem's line and numbers, a visual / concrete support card on every problem,
# and teacher wording + tools for each warm-up box.
def NLT(a=0, b=100, step=10, marks=(), q=None, labels="all"):
    """number line tool: the problem's line; marks shown, q = a value hidden as a "?" box."""
    m = list(marks) + ([{"at": q, "show": "?"}] if q is not None else [])
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels, "marks": m}


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def EST(n, lo, hi, place=True):
    """support card: place or read n between the 10s lo and hi."""
    mid = (lo + hi) // 2
    side = "halfway" if n == mid else ("past halfway, closer to " + str(hi)) if n > mid else ("before halfway, closer to " + str(lo))
    return S([f"Lay a 1 m paper strip as a 0 to 100 line. Put ten rods along it: 10, 20, 30 ...",
              f"Put one finger on {lo} and one on {hi}.", f"Fold that part in half: the fold is {mid}.",
              f"{n} is {side}. " + ("Put a peg there." if place else "Check where the arrow is.")],
             [f"Draw the jump from {lo} to {hi}.", f"Mark {mid} in red in the middle.", f"Draw the arrow {side}."],
             f"“{n} is between {lo} and {hi}. It is {side}.”", [NLT(lo, hi, 1, [mid], q=n), {"k": "hundred", "shade": [lo, n, hi]}])


TOOLS = {
    "prereq": [[NLT(0, 10, 1, [9])], [NLT(0, 10, 1, q=5, labels="ends")], [NLT(0, 100, 10, q=30, labels=[0, 50, 100])]],
    "ido": [[NLT(0, 100, 10, [45]), NLT(40, 50, 1, [45])], [NLT(0, 100, 10, q=58), NLT(50, 60, 1, [55], q=58)]],
    "wedo": [[NLT(0, 100, 10, [22, 28]), NLT(20, 30, 1, [25])], [NLT(0, 100, 10, [43, 61, 97])], [NLT(30, 40, 1, q=35)], [NLT(0, 100, 10, [35], q=25)]],
    "youdo": [[NLT(0, 10, 1, [5], q=8)], [NLT(0, 100, 10, [15, 55, 95])], [NLT(30, 40, 1, [35, 38]), NLT(60, 70, 1, [62, 65])], [NLT(0, 100, 10, q=33, labels=[0, 50, 100])],
              [NLT(0, 100, 10, [36, 63, 84], labels=[0, 50, 100])], [NLT(0, 100, 10, [23, 31, 98], labels=[0, 50, 100])], [NLT(0, 100, 10, [40, 60])], [NLT(50, 60, 1, [55, 56, 57, 58])]],
    "exit": [[NLT(0, 100, 10, [65])], [NLT(0, 100, 10, q=42)]],
}
SUP = {
    "prereq": [
        S(["Make a 0 to 10 line with 10 cubes in a row.", "Put a finger on 9.", "Count the cubes to 10: 1. Count back to 0: 9."], ["Draw the jumps from 9 to 10 and from 9 to 0.", "The shorter jump is closer."],
          "“1 jump to 10, 9 jumps to 0. 9 is closer to 10.”", [NLT(0, 10, 1, [9])]),
        S(["Make a tower of 10 cubes.", "Break it into 2 equal towers: 5 and 5.", "The break is halfway: 5."], ["Fold a 0 to 10 paper strip in half.", "Write 5 on the fold."],
          "“Halfway is the middle: 5 jumps from each end.”", [NLT(0, 10, 1, q=5, labels="ends")]),
        S(["Lay 10 ten rods in a line.", "Count in 10s to the arrow: 10, 20, 30."], ["Write the 10s under the marks.", "Read the number at the arrow."],
          "“Each mark is 10 more. Count in 10s.”", [NLT(0, 100, 10, q=30, labels=[0, 50, 100]), {"k": "bundles", "tens": 3, "ones": 0}]),
    ],
    "ido": [EST(45, 40, 50), EST(58, 50, 60, False)],
    "wedo": [EST(28, 20, 30, False),
             S(["Write 61 for sixty-one.", "For each number build it with rods and cubes: 4 rods 3 cubes, 9 rods 7 cubes, 6 rods 1 cube.", "The rods say which 10 to start at."],
               ["Mark each pair of 10s on the line.", "Draw the arrow just past 40, near 100, just past 60."], "“The tens tell us where to look. The ones tell us how far.”",
               [NLT(0, 100, 10, [43, 61, 97]), {"k": "bundles", "tens": 4, "ones": 3}]),
             S(["Make a line of 10 cubes. Write 30 at the start and 40 at the end.", "Break it into 2 equal halves.", "The middle is 35."], ["Read the start and the end first.", "Mark the middle: 35."],
               "“This line starts at 30, not 0. Halfway between 30 and 40 is 35.”", [NLT(30, 40, 1, q=35)]),
             EST(25, 20, 30, False)],
    "youdo": [
        S(["Make a line of 10 cubes. Put a red cube at 5.", "The arrow is past the red cube, near the end."], ["Count the jumps from the arrow to 10: about 2.", "10 − 2 = 8."],
          "“Past halfway means more than 5.”", [NLT(0, 10, 1, [5], q=8)]),
        EST(55, 50, 60),
        S(["Make 30 to 40 with 10 cubes; red cube at 35.", "38 is past the red cube: closer to 40.", "Do the same for 62: before 65, closer to 60."], ["Count the jumps to each end.", "The fewer jumps win."],
          "“Past halfway: closer to the end. Before halfway: closer to the start.”", [NLT(30, 40, 1, [35, 38]), NLT(60, 70, 1, [62, 65])]),
        EST(33, 30, 40, False),
        S(["Build 36 and 63 with rods: 3 rods and 6 rods.", "The rods say which 10s: 30s or 60s.", "84: 8 rods, between 80 and 90."], ["Write the 10s under the marks.", "Match each letter to the 10s it sits between."],
          "“36 and 63 have the same digits but different tens.”", [NLT(0, 100, 10, [36, 63, 84], labels=[0, 50, 100])]),
        EST(23, 20, 30),
        S(["Cover part of a 0 to 100 strip with a sticky note.", "Read the 10s on each side of the note: 40 and 60.", "Any number between them is under the note."], ["Shade the part under the paint.", "Write 2 numbers in that part."],
          "“The paint covers 40 to 60. Any number there works.”", [NLT(0, 100, 10, [40, 60])]),
        S(["Put 2 pegs on a 50 to 60 strip, at 56 and 58.", "Find 57: between the pegs.", "Both pegs are close to 57."], ["Draw 50 to 60. Mark 55 in red.", "Draw both arrows just past the red mark."],
          "“An estimate is a careful guess. Close is good.”", [NLT(50, 60, 1, [55, 56, 57, 58])]),
    ],
    "exit": [EST(65, 60, 70), EST(42, 40, 50, False)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]) == len(TOOLS[sec]), sec
    for p, t, c in zip(L[sec], TOOLS[sec], SUP[sec]): p["guide"] = _gd(tools=t) + p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we take 6 from 10.", steps=["Start at 10.", "Count back 6.", "Write 4."], point="10 take away 6 is 4, because 6 and 4 make 10.",
        ell="Frame: “10 − 6 = 4.”", tier2="Show 10 fingers; fold down 6.", watch="Writing 5. Response: “Say the numbers you jump to.”", tools=[{"k": "tenframe", "count": 10}],
        support=dict(concrete=["Fill a ten frame with 10 counters.", "Take away 6.", "Count what is left: 4."], visual=["Draw 10 dots. Cross out 6.", "Count the rest."],
                     say="“6 and 4 make 10, so 10 take away 6 is 4.”", tools=[{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 4, "−6"]]}])),
    _gd(intro="In this box we count the corners of a square.", steps=["Put a finger on 1 corner.", "Go round: 1, 2, 3, 4.", "Write 4."], point="A corner (vertex) is where 2 sides meet; a square has 4.",
        ell="Frame: “A square has 4 corners.”", tier2="Put a sticker on each corner of a square tile.", watch="Counting a corner twice. Response: “Stop at your start.”",
        tools=[{"k": "shapes2d", "shape": "square", "show": ["vertices"]}],
        support=dict(concrete=["Hold a square tile.", "Put a counter on each corner.", "Count the counters: 4."], visual=["Draw a dot on each corner of the square.", "Count the dots."],
                     say="“2 sides meet at each corner.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["vertices"]}])),
    _gd(intro="In this box we read half past 7.", steps=["The long hand points to 6: half past.", "The short hand is past 7.", "Circle half past 7."], point="At half past, the long hand has gone half way round, and the short hand is half way to the next hour.",
        ell="Frame: “It is half past 7.”", tier2="Use a geared clock.", watch="Circling half past 6. Response: “Which number has the short hand just passed?”",
        tools=[{"k": "clock", "time": "7:30"}],
        support=dict(concrete=["Set a geared clock to 7 o'clock.", "Turn the long hand half way round to 6.", "The short hand moves half way to 8."],
                     visual=["Draw a clock. Shade the half the long hand went round."], say="“Half past 7: half an hour after 7 o'clock.”", tools=[{"k": "clock", "time": "7:00", "to": "7:30"}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "Count on the ones to 26.", "Write 26."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 6 ones is 26.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 6}],
        support=dict(concrete=["Take 2 ten rods and 6 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 2 sticks and 6 dots.", "Count 10, 20, then the dots."],
                     say="“2 tens and 6 ones is 26.”", tools=[{"k": "bundles", "tens": 2, "ones": 6}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 4, "−6"]]}, {"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}],
        [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "timeline", "start": "7:00", "end": "7:30", "ticks": 30}],
        [{"k": "bundles", "tens": 2, "ones": 6}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 26}],
    ],
    "prereq": [
        [{"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 9}],
        [{"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "marks": [{"at": 5, "show": "?"}]}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 30}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 30, "show": "?"}]}, {"k": "hundred", "end": 100, "shade": [30]}],
    ],
    "ido": [
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 45}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [45]}, {"k": "hundred", "shade": [40, 45, 50]}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 58}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 58, "show": "?"}]}, {"k": "hundred", "shade": [50, 58, 60]}],
    ],
    "wedo": [
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 22}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [22, 28]}, {"k": "hundred", "shade": [20, 28, 30]}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 43}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [43, 61, 97]}, {"k": "hundred", "end": 100, "shade": [43]}],
        [{"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 35}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [{"at": 35, "show": "?"}]}, {"k": "numbertrack", "from": 30, "to": 40}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 35}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [35, {"at": 25, "show": "?"}]}, {"k": "hundred", "shade": [20, 25, 30]}],
    ],
    "youdo": [
        [{"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5, {"at": 8, "show": "?"}]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 15}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [15, 55, 95]}, {"k": "hundred", "shade": [50, 55, 60]}],
        [{"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 35}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [35, 38]}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 35}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 33}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 33, "show": "?"}]}, {"k": "hundred", "shade": [30, 33, 40]}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 36}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [36, 63, 84]}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 23}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [23, 31, 98]}, {"k": "hundred", "shade": [20, 23, 30]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [40, 60]}, {"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 40}],
        [{"k": "estimateline", "from": 50, "to": 60, "half": True, "ticks": "none", "n": 55}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55, 56, 57, 58]}, {"k": "numbertrack", "from": 50, "to": 60, "marker": 55}],
    ],
    "exit": [
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 65}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [65]}, {"k": "hundred", "shade": [60, 65, 70]}],
        [{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 42}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 42, "show": "?"}]}, {"k": "hundred", "shade": [40, 42, 50]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "shapes2d", "shape": "square", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["vertices"]}),
        ({"k": "clock", "time": "7:00", "to": "7:30"}, {"k": "clock", "time": "7:30"}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 9}),
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "marks": [{"at": 5, "show": "?"}]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 30, "show": "?"}]}, {"k": "bundles", "tens": 3, "ones": 0}),
    ],
    "ido": [
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, {"at": 45, "show": "?"}]}, {"k": "hundred", "shade": [40, 45, 50]}),
        ({"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55, {"at": 58, "show": "?"}]}, {"k": "hundred", "shade": [50, 58, 60]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [25, {"at": 28, "show": "?"}]}, {"k": "hundred", "shade": [20, 28, 30]}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [43, 61, 97]}),
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [{"at": 35, "show": "?"}]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 35}),
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [25, {"at": 25, "show": "?"}]}, {"k": "hundred", "shade": [20, 25, 30]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5, {"at": 8, "show": "?"}]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}),
        ({"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55, {"at": 55, "show": "?"}]}, {"k": "hundred", "shade": [50, 55, 60]}),
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [35, 38]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "all", "marks": [62, 65]}),
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [35, {"at": 33, "show": "?"}]}, {"k": "hundred", "shade": [30, 33, 40]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [36, 63, 84]}, {"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 36}),
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [25, {"at": 23, "show": "?"}]}, {"k": "hundred", "shade": [20, 23, 30]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [40, 60]}, {"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": 40}),
        ({"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55, 56, 57, 58]}, {"k": "estimateline", "from": 50, "to": 60, "half": True, "ticks": "none", "n": 55}),
    ],
    "exit": [
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "all", "marks": [65, {"at": 65, "show": "?"}]}, {"k": "hundred", "shade": [60, 65, 70]}),
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, {"at": 42, "show": "?"}]}, {"k": "hundred", "shade": [40, 42, 50]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 6 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['vertices']}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["7 o'clock", 'half past 7', "8 o'clock"], answer='half past 7', correct_when='Points to or taps half past 7: half past 7', tool={'k': 'clock', 'time': '7:30'}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'bundles', 'tens': 2, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[0, 10], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'ends', 'marks': [{'at': 5, 'show': '?'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [{'at': 30, 'show': '?'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '45 is between ___ and ....', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '45 is between 40 and ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 40 and 50 (or holds up the cards): Halfway between 40 and 50.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [45]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'It is between ___ and ....', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'It is between 50 and ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'It is about ___.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}], correct_when='Says Between 50 and 60. About 58 (57, 58 or 59). (or holds up the cards): Between 50 and 60. About 58 (57, 58 ...', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 58, 'show': '?'}]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Amir', 'Noor'], answer='Amir', correct_when='Points to or taps Amir: Amir. The arrow is past halfway, closer to 30.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [22, 28]}),
        dict(mode='build', prompt='Use a counter on the number line to show arrows to estimate 43, 97 and sixty-one.', correct_when='Builds it: 43: just past 40. 97: close to 100. 61: just past 60.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [43, 61, 97]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[34, 35, 36], answer=35, correct_when='Points to or taps 35: About 35 (halfway between 30 and 40).', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'all', 'marks': [{'at': 35, 'show': '?'}]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is halfway between 20 and 30, about 25.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [35, {'at': 25, 'show': '?'}]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: About 8 (7, 8 or 9).', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [5, {'at': 8, 'show': '?'}]}),
        dict(mode='build', prompt='Use a counter on the number line to show arrows to estimate 15, 55 and 95.', correct_when='Builds it: 15: halfway between 10 and 20. 55: halfway between 50 and 60. 95: halfway between 90 and 100.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [15, 55, 95]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '38 is closer to ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '62 is closer to ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 40 and 60 (or holds up the cards): 40 · 60', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'all', 'marks': [35, 38]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'It is between ___ and ....', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'It is between 30 and ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'It is about ___.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}], correct_when='Says 30, 40, 33, 31 and 34 (or holds up the cards): Between 30 and 40. About 33 (31 to 34).', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [{'at': 33, 'show': '?'}]}),
        dict(mode='match', prompt='Match each name to its shape.', pairs=[['is', 'C'], ['is', 'A'], ['is', 'B']], correct_when='Matches: 36 is C · 63 is A · 84 is B', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [36, 63, 84]}),
        dict(mode='build', prompt='Use a counter on the number line to show arrows to estimate 23, thirty-one and 98.', correct_when='Builds it: 23: just past 20. 31: just past 30. 98: very close to 100.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [23, 31, 98]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='It could be ___ or ___.', correct_when='Says 2, 40, 60, 45 and 52 (or holds up the cards): Any 2 numbers between 40 and 60, e.g. 45 and 52.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [40, 60]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can they both be correct?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Both arrows are just past halfway between 50 and 60. Both are good estimates.', tool={'k': 'numberline', 'from': 50, 'to': 60, 'step': 1, 'labels': 'all', 'marks': [55, 56, 57, 58]}),
    ],
    "exit": [
        dict(mode='build', prompt='Use a counter on the number line to show an arrow to estimate 65.', correct_when='Builds it: Halfway between 60 and 70.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [65]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[41, 42, 43], answer=42, correct_when='Points to or taps 42: About 42 (41 to 43).', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 42, 'show': '?'}]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _est(n):
    """estimate the arrow at n on the 0 to 100 line: best tools, support tools and No writing way."""
    lo = n // 10 * 10
    t = NLT(0, 100, 10, q=n)
    return dict(best=[{"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none", "n": n}, t, {"k": "hundred", "shade": [lo, n, lo + 10]}],
                tools=(NLT(lo, lo + 10, 1, [lo + 5], q=n), {"k": "hundred", "shade": [lo, n, lo + 10]}),
                nopencil=dict(mode='tap', card='number', prompt='Point to the best estimate.', choices=[lo - 5, n, lo + 15], answer=n,
                              correct_when=f'Points to or taps {n} (or a number next to it): about {n}', tool=t))


# decision 7: a partly worked We Do 1 (the I Do 2 type): the two 10s and the closer 10 are found; students write the estimate
add_problem(L, "wedo", dict(wide=True, prompt="Estimate the number the arrow points to.", svg=nl(0, 100, 10, arrows=[(72, "")], **T),
                            work=eq("It is between 70 and 80, closer to 70. It is about {B}."), a="About 72 (71 to 73).",
                            notes="Partly worked: the two 10s and the closer 10 are found. Students write an estimate just past 70."),
            dict(intro="In this problem we finish the last step.", point="The first steps are done: the arrow is between 70 and 80, before halfway, closer to 70. A good estimate is just past 70: about 72.",
                 steps=["Read the done part together: between 70 and 80, closer to 70.", "Halfway is 75. The arrow is before 75.", "It is just past 70: about 72.", "Students write 72 (71, 72 or 73)."],
                 say="“It is between 70 and 80. It is closer to 70. Is it about 72 or about 78?”", student="“It is about 72.”",
                 ell="Frame: “It is about ___.”", tier2="Fold the gap from 70 to 80 in half: the fold is 75.",
                 watch="Writing 78 (closer to 80). Response: “Where is halfway, 75? Is the arrow before it or after it?”",
                 stuck="Reteach the prerequisite: halfway between two 10s. Fold a paper strip from 70 to 80 in half: the fold is 75.",
                 tools=[NLT(0, 100, 10, q=72), NLT(70, 80, 1, [75], q=72)]),
            EST(72, 70, 80, False), at=0, **_est(72))
# decision 7: 3 ★ "Estimate the number the arrow points to." in a row (8 on 0 to 10, new 52, new 87); the arrows to draw follow
for _n, _at in ((52, 1), (87, 2)):
    _lo = _n // 10 * 10
    _side = "before halfway, closer to " + str(_lo) if _n < _lo + 5 else "past halfway, closer to " + str(_lo + 10)
    add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Estimate the number the arrow points to.", svg=nl(0, 100, 10, arrows=[(_n, "")], **T), work=eq(ABOUT),
                                 a=f"Between {_lo} and {_lo + 10}. About {_n} ({_n - 1} to {_n + 1})."),
                dict(intro=f"In this problem we estimate the arrow between {_lo} and {_lo + 10}.", point=f"★ The arrow is {_side}: about {_n}.",
                     steps=[f"Find the two 10s: {_lo} and {_lo + 10}.", f"Halfway is {_lo + 5}.", f"The arrow is {_side}.", f"Write about {_n}."],
                     tell="“Which two 10s? Where is halfway?”", ell="Frame: “It is between ___ and ___. It is about ___.”", tier2="Fold the gap in half to find halfway.",
                     watch=f"Writing {_lo + 10 - (_n - _lo)} (the wrong side of halfway). Response: “Is the arrow before or past halfway?”",
                     stuck=f"Reteach the prerequisite: halfway between two 10s. Fold a paper strip from {_lo} to {_lo + 10} in half: the fold is {_lo + 5}.",
                     tools=[NLT(0, 100, 10, q=_n), NLT(_lo, _lo + 10, 1, [_lo + 5], q=_n)]),
                EST(_n, _lo, _lo + 10, False), at=_at, **_est(_n))
_H = "Reteach the prerequisite: halfway between two 10s. Fold a paper strip from one 10 to the next: the fold is the 5."
_B = "Reteach the prerequisite: the tens digit tells which two 10s. 43 has 4 tens: it is between 40 and 50. Build it with rods."
_C = "Reteach the prerequisite: closer to. Count the jumps to each 10 on a 0 to 10 line: fewer jumps is closer."
fill_teacher(L, {
    "prereq": [(None, _C), (None, _H), (None, "Reteach the prerequisite: count in 10s along a 0 to 100 line, a finger on each mark.")],
    "ido": [(None, _B), (None, _H)],
    "wedo": [(None, None), (None, _C), (None, _B), (None, _H), (None, _B)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _B), (None, _C), (None, _H), (None, _B), (None, _B), (None, _B), (None, _H)],
    "exit": [("“Read it yourself. Which two 10s?”", _B), ("“Read it yourself. Where is halfway?”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Estimate the number the arrow points to." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
