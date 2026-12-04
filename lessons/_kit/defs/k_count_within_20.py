"""Kindergarten · Count within 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 1 teaching slides, worksheet, instructional assistant pre-teach, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two ten frames for the "10 and a bit" of teen
numbers, big number tracks with boxes to fill, rows of pictures and a scattered set to count (CCSS test K.CC.B.5).
Built by year batch yb37 in the new design (warm4, intros, tools, test formats)."""
from defs._yb37 import stack_svgs, _gd, fr, frs, big, Wm, vis, pick, choices, scat_pics, warm_guide, big_boxes, finish
from defs._w07_k import frames20, objs
from defs._k_w09 import trk
from defs.k_number_bonds_to_10 import wshapes

T = lambda vals, **k: trk(vals, cell=k.pop("cell", 64), h=64, fs=30, **k)

L = dict(
    id="K_Count_within_20", warm_h=30, check_h=46,
    tools=["numbertrack", "tenframe", "counters", "numcards"],
    grade="Kindergarten",
    title="Count within 20",
    ican="I can count to 20 and say the numbers in order.",
    ccss="K.CC.A.1, K.CC.A.2, K.CC.B.5",
    wrm="WRM Year 1 · Spring Block 1 · Step 1",
    student_intro="In this lesson we will count to 20 and back, and count objects to 20.",
    warm4=[
        Wm(f'How many counters?{vis(frames20(7, cell=30))}{fr("{B}")}', "7", "How many counters on the ten frame?", "Count", "fluency"),
        Wm(f'Circle the <b>bigger</b> number.{choices([3, 7])}', "7", "Circle the bigger number: 3 or 7.", "Compare", "last week"),
        Wm(f'Circle the <b>triangle</b>.{vis(wshapes("circle", "tri", "square"))}', "the triangle (2nd shape)", "Circle the triangle.", "Shape", "last month"),
        Wm(f'4 apples and 2 apples.{vis(objs("apple", 6, per=4, s=34))}{fr("{B} apples")}', "6", "4 apples and 2 apples. How many in all?",
           "Add", "last term"),
    ],
    prereq=[
        dict(q=f'How many stars?{vis(objs("star", 8, per=4, s=26))}{fr("{B}")}', a="8", slide="Count the stars. How many?"),
        dict(q=f'What number comes<br><b>after</b> 9? Circle.{choices([8, 10])}', a="10", slide="What number comes after 9: 8 or 10?"),
        dict(q=f'Circle the number <b>ten</b>.{choices([1, 10, 0])}', a="10", slide="Circle the number ten: 1, 10 or 0."),
    ],
    intro=dict(
        vocab=[("count", "say 1 number for each object"), ("after", "the next number: 13 comes after 12"),
               ("before", "the number just behind: 11 comes before 12")],
        svg=frames20(14, cell=40),
        rule="Teen numbers are 10 and some more. A full ten frame is 10. 10 and 4 more is 14.",
        stem="There are ___. The number after ___ is ___. The number before ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the counters. Start at 10.", svg=frames20(14, cell=40),
             work=fr("10 and 4 more is {B}."), a="14"),
        dict(wide=True, prompt="Count on. Fill in the track.", svg=T([10, 11, 12, None, 14, None, 16]),
             work="", a="13 and 15"),
    ],
    wedo=[
        dict(wide=True, prompt="Count back. Fill in the track.", svg=T([18, 17, None, None, 14])
             , work="", a="16 and 15"),
        dict(wide=True, prompt="Count the cubes. Write the number.", svg=frames20(17, cell=44, col="#2f6fd1"),
             work=fr("There are {B} cubes."), a="17"),
        dict(prompt="Amir counts: 13, 14, 15, 16, 18, 19. What number is missing? Circle it.",
             work=choices([12, 17, 20]), a="17"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count on. Then count back. Fill in the tracks.",
             svg=stack_svgs(T([10, 11, 12, None, None], cell=60), T([20, 19, None, None, None], cell=60), gap=22), work="", a="13, 14. 18, 17, 16."),
        dict(stars=2, wide=True, prompt="Count the frogs. Write how many.", svg=scat_pics("frog", 11, w=600, h=170, s=44),
             work=fr("There are {B} frogs."), a="11"),
        dict(stars=3, wide=True, prompt="Circle the number <b>after</b> 15. Then circle the number <b>before</b> 20.",
             work=fr("After 15:") + choices([14, 16, 51]) + fr("Before 20:") + choices([19, 21, 2]), a="16. 19."),
        dict(stars=3, prompt="Noor counts back from 16 to 10. Circle all the numbers Noor says.", work=choices([15, 19, 13, 17, 12]),
             a="15, 13 and 12"),
        dict(stars=3, wide=True, prompt="Count the counters. Write the number.", svg=frames20(18, cell=44),
             work=fr("There are {B} counters."), a="18 (not 81)"),
    ],
    exit=[
        dict(wide=True, prompt="Fill in the track.", svg=T([16, 17, None, None, 20]), work="", a="18 and 19"),
        dict(wide=True, prompt="Count the counters. Write the number.", svg=frames20(15, cell=26), work=fr("{B} counters"), a="15"),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 1 · Count within 20"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We count forward and back to 20, and count objects to 20, seeing each teen number as 10 and some more: “10 and 4 more is 14.”</p>
<div class="dnm"><b>Do not miss:</b> 11, 12, 13 and 15 do not sound like 1, 2, 3 and 5. Say “ten and 1 more is eleven”. Write the 1 (the ten) first: 16, not 61.</div>
<h4>Key model</h4><p>Two ten frames (a full ten and some more) and a 0 to 20 number track.</p>
<h4>Avoid</h4><p>“Fiveteen” and “twoteen”: practice the real names out loud every day.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count a ten frame (fluency), compare (last week), shapes (last month), add (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 8 stars.</li><li>10 comes after 9.</li><li>Read the number 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count 10 objects one to one, work on counting to 10 with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count</b> = say 1 number for each object</li><li><b>after</b> = the next number</li><li><b>before</b> = the number just behind</li></ul>
<h4>Teacher words</h4><ul><li>“A full ten frame is 10. How many more?”</li><li>“What number comes after ___?”</li><li>“What number comes before ___?”</li></ul>
<h4>Routine</h4><p>Touch and say → full ten frame is 10 → count on the rest → say the last number → write it, the 1 first.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>14 on two ten frames: “10 and 4 more is 14.”</li><li>Count on along a track from 10 to 16 (on the board, with the class).</li></ol>
<h4>Watch for</h4><ul><li><b>Counting from 1 every time:</b> “The full frame is 10. Start at 10.”</li><li><b>“Fiveteen”:</b> say it together: “fifteen”.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>I count, you count: A says a number, B says the next one. Then count back.</p>
<h4>Watch for</h4><ul><li><b>Missing 17 when counting on:</b> point to each box on the track and say each number.</li></ul>
<h4>If stuck</h4><p>Use a number track and a finger. Move the finger one box for each number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number tracks and counters on every table. For the frogs: cross off each frog as you count it.</p>
<h4>Skip if overloaded</h4><p>Protect: count objects to 20 and count on. Leave counting back from 16 (★★★) until counting on is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Track 16 to 20: says the numbers in order.</li><li>15 on ten frames: counts on from 10.</li></ul>
<h4>Show call</h4><p>Show a student's 61. “Say the number. Which digit do we write first?” (The 1: the ten.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___.” “The number after ___ is ___.” “The number before ___ is ___.”</p><h4>Support</h4><p>Two ten frames, counters, a 0 to 20 number track, number cards.</p>""",
}
L["warm_guide"] = warm_guide("A ten frame for box 1; cube towers of 3 and 7 for box 2; shape cards for box 3; real apples or counters for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count, after and before.",
                       point="A teen number is a full ten and some more: 14 is 10 and 4 more. So we start counting at 10, not 1.",
                       ell="Say each word with a gesture: touch for count, step forward for after, step back for before. Students echo.",
                       student="“10 and 4 more is 14.” Choral, partner, alone.",
                       tier2="Real ten frames and counters: fill one frame, then add 4 more one at a time.",
                       watch="Students who say “fourteen” but write 41. Response: “Fourteen is 1 ten and 4 ones. Write the 1 first.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count 8 stars.", point="Touch each star once and say one number. The last number is how many.",
        say="“Touch and count. What is the last number?”", ell="Frame: “There are 8 stars.”", tier2="Cross off each star as you count it.",
        watch="Counting a star twice. Response: “Touch it, say it, cross it off.”", tools=[{"k": "counters", "n": 8, "rows": 4}]),
    _gd(intro="In this problem we find the number after 9.", point="After means the next number when we count: 9, 10.",
        say="“Count with me: 7, 8, 9 ...”", ell="Gesture: step forward for after.", tier2="Number track: put a finger on 9 and move 1 box.",
        watch="Circling 8. Response: “8 is before 9. After means the next one.”", tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 9}]),
    _gd(intro="In this problem we find the number ten.", point="Ten is written with 2 digits: a 1 and a 0. A full ten frame is 10.",
        say="“Which card says ten? It has a 1 and a 0.”", ell="Frame: “This is ten.” Show 10 fingers.", tier2="Fill a real ten frame with 10 counters, then show the 10 card.",
        watch="Circling 1 or 0. Response: “Ten needs both digits: 1 and 0.”",
        stuck="Gate: if a student cannot count 10 one to one, practice counting to 10 with counters first.",
        tools=[{"k": "tenframe", "count": 10}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count 14 counters.", point="The top frame is full: 10. Count on: 11, 12, 13, 14. 10 and 4 more is 14.",
        steps=["Point to the full frame: “10.”", "Count on: 11, 12, 13, 14.", "Say: “10 and 4 more is 14.”"],
        say="“I do not count from 1. The full frame is 10.”", student="“10 and 4 more is 14.”",
        ell="Point to each counter as you say the number. Students echo.", tier2="Students copy it with real ten frames and counters.",
        watch="Writing 41. Response: “Fourteen: 1 ten and 4 ones. Write the 1 first.”", tools=[{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}]),
    _gd(intro="In this problem we count on along a track.", point="Each box is the next number. 12, then 13. 14, then 15.",
        steps=["Put a finger on 10.", "Move one box and say each number.", "Write the number in each empty box."],
        say="“What comes after 12?”", student="“The number after 12 is 13.”",
        ell="Choral count 10 to 16. Frame: “After ___ comes ___.”", tier2="A real number track; move a counter one box at a time.",
        watch="Saying “twoteen” or skipping 15. Response: “Say it with me: thirteen, fourteen, fifteen.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 16, "hide": [13, 15]}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count back along a track.", point="Count back: each box is 1 less. 18, 17, 16, 15, 14.",
        say="“Count back with me: 18, 17 ...”", ell="Gesture: step back for each number. Frame: “Before 17 comes ___.”",
        tier2="Number track: finger on 18, move back one box at a time.", watch="Writing 19 (counting on). Response: “Back means smaller numbers.”",
        tools=[{"k": "numbertrack", "from": 18, "to": 14, "hide": [16, 15]}]),
    _gd(intro="In this problem we count 17 cubes.", point="10 and 7 more is 17. Start at 10, count on 7.",
        say="“The full frame is 10. Count on.”", ell="Frame: “There are 17 cubes.”", tier2="Cover the full frame: “That is 10.” Then count on.",
        watch="Writing 71. Response: “Seventeen is 1 ten and 7 ones. The 1 goes first.”", tools=[{"k": "tenframe", "count": 10, "count2": 7, "frames": 2}]),
    _gd(intro="In this problem we find the missing number.", point="Counting on, every number comes once: 16, 17, 18.",
        say="“Count with me from 13. Listen for every number.”", ell="Frame: “The missing number is ___.”", tier2="Point along a number track as the class counts.",
        watch="Circling 20. Response: “Amir stops at 19. What is between 16 and 18?”", tools=[{"k": "numbertrack", "from": 13, "to": 19, "hide": [17]}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count on from 10 and back from 20.", point="★ On: each box is 1 more (13, 14). Back: each box is 1 less (18, 17, 16).",
        steps=["Read the first track: 10, 11, 12.", "Say and write the next numbers.", "Read the second track: 20, 19.", "Say and write the numbers before."],
        tell="“Track 1 goes up. Track 2 goes down. Say the numbers out loud.”", ell="Frames: “After 12 comes ___.” “Before 19 comes ___.”",
        tier2="A number track and a finger: forward for track 1, back for track 2.",
        watch="Writing 21 on the back track. Response: “Back means smaller numbers.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 14, "hide": [13, 14]}, {"k": "numbertrack", "from": 20, "to": 16, "hide": [18, 17, 16]}]),
    _gd(intro="In this problem we count frogs that are not in rows.", point="★★ When objects are spread out, mark each one so we count it once: 11 frogs.",
        steps=["Start at the top.", "Cross off each frog as you say a number.", "Check every frog is crossed.", "Write the last number."],
        tell="“The frogs are not in rows. Cross off each frog as you count it.”", ell="Frame: “There are ___ frogs.”",
        tier2="Put a counter on each frog, then move the counters into a ten frame and count.",
        watch="Counting a frog twice or missing one. Response: “Cross it off. Every frog gets one number.”",
        tools=[{"k": "dots", "n": 10, "layout": "scatter"}, {"k": "tenframe", "count": 10, "count2": 1, "frames": 2}]),
    _gd(intro="In this problem we find the number after 15 and the number before 20.",
        point="★★★ After is the next number (15, 16). Before is the number just behind (19, 20).",
        steps=["Say 15, then the next number. Circle it.", "Count to 20. Which number did you say just before 20? Circle it."],
        tell="“51 is not after 15, and 21 is not before 20. Look at both digits.”", ell="Gestures: step forward for after, step back for before.",
        tier2="Number track: finger on 15, move 1 box forward; finger on 20, move 1 box back.",
        watch="Circling 51 or 21. Response: “Find it on the track. Is it next to 15? Is it just behind 20?”",
        tools=[{"k": "numbertrack", "from": 10, "to": 20, "marker": 15}]),
    _gd(intro="In this problem we circle all the numbers Noor says.", point="★★★ Counting back from 16 to 10: 15, 14, 13, 12, 11. So 15, 13 and 12.",
        steps=["Count back from 16 to 10 out loud.", "Look at each card.", "Did Noor say it? Circle it."], tell="“Circle more than one number.”",
        ell="Teach “circle all”. Read each card aloud.", tier2="Number track 10 to 16: point and count back.",
        watch="Circling 17 or 19. Response: “Noor starts at 16. Does Noor say 17?”", reveals="Knows which numbers are in a count. Skip if overloaded.",
        tools=[{"k": "numbertrack", "from": 16, "to": 10}]),
    _gd(intro="In this problem we count 18 counters.", point="★★★ 10 and 8 more is 18. Write the 1 first.",
        steps=["Full frame: 10.", "Count on 8: 11 to 18.", "Write 18: the 1 first."], tell="“Eighteen: you hear the 8 first, but you write the 1 first.”",
        ell="Frame: “There are 18 counters.”", tier2="Cover the full frame, say 10, count on.",
        watch="Writing 81. Response: “Eighteen is 1 ten and 8 ones. The ten goes first.”", tools=[{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we fill in the track.", point="16, 17, 18, 19, 20.", reveals="Says the numbers to 20 in order.",
        ell="Read the numbers aloud.", tier2="Allow a number track.", watch="Skipping a number. Note it; practice I count, you count."),
    _gd(intro="In this problem we count 15 counters.", point="10 and 5 more is 15.", reveals="Counts on from 10 and writes a teen number.",
        ell="Read it aloud.", tier2="Allow counters.", watch="Writing 51. Note it; reteach “the 1 first”."),
]): p["guide"] = g
L["ido"].pop(1)  # counting on along a track is shown on the Learn slide and practiced in We Do 1 (count back) and You Do 2
L["wedo"].pop(1)  # counting a teen number on ten frames is modeled in I Do 1 and practiced in You Do 6; keeps K at 4 pages
big_boxes(L)
finish(L)


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _teen(n, what="counters"):
    k = n - 10
    return dict(concrete=["Fill 1 ten frame with 10 counters.", f"Put {k} counters on a second frame.", f"Say “10”, then count on: " + ", ".join(str(i) for i in range(11, n + 1)) + "."],
                visual=["Draw a full frame and write 10 on it.", f"Draw {k} dots on the next frame.", f"Write {n}: the 1 (the ten) first."],
                say=f"“10 and {k} more is {n}. 1 ten and {k} ones.”", ideas=f"Show {n} with a ten rod and {k} cubes.",
                tools=[{"k": "tenframe", "count": 10, "count2": k, "frames": 2}, {"k": "bundles", "tens": 1, "ones": k}])


def _trk(a, b, hide):
    back = a > b
    nums = list(range(a, b - 1, -1)) if back else list(range(a, b + 1))
    return dict(concrete=[f"Lay number cards {a} to {b} in a row; turn over " + " and ".join(map(str, hide)) + ".",
                          "Step along the cards and say each number" + (" going back." if back else "."), "Say the hidden number, then turn the card over to check."],
                visual=["Point to each box and say the number aloud.", ("Each box is 1 less." if back else "Each box is 1 more."),
                        "Write " + " and ".join(map(str, hide)) + "."],
                say="“" + ", ".join(map(str, nums)) + ".”",
                tools=[{"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}, {"k": "numcards", "from": min(a, b), "to": max(a, b), "hide": list(hide)}])


_SUP = {
    "prereq": [
        dict(concrete=["Put a counter on each star.", "Move each counter to a ten frame as you count.", "The last number: 8."],
             visual=["Cross off each star as you count.", "Write 8."], say="“1 number for each star. The last number is how many: 8.”",
             tools=[{"k": "objects", "kind": "star", "n": 8}, {"k": "tenframe", "count": 8}]),
        dict(concrete=["Stand on 9 on a floor number track.", "Take 1 step forward.", "Read the number: 10."],
             visual=["Ring 9 on a track.", "Hop 1 box right: 10. 8 is 1 box left."], say="“After 9 comes 10. 8 comes before 9.”",
             tools=[{"k": "numbertrack", "from": 7, "to": 11, "marker": 9}]),
        dict(concrete=["Fill a ten frame with 10 counters.", "Hold up the 10 card next to it.", "Ten has 2 digits: 1 and 0."],
             visual=["Write 1, 10, 0.", "Point to the one with 2 digits: 10."], say="“Ten is 1 and 0 together.”",
             tools=[{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}]),
    ],
    "ido": [_teen(14)],
    "wedo": [_trk(18, 14, [16, 15]),
             dict(concrete=["Lay number cards 13 to 19.", "Count along: 13, 14, 15, 16 ...", "17 is between 16 and 18: Amir skips it."],
                  visual=["Write Amir's numbers on a track.", "Find the gap after 16.", "Write 17 in the gap."], say="“16, 17, 18. Amir skips 17.”",
                  tools=[{"k": "numbertrack", "from": 13, "to": 19, "hide": [17]}])],
    "youdo": [dict(concrete=["Lay cards 10 to 14: step forward and say 13, 14.", "Lay cards 20 to 16: step back and say 18, 17, 16.", "Turn each card over to check."],
                   visual=["Track 1: each box is 1 more.", "Track 2: each box is 1 less.", "Write 13, 14 and 18, 17, 16."],
                   say="“Count on: 12, 13, 14. Count back: 19, 18, 17, 16.”",
                   tools=[{"k": "numbertrack", "from": 10, "to": 14, "hide": [13, 14]}, {"k": "numbertrack", "from": 20, "to": 16, "hide": [18, 17, 16]}]),
              dict(concrete=["Put a counter on each frog.", "Move each counter onto a ten frame.", "1 full frame and 1 more: 11."],
                   visual=["Cross off each frog as you count.", "Check: every frog has a cross.", "Write 11."], say="“10 and 1 more is 11. Each frog gets one number.”",
                   tools=[{"k": "counters", "n": 11, "rows": 10}, {"k": "tenframe", "count": 10, "count2": 1, "frames": 2}]),
              dict(concrete=["Stand on 15 on a floor track. Step forward: 16.", "Stand on 20. Step back: 19.", "51 and 21 are not next to them."],
                   visual=["Ring 15 on a track. Hop right: 16.", "Ring 20. Hop left: 19."], say="“After 15 is 16. Before 20 is 19.”",
                   tools=[{"k": "numbertrack", "from": 14, "to": 21, "marker": 15}]),
              dict(concrete=["Lay cards 16 down to 10.", "Say each card as you step: 15, 14, 13, 12, 11.", "Circle the cards you said: 15, 13, 12."],
                   visual=["Write 16, 15, 14, 13, 12, 11, 10 on a track.", "Tick each choice that is on the track."], say="“Noor says 15, 14, 13, 12, 11. Not 17 or 19.”",
                   tools=[{"k": "numbertrack", "from": 16, "to": 10}]),
              _teen(18)],
    "exit": [_trk(16, 20, [18, 19]), _teen(15)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count counters on a ten frame.", steps=["Count the top row: 5.", "Count on: 6, 7.", "Write 7."],
        point="A full row is 5: 5 and 2 more is 7.", ell="Frame: “There are 7 counters.”", tier2="Real counters on a ten frame.",
        watch="Counting empty boxes. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 7 counters on a ten frame.", "5 on top, 2 below.", "Count on from 5: 6, 7."], visual=["Draw the frame with 7 dots.", "Cross each dot as you count."],
                     say="“5 and 2 more is 7.”", tools=[{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we compare 3 and 7.", steps=["Read 3 and 7.", "Which comes later when we count?", "Circle 7."],
        point="7 comes after 3 when we count, so 7 is bigger.", ell="Frame: “7 is bigger than 3.”", tier2="Build towers of 3 and 7 cubes.",
        watch="Circling 3. Response: “Which tower is taller?”", tools=[{"k": "compare", "a": 3, "b": 7}],
        support=dict(concrete=["Build towers of 3 and 7 cubes.", "Stand them side by side.", "The taller tower is 7."], visual=["Draw 3 dots and 7 dots in 2 rows.", "Match them: 7 has more."],
                     say="“7 is bigger than 3.”", tools=[{"k": "compare", "a": 3, "b": 7}, {"k": "numbertrack", "from": 0, "to": 10}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides of the middle shape: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.”", tier2="Trace real shapes.",
        watch="Circling the square. Response: “Count its sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
        support=dict(concrete=["Give a circle, triangle and square block.", "Count the sides of each.", "3 sides: the triangle."], visual=["Put a dot on each side.", "3 dots: the triangle."],
                     say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we put 4 apples and 2 apples together.", steps=["Count the top row: 4.", "Count on the 2 more: 5, 6.", "Write 6."],
        point="4 and 2 more make 6: we count on from 4.", ell="Frame: “4 and 2 make 6.”", tier2="4 red and 2 yellow counters.",
        watch="Writing 2 or 4. Response: “Count all the apples.”", tools=[{"k": "objects", "kind": "apple", "n": 6}],
        support=dict(concrete=["Put 4 red and 2 yellow counters on a ten frame.", "Count on from 4: 5, 6."], visual=["Draw 4 dots and 2 dots.", "Count all: 6."],
                     say="“4 and 2 more is 6.”", tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "cube", "towers": [3, 7, 3]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [3, 7, 3]}, {"k": "compare", "a": 3, "b": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "objects", "kind": "apple", "n": 6}, {"k": "countmat", "n": 6, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 6}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "counters", "n": 8, "rows": 4}, {"k": "tenframe", "count": 8}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 9}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [9]}, {"k": "numcards", "from": 0, "to": 10}],
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "cube", "towers": [10, 4]}],
    ],
    "wedo": [
        [{"k": "numbertrack", "from": 18, "to": 14, "hide": [16, 15]}, {"k": "numberline", "from": 14, "to": 18, "labels": "all", "marks": [{"at": 16, "show": "?", "answer": 16}, {"at": 15, "show": "?", "answer": 15}]}, {"k": "numcards", "from": 14, "to": 18, "hide": [16, 15]}],
        [{"k": "numbertrack", "from": 13, "to": 19, "hide": [17]}, {"k": "numberline", "from": 13, "to": 19, "labels": "all", "marks": [{"at": 17, "show": "?", "answer": 17}]}, {"k": "numcards", "from": 13, "to": 19, "hide": [17]}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 10, "to": 14, "hide": [13, 14]}, {"k": "numberline", "from": 10, "to": 14, "labels": "all", "marks": [{"at": 13, "show": "?", "answer": 13}, {"at": 14, "show": "?", "answer": 14}]}, {"k": "numcards", "from": 10, "to": 14, "hide": [13, 14]}],
        [{"k": "countmat", "n": 11, "kind": "frog", "layout": "scatter"}, {"k": "dots", "n": 11, "layout": "scatter"}, {"k": "tenframe", "count": 11, "frames": 2}],
        [{"k": "numbertrack", "from": 10, "to": 20, "marker": 15}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [15]}, {"k": "numcards", "from": 10, "to": 20}],
        [{"k": "numbertrack", "from": 16, "to": 10}, {"k": "numberline", "from": 10, "to": 16, "labels": "all"}, {"k": "numcards", "from": 10, "to": 16}],
        [{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 18}, {"k": "cube", "towers": [10, 8]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 18, "frames": 2}, {"k": "numbertrack", "from": 15, "to": 21, "marker": 18}],
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "numbertrack", "from": 12, "to": 18, "marker": 15}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "cube", "towers": [3, 7]}, {"k": "compare", "a": 3, "b": 7}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 4, "count2": 2}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 2]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 8}, {"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}),
        ({"k": "numbertrack", "from": 0, "to": 10, "marker": 9}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [9]}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 10, "layout": "line"}),
    ],
    "wedo": [
        ({"k": "numcards", "from": 14, "to": 18, "hide": [16, 15]}, {"k": "numbertrack", "from": 18, "to": 14, "hide": [16, 15]}),
        ({"k": "numcards", "from": 13, "to": 19, "hide": [17]}, {"k": "numbertrack", "from": 13, "to": 19, "hide": [17]}),
    ],
    "youdo": [
        ({"k": "numcards", "from": 10, "to": 20}, {"k": "numbertrack", "from": 10, "to": 20}),
        ({"k": "tenframe", "count": 1}, {"k": "countmat", "n": 11, "kind": "frog", "layout": "scatter"}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 15}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [15]}),
        ({"k": "numcards", "from": 10, "to": 16}, {"k": "numbertrack", "from": 10, "to": 16}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 10, "layout": "line"}),
    ],
    "exit": [
        ({"k": "numcards", "from": 16, "to": 20, "hide": [18, 19]}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [18, 19]}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 10, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'cube', 'towers': [3, 7, 3]}),
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'objects', 'kind': 'apple', 'n': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 10], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 9}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 10, 0], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the answer.', frame='16 and ___', correct_when='Says it (or points while the adult says it): 16 and 15', tool={'k': 'numbertrack', 'from': 18, 'to': 14, 'hide': [16, 15]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'numbertrack', 'from': 13, 'to': 19, 'hide': [17]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the answer.', frame='13, ___.', correct_when='Says it (or points while the adult says it): 13, 14. 18, 17, 16.', tool={'k': 'numbertrack', 'from': 10, 'to': 14, 'hide': [13, 14]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many frogs.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11', tool={'k': 'countmat', 'n': 11, 'kind': 'frog', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 16, 17], answer=16, correct_when='Points to or taps 16: 16. 19.', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'marker': 15}),
        dict(mode='tap', card='number', prompt='Point to all the numbers Noor says.', choices=[15, 19, 13, 17, 12], answers=[15, 13, 12], correct_when='Points to 15, 13 and 12', tool={'k': 'numbertrack', 'from': 16, 'to': 10}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18 (not 81)', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the answer.', frame='18 and ___', correct_when='Says it (or points while the adult says it): 18 and 19', tool={'k': 'tenframe', 'count': 18, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
TF2 = lambda k: {"k": "tenframe", "count": 10, "count2": k, "frames": 2}
_HOLD = lambda n: dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[n - 1, n, n + 1], answer=n,
                       correct_when=f'Shows the {n} card: {n}', tool=TF2(n - 10))
# decision 7: a partly worked We Do 1 (the I Do 1 type): the full frame is already called 10; students count on and write 16
add_problem(L, "wedo", dict(wide=True, prompt="Count the counters. Start at 10.", svg=frames20(16, cell=40),
                            work=fr("The full frame is 10.") + fr("10 and 6 more is {B}."), a="16",
                            notes="Partly worked: the full frame is already 10. Students count on the 6 counters: 11 to 16, and write 16."),
            dict(intro="In this problem we finish the last step.", point="The full frame is 10. We count on the next frame: 11, 12, 13, 14, 15, 16. 10 and 6 more is 16.",
                 steps=["Read the first line: the full frame is 10.", "Point to the next frame. Count on: 11 to 16.", "Write 16: the 1 first."],
                 say="“The full frame is 10. Do not count from 1. Count on: 11, 12 ...”", student="“10 and 6 more is 16.”",
                 ell="Frame: “10 and ___ more is ___.”", tier2="Real ten frames: cover the full frame and say 10, then count on.",
                 watch="Writing 61. Response: “Sixteen is 1 ten and 6 ones. Write the 1 first.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with 10 counters and count them once, then say “10” for a full frame.",
                 tools=[TF2(6)]),
            _teen(16), best=[TF2(6), {"k": "rekenrek", "beads": 20, "show": 16}, {"k": "cube", "towers": [10, 6]}],
            tools=({"k": "tenframe", "count": 10, "count2": 6, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 6}), nopencil=_HOLD(16), at=0)


def _count(n, kind="counters"):
    """a ★ You Do of the I Do 1 type: count a teen number on 2 ten frames, start at 10."""
    k = n - 10
    return (dict(stars=1, wide=True, prompt="Count the counters. Write the number.", svg=frames20(n, cell=40), work=fr("There are {B} counters."), a=str(n)),
            dict(intro=f"In this problem we count {n} counters.", point=f"★ The full frame is 10. Count on {k}: 10 and {k} more is {n}.",
                 steps=["Full frame: 10.", f"Count on: {', '.join(str(i) for i in range(11, n + 1))}.", f"Write {n}: the 1 first."],
                 tell="“Start at 10. Count on.”", ell=f"Frame: “There are {n} counters.”", tier2="Cover the full frame, say 10, count on.",
                 watch=f"Writing {str(k) + '1'}. Response: “1 ten and {k} ones. Write the 1 first.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with 10 counters, count them once, then say “10” for a full frame.",
                 tools=[TF2(k)]),
            _teen(n), dict(best=[TF2(k), {"k": "rekenrek", "beads": 20, "show": n}, {"k": "cube", "towers": [10, k]}],
                           tools=({"k": "tenframe", "count": 10, "count2": k, "frames": 2}, {"k": "bundles", "tens": 1, "ones": k}), nopencil=_HOLD(n)))


# decision 7: 3 ★ of one type in a row (count a teen number on ten frames, the I Do 1 type): 2 new (12, 13), then the 18 one
for _i, _n in enumerate((12, 13)):
    _pr, _nt, _sp, _kw = _count(_n)
    add_problem(L, "youdo", _pr, _nt, _sp, at=_i, **_kw)
move(L, "youdo", 6, 2)          # count 18 counters (★★★ before: write the 1 first)
set_stars(L["youdo"][2], 1)
_T = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with 10 counters, count them once, then say “10” for a full frame."
_O = "Reteach the prerequisite: count to 20 on a number track, finger on each box, then count back from 20."
_1 = "Reteach the prerequisite: one touch, one number. Count 8 counters in a line, moving each one as you count."
fill_teacher(L, {
    "prereq": [(None, _1), (None, "Reteach the prerequisite: count 1 to 10 on a number track. Step forward for after."), (None, None)],
    "ido": [(None, _T)],
    "wedo": [(None, None), (None, _O), (None, _O)],
    "youdo": [(None, None), (None, None), (None, _T), (None, _O), (None, _1), (None, _O), (None, _O)],
    "exit": [("“Read it yourself. Say each number.”", _O), ("“Read it yourself. Start at 10.”", _T)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count the counters" teen problems
