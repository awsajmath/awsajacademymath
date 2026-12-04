"""Kindergarten · 1 more and 1 less (within 20).
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 7 teaching slides, worksheet, instructional assistant pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of simple objects in fives
(the new one in a yellow ring, the one that goes crossed out), ten frames (yellow counter added, counter crossed out),
a 1 less | Number | 1 more table with base 10, and big number tracks 10 to 20 (1 more = 1 step right, 1 less = 1 step left)."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, ml3, fr, frs
from defs._yb05 import objs, intros

MORE = "1 more than {S} is {B}."
LESS = "1 less than {S} is {B}."
T = lambda ring=(), lo=10, hi=20, cell=58, h=58, fs=27, **k: trk(list(range(lo, hi + 1)), cell=cell, h=h, fs=fs, ring=ring, **k)

L = dict(
    id="K_1_more_and_1_less", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numberline", "cube", "rod"],
    grade="Kindergarten",
    title="1 more and 1 less",
    ican="I can find 1 more and 1 less than a number to 20.",
    ccss="K.CC.B.4",
    wrm="WRM Year 1 · Spring Block 1 · Step 7",
    warm_domains=["Count", "Shape", "Compare", "Parts"],
    warm=[],
    prereq=[
        dict(q=f'Circle the number <b>after</b> 18.{choices([17, 19])}', a="19", slide="Which number comes after 18: 17 or 19?"),
        dict(q=f'Circle the number <b>before</b> 10.{choices([9, 11])}', a="9", slide="Which number comes before 10: 9 or 11?"),
        dict(q=f'Circle 1 more than 6.{choices([5, 7])}', a="7", slide="Which is 1 more than 6: 5 or 7?"),
    ],
    intro=dict(
        vocab=[("1 more", "add 1: the next number"), ("1 less", "take 1: the number before"), ("before · after", "1 less · 1 more")],
        svg=T(ring=(15,), cell=64, h=64, fs=30),
        rule="1 more: add 1. Step 1 to the right (16). 1 less: take 1. Step 1 to the left (14).",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="Omar has 13 balls. He gets 1 more ball. How many balls now?", svg=objs("ball", 13, add=1), work=fr("1 more than 13 is {B}."),
             a="1 more than 13 is 14.",
             notes="DO: Count the balls in fives: 5, 10, 11, 12, 13. Point to the yellow ring: 'Omar gets 1 more.' SAY: '13 and 1 more is the next number: 14. 1 more than 13 is 14.'"),
        dict(prompt="Hamad has 11 apples. He eats 1 apple. How many apples are left?", svg=objs("apple", 11, take=1), work=fr("1 less than 11 is {B}."),
             a="1 less than 11 is 10.",
             notes="DO: Count 11 apples. Cross out 1: 'Hamad eats 1.' Count back: 11, 10. SAY: '1 less is the number before. 1 less than 11 is 10.'"),
    ],
    wedo=[
        dict(prompt="What is 1 less than 19?", svg=tfn(19, cell=40, per=2, take=1), work=fr(LESS.replace("{S}", "19")),
             a="1 less than 19 is 18.",
             notes="ASK: 'How many counters? 10 and 9 is 19.' Partners cross out 1. 'How many now?' 18. Partners say: '1 less than 19 is 18. 18 is 1 less than 19.'"),
        dict(prompt="Use the track. What is 1 more than 12?", svg=T(ring=(12,), lo=10, hi=15), work=fr("1 more than 12 is {B}."), a="1 more than 12 is 13.",
             notes="ASK: 'Finger on 12. 1 more is 1 step which way?' (right, the next number). Step 1: 13. Partners: '1 more than 12 is 13.'"),
        dict(prompt="Use the track. What is 1 less than 20?", svg=T(ring=(20,), lo=15, hi=20), work=fr("1 less than 20 is {B}."), a="1 less than 20 is 19.",
             notes="ASK: 'Finger on 20. 1 less is 1 step which way?' (left, the number before). 19. SAY: 'Both digits change here: 20, 19.'"),
        dict(prompt="Noor says: “1 more than my number is 14.” What is Noor's number?", svg=T(ring=(14,)), work=fr("Noor's number is {B}."),
             a="13. 1 more than 13 is 14.",
             notes="ASK: '14 is 1 more than Noor's number. So Noor's number is 1 step back from 14.' Finger on 14, step left: 13. Check: '1 more than 13 is 14.'"),
    ],
    youdo=[
        dict(stars=1, prompt="13 children sit down. 1 more child sits down. How many children now?", svg=objs("child", 13, add=1),
             work=fr("1 more than 13 is {B}."), a="1 more than 13 is 14."),
        dict(stars=1, prompt="There are 15 cars. 1 car goes. How many cars are left?", svg=objs("car", 15, take=1),
             work=fr("1 less than 15 is {B}."), a="1 less than 15 is 14."),
        dict(stars=1, prompt="Color 1 more than 14 on the track.", svg=T(ring=(14,), lo=12, hi=17), work=fr("1 more than 14 is {B}."), a="Color 15. 1 more than 14 is 15."),
        dict(stars=2, prompt="Add 1 more. How many now?", svg=tfn(17, cell=40, per=2), work=fr("1 more than 17 is {B}."), a="1 more than 17 is 18."),
        dict(stars=2, prompt="Use the track. Find 1 less than 20.", svg=T(lo=15, hi=20), work=fr("1 less than 20 is {B}."), a="1 less than 20 is 19."),
        dict(stars=2, prompt="Write 1 less and 1 more than 15.", svg=ml3(15, s=13), a="14 and 16"),
        dict(stars=3, prompt="Yousef says: “1 less than my number is 15.” What is Yousef's number?", svg=T(ring=(15,)),
             work=fr("Yousef's number is {B}."), a="16. 1 less than 16 is 15."),
        dict(stars=3, prompt="Complete the sentence.", svg=T(cell=54, h=54, fs=25),
             work=fr("1 less than {B} is 1 more than {B}."), a="Any 2 numbers 2 apart: 12 and 10 (both make 11), or 15 and 13 (both make 14)."),
    ],
    exit=[
        dict(wide=True, prompt="Use the track. Fill in the boxes.", svg=T(lo=14), work=frs("1 more than 17 is {B}.", "1 less than 20 is {B}."), a="18 and 19"),
        dict(wide=True, prompt="Say it both ways. Fill in the numbers.",
             work=frs("13 is 1 more than {B}.", "12 is 1 less than {B}."), a="12 · 13"),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 7 · 1 more and 1 less"
L["guide_url"] = "https://drive.google.com/file/d/1Sf8ToY62voOwZUh3rVqA7hQ2QQgTfWFE/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1 more is the next number (add 1, step right); 1 less is the number before (take 1, step left): “1 more than 16 is 17.” “1 less than 19 is 18.”</p>
<div class="dnm"><b>Do not miss:</b> say it both ways (“17 is 1 more than 16”). Cross the ten with care: 1 more than 9 is 10, 1 less than 20 is 19.</div>
<h4>Key model</h4><p>Objects and ten frames (add or take one counter), then the number track 10 to 20 (one step right or left).</p>
<h4>Avoid</h4><p>2 more, 2 less or bigger jumps; the empty number line (later steps). Counting the start number as the first step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count, shape, compare, parts and wholes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>After: 19 comes after 18.</li><li>Before: 9 comes before 10.</li><li>1 more within 10: 1 more than 6 is 7.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 more and 1 less within 10 is not secure, stay there. Run the WRM instructional assistant pre-teach: a ten frame, add or take 1 counter within 10, then count on and back on a track.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>1 more</b> = add 1: the next number (after)</li><li><b>1 less</b> = take 1: the number before</li><li><b>before · after</b>: point left for before, right for after</li></ul>
<h4>Teacher words</h4><ul><li>“1 more means add one: the next number.”</li><li>“1 less means take one: the number before.”</li><li>“Point to the number. Step one.”</li><li>“Now say it the other way round.”</li></ul>
<h4>Routine</h4><p>Point to it, step one, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>In a story: 13 balls and 1 more (14); 11 apples, eat 1 (10).</li><li>Then the ten frame in We Do: take 1 counter (1 less than 19 is 18), and say it both ways.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes more and less:</b> “More: add one, step right. Less: take one, step left.”</li><li><b>Counts all from 1:</b> “Start at 13. Say 13, then 14.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Finger on the number. 1 more: step right. 1 less: step left. Partner says the stem both ways.</p>
<h4>Watch for</h4><ul><li><b>Counts the start number (“16” as the first step):</b> “Point to 16. Move ONE box: 17.”</li><li><b>1 less than 20 is 21:</b> “Less is smaller. Step left: 19.”</li><li><b>Noor's number: steps the wrong way:</b> “14 is 1 MORE than Noor's number, so Noor's number is 1 less: 13.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “More or less: which way do we step?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Read every question aloud. Keep counters, ten frames and a 10 to 20 track on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 more and 1 less with objects and the track, and both stems. Leave Yousef's number and the “1 less than ___ is 1 more than ___” problem until forward 1 more and 1 less is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1 more than 17 is 18, 1 less than 20 is 19. Shows: 1 more and 1 less across 20.</li><li>13 is 1 more than 12, 12 is 1 less than 13. Shows: uses both stems.</li></ul>
<h4>Show call</h4><p>“1 more than my number is 14. What is my number?” (13.) Then “1 less than my number is 15.” (16.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“1 more than ___ is ___.” “1 less than ___ is ___.” “___ is 1 more than ___.”</p><h4>Support</h4><p>Counters, ten frames and a number track 10 to 20 on the tables.</p>""",
}

