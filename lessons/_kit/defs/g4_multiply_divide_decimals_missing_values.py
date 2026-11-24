"""G4 · Multiply and divide decimals - missing values.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 12 teaching slides and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn: place value charts with the start number on top and the end number below, arrows from each digit
(left = multiply, right = divide), and function machines (number → operation → result) run backwards with the inverse.
Built by year batch yb22 in the new design (warm4, intros, tools, calc cells, test formats)."""
from lessons import BOX, choices, yes_no, lines, _gd
from defs._g4_problems import S as _S
from defs._w09_g3g4 import chain
from defs._w07_g5 import pv_shift
from defs._yb22 import add_intros, add_tools, tf_rows, mc, calc, PV, big_boxes, warm_guide
import svg


def S(*a):
    return _S(*a).replace('<span class="box sm"></span>', BOX).replace(' style="line-height:10mm"', '')


def fr(t):
    return f'<p class="frame">{t}</p>'


MOVE = fr(f"The digits moved {BOX} places to the {BOX}.")
C = ["Th", "H", "T", "O", "t", "h", "th"]

L = dict(
    id="G4_Multiply_and_divide_decimals_missing_values", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "grid"],
    grade="Grade 4",
    title="Multiply and divide decimals - missing values",
    ican="I can find a missing number or operation when I multiply or divide by 10, 100 or 1,000.",
    ccss="5.NBT.A.2",
    wrm="WRM Year 5 · Summer Block 3 · Step 12",
    student_intro="In this lesson we will find missing numbers when we multiply or divide by 10, 100 or 1,000.",
    warm4=[
        dict(q=calc("6 × 9 ="), a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=calc("4.3 × 10 ="), a="43", slide="4.3 × 10 = ___", strand="Decimals", when="last week", calc=True),
        dict(q=calc("2,456 + 1,375 ="), a="3,831", slide="2,456 + 1,375 = ___", strand="Add", when="last month", calc=True),
        dict(q=f'Circle the angle that is <b>less than</b> a right angle.{choices(["acute", "right", "obtuse"])}', a="acute",
             slide="Which angle is less than a right angle: acute, right or obtuse?", strand="Angles", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'× 100: the digits move<br>how many places? Circle.{choices(["1", "2", "3"])}', a="2", slide="× 100: the digits move how many places? 1, 2 or 3?"),
        dict(q=f'÷ 10: which way do the digits move? Circle.{choices(["left", "right"])}', a="right", slide="÷ 10: do the digits move left or right?"),
        dict(q=f'What undoes × 100? Circle.{choices(["× 100", "÷ 100", "÷ 10"])}', a="÷ 100", slide="What undoes × 100? × 100, ÷ 100 or ÷ 10?"),
    ],
    intro=dict(
        vocab=[("inverse", "the opposite operation: ÷ undoes ×"), ("place", "a column on the chart"),
               ("placeholder zero", "a 0 that holds an empty column")],
        svg=pv_shift("6.2", 2, op="× ?"),
        rule="Left = multiply. Right = divide. 1 place = 10, 2 places = 100, 3 places = 1,000. To find a missing start number, use the inverse.",
        stem="The digits moved ___ places to the ___, so the number was ___ by ___.",
    ),
    ido=[
        dict(wide=True, prompt="Sam divides a number. Look at the chart. How did the digits move?",
             svg=pv_shift("345", -2, op="÷ ?"), work=MOVE + fr(f"Sam divided by {BOX}."), a="2 places to the right. Sam divided by 100.",
             notes="DO: Trace each arrow. SAY: “3 hundreds became 3 ones. 2 places to the right. Right means divide. 2 places means 100.” Stem: “The digits moved 2 places to the right, so the number was divided by 100.”"),
        dict(wide=True, prompt="Find the missing number.", svg=pv_shift("6.2", 2, op="× ?"),
             work=fr(f"6.2 × {BOX} = 620"), a="100",
             notes="THINK ALOUD: “6 ones became 6 hundreds: 2 places left. Left is multiply. 2 places is 100.” CHECK: “6.2 × 100 = 620.” ✓"),
        dict(wide=True, prompt="Ron divides a number by 10. He gets 4.32. Find his start number.",
             svg=chain([None, "4.32"], ["÷ 10"], fs=34, bh=90, gap=110, minw=120),
             work=fr(f"Start number: {BOX}"), a="43.2 (4.32 × 10)",
             notes="SAY: “The start is missing. Ron divided, so we do the inverse: multiply by 10.” 4.32 × 10 = 43.2. CHECK: “43.2 ÷ 10 = 4.32.” ✓ “Do not divide again.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Has the number been multiplied or divided? Circle. Then complete.", svg=pv_shift("27.5", -1, op="? 10"),
             work=choices(["multiplied", "divided"]) + MOVE, a="divided. 1 place to the right.",
             notes="ASK: “Which way did the digits go?” Right. “Right means?” Divide. Partners say the stem."),
        dict(prompt="Find the missing numbers.", work=S("4.3 × □ = 4,300", "43 ÷ □ = 0.43"), a="1,000. 100.",
             notes="ASK: “4 ones to 4 thousands: how many places?” 3: × 1,000. “4 tens to 4 tenths?” 2 places right: ÷ 100."),
        dict(prompt="Find the start number.", work=S("□ ÷ 100 = 0.594"), a="59.4 (0.594 × 100)",
             notes="SAY: “The start is missing. Use the inverse: × 100.” 0.594 × 100 = 59.4. CHECK: 59.4 ÷ 100 = 0.594. ✓"),
        dict(prompt="Tiny says: “To find □ ÷ 100 = 0.594, I multiply 0.594 by 100.” Is Tiny right?",
             svg=svg.speech("Tiny", "I multiply by 100.", 230), work=yes_no() + fr(f"The start number is {BOX}."), a="Yes. Tiny used the inverse: 59.4.",
             notes="ASK: “What is the inverse of ÷ 100?” × 100. “Tiny is right. Check: 59.4 ÷ 100 = 0.594.”"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Look at the chart. Complete.", svg=pv_shift("8.1", 1, op="? 10"), work=MOVE + fr(f"8.1 × {BOX} = 81"),
             a="1 place to the left. × 10."),
        dict(stars=1, prompt="Find the missing number.", work=fr(f"5.6 × {BOX} = 560"), a="100"),
        dict(stars=1, prompt="Find the missing number.", work=fr(f"72 ÷ {BOX} = 7.2"), a="10"),
        dict(stars=2, prompt="Which number is missing? Circle it.", work=fr(f"{BOX} × 100 = 380") + mc(["38", "3.8", "0.38", "3,800"]),
             a="b) 3.8 (380 ÷ 100)"),
        dict(stars=2, prompt="Find the start numbers.", work=S("□ × 10 = 6.5", "□ ÷ 1,000 = 0.024"), a="0.65. 24."),
        dict(stars=2, prompt="Circle True or False for each one.", work=tf_rows("3.4 × 100 = 340", "9 ÷ 100 = 0.9", "0.5 × 1,000 = 500"),
             a="True. False (9 ÷ 100 = 0.09). True."),
        dict(stars=3, prompt="Mo divides a number by 10. He gets 0.8. Mo says his start number was 0.08. Is Mo right? Explain.",
             svg=svg.speech("Mo", "My start number was 0.08.", 260), work=yes_no() + fr(f"Start number: {BOX}") + lines(1),
             a="No. Mo divided again. The inverse of ÷ 10 is × 10: 0.8 × 10 = 8."),
        dict(stars=3, prompt="I think of a number. I multiply it by 1,000. Then I divide by 100. I get 37.2. Find my number.",
             svg=chain([None, None, "37.2"], ["× 1,000", "÷ 100"], fs=30, bh=80, gap=120, minw=100),
             work=fr(f"My number: {BOX}"), a="3.72 (37.2 × 100 = 3,720; 3,720 ÷ 1,000 = 3.72)", wide=True, multistep=False),
    ],
    exit=[
        dict(wide=True, prompt="Find the missing number.", work=fr(f"7.7 × {BOX} = 770"), a="100"),
        dict(wide=True, prompt="Find the start number.", work=fr(f"{BOX} ÷ 10 = 0.95"), a="9.5 (check: 9.5 ÷ 10 = 0.95)"),
    ],
)

