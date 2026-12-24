"""G3 · Subtract two 4-digit numbers - no exchange.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 5 teaching slides, worksheet, TA pre-teach, answers and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a Th | H | T | O chart with ONLY the greater number as
place value counters (the counters taken away are crossed out), the column method on squared paper (place headings,
digits lined up, write-in squares), a part-whole model and a comparison bar model. Helpers: defs/_yb27.py."""
import re
import svg
from lessons import BOX, SBOX, choices, lines, _gd, money_svg
from defs._cc_b2 import finish
from defs._yb24 import finish as nofrac
from defs._yb18 import big, fr, TF, pick
from defs.g3_add_up_to_two_4_digit_numbers_no_exchange import colsum, side
from defs._yb27 import cstack, pvsub, cmpbars, SUBT, PVT, CMPT

S = lambda a, b, **k: colsum(a, b, op="−", **k)


def noans(s):
    """a column picture without its answer row: a wrong layout that cannot be solved."""
    s = re.sub(r'<rect [^>]*stroke-width="2.2"/>', "", s).replace(' data-write="1"', "")
    return s.replace('viewBox="0 0 231 181" width="231" height="181"', 'viewBox="0 0 231 134" width="231" height="134"')



L = dict(
    id="G3_Subtract_two_4_digit_numbers_no_exchange", warm_h=30, check_h=48,
    tools=["pvchart", "column", "barmodel", "partwhole", "pv100"],
    grade="Grade 3",
    title="Subtract two 4-digit numbers - no exchange",
    ican="I can subtract two 4-digit numbers with the column method.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 5",
    student_intro="In this lesson we will subtract two 4-digit numbers. We line up the digits and start with the ones.",
    warm4=[
        dict(q=big("6 × 8 ="), a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'What time is it?<div class="vis">{svg.clock(3, 45, r=58)}</div>{fr("{B}")}', a="3:45 (quarter to 4)",
             slide="What time does the clock show?", strand="Time", when="last term"),
        dict(q=f'Count the money.<div class="vis">{money_svg([10, 5], [50, 25], grade="Grade 2")}</div>{fr("QR {B} and {B} dh")}', a="QR 15 and 75 dh",
             slide="Count the money: QR 10, QR 5, 50 dh, 25 dh. QR ___ and ___ dh", strand="Money", when="last month"),
        dict(q=f'Compare. Write &lt;, &gt; or =.{big("3/8 {B} 5/8")}', a="3/8 < 5/8", slide="Compare 3/8 and 5/8: <, > or =",
             strand="Fractions", when="last week"),
    ],
    prereq=[
        dict(q=f'Subtract.<div class="vis">{S(753, 242, heads=False, ans_col=3, sq=44)}</div>', a="511",
             slide="753 − 242 = ___ (column method)"),
        dict(q=f'How many hundreds are in 4,562?{choices(["4", "5", "6", "2"])}', a="5", slide="4,562: how many hundreds?"),
        dict(q=big(f"8 − 3 = {BOX}"), a="5", slide="8 − 3 = ___"),
    ],
    intro=dict(
        vocab=[("subtract", "take away the bottom number from the top number"),
               ("column method", "line up the digits; start with the ones"),
               ("difference", "the answer when we subtract")],
        svg=side(pvsub(4562, 3152, cw=126, r=11), S(4562, 3152, ans=1410, sq=46)),
        rule="Make only the greater number. Line up the digits. Start with the ones. Subtract each place.",
        stem="___ ones subtract ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(wide=True, prompt="Subtract 7,438 − 7,206. Use the place value chart.", svg=cstack(pvsub(7438, 7206, cw=130, r=11), S(7438, 7206, sq=46)),
             a="232"),
        dict(prompt="Subtract 5,647 − 2,406.", svg=S(5647, 2406), a="3,241"),
        dict(prompt="Ali walks 8,850 steps. Huda walks 4,810 steps. How many more steps does Ali walk?",
             svg=cmpbars("Ali", 8850, "Huda", 4810), work=fr(f"8,850 − 4,810 = {BOX}"), a="4,040 steps"),
    ],
    wedo=[
        dict(wide=True, prompt="Subtract 2,154 − 1,021. Make only 2,154. Cross out 1,021.", svg=cstack(pvsub(2154, 1021, cw=130, r=11), S(2154, 1021, sq=46)),
             a="1,133"),
        dict(prompt="Khadija writes 2,815 − 514 like this. Is Khadija correct? Explain why.", svg=noans(S(2815, 514, shift_b=1, ans=None)),
             work=choices(["Yes", "No"]) + fr(f"2,815 − 514 = {BOX}"),
             a="No. 514 has no thousands: the 4 goes under the ones. 2,815 − 514 = 2,301."),
        dict(prompt="True or false? Circle one.", work=big("6,293 − 190 = 6,103") + TF,
             a="True. 3 − 0 = 3, 9 − 9 = 0, 2 − 1 = 1, 6: 6,103."),
        dict(prompt="3,658 tickets are sold. 3,443 tickets are for home fans. How many tickets are for away fans?",
             svg=svg.part_whole("3,658", ["3,443", None], r=46), work=fr(f"{BOX} tickets"), a="215 tickets"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract 9,316 − 7,205.", svg=S(9316, 7205), a="2,111"),
        dict(stars=1, prompt="Subtract 4,927 − 315. Line up the digits.", svg=S(4927, 315), a="4,612"),
        dict(stars=1, prompt="Subtract 3,412 − 1,201. Use the place value chart.", svg=pvsub(3412, 1201, cw=130, r=11), work=fr(f"3,412 − 1,201 = {BOX}"),
             a="2,211"),
        dict(stars=2, prompt=f"8,061 − 3,060 = {BOX}", work="", calc=True, a="5,001"),
        dict(stars=2, prompt="Circle all the subtractions that are equal to 2,000.",
             work=choices(["5,400 − 3,400", "6,500 − 4,000", "8,275 − 6,275", "9,000 − 7,500"]),
             a="5,400 − 3,400 and 8,275 − 6,275"),
        dict(stars=2, prompt="A school has 3,749 pencils. 1,642 pencils are blue. How many pencils are not blue?",
             svg=svg.part_whole("3,749", ["1,642", None], r=46), work=fr(f"{BOX} pencils"), a="2,107 pencils"),
        dict(stars=3, prompt="Huda scores 1,353 points. Ali scores 230 points fewer than Huda. How many points do they score altogether?",
             work=True, multistep=True, a="Ali: 1,353 − 230 = 1,123 points. Altogether: 1,353 + 1,123 = 2,476 points."),
        dict(stars=3, prompt="Aisha works out 7,585 − 316 = 4,425. Do you agree? Explain why.", svg=S(7585, 316, shift_b=1, ans=4425),
             work=lines(1) + fr(f"7,585 − 316 = {BOX}"),
             a="No. Aisha did not line up the digits: the 6 goes under the ones. 7,585 − 316 = 7,269."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract 5,624 − 2,301.", svg=S(5624, 2301), a="3,323"),
        dict(wide=True, prompt="Subtract 7,405 − 404. Line up the digits.", svg=S(7405, 404), a="7,001"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 5 · Subtract two 4-digit numbers - no exchange"
L["guide_url"] = "https://drive.google.com/file/d/1S72AjpbPY8X-R1JguSuH9E9eS0akvISR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract two 4-digit numbers, line up the digits and subtract each place on its own, starting with the ones; today every place has enough, so no exchange: “___ ones subtract ___ ones is equal to ___ ones.”</p>
<div class="dnm"><b>Do not miss:</b> make ONLY the greater number in counters, then cross out. Line up the digits by place value (most of all with a 3-digit number). Always top take away bottom.</div>
<h4>Key model</h4><p>A Th | H | T | O chart with the greater number as counters (the ones we take away crossed out), next to the column method on squared paper.</p>
<h4>Avoid</h4><p>Building both numbers in counters (Ebtisam gets the first number back). Any exchange (next lesson).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply (fluency), time (last term), money (last month), fractions (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3-digit column subtraction, no exchange: 753 − 242.</li><li>Place value: the hundreds in 4,562.</li><li>Facts within 10: 8 − 3.</li></ul>
<div class="dnm"><b>Gate:</b> if 753 − 242 is not secure, run the instructional assistant pre-teach first (counters, then the column method).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subtract</b> = take away the bottom number from the top number</li><li><b>column method</b> = line up the digits; start with the ones</li><li><b>difference</b> = the answer when we subtract</li></ul>
<h4>Teacher words</h4><ul><li>“Which number do we make? Only the greater number.”</li><li>“Which place do we start with?” (The ones.)</li><li>“Do we have enough ones to subtract 2 ones?” (Yes, so no exchange.)</li><li>“Does the chart match the column answer?”</li></ul>
<h4>Routine</h4><p>Line it up, subtract the ones, say the stem, write the digit, move one place left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>7,438 − 7,206: counters for 7,438 only, cross out 7,206, then the column method.</li><li>5,647 − 2,406: a 0 in the tens; 4 tens subtract 0 tens is 4 tens.</li><li>Ali and Huda: “how many more” is a difference, so we subtract.</li></ol>
<h4>Watch for</h4><ul><li><b>Smaller from larger in a place:</b> “Always top take away bottom.”</li><li><b>Digits not lined up:</b> “Ones under ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a place; partner B says “___ tens subtract ___ tens is equal to ___ tens.” Swap each place.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Khadija:</b> “Where should the 4 in 514 go?”</li><li><b>Adding for “how many away fans”:</b> “The whole is 3,658. We know one part.”</li></ul>
<h4>If stuck</h4><p>Go back to a 3-digit subtraction (753 − 242), then return to 4 digits.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and squared paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: line up, make only the greater number, subtract each place from the ones. Leave the two-step problem and Aisha until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5,624 − 2,301 = 3,323. Shows: column subtraction, no exchange.</li><li>7,405 − 404 = 7,001. Shows: lines up a 3-digit number and handles 0s.</li></ul>
<h4>Show call</h4><p>Ebtisam: 6,875 − 432 = 2,555. “What mistake did Ebtisam make?” (The digits are not lined up: 6,443.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ones subtract ___ ones is equal to ___ ones.” “There are none to take away, so the digit stays the same.”</p><h4>Support</h4><p>Place value counters (1, 10, 100, 1,000), a Th | H | T | O chart and squared paper.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: multiply, time, money, fractions.",
    ell="Point to the key word in each box: “time”, “money”, “compare”.",
    tier2="Read the boxes aloud. Have a clock, coins and notes, and fraction strips ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will subtract two 4-digit numbers. We line up the digits and start with the ones.",
    point="We make only the greater number, because we take the other number away from it. Each place is subtracted on its own: ones from ones, tens from tens.",
    ell="Pre-teach subtract, column method, difference. Say the value: “8 ones subtract 6 ones”, not “8 take 6”.",
    student="“___ ones subtract ___ ones is equal to ___ ones.” Choral, partner, alone.",
    tier2="Concrete first: make the greater number with counters, cross out each place, then write the digit.",
    watch="Students who make both numbers in counters. Response: “We only make the number we start with. Then we take away.”")

_NOTES = {
    "prereq": [
        dict(intro="In this problem we subtract two 3-digit numbers.", point="Subtract each place from the ones: 511.",
             steps=["Ones: 3 − 2 = 1.", "Tens: 5 − 4 = 1.", "Hundreds: 7 − 2 = 5."],
             ell="Frame: “___ ones subtract ___ ones is equal to ___ ones.”", tier2="Make 753 with counters. Cross out 242.",
             watch="Taking the top from the bottom. Response: “Always top take away bottom.”", tools=[SUBT(753, 242)],
             stuck="Gate: run the instructional assistant pre-teach with counters before 4-digit numbers."),
        dict(intro="In this problem we find the hundreds in 4,562.", point="4,562 is 4 thousands, 5 hundreds, 6 tens, 2 ones.",
             steps=["Say the places from the right: ones, tens, hundreds.", "The hundreds digit is 5.", "Circle 5."],
             ell="Point and name: “ones, tens, hundreds, thousands.”", tier2="Write 4,562 in a place value chart.",
             watch="Circling 4 (the first digit). Response: “Count the places from the ones.”", tools=[PVT(4562)]),
        dict(intro="In this problem we take 3 from 8.", point="Facts within 10 are what each place needs today.",
             steps=["Start at 8.", "Count back 3: 7, 6, 5."],
             ell="Frame: “8 subtract 3 is equal to 5.”", tier2="Show 8 fingers. Put down 3.",
             watch="Saying 6 (counting the 8). Response: “Start at 8. Count back 3 more.”",
             tools=[{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 5, "−3"]]}]),
    ],
    "ido": [
        dict(intro="In this problem we subtract 7,438 − 7,206 with counters, then the column method.",
             point="We make only 7,438 and cross out 7,206 in each place; the counters left are the answer.",
             steps=["Make 7,438 with counters.", "Ones: 8 − 6 = 2. Cross out 6.", "Tens: 3 − 0 = 3.", "Hundreds: 4 − 2 = 2. Thousands: 7 − 7 = 0.", "Read 232."],
             say="“Do we have enough ones to subtract 6 ones? Yes.”", student="“8 ones subtract 6 ones is equal to 2 ones.”",
             ell="Point to each place heading as you say it.", tier2="Students cross out real counters, place by place.",
             watch="Writing 0,232. Response: “0 thousands: we do not write a 0 at the front.”", tools=[PVT(7438), SUBT(7438, 7206)]),
        dict(intro="In this problem we subtract 5,647 − 2,406.",
             point="2,406 has 0 tens: 4 tens subtract 0 tens is still 4 tens. Answer 3,241.",
             steps=["Ones: 7 − 6 = 1.", "Tens: 4 − 0 = 4.", "Hundreds: 6 − 4 = 2.", "Thousands: 5 − 2 = 3."],
             say="“There are none to take away, so the digit stays the same.”", student="“4 tens subtract 0 tens is equal to 4 tens.”",
             ell="Frame: “___ subtract 0 is equal to ___.”", tier2="Cover the places not done yet with a card.",
             watch="Writing 0 for the tens. Response: “4 tens, take away no tens. How many are left?”", tools=[SUBT(5647, 2406)]),
        dict(intro="In this problem we find how many more steps Ali walks.",
             point="“How many more” is the difference: the gap at the end of the bars. 8,850 − 4,810 = 4,040.",
             steps=["Look at the bars: Ali is longer.", "The ? is the difference.", "Subtract 8,850 − 4,810 in columns.", "4,040 steps."],
             say="“How many more? We find the difference, so we subtract.”", student="“Ali walks 4,040 more steps.”",
             ell="Pre-teach “how many more” with two towers of cubes.", tier2="Point to the gap on the bar model first.",
             watch="Adding the two numbers. Response: “Show me the ? on the bars. Is it the whole or the gap?”",
             tools=[CMPT("Ali", 8850, "Huda", 4810), SUBT(8850, 4810)]),
    ],
    "wedo": [
        dict(intro="In this problem we subtract 2,154 − 1,021. We make only 2,154.",
             point="If we make both numbers, nothing is taken away. We make the number we start with, then cross out.",
             steps=["Make 2,154.", "Ones: 4 − 1 = 3.", "Tens: 5 − 2 = 3.", "Hundreds: 1 − 0 = 1. Thousands: 2 − 1 = 1.", "Write 1,133."],
             ell="Partners: A points to a place, B says the stem.", tier2="Real counters on a printed chart.",
             watch="Making both numbers. Response: “We take away 1,021. We do not make it.”", tools=[PVT(2154), SUBT(2154, 1021)]),
        dict(intro="In this problem we check how Khadija lined up the digits.",
             point="514 has no thousands, so its 4 goes under the ones. Khadija lined it up on the left.",
             steps=["Look at the 4 in 514. Is it under the ones? No.", "Write 514 again: 4 under the ones.", "Subtract: 2,301.", "Circle No."],
             say="“Where should the 4 go?”", student="“Khadija is not correct because the digits are not lined up.”",
             ell="Frame: “Khadija is not correct because ___.”", tier2="Make 514: 5 hundreds, 1 ten, 4 ones. Where do they go?",
             watch="Saying Yes. Response: “Is 514 more than 1,000? Then it has no thousands.”", tools=[SUBT(2815, 514)],
             reveals="Whether the student lines up by place value."),
        dict(intro="In this problem we check if 6,293 − 190 = 6,103 is true.",
             point="Work it out, then compare with the sentence. 6,293 − 190 = 6,103, so it is true.",
             steps=["Line up 190 under the ones.", "Ones: 3 − 0 = 3. Tens: 9 − 9 = 0.", "Hundreds: 2 − 1 = 1. Thousands: 6.", "6,103: circle True."],
             say="“First work it out. Then check the sentence.”", student="“6,293 − 190 is 6,103, so it is true.”",
             ell="Pre-teach “true” (it is right) and “false” (it is wrong) with a thumbs up and down.",
             tier2="Write it in columns on squared paper first.",
             watch="Circling False because of the 0 tens in the answer. Response: “9 tens subtract 9 tens. How many are left?”",
             tools=[SUBT(6293, 190)]),
        dict(intro="In this problem we find the away fans.",
             point="3,658 is the whole. 3,443 is one part. Whole subtract part is the other part: 215.",
             steps=["Find the whole: 3,658.", "Find the part we know: 3,443.", "Subtract: 3,658 − 3,443 = 215.", "215 tickets."],
             say="“We know the whole and one part. How do we find the other part?”", student="“The whole subtract a part is the other part.”",
             ell="Point: “whole” (top circle), “part” (bottom circles).", tier2="Use the part-whole model with counters.",
             watch="Adding 3,658 + 3,443. Response: “Is 3,658 already the whole? Then subtract.”",
             tools=[{"k": "partwhole", "whole": 3658, "parts": [3443, "?"]}, SUBT(3658, 3443)]),
    ],
    "youdo": [
        dict(intro="In this problem we subtract 9,316 − 7,205.", point="Subtract each place from the ones: 2,111.",
             steps=["1. Ones: 6 − 5.", "2. Tens: 1 − 0.", "3. Hundreds: 3 − 2.", "4. Thousands: 9 − 7."],
             tell="“Start with the ones. Top take away bottom.”", ell="Frame: “___ ones subtract ___ ones is equal to ___ ones.”",
             tier2="Cover the places you have not done yet.", watch="Starting at the thousands. Response: “Which place first?”", tools=[SUBT(9316, 7205)]),
        dict(intro="In this problem we subtract 4,927 − 315.", point="315 has no thousands: the 5 goes under the ones. Answer 4,612.",
             steps=["1. The 5 is under the 7 ones.", "2. Ones: 7 − 5 = 2.", "3. Tens: 2 − 1 = 1.", "4. Hundreds: 9 − 3 = 6.", "5. Thousands: 4."],
             tell="“Line up the ones first. 315 has no thousands.”", ell="Frame: “The 5 goes under the ___.”",
             tier2="Label the grid Th H T O.", watch="Getting 1,777 (315 lined up on the left). Response: “Where are the ones of 315?”", tools=[SUBT(4927, 315)]),
        dict(intro="In this problem we subtract 3,412 − 1,201 with the chart.", point="The counters left in each place give 2,211.",
             steps=["1. Count the counters left in the ones: 1.", "2. Tens: 1.", "3. Hundreds: 2.", "4. Thousands: 2.", "5. Write 2,211."],
             tell="“Count only the counters that are not crossed out.”", ell="Frame: “There are ___ tens left.”",
             tier2="Point and count each counter.", watch="Counting the crossed-out counters. Response: “A crossed-out counter is taken away.”",
             tools=[PVT(3412), SUBT(3412, 1201)]),
        dict(intro="In this problem we subtract 8,061 − 3,060 on grid paper.", point="Ones: 1 − 0 = 1; tens: 6 − 6 = 0; hundreds: 0 − 0 = 0: 5,001.",
             steps=["1. Write 8,061 on the grid.", "2. Write 3,060 under it, ones under ones.", "3. Subtract from the ones: 5,001."],
             tell="“0 take away 0 is 0. Write it to hold the place.”", ell="Frame: “There are no ___, so I write 0.”",
             tier2="Label the grid Th H T O first.", watch="Writing 51 (leaving out the 0s). Response: “How many tens are left? Write 0.”", tools=[SUBT(8061, 3060)]),
        dict(intro="In this problem we circle all the subtractions equal to 2,000.", point="Work out each one: 2,000, 2,500, 2,000, 1,500. Circle 2 of them.",
             steps=["1. Work out each subtraction.", "2. Circle every one that is 2,000.", "3. There can be more than one."],
             tell="“Circle ALL that are right. Check every one.”", ell="Pre-teach “all”: more than one answer.",
             tier2="Do the thousands and hundreds with counters.", watch="Stopping after the first one. Response: “Check every card.”",
             tools=[SUBT(5400, 3400), SUBT(8275, 6275)]),
        dict(intro="In this problem we find the pencils that are not blue.", point="3,749 is the whole; 1,642 blue is one part: 2,107.",
             steps=["1. Whole: 3,749.", "2. Part: 1,642.", "3. Subtract: 3,749 − 1,642 = 2,107."],
             tell="“Not blue: the other part. Subtract.”", ell="Pre-teach “not blue”. Frame: “___ pencils are not blue.”",
             tier2="Use the part-whole model.", watch="Getting 2,117 (9 − 2). Response: “Tens: 4 − 4. How many are left?”",
             tools=[{"k": "partwhole", "whole": 3749, "parts": [1642, "?"]}, SUBT(3749, 1642)]),
        dict(intro="In this problem we find Ali's points, then the points altogether.", point="Two steps: 1,353 − 230 = 1,123, then 1,353 + 1,123 = 2,476.",
             steps=["1. Compare: find the gap, subtract. 1,353 − 230 = 1,123.", "2. Put together: add. 1,353 + 1,123.", "3. 2,476 points."],
             tell="“First find Ali's points. Then add both.”", ell="Pre-teach “fewer” and “altogether”. Frame: “Ali scores ___ points.”",
             tier2="Draw two bars: Huda, and Ali shorter by 230.", watch="Stopping at 1,123. Response: “That is Ali. Now how many altogether?”",
             tools=[CMPT("Huda", 1353, "Ali", 1123), SUBT(1353, 230)], reveals="Uses the column method in a two-step problem."),
        dict(intro="In this problem we check Aisha's working.", point="Aisha put 316 on the left; the 6 must go under the ones: 7,269.",
             steps=["1. Is the 6 of 316 under the ones? No.", "2. Write 316 again: 6 under the 5.", "3. Subtract: 7,269.", "4. Write: “I do not agree because ___.”"],
             tell="“Look at the ones first. Are they lined up?”", ell="Frame: “I do not agree because the digits are not lined up.”",
             tier2="Make 316 with counters: 3 hundreds, 1 ten, 6 ones.", watch="Agreeing. Response: “Is 316 worth 3 thousands?”",
             tools=[SUBT(7585, 316)], reveals="Explains why place value matters."),
    ],
    "exit": [
        dict(intro="In this problem we subtract 5,624 − 2,301.", point="Column subtraction, no exchange: 3,323.",
             ell="Read the problem aloud once.", tier2="Allow counters; no adult prompting.",
             watch="Subtracting top from bottom in a place. Note who does it.", reveals="Column subtraction with no exchange.", tools=[SUBT(5624, 2301)]),
        dict(intro="In this problem we subtract 7,405 − 404.", point="Line up 404 under the ones: 7,001.",
             ell="Point to “line up”.", tier2="Allow a Th H T O label.",
             watch="404 lined up on the left. Note it.", reveals="Lines up a 3-digit number and handles 0s.", tools=[SUBT(7405, 404)]),
    ],
}

# 26 Nov: a visual / concrete support card on every problem (tools pre-loaded with the problem's numbers).
Sp = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def SS(a, b, extra=None):
    """support card for a column subtraction a − b with no exchange, with this problem's numbers."""
    return Sp([f"Make only {fmt(a)} with place value counters on a Th H T O chart.", f"Take away {fmt(b)}: cross out counters in each place, ones first.",
               f"Count the counters left: {fmt(a - b)}."] + ([extra] if extra else []),
              [f"Write {fmt(a)} and {fmt(b)} on squared paper, ones under ones.", "Label the columns Th H T O.", "Subtract each column from the ones: top take away bottom."],
              "“We make only the number we start with, then take away. Ones from ones, tens from tens.”",
              "Cover every column but the ones with a card. Slide it left after each place.", [PVT(a), SUBT(a, b)])


from defs._g3_place_value import fmt  # noqa: E402
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": [p, "?"]}
_SUP = {
    "prereq": [
        SS(753, 242),
        Sp(["Make 4,562 with place value counters.", "Point to the hundreds: 5 counters of 100."], ["Write 4,562 in a Th H T O chart.", "Ring the digit under H."],
           "“The hundreds digit tells how many hundreds: 5.”", "Say the places from the ones: ones, tens, hundreds.", [PVT(4562)]),
        Sp(["Take 8 counters. Take away 3.", "Count what is left: 5."], ["Draw 8 dots. Cross out 3."], "“Start at 8 and count back 3.”", "Show 8 fingers; put 3 down.",
           [{"k": "tenframe", "count": 8}]),
    ],
    "ido": [
        SS(7438, 7206, "7 thousands take away 7 thousands leaves 0 thousands: the answer is 232."),
        SS(5647, 2406, "2,406 has 0 tens: take away no tens, so 4 tens stay."),
        Sp(["Make 2 cube trains: 8 (Ali, thousands) and 4 (Huda).", "Stand them side by side. The extra part is the difference."],
           ["Draw the 2 bars. Shade the gap.", "Write 8,850 − 4,810 in columns."], "“How many more: find the difference. Subtract.”", "Read each bar first.",
           [CMPT("Ali", 8850, "Huda", 4810), SUBT(8850, 4810)]),
    ],
    "wedo": [
        SS(2154, 1021),
        SS(2815, 514, "514 has no thousands: its 4 goes in the ones column."),
        SS(6293, 190, "Then compare your answer with 6,103."),
        Sp(["Make 3,658 with counters: all the tickets.", "Take away the 3,443 home tickets.", "Count what is left: 215."], ["Draw the part-whole model.", "Whole − part = the other part."],
           "“We know the whole and one part. Subtract to find the other part.”", "Point to the empty circle: that is the away fans.", [PW(3658, 3443), SUBT(3658, 3443)]),
    ],
    "youdo": [
        SS(9316, 7205), SS(4927, 315, "315 has no thousands: the 5 goes under the 7 ones."), SS(3412, 1201),
        SS(8061, 3060, "0 take away 0 is 0: write the 0 to hold the place."),
        Sp(["Make 5,400 with counters. Take away 3,400: 2,000 left.", "Do the same for each card."], ["Subtract the thousands, then the hundreds, for each card.", "Ring every answer of 2,000."],
           "“Check every card. More than 1 can be right.”", "Do the cards with no hundreds to take away first.", [SUBT(5400, 3400), SUBT(6500, 4000), SUBT(8275, 6275), SUBT(9000, 7500)]),
        Sp(["Make 3,749 with counters: all the pencils.", "Take away the 1,642 blue pencils.", "Count what is left: 2,107."], ["Draw the part-whole model.", "Whole − part = the other part."],
           "“Not blue is the other part. Subtract.”", "Point to the empty circle first.", [PW(3749, 1642), SUBT(3749, 1642)]),
        Sp(["Make Huda's 1,353 with counters.", "Make Ali's: take away 2 hundreds and 3 tens: 1,123.", "Put both together: 2,476."],
           ["Draw 2 bars: Huda, and Ali shorter by 230.", "Find Ali's bar, then add both bars."], "“Compare: find the gap, subtract to find Ali. Put together: add both.”", "Do step 1, check, then step 2.",
           [CMPT("Huda", 1353, "Ali", 1123), SUBT(1353, 230), {"k": "column", "op": "+", "a": "1,353", "b": "1,123"}]),
        SS(7585, 316, "Aisha put 316 on the left: the 6 must go under the 5 ones."),
    ],
    "exit": [
        Sp(["Make 5,624 with counters. Cross out 2,301."], ["Write the column method on squared paper."], "“Ones first. Top take away bottom.”",
           "Exit ticket: support only after the student tries alone.", [SUBT(5624, 2301)]),
        Sp(["Make 7,405 with counters. Cross out 404."], ["Line up 404: 4 under the 5 ones."], "“Ones under ones.”", "Exit ticket: support only after the student tries alone.", [SUBT(7405, 404)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 by 8.", steps=["Read 6 × 8.", "5 × 8 = 40 and 1 more 8: 48.", "Write 48."], point="6 × 8 is 6 groups of 8: 5 eights and 1 more eight.",
        ell="Frame: “6 × 8 = ___.”", tier2="Give a multiplication chart, 8s column.", watch="Writing 14 (6 + 8). Response: “6 groups of 8.”",
        tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}],
        support=Sp(["Make 6 rows of 8 counters.", "Count 5 rows: 40. 1 more row: 48."], ["Draw an array 6 by 8."], "“5 eights and 1 eight.”", "Double 3 × 8 = 24.",
                   [{"k": "equalgroups", "groups": 6, "each": 8, "total": "?", "answer": 48}])),
    _gd(intro="In this box we read a clock.", steps=["The short hand is just before 4.", "The long hand is on 9: 45 minutes.", "Write 3:45."],
        point="The hour hand has not reached 4, so it is 3 o'clock and 45 minutes.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock to move.",
        watch="Writing 4:45 or 9:15. Response: “The short hand shows the hour. Has it reached 4?”", tools=[{"k": "clock", "time": "3:45"}],
        support=Sp(["Set a clock to 3:00. Move the long hand around to 9.", "Count in 5s: 45."], ["Count the 5s from 12 to 9."], "“The long hand on 9 means 45 minutes past.”",
                   "It is also quarter to 4.", [{"k": "clock", "time": "3:45"}])),
    _gd(intro="In this box we count money.", steps=["Count the notes: QR 10 + QR 5 = QR 15.", "Count the coins: 50 dh + 25 dh = 75 dh.", "Write QR 15 and 75 dh."],
        point="Count the riyals, then the dirhams. 100 dh make QR 1.", ell="Frame: “It is QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 90 (adding all the numbers). Response: “Notes are riyals; coins are dirhams.”", tools=[{"k": "coins", "bills": [10, 5], "coins": [50, 25], "grade": "Grade 2"}],
        support=Sp(["Lay out the notes and the coins in 2 groups.", "Count the notes: 15 riyals. Count the coins: 75 dirhams."], ["Draw the notes and the coins. Write each total."],
                   "“Riyals and dirhams are counted apart.”", "Count the coins on: 50, 75.", [{"k": "coins", "bills": [10, 5], "coins": [50, 25], "grade": "Grade 2"}])),
    _gd(intro="In this box we compare 2 fractions.", steps=["Both are eighths: the parts are the same size.", "3 parts is less than 5 parts.", "Write <."],
        point="Same denominator: the greater numerator is the greater fraction.", ell="Frame: “3 eighths is less than 5 eighths.”", tier2="Give fraction strips (eighths).",
        watch="Writing > (reading 8 and 8). Response: “Count the shaded parts.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        support=Sp(["Take 2 eighths strips. Shade 3 parts on one and 5 parts on the other.", "Which has more shaded? 5 eighths."], ["Draw 2 bars of 8 parts. Shade 3 and 5."],
                   "“The parts are the same size, so more parts is more.”", "Compare 1 eighth and 2 eighths first.", [{"k": "fractionbar", "den": 8, "shaded": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
nofrac(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4); Grade 3 subtracts within 1,000 (3.NBT.A.2)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('youdo', 2)], 46, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
