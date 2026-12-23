"""G3 · Checking strategies.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 10 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a bar model (the whole on top, the two
parts below) for fact families and inverse checks, and the column method on a Th H T O grid (Talal's working).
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
        Wm(f'Round 462 to the nearest 100.{fr("{B}")}', "500", "Round 462 to the nearest 100.", "Rounding", "last month"),
        Wm(calc("534 − 245 ="), "289", "534 − 245 = ___", "Subtract", "last week", calc=True),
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
        dict(prompt="Talal adds 5,671 + 325 and gets 8,921. Talal checks with the same addition. Is that a good check?",
             svg=colm("5671", "325 ", "+", ans="8921"), work=circ(["Yes", "No"]) + fr("5,671 + 325 = {B}"),
             a="No. Talal did not line up the digits, and the same addition repeats the mistake. Use the inverse. 5,671 + 325 = 5,996."),
        dict(prompt="Write the fact family for the bar.", svg=bar(4563, 2160, 2403), work=FAM,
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
        dict(stars=2, prompt="Circle True or False for each one.",
             work=tf_rows("623 + 1,240 = 1,863", "2,483 − 617 = 1,866", "1,860 + 623 = 2,493"), a="True. True. False (2,483)."),
        dict(stars=2, prompt="Find 5,203 − 1,189. Then check with the inverse.",
             work=fr("5,203 − 1,189 = {B}") + fr("{B} + 1,189") + fr("= {B}"), a="4,014. 4,014 + 1,189 = 5,203.", multistep=True),
        dict(stars=3, prompt="Tamim says: 627 + ? = 943. The missing number is 1,570. Estimate to show Tamim is wrong. Explain why.",
             work=fr("900 − 600 = {B}") + lines(1), a="About 300, so 1,570 is far too big. The missing number is 316 (943 − 627).", multistep=True),
        dict(stars=3, prompt="Find 6,004 − 729. Then check with the inverse.",
             work=fr("6,004 − 729 = {B}") + fr("{B} + 729 = {B}"), a="5,275. 5,275 + 729 = 6,004.", multistep=True),
    ],
    exit=[
        dict(prompt="3,215 + 1,432 = 4,647. Write a subtraction that checks it.", work=fr("{B} − {B} = {B}"),
             a="4,647 − 1,432 = 3,215 (or 4,647 − 3,215 = 1,432)"),
        dict(prompt="Mo says 3,412 − 1,195 = 2,317. Check: add 2,317 + 1,195. Is Mo right? Circle.",
             work=circ(["Yes", "No"]), a="3,512, not 3,412. No. The answer is 2,217."),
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
<div class="dnm"><b>Gate:</b> if part and whole are shaky, run the instructional assistant pre-teach: build 150 + 50 = 200, then write all 4 facts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the opposite operation: − undoes +</li><li><b>estimate</b> = a close answer from round numbers</li><li><b>fact family</b> = 2 add facts and 2 subtract facts from one bar</li></ul>
<h4>Teacher words</h4><ul><li>“What are the parts? What is the whole?”</li><li>“Given one fact, what other facts can you write?”</li><li>“To check, don't do it again: use the inverse and an estimate.”</li></ul>
<h4>Routine</h4><p>Estimate, calculate, then check with the inverse (whole − part, or part + part).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Bar 3,562 = 2,747 + 815: write the fact family.</li><li>Check 1,319 + 4,484 = 5,803 with 5,803 − 4,484.</li><li>Ali: estimate 2,400 − 1,200 = 1,200, so 1,049 is too small; check 1,049 + 1,209 = 2,258.</li></ol>
<h4>Watch for</h4><ul><li><b>Part − part:</b> “The whole is 5,803. Subtract a part from the whole.”</li><li><b>Says a − b = b − a:</b> “Addition swaps; subtraction does not. Try 5 − 3 and 3 − 5.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the whole and the parts on the bar. Partner B says the fact. Swap.</p>
<h4>Watch for</h4><ul><li><b>Talal's check:</b> “The same addition gives the same mistake. Use the inverse.”</li><li><b>Circling 271 − 787:</b> “Can we take the whole from a part?”</li></ul>
<h4>If stuck</h4><p>Small numbers first: 6 + 4 = 10, check 10 − 4 = 6. Then the 4-digit numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Draw a bar for every check.</p>
<h4>Skip if overloaded</h4><p>Protect: one inverse check (whole − part) with a bar. Leave the estimate reasoning (Tamim) until inverse checking is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4,647 − 1,432 = 3,215. Shows: uses the inverse from the whole.</li><li>Mo: 2,317 + 1,195 = 3,512, not 3,412. Shows: uses the inverse to find a wrong answer.</li></ul>
<h4>Show call</h4><p>Tamim: 627 + ? = 943, “I think it is 1,570.” “Show by estimating that Tamim is wrong.” (About 900 − 600 = 300; the answer is 316.)</p>""",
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

