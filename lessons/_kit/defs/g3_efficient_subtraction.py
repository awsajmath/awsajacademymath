"""G3 · Efficient subtraction.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 8 teaching slides, worksheet, TA pre-teach, answers and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: open number lines for counting on (find the
difference), cube towers for the same difference (6 − 4, 5 − 3, 4 − 2), and the column method on squared paper for
the adjusted subtraction (700 − 348 is the same as 699 − 347: no exchange). Helpers: defs/_yb27.py."""
from lessons import BOX, SBOX, choices, lines, _gd
from defs._cc_b2 import finish
from defs._yb24 import finish as nofrac
from defs._yb18 import big, fr, frs, TF
from defs.g3_add_up_to_two_4_digit_numbers_no_exchange import colsum
from defs._yb27 import nline, towers, SUBT, NLT

S = lambda a, b, **k: colsum(a, b, op="−", **k)

L = dict(
    id="G3_Efficient_subtraction", warm_h=30, check_h=48,
    tools=["numberline", "column", "barmodel", "cube"],
    grade="Grade 3",
    title="Efficient subtraction",
    ican="I can choose a quick way to subtract.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 8",
    student_intro="In this lesson we will choose a quick way to subtract. We look at the numbers first.",
    warm4=[
        dict(q=big("7 × 8 ="), a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.{big("1 m = {B} cm")}', a="100", slide="1 m = ___ cm", strand="Length", when="last term"),
        dict(q=f'Complete.{big("4 quarters = {B} whole")}', a="1", slide="4 quarters = ___ whole", strand="Fractions", when="last month"),
        dict(q=f'Write the time.<div class="vis">{__import__("svg").clock(7, 20, r=58)}</div>{fr("{B}")}', a="7:20",
             slide="What time does the clock show?", strand="Time", when="last week"),
    ],
    prereq=[
        dict(q=f'105 − ? = 100. Circle the missing number.{choices(["5", "15", "50", "1"])}', a="5", slide="105 − ___ = 100"),
        dict(q=f'What is 1 less than 2,000?{choices(["1,000", "1,999", "2,001", "1,900"])}', a="1,999", slide="1 less than 2,000 = ___"),
        dict(q=f'Subtract.<div class="vis">{S(700, 348, heads=False, ans_col=3, sq=44)}</div>', a="352", slide="700 − 348 = ___ (column method)"),
    ],
    intro=dict(
        vocab=[("difference", "the gap between two numbers"),
               ("adjust", "change a number a little"),
               ("efficient", "the quickest good way")],
        svg=nline([2990, 3000, 3008], ["+10", "+8"]),
        rule="Look at the numbers first. Close numbers: count on. Near a round number: adjust.",
        stem="The difference between ___ and ___ is ___.",
    ),
    ido=[
        dict(prompt="Find 3,008 − 2,990. Count on from 2,990.", svg=nline([2990, 3000, 3008], ["+10", "+8"], W=400),
             work=fr(f"3,008 − 2,990 = {BOX}"), a="18"),
        dict(prompt="Look at the towers. What stays the same?", svg=towers([(6, 4), (5, 3), (4, 2)]),
             work=frs(f"6 − 4 = {SBOX}", f"5 − 3 = {SBOX}", f"4 − 2 = {SBOX}"), a="2, 2, 2: the difference stays the same."),
        dict(prompt="Subtract 1 from both numbers. 700 − 348 is the same as 699 − 347.", svg=S(699, 347),
             work=fr(f"700 − 348 = {BOX}"), a="352"),
    ],
    wedo=[
        dict(prompt="Find 704 − 696. Count on from 696.", svg=nline([696, 700, 704], ["", ""], jboxes=(0, 1)),
             work=fr(f"704 − 696 = {BOX}"), a="+4, +4: 8"),
        dict(prompt="Find 5,900 − 1,652. Subtract 1 from both numbers. Then subtract.", work=frs(f"5,899 − {BOX}", f"= {BOX}"),
             a="5,899 − 1,651 = 4,248"),
        dict(prompt="Find 7,385 − 1,999. Subtract 2,000. Then add 1.", work=frs(f"7,385 − 2,000 = {BOX}", f"{BOX} + 1 = {BOX}"),
             a="5,385, then 5,386"),
        dict(prompt="True or false? Circle one.", work=big("6,800 − 4,538 = 6,799 − 4,537") + TF,
             a="True. Both numbers are 1 less, so the difference is the same: 2,262."),
    ],
    youdo=[
        dict(stars=1, prompt="Count on from 897. Find 902 − 897.", svg=nline([897, 900, 902], ["", ""], jboxes=(0, 1)),
             work=fr(f"902 − 897 = {BOX}"), a="+3, +2: 5"),
        dict(stars=1, prompt="Count on from 1,894. Find 1,902 − 1,894.", svg=nline([1894, 1900, 1902], ["", ""], jboxes=(0, 1)),
             work=fr(f"1,902 − 1,894 = {BOX}"), a="+6, +2: 8"),
        dict(stars=1, prompt="Find 2,027 − 1,999. Subtract 2,000. Then add 1.", work=frs(f"2,027 − 2,000 = {BOX}", f"{BOX} + 1 = {BOX}"),
             a="27, then 28"),
        dict(stars=2, prompt="Subtract 1 from both numbers. Find 6,000 − 2,145.", svg=S(5999, 2144), work=fr(f"6,000 − 2,145 = {BOX}"),
             a="5,999 − 2,144 = 3,855"),
        dict(stars=2, prompt="Circle all that are equal to 3,000 − 1,276.",
             work=choices(["2,999 − 1,275", "3,001 − 1,277", "2,999 − 1,276", "3,010 − 1,286"]),
             a="2,999 − 1,275, 3,001 − 1,277 and 3,010 − 1,286 (all 1,724)"),
        dict(stars=2, prompt="Circle the answer to 5,147 − 997.", work=choices(["4,150", "4,050", "4,144", "6,144"]),
             a="4,150 (5,147 − 1,000 = 4,147, then add 3)"),
        dict(stars=3, prompt="A mall has 3,002 lights. 1,785 lights are blue. How many lights are not blue? Subtract 3 from both numbers.",
             work=True, multistep=True, a="2,999 − 1,782 = 1,217 lights"),
        dict(stars=3, prompt="Eman works out 4,562 − 1,999. Eman subtracts 2,000. Then Eman adds 1. Explain why Eman adds 1.",
             work=lines(2), a="2,000 is 1 more than 1,999, so Eman took away 1 too many. Eman adds 1 back: 2,563."),
    ],
    exit=[
        dict(prompt="Find 2,907 − 1,999. Use a quick way.", work=big(f"2,907 − 1,999 = {BOX}"), a="908"),
        dict(prompt="True or false? To work out 5,000 − 3,724, I can work out 4,999 − 3,723.", work=TF,
             a="True. Both numbers are 1 less, so the difference is the same (1,276)."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 8 · Efficient subtraction"
L["guide_url"] = "https://drive.google.com/file/d/1aHHCZiA2utZ54clDCPBtLT_EQDiJDgy5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Some subtractions are quicker in our heads than with the column method: look at the numbers first; close numbers, count on; near a round number, adjust: “The difference between ___ and ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> change both numbers the SAME way and the difference stays the same. If you change only one number, correct the answer at the end.</div>
<h4>Key model</h4><p>An open number line (count on to find the difference) and cube towers (the same difference).</p>
<h4>Avoid</h4><p>One fixed rule. Drilling column exchanges. Changing the two numbers in opposite directions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply (fluency), length (last term), fractions (last month), time (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Near a round number: 105 − ___ = 100.</li><li>1 less than 2,000.</li><li>Column subtraction with exchanges: 700 − 348.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot see subtraction as a difference, run the instructional assistant pre-teach (65 − 9 on a number line) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>difference</b> = the gap between two numbers</li><li><b>adjust</b> = change a number a little</li><li><b>efficient</b> = the quickest good way</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the numbers first. Which way is quickest?”</li><li>“The numbers are close. How far from one to the other?”</li><li>“If I subtract 1 from both, what happens to the difference?”</li></ul>
<h4>Routine</h4><p>Read it, look at the numbers, choose: count on or adjust, solve, say why.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3,008 − 2,990: many exchanges in columns; count on +10, +8 = 18.</li><li>Cube towers: 6 − 4, 5 − 3, 4 − 2 all have a difference of 2.</li><li>700 − 348 is the same as 699 − 347: no exchange needed.</li></ol>
<h4>Watch for</h4><ul><li><b>Changing one number only:</b> “Did you change both numbers the same way?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “count on” or “adjust”; partner B says why: “The numbers are close, so I count on.”</p>
<h4>Watch for</h4><ul><li><b>Forgetting to add 1 back (7,385 − 1,999):</b> “You took away 1 too many. Add 1 back.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers first: 105 − 99 on a number line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count on for close numbers and adjust both for near-round numbers. Leave Eman's explain task until both ways are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2,907 − 1,999 = 908. Shows: adjusts to a round number.</li><li>5,000 − 3,724 is the same as 4,999 − 3,723: True. Shows: the same difference.</li></ul>
<h4>Show call</h4><p>3,002 − 1,999. “Column or a quick way? Why?” (Adjust both: 3,003 − 2,000 = 1,003.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The numbers are close, so I count on.” “If I change both numbers the same, the difference stays the same.”</p><h4>Support</h4><p>Blank number lines, cubes and squared paper.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: multiply, length, fractions, time.",
    ell="Point to the key word in each box: “cm”, “time”.",
    tier2="Read the boxes aloud. Have a meter stick, fraction strips and a clock ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will choose a quick way to subtract. We look at the numbers first.",
    point="Subtraction is the difference, the gap between two numbers. Close numbers have a small gap, so we count on. Moving both numbers the same way keeps the gap the same.",
    ell="Pre-teach difference, adjust, efficient. Point to the two ends of the line: “the gap between them”.",
    student="“The difference between ___ and ___ is ___.” Choral, partner, alone.",
    tier2="Concrete first: two cube towers; take 1 cube off each and see the gap stays the same.",
    watch="Students who always use the column method. Response: “Try both. Which was quicker for these numbers?”")

_NOTES = {
    "prereq": [
        dict(intro="In this problem we go back to 100.", point="105 is 5 more than 100, so take away 5.",
             steps=["105 is 100 and 5.", "Take away the 5.", "Write 5."], ell="Frame: “105 − 5 = 100.”",
             tier2="Count back on a number line from 105 to 100.", watch="Writing 100. Response: “What do we take away to get to 100?”",
             tools=[NLT(98, 106, 1, [[105, 100, "−5"]])]),
        dict(intro="In this problem we find 1 less than 2,000.", point="1 less than 2,000 is 1,999: the number just before.",
             steps=["Count back 1 from 2,000.", "2,000, 1,999.", "Circle 1,999."], ell="Pre-teach “1 less” with a gesture down.",
             tier2="Show 1,998 to 2,001 on a number line.", watch="Circling 1,900. Response: “1 less, not 100 less.”",
             tools=[NLT(1997, 2002, 1, [[2000, 1999, "−1"]])]),
        dict(intro="In this problem we subtract 700 − 348 in columns.", point="Two exchanges: 352. This is slow; today we find a quicker way.",
             steps=["Ones: 0 − 8? Exchange.", "No tens: exchange a hundred, then a ten.", "10 − 8 = 2, 9 − 4 = 5, 6 − 3 = 3: 352."],
             ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Place value counters for 700.",
             watch="Writing 448 (8 − 0). Response: “Top take away bottom. 0 − 8: exchange.”", tools=[SUBT(700, 348)]),
    ],
    "ido": [
        dict(intro="In this problem we count on from 2,990 to 3,008.",
             point="In columns 3,008 − 2,990 needs many exchanges. The numbers are close, so we count on: +10, then +8, is 18.",
             steps=["Start at 2,990.", "Jump to the round number 3,000: +10.", "Jump to 3,008: +8.", "Add the jumps: 18."],
             say="“The numbers are close. How far from 2,990 to 3,008?”", student="“The difference between 2,990 and 3,008 is 18.”",
             ell="Point to the two ends of the line: “the gap”.", tier2="Jump to the round number first.",
             watch="Writing 3,018 or 10. Response: “Add both jumps: 10 and 8.”", tools=[NLT(2990, 3010, 2, [[2990, 3000, "+10"], [3000, 3008, "+8"]])]),
        dict(intro="In this problem we look at the cube towers.", point="Take 1 cube off each tower: the gap stays 2. The difference stays the same.",
             steps=["6 − 4 = 2.", "Take 1 off each tower: 5 − 3 = 2.", "Again: 4 − 2 = 2.", "The difference stays the same."],
             say="“What changes? What stays the same?”", student="“The numbers change. The difference stays the same.”",
             ell="Gesture “the same” (hands level). Frame: “The difference is ___.”", tier2="Build the towers with real cubes.",
             watch="Thinking the difference gets smaller. Response: “Count the extra red cubes. Still 2?”", tools=[{"k": "cube"}]),
        dict(intro="In this problem we change 700 − 348 to 699 − 347.", point="Both numbers are 1 less, so the difference stays the same; 699 − 347 needs no exchange: 352.",
             steps=["Subtract 1 from 700: 699.", "Subtract 1 from 348: 347.", "699 − 347: 2, 5, 3.", "700 − 348 = 352."],
             say="“If I subtract 1 from both, what happens to the difference?”", student="“If I change both numbers the same, the difference stays the same.”",
             ell="Frame: “___ − ___ is the same as ___ − ___.”", tier2="Show both on a number line: the gap moves, it does not change.",
             watch="Subtracting 1 from only 700. Response: “Change both numbers the same.”", tools=[SUBT(699, 347), SUBT(700, 348)]),
    ],
    "wedo": [
        dict(intro="In this problem we count on from 696 to 704.", point="696 to 700 is +4; 700 to 704 is +4: 8.",
             steps=["Start at 696.", "Jump to 700: +4.", "Jump to 704: +4.", "4 + 4 = 8."],
             ell="Frame: “The difference between 696 and 704 is ___.”", tier2="Count the ones up to 700 on fingers.",
             watch="Writing 4 (only one jump). Response: “Did you get to 704?”", tools=[NLT(694, 706, 1, [[696, 700, "+4"], [700, 704, "+4"]])]),
        dict(intro="In this problem we adjust both numbers.", point="5,900 − 1,652 has exchanges. 5,899 − 1,651 has none: 4,248.",
             steps=["Subtract 1 from 5,900: 5,899.", "Subtract 1 from 1,652: 1,651.", "Subtract: 4,248."],
             ell="Frame: “5,900 − 1,652 is the same as ___.”", tier2="Write it in columns on squared paper.",
             watch="Writing 1,653 (adding 1). Response: “Both numbers go down by 1.”", tools=[SUBT(5899, 1651)]),
        dict(intro="In this problem we subtract 1,999.", point="1,999 is 1 less than 2,000: subtract 2,000, then add 1 back: 5,386.",
             steps=["7,385 − 2,000 = 5,385.", "We took away 1 too many.", "Add 1: 5,386."],
             ell="Frame: “I took away 1 too many, so I add 1.”", tier2="Show on a number line: jump back 2,000, forward 1.",
             watch="Subtracting 1 (5,384). Response: “Did we take away too many or too few?”",
             tools=[NLT(5300, 7400, 100, [[7385, 5385, "−2,000"], [5385, 5386, "+1"]])]),
        dict(intro="In this problem we check if two subtractions are equal.", point="Both numbers are 1 less, so the difference is the same: true.",
             steps=["6,800 − 1 = 6,799.", "4,538 − 1 = 4,537.", "Both are 1 less: the difference stays the same.", "Circle True."],
             say="“Did both numbers change the same way?”", student="“It is true because both numbers are 1 less.”",
             ell="Pre-teach “true” and “false” with thumbs up and down.", tier2="Cube towers: take 1 off each.",
             watch="Circling False because the numbers are different. Response: “Is the gap different?”", tools=[SUBT(6799, 4537)]),
    ],
    "youdo": [
        dict(intro="In this problem we count on from 897.", point="897 to 900 is +3; 900 to 902 is +2: 5.",
             steps=["1. Jump to 900. Write +3.", "2. Jump to 902. Write +2.", "3. Add the jumps: 5."],
             tell="“Jump to the round number first.”", ell="Frame: “The difference between 897 and 902 is ___.”",
             tier2="Count on with fingers.", watch="Writing 1,799 (adding). Response: “How far apart are they?”",
             tools=[NLT(895, 904, 1, [[897, 900, "+3"], [900, 902, "+2"]])]),
        dict(intro="In this problem we count on from 1,894.", point="1,894 to 1,900 is +6; to 1,902 is +2: 8.",
             steps=["1. 1,894 to 1,900: +6.", "2. 1,900 to 1,902: +2.", "3. 6 + 2 = 8."],
             tell="“The numbers are close. Count on.”", ell="Frame: “The numbers are close, so I count on.”",
             tier2="Draw a blank number line.", watch="Writing 12 (subtracting digits wrongly). Response: “Count the jumps.”",
             tools=[NLT(1892, 1904, 1, [[1894, 1900, "+6"], [1900, 1902, "+2"]])]),
        dict(intro="In this problem we subtract 1,999.", point="Subtract 2,000, then add 1 back: 27 + 1 = 28.",
             steps=["1. 2,027 − 2,000 = 27.", "2. We took away 1 too many.", "3. 27 + 1 = 28."],
             tell="“2,000 is 1 more than 1,999. Add 1 back.”", ell="Frame: “I took away 1 too many, so I add 1.”",
             tier2="Count on from 1,999 to 2,027 as a check.", watch="Writing 26. Response: “Too many or too few taken away?”",
             tools=[NLT(1995, 2030, 5, [[1999, 2000, "+1"], [2000, 2027, "+27"]])]),
        dict(intro="In this problem we adjust both numbers.", point="6,000 − 2,145 is the same as 5,999 − 2,144: no exchange, 3,855.",
             steps=["1. 6,000 − 1 = 5,999.", "2. 2,145 − 1 = 2,144.", "3. Subtract in columns: 3,855."],
             tell="“Take 1 from BOTH numbers.”", ell="Frame: “___ − ___ is the same as ___ − ___.”",
             tier2="Cover all places but the ones.", watch="Taking 1 from 6,000 only (3,854). Response: “Did both numbers change?”",
             tools=[SUBT(5999, 2144)]),
        dict(intro="In this problem we circle all that are equal to 3,000 − 1,276.", point="Both numbers 1 less, 1 more or 10 more keep the difference: 1,724.",
             steps=["1. Look at each card.", "2. Did both numbers change the same way?", "3. Circle every one that did."],
             tell="“There can be more than one. Check every card.”", ell="Pre-teach “all”.",
             tier2="Work out 3,000 − 1,276 first: 1,724.", watch="Circling 2,999 − 1,276. Response: “Did 1,276 change too?”",
             tools=[SUBT(3000, 1276)]),
        dict(intro="In this problem we choose the answer to 5,147 − 997.", point="997 is 3 less than 1,000: 5,147 − 1,000 = 4,147, add 3: 4,150.",
             steps=["1. 5,147 − 1,000 = 4,147.", "2. 997 is 3 less than 1,000.", "3. Add 3: 4,150.", "4. Circle 4,150."],
             tell="“Work it out first. Then find it.”", ell="Frame: “5,147 − 997 = ___, so I circle ___.”",
             tier2="Number line: back 1,000, forward 3.", watch="Circling 4,144 (subtracting 3). Response: “Too many or too few taken away?”",
             tools=[SUBT(5147, 997)]),
        dict(intro="In this problem we find the lights that are not blue.", point="3,002 − 1,785 has exchanges. Subtract 3 from both: 2,999 − 1,782 = 1,217.",
             steps=["1. 3,002 − 3 = 2,999.", "2. 1,785 − 3 = 1,782.", "3. Subtract: 1,217.", "4. Write 1,217 lights."],
             tell="“Change both numbers the same. Then subtract.”", ell="Pre-teach “not blue”: the other part.",
             tier2="Part-whole model: 3,002 is the whole.", watch="Taking 3 from 3,002 only. Response: “Did both numbers change?”",
             tools=[SUBT(2999, 1782), {"k": "partwhole", "whole": 3002, "parts": [1785, "?"]}], reveals="Uses the same difference in a word problem."),
        dict(intro="In this problem we explain Eman's method.", point="2,000 is 1 more than 1,999, so Eman took away 1 too many and adds it back.",
             steps=["1. Compare 1,999 and 2,000.", "2. Which is more? By how much?", "3. Write: “Eman adds 1 because ___.”"],
             tell="“Say why, not only the answer.”", ell="Frame: “Eman adds 1 because she took away 1 too many.”",
             tier2="Number line: back 2,000, then forward 1.", watch="Writing only 2,563. Response: “Why does Eman add 1?”",
             tools=[NLT(2500, 4600, 100, [[4562, 2562, "−2,000"], [2562, 2563, "+1"]])], reveals="Explains adjusting and correcting."),
    ],
    "exit": [
        dict(intro="In this problem we work out 2,907 − 1,999.", point="Adjust: 2,908 − 2,000 = 908.",
             ell="Read the problem aloud once.", tier2="Allow a blank number line.",
             watch="Column method with errors. Note who adjusts.", reveals="Adjusts to a round number.", tools=[SUBT(2907, 1999)]),
        dict(intro="In this problem we decide true or false.", point="Both numbers are 1 less: the difference is the same. True.",
             ell="Point to “true” and “false”.", tier2="Allow cubes.",
             watch="Circling False. Note it.", reveals="Understands the same difference.", tools=[SUBT(4999, 3723)]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
SP = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
TW = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": a}, {"label": "B", "value": b}], "diff": "?", "answer": a - b}
_SUP = {
    "prereq": [
        SP(["Make 105 with 1 hundred and 5 ones.", "Take away ones until only the hundred is left.", "Count what you took: 5."], ["Draw a number line from 100 to 105.", "Jump back to 100. Count the steps."],
           "“105 is 100 and 5. Take away the 5.”", "Do 15 − ? = 10 first.", [NLT(98, 106, 1, [[105, 100, "−5"]])]),
        SP(["Count back 1 on a number line from 2,000.", "Say the number just before: 1,999."], ["Draw a line from 1,997 to 2,001.", "Circle the number before 2,000."],
           "“1 less is the number just before.”", "Do 1 less than 200 first: 199.", [NLT(1997, 2002, 1, [[2000, 1999, "−1"]])]),
        SP(["Make 700 with 7 hundred counters.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 3 hundreds, 4 tens, 8 ones: 352."], ["Draw a number line.", "Count on from 348 to 350 (+2), to 400 (+50), to 700 (+300)."],
           "“0 ones and 0 tens: we exchange twice. It is slow.”", "Count on from 348 instead: 2 + 50 + 300.", [SUBT(700, 348), {"k": "pvchart", "digits": 700}]),
    ],
    "ido": [
        SP(["Walk a floor number line from 2,990 to 3,000: 10 steps of 1 ten.", "Walk on to 3,008: 8 more steps.", "10 + 8 = 18."], ["Draw an open number line.", "Jump to 3,000, then to 3,008.", "Add the jumps."],
           "“The numbers are close. The gap is small. Count on.”", "Do 308 − 290 first.", [NLT(2990, 3010, 2, [[2990, 3000, "+10"], [3000, 3008, "+8"]])]),
        SP(["Build towers of 6 and 4 cubes.", "Take 1 cube off each tower. Compare: still 2 more.", "Do it again."], ["Draw 2 bars: 6 and 4. Mark the gap.", "Draw 5 and 3. Mark the gap."],
           "“Take the same from both. The gap stays the same.”", "Use 2 children's heights: both sit down, the gap stays.", [TW(6, 4), TW(5, 3)]),
        SP(["Build towers of 7 and 3 cubes (700 and 348 made small).", "Take 1 off each: the gap stays the same.", "Now subtract 699 − 347: no exchange."], ["Draw a number line with 348 and 700.", "Slide both back 1: 347 and 699. The gap is the same."],
           "“Both numbers 1 less: the same difference, and no exchange.”", "Do 100 − 48 and 99 − 47 first.", [SUBT(699, 347), NLT(340, 710, 10, [[348, 700, "352"], [347, 699, "352"]])]),
    ],
    "wedo": [
        SP(["Walk a number line from 696 to 700: 4 steps.", "Walk on to 704: 4 steps.", "4 + 4 = 8."], ["Draw an open number line.", "Jump to 700, then to 704."],
           "“Jump to the round number first.”", "Count on fingers from 696.", [NLT(694, 706, 1, [[696, 700, "+4"], [700, 704, "+4"]])]),
        SP(["Write 5,900 and 1,652 on cards.", "Take 1 from each: 5,899 and 1,651.", "Subtract in columns: no exchange."], ["Write both subtractions in columns.", "Look: 5,899 has no zeros to exchange from."],
           "“Both numbers 1 less. The difference stays the same.”", "Do 900 − 652 and 899 − 651 first.", [SUBT(5899, 1651), SUBT(5900, 1652)]),
        SP(["Make 7,385 with counters.", "Take away 2 thousands: 5,385.", "We took 1 too many. Put 1 back: 5,386."], ["Draw a number line from 7,385.", "Jump back 2,000, then forward 1."],
           "“1,999 is 1 less than 2,000. Take 2,000, then add 1 back.”", "Do 385 − 199 first: take 200, add 1.", [NLT(5300, 7400, 100, [[7385, 5385, "−2,000"], [5385, 5386, "+1"]])]),
        SP(["Build towers of 8 and 5 cubes.", "Take 1 off each. Is the gap the same?", "So 6,800 − 4,538 = 6,799 − 4,537."], ["Draw 2 number lines: 4,538 to 6,800 and 4,537 to 6,799.", "Both gaps are the same."],
           "“Both numbers are 1 less, so the difference is the same.”", "Use thumbs up for True, thumbs down for False.", [SUBT(6799, 4537), TW(8, 5)]),
    ],
    "youdo": [
        SP(["Walk a number line from 897 to 900: 3 steps.", "Walk on to 902: 2 steps.", "3 + 2 = 5."], ["Draw an open number line.", "Write +3 and +2 on the jumps."],
           "“The numbers are close, so we count on.”", "Count on with fingers from 897.", [NLT(895, 904, 1, [[897, 900, "+3"], [900, 902, "+2"]])]),
        SP(["Walk a number line from 1,894 to 1,900: 6 steps.", "Walk on to 1,902: 2 steps.", "6 + 2 = 8."], ["Draw an open number line.", "Jump to 1,900, then to 1,902."],
           "“Jump to the round number first.”", "Do 102 − 94 first.", [NLT(1892, 1904, 1, [[1894, 1900, "+6"], [1900, 1902, "+2"]])]),
        SP(["Make 2,027 with counters.", "Take away 2 thousands: 27.", "We took 1 too many. Put 1 back: 28."], ["Draw a number line from 1,999 to 2,027.", "Jump +1 to 2,000, then +27."],
           "“2,000 is 1 more than 1,999, so add 1 back.”", "Count on from 1,999 to check.", [NLT(1995, 2030, 5, [[1999, 2000, "+1"], [2000, 2027, "+27"]])]),
        SP(["Write 6,000 and 2,145 on cards.", "Take 1 from each: 5,999 and 2,144.", "Subtract in columns: no exchange."], ["Write 5,999 − 2,144 in columns.", "9 − 4, 9 − 4, 9 − 1, 5 − 2."],
           "“6,000 has zeros. 5,999 has none, so no exchange.”", "Do 1,000 − 145 as 999 − 144 first.", [SUBT(5999, 2144), SUBT(6000, 2145)]),
        SP(["Build towers of 5 and 3 cubes.", "Take 1 off both. Add 1 to both. The gap stays.", "Take 1 off only one tower: the gap changes."], ["For each card, write the change under each number: −1 −1, +1 +1.", "Same change on both: circle it."],
           "“The same change to both numbers keeps the difference.”", "Check one card at a time.", [SUBT(3000, 1276), SUBT(2999, 1275)]),
        SP(["Make 5,147 with counters.", "Take away 1 thousand: 4,147.", "997 is 3 less than 1,000: put 3 back: 4,150."], ["Draw a number line from 5,147.", "Jump back 1,000, then forward 3."],
           "“We took 3 too many, so we add 3 back.”", "Do 147 − 97 first: take 100, add 3.", [NLT(4100, 5200, 100, [[5147, 4147, "−1,000"], [4147, 4150, "+3"]]), SUBT(5147, 997)]),
        SP(["Write 3,002 and 1,785 on cards.", "Take 3 from each: 2,999 and 1,782.", "Subtract in columns: 1,217."], ["Draw a part-whole bar: whole 3,002, part 1,785 blue.", "The other part is not blue."],
           "“The lights that are not blue are the other part. Find the difference.”", "Count on from 1,785 to 3,002 to check.", [{"k": "partwhole", "whole": 3002, "parts": [1785, "?"]}, SUBT(2999, 1782)]),
        SP(["Make 4,562 with counters.", "Take away 2 thousands: 2,562.", "1,999 is 1 less than 2,000. Put 1 back: 2,563."], ["Draw a number line from 4,562.", "Jump back 2,000, forward 1. Ring the + 1."],
           "“Eman took away 1 too many, so she adds 1 back.”", "Try it with 12 − 9: take 10, add 1.", [NLT(2500, 4600, 100, [[4562, 2562, "−2,000"], [2562, 2563, "+1"]])]),
    ],
    "exit": [
        SP(["Make 2,907. Take away 2 thousands: 907.", "Put 1 back: 908."], ["Draw a number line: back 2,000, forward 1."],
           "“1,999 is 1 less than 2,000.”", "Exit ticket: support only after the student tries alone.", [NLT(900, 2950, 50, [[2907, 907, "−2,000"], [907, 908, "+1"]])]),
        SP(["Build towers of 5 and 3 cubes.", "Take 1 off each. Is the gap the same?"], ["Write −1 under 5,000 and under 3,724."],
           "“The same change to both numbers keeps the difference.”", "Exit ticket: support only after the student tries alone.", [SUBT(4999, 3723)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 by 8.", steps=["Read 7 × 8.", "Use 5 × 8 = 40.", "2 × 8 = 16. 40 + 16 = 56."],
        point="7 × 8 is 7 groups of 8. Split 7 into 5 and 2.", ell="Frame: “7 × 8 = ___.”", tier2="Give a multiplication chart, 8s column.",
        watch="Writing 54 or 15 (7 + 8). Response: “7 groups of 8. Use 5 × 8 first.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}],
        support=SP(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Count 2 rows: 16.", "Add: 56."], ["Draw an array of 7 rows of 8.", "Draw a line after 5 rows."],
                   "“5 eights and 2 eights make 7 eights.”", "Count in 8s on fingers.", [{"k": "equalgroups", "groups": 7, "each": 8}])),
    _gd(intro="In this box we change meters to centimeters.", steps=["1 meter is 100 centimeters.", "Write 100."],
        point="A meter stick has 100 centimeters on it.", ell="Frame: “1 m = ___ cm.”", tier2="Show a meter stick.",
        watch="Writing 10 or 1,000. Response: “Count the 10s on the meter stick.”", tools=[{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
        support=SP(["Lay 10 rods of 10 cm along a meter stick.", "Count in 10s: 100 cm."], ["Draw a long bar for 1 m.", "Split it into 10 parts of 10 cm."],
                   "“1 meter is 100 centimeters.”", "Count in 10s to 100 first.", [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}])),
    _gd(intro="In this box we make a whole from quarters.", steps=["A whole has 4 quarters.", "4 quarters make 1 whole.", "Write 1."],
        point="When all 4 equal parts are there, we have 1 whole.", ell="Frame: “4 quarters = ___ whole.”", tier2="Give a circle cut into 4 quarters.",
        watch="Writing 4. Response: “Put the 4 parts together. How many wholes?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "fractioncircles"}],
        support=SP(["Put 4 quarter pieces together.", "They make 1 whole circle."], ["Draw a bar with 4 parts.", "Shade all 4: 1 whole."],
                   "“4 quarters make 1 whole.”", "Fold a paper square into quarters and open it.", [{"k": "fractionbar", "den": 4, "shaded": 4}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is just past 7.", "The long hand is on 4: 4 fives is 20.", "Write 7:20."],
        point="The long hand counts minutes in 5s: 4 is 20 minutes.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock to move the hands.",
        watch="Writing 4:35 (hands swapped). Response: “The short hand is the hour.”", tools=[{"k": "clock", "time": "7:20"}],
        support=SP(["Set 7:20 on a clock.", "Count the minutes in 5s: 5, 10, 15, 20."], ["Draw the clock face.", "Write 5, 10, 15, 20 next to 1, 2, 3, 4."],
                   "“The short hand shows the hour. The long hand shows the minutes.”", "Read the hour first, then the minutes.", [{"k": "clock", "time": "7:20", "digital": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
nofrac(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Most items are 4-digit subtractions (3,008 - 2,990): Grade 4 (4.NBT.B.4)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