# ---------- Guide D (Y5 Sum B3 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 12 · Multiply and divide decimals - missing values"
L["guide_url"] = "https://drive.google.com/file/d/1yQBY_lI-fjtRBXoSobMHmV_I9JYBbcE1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A missing value in × or ÷ by 10, 100 or 1,000 is found by reading the move (how many places, which way) and by using the inverse: “The digits moved ___ places to the ___, so the number was ___ by ___.”</p>
<div class="dnm"><b>Do not miss:</b> left = multiply, right = divide; 1, 2, 3 places = 10, 100, 1,000. To find a missing start number, do the inverse, never the same operation again.</div>
<h4>Key model</h4><p>Place value chart with arrows (start on top, end below) and a function machine run backwards.</p>
<h4>Avoid</h4><p>“Add a zero” and “move the decimal point”. Guessing the power without counting places.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), × 10 with decimals (last week), column addition (last month), angles (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× 100: 2 places.</li><li>÷ 10: right.</li><li>÷ 100 undoes × 100.</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ by 10, 100, 1,000 are not both secure, stop and reteach them on the place value chart with counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the opposite operation (÷ undoes ×)</li><li><b>place</b> = a column on the chart</li><li><b>placeholder zero</b> = a 0 that holds an empty column</li></ul>
<h4>Routine</h4><p>Find the same digit in both numbers → count the places → which way? → name the operation → check by undoing it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Missing operator: 6.2 × ? = 620.</li><li>Missing start: Ron ÷ 10 gets 4.32, so × 10: 43.2.</li></ol>
<h4>Watch for</h4><ul><li><b>Right = multiply:</b> “Left is bigger: multiply. Right is smaller: divide.”</li><li><b>Divides again to find the start:</b> “Go back with the inverse.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the places and says which way. B names the operation with the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounting places:</b> “Count the jumps: 1 is 10, 2 is 100, 3 is 1,000.”</li></ul>
<h4>If stuck</h4><p>Whole numbers first (4 × ? = 400), then decimals.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: one missing value with the inverse. Leave the 2-step machine (★★★) until single steps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7.7 × 100 = 770: names the operator from the places moved.</li><li>9.5 ÷ 10 = 0.95: finds a missing start with the inverse.</li></ul>
<h4>Show call</h4><p>Display 6.2 × ___ = 620. “How many places, which way?” (2 places left: × 100.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The digits moved ___ places to the ___, so the number was ___ by ___.” “To find the start, I use the inverse.”</p><h4>Support</h4><p>Place value chart (thousands to thousandths), counters, a function machine card.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; grid paper for box 3; a square corner (paper) for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: inverse, place and placeholder zero.",
                       point="The move shows the operation: left is ×, right is ÷; the number of places shows 10, 100 or 1,000. The inverse takes us back.",
                       ell="Pre-teach inverse with a gesture: walk forward, then walk back. Frame: “The inverse of × 10 is ÷ 10.”",
                       student="“The digits moved ___ places to the ___, so the number was ___ by ___.” Choral, partner, alone.",
                       tier2="Counters on a place value chart: slide them, then slide them back to show the inverse.")
G = [
    _gd(point="× 100 moves the digits 2 places.", say="“How many zeros in 100? That is how many places.”", ell="Frame: “× 100: 2 places.”",
        tier2="Place value chart with counters: slide 2 columns.", watch="Circling 3. Response: “100 has 2 zeros: 2 places.”"),
    _gd(point="Dividing makes a number smaller, so the digits move right.", say="“Is the answer bigger or smaller? Smaller is right.”",
        ell="Gesture: point right for divide.", tier2="Forced choice with a chart: slide counters right.",
        watch="Circling left. Response: “÷ makes it smaller. Smaller places are to the right.”"),
    _gd(point="The inverse of × 100 is ÷ 100: it takes us back.", say="“× 100 goes forward. What brings us back?”",
        ell="Teach “undo” with a gesture: do, then undo.", tier2="Show 3 × 100 = 300, then 300 ÷ 100 = 3.",
        watch="Circling ÷ 10. Response: “Undo the same amount: 100.”",
        stuck="Gate: if × and ÷ by 10, 100, 1,000 are not secure, reteach on the chart first."),
]
for p, g in zip(L["prereq"], G): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Read the move: 2 places right, so ÷ 100.", say="“3 hundreds became 3 ones. Right means divide.”", student="“The digits moved 2 places to the right, so the number was divided by 100.”",
        steps="1. Find the 3 in both rows. 2. Count the places: 2. 3. Which way? Right. 4. Right is ÷: ÷ 100.",
        ell="Point to the start column, then the end column; count “1, 2” together.", tier2="Counters: slide each one 2 columns right.",
        watch="Saying × 100. Response: “Is 3.45 bigger or smaller than 345? Smaller, so divide.”"),
    _gd(point="Missing operator: 6 ones to 6 hundreds is 2 places left: × 100.", say="“Same digits, bigger places. How many places?”", student="“6.2 × 100 = 620.”",
        steps="1. Find the 6 in 6.2 and in 620. 2. Ones to hundreds: 2 places left. 3. × 100. 4. Check: 6.2 × 100 = 620.",
        ell="Frame: “The 6 moved from the ___ to the ___.”", tier2="Write 6.2 and 620 on one chart, one under the other.",
        watch="Writing 10. Response: “Count the columns: ones, tens, hundreds. 2 jumps.”"),
    _gd(point="Missing start: use the inverse. ÷ 10 is undone by × 10: 43.2.", say="“Ron divided. To go back, we multiply.”", student="“To find the start, I use the inverse.”",
        steps="1. The start is missing. 2. Ron did ÷ 10. 3. Inverse: × 10. 4. 4.32 × 10 = 43.2. 5. Check: 43.2 ÷ 10 = 4.32.",
        ell="Gesture: arrow forward, then arrow back. Frame: “The inverse of ÷ 10 is ___.”", tier2="Run a function machine card backwards.",
        watch="Dividing again (0.432). Response: “Check: 0.432 ÷ 10 is not 4.32. Use the inverse.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="1 place right: divided by 10.", say="“Which way did the digits go?”", ell="Frame: “The digits moved ___ place to the ___.”",
        tier2="Forced choice: left or right? then × or ÷?", watch="Circling multiplied. Response: “Right is smaller: divide.”"),
    _gd(point="Count places to name the power: 3 places left is × 1,000; 2 places right is ÷ 100.", say="“4 ones to 4 thousands: how many places?”",
        ell="Choral: “1 place 10, 2 places 100, 3 places 1,000.”", tier2="Put both numbers on one chart for each line.",
        watch="Writing 100 for 4.3 × □ = 4,300. Response: “Count again: ones, tens, hundreds, thousands. 3 places.”"),
    _gd(point="Missing start with ÷: multiply by 100 to go back: 59.4.", say="“The start is missing. What is the inverse of ÷ 100?”",
        ell="Frame: “The inverse of ÷ 100 is × 100.”", tier2="Function machine card: run it backwards.",
        watch="Writing 0.00594. Response: “You divided again. Check: does 0.00594 ÷ 100 give 0.594?”"),
    _gd(point="Agree with Tiny: the inverse of ÷ 100 is × 100.", say="“Is Tiny using the inverse?”", ell="Frame: “Tiny is right because ___.”",
        tier2="Check with the chart: 59.4 ÷ 100 = 0.594.", watch="Saying Tiny is wrong because the sign is ÷. Response: “The start is missing. We go back.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Read the move: 1 place left is × 10.", steps="1. Find the 8 in both rows. 2. Count: 1 place. 3. Left is ×. 4. Write 1, left, 10.",
        tell="“Left means multiply. Count the jumps.”", ell="Frame: “The digits moved 1 place to the left.”", tier2="Counters: slide each one 1 column left.",
        watch="Writing right. Response: “Is 81 bigger than 8.1? Bigger is left.”"),
    _gd(point="★ 5 ones to 5 hundreds: 2 places left, × 100.", steps="1. Find the 5 in both numbers. 2. Ones to hundreds: 2 places. 3. Left: × 100.",
        tell="“Count the places from the same digit.”", ell="Frame: “5.6 × 100 = 560.”", tier2="Both numbers on one chart.",
        watch="Writing 10. Response: “Count again: ones, tens, hundreds.”"),
    _gd(point="★ 7 tens to 7 ones: 1 place right, ÷ 10.", steps="1. Find the 7 in both numbers. 2. Tens to ones: 1 place. 3. Right: ÷ 10.",
        tell="“The answer is smaller: divide.”", ell="Frame: “72 ÷ 10 = 7.2.”", tier2="Counters on a chart.",
        watch="Writing 100. Response: “Only 1 jump: tens to ones.”"),
    _gd(point="★★ Missing start with ×: the inverse is ÷ 100: 3.8.", steps="1. The start is missing. 2. Inverse of × 100 is ÷ 100. 3. 380 ÷ 100 = 3.8. 4. Circle b.",
        tell="“Look out: 38,000 and 3,800 multiply again. Use the inverse.”", ell="Read the 4 choices aloud.", tier2="Check each choice × 100 on the chart.",
        watch="Circling 38 (÷ 10). Response: “Check: 38 × 100 = 3,800, not 380.”"),
    _gd(point="★★ Missing starts: × 10 is undone by ÷ 10; ÷ 1,000 is undone by × 1,000.", steps="1. Name the operation. 2. Do the inverse to the answer. 3. Check by doing the first operation.",
        tell="“Check each one: put your number back in.”", ell="Frame: “The inverse of ___ is ___.”", tier2="Function machine card for each line.",
        watch="Writing 65 for □ × 10 = 6.5. Response: “Check: 65 × 10 = 650. Divide 6.5 by 10 instead.”"),
    _gd(point="★★ True or false: count the places for each.", steps="1. Read one equation. 2. Count the places. 3. Move the digits. 4. Same: True. Not the same: False.",
        tell="“9 ones ÷ 100 moves 2 places right. Where does the 9 land?”", ell="Teach True = right, False = not right.", tier2="One chart; check one line at a time.",
        watch="Calling 9 ÷ 100 = 0.9 true. Response: “0.9 is ÷ 10. 2 places right is 0.09.”"),
    _gd(point="★★★ Mo divided again; the inverse of ÷ 10 is × 10: 8.", steps="1. Mo's end number is 0.8. 2. Inverse of ÷ 10: × 10. 3. 0.8 × 10 = 8. 4. Check: 8 ÷ 10 = 0.8.",
        tell="“Check Mo's number: 0.08 ÷ 10 is it 0.8?”", ell="Frame: “Mo is not right because ___.”", tier2="Function machine card run backwards.",
        watch="Agreeing with Mo. Response: “Put 0.08 in the machine. Do you get 0.8?”", reveals="Uses the inverse, not the same operation."),
    _gd(point="★★★ 2-step machine: undo the last step first. 37.2 × 100 = 3,720, then ÷ 1,000 = 3.72.",
        steps="1. Start at the end: 37.2. 2. Undo ÷ 100: × 100 = 3,720. 3. Undo × 1,000: ÷ 1,000 = 3.72. 4. Check forwards.",
        tell="“Work backwards. Undo the last step first.”", ell="Frame: “First I undo ___. Then I undo ___.”", tier2="Draw the machine on the grid; write each step.",
        watch="Undoing in the wrong order or with the same operations. Response: “Walk back along the arrows.”", reveals="Reverses a chain in order. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="7 ones to 7 hundreds: × 100.", reveals="Finds a missing operator from the places moved.", ell="Read it aloud.", tier2="Allow a place value chart.",
        watch="Writing 10. Note it; reteach counting places."),
    _gd(point="Missing start: 0.95 × 10 = 9.5.", reveals="Uses the inverse to find a start number.", ell="Read it aloud. Point to the box.", tier2="Allow a place value chart.",
        watch="Writing 0.095 (divided again). Note it; reteach the inverse."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we say how many places for × 100.", "In this problem we say which way for ÷ 10.", "In this problem we find what undoes × 100."],
    ido=["In this problem we read the chart: × or ÷?", "In this problem we find the missing number in 6.2 × ? = 620.", "In this problem we find Ron's start number."],
    wedo=["In this problem we read the chart: multiplied or divided?", "In this problem we find 2 missing numbers.",
          "In this problem we find a start number.", "In this problem we check Tiny's idea."],
    youdo=["In this problem we read the chart and complete.", "In this problem we find what 5.6 was multiplied by.",
           "In this problem we find what 72 was divided by.", "In this problem we choose the start number.", "In this problem we find 2 start numbers.",
           "In this problem we check if each equation is true.", "In this problem we check Mo's start number and explain.", "In this problem we work backwards through 2 steps."],
    exit=["In this problem we find the missing number.", "In this problem we find the start number."])
