"""G3 · Checking strategies.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 10 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a bar model (the whole on top, the two
parts below) for fact families and inverse checks, and the column method on a Th H T O grid (Teddy's working).
Built by year batch yb28 in the new design (support block, G3 W09)."""
import svg
from lessons import BOX, choices, yes_no, lines, _gd
from defs._yb24 import colm
from defs._cc_b2 import finish
from defs._yb28 import Wm, calc, fr, mc, circ, tf_rows, learn_intro, COLT

F = 'font-family="Andika, sans-serif"'


def bar(whole, a, b, w=440, h=52, fs=24, hide=()):
    """bar model: the whole on top (full width), the 2 parts below, sized by value. hide: 'w', 'a', 'b' left blank."""
    wa = max(90, min(w - 90, round(w * a / (a + b))))
    lab = lambda v, k: "" if k in hide else f"{v:,}"
    body = (f'<rect x="4" y="4" width="{w}" height="{h}" fill="#d6ecd0" stroke="#222" stroke-width="2" data-cell="0"/>'
            f'<text x="{4+w/2}" y="{4+h/2+fs*.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{lab(whole, "w")}</text>'
            f'<rect x="4" y="{8+h}" width="{wa}" height="{h}" fill="#dcd6f0" stroke="#222" stroke-width="2" data-cell="0"/>'
            f'<text x="{4+wa/2}" y="{8+h+h/2+fs*.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{lab(a, "a")}</text>'
            f'<rect x="{4+wa}" y="{8+h}" width="{w-wa}" height="{h}" fill="#f8dcc8" stroke="#222" stroke-width="2" data-cell="0"/>'
            f'<text x="{4+wa+(w-wa)/2}" y="{8+h+h/2+fs*.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{lab(b, "b")}</text>')
    return svg._svg(w + 8, 2 * h + 12, body)


BM = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
FAM = fr("{B} + {B} = {B}") + fr("{B} + {B} = {B}") + fr("{B} − {B} = {B}") + fr("{B} − {B} = {B}")