# ---------- Spaced warm-up: 4 boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Count the counters.<div class="vis">{tfn(8, cell=28)}</div>', a="8", slide="Count the counters.", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the circle.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the circle (in the middle)", slide="Circle the circle.", strand="Shape", when="last term", calc=False),
    dict(q=f'Circle the <b>bigger</b> number.{choices([12, 17])}', a="17", slide="Circle the bigger number: 12 or 17.", strand="Compare", when="last month", calc=False),
    dict(q=f'5 red and 3 yellow. How many in all?<div class="vis">{tfn(5, cell=28, add=3)}</div>', a="8",
         slide="5 red and 3 yellow. How many in all?", strand="Parts and wholes", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find 1 more and 1 less. We will use counters and a number track."
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 things from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frame: “I see ___.”",
    tier2="Read every box aloud. Let students touch and count real counters for box 1 and box 4.",
    watch="Counting a counter twice. Say: “Touch each one once. Count with me.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: 1 more, 1 less, before and after.",
    point="1 more is the next number; 1 less is the number before. On the track, 1 more is 1 step right and 1 less is 1 step left.",
    ell="Pre-teach 3 words: 1 more, 1 less, before and after. Point right for after, left for before. Students echo.",
    student="“1 more than ___ is ___. 1 less than ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: add or take a real counter first, then show it on the track. Keep the track up all lesson.")

