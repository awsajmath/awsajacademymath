"""G2 · Break apart the whole (support block, G2 W08).
Sources: WRM Y3 Summer Block 1 (Fractions B) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub;
site Grade 2 resources, block 8 step 3). Pictures are redrawn (defs/_yb24.py, defs/_g3_fractions.py): bars split into
equal parts with the parts of 1 whole in different colors, fraction part-whole models with 1 as the whole, and
stacked-fraction number sentences with write-in boxes. Within 1 whole, same denominator. Fractions are always
stacked."""
from lessons import _gd, coins_svg, lines
from defs._yb24 import (vstack, hstack, bars, segbar, xeq, choices, fr, finish, calc, Wm, wq, W, nc, FBT, FILLS)
from defs._g3_fractions import pwf

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
E = lambda *items, fs=40: xeq(list(items), fs=fs)
SB = lambda d, segs, unit=200, h=40: nc(segbar(d, segs, unit=unit, h=h))         # a picture: the write-in boxes under it set its size
PW = lambda whole, parts: pwf(whole, parts, r=50, fs=28, gap=34)
PWT = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}

L = dict(
    id="G2_Partition_the_whole", warm_h=30, check_h=48,
    tools=["fractionbar", "partwhole", "barmodel", "numberline"],
    grade="Grade 2",
    title="Break apart the whole",
    ican="I can split 1 whole into fraction parts and find the missing part.",
    ccss="4.NF.B.3",
    wrm="WRM Year 3 · Summer Block 1 · Step 3",
    warm_domains=["Multiplication facts", "Money", "Place value", "Fractions"],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{pwf("10", ["6", None], r=40, fs=26, gap=30)}</div>', a="4", slide="10 = 6 + ___"),
        dict(q=f'Find the fraction shaded.<div class="vis">{bars([(2, 5)], unit=280, label=False)}</div>' + xeq([(None, None)], fs=36, write=True), a="2/5",
             slide="2 of 5 equal parts are shaded. What fraction is shaded?"),
        dict(q=f'How many equal parts?<div class="vis">{bars([(0, 8)], unit=300, label=False)}</div>' + fr("{B} equal parts"), a="8", slide="How many equal parts is the bar split into?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it: 1"), ("partition", "split into parts"), ("denominator", "how many equal parts in 1 whole")],
        svg=vstack(nc(segbar(7, [3, 4], unit=340, h=50)), E((3, 7), "+", (4, 7), "=", "1", fs=36), gap=14),
        rule="When the numerator and the denominator are the same, the fraction is 1 whole. The parts of 1 whole add to 1: 3/7 + 4/7 = 1.",
        stem="I have ___ sevenths, so I need ___ more sevenths to make 1 whole.",
    ),
    ido=[
        dict(prompt="All the parts are shaded. Complete.", svg=vstack(SB(4, [4]), xeq([(None, None), "=", "1"], fs=36, write=True), gap=14), work="", a="4/4 = 1",
             notes="SAY: 'The whole is divided into 4 equal parts. All 4 are shaded.' Write 4/4. 'When the numerator and the denominator are the same, the fraction is 1 whole.'"),
        dict(prompt="Complete. Use the bar.", svg=vstack(SB(3, [1, 2]), xeq(["1", "=", (1, 3), "+", (None, None)], fs=36, write=True), gap=14), work="", a="2/3",
             notes="DO: point to the blue part: 1 third. 'How many thirds are left?' Count: 2. SAY: '1 = 1/3 + 2/3. Say it the other way: 1 = 2/3 + 1/3.'"),
        dict(prompt="Mo eats 3/7 of the dates. Dana eats the rest. Find the fraction Dana eats.", svg=vstack(SB(7, [3]), xeq([(3, 7), "+", (None, None), "=", "1"], fs=36, write=True), gap=14),
             work="", a="4/7",
             notes="THINK ALOUD: 'The whole bag is 1, that is 7 sevenths. Mo has 3 sevenths. How many more sevenths to make 7 sevenths?' 3 + 4 = 7. 'Dana eats 4/7.'"),
    ],
    wedo=[
        dict(prompt="Complete. Use the bar.", svg=vstack(SB(5, [2]), xeq(["1", "=", (2, 5), "+", (None, None)], fs=36, write=True), gap=14), work="", a="3/5",
             notes="Partner A shades or points to 2 fifths; partner B counts the empty parts: 3. Both say: 'I have 2 fifths, so I need 3 more fifths to make 1 whole.'"),
        dict(prompt="Complete the part-whole model.", svg=PW("1", [(5, 8), None]), work="", a="3/8",
             notes="ASK: 'The whole is 1: that is 8 eighths. One part is 5 eighths. What is the other part?' (3 eighths.) SAY: '5 + 3 = 8, so 5/8 + 3/8 = 1.'"),
        dict(prompt="True or false? Circle one.", svg=E((6, 6), "=", "1"), work=TF, a="True: all 6 sixths make 1 whole.",
             notes="ASK: 'How many parts in the whole? How many do we have?' (6 and 6.) SAY: 'All the parts: 1 whole.' Draw a bar of 6 and shade it all."),
        dict(prompt="Find all the ways to make 1 with quarters.", svg=vstack(*[xeq(["1", "=", (None, 4), "+", (None, 4)], fs=40, write=True) for _ in range(3)], gap=10), work="",
             a="1/4 + 3/4, 2/4 + 2/4, 3/4 + 1/4",
             notes="Work in order: 'Start with 1 quarter. What makes 4 quarters?' (3 quarters.) Then 2 + 2, then 3 + 1. SAY: 'The numerators add to 4.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete. Use the bar.", svg=vstack(SB(6, [4]), xeq([(4, 6), "+", (None, None), "=", "1"], fs=36, write=True), gap=14), work="", a="2/6"),
        dict(stars=1, prompt="Complete. Use the bar.", svg=vstack(SB(9, [3]), xeq(["1", "=", (3, 9), "+", (None, None)], fs=36, write=True), gap=14), work="", a="6/9"),
        dict(stars=1, prompt="Complete.", svg=xeq(["1", "=", (None, None), "+", (7, 10)], fs=44, write=True), work="", a="3/10"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=PW("1", [(2, 7), None]), work="", a="5/7"),
        dict(stars=2, prompt="Circle all the fractions that are equal to 1.", svg="", work=choices(["5/5", "1/5", "8/8", "3/4"]), a="5/5 and 8/8"),
        dict(stars=2, prompt="Complete. Use the bar.", svg=vstack(SB(6, [1, 2]), xeq(["1", "=", (1, 6), "+", (2, 6), "+", (None, None)], fs=28, write=True), gap=14), work="", a="3/6"),
        dict(stars=3, prompt="A class has 28 children. 12/28 drink milk. 9/28 drink water. The rest drink juice. What fraction drink juice?",
             svg="", work=True, multistep=True, a="7/28 (12 + 9 = 21, and 21 + 7 = 28)"),
        dict(stars=3, prompt="Rania says 3/8 + 3/8 = 1. True or false? Explain why.", svg=vstack(SB(8, [3]), xeq([(3, 8), "+", (None, None), "=", "1"], fs=36, write=True), gap=14), work=TF, a="False. 3/8 + 5/8 = 1 (3 + 5 = 8)."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=xeq([(5, 9), "+", (None, None), "=", "1"], fs=44, write=True), work="", a="4/9"),
        dict(wide=True, prompt="True or false? When the numerator and the denominator are the same, the fraction is 1.", svg="", work=TF, a="True: all the equal parts are 1 whole."),
    ],
)