_NOTES = {
    "prereq": [
        dict(intro="In this problem we find the whole.", point="The 2 parts join to make the whole: 150 + 50 = 200.",
             steps=["Read the parts: 150 and 50.", "Add them.", "Write 200."], ell="Frame: “150 and 50 make 200.”",
             tier2="Base 10: 1 hundred and 5 tens, then 5 tens.", watch="Writing 100 (150 − 50). Response: “The whole is all of it. Join the parts.”",
             stuck="Gate: if part and whole are shaky, run the instructional assistant pre-teach first.", tools=[BM(200, [150, 50])]),
        dict(intro="In this problem we find the inverse of add.", point="Subtract undoes add: 5 + 3 = 8, and 8 − 3 = 5.",
             steps=["Think: 5 + 3 = 8.", "What takes us back to 5?", "Circle subtract."], ell="Gesture: step forward (add), step back (subtract).",
             tier2="Number line: jump on 3, jump back 3.", watch="Circling add. Response: “Does add take us back?”",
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
        dict(intro="In this problem we check Talal's way of checking.", point="The same addition repeats the same mistake. Talal did not line up 325; the inverse finds it.",
             steps=["Look at the grid: 325 is under Th H T, not H T O.", "Line up: 5 under the ones.", "5,671 + 325 = 5,996.", "Circle No: use the inverse to check."],
             say="“Will the same addition find the mistake?”", student="“No. Talal should use the inverse.”",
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
        dict(intro="In this problem we estimate to show Tamim is wrong.", point="★★★ 943 − 627 ≈ 900 − 600 = 300. 1,570 is far too big; the missing number is 316.",
             steps="1. The missing number = 943 − 627. 2. Round: 900 − 600 = 300. 3. 1,570 is not near 300. 4. Explain.", tell="“A missing part is smaller than the whole.”",
             ell="Frame: “Tamim is wrong because ___.”", tier2="Bar model: whole 943, parts 627 and ?.", watch="Adding 627 + 943. Response: “Is 943 the whole or a part?”",
             tools=[BM(943, [627, "?"])], reveals="Uses an estimate to judge an answer. Skip if overloaded."),
        dict(intro="In this problem we subtract 6,004 − 729, then check.", point="★★★ Across 2 zeros: 5,275. Check: 5,275 + 729 = 6,004.",
             steps="1. Line up 729 under the ones. 2. Exchange across the zeros. 3. Add your answer and 729 to check.", tell="“Line up the ones first.”",
             ell="Frame: “There are no tens, so I go to the hundreds.”", tier2="Make 6,004 with counters.", watch="Writing 6,725 (smaller from bigger). Response: “Check: add back.”",
             tools=[COLT("6,004", "729"), COLT("5,275", "729", "+")], reveals="Uses the inverse to check its own work."),
    ],
    "exit": [
        dict(intro="In this problem we write a subtraction that checks the addition.", point="Whole − part: 4,647 − 1,432 = 3,215.",
             ell="Read it aloud once.", tier2="Allow a bar model card.", watch="Writing 3,215 − 1,432 (part − part). Note it.",
             reveals="Uses the inverse from the whole.", tools=[BM(4647, [3215, 1432])]),
        dict(intro="In this problem we check Mo's answer with the inverse.", point="2,317 + 1,195 = 3,512, not 3,412: Mo is wrong (2,217).",
             ell="Point to “inverse”.", tier2="Allow a Th H T O grid.", watch="Subtracting again. Note who does it.",
             reveals="Uses the inverse to find a wrong answer.", tools=[COLT("2,317", "1,195", "+")]),
    ],
}
L["ido"][2]["calc"] = False
L["ido"][2]["multistep"] = False   # modeled by the teacher: estimate, then the inverse (2 frames)

# Visual / concrete support card for every problem (27 Nov), in the order of _NOTES.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
NLJ = lambda lo, hi, step, jumps: {"k": "numberline", "from": lo, "to": hi, "step": step, "jumps": jumps}
_SUP = {
    "prereq": [
        S(["Make 150 with 1 hundred flat and 5 ten rods.", "Make 50 with 5 ten rods.", "Push them together and count: 200."], ["Draw the bar: 150 and 50 below.", "Write the total on top."],
          "“The parts join to make the whole.”", "Do 15 + 5 = 20 first.", [BM(200, [150, 50])]),
        S(["Put 5 counters in a line. Add 3: 8.", "Take the 3 away again: 5."], ["Draw a number line.", "Jump on 3 from 5, then jump back 3."],
          "“Subtract undoes add. It takes us back.”", "Walk 3 steps forward, then 3 steps back.", [NLJ(0, 10, 1, [[5, 8, "+ 3"], [8, 5, "− 3"]])]),
        S(["Make a tower of 5 red and 3 blue cubes.", "Turn it around: 3 blue and 5 red.", "Count both: 8."], ["Draw 5 dots and 3 dots.", "Draw 3 dots and 5 dots.", "Count each: 8."],
          "“We can add in any order. The total stays the same.”", "Try 2 + 1 and 1 + 2 first.", [{"k": "counters", "n": 8, "rows": 8}]),
    ],
    "ido": [
        S(["Use 1 long strip for 3,562 and 2 short strips for 2,747 and 815.", "Put the short strips under the long one.", "Say: part + part = whole, whole − part = part."],
          ["Color the whole green, the parts purple and orange.", "Match the colors in each fact."], "“One bar, 4 facts.”", "Do it first with 8 = 5 + 3.", [BM(3562, [2747, 815])]),
        S(["Make the bar with strips: 5,803 on top, 1,319 and 4,484 below.", "Cover the 4,484 strip.", "What is left is 5,803 − 4,484: 1,319."], ["Draw the bar.", "Cross out 4,484.", "Write 5,803 − 4,484 on the column grid."],
          "“To check I added, I subtract a part from the whole.”", "Check 6 + 4 = 10 with 10 − 4 first.", [BM(5803, [1319, 4484]), COLT("5,803", "4,484")]),
        S(["Use QR 1,000 and QR 100 play notes: make QR 2,400.", "Take away QR 1,200. About QR 1,200 is left.", "Is QR 1,049 close? Check: 1,049 + 1,209."],
          ["Draw a number line from 1,000 to 2,500.", "Jump back 1,200 from 2,400.", "Mark 1,049 and 1,200."], "“Estimate first. Is the answer sensible?”", "Round each number to the nearest 100 on a number line.",
          [NLJ(1000, 2500, 100, [[2400, 1200, "− 1,200"]]), {"k": "money", "notes": [1000, 1000, 100, 100, 100, 100]}]),
    ],
    "wedo": [
        S(["Write 787, 271 and 516 on cards.", "Put 787 on top and the parts below.", "Each check starts with the 787 card."], ["Draw the bar.", "Point to the whole first in each choice."],
          "“Start every subtraction from the whole.”", "Cross out choices that do not start with 787.", [BM(787, [271, 516])]),
        S(["Make the bar with strips: 2,364 on top, 1,202 and 1,162 below.", "Push the 2 short strips together: they make the long one."], ["Draw the bar.", "Circle the 2 parts in each choice."],
          "“To check I subtracted, I add the 2 parts.”", "Cross out choices with 2,364 in them: that is the whole.", [BM(2364, [1202, 1162])]),
        S(["Write 5,671 and 325 on a Th H T O mat with digit cards.", "Put 5 in the ones, 2 in the tens, 3 in the hundreds.", "Add again: 5,996."],
          ["Draw the grid.", "Write 325 with 5 under the ones.", "Add each column."], "“The same addition repeats the same mistake. The inverse finds it.”", "Check: 8,921 − 325. Is it 5,671?",
          [COLT("5,671", "325", "+"), {"k": "pvchart", "digits": 325}]),
        S(["Use strips: 4,563 on top, 2,160 and 2,403 below.", "Say the 4 facts, pointing to the strips."], ["Color the bar.", "Match the colors in each fact."],
          "“Whole, part, part: 2 adds and 2 subtracts.”", "Write the 2 adds first.", [BM(4563, [2160, 2403])]),
    ],
    "youdo": [
        S(["Make 836 with place value counters.", "Take away 465.", "Count what is left: 371."], ["Draw the bar.", "Cross out 465.", "Write 836 − 465."],
          "“Start from the whole: 836.”", "Use the column grid.", [BM(836, [371, 465]), COLT("836", "465")]),
        S(["Make 415 and 152 with place value counters.", "Push them together and count: 567."], ["Draw the bar.", "Add the 2 parts on the column grid."],
          "“Add the 2 parts. You get the whole.”", "Do 5 + 2 = 7 for the ones first.", [BM(567, [152, 415]), COLT("415", "152", "+")]),
        S(["Write 5,006, 1,574 and 3,432 on cards.", "Put the whole on top.", "Find the choice that starts with the whole and has a minus."], ["Draw the bar.", "Circle the whole in each choice."],
          "“Whole − part checks an addition.”", "Cross out c: it adds.", [BM(5006, [1574, 3432])]),
        S(["Make 1,105 and 1,306 with place value counters.", "Push them together.", "Count: 2,411. Same as Sara's whole: Yes."], ["Draw the bar: 2,411 on top, 1,306 and 1,105 below.", "Add the parts on the grid."],
          "“Add the answer and the number taken away.”", "Add the thousands first: 1,000 + 1,000.", [BM(2411, [1306, 1105]), COLT("1,105", "1,306", "+")]),
        S(["Work one row at a time with place value counters.", "Build 1,860 + 623. Count: 2,483, not 2,493."], ["Use the column grid for each row.", "Compare each digit."],
          "“Check every digit of the answer.”", "Do the first row together.", [COLT("623", "1,240", "+"), COLT("2,483", "617"), COLT("1,860", "623", "+")]),
        S(["Make 5,203 with place value counters.", "Exchange across the 0 tens.", "Take away 1,189: 4,014.", "Add 1,189 back: 5,203."], ["Use the column grid.", "Then add your answer and 1,189."],
          "“First calculate. Then check with the inverse.”", "Use a number line: 5,203 − 1,200 + 11.", [COLT("5,203", "1,189"), COLT("4,014", "1,189", "+")]),
        S(["Round on a number line: 943 is about 900, 627 is about 600.", "900 − 600 = 300.", "Is 1,570 near 300? No."], ["Draw the bar: 943 on top, 627 and ? below.", "The ? part is smaller than 943."],
          "“A missing part is smaller than the whole.”", "Ask: “Can a part be bigger than the whole?”", [BM(943, [627, "?"]), NLJ(0, 1000, 100, [[900, 600, "− 300"]])]),
        S(["Make 6,004 with place value counters.", "Exchange 1 thousand for 10 hundreds, then 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 729: 5,275."],
          ["Use the column grid.", "Line up 729 under H T O.", "Add 5,275 + 729 to check."], "“There are no tens or hundreds, so we exchange from the thousands.”", "Count on: 729 to 1,000 is 271, then 5,004 more.",
          [COLT("6,004", "729"), COLT("5,275", "729", "+")]),
    ],
    "exit": [
        S(["Use strips: 4,647 on top, 3,215 and 1,432 below.", "Cover one part."], ["Draw the bar.", "Write whole − part."],
          "“Start from the whole.”", "Exit ticket: support only after the student tries alone.", [BM(4647, [3215, 1432])]),
        S(["Make 2,317 and 1,195 with place value counters.", "Push them together and count: 3,512."], ["Draw the bar.", "Add the parts on the column grid."],
          "“The 2 parts should make 3,412. Do they?”", "Exit ticket: support only after the student tries alone.", [COLT("2,317", "1,195", "+")]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)
L["ido"][2]["calc"] = False
L["ido"][2]["multistep"] = False

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply by 4.", steps=["Read 6 × 4.", "Double 6: 12. Double 12: 24.", "Write 24."],
        point="× 4 is double, then double again.", ell="Frame: “6 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
        watch="Writing 10 (6 + 4). Response: “6 groups of 4, not 6 add 4.”", tools=[{"k": "multchart", "col": 4}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}],
        support=S(["Make 6 rows of 4 counters.", "Count in 4s: 24."], ["Draw 6 rows of 4 dots.", "Count in 4s."],
                  "“6 × 4 is 6 groups of 4.”", "Double 6 is 12, double 12 is 24.", [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}])),
    _gd(intro="In this box we round to the nearest 100.", steps=["462 is between 400 and 500.", "Look at the tens digit: 6.", "6 tens is 5 or more: round up.", "Write 500."],
        point="462 is closer to 500 than to 400.", ell="Frame: “462 rounds to ___.”", tier2="Give a number line 400 to 500.",
        watch="Writing 400. Response: “Which hundred is 462 closer to?”", tools=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [462]}],
        support=S(["Put a counter on 462 on a 400 to 500 number line.", "Count the steps to 400 and to 500."], ["Draw a number line from 400 to 500.", "Mark 450 in the middle.", "Mark 462: it is past 450."],
                  "“Past the middle, round up.”", "Use 46 to the nearest 10 first.", [{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 462]}])),
    _gd(intro="In this box we subtract.", steps=["Write 534 − 245 in columns.", "Ones: 4 − 5? Exchange 1 ten: 14 − 5 = 9.", "Tens: 2 − 4? Exchange 1 hundred: 12 − 4 = 8.", "Hundreds: 4 − 2 = 2. Write 289."],
        point="We exchange when the top digit is too small.", ell="Frame: “534 − 245 = ___.”", tier2="Give base 10 blocks to make 534.",
        watch="Writing 311 (smaller from bigger). Response: “Top number first: 4 − 5. Exchange.”", tools=[COLT("534", "245")],
        support=S(["Make 534 with base 10 blocks.", "Exchange 1 ten for 10 ones, 1 hundred for 10 tens.", "Take away 245. Count: 289."], ["Draw a number line.", "Jump back 200 from 534 to 334.", "Jump back 45 from 334 to 289."],
                  "“Not enough ones, so we exchange a ten.”", "Check: 289 + 245 = 534.", [COLT("534", "245"), NLJ(280, 540, 20, [[534, 334, "− 200"], [334, 289, "− 45"]])])),
    _gd(intro="In this box we find a fraction equal to 1 half.", steps=["1 half is 1 of 2 equal parts.", "Shade 2 of 4 parts: it is the same size.", "Circle a."],
        point="2 fourths covers the same part of the whole as 1 half.", ell="Frame: “2 fourths is equal to 1 half.”", tier2="Give fraction strips for halves and fourths.",
        watch="Circling 2 thirds. Response: “Is 2 of 3 parts half of the bar?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "fractionbar", "den": 2, "shaded": 1}],
        support=S(["Fold a paper strip in half. Shade 1 part.", "Fold it again: 4 parts. 2 parts are shaded."], ["Draw 2 bars the same size.", "Split one into 2 parts, one into 4.", "Shade 1 half and 2 fourths."],
                  "“Same size shaded, so they are equal.”", "Compare 1 third too: it is smaller.", [{"k": "fractionbar", "den": 4, "shaded": 2}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
L["exit"][1]["calc"] = False

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Most items check 4-digit sums and differences (3,215 + 1,432): 4-digit addition and subtraction is Grade 4 (4.NBT.B.4)."