for p, g in zip(L["prereq"], [
    _gd(point="The number after: count on 1.", say="“16, 17, 18. What comes after 18?”",
        ell="Choral count with a clap on each number. Frame: “After 18 comes 19.”", tier2="Point to each number on the track while counting.",
        watch="Circling 17 (the number before). Say: “After means count on. 18, then 19.”"),
    _gd(point="The number before: count back 1.", say="“What comes before 10?”",
        ell="Teach “before” with a left-hand point. Frame: “Before 10 comes 9.”", tier2="Count back on a track with a finger: 10, 9.",
        watch="Circling 11 (the number after). Say: “Before means count back. The number is smaller.”"),
    _gd(point="1 more within 10: add one, it is the next number.", say="“6 and 1 more?”",
        ell="Gesture “more”: add one finger. Frame: “1 more than 6 is 7.”", tier2="6 real counters on a ten frame. Add 1. Count on from 6: 7.",
        watch="Circling 5 (1 less). Say: “More means add one. Is 5 more than 6?”",
        stuck="Gate: if this fails, run the instructional assistant pre-teach (ten frame, 1 more and 1 less within 10) first."),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(point="1 more in a story: add one, the next number.", say="“13 and 1 more is 14.”", student="“1 more than 13 is 14.”",
        steps=["Count the balls in fives: 5, 10, 11, 12, 13.", "Point to the new ball.", "Say the next number: 14."],
        ell="Point to the yellow ring: “new, 1 more.” Students echo the stem.", tier2="Students take 13 cubes and add 1 cube.",
        watch="Counting all from 1. Say: “We know there are 13. Say 13, then the next number.”"),
    _gd(point="1 less in a story: take one, the number before.", say="“Hamad eats 1. 11, then 10.”", student="“1 less than 11 is 10.”",
        steps=["Count 11 apples.", "Cross out 1.", "Count back 1: 10."],
        ell="Gesture “take away”: lift one finger off. Frame: “1 less than 11 is 10.”", tier2="Students take 1 cube off a tower of 11 and count.",
        watch="Saying 12 (adding). Say: “Hamad eats 1. Are there more or fewer apples now?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(point="Ten frame: take 1 counter. 1 less than 19 is 18.", say="“10 and 9 is 19. Cross out 1.”", student="“1 less than 19 is 18. 18 is 1 less than 19.”",
        ell="Partners say the stem both ways, pointing to the crossed counter.", tier2="Real counters: take 1 off the second frame.",
        watch="Writing 20 (adding). Say: “Less means take one. Count back: 19, 18.”"),
    _gd(point="On the track, 1 more is 1 step right: the next number.", say="“Finger on 12. Step 1 to the right.”", student="“1 more than 12 is 13.”",
        ell="Point right and say “after”. Partners say the stem together.", tier2="Put a counter on 12 and slide it 1 box.",
        watch="Writing 11 (stepping left). Say: “More goes to the bigger numbers. Step right.”"),
    _gd(point="On the track, 1 less is 1 step left. Both digits change: 20, 19.", say="“Finger on 20. Step 1 to the left.”", student="“1 less than 20 is 19.”",
        ell="Point left and say “before”. Frame: “Before 20 comes 19.”", tier2="Count back on the track: 20, 19.",
        watch="Writing 21 or 10. Say: “Less is smaller. One step left: 19.”", reveals="1 less across a ten: both digits change."),
    _gd(point="Work backwards: 14 is 1 more than Noor's number, so Noor's number is 1 less: 13.", say="“14 is 1 more. So go 1 step back.”",
        student="“Noor's number is 13. 1 more than 13 is 14.”",
        ell="Read Noor's words twice. Point to 14, then step left. Frame: “Noor's number is ___.”", tier2="Forced choice: “Is Noor's number 13 or 15?” Then check with a counter.",
        watch="Answering 15 (stepping the wrong way). Say: “Check it: is 1 more than 15 equal to 14?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(point="1 more: 1 more child sits down. 14.", steps=["Count the children in fives: 5, 10, 13.", "1 more sits down.", "Say the next number: 14."],
        tell="“Count in fives first. Then say the next number.”", ell="Frame: “1 more than 13 is 14.”",
        tier2="Give 13 cubes and 1 more cube.", watch="Writing 13 (not adding). Say: “1 more child came. Is it more now?”"),
    _gd(point="1 less: 1 car goes. 14.", steps=["Count the cars: 5, 10, 15.", "1 car goes: cross it out.", "Say the number before: 14."],
        tell="“1 car goes, so there are fewer. Count back 1.”", ell="Gesture “goes”: wave goodbye. Frame: “1 less than 15 is 14.”",
        tier2="Line up 15 toy cars or cubes and take 1 away.", watch="Writing 16. Say: “A car goes away. More or fewer cars?”"),
    _gd(point="Track: 1 more than 14 is 1 step right: 15.", steps=["Find 14.", "Step 1 to the right.", "Color 15.", "Write 15."],
        tell="“1 more: step right. Color the number you land on.”", ell="Point right: “after”. Frame: “1 more than 14 is 15.”",
        tier2="Put a counter on 14, slide it 1 box, then color.", watch="Coloring 14 or 13. Say: “Start at 14. Move ONE box right.”"),
    _gd(point="★★ Add 1 counter in your head or draw it: 1 more than 17 is 18.", steps=["1 full frame: 10.", "Count on to 17.", "Draw 1 more counter.", "Write 18."],
        tell="“Draw the new counter in the next empty box.”", ell="Frame: “1 more than 17 is 18.”",
        tier2="Real counters on a ten frame: add 1.", watch="Writing 16 (taking). Say: “More: add one counter.”"),
    _gd(point="★★ Track: 1 less than 20 is 1 step left: 19.", steps=["Find 20.", "Step 1 to the left.", "Write 19."],
        tell="“Less: step left. Both digits change here.”", ell="Point left: “before”. Frame: “1 less than 20 is 19.”",
        tier2="Count back on fingers: 20, 19.", watch="Writing 21 or 10. Say: “One step left: the number before 20.”"),
    _gd(point="★★ The table: 1 less and 1 more than 15 (1 ten and 5 ones).", steps=["Count the base 10: 1 ten and 5 ones: 15.", "1 less: 14.", "1 more: 16."],
        tell="“Change a ONE, not the ten.”", ell="Point to the headings: “1 less”, “1 more”. Read them with students.",
        tier2="Build 15 with a rod and 5 cubes; take a cube, then add a cube.", watch="Writing 5 and 25 (changing the ten). Say: “1 is a small cube, not the rod.”"),
    _gd(point="★★★ Work backwards: 1 less than Yousef's number is 15, so the number is 16.", steps=["15 is 1 less than the number.", "So the number is 1 more than 15.", "Step right: 16.", "Check: 1 less than 16 is 15."],
        tell="“Check your answer: say the stem with your number.”", ell="Read Yousef's words twice. Frame: “Yousef's number is ___.”",
        tier2="Forced choice: 14 or 16? Check each with the track.", watch="Answering 14. Say: “Check: is 1 less than 14 equal to 15?”",
        reveals="Reasons backwards. Skip if overloaded."),
    _gd(point="★★★ Numbers 2 apart make it true: 1 less than 12 is 11, and 1 more than 10 is 11.", steps=["Pick a number, like 12.", "Find 1 less: 11.", "Find the number 1 more is 11: 10.", "Write 12 and 10."],
        tell="“Both sides must make the same number.”", ell="Frame: “1 less than 12 is 11. 1 more than 10 is 11.”",
        tier2="Give the first number (12). Students find the second with the track.", watch="Writing the same number twice (12 and 12). Say: “1 less than 12 is 11. 1 more than 12 is 13. Same?”",
        reveals="Sees that the 2 numbers are 2 apart. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(point="1 more than 17 is 18; 1 less than 20 is 19.", reveals="1 more and 1 less across 20.",
        ell="Read each line aloud. Point to “more” and “less”.", tier2="The track is on the sheet. No other help: this is the check.",
        watch="19 then 21 (mixing more and less). Note it: re-teach with counters tomorrow."),
    _gd(point="Say it both ways: 13 is 1 more than 12; 12 is 1 less than 13.", reveals="Uses both stems.",
        ell="Read both lines aloud.", tier2="Allow a finger on the track.",
        watch="Writing 14 and 11. Note it: practice saying the stem both ways."),
]): p["guide"] = g