L["warm4"] = [
    calc("5 × 4 =", "20", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([50, 25, 5], grade="Grade 2"), "{B} dirhams"), "80 dirhams",
       "Count the money: 50 dh, 25 dh, 5 dh. ___ dirhams", "Money", "last term"),
    Wm(wq("Write the number.<br>6 hundreds, 0 tens, 4 ones.", None, "{B}"), "604", "6 hundreds, 0 tens, 4 ones = ___", "Place value", "last month"),
    Wm("Circle the greater fraction." + choices(["1/3", "1/5"]), "1/3", "Which is greater, 1/3 or 1/5?", "Fractions", "last week"),
]
L["student_intro"] = "In this lesson we will split 1 whole into fraction parts. We find the part that is missing to make 1 whole."

# ---------- Guide D (Y3 Sum B1 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 3 · Break apart the whole"
L["guide_url"] = "https://drive.google.com/file/d/1o_TU-d2nBuvbKZFv2ipk3j2ZhDMFY4VO/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A whole can be split into fraction parts that add back to 1 whole; when the numerator and the denominator are the same, the fraction is 1: “The whole is divided into ___ equal parts. 1 = ___ + ___.”</p>
<div class="dnm"><b>Do not miss:</b> the parts of 1 whole have the same denominator, and their numerators add to the denominator.</div>
<h4>Key model</h4><p>A fraction bar split into equal parts, then a part-whole model with 1 as the whole.</p>
<h4>Avoid</h4><p>Equivalent fractions, simplifying, different denominators. Keep every example within 1 whole.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), money (last term), place value (last month), fractions (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bond: 10 = 6 + 4.</li><li>Name a shaded fraction: 2 fifths.</li><li>Count the equal parts: 8.</li></ul>
<div class="dnm"><b>Gate:</b> if number bonds are not secure, students cannot find the missing part. Run a part-whole model with 10 and a part of 6, then 7, before the main task.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it: 1</li><li><b>break apart</b> = split into parts</li><li><b>denominator</b> = how many equal parts in 1 whole</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts is the whole split into?”</li><li>“What do you notice when the numerator and the denominator are the same?”</li><li>“You have ___ sevenths. How many more to make a whole?”</li></ul>
<h4>Routine</h4><p>Read it, shade it, say “shaded, not shaded”, write the sum.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>All 4 quarters shaded: 4/4 = 1.</li><li>Break apart 1 into 1 third and 2 thirds; say it both ways.</li><li>Mo and Dana: find the missing part to make 1.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing the same fraction as the missing part (3/7 + 3/7):</b> “Shade 3. How many parts are left?”</li><li><b>Adding the denominators (3/7 + 4/7 = 7/14):</b> “Same parts, so the denominator stays. Add only the numerators.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the shaded parts, partner B counts the parts not shaded; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Says 6/6 is not 1:</b> “Every part is shaded. That is the whole.”</li><li><b>Missing a way with quarters:</b> “Start at 1 quarter and go in order.”</li></ul>
<h4>If stuck</h4><p>Use halves and thirds first; pair each with a whole-number bond (2 and 3 make 5).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction bars on the tables. The class problem (★★★) has grid paper to work on.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 whole = n/n, split into two parts, find the missing part. Leave three parts and the class problem until two parts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/9 + 4/9 = 1. Shows: finds the missing part to 1.</li><li>True: n/n = 1. Shows: knows every equal part is the whole.</li></ul>
<h4>Show call</h4><p>Show a bar of 7 with 3 shaded. “What fraction is shaded? What fraction is not shaded? How do you know they make 1?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is divided into ___ equal parts.” “I have ___ fifths, so I need ___ more fifths to make a whole.”</p><h4>Support</h4><p>Fraction bars, paper strips, part-whole mats.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Multiplication chart, play dirham coins, base 10 for 604, fraction strips.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, break apart, denominator.",
    point="1 whole is all its equal parts, so the numerators of the parts add to the denominator: 3 sevenths + 4 sevenths is 7 sevenths, 1 whole.",
    ell="Pre-teach: whole (hands around the full bar), partition (cut the bar with your hand), denominator (point to the bottom number).",
    student="“I have 3 sevenths, so I need 4 more sevenths to make 1 whole.” Choral, partner, alone.",
    tier2="A paper strip folded into 7: color 3 parts one color and 4 parts another.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the missing part of 10.", steps=["The whole is 10.", "One part is 6.", "6 and 4 make 10. Write 4."], tools=[PWT(10, [6, "?"])],
        point="Parts add to the whole; today the whole is 1.", ell="Frame: “6 and ___ make 10.”", tier2="10 cubes: take 6, count the rest.",
        watch="Writing 16. Response: “The whole is the biggest number.”", stuck="Gate: if bonds to 10 are not secure, practice with cubes first."),
    _gd(intro="In this problem we name the shaded fraction.", steps=["Count all the equal parts: 5.", "Count the shaded parts: 2.", "Write 2 over 5."], tools=[FBT(5, 2)],
        point="Denominator: all the equal parts. Numerator: the shaded parts.", ell="Frame: “2 out of 5 equal parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 2 over 3 (counts the parts not shaded). Response: “Count all the parts.”"),
    _gd(intro="In this problem we count the equal parts.", steps=["Touch each part.", "Count to 8.", "Write 8."], tools=[FBT(8, 0)],
        point="The number of equal parts in 1 whole is the denominator.", ell="Frame: “The bar has ___ equal parts.”", tier2="Count with a finger on each part.",
        watch="Counting the lines (7). Response: “Count the spaces, not the lines.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem all the parts are shaded.", steps=["Count the equal parts: 4.", "Count the shaded parts: 4.", "Write 4 over 4.", "4 quarters is 1 whole."], tools=[FBT(4, 4)],
        point="Numerator and denominator the same: we have every part, so it is 1 whole.", say="“What do you notice when the numerator and denominator are the same?”",
        student="“4/4 is 1 whole.”", ell="Gesture: hands around the full bar: “the whole”.", tier2="Fold a strip in 4 and color all 4.",
        watch="Saying 4/4 is 4. Response: “Is it more than the bar? It is the whole bar: 1.”"),
    _gd(intro="In this problem we split 1 whole into thirds.", steps=["1 third is blue.", "Count the other parts: 2 thirds.", "Write 2 over 3.", "Say it both ways round."], tools=[FBT(3, 1)],
        point="1 = 1/3 + 2/3 because the 3 parts together are the whole bar.", say="“1 whole is 1 third and 2 thirds.”",
        student="“1 = 1/3 + 2/3. 1 = 2/3 + 1/3.”", ell="Frame: “1 whole is ___ and ___.”", tier2="Color a 3-part strip in 2 colors.",
        watch="Writing 2/6 (adds the denominators). Response: “The parts are still thirds.”"),
    _gd(intro="In this problem Mo and Dana share a bag of dates.", steps=["The bag is 1 whole: 7 sevenths.", "Mo eats 3 sevenths.", "7 − 3 = 4.", "Dana eats 4 sevenths."],
        tools=[FBT(7, 3), {"k": "barmodel", "mode": "partwhole", "whole": "1", "parts": ["3/7", "?"]}],
        point="The missing part is the parts left in the whole: numerators make 7.", say="“You have 3 sevenths. How many more to make a whole?”",
        student="“Mo has 3 sevenths, so Dana has 4 more sevenths.”", ell="Pre-teach “the rest” (all the others). Act it out with 7 cubes.", tier2="7 cubes in a bag: take 3, count the rest.",
        watch="Writing 3/7 again. Response: “Shade 3. How many parts are left?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the missing fifths.", steps=["2 fifths are shaded.", "Count the parts not shaded: 3.", "Write 3 over 5."], tools=[FBT(5, 2)],
        point="2 + 3 = 5, so 2 fifths and 3 fifths make 5 fifths: 1 whole.", student="“I have 2 fifths, so I need 3 more fifths to make 1 whole.”",
        ell="Partners say the stem together, then alone.", tier2="A 5-part strip: shade 2, count the rest.",
        watch="Writing 3/3. Response: “The parts are fifths. Keep the 5.”"),
    _gd(intro="In this problem 1 is the whole.", steps=["The whole is 1: 8 eighths.", "One part is 5 eighths.", "5 + 3 = 8.", "Write 3 over 8."], tools=[PWT("1", ["5/8", "?"])],
        point="A part-whole model works with fractions too: the parts make the whole, 1.", student="“5/8 + 3/8 = 1.”",
        ell="Frame: “The whole is 1. One part is ___. The other part is ___.”", tier2="A strip of 8 beside the model.",
        watch="Writing 5/8. Response: “The whole is 1. What is left?”"),
    _gd(intro="In this problem we check 6 sixths = 1.", steps=["Numerator: 6. Denominator: 6.", "All the parts: 1 whole.", "Circle True."], tools=[FBT(6, 6)],
        point="Every equal part shaded is the whole, so n over n is always 1.", student="“True. 6/6 is 1 whole.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Shade a 6-part strip.",
        watch="Circling False because 6 is not 1. Response: “How much of the bar is shaded?”"),
    _gd(intro="In this problem we find all the ways to make 1 with quarters.", steps=["Start with 1 quarter: 1 + 3 = 4.", "Then 2 quarters: 2 + 2 = 4.", "Then 3 quarters: 3 + 1 = 4."], tools=[FBT(4, 1)],
        point="Work in order so no way is missed: the numerators always add to 4.", student="“1/4 + 3/4 = 1.”",
        ell="Frame: “___ quarters and ___ quarters make 1 whole.”", tier2="A 4-part strip and 2 colors of pencils.",
        watch="Writing 4/4 + 0/4 only, or the same way twice. Response: “Go in order: 1, then 2, then 3.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 4 sixths are shaded.", tools=[FBT(6, 4)], point="The parts not shaded make the rest of the whole.",
        steps="1. 4 sixths are shaded. 2. Count the parts not shaded: 2. 3. Write 2 over 6.", tell="“Count the parts that are NOT shaded.”",
        ell="Frame: “I have 4 sixths, so I need 2 more sixths.”", tier2="Cover the shaded parts and count the rest.",
        watch="Writing 4/6. Response: “That is the shaded part. What is left?”"),
    _gd(intro="In this problem 3 ninths are shaded.", tools=[FBT(9, 3)], point="3 + 6 = 9, so 3 ninths + 6 ninths = 1.",
        steps="1. 3 ninths are shaded. 2. Count the rest: 6. 3. Write 6 over 9.", tell="“The denominator stays 9.”",
        ell="Frame: “1 = 3/9 + ___.”", tier2="Count with a finger.", watch="Writing 6/18. Response: “Add only the numerators.”"),
    _gd(intro="In this problem there is no bar.", tools=[FBT(10, 7)], point="Use the number bond: 3 + 7 = 10.",
        steps="1. The denominator is 10. 2. 7 and ___ make 10: 3. 3. Write 3 over 10.", tell="“Think: what makes 10?”",
        ell="Frame: “7 and ___ make 10.”", tier2="Draw a quick bar of 10.", watch="Writing 3/7. Response: “The parts are tenths.”"),
    _gd(intro="In this problem the whole is 1.", tools=[PWT("1", ["2/7", "?"])], point="2 + 5 = 7: the other part is 5 sevenths.",
        steps="1. The whole is 1: 7 sevenths. 2. One part is 2 sevenths. 3. 2 + 5 = 7. 4. Write 5 over 7.", tell="“The whole is 1. Find the missing part.”",
        ell="Frame: “The other part is ___.”", tier2="A strip of 7 beside the model.", watch="Writing 2/7. Response: “What is left?”"),
    _gd(intro="In this problem we circle all the fractions equal to 1.", tools=[FBT(5, 5), FBT(8, 8)], point="Numerator and denominator the same: 1 whole.",
        steps="1. Look at each fraction. 2. Are the numerator and the denominator the same? 3. Circle it. 4. Check all 4.",
        tell="“Circle ALL the right ones. There is more than one.”", ell="Frame: “5/5 is 1 because the numbers are the same.”", tier2="Shade a strip for each.",
        watch="Circling 1/5 because it has a 1. Response: “Is all of the whole shaded?”"),
    _gd(intro="In this problem 1 whole is split into 3 parts.", tools=[FBT(6, 3)], point="Three parts still add to the whole: 1 + 2 + 3 = 6.",
        steps="1. 1 sixth and 2 sixths are shaded. 2. Count the rest: 3. 3. Write 3 over 6.", tell="“Count the parts not shaded.”",
        ell="Frame: “1 = 1/6 + 2/6 + ___.”", tier2="Three colors on a 6-part strip.", watch="Writing 3/6 + 3/6. Response: “There are 3 parts.”"),
    _gd(intro="In this problem a class of 28 drink milk, water or juice.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 28, "parts": [12, 9, "?"]}],
        point="All 28 children are the whole, so the 3 fractions add to 28 twenty-eighths.",
        steps="1. The whole class: 28 twenty-eighths. 2. Milk and water: 12 + 9 = 21. 3. 28 − 21 = 7. 4. Juice: 7 over 28.",
        tell="“Use the grid paper. Do 2 steps: add, then find what is left.”",
        ell="Pre-teach milk, water, juice with pictures. Frame: “___ drink juice.”", tier2="A bar of 28 squares on the grid: color 12, then 9.",
        watch="Writing 21/28 (stops after step 1). Response: “21 drink milk or water. How many drink juice?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem we check Rania's sum.", tools=[FBT(8, 3)], point="3 + 3 = 6, not 8: Rania needs 5 eighths.",
        steps="1. 3 + 3 = 6 eighths. 2. 1 whole is 8 eighths. 3. Circle False. 4. Write 5 over 8.", tell="“How many eighths make 1 whole?”",
        ell="Frame: “False. 3/8 + 5/8 = 1.”", tier2="Shade 3 eighths, then count the rest.", watch="Circling True. Response: “Shade 3 eighths twice. Is the bar full?”",
        reveals="Knows the parts must add to the denominator. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the missing part to 1.", steps=["5 ninths.", "5 and 4 make 9.", "Write 4 over 9."], tools=[FBT(9, 5)],
        point="Find the missing part to 1.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 5/9 or 4/18. Note it for tomorrow.", reveals="Finds the missing part to 1."),
    _gd(intro="In this problem we check a rule about 1 whole.", steps=["Numerator = denominator.", "Every equal part is shaded.", "Circle True."], tools=[FBT(5, 5)],
        point="n over n = 1.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling False. Note who for tomorrow.", reveals="Knows n over n is 1 whole."),
]): p["guide"] = g
finish(L)


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