add_tools(L, "prereq", [[PV("3.2", C[1:5])], [PV("45", C[2:5])], [PV("3", C[1:4])]])
add_tools(L, "ido", [[PV("345", C[1:6])], [PV("6.2", C[1:5])], [PV("4.32", C[2:6])]])
add_tools(L, "wedo", [[PV("27.5", C[2:6])], [PV("4.3", C[:5])], [PV("0.594", C[2:7])], [PV("59.4", C[2:7])]])
add_tools(L, "youdo", [[PV("8.1", C[2:5])], [PV("5.6", C[1:5])], [PV("72", C[2:5])], [PV("380", C[1:5])], [PV("6.5", C[2:6])],
                       [PV("9", C[3:6])], [PV("0.8", C[2:5])], [PV("37.2", C[:6])]])
add_tools(L, "exit", [[PV("7.7", C[1:5])], [PV("0.95", C[2:6])]])
big_boxes(L)
# layout
L["ido"][2]["wide"] = False
L["ido"][2]["svg"] = chain([None, "4.32"], ["÷ 10"], fs=30, bh=80, gap=90, minw=100)
L["youdo"][5]["wide"] = True
L["wedo"].pop(3)  # Tiny check folded into the We Do 3 discussion; keeps 5 pages
L["youdo"].pop(6)  # Mo (divides again) is the We Do 3 misconception; 7 You Do keep the sheet at 5 pages
L["ido"][1]["wide"] = False
L["youdo"][5]["stars"] = 3   # true / false is the ★★★
SM = dict(cw=54, fs=28, rh=48, band=56)
L["ido"][0]["svg"] = pv_shift("345", -2, op="÷ ?", **SM)
L["ido"][1]["svg"] = pv_shift("6.2", 2, op="× ?", **SM)
L["wedo"][0]["svg"] = pv_shift("27.5", -1, op="? 10", **SM)
L["ido"].pop(0)  # reading the move is practised in We Do 1; 2 I Do keep 5 pages