intros(L,
    prereq=["In this problem we find the number after 18.", "In this problem we find the number before 10.", "In this problem we find 1 more than 6."],
    ido=["In this problem we find 1 more than 13.", "In this problem we find 1 less than 11."],
    wedo=["In this problem we find 1 less than 19.", "In this problem we find 1 more than 12 on the track.",
          "In this problem we find 1 less than 20 on the track.", "In this problem we find Noor's number."],
    youdo=["In this problem we find how many children.", "In this problem we find how many cars.", "In this problem we color 1 more than 14.",
           "In this problem we add 1 more counter.", "In this problem we find 1 less than 20.", "In this problem we find 1 less and 1 more than 15.",
           "In this problem we find Yousef's number.", "In this problem we complete the sentence."],
    exit=["In this problem we find 1 more and 1 less.", "In this problem we say it both ways."])

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
NT = lambda a, b, **k: dict(k="numbertrack", **{"from": a, "to": b}, **k)
TF = lambda n: {"k": "tenframe", "count": n, "frames": 2 if n > 10 else 1}


def _mo(a, less=False, story=None):
    """Support for 1 more / 1 less than a (cubes + ten frame drawing)."""
    b = a - 1 if less else a + 1
    w = "1 less" if less else "1 more"
    con = [f"Build {a} with cubes: a tower of 10 and {a - 10} more." if a > 10 else f"Put {a} cubes in a line.",
           "Take 1 cube away." if less else "Add 1 cube.", f"Count: {b}."]
    vis = [f"Draw a number track. Ring {a}.", f"Draw 1 hop to the {'left' if less else 'right'}.", f"Write {b}."]
    say = (f"“We took 1 away, so there is 1 fewer. {w} than {a} is {b}, the number before.”" if less
           else f"“We added 1, so there is 1 more. {w} than {a} is {b}, the next number.”")
    return dict(concrete=con, visual=vis, say=say, tools=[TF(a), NT(max(a - 3, 0), min(a + 3, 20), marker=a)])