_W = {3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths"}


def _miss(d, have, extra=None):
    """support card: have/d + ? = 1."""
    w = _W[d]
    return _S([f"Take a strip of {d} equal parts: that is 1 whole.", f"Cover {have} parts with cubes.", f"Count the parts not covered: {d - have}."],
              [f"Draw a bar of {d} parts. Shade {have}.", f"The empty parts are {d - have} {w}.", f"{have} + {d - have} = {d}: 1 whole."],
              f"“{d} {w} make 1 whole. I have {have}, so I need {d - have} more.”", [FBT(d, have), PWT("1", [f"{have}/{d}", "?"])], extra)


L["warm4_guides"] = [
    _G(intro="In this box we multiply 5 by 4.", steps=["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
       point="5 × 4 is 4 groups of 5, so we count in 5s 4 times.", ell="Frame: “4 groups of 5 is ___.”", tier2="Counters on 4 plates.",
       watch="Writing 9 (adds). Response: “× means groups of.”", tools=[{"k": "array", "rows": 4, "cols": 5}],
       support=_S(["Put 5 counters on each of 4 plates.", "Count in 5s: 20."], ["Draw 4 rows of 5 dots.", "Count each row."], "“4 groups of 5 is 20.”",
                  [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])),
    _G(intro="In this box we count the money.", steps=["Start with 50 dh.", "Count on 25: 75.", "Count on 5: 80."],
       point="We start with the biggest coin and count on.", ell="Frame: “There are ___ dirhams.”", tier2="Coin circles.",
       watch="Writing 3. Response: “Count the dirhams.”", tools=[{"k": "coins", "coins": [50, 25, 5]}],
       support=_S(["Lay 50 dh, 25 dh and 5 dh coins.", "Count on: 50, 75, 80."], ["Draw a line 50 to 80.", "Jump +25, then +5."], "“Count the dirhams on each coin.”",
                  [{"k": "coins", "coins": [50, 25, 5]}])),
    _G(intro="In this box we write 6 hundreds, 0 tens, 4 ones.", steps=["Hundreds: 6.", "Tens: 0.", "Ones: 4. Write 604."],
       point="0 holds the tens place so the 6 stays in the hundreds.", ell="Frame: “6 hundreds, 0 tens, 4 ones is ___.”", tier2="Place value chart.",
       watch="Writing 64. Response: “Hold the tens place with 0.”", tools=[{"k": "pvchart", "digits": 604}],
       support=_S(["Put 6 flats and 4 cubes on a chart.", "The tens column is empty: 0."], ["Draw H | T | O. Write 6, 0, 4."], "“0 tens: the 0 holds the place.”",
                  [{"k": "pvchart", "digits": 604}])),
    _G(intro="In this box we compare 1 third and 1 fifth.", steps=["Look at 2 bars the same size.", "1 third is 1 of 3 parts. 1 fifth is 1 of 5 parts.", "Thirds are bigger: circle 1 third."],
       point="The whole is cut into fewer parts for thirds, so each third is bigger than a fifth.", ell="Frame: “1 third is greater than 1 fifth.”",
       tier2="2 paper strips folded into 3 and 5.", watch="Circling 1 fifth (5 is bigger). Response: “More parts means smaller parts.”",
       tools=[{"k": "fractionlines", "dens": [3, 5]}],
       support=_S(["Fold one strip into 3 and one into 5.", "Lay 1 third next to 1 fifth.", "The third is longer."], ["Draw 2 bars the same length: 3 parts and 5 parts.", "Shade 1 part of each. Compare."],
                  "“Fewer parts, bigger parts.”", [FBT(3, 1), FBT(5, 1)])),
]

_add_support(L, {
    "prereq": [_S(["Take 10 cubes.", "Move 6 to one side.", "Count the rest: 4."], ["Draw a bar of 10 split into 6 and ?.", "Count on from 6 to 10."], "“6 and 4 make 10.”", [PWT(10, [6, "?"])]),
               _S(["Take a strip of 5 parts. Cover 2.", "All parts: 5 (bottom). Covered: 2 (top)."], ["Count all the parts. Write 5 on the bottom.", "Count the shaded. Write 2 on top."],
                  "“The bottom number is all the equal parts.”", [FBT(5, 2)]),
               _S(["Put a cube on each part of the bar.", "Count the cubes: 8."], ["Touch each space, not the lines.", "Count to 8."], "“Count the parts, not the lines.”", [FBT(8, 0)])],
    "ido": [_S(["Take a strip of 4 parts.", "Cover all 4.", "The whole strip is covered: 1 whole."], ["Draw a bar of 4. Shade all 4.", "Write 4 over 4 = 1."],
               "“All the parts: the whole.”", [FBT(4, 4)]),
            _miss(3, 1), _miss(7, 3, "Act it out: 7 dates (cubes) in a bag; Mo takes 3, Dana has the rest.")],
    "wedo": [_miss(5, 2), _miss(8, 5),
             _S(["Take a strip of 6 parts.", "Cover all 6: the whole strip.", "6 sixths is 1 whole: True."], ["Draw a bar of 6. Shade all 6."], "“Every part shaded is 1 whole.”", [FBT(6, 6)]),
             _S(["Take a strip of 4 parts and 2 colors of cubes.", "Make 1 + 3, then 2 + 2, then 3 + 1."], ["Draw 3 bars of 4.", "Shade 1, 2, then 3 parts. Write each pair."],
                "“The numerators always make 4.”", [FBT(4, 1), FBT(4, 2), FBT(4, 3)])],
    "youdo": [_miss(6, 4), _miss(9, 3), _miss(10, 7), _miss(7, 2),
              _S(["Make strips for 5 fifths, 1 fifth, 8 eighths, 3 quarters.", "Which strips are fully covered? 5 fifths and 8 eighths."], ["Draw a bar for each. Shade the numerator.", "Ring the bars that are full."],
                 "“Numerator = denominator: the whole bar.”", [FBT(5, 5), FBT(5, 1), FBT(8, 8), FBT(4, 3)]),
              _miss(6, 3, "Cover 1 part in one color and 2 parts in another: 3 parts are left."),
              _S(["Line up 28 cubes: the whole class.", "Color 12 for milk and 9 for water: 21.", "Count the rest: 7 juice."], ["Draw a bar of 28 squares on the grid.", "Shade 12, then 9. Count the empty: 7."],
                 "“The whole class is 28 twenty-eighths.”", [{"k": "barmodel", "mode": "partwhole", "whole": 28, "parts": [12, 9, "?"]}]),
              _miss(8, 3, "Then cover 3 more: the strip is not full, so 3 eighths + 3 eighths is not 1.")],
    "exit": [_miss(9, 5),
             _S(["Take strips of 3, 5 and 8 parts.", "Cover all the parts of each: always the whole strip."], ["Draw 3 bars. Shade every part.", "Each one is 1 whole."], "“n out of n parts is 1 whole.”",
                [FBT(5, 5), FBT(8, 8)])],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Decomposing a fraction into a sum of fractions is Grade 4 (4.NF.B.3b)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['70 dirhams', '80 dirhams', '90 dirhams'], answer='80 dirhams', correct_when='Points to or taps 80 dirhams: 80 dirhams', tool={'k': 'coins', 'coins': [50, 25, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[603, 604, 605], answer=604, correct_when='Shows 604 (number cards, arrow cards or base ten): 604', tool={'k': 'pvchart', 'digits': 604}),
        dict(mode='tap', card='picture', prompt='Which is greater: point to 1 third or 1 fifth.', choices=['1 third', '1 fifth'], answer='1 third', correct_when='Points to or taps 1 third: 1/3 is greater than 1/5', tool={'k': 'fractionlines', 'dens': [3, 5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, '?']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='2 fifths', correct_when='Points to or taps 2 fifths: 2 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'fractionbar', 'den': 8, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='4 quarters is ___ whole.', correct_when='Says it (or points while the adult says it): 4 quarters = 1', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 sevenths', '4 sevenths', '5 sevenths'], answer='4 sevenths', correct_when='Points to or taps 4 sevenths: 4 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 3}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 fifths', '3 fifths', '4 fifths'], answer='3 fifths', correct_when='Points to or taps 3 fifths: 3 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 eighths', '3 eighths', '4 eighths'], answer='3 eighths', correct_when='Points to or taps 3 eighths: 3 eighths', tool={'k': 'partwhole', 'whole': '1', 'parts': ['5/8', '?']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: all 6 sixths make 1 whole.', tool={'k': 'fractionbar', 'den': 6, 'shaded': 6}),
        dict(mode='tap', card='word', prompt='Point to all the ways to make 1 with quarters.', choices=['1/4 + 3/4', '1/4 + 2/4', '2/4 + 2/4', '3/4 + 1/4'], answers=['1/4 + 3/4', '2/4 + 2/4', '3/4 + 1/4'], correct_when='Points to 1/4 + 3/4, 2/4 + 2/4 and 3/4 + 1/4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='4/6 + ___ = 1: point to the missing fraction.', choices=['1 sixth', '2 sixths', '3 sixths'], answer='2 sixths', correct_when='Points to or taps 2 sixths: 2 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 4}),
        dict(mode='tap', card='picture', prompt='1 = 3/9 + ___: point to the missing fraction.', choices=['5 ninths', '6 ninths', '7 ninths'], answer='6 ninths', correct_when='Points to or taps 6 ninths: 6 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='1 = ___ + 7/10: point to the missing fraction.', choices=['2 tenths', '3 tenths', '4 tenths'], answer='3 tenths', correct_when='Points to or taps 3 tenths: 3 tenths', tool={'k': 'fractionbar', 'den': 10, 'shaded': 7}),
        dict(mode='tap', card='picture', prompt='The whole is 1 and one part is 2/7: point to the other part.', choices=['4 sevenths', '5 sevenths', '6 sevenths'], answer='5 sevenths', correct_when='Points to or taps 5 sevenths: 5 sevenths', tool={'k': 'partwhole', 'whole': '1', 'parts': ['2/7', '?']}),
        dict(mode='tap', card='word', prompt='Point to all the fractions that are equal to 1.', choices=['5/5', '1/5', '8/8', '3/4'], answers=['5/5', '8/8'], correct_when='Points to 5/5 and 8/8', tool={'k': 'fractionbar', 'den': 5, 'shaded': 5}),
        dict(mode='tap', card='picture', prompt='1 = 1/6 + 2/6 + ___: point to the missing fraction.', choices=['2 sixths', '3 sixths', '4 sixths'], answer='3 sixths', correct_when='Points to or taps 3 sixths: 3 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 out of 28', '7 out of 28', '8 out of 28'], answer='7 out of 28', correct_when='Points to or taps 7 out of 28: 7 out of 28 (12 + 9 = 21, and 21 + 7 = 28)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 28, 'parts': [12, 9, '?']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 3 eighths + 5 eighths = 1 (3 + 5 = 8).', tool={'k': 'fractionbar', 'den': 8, 'shaded': 3}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 ninths', '4 ninths', '5 ninths'], answer='4 ninths', correct_when='Points to or taps 4 ninths: 4 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 5}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: all the equal parts are 1 whole.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 5}),
    ],
})