L = dict(
    id="G3_Checking_strategies", warm_h=30, check_h=48,
    tools=["barmodel", "column", "numberline", "pvchart"],
    grade="Grade 3",
    title="Checking strategies",
    ican="I can check an answer with the inverse and with an estimate.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 10",
    student_intro="In this lesson we will check our answers. We use the inverse and we estimate.",
    warm4=[
        Wm(calc("6 × 4 ="), "24", "6 × 4 = ___", "Times facts", "fluency", calc=True),
        Wm(f'Round 3,462 to the nearest 100.{fr("{B}")}', "3,500", "Round 3,462 to the nearest 100.", "Rounding", "last month"),
        Wm(calc("5,634 − 2,745 ="), "2,889", "5,634 − 2,745 = ___", "Subtract", "last week", calc=True),
        Wm(f'Circle the fraction equal to 1 half.{mc(["2/4", "2/3", "1/3"])}', "a) 2/4", "Which fraction is equal to 1 half: 2/4, 2/3 or 1/3?",
           "Fractions", "last term"),
    ],
    prereq=[
        dict(q=f'Find the whole.<div class="vis">{bar(200, 150, 50, w=300, hide=("w",))}</div>{fr("{B}")}', a="200",
             slide="The parts are 150 and 50. What is the whole?"),
        dict(q=f'What is the inverse of add?{choices(["add", "subtract"])}', a="subtract", slide="What is the inverse of add: add or subtract?"),
        dict(q=f'Is 5 + 3 equal to 3 + 5?{yes_no()}', a="Yes (both are 8)", slide="Is 5 + 3 equal to 3 + 5?"),
    ],
    intro=dict(
        vocab=[("inverse", "the opposite operation: − undoes +"), ("estimate", "a close answer from round numbers"),
               ("fact family", "2 add facts and 2 subtract facts from one bar")],
        svg=bar(3562, 2747, 815),
        rule="To check an addition, subtract a part from the whole. To check a subtraction, add the 2 parts. Estimate first.",
        stem="If ___ is the whole and ___ is a part, then ___ is the other part.",
    ),
    ido=[
        dict(wide=True, prompt="Write the fact family for the bar.", svg=bar(3562, 2747, 815), work=FAM,
             a="2,747 + 815 = 3,562. 815 + 2,747 = 3,562. 3,562 − 2,747 = 815. 3,562 − 815 = 2,747."),
        dict(prompt="Check 1,319 + 4,484 = 5,803. Use the inverse.", svg=bar(5803, 1319, 4484, w=360, fs=22),
             work=fr("5,803 − 4,484 = {B}"), a="1,319. The answer is correct."),
        dict(prompt="Ali has QR 2,358. He spends QR 1,209. Ali says he has QR 1,049 left. Estimate to check.",
             work=fr("2,400 − 1,200 = {B}") + fr("1,049 + 1,209 = {B}"),
             a="About 1,200, so 1,049 is too small. 1,049 + 1,209 = 2,258, not 2,358. The answer is QR 1,149."),
    ],
    wedo=[
        dict(prompt="271 + 516 = 787. Circle all the subtractions that check it.",
             work=circ(["787 − 271", "516 − 271", "271 − 787", "787 − 516"]), a="787 − 271 and 787 − 516"),
        dict(prompt="2,364 − 1,202 = 1,162. Circle all the additions that check it.",
             work=circ(["2,364 + 1,202", "1,162 + 1,202", "2,364 + 1,162", "1,202 + 1,162"]), a="1,162 + 1,202 and 1,202 + 1,162"),
        dict(prompt="Teddy adds 5,671 + 325 and gets 8,921. Teddy checks with the same addition. Is that a good check?",
             svg=colm("5671", "325 ", "+", ans="8921"), work=yes_no() + fr("5,671 + 325 = {B}"),
             a="No. Teddy did not line up the digits, and the same addition repeats the mistake. Use the inverse. 5,671 + 325 = 5,996."),
        dict(wide=True, prompt="Write the fact family for the bar.", svg=bar(4563, 2160, 2403), work=FAM,
             a="2,160 + 2,403 = 4,563. 2,403 + 2,160 = 4,563. 4,563 − 2,160 = 2,403. 4,563 − 2,403 = 2,160."),
    ],
    youdo=[
        dict(stars=1, prompt="Check 371 + 465 = 836. Use the inverse.", svg=bar(836, 371, 465, w=360, fs=22),
             work=fr("836 − 465 = {B}"), a="371. Correct."),
        dict(stars=1, prompt="Check 567 − 152 = 415. Add the 2 parts.", svg=bar(567, 152, 415, w=360, fs=22),
             work=fr("415 + 152 = {B}"), a="567. Correct."),
        dict(stars=1, prompt="1,574 + 3,432 = 5,006. Which subtraction checks it? Circle it.",
             work=mc(["5,006 − 3,432", "3,432 − 1,574", "5,006 + 1,574"]), a="a) 5,006 − 3,432"),
        dict(stars=2, prompt="Sara says 2,411 − 1,306 = 1,105. Check with the inverse. Is Sara right?",
             work=fr("1,105 + 1,306 = {B}") + yes_no(), a="2,411. Yes, Sara is right."),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("623 + 1,240 = 1,863", "2,483 − 617 = 1,866", "1,860 + 623 = 2,493"), a="True. True. False (2,483)."),
        dict(stars=2, prompt="Find 5,203 − 1,189. Then check with the inverse.",
             work=fr("5,203 − 1,189 = {B}") + fr("{B} + 1,189 = {B}"), a="4,014. 4,014 + 1,189 = 5,203.", multistep=True),
        dict(stars=3, prompt="Tiny says: 627 + ? = 943. The missing number is 1,570. Estimate to show Tiny is wrong. Explain why.",
             work=fr("900 − 600 = {B}") + lines(1), a="About 300, so 1,570 is far too big. The missing number is 316 (943 − 627).", multistep=True),
        dict(stars=3, prompt="Find 6,004 − 729. Then check with the inverse.",
             work=fr("6,004 − 729 = {B}") + fr("{B} + 729 = {B}"), a="5,275. 5,275 + 729 = 6,004.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="2,160 + 2,403 = 4,563. Write a subtraction that checks it.", work=fr("{B} − {B} = {B}"),
             a="4,563 − 2,403 = 2,160 (or 4,563 − 2,160 = 2,403)"),
        dict(wide=True, prompt="Mo says 3,412 − 1,195 = 2,317. Check with the inverse. Is Mo right?",
             work=fr("2,317 + 1,195 = {B}") + yes_no(), a="3,512, not 3,412. No. The answer is 2,217."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 10 · Checking strategies"
L["guide_url"] = "https://drive.google.com/file/d/1TkdqirRamLaIf8k_KkrVpk-LFB61yCj1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Addition and subtraction are inverse operations, so we check an answer with the inverse and with an estimate, not by doing the same calculation again: “To check I added, I subtract a part from the whole.”</p>
<div class="dnm"><b>Do not miss:</b> subtract a part from the WHOLE (not a part from a part). Doing the same calculation again repeats the same mistake.</div>
<h4>Key model</h4><p>The bar model: the whole on top, the 2 parts below. One bar gives a family of 4 facts.</p>
<h4>Avoid</h4><p>Teaching a new column method: the calculation is given, the job is checking it.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times facts (fluency), rounding (last month), subtract (last week), fractions (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Part, part, whole: 150 and 50 make 200.</li><li>The inverse of add is subtract.</li><li>5 + 3 = 3 + 5 (add in any order).</li></ul>
<div class="dnm"><b>Gate:</b> if part and whole are shaky, run the TA pre-teach: build 150 + 50 = 200, then write all 4 facts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the opposite operation: − undoes +</li><li><b>estimate</b> = a close answer from round numbers</li><li><b>fact family</b> = 2 add facts and 2 subtract facts from one bar</li></ul>
<h4>Teacher words</h4><ul><li>“What are the parts? What is the whole?”</li><li>“Given one fact, what other facts can you write?”</li><li>“To check, don't do it again: use the inverse and an estimate.”</li></ul>
<h4>Routine</h4><p>Estimate, calculate, then check with the inverse (whole − part, or part + part).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Bar 3,562 = 2,747 + 815: write the fact family.</li><li>Check 1,319 + 4,484 = 5,803 with 5,803 − 4,484.</li><li>Ali: estimate 2,400 − 1,200 = 1,200, so 1,049 is too small; check 1,049 + 1,209 = 2,258.</li></ol>
<h4>Watch for</h4><ul><li><b>Part − part:</b> “The whole is 5,803. Subtract a part from the whole.”</li><li><b>Says a − b = b − a:</b> “Addition swaps; subtraction does not. Try 5 − 3 and 3 − 5.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the whole and the parts on the bar. Partner B says the fact. Swap.</p>
<h4>Watch for</h4><ul><li><b>Teddy's check:</b> “The same addition gives the same mistake. Use the inverse.”</li><li><b>Circling 271 − 787:</b> “Can we take the whole from a part?”</li></ul>
<h4>If stuck</h4><p>Small numbers first: 6 + 4 = 10, check 10 − 4 = 6. Then the 4-digit numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Draw a bar for every check.</p>
<h4>Skip if overloaded</h4><p>Protect: one inverse check (whole − part) with a bar. Leave the estimate reasoning (Tiny) until inverse checking is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4,563 − 2,403 = 2,160. Shows: uses the inverse from the whole.</li><li>Mo: 2,317 + 1,195 = 3,512, not 3,412. Shows: uses the inverse to find a wrong answer.</li></ul>
<h4>Show call</h4><p>Tiny: 627 + ? = 943, “I think it is 1,570.” “Show by estimating that Tiny is wrong.” (About 900 − 600 = 300; the answer is 316.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If ___ is the whole and ___ is a part, then ___ is the other part.” “The inverse of + is −.” “To check I subtracted, I add the 2 parts.”</p><h4>Support</h4><p>Bar model cards, place value counters, a Th H T O grid.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: times facts, rounding, subtract, fractions.",
    ell="Point to the key word in each box: “round”, “half”.", tier2="Multiplication chart for box 1; number line for box 2; fraction strips for box 4.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(point="One bar shows 4 facts: the 2 parts make the whole, and the whole take away one part leaves the other. That is why the inverse checks an answer.",
    ell="Pre-teach inverse, estimate, fact family. Gesture: push the parts together (add), pull one away (subtract).",
    student="“If ___ is the whole and ___ is a part, then ___ is the other part.” Choral, partner, alone.",
    tier2="Build the bar with 2 colored paper strips under 1 long strip. Point to whole, part, part every time.",
    watch="Students who subtract a part from a part. Response: “Which is the whole? Start from the whole.”")
learn_intro(L, L["student_intro"])

finish(L, {
    "prereq": [
        dict(intro="In this problem we find the whole.", point="The 2 parts join to make the whole: 150 + 50 = 200.",
             steps=["Read the parts: 150 and 50.", "Add them.", "Write 200."], ell="Frame: “150 and 50 make 200.”",
             tier2="Base 10: 1 hundred and 5 tens, then 5 tens.", watch="Writing 100 (150 − 50). Response: “The whole is all of it. Join the parts.”",
             stuck="Gate: if part and whole are shaky, run the TA pre-teach first.", tools=[BM(200, [150, 50])]),
        dict(intro="In this problem we find the inverse of add.", point="Subtract undoes add: 5 + 3 = 8, and 8 − 3 = 5.",
             steps=["Think: 5 + 3 = 8.", "What takes us back to 5?", "Circle subtract."], ell="Gesture: step forward (add), step back (subtract).",
             tier2="Number line: hop on 3, hop back 3.", watch="Circling add. Response: “Does add take us back?”",
             tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 8, "+ 3"], [8, 5, "− 3"]]}]),
        dict(intro="In this problem we decide if 5 + 3 = 3 + 5.", point="We can add in any order: both are 8. Subtraction is not like this.",
             steps=["5 + 3 = 8.", "3 + 5 = 8.", "Same: circle Yes."], ell="Frame: “5 + 3 is equal to 3 + 5.”",
             tier2="Cubes: 5 red and 3 blue, then turn the tower around.", watch="Saying No because the order changed. Response: “Count both. Same total?”",
             tools=[{"k": "counters", "n": 8, "rows": 8}]),
    ],
    "ido": [
        dict(intro="In this problem we write 4 facts from one bar.", point="One bar, 4 facts: 2 adds (the parts in any order) and 2 subtracts (the whole take away a part).",
             steps=["Add the parts: 2,747 + 815 = 3,562.", "Swap the parts: 815 + 2,747 = 3,562.", "Whole − part: 3,562 − 2,747 = 815.", "Whole − the other part: 3,562 − 815 = 2,747."],
             say="“What are the parts? What is the whole?”", student="“If 3,562 is the whole and 2,747 is a part, then 815 is the other part.”",
             ell="Point: whole, part, part. Students say it with you.", tier2="Color the whole green and the parts purple and orange; match the colors in each fact.",
             watch="Writing 2,747 − 815. Response: “Is 2,747 the whole? Start from the whole.”", tools=[BM(3562, [2747, 815])]),
        dict(intro="In this problem we check an addition with the inverse.", point="5,803 is the whole. Whole − a part = the other part: 5,803 − 4,484 = 1,319, so the answer is right.",
             steps=["Find the whole: 5,803.", "Subtract a part: 5,803 − 4,484.", "We get 1,319, the other part.", "Same as the question: correct."],
             say="“To check I added, I subtract a part from the whole.”", student="“5,803 − 4,484 = 1,319, so the answer is correct.”",
             ell="Frame: “The inverse of + is −.”", tier2="Bar model on the desk; cover one part with your hand.",
             watch="Doing 4,484 − 1,319 (part − part). Response: “Which is the whole? Start there.”", tools=[BM(5803, [1319, 4484]), COLT("5,803", "4,484")]),
        dict(intro="In this problem we estimate to check Ali's answer.", point="Round first: 2,400 − 1,200 = 1,200. 1,049 is not close, so check: 1,049 + 1,209 = 2,258, not 2,358.",
             steps=["Round: 2,358 ≈ 2,400, 1,209 ≈ 1,200.", "Estimate: 2,400 − 1,200 = 1,200.", "1,049 is far from 1,200: check it.", "1,049 + 1,209 = 2,258. Not 2,358: wrong. Correct: QR 1,149."],
             say="“Is QR 1,049 close to our estimate?”", student="“The estimate is about 1,200, so 1,049 is too small.”",
             ell="Teach “estimate” = about. Gesture a wobbly hand.", tier2="Number line 0 to 3,000 marked in 100s.",
             watch="Working out the exact answer first. Response: “Estimate first. Is the answer sensible?”",
             tools=[{"k": "numberline", "from": 1000, "to": 2500, "step": 100, "labels": [1000, 1500, 2000, 2500], "jumps": [[2400, 1200, "− 1,200"]]}]),
    ],
    "wedo": [
        dict(intro="In this problem we circle all the subtractions that check 271 + 516 = 787.", point="787 is the whole: whole − a part checks it. There are 2.",
             steps=["Find the whole: 787.", "Look for 787 − a part.", "Circle 787 − 271 and 787 − 516."], ell="Teach “circle all”: there can be more than 1.",
             tier2="Draw the bar: 787 on top, 271 and 516 below.", watch="Circling 516 − 271 (part − part). Response: “Is 516 the whole?”",
             tools=[BM(787, [271, 516])]),
        dict(intro="In this problem we circle all the additions that check 2,364 − 1,202 = 1,162.", point="1,202 and 1,162 are the parts. Add the parts in any order: there are 2.",
             steps=["Find the whole: 2,364.", "The parts: 1,202 and 1,162.", "Circle part + part, both orders."], ell="Frame: “To check I subtracted, I add the 2 parts.”",
             tier2="Bar model with the 3 numbers.", watch="Circling 2,364 + 1,202 (whole + part). Response: “That is bigger than the whole.”",
             tools=[BM(2364, [1202, 1162])]),
        dict(intro="In this problem we check Teddy's way of checking.", point="The same addition repeats the same mistake. Teddy did not line up 325; the inverse finds it.",
             steps=["Look at the grid: 325 is under Th H T, not H T O.", "Line up: 5 under the ones.", "5,671 + 325 = 5,996.", "Circle No: use the inverse to check."],
             say="“Will the same addition find the mistake?”", student="“No. Teddy should use the inverse.”",
             ell="Frame: “It is not a good check because ___.”", tier2="Inverse: 8,921 − 325. Is it 5,671?",
             watch="Saying Yes because the columns add up. Response: “Is 325 more than 1,000? Where do its digits go?”", tools=[COLT("5,671", "325", "+")],
             reveals="Knows why the inverse is a better check."),
        dict(intro="In this problem we write the fact family for 4,563.", point="Whole 4,563, parts 2,160 and 2,403: 2 adds and 2 subtracts.",
             steps=["Part + part = whole (2 ways).", "Whole − part = the other part (2 ways)."], ell="Partners: A says a fact, B points to the bar.",
             tier2="Color code the bar and the boxes.", watch="Writing 2,403 − 2,160. Response: “Start every subtraction with the whole.”",
             tools=[BM(4563, [2160, 2403])]),
    ],
    "youdo": [
        dict(intro="In this problem we check 371 + 465 = 836.", point="★ Whole − part: 836 − 465 = 371. Same as the part: correct.",
             steps="1. Find the whole: 836. 2. Subtract a part: 836 − 465. 3. Do you get 371?", tell="“Start from the whole.”",
             ell="Frame: “836 − 465 = 371, so it is correct.”", tier2="Counters on a H T O chart.", watch="Doing 465 − 371. Response: “Which is the whole?”",
             tools=[BM(836, [371, 465]), COLT("836", "465")]),
        dict(intro="In this problem we check 567 − 152 = 415.", point="★ To check a subtraction, add the 2 parts: 415 + 152 = 567.",
             steps="1. The parts are 415 and 152. 2. Add them. 3. Do you get 567?", tell="“Add the 2 parts. You should get the whole.”",
             ell="Frame: “To check I subtracted, I add the 2 parts.”", tier2="Bar model card.", watch="Subtracting again. Response: “What is the inverse of −?”",
             tools=[BM(567, [152, 415]), COLT("415", "152", "+")]),
        dict(intro="In this problem we choose the subtraction that checks the addition.", point="★ 5,006 is the whole: 5,006 − 3,432 checks it.",
             steps="1. Find the whole: 5,006. 2. Look for whole − part. 3. Circle a.", tell="“Look out: c adds. The inverse of + is −.”",
             ell="Read the 3 choices aloud.", tier2="Draw the bar first.", watch="Circling b (part − part). Response: “Is 3,432 the whole?”",
             tools=[BM(5006, [1574, 3432])]),
        dict(intro="In this problem we check Sara's answer.", point="★★ Add the parts: 1,105 + 1,306 = 2,411. That is the whole, so Sara is right.",
             steps="1. Add 1,105 + 1,306. 2. Compare with 2,411. 3. Same: Yes.", tell="“Add the answer and the number taken away.”",
             ell="Frame: “Sara is right because ___.”", tier2="Column grid for the addition.", watch="Subtracting again. Response: “Use the inverse: add.”",
             tools=[COLT("1,105", "1,306", "+")]),
        dict(intro="In this problem we check if each equation is true.", point="★★ Check with the inverse or work it out: 1,860 + 623 = 2,483, not 2,493.",
             steps="1. Work out each one, or use the inverse. 2. Same answer: True. 3. Different: False.", tell="“Check every digit of the answer.”",
             ell="Teach True = right, False = not right.", tier2="One line at a time on a grid.", watch="Calling 2,493 true. Response: “Add the tens again: 6 + 2.”",
             tools=[COLT("1,860", "623", "+")]),
        dict(intro="In this problem we subtract, then check with the inverse.", point="★★ 5,203 − 1,189 = 4,014. Check: 4,014 + 1,189 = 5,203.",
             steps="1. Subtract on the grid (exchange across the 0). 2. Add your answer and 1,189. 3. Do you get 5,203?", tell="“First calculate. Then check with the inverse.”",
             ell="Frame: “I check with ___ + ___.”", tier2="Counters for the exchange.", watch="Writing 4,186 (smaller from bigger). Response: “The check will show it: add back.”",
             tools=[COLT("5,203", "1,189"), COLT("4,014", "1,189", "+")]),
        dict(intro="In this problem we estimate to show Tiny is wrong.", point="★★★ 943 − 627 ≈ 900 − 600 = 300. 1,570 is far too big; the missing number is 316.",
             steps="1. The missing number = 943 − 627. 2. Round: 900 − 600 = 300. 3. 1,570 is not near 300. 4. Explain.", tell="“A missing part is smaller than the whole.”",
             ell="Frame: “Tiny is wrong because ___.”", tier2="Bar model: whole 943, parts 627 and ?.", watch="Adding 627 + 943. Response: “Is 943 the whole or a part?”",
             tools=[BM(943, [627, "?"])], reveals="Uses an estimate to judge an answer. Skip if overloaded."),
        dict(intro="In this problem we subtract 6,004 − 729, then check.", point="★★★ Across 2 zeros: 5,275. Check: 5,275 + 729 = 6,004.",
             steps="1. Line up 729 under the ones. 2. Exchange across the zeros. 3. Add your answer and 729 to check.", tell="“Line up the ones first.”",
             ell="Frame: “There are no tens, so I go to the hundreds.”", tier2="Make 6,004 with counters.", watch="Writing 6,725 (smaller from bigger). Response: “Check: add back.”",
             tools=[COLT("6,004", "729"), COLT("5,275", "729", "+")], reveals="Uses the inverse to check its own work."),
    ],
    "exit": [
        dict(intro="In this problem we write a subtraction that checks the addition.", point="Whole − part: 4,563 − 2,403 = 2,160.",
             ell="Read it aloud once.", tier2="Allow a bar model card.", watch="Writing 2,403 − 2,160 (part − part). Note it.",
             reveals="Uses the inverse from the whole.", tools=[BM(4563, [2160, 2403])]),
        dict(intro="In this problem we check Mo's answer with the inverse.", point="2,317 + 1,195 = 3,512, not 3,412: Mo is wrong (2,217).",
             ell="Point to “inverse”.", tier2="Allow a Th H T O grid.", watch="Subtracting again. Note who does it.",
             reveals="Uses the inverse to find a wrong answer.", tools=[COLT("2,317", "1,195", "+")]),
    ],
})
L["ido"][2]["calc"] = False
L["ido"][2]["multistep"] = False   # modeled by the teacher: estimate, then the inverse (2 frames)