_SUP = {
    "prereq": [
        dict(concrete=["Lay number cards 16 to 20 in a row.", "Point to 18.", "Pick up the next card: 19."],
             visual=["Draw a track 16 to 20. Ring 18.", "Hop 1 box right: 19."], say="“After means the next number when we count: 18, 19.”",
             tools=[NT(15, 20, marker=18), {"k": "numcards", "from": 15, "to": 20}]),
        dict(concrete=["Lay number cards 7 to 12 in a row.", "Point to 10.", "Pick up the card just before: 9."],
             visual=["Draw a track 7 to 12. Ring 10.", "Hop 1 box left: 9."], say="“Before means the number we say just before: 9, 10.”",
             tools=[NT(7, 12, marker=10), {"k": "numcards", "from": 7, "to": 12}]),
        _mo(6),
    ],
    "ido": [_mo(13), _mo(11, less=True)],
    "wedo": [_mo(19, less=True), _mo(12), _mo(20, less=True),
             dict(concrete=["Put a counter on 14 on a floor track.", "1 more than Noor's number is 14, so step 1 back.", "Read the box: 13. Check: 13 and 1 more is 14."],
                  visual=["Draw a track 10 to 15. Ring 14.", "Draw 1 hop left to 13.", "Write 13."],
                  say="“14 is 1 more. So Noor's number is 1 less: 13.”", tools=[NT(10, 15, marker=14), TF(13)])],
    "youdo": [_mo(13), _mo(15, less=True), _mo(14), _mo(17), _mo(20, less=True),
              dict(concrete=["Build 15: 1 rod (10) and 5 cubes.", "Take 1 cube: 14. Put it back.", "Add 1 cube: 16."],
                   visual=["Draw a track 13 to 17. Ring 15.", "Hop left: 14. Hop right: 16.", "Write 14 and 16."],
                   say="“Only the ones change. 1 less is 14. 1 more is 16.”", tools=[{"k": "bundles", "tens": 1, "ones": 5}, NT(13, 17, marker=15)]),
              dict(concrete=["Put a counter on 15 on a floor track.", "15 is 1 less than Yousef's number, so step 1 forward.", "Read the box: 16. Check: 1 less than 16 is 15."],
                   visual=["Draw a track 13 to 17. Ring 15.", "Draw 1 hop right to 16.", "Write 16."],
                   say="“15 is 1 less. So Yousef's number is 1 more: 16.”", tools=[NT(13, 17, marker=15), TF(16)]),
              dict(concrete=["Put counters on 10, 11 and 12 on a track.", "Hop from 12 one step left: 11.", "Hop from 10 one step right: 11. Both land on 11."],
                   visual=["Draw a track 10 to 12.", "Draw a hop left from 12 and a hop right from 10.", "Both hops meet at 11."],
                   say="“1 less than 12 is 11. 1 more than 10 is 11. They are the same.”", tools=[NT(10, 20, marker=11)])],
    "exit": [dict(concrete=["Make 17 with cubes. Add 1: 18.", "Make 20 with cubes. Take 1: 19."],
                  visual=["On the track, ring 17 and hop right: 18.", "Ring 20 and hop left: 19."],
                  say="“More: add 1, step right. Less: take 1, step left.”", tools=[NT(14, 20, marker=17), TF(20)]),
             dict(concrete=["Make 12 with cubes. Add 1: 13. So 13 is 1 more than 12.", "Take 1 off 13: 12. So 12 is 1 less than 13."],
                  visual=["Draw a track 11 to 14.", "Ring 12 and 13. Draw a hop each way."],
                  say="“12 and 13 are next to each other. 13 is 1 more. 12 is 1 less.”", tools=[NT(11, 14, marker=12)])],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Count the full row: 5.", "Count on: 6, 7, 8.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 counters.”", tier2="Count real counters on a ten frame.",
        watch="Counting the empty boxes. Say: “Count only the red counters.”", tools=[TF(8)],
        support=dict(concrete=["Put 8 counters on a ten frame.", "Touch each one once and count.", "Say the last number: 8."],
                     visual=["Draw a ten frame. Draw 5 dots on top and 3 below.", "5 and 3 more: 8."], say="“5 on top, then 6, 7, 8. There are 8.”",
                     tools=[TF(8), {"k": "counters", "n": 8}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round shape with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
        tier2="Hold a real circle, square and triangle. Trace the edges.", watch="Circling the square. Say: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=dict(concrete=["Give a square, circle and triangle block.", "Run a finger around each edge.", "The circle has no corners."],
                     visual=["Put a dot on each corner.", "The shape with 0 dots is the circle."], say="“A circle is round. It has no corners.”",
                     tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we compare 12 and 17.", steps=["Find 12 and 17 on the track.", "The one further on is bigger.", "Circle 17."],
        point="17 comes after 12 when we count, so 17 is bigger.", ell="Frame: “17 is bigger than 12.”", tier2="Count on a 0 to 20 track with a finger.",
        watch="Circling 12. Say: “Which do we say later when we count?”", tools=[{"k": "compare", "a": 12, "b": 17}],
        support=dict(concrete=["Build towers of 12 and 17 cubes.", "Stand them side by side.", "The taller tower is 17."],
                     visual=["Draw a track 10 to 20.", "Ring 12 and 17. 17 is further along."], say="“17 has more. 17 is bigger than 12.”",
                     tools=[{"k": "compare", "a": 12, "b": 17}, NT(10, 20)])),
    _gd(intro="In this box we put 5 and 3 together.", steps=["Count the red: 5.", "Count on the yellow: 6, 7, 8.", "Write 8."],
        point="5 and 3 make 8: the parts go together to make the whole.", ell="Frame: “5 and 3 make 8.”", tier2="Use red and yellow counters on a ten frame.",
        watch="Writing 3 or 5 (one part). Say: “How many in all? Count them all.”", tools=[{"k": "tenframe", "count": 8}],
        support=dict(concrete=["Put 5 red counters on a ten frame.", "Add 3 yellow counters.", "Count all: 8."],
                     visual=["Draw a part-whole: parts 5 and 3.", "Draw 5 dots and 3 dots. Count all: 8."], say="“5 and 3 more make 8 in all.”",
                     tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}, {"k": "dotcards", "n": 8, "parts": [5, 3]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "sorter", "items": ["square", "circle", "triangle"], "groups": ["curved", "straight sides"]}],
        [{"k": "cube", "towers": [12, 17, 12]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [12, 17, 12]}, {"k": "compare", "a": 12, "b": 17}],
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 15, "to": 20, "marker": 18}, {"k": "numberline", "from": 15, "to": 20, "labels": "all", "marks": [18]}, {"k": "numcards", "from": 15, "to": 20}],
        [{"k": "numbertrack", "from": 7, "to": 12, "marker": 10}, {"k": "numberline", "from": 7, "to": 12, "labels": "all", "marks": [10]}, {"k": "numcards", "from": 7, "to": 12}],
        [{"k": "tenframe", "count": 6, "frames": 1}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 13, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 17, "hide": [14], "marker": 13}, {"k": "storymat", "scene": "beach", "item": "ball", "start": 13, "change": 1, "action": "join"}],
        [{"k": "tenframe", "count": 11, "frames": 2}, {"k": "numbertrack", "from": 7, "to": 14, "hide": [10], "marker": 11}, {"k": "storymat", "scene": "plate", "item": "apple", "start": 11, "change": 1, "action": "leave"}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 19, "frames": 2}, {"k": "numbertrack", "from": 15, "to": 20, "hide": [18], "marker": 19}, {"k": "rekenrek", "beads": 20, "show": 19}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 9, "to": 16, "hide": [13], "marker": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
        [{"k": "numbertrack", "from": 10, "to": 15, "marker": 14}, {"k": "numberline", "from": 10, "to": 15, "labels": "all", "marks": [14]}, {"k": "numcards", "from": 10, "to": 15}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 13, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 17, "hide": [14], "marker": 13}, {"k": "storymat", "scene": "bus", "item": "child", "start": 13, "change": 1, "action": "join"}],
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "numbertrack", "from": 11, "to": 18, "hide": [14], "marker": 15}, {"k": "storymat", "scene": "plate", "item": "car", "start": 15, "change": 1, "action": "leave"}],
        [{"k": "tenframe", "count": 14, "frames": 2}, {"k": "numbertrack", "from": 11, "to": 18, "hide": [15], "marker": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "tenframe", "count": 17, "frames": 2}, {"k": "numbertrack", "from": 14, "to": 20, "hide": [18], "marker": 17}, {"k": "rekenrek", "beads": 20, "show": 17}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
        [{"k": "bundles", "tens": 1, "ones": 5}, {"k": "numbertrack", "from": 12, "to": 19, "hide": [16], "marker": 15}, {"k": "tenframe", "count": 15, "frames": 2}],
        [{"k": "numbertrack", "from": 13, "to": 17, "marker": 15}, {"k": "numberline", "from": 13, "to": 17, "labels": "all", "marks": [15]}, {"k": "numcards", "from": 13, "to": 17}],
        [{"k": "numbertrack", "from": 10, "to": 20, "marker": 11}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [11]}, {"k": "numcards", "from": 10, "to": 20}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 14, "to": 20, "hide": [18], "marker": 17}, {"k": "tenframe", "count": 17, "frames": 2}, {"k": "numberline", "from": 14, "to": 20, "labels": "all", "marks": [17]}],
        [{"k": "numbertrack", "from": 11, "to": 14, "marker": 12}, {"k": "numberline", "from": 11, "to": 14, "labels": "all", "marks": [12]}, {"k": "numcards", "from": 11, "to": 14}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 5, "count2": 3}),
        ({"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "sorter", "items": ["square", "circle", "triangle"], "groups": ["curved", "straight sides"]}),
        ({"k": "cube", "towers": [12, 17]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}),
        ({"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 8, "parts": [5, 3]}),
    ],
    "prereq": [
        ({"k": "numcards", "from": 15, "to": 20}, {"k": "numbertrack", "from": 16, "to": 20, "marker": 18}),
        ({"k": "numcards", "from": 7, "to": 12}, {"k": "numbertrack", "from": 7, "to": 12, "marker": 10}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}),
    ],
    "ido": [
        ({"k": "cube", "towers": [10, 3]}, {"k": "numbertrack", "from": 10, "to": 17, "hide": [14], "marker": 13}),
        ({"k": "cube", "towers": [10, 1]}, {"k": "numbertrack", "from": 7, "to": 14, "hide": [10], "marker": 11}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [10, 9]}, {"k": "numbertrack", "from": 15, "to": 20, "hide": [18], "marker": 19}),
        ({"k": "cube", "towers": [10, 2]}, {"k": "numbertrack", "from": 9, "to": 16, "hide": [13], "marker": 12}),
        ({"k": "cube", "towers": [10, 10]}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}),
        ({"k": "numbertrack", "from": 10, "to": 15, "marker": 14}, {"k": "numberline", "from": 10, "to": 15, "labels": "all", "marks": [14]}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [10, 3]}, {"k": "numbertrack", "from": 10, "to": 17, "hide": [14], "marker": 13}),
        ({"k": "cube", "towers": [10, 5]}, {"k": "numbertrack", "from": 11, "to": 18, "hide": [14], "marker": 15}),
        ({"k": "cube", "towers": [10, 4]}, {"k": "numbertrack", "from": 11, "to": 18, "hide": [15], "marker": 14}),
        ({"k": "cube", "towers": [10, 7]}, {"k": "numbertrack", "from": 14, "to": 20, "hide": [18], "marker": 17}),
        ({"k": "cube", "towers": [10, 10]}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [19], "marker": 20}),
        ({"k": "bundles", "tens": 1, "ones": 5}, {"k": "numbertrack", "from": 13, "to": 17, "marker": 15}),
        ({"k": "numbertrack", "from": 13, "to": 17, "marker": 15}, {"k": "numberline", "from": 13, "to": 17, "labels": "all", "marks": [15]}),
        ({"k": "numbertrack", "from": 10, "to": 12}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 11}),
    ],
    "exit": [
        ({"k": "cube", "n": 17}, {"k": "numbertrack", "from": 17, "to": 18, "marker": 17}),
        ({"k": "cube", "n": 12}, {"k": "numbertrack", "from": 11, "to": 14, "marker": 12}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 17], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'cube', 'towers': [12, 17, 12]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 19], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'marker': 18}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 11], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 7, 'to': 12, 'marker': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 6, 'frames': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 1 more than 13 is 14.', tool={'k': 'tenframe', 'count': 13, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 1 less than 11 is 10.', tool={'k': 'tenframe', 'count': 11, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 1 less than 19 is 18.', tool={'k': 'tenframe', 'count': 19, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 1 more than 12 is 13.', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 1 less than 20 is 19.', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13. 1 more than 13 is 14.', tool={'k': 'numbertrack', 'from': 10, 'to': 15, 'marker': 14}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 1 more than 13 is 14.', tool={'k': 'tenframe', 'count': 13, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 1 less than 15 is 14.', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: Color 15. 1 more than 14 is 15.', tool={'k': 'tenframe', 'count': 14, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 1 more than 17 is 18.', tool={'k': 'tenframe', 'count': 17, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 1 less than 20 is 19.', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='say', prompt='Say the answer.', frame='14 and ___', correct_when='Says it (or points while the adult says it): 14 and 16', tool={'k': 'bundles', 'tens': 1, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16. 1 less than 16 is 15.', tool={'k': 'numbertrack', 'from': 13, 'to': 17, 'marker': 15}),
        dict(mode='say', prompt='Say the number sentence.', frame='Any 2 numbers 2 apart: 12 and 10, or 15 and ___.', correct_when='Says it (or points while the adult says it): Any 2 numbers 2 apart: 12 and 10 (both make 11), or 15 and 13 (both make 14).', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'marker': 11}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='18 and ___', correct_when='Says it (or points while the adult says it): 18 and 19', tool={'k': 'numbertrack', 'from': 14, 'to': 20, 'hide': [18], 'marker': 17}),
        dict(mode='say', prompt='Say the numbers.', frame='12 · ___', correct_when='Says it (or points while the adult says it): 12 · 13', tool={'k': 'numbertrack', 'from': 11, 'to': 14, 'marker': 12}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

_KIND = {"ball": ("ball", "balls"), "car": ("car", "cars"), "apple": ("apple", "apples")}


def _story(name, he, kind, n, stars=None, done=False):
    """the I Do 1 type: a 1 more story with objects in fives (the new one in a yellow ring). done: the first step is written."""
    one, many = _KIND[kind]
    work = fr((f"{n} and 1 more. " if done else "") + f"1 more than {n} is {{B}}.")   # one line, so the slide does not clip
    p = dict(prompt=f"{name} has {n} {many}. {he} gets 1 more {one}. How many {many} now?", svg=objs(kind, n, add=1), work=work, a=f"1 more than {n} is {n + 1}.")
    if stars: p["stars"] = stars
    best = [{"k": "tenframe", "count": n, "frames": 2}, {"k": "numbertrack", "from": n - 3, "to": min(20, n + 4), "hide": [n + 1], "marker": n},
            {"k": "storymat", "scene": "plate", "item": kind, "start": n, "change": 1, "action": "join"}]
    tools = ({"k": "cube", "towers": [10, n - 10]}, {"k": "numbertrack", "from": n - 3, "to": min(20, n + 4), "hide": [n + 1], "marker": n})
    np = dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[n, n + 1, n + 2], answer=n + 1,
              correct_when=f'Shows the {n + 1} card: 1 more than {n} is {n + 1}.', tool={'k': 'tenframe', 'count': n, 'frames': 2})
    return p, _mo(n), best, tools, np


