"""Kindergarten · 1 more, 1 less.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 8 teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ten frames with the new counter
in yellow or the taken counter crossed out, base 10, big number tracks and a 1 less | Number | 1 more table."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, choices
from defs._k_w09 import tfn, b10, trk, lmt, ml3, fr, frs, TF
from defs._k_w13 import pw
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, pattern, group
_tfn, _trk = tfn, trk
tfn = lambda *a, **k: _tfn(*a, **k) if k.get("write") else nc(_tfn(*a, **k))
trk = lambda vals, **k: nc(_trk(vals, **k)) if None not in vals else _trk(vals, **k)   # a display track (no blanks) is a picture



MORE = "1 more: {B}"
LESS = "1 less: {B}"

L = dict(
    id="K_1_more_1_less", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "rod", "cube", "hundred"],
    grade="Kindergarten",
    title="1 more, 1 less",
    ican="I can find 1 more and 1 less than a number to 50.",
    ccss="K.CC.B.4",
    wrm="WRM Year 1 · Spring Block 3 · Step 8",
    warm_domains=["Words", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Circle the number <b>seven</b>.{choices([1, 7, 4])}', a="7", slide="Which number is seven: 1, 7 or 4?"),
             high=dict(q=f'Circle the number <b>fifteen</b>.{choices([50, 15, 5])}', a="15", slide="Which number is fifteen: 50, 15 or 5?")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([4, 9])}', a="9", slide="Which is bigger: 4 or 9?"),
             high=dict(q=f'Circle the <b>smaller</b> number.{choices([18, 15])}', a="15", slide="Which is smaller: 18 or 15?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>.<div class="vis">{svg.shapes_row()}</div>', a="the triangle", slide="Circle the triangle."),
             high=dict(q=f'Circle the <b>2</b> triangles.<div class="vis">{wshapes("tri", "square", "tri_thin")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 triangles.")),
        dict(low=dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(200, 110)}</div>', a="the top line", slide="Circle the longer line."),
             high=dict(q=f'Circle the <b>shortest</b> line.<div class="vis">{wlines(150, 200, 90)}</div>', a="the bottom line", slide="Circle the shortest line.")),
    ],
    prereq=[
        dict(q=f'1 more than 12?<div class="vis">{tfn(12, cell=24, frames=2)}</div><p class="big">{SBOX}</p>', a="13", slide="1 more than 12 is ___"),
        dict(q=f'34. How many tens?<div class="vis">{nc(b10(34, s=26, flat=True))}</div><p class="big">{SBOX}</p>', a="3 (3 tens and 4 ones)", slide="34: how many tens?"),
        dict(q=f'What comes after 29?<div class="vis">{trk([27, 28, 29, None], cell=46, h=46, fs=22)}</div>', a="30", slide="What comes after 29?"),
    ],
    intro=dict(
        vocab=[("1 more", "count on 1"), ("1 less", "count back 1"), ("before · after", "1 less · 1 more")],
        svg=trk([33, 34, 35, 36, 37], cell=72, h=66, fs=32, ring=(35,)),
        rule="1 more: step 1 to the right (36). 1 less: step 1 to the left (34).",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="What is 1 more than 35?", svg=tfn(35, cell=30, per=2, add=1), work=fr(MORE), a="1 more than 35 is 36.",
             notes="DO: Count the full frames: 10, 20, 30. Then 31 to 35. Add 1 yellow counter. SAY: '35 and 1 more is 36. 1 more than 35 is 36.'"),
        dict(prompt="What is 1 less than 35?", svg=tfn(35, cell=30, per=2, take=1), work=fr(LESS), a="1 less than 35 is 34.",
             notes="DO: Cross out 1 counter. SAY: 'I take 1 away. 1 less than 35 is 34.' ASK: 'Which digit changed? The ones: 5 to 4. The tens stay 3.'"),
    ],
    wedo=[
        dict(prompt="What is 1 more than 46? Use the track.", svg=trk(list(range(43, 50)), cell=56, h=54, fs=26, ring=(46,)),
             work=fr(MORE), a="47 is 1 more than 46.",
             notes="ASK: 'Where is 46? 1 more is 1 step to the right.' Partners: finger on 46, step 1 right, say: '47 is 1 more than 46.'"),
        dict(prompt="What is 1 less than 39? Use the track.", svg=trk(list(range(35, 42)), cell=56, h=54, fs=26, ring=(39,)),
             work=fr(LESS), a="38 is 1 less than 39.",
             notes="ASK: '1 less is 1 step which way?' (left). Finger on 39, step 1 left. Partners say: '38 is 1 less than 39.'"),
        dict(prompt="What is 1 more than 49?", svg=tfn(49, cell=28, per=2, add=1), work=fr(MORE), a="1 more than 49 is 50.",
             notes="ASK: 'The yellow counter fills the frame. How many full frames now? 5. That is 50.' SAY: 'Here the tens digit changes too: 49, 50.'"),
        dict(prompt="What is 1 less than 20?", svg=tfn(20, cell=28, per=2, take=1), work=fr(LESS), a="1 less than 20 is 19.",
             notes="ASK: 'Is it 29? No! 1 less is smaller.' Count back: 20, 19. SAY: 'Take 1 from a full frame. 1 full ten and 9: 19.'"),
    ],
    youdo=[
        dict(stars=1, prompt="17 counters. Add 1 more. How many now?", svg=tfn(17, cell=32, per=2, add=1), work=fr(MORE), a="1 more than 17 is 18."),
        dict(stars=1, prompt="22 counters. Take 1 away. How many now?", svg=tfn(22, cell=30, per=2, take=1), work=fr(LESS), a="1 less than 22 is 21."),
        dict(stars=1, prompt="What is 1 more and 1 less than 14? Use the track.", svg=trk(list(range(11, 18)), cell=56, h=54, fs=26, ring=(14,)),
             work=fr("1 more: {S} · 1 less: {S}"), a="15 and 13"),
        dict(stars=2, prompt="Fill in the table.", svg=lmt([(None, 45, None)]), a="44 and 46"),
        dict(stars=2, prompt="Write 1 less and 1 more.", svg=ml3(38, s=11), a="37 and 39"),
        dict(stars=2, prompt="Make each number.", work=frs("1 more than 36: {B}", "1 less than 41: {B}"),
             a="37 · 40"),
        dict(stars=3, prompt="Fill in the missing numbers.", svg=trk(list(range(22, 29)), cell=50, h=46, fs=23),
             work=frs("1 more than {B} is 24.", "1 less than {B} is 27."), a="23 · 28"),
        dict(stars=3, prompt="Mariam says: “My number has 3 tens. 1 more than my number has 1 one.” What is Mariam's number?",
             svg=trk(list(range(28, 33)), cell=62, h=56, fs=28), work=choices([29, 30, 31]), a="30. 3 tens, and 1 more is 31."),
    ],
    exit=[
        dict(wide=True, prompt="What is 1 less than 40? Use the track.", svg=trk(list(range(36, 43)), cell=56, h=50, fs=25, ring=(40,)),
             work=fr(LESS), a="39"),
        dict(wide=True, prompt="What is 1 more than 34? Which digit changed?",
             work=fr(MORE) + '<p class="frame">The <span class="pick">tens</span> <span class="pick">ones</span> digit changed.</p>',
             a="35. The ones digit changed."),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 8 · 1 more, 1 less"
L["guide_url"] = "https://drive.google.com/file/d/1KankSyG_R1Ef48N7N13M8g8NN-oL7tpR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1 more counts on one, 1 less counts back one: “1 more than 35 is 36. 1 less than 35 is 34.”</p>
<div class="dnm"><b>Do not miss:</b> add or take a ONE, not a ten. Usually only the ones digit changes, but at a ten the tens digit changes too: 1 more than 29 is 30, 1 less than 40 is 39.</div>
<h4>Key model</h4><p>Ten frames and base 10 (add or take one), then the number track (one step right or left).</p>
<h4>Avoid</h4><p>Mixing 1 more with 10 more. Do not say “just change the ones digit”: it fails at 29 and 40.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: number words, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 more within 20: 1 more than 12 is 13.</li><li>Tens and ones to 50: 34 is 3 tens 4 ones.</li><li>Count on one: after 29 comes 30.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 more and 1 less within 20 is shaky, stay there. Run the instructional assistant pre-teach: make 12 on ten frames, add one (13); make 17, take one (16).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>1 more</b> = count on 1 (after)</li><li><b>1 less</b> = count back 1 (before)</li><li><b>before · after</b>: point left for before, right for after</li></ul>
<h4>Teacher words</h4><ul><li>“How can you find 1 more? 1 less?”</li><li>“Which digit changes? Why?”</li><li>“Is it only ever the ones digit that changes?”</li></ul>
<h4>Routine</h4><p>Make it, add or take one, say it, write it. Keep a 1 less | Number | 1 more board up.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make the number on ten frames or base 10.</li><li>1 more: add one. 1 less: take one.</li><li>Say “1 more than ___ is ___.”</li><li>Ask “Which digit changed?”</li></ol>
<h4>Watch for</h4><ul><li><b>Adds a ten (1 more than 43 is 53):</b> “1 more is ONE cube, not a stick.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Finger on the number. 1 more: step right. 1 less: step left. Partner says the stem.</p>
<h4>Watch for</h4><ul><li><b>1 less than 20 is 29:</b> “Is 29 smaller than 20? Count back: 20, 19.”</li><li><b>1 more than 49 is 40:</b> “The frame is full now. 5 tens: 50.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, base 10 and a 0 to 50 track on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 more or 1 less within a ten with a model, then across a ten (49 to 50, 20 to 19). Leave Mariam's number until the tens change is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1 less than 40 is 39. Shows: 1 less across a ten.</li><li>1 more than 34 is 35, the ones digit changed. Shows: 1 more inside a ten and which digit.</li></ul>
<h4>Show call</h4><p>“48 is 1 more than 47, so 47 is 1 less than 48. True or false?” (True: count on one, then back one.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“1 more than ___ is ___.” “1 less than ___ is ___.”</p><h4>Support</h4><p>Ten frames, counters, base 10 and a number track on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: say the number word together, then find it; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="1 more within 20: add one counter.", say="“12 and 1 more?”", ell="Gesture “more”: add one finger. Frame: “1 more than 12 is 13.”",
        tier2="Put 12 real counters on 2 ten frames, add 1, count on from 12.", watch="Counting all from 1 again. Response: “Start at 12. Say 12, then 13.”"),
    _gd(point="Tens and ones: 34 is 3 tens 4 ones.", say="“How many tens? How many ones?”", ell="Point to a stick: “ten.” Point to a cube: “one.” Students echo.",
        tier2="Give real base 10. Count the sticks: 10, 20, 30. Then the cubes.", watch="Writing 7 (counting sticks and cubes as 7 things). Response: “Each stick is 10.”"),
    _gd(point="Count on one across a ten.", say="“What comes after 29?”", ell="Teach “after” with a right-hand point. Frame: “After 29 comes 30.”",
        tier2="Count along a number track together: 27, 28, 29 ...", watch="Saying 20 or 210. Response: “29, then a new ten: thirty.”",
        stuck="Gate: if 1 more or 1 less within 20 is shaky, run the instructional assistant pre-teach (ten frames, add or take one) first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="1 more is the next number; 1 less is the number before.", ell="Pre-teach 3 words: 1 more, 1 less, before and after. Point right for after, left for before.",
                       student="“1 more than ___ is ___. 1 less than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: show it on ten frames or base 10, then on the track.")
for p, g in zip(L["ido"], [
    _gd(point="1 more: add one counter.", say="“35 and 1 more is 36.”", student="“1 more than 35 is 36.”", ell="Point to the yellow counter: “new, 1 more.” Students echo the stem.",
        tier2="Students add 1 real counter to their own frames.", steps="1. Count the full frames: 10, 20, 30. 2. Count on: 31 to 35. 3. Add 1: 36.",
        watch="Counting all from 1 again. Response: “Count the full frames in tens, then count on.”"),
    _gd(point="1 less: take one counter away.", say="“I take 1 away. 1 less than 35 is 34.”", student="“1 less than 35 is 34.”", ell="Gesture “take away”: lift one finger off.",
        tier2="Students take 1 real counter off.", watch="Saying 36 (adding). Response: “Less means smaller. Count back: 35, 34.”"),
    _gd(point="Base 10: change a ONE, not a ten.", say="“Which digit changes? The ones.”", student="“1 less than 43 is 42. 1 more than 43 is 44.”",
        ell="Teach “ones digit” by pointing to the 3 in 43.", tier2="Students build 43 with real base 10 and move 1 cube.",
        watch="Taking a ten stick (33) or adding one (53). Response: “1 more is one small cube, not a stick.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="On a track, 1 more is 1 step right.", say="“Finger on 46. Step 1 to the right.”", student="“47 is 1 more than 46.”",
        ell="Point right and say “after”. Partners say the stem together.", tier2="Students put a counter on 46 and slide it 1 space.",
        watch="Writing 45 (stepping left). Response: “More goes this way: bigger numbers.”"),
    _gd(point="On a track, 1 less is 1 step left.", say="“1 less is 1 step which way?”", student="“38 is 1 less than 39.”",
        ell="Point left and say “before”.", tier2="Counter on 39, slide it 1 space left.", watch="Writing 40. Response: “Less is the number before.”"),
    _gd(point="At a full ten the tens digit changes: 49, 50.", say="“The yellow counter fills the frame. How many full frames?”", student="“1 more than 49 is 50.”",
        ell="Teach “full”: hands show a full box. Frame: “Now 5 tens are full.”", tier2="Fill the last square with a real counter, then count the full frames.",
        watch="Writing 40 or 410. Response: “Count the full frames: 10, 20, 30, 40, 50.”"),
    _gd(point="1 less than a ten: 20, 19.", say="“Is 1 less than 20 bigger or smaller?”", student="“1 less than 20 is 19.”",
        ell="Count back together slowly: “20, 19.”", tier2="Forced choice: “Is it 29 or 19?” Then count back on a track.",
        watch="Saying 29. Response: “Is 29 smaller than 20? Count back: 20, 19.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="1 more with ten frames.", ell="Frame: “1 more than 17 is 18.” Say it to a partner.", tier2="Put real counters on the frames and add 1.",
        steps="1. Count the full frame: 10. 2. Count on to 17. 3. Add the yellow one: 18.", tell="“Do not count from 1. Start at 10, count on.”",
        watch="Writing 17 (forgetting the new counter). Response: “Count the yellow one too.”"),
    _gd(point="1 less with ten frames.", ell="Frame: “1 less than 22 is 21.”", tier2="Take a real counter off.",
        steps="1. Count: 10, 20, 21, 22. 2. One is crossed out. 3. Count what is left: 21.", tell="“Do not count the crossed-out one.”",
        watch="Writing 23. Response: “Less is smaller. Count back.”"),
    _gd(point="Track: 1 more is right, 1 less is left.", ell="Point right: “after.” Point left: “before.”", tier2="Counter on 14, slide it each way.",
        steps="1. Find 14 (circled). 2. 1 step right: 15. 3. 1 step left: 13.", tell="“More goes right. Less goes left.”",
        watch="Mixing up the two answers. Response: “Which is bigger, 13 or 15? More is bigger.”"),
    _gd(point="★★ Table: 1 less | Number | 1 more.", ell="Read the headings aloud together: “1 less, number, 1 more.”", tier2="Use a 0 to 50 track next to the table.",
        steps="1. Read the middle number. 2. Left box: count back 1. 3. Right box: count on 1.", tell="“The middle number is the start. Left is less, right is more.”",
        watch="Writing 30 and 32 the wrong way round. Response: “Left is 1 less. Which is less?”"),
    _gd(point="★★ Base 10: draw or write 1 less and 1 more.", ell="Frame: “1 less than 38 is 37.”", tier2="Build 38 with real base 10 and move 1 cube.",
        steps="1. Count the sticks: 10, 20, 30. Count the cubes: 38. 2. 1 less: take a cube, 37. 3. 1 more: add a cube, 39.",
        tell="“Change a cube, not a stick.”", watch="Writing 28 or 48. Response: “1 cube, not 1 stick.”"),
    _gd(point="★★ No picture: count on or back one.", ell="Read each line aloud. Students say it before writing.", tier2="Give a 0 to 50 track to step on.",
        steps="1. Read: more or less? 2. More: say the next number. 3. Less: say the number before.", tell="“Look out for 10: the tens digit changes.”",
        watch="1 less than 10 is 19 or 0. Response: “10, back 1: 9.”"),
    _gd(point="★★★ A missing start: step the other way.", ell="Read “1 more than ___ is 24” as “What number has 24 after it?”", tier2="Use the track: find 24 and step back.",
        steps="1. Find the number you know on the track. 2. “1 more than ___ is 24”: step left, 23. 3. “1 less than ___ is 27”: step right, 28.",
        tell="“Start at the number you know. Step the other way.”", watch="Writing 25 for the first one. Response: “Which number has 24 after it?”",
        reveals="Can reverse the step. Skip if overloaded."),
    _gd(point="★★★ Reason with 2 clues.", ell="Read Mariam's words twice. Teach “clue”.", tier2="Forced choice: point to 29, 30, 31 and check each clue.",
        steps="1. Clue 1: 3 tens, so 30s. 2. Clue 2: 1 more has 1 one. 3. 1 more than 30 is 31. Mariam's number is 30.",
        tell="“Check each number with both clues.”", watch="Choosing 31 (it has 1 one). Response: “Is it 1 more than Mariam's number that has 1 one?”",
        reveals="Reasons at the tens change. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="1 more or 1 less across a ten: 29 to 30, 40 to 39.", reveals="30 and 39. Students who write 20, 49 or 41 need tomorrow's pre-teach.",
        ell="Read both lines aloud. Point to the track.", tier2="Read aloud; allow the track.", watch="1 less than 40 is 49. Note it; do not correct during the exit ticket."),
    _gd(point="1 more or 1 less inside a ten: only the ones digit changes.", reveals="35, the ones digit. Shows which digit changes.",
        ell="Point to the tens digit and the ones digit before they start.", tier2="Read aloud; allow real base 10.",
        watch="Circling tens. Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("Count the cars.", group("car", 6, s=48), "{B}"), "6", "Count the cars.", "Counting", "fluency"),
    Wm(wq("What comes next? Draw it.", pattern(["tri", "circle", "tri", "circle"])), "a triangle", "What comes next in the pattern? Draw it.", "Pattern", "last term"),
    Wm(f'Circle the <b>greater</b> number.{choices([6, 9])}', "9", "Circle the greater number: 6 or 9.", "Compare", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=14, lo=10, hi=20, unit=42, fs=26), "{B}"), "14", "What number is the arrow on?", "Number line", "last week"),
]
NT = lambda a, b, m=None: {"k": "numbertrack", "from": a, "to": b, **({"marker": m} if m is not None else {})}
TF = lambda n: {"k": "tenframe", "count": n, "frames": 2}
BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
H = lambda *sh: {"k": "hundred", "window": [1, 50], "shade": list(sh)}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find 1 more than 12.", steps=["Count: 10, 11, 12.", "1 more: count on 1.", "Write 13."], tools=[TF(12)]),
        dict(intro="In this problem we count the tens in 34.", steps=["Count the tens: 10, 20, 30.", "3 tens. The 4 cubes are ones.", "Write 3."], tools=[BU(3, 4)]),
        dict(intro="In this problem we say the number after 29.", steps=["Read 27, 28, 29.", "Count on 1: 30.", "Write 30."], tools=[NT(25, 32, 29)]),
    ],
    "ido": [
        dict(intro="In this problem we add 1 counter to 35.", steps=["Count the full frames: 10, 20, 30.", "Count on: 31 to 35.", "Add 1 counter: 36.", "Write 36."],
             tools=[{"k": "tenframe", "count": 36, "frames": 4}, BU(3, 6)], point="1 more is the next number when we count: adding 1 counter changes the ones from 5 to 6; the 3 tens stay."),
        dict(intro="In this problem we take 1 counter from 35.", steps=["Start at 35.", "Cross out 1 counter.", "Count what is left: 34.", "Write 34."], tools=[BU(3, 4), NT(30, 40, 35)]),
    ],
    "wedo": [
        dict(intro="In this problem we find 1 more than 46 on a track.", steps=["Find 46.", "1 more: 1 step right.", "Write 47."], tools=[NT(43, 49, 46)]),
        dict(intro="In this problem we find 1 less than 39 on a track.", steps=["Find 39.", "1 less: 1 step left.", "Write 38."], tools=[NT(35, 41, 39)]),
        dict(intro="In this problem we find 1 more than 49.", steps=["Count 49.", "Add 1: the frame is full.", "5 full tens: 50.", "Write 50."], tools=[{"k": "tenframe", "count": 50, "frames": 5}, BU(5, 0)],
             point="1 more than 49 fills the last ten frame: 10 ones make a new ten, so the tens digit changes to 5."),
        dict(intro="In this problem we find 1 less than 20.", steps=["Start at 20: 2 full tens.", "Take 1 away.", "1 ten and 9 ones: 19.", "Write 19."], tools=[TF(20), NT(15, 22, 20)]),
    ],
    "youdo": [
        dict(intro="In this problem we add 1 to 17.", tools=[TF(18)]),
        dict(intro="In this problem we take 1 from 22.", tools=[{"k": "tenframe", "count": 22, "frames": 3}]),
        dict(intro="In this problem we find 1 more and 1 less than 14.", tools=[NT(11, 17, 14)]),
        dict(intro="In this problem we fill a 1 less, number, 1 more table.", tools=[NT(43, 47, 45)]),
        dict(intro="In this problem we find 1 less and 1 more than 38.", tools=[BU(3, 8)]),
        dict(intro="In this problem we find 1 more than 36 and 1 less than 41.", steps=["1 more than 36: 37.", "1 less than 41: back past the ten, 40."], tools=[H(36, 37, 40, 41)]),
        dict(intro="In this problem we find the start number.", steps=["1 more than ___ is 24: 1 step left of 24, 23.", "1 less than ___ is 27: 1 step right of 27, 28."], tools=[NT(22, 28)]),
        dict(intro="In this problem we find Mariam's number.", tools=[NT(28, 32)]),
    ],
    "exit": [
        dict(intro="In this problem we find 1 less than 40.", steps=["Find 40 on the track.", "1 less: 1 step left.", "Write 39."], point="1 less than 40 goes back past a ten: 4 tens becomes 3 tens and 9 ones.", reveals="39. Students who write 41 or 30 need tomorrow’s pre-teach.", watch="1 less than 40 is 41 or 30. Note it; do not correct during the exit ticket."),
        dict(intro="In this problem we find 1 more than 34.", steps=["Add 1 cube: 35.", "The ones digit changed: 4 to 5.", "Circle ones."]),
    ],
}, WARM4, "In this lesson we will find 1 more and 1 less than a number. We count on 1 or count back 1.",
   "Touch each car once; say the pattern aloud, “triangle, circle”; find 6 and 9 on a number track; count on from 10 along the line.",
   learn=dict(intro="In this part we learn: 1 more, 1 less, before and after.",
              point="1 more is the number after: count on 1. 1 less is the number before: count back 1. Usually only the ones change."))


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd
from defs._yb18 import gd as _G
# picture fixes (4 Dec): the 34 base-ten picture is drawn flat at s=26 above (rods and cubes big enough to count)


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    if kw:
        kw.update(upd); p["guide"] = _G(**kw)
    else:
        assert set(upd) == {"support"}, upd
        p["guide"] = (p.get("guide") or "") + _lgd(support=upd["support"])


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


BUN = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
NTR = lambda a, b, m=None: {"k": "numbertrack", "from": a, "to": b, **({"marker": m} if m is not None else {})}
TFR = lambda n: {"k": "tenframe", "count": n, "frames": 2}
FIN = lambda n: {"k": "fingers", "n": n}
# the ten frame tool holds at most 20: numbers past 20 open as tens and ones bundles and a number track
_set(L["ido"][0], tools=[BUN(3, 5), NTR(32, 38, 35)])
_set(L["wedo"][2], tools=[BUN(4, 9), NTR(45, 52, 49)])
_set(L["youdo"][0], tools=[TFR(17)])
_set(L["youdo"][1], tools=[BUN(2, 2), NTR(18, 25, 22)])
_set(L["exit"][1], tools=[BUN(3, 4), NTR(31, 37, 34)])


def _more(n, how):    # support card for "1 more than n" (how: "frame", "bundle" or "track")
    t = [TFR(n) if n <= 19 else BUN(n // 10, n % 10), NTR(max(0, n - 3), n + 3, n)]
    return _S([f"Make {n}: {'counters on 2 ten frames' if n <= 19 else f'{n // 10} ten sticks and {n % 10} cubes'}.", f"Add 1 more {'counter' if n <= 19 else 'cube'}.",
               f"Count on from {n}: “{n}, {n + 1}.”", f"Say: “1 more than {n} is {n + 1}.”"],
              [f"Draw {n} as tens (lines) and ones (dots).", "Draw 1 more dot in a new color.", f"On a number track, put a finger on {n}. Step 1 to the right: {n + 1}."],
              f"“1 more is the next number. We add one ONE, so we count on one: {n}, {n + 1}.”", t)


def _less(n):
    t = [TFR(n) if n <= 20 else BUN(n // 10, n % 10), NTR(max(0, n - 3), n + 3, n)]
    tens = "1 counter away." if n <= 20 else ("Swap 1 ten stick for 10 cubes. Take 1 cube away." if n % 10 == 0 else "1 cube away.")
    return _S([f"Make {n}: {'counters on 2 ten frames' if n <= 20 else f'{n // 10} ten sticks and {n % 10} cubes'}.", f"Take {tens}" if not tens.startswith("Swap") else tens,
               f"Count back from {n}: “{n}, {n - 1}.”", f"Say: “1 less than {n} is {n - 1}.”"],
              ([f"Draw {n // 10} full ten frames.", f"Cross out 1 dot: {n // 10 - 1} full frames and 9."] if n % 10 == 0 else [f"Draw {n} as tens and ones dots.", "Cross out 1 one."])
              + [f"On a number track, finger on {n}. Step 1 to the left: {n - 1}."],
              f"“1 less is the number before. We take away one ONE, so we count back one: {n}, {n - 1}.”", t)


for p, s in zip(L["prereq"], [
    _more(12, "frame"),
    _S(["Build 34: 3 ten sticks and 4 cubes.", "Touch each stick: “10, 20, 30.” That is 3 tens.", "The cubes are ones: 4 ones."],
       ["Draw 3 long lines (tens) and 4 dots (ones).", "Ring the long lines and count them: 3."],
       "“Each stick is 10 cubes stuck together. 3 sticks are 3 tens, 30.”", [BUN(3, 4)]),
    _S(["Lay number cards 27, 28, 29 in a line.", "Count on aloud, touching each: “27, 28, 29 ...”", "Show 29 cubes as 2 sticks and 9 cubes; add 1 cube: 10 cubes make a new stick, 3 tens."],
       ["Draw a number track 27 to 30.", "Step 1 to the right from 29: 30."],
       "“After 29 we have 3 full tens. 3 tens is thirty.”", [NTR(26, 32, 29), BUN(2, 9)]),
]): _set(p, support=s)
for p, s in zip(L["ido"], [_more(35, "bundle"), _less(35)]): _set(p, support=s)
for p, s in zip(L["wedo"], [_more(46, "track"), _less(39),
                           _S(["Make 49: 4 ten sticks and 9 cubes.", "Add 1 cube: now 10 cubes.", "Swap the 10 cubes for 1 ten stick: 5 sticks.", "Say: “1 more than 49 is 50.”"],
                              ["Draw 4 full ten frames and one with 9 dots.", "Draw 1 more dot: the frame is full.", "Count the full frames: 10, 20, 30, 40, 50."],
                              "“The 10 ones make a new ten. So the tens digit changes: 49, 50.”", [BUN(4, 9), NTR(46, 52, 49)]),
                           _less(20)]): _set(p, support=s)
for p, s in zip(L["youdo"], [
    _more(17, "frame"), _less(22),
    _S(["Put a counter on 14 on a number track.", "Slide it 1 right: 15 (1 more).", "Back to 14, slide it 1 left: 13 (1 less)."],
       ["Draw 14 dots as 1 ten frame and 4.", "Add a dot: 15. Cross out a dot instead: 13."],
       "“1 more goes up to the next number. 1 less goes back to the number before.”", [NTR(11, 17, 14), TFR(14)]),
    _S(["Build 45: 4 ten sticks and 5 cubes.", "Take 1 cube: 44. Put it back and add 1 cube: 46.", "Write 44 on the left, 46 on the right."],
       ["Draw a number track 43 to 47.", "Ring 45. Step left: 44. Step right: 46."],
       "“The number in the middle stays. Left is 1 less, right is 1 more.”", [BUN(4, 5), NTR(42, 48, 45)]),
    _S(["Build 38: 3 ten sticks and 8 cubes.", "Take 1 cube: 37. Put it back, add 1 cube: 39."],
       ["Draw 3 lines and 8 dots.", "Cross out a dot: 37. Draw an extra dot: 39."],
       "“We change only one cube, so only the ones change: 37, 38, 39.”", [BUN(3, 8), NTR(35, 41, 38)]),
    _S(["Build 36 with sticks and cubes. Add 1 cube: 37.", "Build 41. Take 1 cube: 40, 4 full tens."],
       ["Number track 35 to 42: from 36 step right, from 41 step left."],
       "“1 more counts on one. 1 less counts back one. 41, 40: the ones go back to 0.”", [NTR(34, 42), BUN(4, 1)]),
    _S(["Put a counter on 24 on a number track.", "Which number has 24 after it? Step left: 23.", "Counter on 27. Which number has 27 before it? Step right: 28."],
       ["Draw arrows on the track: 23 → 24 (1 more), 28 → 27 (1 less)."],
       "“If 24 is 1 more, the start is 1 before 24. We go the other way.”", [NTR(22, 28, 24)]),
    _S(["Hold up 3 ten sticks: 30. Add 1 cube: 31.", "31 has 1 one. So Mariam's number is 30.", "Check 29 and 31 the same way."],
       ["Number track 28 to 32: write the number 1 more under each.", "Ring the one with 3 tens whose 1 more has 1 one: 30."],
       "“Check each clue with the cubes. 30 has 3 tens, and 1 more is 31.”", [BUN(3, 0), NTR(28, 32)]),
]): _set(p, support=s)
for p, s in zip(L["exit"], [_less(40), _more(34, "bundle")]): _set(p, support=s)

L["warm4_guides"] = [
    _lgd(intro="In this box we count the cars.", steps=["Touch each car once.", "Say one number for each car.", "The last number is how many: 6.", "Write 6."],
         point="The last number we say tells how many cars there are.", ell="Frame: “There are ___ cars.”", tier2="Give 6 real counters to touch and move as they count.",
         watch="Touching a car twice or skipping one. Response: “Move each one as you count it.”", tools=[{"k": "objects", "kind": "car", "n": 6}],
         support=_S(["Put 6 toy cars or counters in a line.", "Move each one to the side as you count.", "Say the last number: 6."],
                    ["Draw a dot on each car as you count."], "“The last number we say is how many.”", [{"k": "objects", "kind": "car", "n": 6}, {"k": "dotcards", "n": 6, "layout": "line"}])),
    _lgd(intro="In this box we find what comes next in a pattern.", steps=["Say the pattern: triangle, circle, triangle, circle.", "Say what comes next: triangle.", "Draw a triangle."],
         point="A pattern repeats the same part (triangle, circle) again and again.", ell="Frame: “Next is a ___.”", tier2="Build the pattern with real shapes and add the next one.",
         watch="Drawing a circle. Response: “Say it aloud: triangle, circle, triangle, circle ... what next?”", tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 1}],
         support=_S(["Lay out real shapes: triangle, circle, triangle, circle.", "Say the pattern aloud with a clap on each.", "Add the next shape: a triangle."],
                    ["Ring each triangle-circle pair. The next pair starts with a triangle."], "“The pattern repeats triangle, circle. After a circle comes a triangle.”",
                    [{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 1}])),
    _lgd(intro="In this box we find the greater number.", steps=["Make 6 and 9 with cubes.", "Line the towers up.", "The taller tower is greater: 9.", "Circle 9."],
         point="Greater means more. 9 is after 6 when we count, so it is more.", ell="Frame: “___ is greater than ___.”", tier2="Build 2 cube towers, 6 and 9, side by side.",
         watch="Circling 6. Response: “Which tower has more cubes?”", tools=[{"k": "compare", "a": 6, "b": 9}],
         support=_S(["Build a tower of 6 cubes and a tower of 9 cubes.", "Stand them side by side.", "The taller tower has more: 9 is greater."],
                    ["Find 6 and 9 on a number track. The one further right is greater."], "“9 comes after 6 when we count, so 9 is more.”",
                    [{"k": "compare", "a": 6, "b": 9}, NTR(0, 10)])),
    _lgd(intro="In this box we read the number the arrow is on.", steps=["Start at 10.", "Count each mark: 11, 12, 13, 14.", "The arrow is on 14.", "Write 14."],
         point="Each mark is the next number, so we count on from 10.", ell="Frame: “The arrow is on ___.”", tier2="Touch each mark with a finger as you count.",
         watch="Counting from 1, or writing 13. Response: “Start at 10. Touch each mark.”", tools=[{"k": "numberline", "from": 10, "to": 20, "marks": [14]}],
         support=_S(["Lay a number track 10 to 20 on the table.", "Walk a counter from 10, one box at a time, to 14."],
                    ["Point to each mark on the line and say its number up to the arrow."], "“Each mark is 1 more. 10, 11, 12, 13, 14.”",
                    [{"k": "numberline", "from": 10, "to": 20, "marks": [14]}, NTR(10, 20, 14)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "car", "n": 6}, {"k": "countmat", "n": 6, "kind": "car", "layout": "scatter"}, {"k": "tenframe", "count": 6}],
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 1}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "cube", "towers": [6, 9, 6]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6, 9, 6]}, {"k": "compare", "a": 6, "b": 9}],
        [{"k": "numberline", "from": 10, "to": 20, "marks": [14]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 9, "to": 16, "hide": [13], "marker": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 34, "frames": 4}],
        [{"k": "numbertrack", "from": 25, "to": 32, "marker": 29}, {"k": "numberline", "from": 25, "to": 32, "labels": "all", "marks": [29]}, {"k": "numcards", "from": 25, "to": 32}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "numbertrack", "from": 32, "to": 39, "hide": [36], "marker": 35}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "numbertrack", "from": 31, "to": 38, "hide": [34], "marker": 35}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
    ],
    "wedo": [
        [{"k": "numbertrack", "from": 43, "to": 50, "hide": [47], "marker": 46}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 6}],
        [{"k": "numbertrack", "from": 35, "to": 42, "hide": [38], "marker": 39}, {"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 9}],
        [{"k": "bundles", "tens": 4, "ones": 9}, {"k": "numbertrack", "from": 46, "to": 53, "hide": [50], "marker": 49}, {"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 17, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 17}, {"k": "cube", "n": 17}],
        [{"k": "bundles", "tens": 2, "ones": 2}, {"k": "base10", "a": 22, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 22, "frames": 3}],
        [{"k": "numbertrack", "from": 10, "to": 17, "hide": [13], "marker": 14}, {"k": "tenframe", "count": 14, "frames": 2}, {"k": "numberline", "from": 11, "to": 17, "labels": "all", "marks": [14]}],
        [{"k": "numbertrack", "from": 43, "to": 47, "marker": 45}, {"k": "numberline", "from": 43, "to": 47, "labels": "all", "marks": [45]}, {"k": "numcards", "from": 43, "to": 47}],
        [{"k": "bundles", "tens": 3, "ones": 8}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 38, "frames": 4}],
        [{"k": "hundred", "window": [1, 50], "shade": [36, 37, 40, 41]}, {"k": "numbertrack", "from": 33, "to": 40, "hide": [37], "marker": 36}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numbertrack", "from": 22, "to": 28}, {"k": "numberline", "from": 22, "to": 28, "labels": "all"}, {"k": "numcards", "from": 22, "to": 28}],
        [{"k": "numbertrack", "from": 28, "to": 32}, {"k": "numberline", "from": 28, "to": 32, "labels": "all"}, {"k": "numcards", "from": 28, "to": 32}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 36, "to": 43, "hide": [39], "marker": 40}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "numbertrack", "from": 31, "to": 38, "hide": [35], "marker": 34}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 6, "kind": "car", "layout": "line"}, {"k": "objects", "kind": "car", "n": 6}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 1}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 6, "to": 9}),
        ({"k": "numbertrack", "from": 10, "to": 20}, {"k": "numberline", "from": 10, "to": 20, "marks": [14]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 9, "to": 16, "hide": [13], "marker": 12}),
        ({"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "numbertrack", "from": 27, "to": 30}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 3, "ones": 5}, {"k": "numbertrack", "from": 32, "to": 39, "hide": [36], "marker": 35}),
        ({"k": "bundles", "tens": 3, "ones": 4}, {"k": "numbertrack", "from": 31, "to": 38, "hide": [34], "marker": 35}),
    ],
    "wedo": [
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 43, "to": 50, "hide": [47], "marker": 46}),
        ({"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 35, "to": 42, "hide": [38], "marker": 39}),
        ({"k": "bundles", "tens": 4, "ones": 9}, {"k": "tenframe", "count": 49, "frames": 5}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "numbertrack", "from": 14, "to": 20, "marker": 17}),
        ({"k": "bundles", "tens": 2, "ones": 2}, {"k": "numbertrack", "from": 18, "to": 25, "marker": 22}),
        ({"k": "numbertrack", "from": 10, "to": 17, "hide": [13], "marker": 14}, {"k": "tenframe", "count": 14, "frames": 2}),
        ({"k": "bundles", "tens": 4, "ones": 5}, {"k": "numbertrack", "from": 43, "to": 47, "marker": 45}),
        ({"k": "bundles", "tens": 3, "ones": 8}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 35, "to": 42}),
        ({"k": "numbertrack", "from": 22, "to": 28}, {"k": "numbertrack", "from": 1, "to": 28}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "numbertrack", "from": 28, "to": 32}),
    ],
    "exit": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 40, "frames": 4}),
        ({"k": "bundles", "tens": 3, "ones": 4}, {"k": "numbertrack", "from": 31, "to": 38, "hide": [35], "marker": 34}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cars with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'objects', 'kind': 'car', 'n': 6}),
        dict(mode='point', prompt='Point to the shape that comes next.', correct_when='Points to or says a triangle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 2, 'blanks': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'cube', 'towers': [6, 9, 6]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 14, 15], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'numberline', 'from': 10, 'to': 20, 'marks': [14]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (3 tens and 4 ones)', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numbertrack', 'from': 25, 'to': 32, 'marker': 29}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[35, 36, 37], answer=36, correct_when='Shows the 36 card: 1 more than 35 is 36.', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[33, 34, 35], answer=34, correct_when='Shows the 34 card: 1 less than 35 is 34.', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[46, 47, 48], answer=47, correct_when='Shows the 47 card: 47 is 1 more than 46.', tool={'k': 'numbertrack', 'from': 43, 'to': 50, 'hide': [47], 'marker': 46}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[37, 38, 39], answer=38, correct_when='Shows the 38 card: 38 is 1 less than 39.', tool={'k': 'numbertrack', 'from': 35, 'to': 42, 'hide': [38], 'marker': 39}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 1 more than 49 is 50.', tool={'k': 'bundles', 'tens': 4, 'ones': 9}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 1 less than 20 is 19.', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 1 more than 17 is 18.', tool={'k': 'tenframe', 'count': 17, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[20, 21, 22], answer=21, correct_when='Shows the 21 card: 1 less than 22 is 21.', tool={'k': 'bundles', 'tens': 2, 'ones': 2}),
        dict(mode='say', prompt='Tell me: what is 1 more and 1 less than 14?', frame='15 and ___', correct_when='Says it (or points while the adult says it): 15 and 13', tool={'k': 'numbertrack', 'from': 10, 'to': 17, 'hide': [13], 'marker': 14}),
        dict(mode='say', prompt='Say the answer.', frame='44 and ___', correct_when='Says it (or points while the adult says it): 44 and 46', tool={'k': 'numbertrack', 'from': 43, 'to': 47, 'marker': 45}),
        dict(mode='say', prompt='Say the answer.', frame='37 and ___', correct_when='Says it (or points while the adult says it): 37 and 39', tool={'k': 'bundles', 'tens': 3, 'ones': 8}),
        dict(mode='build', prompt='Use a counter on the hundred square to make each number.', correct_when='Builds it: 37 · 40', tool={'k': 'hundred', 'window': [1, 50], 'shade': [36, 37, 40, 41]}),
        dict(mode='say', prompt='Say the numbers.', frame='23 · ___', correct_when='Says it (or points while the adult says it): 23 · 28', tool={'k': 'numbertrack', 'from': 22, 'to': 28}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30. 3 tens, and 1 more is 31.', tool={'k': 'numbertrack', 'from': 28, 'to': 32}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[38, 39, 40], answer=39, correct_when='Shows the 39 card: 39', tool={'k': 'numbertrack', 'from': 36, 'to': 43, 'hide': [39], 'marker': 40}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[34, 35, 36], answer=35, correct_when='Shows the 35 card: 35. The ones digit changed.', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _frame_more(n, stars=None, done=False):
    """the I Do 1 type: n counters on ten frames and 1 more (yellow). done: the first step is written."""
    work = (fr(f"{n} counters and 1 more.") if done else "") + fr(MORE)
    p = dict(prompt=f"{n} counters. Add 1 more. How many now?", svg=tfn(n, cell=30, per=2, add=1), work=work, a=f"1 more than {n} is {n + 1}.")
    if stars: p["stars"] = stars
    fr_t = TFR(n) if n <= 19 else BUN(n // 10, n % 10)
    best = [fr_t, NTR(n - 3, n + 3, n), {"k": "cube", "n": n}]
    tools = (fr_t, NTR(n - 3, n + 3, n))
    np = dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[n, n + 1, n + 2], answer=n + 1,
              correct_when=f'Shows the {n + 1} card: 1 more than {n} is {n + 1}.', tool=fr_t)
    return p, _more(n, "frame"), best, tools, np


_ON = "Reteach the prerequisite: 1 more within 20. Make 12 on ten frames, add 1 counter, count on: 12, 13."
_BK = "Reteach the prerequisite: 1 less within 20. Make 17 on ten frames, take 1 counter, count back: 17, 16."
_TN = "Reteach the prerequisite: count in tens. Touch each full ten frame: 10, 20, 30."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 26 counters, the yellow one is added and the first line is written
p, sup, best, tools, np = _frame_more(26, done=True)
p["notes"] = "Partly worked: 26 counters and the yellow counter are shown, and the first line is written. Students count on and write 27."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="26 counters and 1 more is 27. Only the ones change: 6 to 7.",
                 steps=["Read the first line together: 26 counters and 1 more.", "Count the full frames: 10, 20. Count on to 26.", "Touch the yellow counter: 27. Students write 27."],
                 say="“26 and 1 more. Count on: 26 ... ?”", student="“1 more than 26 is 27.”",
                 ell="Frame: “1 more than 26 is ___.”", tier2="Put 26 real counters on frames and add 1.", watch="Writing 26 (forgets the yellow counter). Response: “Count the yellow one too.”",
                 stuck=_ON, tools=[BUN(2, 6), NTR(23, 29, 26)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (1 more on ten frames): 17, and new 13 and 28
for n, at in ((13, 1), (28, 2)):
    p, sup, best, tools, np = _frame_more(n, stars=1)
    add_problem(L, "youdo", p,
                dict(intro=f"In this problem we add 1 to {n}.", point="★ 1 more with ten frames.", steps=[f"Count the full frames, then count on to {n}.", "Add the yellow one.", f"Write {n + 1}."],
                     tell="“Do not count from 1. Count the full frames, then count on.”", ell=f"Frame: “1 more than {n} is {n + 1}.”", tier2="Put real counters on the frames and add 1.",
                     watch=f"Writing {n} (forgetting the new counter). Response: “Count the yellow one too.”", stuck=_ON if n < 20 else _TN, tools=[tools[0], NTR(n - 3, n + 3, n)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [(None, _ON), (None, "Reteach the prerequisite: a ten stick is 10. Lay 10 cubes next to a stick: the same."), (None, None)],
    "ido": [(None, _ON), (None, _BK)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: the number after. Put a counter on a 0 to 20 track and slide it 1 box right."),
             (None, "Reteach the prerequisite: the number before. Put a counter on a 0 to 20 track and slide it 1 box left."),
             (None, "Reteach the prerequisite: 10 ones make a ten. Fill a ten frame and say “1 ten”."), (None, _BK)],
    "youdo": [(None, _ON), (None, None), (None, None), (None, _BK), (None, "Reteach the prerequisite: more is right, less is left. Slide a counter on a 0 to 20 track."),
              (None, "Reteach the prerequisite: the number before and after. Count along a 0 to 20 track."), (None, "Reteach the prerequisite: a ten stick is 10, a cube is 1. Build 38 and count."),
              (None, "Reteach the prerequisite: count on and back across 10: 9, 10, 11 and 11, 10, 9."), (None, "Reteach the prerequisite: the number before and after. Find 24 on a track and step left."),
              (None, "Reteach the prerequisite: tens and ones. Build 30 and 31 with sticks and cubes.")],
    "exit": [("“Read it yourself. Use the track.”", "Reteach the prerequisite: count back across a ten: 41, 40, 39 on a track."),
             ("“Read it yourself. Which digit changed?”", "Reteach the prerequisite: tens and ones. Build 34 with sticks and cubes, then add 1 cube.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “1 more on ten frames” problems
