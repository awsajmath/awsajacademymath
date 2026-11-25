"""Kindergarten · 1 more and 1 less (within 20).
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 7 teaching slides, worksheet, TA pre-teach, answers,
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
        dict(prompt="Sam has 13 balls. Sam gets 1 more. How many now?", svg=objs("ball", 13, add=1), work=fr("1 more than 13 is {B}."),
             a="1 more than 13 is 14.",
             notes="DO: Count the balls in fives: 5, 10, 11, 12, 13. Point to the yellow ring: 'Sam gets 1 more.' SAY: '13 and 1 more is the next number: 14. 1 more than 13 is 14.'"),
        dict(prompt="Max has 11 apples. Max eats 1. How many now?", svg=objs("apple", 11, take=1), work=fr("1 less than 11 is {B}."),
             a="1 less than 11 is 10.",
             notes="DO: Count 11 apples. Cross out 1: 'Max eats 1.' Count back: 11, 10. SAY: '1 less is the number before. 1 less than 11 is 10.'"),
    ],
    wedo=[
        dict(prompt="What is 1 less than 19?", svg=tfn(19, cell=40, per=2, take=1), work=fr(LESS.replace("{S}", "19")),
             a="1 less than 19 is 18.",
             notes="ASK: 'How many counters? 10 and 9 is 19.' Partners cross out 1. 'How many now?' 18. Partners say: '1 less than 19 is 18. 18 is 1 less than 19.'"),
        dict(prompt="Use the track. What is 1 more than 12?", svg=T(ring=(12,), lo=10, hi=15), work=fr("1 more than 12 is {B}."), a="1 more than 12 is 13.",
             notes="ASK: 'Finger on 12. 1 more is 1 step which way?' (right, the next number). Step 1: 13. Partners: '1 more than 12 is 13.'"),
        dict(prompt="Use the track. What is 1 less than 20?", svg=T(ring=(20,), lo=15, hi=20), work=fr("1 less than 20 is {B}."), a="1 less than 20 is 19.",
             notes="ASK: 'Finger on 20. 1 less is 1 step which way?' (left, the number before). 19. SAY: 'Both digits change here: 20, 19.'"),
        dict(prompt="Mo says: “1 more than my number is 14.” What is Mo's number?", svg=T(ring=(14,)), work=fr("Mo's number is {B}."),
             a="13. 1 more than 13 is 14.",
             notes="ASK: '14 is 1 more than Mo's number. So Mo's number is 1 step back from 14.' Finger on 14, step left: 13. Check: '1 more than 13 is 14.'"),
    ],
    youdo=[
        dict(stars=1, prompt="13 children sit down. 1 more child sits down. How many now?", svg=objs("child", 13, add=1),
             work=fr("1 more than 13 is {B}."), a="1 more than 13 is 14."),
        dict(stars=1, prompt="There are 15 cars. 1 car goes. How many now?", svg=objs("car", 15, take=1),
             work=fr("1 less than 15 is {B}."), a="1 less than 15 is 14."),
        dict(stars=1, prompt="Color 1 more than 14 on the track.", svg=T(ring=(14,), lo=12, hi=17), work=fr("1 more than 14 is {B}."), a="Color 15. 1 more than 14 is 15."),
        dict(stars=2, prompt="Add 1 more. How many now?", svg=tfn(17, cell=40, per=2), work=fr("1 more than 17 is {B}."), a="1 more than 17 is 18."),
        dict(stars=2, prompt="Use the track. Find 1 less than 20.", svg=T(lo=15, hi=20), work=fr("1 less than 20 is {B}."), a="1 less than 20 is 19."),
        dict(stars=2, prompt="Write 1 less and 1 more than 15.", svg=ml3(15, s=13), a="14 and 16"),
        dict(stars=3, prompt="Alex says: “1 less than my number is 15.” What is Alex's number?", svg=T(ring=(15,)),
             work=fr("Alex's number is {B}."), a="16. 1 less than 16 is 15."),
        dict(stars=3, prompt="Complete the sentence.", svg=T(cell=54, h=54, fs=25),
             work=fr("1 less than {B} is 1 more than {B}."), a="Any 2 numbers 2 apart: 12 and 10 (both make 11), or 15 and 13 (both make 14)."),
    ],
    exit=[
        dict(wide=True, prompt="Fill in the numbers.", svg=T(lo=14), work=frs("1 more than 17 is {B}.", "1 less than 20 is {B}."), a="18 and 19"),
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
<div class="dnm"><b>Gate:</b> if 1 more and 1 less within 10 is not secure, stay there. Run the WRM TA pre-teach: a ten frame, add or take 1 counter within 10, then count on and back on a track.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>1 more</b> = add 1: the next number (after)</li><li><b>1 less</b> = take 1: the number before</li><li><b>before · after</b>: point left for before, right for after</li></ul>
<h4>Teacher words</h4><ul><li>“1 more means add one: the next number.”</li><li>“1 less means take one: the number before.”</li><li>“Point to the number. Step one.”</li><li>“Now say it the other way round.”</li></ul>
<h4>Routine</h4><p>Point to it, step one, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>In a story: 13 balls and 1 more (14); 11 apples, eat 1 (10).</li><li>Then the ten frame in We Do: take 1 counter (1 less than 19 is 18), and say it both ways.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes more and less:</b> “More: add one, step right. Less: take one, step left.”</li><li><b>Counts all from 1:</b> “Start at 13. Say 13, then 14.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Finger on the number. 1 more: step right. 1 less: step left. Partner says the stem both ways.</p>
<h4>Watch for</h4><ul><li><b>Counts the start number (“16” as the first step):</b> “Point to 16. Move ONE box: 17.”</li><li><b>1 less than 20 is 21:</b> “Less is smaller. Step left: 19.”</li><li><b>Mo's number: steps the wrong way:</b> “14 is 1 MORE than Mo's number, so Mo's number is 1 less: 13.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “More or less: which way do we step?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Read every question aloud. Keep counters, ten frames and a 10 to 20 track on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 more and 1 less with objects and the track, and both stems. Leave Alex's number and the “1 less than ___ is 1 more than ___” problem until forward 1 more and 1 less is secure.</p>""",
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
        stuck="Gate: if this fails, run the TA pre-teach (ten frame, 1 more and 1 less within 10) first."),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(point="1 more in a story: add one, the next number.", say="“13 and 1 more is 14.”", student="“1 more than 13 is 14.”",
        steps="1. Count the balls in fives: 5, 10, 11, 12, 13. 2. Point to the new ball. 3. Say the next number: 14.",
        ell="Point to the yellow ring: “new, 1 more.” Students echo the stem.", tier2="Students take 13 cubes and add 1 cube.",
        watch="Counting all from 1. Say: “We know there are 13. Say 13, then the next number.”"),
    _gd(point="1 less in a story: take one, the number before.", say="“Max eats 1. 11, then 10.”", student="“1 less than 11 is 10.”",
        steps="1. Count 11 apples. 2. Cross out 1. 3. Count back 1: 10.",
        ell="Gesture “take away”: lift one finger off. Frame: “1 less than 11 is 10.”", tier2="Students take 1 cube off a tower of 11 and count.",
        watch="Saying 12 (adding). Say: “Max eats 1. Are there more or fewer apples now?”"),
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
    _gd(point="Work backwards: 14 is 1 more than Mo's number, so Mo's number is 1 less: 13.", say="“14 is 1 more. So go 1 step back.”",
        student="“Mo's number is 13. 1 more than 13 is 14.”",
        ell="Read Mo's words twice. Point to 14, then step left. Frame: “Mo's number is ___.”", tier2="Forced choice: “Is Mo's number 13 or 15?” Then check with a counter.",
        watch="Answering 15 (stepping the wrong way). Say: “Check it: is 1 more than 15 equal to 14?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(point="1 more: 1 more child sits down. 14.", steps="1. Count the children in fives: 5, 10, 13. 2. 1 more sits down. 3. Say the next number: 14.",
        tell="“Count in fives first. Then say the next number.”", ell="Frame: “1 more than 13 is 14.”",
        tier2="Give 13 cubes and 1 more cube.", watch="Writing 13 (not adding). Say: “1 more child came. Is it more now?”"),
    _gd(point="1 less: 1 car goes. 14.", steps="1. Count the cars: 5, 10, 15. 2. 1 car goes: cross it out. 3. Say the number before: 14.",
        tell="“1 car goes, so there are fewer. Count back 1.”", ell="Gesture “goes”: wave goodbye. Frame: “1 less than 15 is 14.”",
        tier2="Line up 15 toy cars or cubes and take 1 away.", watch="Writing 16. Say: “A car goes away. More or fewer cars?”"),
    _gd(point="Track: 1 more than 14 is 1 step right: 15.", steps="1. Find 14. 2. Step 1 to the right. 3. Color 15. 4. Write 15.",
        tell="“1 more: step right. Color the number you land on.”", ell="Point right: “after”. Frame: “1 more than 14 is 15.”",
        tier2="Put a counter on 14, slide it 1 box, then color.", watch="Coloring 14 or 13. Say: “Start at 14. Move ONE box right.”"),
    _gd(point="★★ Add 1 counter in your head or draw it: 1 more than 17 is 18.", steps="1. 1 full frame: 10. 2. Count on to 17. 3. Draw 1 more counter. 4. Write 18.",
        tell="“Draw the new counter in the next empty box.”", ell="Frame: “1 more than 17 is 18.”",
        tier2="Real counters on a ten frame: add 1.", watch="Writing 16 (taking). Say: “More: add one counter.”"),
    _gd(point="★★ Track: 1 less than 20 is 1 step left: 19.", steps="1. Find 20. 2. Step 1 to the left. 3. Write 19.",
        tell="“Less: step left. Both digits change here.”", ell="Point left: “before”. Frame: “1 less than 20 is 19.”",
        tier2="Count back on fingers: 20, 19.", watch="Writing 21 or 10. Say: “One step left: the number before 20.”"),
    _gd(point="★★ The table: 1 less and 1 more than 15 (1 ten and 5 ones).", steps="1. Count the base 10: 1 ten and 5 ones: 15. 2. 1 less: 14. 3. 1 more: 16.",
        tell="“Change a ONE, not the ten.”", ell="Point to the headings: “1 less”, “1 more”. Read them with students.",
        tier2="Build 15 with a rod and 5 cubes; take a cube, then add a cube.", watch="Writing 5 and 25 (changing the ten). Say: “1 is a small cube, not the rod.”"),
    _gd(point="★★★ Work backwards: 1 less than Alex's number is 15, so the number is 16.", steps="1. 15 is 1 less than the number. 2. So the number is 1 more than 15. 3. Step right: 16. 4. Check: 1 less than 16 is 15.",
        tell="“Check your answer: say the stem with your number.”", ell="Read Alex's words twice. Frame: “Alex's number is ___.”",
        tier2="Forced choice: 14 or 16? Check each with the track.", watch="Answering 14. Say: “Check: is 1 less than 14 equal to 15?”",
        reveals="Reasons backwards. Skip if overloaded."),
    _gd(point="★★★ Numbers 2 apart make it true: 1 less than 12 is 11, and 1 more than 10 is 11.", steps="1. Pick a number, like 12. 2. Find 1 less: 11. 3. Find the number 1 more is 11: 10. 4. Write 12 and 10.",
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
          "In this problem we find 1 less than 20 on the track.", "In this problem we find Mo's number."],
    youdo=["In this problem we find how many children.", "In this problem we find how many cars.", "In this problem we color 1 more than 14.",
           "In this problem we add 1 more counter.", "In this problem we find 1 less than 20.", "In this problem we find 1 less and 1 more than 15.",
           "In this problem we find Alex's number.", "In this problem we complete the sentence."],
    exit=["In this problem we find 1 more and 1 less.", "In this problem we say it both ways."])