_ON = "Reteach the prerequisite: 1 more within 10. Put 6 counters on a ten frame, add 1, count on: 6, 7."
_BK = "Reteach the prerequisite: 1 less within 10. Put 8 counters on a ten frame, take 1, count back: 8, 7."
_F5 = "Reteach the prerequisite: count in fives. Touch each row of 5: 5, 10, 15."
# decision 7: a partly worked We Do 1 (the I Do 1 type): Aisha's 16 balls; the first step is written, students write 17
p, sup, best, tools, np = _story("Aisha", "She", "ball", 16, done=True)
p["notes"] = "Partly worked: the first step (16 and 1 more) is written. Students count on and write 17."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="16 balls and 1 more is the next number: 17.",
                 steps=["Read the first step together: 16 and 1 more.", "Count in fives: 5, 10, 15, 16. Touch the new ball: 17.", "Students write 17 in the box."],
                 say="“Aisha has 16 balls. She gets 1 more. 16 ... ?”", student="“1 more than 16 is 17.”",
                 ell="Point to the yellow ring: “new, 1 more.” Frame: “1 more than 16 is ___.”", tier2="Take 16 cubes and add 1 cube.",
                 watch="Writing 16 (not adding). Response: “Aisha gets 1 more. Count the new ball too.”", stuck=_F5, tools=[{"k": "tenframe", "count": 16, "frames": 2}, NT(13, 20, marker=16)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (a 1 more story with objects): 13 children, and new Rami's cars and Salma's apples
for args, at in ((("Rami", "He", "car", 11), 1), (("Salma", "She", "apple", 17), 2)):
    p, sup, best, tools, np = _story(*args, stars=1)
    n = args[3]
    add_problem(L, "youdo", p,
                dict(intro=f"In this problem we find how many {_KIND[args[2]][1]}.", point=f"★ 1 more: {n} and 1 more is {n + 1}.",
                     steps=[f"Count in fives: 5, 10, then on to {n}.", "1 more comes.", f"Say the next number: {n + 1}."],
                     tell="“Count in fives first. Then say the next number.”", ell=f"Frame: “1 more than {n} is {n + 1}.”", tier2=f"Give {n} cubes and 1 more cube.",
                     watch=f"Writing {n} (not adding). Say: “1 more came. Is it more now?”", stuck=_F5, tools=[{"k": "tenframe", "count": n, "frames": 2}, NT(n - 3, min(20, n + 3), marker=n)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: the number after. Count along a 10 to 20 track, pointing to each box."),
               (None, "Reteach the prerequisite: the number before. Count back along a 0 to 10 track, pointing."), (None, None)],
    "ido": [(None, _F5), (None, _BK)],
    "wedo": [(None, None), (None, _BK), (None, "Reteach the prerequisite: more is right. Put a counter on a track and slide it 1 box right."),
             (None, "Reteach the prerequisite: less is left. Put a counter on a track and slide it 1 box left."),
             (None, "Reteach the prerequisite: 1 more and 1 less within 10. Use counters: 6 and 1 more is 7, so 6 is 1 less than 7.")],
    "youdo": [(None, _F5), (None, None), (None, None), (None, _BK), (None, "Reteach the prerequisite: more is right. Slide a counter 1 box right on a track."),
              (None, _ON), (None, "Reteach the prerequisite: count back across 20: 20, 19 on a track."),
              (None, "Reteach the prerequisite: a rod is 10, a cube is 1. Build 15 and move 1 cube."),
              (None, "Reteach the prerequisite: 1 more and 1 less within 10, with a counter on a track."),
              (None, "Reteach the prerequisite: 1 more and 1 less within 10, with a counter on a track.")],
    "exit": [("“Read it yourself. Use the track.”", _ON), ("“Read it yourself. Say it both ways.”", "Reteach the prerequisite: numbers next to each other. Make 12 and 13 with cubes.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “1 more” stories
