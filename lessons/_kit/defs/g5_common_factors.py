"""G5 · Common factors.
Sources: WRM Y6 Autumn Block 2 Step 2 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). Pictures are redrawn: factor lists in boxes with common factors ringed green,
and Venn diagrams (factors of each number, the overlap = common factors)."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g5_w09 import venn, num_rows, LIST, W

L = dict(
    id="G5_Common_factors", warm_h=30, check_h=44,
    tools=["counters", "multchart", "grid", "hundred"],
    grade="Grade 5",
    title="Common factors",
    ican="I can find the common factors of two numbers: the factors that are in both lists.",
    ccss="4.OA.B.4, 6.NS.B.4",
    wrm="WRM Year 6 · Autumn Block 2 · Step 2",
    warm_domains=["Place value", "Decimals", "Fractions", "Geometry"],
    warm=[
        dict(low=dict(q=f'<p class="frame">The value of the 7 in 4,725 is {SBOX}</p>', a="700", slide="The value of the 7 in 4,725 is ___"),
             high=dict(q=f'<p class="frame">The value of the 7 in 37,081 is {SBOX}</p>', a="7,000", slide="The value of the 7 in 37,081 is ___")),
        dict(low=dict(q=f'<p class="big">2.4 + 1.5 = {BOX}</p>', a="3.9", slide="2.4 + 1.5 = ___"),
             high=dict(q=f'<p class="big">6 − 2.35 = {BOX}</p>', a="3.65", slide="6 − 2.35 = ___")),
        dict(low=dict(q=f'Circle the bigger fraction.{choices(["⅖", "⅘"])}', a="⅘", slide="Which is bigger: ⅖ or ⅘?"),
             high=dict(q=f'Circle the bigger fraction.{choices(["⅚", "⅘"])}', a="⅚ (it is ⅙ from 1; ⅘ is ⅕ from 1)", slide="Which is bigger: ⅚ or ⅘?")),
        dict(low=dict(q=f'Is a 35° angle acute, right or obtuse?{choices(["acute", "right", "obtuse"])}', a="acute (less than 90°)", slide="Is a 35° angle acute, right or obtuse?"),
             high=dict(q=f'Angles around a point add to 360°.<p class="big">90° + 90° + 110° + {BOX}° = 360°</p>', a="70°", slide="Angles around a point add to 360°. 90° + 90° + 110° + ___° = 360°")),
    ],
    prereq=[
        dict(q=f'List all the factors of 16.{LIST("", 18)}', a="1, 2, 4, 8, 16", slide="List all the factors of 16."),
        dict(q=f'Is 7 a factor of 21?{choices(["Yes", "No"])}', a="Yes: 7 × 3 = 21", slide="Is 7 a factor of 21?"),
        dict(q=f'List all the factors of 11.<p class="frame">{SBOX} {SBOX}</p>', a="1, 11", slide="List all the factors of 11."),
    ],
    intro=dict(
        vocab=[("factor", "a whole number that divides exactly"), ("common factor", "a factor of both numbers"),
               ("overlap", "the middle part of a Venn: in both")],
        svg=venn("factors of 12", "factors of 8", left=[3, 6, 12], both=[1, 2, 4], right=[8]),
        rule="List the factors of each number in order. The numbers in both lists are the common factors.",
        stem="___ is a common factor of ___ and ___ because it is a factor of both.",
    ),
    ido=[
        dict(prompt="Find the common factors of 10 and 20.",
             svg=num_rows([("10", [1, 2, 5, 10]), ("20", [1, 2, 4, 5, 10, 20])], ring={1, 2, 5, 10}),
             work=S("Common: □ □ □ □"), a="1, 2, 5, 10",
             notes="DO: List the factors of 10 in order, then 20. SAY: “Which numbers are in both lists?” Ring 1, 2, 5, 10. “These are the common factors. Common means in both.”"),
        dict(prompt="Sort the factors of 12 and 8 into the Venn diagram.",
             svg=venn("factors of 12", "factors of 8", left=[3, 6, 12], both=[1, 2, 4], right=[8], write=True),
             work=S("Common factors of 12 and 8: □ □ □"), a="1, 2, 4",
             notes="SAY: “3: a factor of 12? Yes. Of 8? No. So it goes in the 12 side only.” “2 is a factor of both, so it goes in the middle.” Point to the overlap: “The overlap shows the common factors.”"),
        dict(prompt="Wafa's number is 30. Tamim's number is between 20 and 50. The common factors of the two numbers are 1, 3, 5 and 15. What is Tamim's number?",
             svg=venn("factors of 30", "Tamim's number", left=[2, 6, 10, 30], both=[1, 3, 5, 15], h=290),
             work=S("Tamim's number is □."), a="45. Factors of 45: 1, 3, 5, 9, 15, 45. Common with 30: 1, 3, 5, 15.",
             notes="THINK ALOUD: “15 is a factor of Tamim's number, so it is a multiple of 15: 30 or 45.” “30? Then 2, 6, 10 and 30 would be common too. No.” “45: factors 1, 3, 5, 9, 15, 45. In both: 1, 3, 5, 15. Yes!” Point to the overlap."),
    ],
    wedo=[
        dict(prompt="Sort into the Venn: <b>1, 2, 3, 4, 5, 6, 8, 12, 15, 24</b>",
             svg=venn("factors of 15", "factors of 24", write=True),
             work=S("Common factors: □ and □"), a="15 only: 5, 15. Both: 1, 3. 24 only: 2, 4, 6, 8, 12, 24. Common: 1 and 3.",
             notes="Partners test each number: “Is it a factor of 15? Of 24?” Both yes: middle. Cross each number off as it is placed."),
        dict(prompt="Find the common factors of 12 and 20.",
             svg=num_rows([("12", [None] * 6), ("20", [None] * 6)]),
             work=S("Common factors: □ □ □"), a="12: 1, 2, 3, 4, 6, 12. 20: 1, 2, 4, 5, 10, 20. Common: 1, 2, 4.",
             notes="ASK: “Start at 1. What pairs with it?” Fill 12, then 20. “Ring the numbers in both rows.” 1, 2, 4."),
        dict(prompt="Ahmed has 35 candies and 25 balloons. Ahmed shares them all into party bags. Every bag is the same. How many bags can Ahmed make? (More than 1 bag.)",
             work=S("Bags: □", "Each bag: □ candies", "and □ balloons"),
             a="Common factors: 1 and 5. 5 bags, each with 7 candies and 5 balloons.",
             notes="SAY: “The number of bags must divide 35 and 25 exactly: a common factor.” 5 bags: 35 ÷ 5 = 7 candies, 25 ÷ 5 = 5 balloons. “1 bag works too, but it is not much of a party!”"),
        dict(prompt="Is 1 a common factor of every pair of numbers? Explain.",
             work=yes_no() + lines(1), a="Yes. 1 is a factor of every number (1 × n = n).",
             notes="ASK: “What is 1 × 17? 1 × 50?” “1 is in every factor list, so it is always a common factor.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Ring the common factors of 6 and 9.",
             svg=num_rows([("6", [1, 2, 3, 6]), ("9", [1, 3, 9])]),
             work=S("Common factors: □ and □"), a="1 and 3"),
        dict(stars=1, prompt="Sort into the Venn: <b>1, 2, 4, 5, 8, 10</b>",
             svg=venn("factors of 8", "factors of 10", write=True),
             work="", a="8 only: 4, 8. Both: 1, 2. 10 only: 5, 10."),
        dict(stars=1, prompt="Is 4 a common factor of 32 and 44?",
             work=yes_no() + S("32 ÷ 4 = □ &nbsp; 44 ÷ 4 = □"), a="Yes. 32 ÷ 4 = 8 and 44 ÷ 4 = 11."),
        dict(stars=2, prompt="Find the common factors of 20 and 50.",
             svg=num_rows([("20", [None] * 6), ("50", [None] * 6)]),
             work=LIST("Common:"), a="20: 1, 2, 4, 5, 10, 20. 50: 1, 2, 5, 10, 25, 50. Common: 1, 2, 5, 10."),
        dict(stars=2, prompt="Find the common factors of 20 and 60.",
             work=LIST("20:") + LIST("Common:"), a="1, 2, 4, 5, 10, 20 (every factor of 20 is a factor of 60)."),
        dict(stars=2, prompt="Find the common factors of 50 and 75.",
             svg=num_rows([("50", [1, 2, 5, 10, 25, 50]), ("75", [1, 3, 5, 15, 25, 75])]),
             work=S("Common factors: □ □ □"), a="1, 5, 25"),
        dict(stars=3, prompt="What is the greatest (biggest) common factor of 24 and 36?",
             work=LIST("24:") + LIST("36:") + S("Greatest common factor: □"),
             a="24: 1, 2, 3, 4, 6, 8, 12, 24. 36: 1, 2, 3, 4, 6, 9, 12, 18, 36. Greatest common factor: 12."),
        dict(stars=3, prompt="24 pencils and 18 erasers go into bags. Every bag is the same, with none left over. What is the greatest number of bags?",
             work=S("Bags: □", "Each bag: □ pencils, □ erasers"), a="6 bags (the greatest common factor of 24 and 18). Each has 4 pencils and 3 erasers."),
    ],
    exit=[
        dict(wide=True, prompt="List all the factors of 24.",
             work=LIST("24:"), a="1, 2, 3, 4, 6, 8, 12, 24"),
        dict(wide=True, prompt="What are the common factors of 24 and 30?",
             work=LIST("30:") + LIST("Common:"), a="30: 1, 2, 3, 5, 6, 10, 15, 30. Common: 1, 2, 3, 6."),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 2 · Common factors"
L["guide_url"] = "https://drive.google.com/file/d/15_nPA7SNJY92kex_Z_16aWjxSUTUQi71/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A common factor is a factor of both numbers: list each number's factors in order, then ring the numbers in both lists (the Venn overlap). “___ is a common factor of ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> a full, ordered factor list first. A missed factor means a missed common factor. 1 is always a common factor.</div>
<h4>Key model</h4><p>Two factor lists, one above the other, common factors ringed → Venn diagram, overlap = common.</p>
<h4>Avoid</h4><p>Listing multiples instead of factors. Guessing without a full list. Requiring the greatest common factor: it is extension only (★★★).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, decimals, fractions, geometry.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Factors of 16: 1, 2, 4, 8, 16.</li><li>7 is a factor of 21.</li><li>Factors of 11: 1, 11.</li></ul>
<div class="dnm"><b>Gate:</b> students must list all factors in order. If not, re-teach the factor rainbow (Factors lesson) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = divides exactly</li><li><b>common factor</b> = a factor of both numbers</li><li><b>overlap</b> = the middle of the Venn: in both</li></ul>
<h4>Routine</h4><p>List the first number's factors → list the second → ring what is in both → say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>10 and 20: two lists, ring 1, 2, 5, 10.</li><li>12 and 8 in a Venn: the overlap is 1, 2, 4.</li><li>Tamim's number: the overlap is 1, 3, 5, 15, so 45.</li></ol>
<h4>Watch for</h4><ul><li><b>Lists multiples:</b> “A factor goes INTO the number.”</li><li><b>Misses 1 or the number:</b> “Start at 1, end at the number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A asks “A factor of 15?” Partner B asks “A factor of 24?” Place it together.</p>
<h4>Watch for</h4><ul><li><b>“Common” unclear:</b> point to the overlap: “Common means in both.”</li><li><b>Party bags:</b> the common factor is the number of bags.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 3 a factor of 15? Of 24? So where does it go?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: full factor lists and ringing the common ones. Leave ★★★ (greatest common factor, bags) until lists are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24. Shows: a full list.</li><li>Common factors of 24 and 30: 1, 2, 3, 6. Shows: finds the shared factors.</li></ul>
<h4>Show call</h4><p>A Venn for 18 and 12 with 9 in the middle: “Is 9 a factor of 12? Which numbers belong in the middle?” (1, 2, 3, 6)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The factors of ___ are ___.” “___ is a common factor of ___ and ___ because ___.”</p><h4>Support</h4><p>Times table square, counters, Venn mat.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.")
for p, g in zip(L["prereq"], [
    _gd(point="List all factors in order.", say="“Start with 1 × 16. What comes next?”",
        ell="Frame: “The factors of 16 are ___.”", tier2="Give the rainbow with 1 and 16 written.",
        watch="Missing 2 × 8, or writing 4 twice. “Test 1, 2, 3, 4 in order. Write each factor once.”",
        stuck="Gate: if lists are incomplete, re-teach the factor rainbow first."),
    _gd(point="Test one factor.", say="“Is 21 in the 7 times table?”",
        ell="Frame: “7 is a factor of 21 because 7 × 3 = 21.”", tier2="Count in 7s on fingers.",
        watch="Saying no because 21 is odd. “Count in 7s: 7, 14, 21.”"),
    _gd(point="Some numbers have only 1 and themselves.", say="“What are the factor pairs of 11?”",
        ell="Frame: “The factors of 11 are 1 and 11.”", tier2="11 counters: can you make 2 equal rows?",
        watch="Writing “none”. “What is 1 × 11?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A common factor is in both factor lists. The Venn overlap shows them.",
                       ell="Pre-teach 3 words: factor, common factor, overlap. Interlock fingers for “common: in both”.",
                       student="“___ is a common factor of ___ and ___ because it is a factor of both.” Choral, partner, alone.",
                       tier2="Times table square on the desk. List one number at a time; cover the other.")
for p, g in zip(L["ido"], [
    _gd(point="Two lists, ring what is in both.", say="“Which numbers are in both lists?”",
        student="“The common factors of 10 and 20 are 1, 2, 5 and 10.”",
        steps="1. List 10. 2. List 20. 3. Ring each number in both.",
        ell="Teach “common” = in both. Point to the top list, then the bottom.", tier2="Use two colors: one per number.",
        watch="Ringing 4 and 20. “Is 4 a factor of 10?”"),
    _gd(point="Venn: one side, other side, or the overlap.", say="“A factor of 12? A factor of 8? Both: middle.”",
        student="“2 goes in the middle because it is a factor of 12 and 8.”",
        steps="1. Take a number. 2. Ask: factor of 12? of 8? 3. Place it. 4. Read the overlap.",
        ell="Point to each part: “12 only”, “both”, “8 only”.", tier2="Hula hoops on the floor with number cards.",
        watch="Putting 8 in the middle. “Is 8 a factor of 12?”"),
    _gd(point="Reason from the overlap: 15 is a factor, so try multiples of 15.", say="“The overlap shows what both numbers share.”",
        student="“Tamim's number is 45 because the common factors of 45 and 30 are 1, 3, 5 and 15.”",
        steps="1. 15 is a factor: try 30 and 45. 2. 30 shares 2, 6, 10 too: no. 3. 45 shares only 1, 3, 5, 15: yes.",
        ell="Point to the overlap: “in both”. Point to the 30 side: “only 30”.", tier2="Forced choice: 30 or 45? List the factors of 45 together.",
        watch="Answering 15. “Is 15 between 20 and 50?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Sort ten numbers into the Venn.", say="“Test each number for 15, then for 24.”",
        ell="Frame: “___ is a factor of 15 but not 24.”", tier2="Number cards to move; cross off when placed.",
        watch="Putting 5 in the middle. “24 ÷ 5: any left over?”"),
    _gd(point="List both, then ring: 1, 2, 4.", say="“Fill 12, then 20. Ring the numbers in both.”",
        ell="Partners read each row aloud.", tier2="Give 12 and 20 counters to build arrays.",
        watch="Ringing 10 and 6. “Is 10 in the 12 row?”"),
    _gd(point="A common factor tells how many equal bags.", say="“The number of bags must divide 35 and 25.”",
        student="“5 bags, with 7 candies and 5 balloons in each.”",
        ell="Teach “share equally” with a gesture.", tier2="Act it out with 7 candies and 5 balloons per bag drawn.",
        watch="Saying 5 candies in each bag. “35 ÷ 5 = 7 candies in each of 5 bags.”"),
    _gd(point="1 is a factor of every number.", say="“What is 1 × 17?”",
        student="“Yes, because 1 × any number = that number.”",
        ell="Frame: “Yes, because ___.”", tier2="Test 3 pairs: 4 and 9, 5 and 7, 10 and 12.",
        watch="Saying 1 is not a factor. “Does 1 divide 7 exactly?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Ring numbers in both lists.",
        steps="1. Look at each number in the 6 row. 2. Is it in the 9 row? 3. Ring it in both.",
        tell="“Common means in both rows.”",
        ell="Frame: “3 is a common factor of 6 and 9.”", tier2="Point to each box with a finger.",
        watch="Ringing 9. “Is 9 in the 6 row?”"),
    _gd(point="Sort six numbers into a Venn.",
        steps="1. Factor of 8? 2. Factor of 10? 3. Both: middle. 4. Cross it off the list.",
        tell="“Ask two questions for every number.”",
        ell="Point to “8 only”, “both”, “10 only” before writing.", tier2="Number cards to place.",
        watch="Putting 4 in the middle. “Is 4 a factor of 10?”"),
    _gd(point="Test one common factor by dividing both.",
        steps="1. 32 ÷ 4. 2. 44 ÷ 4. 3. Both exact? Yes.",
        tell="“It must divide BOTH numbers.”",
        ell="Frame: “4 is a common factor because ___.”", tier2="Count in 4s on a hundred square: is 32 hit? Is 44?",
        watch="Checking only 32. “Did you test 44 too?”"),
    _gd(point="★★ Fill both lists, then ring.",
        steps="1. Pairs of 20 in order. 2. Pairs of 50 in order. 3. Ring 1, 2, 5, 10.",
        tell="“Go 1, 2, 3, 4 … in order. Look out: 4 is a factor of 20 but not 50.”",
        ell="Read each row aloud.", tier2="Times table square: rows 2, 5, 10.",
        watch="Ringing 25. “Is 25 a factor of 20?”"),
    _gd(point="★★ Every factor of 20 is a factor of 60.",
        steps="1. List 20. 2. Test each in 60. 3. All work: write them all.",
        tell="“60 = 20 × 3, so every factor of 20 goes into 60.”",
        ell="Frame: “Every factor of 20 is a common factor.”", tier2="Test with 60 ÷ ___ on a calculator.",
        watch="Listing all factors of 60. “Common means in both lists.”"),
    _gd(point="★★ Ring numbers in both lists: 1, 5, 25.",
        steps="1. Read the 50 row. 2. Is each in the 75 row? 3. Ring 1, 5, 25.",
        tell="“Look out: 2 and 10 are only in one row.”",
        ell="Frame: “The common factors are ___.”", tier2="Cover all but one number in the top row at a time.",
        watch="Missing 25. “Is 25 in both rows?”"),
    _gd(point="★★★ Greatest common factor: 12.",
        steps="1. List 24. 2. List 36. 3. Ring the common ones. 4. Pick the greatest.",
        tell="“Full lists first. Then the biggest ringed number.”",
        ell="Teach “greatest” = biggest.", tier2="Give the 24 list; students list 36.",
        watch="Answering 6 (missed 12). “Is 12 a factor of 24 and 36?”", reveals="Finds a GCF. Skip if overloaded."),
    _gd(point="★★★ Greatest number of equal bags = GCF of 24 and 18.",
        steps="1. Common factors of 24 and 18. 2. Pick the greatest: 6. 3. 24 ÷ 6 and 18 ÷ 6.",
        tell="“Bags must share both items with none left over.”",
        ell="Teach “none left over” with empty hands.", tier2="Try 2, 3, 6 bags with counters.",
        watch="Answering 42 (adding). “We share, so we use factors.”", reveals="Applies GCF in context. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Full ordered list of 24.", reveals="Systematic factor listing.",
        ell="Read it aloud. Point to the stem strip.", tier2="Times table square allowed. No other help.",
        watch="Missing 3 or 8. Note it: practice the rainbow tomorrow."),
    _gd(point="Common factors of 24 and 30: 1, 2, 3, 6.", reveals="Finds the shared factors.",
        ell="Read it aloud. Point to the word “common”.", tier2="Allow the 24 list from question 1.",
        watch="Listing 5 or 8. Note it: re-teach “in both”."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, circ, tf_rows, fillpics

MC = lambda col, **k: dict(k="multchart", col=col, **k)
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
swap(L, "prereq", 0, dict(q=f'Circle all the factors of 16.{circ(["1", "2", "3", "4", "6", "8", "16"])}', a="1, 2, 4, 8, 16",
                           slide="Circle all the factors of 16: 1, 2, 3, 4, 6, 8, 16."),
     intro="In this problem we circle every factor of 16.", point="Factors come in pairs: 1 × 16, 2 × 8, 4 × 4. 3 and 6 do not divide 16 exactly.",
     say="“Does 3 go into 16 exactly?”", ell="Frame: “___ is a factor of 16 because ___ × ___ = 16.”",
     tier2="16 counters: make equal rows.", watch="Circling 6 (6 + 10 = 16). Response: “Factors multiply: 6 × what = 16?”",
     stuck="Gate: if students cannot find factor pairs, practice with arrays before common factors.", tools=[AR(2, 8), MC(4, hit=[4, 4])])
swap(L, "youdo", 4, dict(stars=2, prompt="Which number is NOT a common factor of 20 and 60? Circle it.",
                          work=mc(["4", "5", "6", "10"]), a="c) 6 (6 is not a factor of 20)"),
     intro="In this problem we find the number that is not a common factor.", point="★★ 4, 5 and 10 divide 20 and 60 exactly. 6 divides 60 but not 20.",
     steps="1. Test each number with 20. 2. Test it with 60. 3. The one that fails a test is NOT a common factor. 4. Circle c.",
     tell="“Look out for NOT. It must divide BOTH numbers.”", ell="Point to NOT. Frame: “6 is not a factor of 20 because ___.”",
     tier2="Multiplication chart: is 20 in the 6 column?", watch="Circling 4. Response: “4 × 5 = 20 and 4 × 15 = 60. 4 works.”",
     tools=[MC(6), AR(4, 5)])
swap(L, "youdo", 5, dict(stars=2, prompt="Circle True or False for each one.",
                          work=tf_rows("5 is a common factor of 15 and 20.", "4 is a common factor of 12 and 18.", "1 is a common factor of 7 and 9."),
                          a="True. False (4 is not a factor of 18). True.", wide=True),
     intro="In this problem we check if each sentence is true.", point="★★ A common factor divides both numbers exactly: 4 divides 12 but not 18.",
     steps="1. Divide the first number. 2. Divide the second number. 3. Both exact: True. One not exact: False.",
     tell="“Check BOTH numbers each time.”", ell="Teach True = right, False = not right.",
     tier2="Counters: share 18 into groups of 4. Is any left?", watch="Calling the 2nd True after checking only 12. Response: “Check 18 too: 18 ÷ 4 has 2 left.”",
     tools=[MC(4), MC(5)])
for _s, _i in (("ido", 2), ("wedo", 2), ("youdo", 7)):
    L[_s][_i]["multistep"] = True

upgrade28(L,
    warm4=[
        Wm(calc("8 × 6 ="), "48", "8 × 6 = ___", "Times facts", "fluency", calc=True),
        Wm(f'Round 7.46 to 1 decimal place.{fr("{B}")}', "7.5", "Round 7.46 to 1 decimal place.", "Decimals", "last week"),
        Wm(calc("6,000 − 2,450 ="), "3,550", "6,000 − 2,450 = ___", "Subtract", "last month", calc=True),
        Wm(f'How many lines of symmetry does a square have? Circle.{mc(["1", "2", "4"])}', "c) 4",
           "How many lines of symmetry does a square have: 1, 2 or 4?", "Geometry", "last term"),
    ],
    student_intro="In this lesson we will find common factors: factors that are in both lists.",
    warm_tier2="Multiplication chart for box 1; number line for box 2; place value chart for box 3; a paper square to fold for box 4.",
    intros=dict(
        prereq=["", "In this problem we decide if 7 is a factor of 21.", "In this problem we list the factors of 11."],
        ido=["In this problem we find the common factors of 10 and 20.", "In this problem we sort the factors of 12 and 8.",
             "In this problem we find Tamim's number."],
        wedo=["In this problem we sort factors of 15 and 24.", "In this problem we find the common factors of 12 and 20.",
              "In this problem we find how many party bags Ahmed can make.", "In this problem we explain if 1 is always a common factor."],
        youdo=["In this problem we ring the common factors of 6 and 9.", "In this problem we sort factors of 8 and 10.",
               "In this problem we check if 4 is a common factor of 32 and 44.", "In this problem we find the common factors of 20 and 50.",
               "", "", "In this problem we find the greatest common factor of 24 and 36.", "In this problem we find the greatest number of bags."],
        exit=["In this problem we list all the factors of 24.", "In this problem we find the common factors of 24 and 30."]),
    tools=dict(
        prereq=[None, [MC(7, hit=[3, 7])], [AR(1, 11)]],
        ido=[[MC(10), MC(5)], [AR(3, 4), AR(2, 4)], [MC(3), MC(5)]],
        wedo=[[AR(3, 5), AR(4, 6)], [AR(3, 4), AR(4, 5)], [MC(5), MC(7)], [AR(1, 7)]],
        youdo=[[AR(2, 3), AR(3, 3)], [AR(2, 4), AR(2, 5)], [MC(4, hit=[8, 4]), MC(4, hit=[11, 4])], [AR(4, 5), AR(5, 10)], None, None,
               [AR(4, 6), AR(6, 6)], [AR(4, 6), AR(3, 6)]],
        exit=[[AR(4, 6), MC(6)], [AR(5, 6), MC(6)]]))
fillpics(L, skip={("ido", 1), ("ido", 2), ("wedo", 0), ("youdo", 1)})
L["youdo"][7]["work"] = fr("Bags: {B}") + fr("Pencils in each bag: {B}") + fr("Erasers in each bag: {B}")
L["prereq"][0]["q"] = f'Circle all the factors of 16.{circ(["2", "3", "4", "6", "8"])}'
L["prereq"][0].update(a="2, 4, 8", slide="Circle all the factors of 16: 2, 3, 4, 6, 8.")


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
NL26 = lambda a, b, s, **k: dict({"k": "numberline", "from": a, "to": b, "step": s}, **k)
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _CF(a, b, fa, fb, com):
    return _S([f"Take {a} counters. Make every array you can: the rows are the factors.", f"Do the same with {b} counters.", f"Put a cube on each number in both lists: {com}."],
              [f"Write the factors of {a} in order: {fa}.", f"Write the factors of {b} under them: {fb}.", "Ring the numbers in both rows."],
              f"“A common factor goes into {a} AND {b} with none left over.”", [AR(1, a), AR(1, b)])
_SUP = {
    "prereq": [
        _S(["Take 16 counters.", "Try rows of 2, 3, 4, 6, 8. Keep the ones with none left over."], ["Draw arrays: 2 by 8, 4 by 4.", "3 and 6 leave counters over."],
           "“A factor makes equal rows with none left over.”", [AR(2, 8), AR(4, 4)]),
        _S(["Take 21 counters.", "Make rows of 7. Count the rows: 3, none left."], ["Count in 7s on a number line: 7, 14, 21."], "“7 × 3 = 21, so 7 is a factor.”",
           [AR(3, 7), NL26(0, 21, 7)]),
        _S(["Take 11 counters.", "Try 2, 3, 4, 5 rows: always 1 left over.", "Only 1 row of 11 works."], ["Draw 1 by 11. No other array."], "“11 has only 2 factors: 1 and 11.”", [AR(1, 11)]),
    ],
    "ido": [
        _CF(10, 20, "1, 2, 5, 10", "1, 2, 4, 5, 10, 20", "1, 2, 5, 10"),
        _S(["Two hoops on the floor, labeled 12 and 8.", "Take a number card. Test it with counters for 12, then 8.", "Both: put it where the hoops overlap."],
           ["Draw the Venn.", "Write 1, 2, 4 in the overlap; 3, 6, 12 left; 8 right."], "“The overlap is in both: the common factors.”", [AR(3, 4), AR(2, 4)]),
        _S(["Take 45 counters. Make rows of 3, 5, 9, 15.", "Take 30 counters. Rows of 2 work for 30 but not 45."],
           ["List factors of 45: 1, 3, 5, 9, 15, 45.", "Ring the ones in the 30 list too: 1, 3, 5, 15."], "“15 is a factor, so try 30 and 45.”", [AR(3, 15), AR(2, 15)]),
    ],
    "wedo": [
        _S(["Two hoops: 15 and 24. Number cards 1 to 24.", "Test each card with counters for 15, then 24.", "Place each card."],
           ["Draw the Venn.", "Overlap: 1, 3. 15 only: 5, 15. 24 only: 2, 4, 6, 8, 12, 24."], "“Ask 2 questions for every number.”", [AR(3, 5), AR(4, 6)]),
        _CF(12, 20, "1, 2, 3, 4, 6, 12", "1, 2, 4, 5, 10, 20", "1, 2, 4"),
        _S(["Take 35 red and 25 blue counters.", "Share both into 5 bags: 7 red and 5 blue in each.", "Try 2 bags: counters are left over."],
           ["Draw 5 bags.", "Write 7 and 5 in each."], "“The number of bags must go into 35 and 25.”", [{"k": "equalgroups", "groups": 5, "each": 7, "total": 35, "item": "candies"}]),
        _S(["Take 7 counters. Make 1 row of 7.", "Take 9 counters. Make 1 row of 9.", "Rows of 1 always work."], ["Draw 1 × 7 and 1 × 9 arrays."], "“1 × any number = that number.”", [AR(1, 7), AR(1, 9)]),
    ],
    "youdo": [
        _CF(6, 9, "1, 2, 3, 6", "1, 3, 9", "1, 3"),
        _S(["Two hoops: 8 and 10. Cards 1, 2, 4, 5, 8, 10.", "Test each card with counters."], ["Draw the Venn.", "Overlap: 1, 2. 8 only: 4, 8. 10 only: 5, 10."],
           "“Is it a factor of 8? Of 10?”", [AR(2, 4), AR(2, 5)]),
        _S(["Take 32 counters: rows of 4 make 8 rows.", "Take 44 counters: rows of 4 make 11 rows."], ["Count in 4s on a number line: 32 and 44 are both hit."], "“4 must go into BOTH.”",
           [AR(8, 4), AR(11, 4)]),
        _CF(20, 50, "1, 2, 4, 5, 10, 20", "1, 2, 5, 10, 25, 50", "1, 2, 5, 10"),
        _S(["Take 20 counters. Try rows of 4, 5, 6, 10.", "6 leaves counters over."], ["Multiplication chart: is 20 in the 6 column? No."], "“NOT: find the one that does not go into 20.”",
           [MC(6), AR(4, 5)]),
        _S(["Test each with counters: 15 and 20 in rows of 5.", "18 in rows of 4: 2 left over.", "7 and 9 in rows of 1."], ["Draw the arrays for each test."], "“Check both numbers every time.”",
           [AR(3, 5), AR(4, 5), {"k": "equalgroups", "groups": 4, "each": 4, "total": 18, "remainder": 2}]),
        _CF(24, 36, "1, 2, 3, 4, 6, 8, 12, 24", "1, 2, 3, 4, 6, 9, 12, 18, 36", "1, 2, 3, 4, 6, 12 (greatest 12)"),
        _S(["Take 24 pencils and 18 erasers (or counters).", "Share into 6 bags: 4 pencils and 3 erasers each.", "Try 8 bags: erasers do not share."],
           ["Draw 6 bags with 4 and 3 in each."], "“The most bags is the greatest common factor.”", [{"k": "equalgroups", "groups": 6, "each": 4, "total": 24}, AR(3, 6)]),
    ],
    "exit": [
        _S(["Take 24 counters.", "Make every array: 1 by 24, 2 by 12, 3 by 8, 4 by 6."], ["Draw the factor rainbow: 1 to 24, 2 to 12, 3 to 8, 4 to 6."],
           "“Factors come in pairs.”", [AR(4, 6), MC(6)]),
        _CF(24, 30, "1, 2, 3, 4, 6, 8, 12, 24", "1, 2, 3, 5, 6, 10, 15, 30", "1, 2, 3, 6"),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 8 by 6.", steps=["Think 8 × 5 = 40.", "Add one more 8: 48."], point="8 × 6 is 5 eights and 1 more eight.",
          ell="Frame: “8 times 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 42 or 56. Response: “Count on one 8 from 40.”",
          tools=[AR(6, 8), MC(6, hit=[8, 6])],
          support=_S(["Make 6 rows of 8 counters.", "Count 5 rows: 40. One more row: 48."], ["Draw a 6 by 8 array split after 5 rows."], "“5 eights and 1 more eight.”", [AR(6, 8)])),
    _gd26(intro="In this box we round 7.46 to 1 decimal place.", steps=["7.46 is between 7.4 and 7.5.", "Halfway is 7.45.", "7.46 is past halfway: 7.5."],
          point="We find the 2 tenths it is between and see which it is closer to.", ell="Frame: “7.46 rounds to ___.”", tier2="Number line from 7.4 to 7.5 in hundredths.",
          watch="Writing 7.4. Response: “Is 7.46 past halfway?”", tools=[NL26(7.4, 7.5, 0.01, labels="ends", marks=[7.45, 7.46])],
          support=_S(["Put 7.46 on a place value chart with counters.", "Look at the hundredths: 6, so round up the tenths."], ["Draw a number line 7.4 to 7.5.", "Mark 7.45 (halfway) and 7.46."],
                     "“Which tenth is it closer to?”", [NL26(7.4, 7.5, 0.01, labels="ends", marks=[7.45, 7.46]), {"k": "pvchart", "digits": "7.46", "cols": ["O", "t", "h"]}])),
    _gd26(intro="In this box we subtract 2,450 from 6,000.", steps=["Exchange 1 thousand for 10 hundreds, 1 hundred for 10 tens.", "Subtract each place.", "3,550."],
          point="6,000 has no hundreds or tens, so we exchange a thousand to subtract.", ell="Frame: “6,000 take away 2,450 is ___.”", tier2="Number line: 2,450 to 3,000 to 6,000.",
          watch="Writing 4,450 (took the smaller digit from the bigger). Response: “Can we take 5 tens from 0 tens?”", tools=[{"k": "column", "op": "-", "a": "6,000", "b": "2,450"}],
          support=_S(["Make 6,000 with 6 thousands counters.", "Exchange to take away 2 thousands, 4 hundreds, 5 tens.", "Count what is left: 3,550."],
                     ["Number line: count on from 2,450 to 2,500 (50), to 3,000 (500), to 6,000 (3,000).", "50 + 500 + 3,000 = 3,550."], "“Count on to find the difference.”",
                     [NL26(2000, 6000, 500, marks=[2450, 3000, 6000]), {"k": "pvchart", "digits": "6,000", "cols": ["Th", "H", "T", "O"]}])),
    _gd26(intro="In this box we count the lines of symmetry of a square.", steps=["Fold a paper square in half 4 ways.", "Each fold matches: 4 lines."],
          point="A line of symmetry folds a shape onto itself; a square folds 2 ways across and 2 ways corner to corner.", ell="Frame: “A square has ___ lines of symmetry.”",
          tier2="A paper square to fold.", watch="Circling 2 (missing the diagonals). Response: “Fold corner to corner.”", tools=[{"k": "shapes2d", "shapes": ["square"]}],
          support=_S(["Fold a paper square: side to side, top to bottom.", "Fold corner to corner both ways.", "Count the folds: 4."], ["Draw a square. Draw the 4 fold lines."],
                     "“Does one half fit on the other?”", [{"k": "shapes2d", "shapes": ["square"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# venn array factorpairs multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "numberline", "from": 7.4, "to": 7.5, "step": 0.01, "labels": "ends", "marks": [7.45, 7.46]}, {"k": "pvchart", "digits": "7.46", "cols": ["O", "t", "h"]}, {"k": "zoomline", "n": "7.45"}],
        [{"k": "column", "op": "-", "a": "6,000", "b": "2,450"}, {"k": "numberline", "from": 2000, "to": 6000, "step": 500, "marks": [2450, 3000, 6000]}, {"k": "pvchart", "digits": "6,000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "shapes2d", "shapes": ["square"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "factorpairs", "n": 16}, {"k": "multchart", "col": 4, "hit": [4, 4]}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 21}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
        [{"k": "array", "rows": 1, "cols": 11, "showTotal": True}, {"k": "factorpairs", "n": 11}, {"k": "multchart", "col": 11, "hit": [1, 11]}],
    ],
    "ido": [
        [{"k": "venn", "rules": ["factor of 10", "factor of 20"], "items": [1, 2, 4, 5, 10, 20], "type": "venn"}, {"k": "array", "rows": 1, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 10}],
        [{"k": "venn", "rules": ["factor of 12", "factor of 8"], "items": [1, 2, 3, 4, 6, 8, 12], "type": "venn"}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 12}],
        [{"k": "array", "rows": 3, "cols": 15, "showTotal": True}, {"k": "factorpairs", "n": 45}, {"k": "multchart", "col": 3}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "venn", "rules": ["factor of 12", "factor of 20"], "items": [1, 2, 3, 4, 5, 6, 10, 12, 20], "type": "venn"}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 12}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 5}, {"k": "sharemat", "total": 35, "groups": 5, "mode": "share"}],
        [{"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 7}, {"k": "multchart", "col": 7, "hit": [1, 7]}],
    ],
    "youdo": [
        [{"k": "venn", "rules": ["factor of 6", "factor of 9"], "items": [1, 2, 3, 6, 9], "type": "venn"}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 6}],
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 8}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 32}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "venn", "rules": ["factor of 20", "factor of 50"], "items": [1, 2, 4, 5, 10, 20, 25, 50], "type": "venn"}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 20}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 20}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}, {"k": "multchart", "col": 4}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "multchart", "col": 6}],
        [{"k": "venn", "rules": ["factor of 24", "factor of 30"], "items": [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 24, 30], "type": "venn"}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 30}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "7.46", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 7.4, "to": 7.5, "step": 0.01, "labels": "ends", "marks": [7.45, 7.46]}),
        ({"k": "pvchart", "digits": "6,000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 6000, "step": 500, "marks": [2450, 3000, 6000]}),
        ({"k": "shapes2d", "shapes": ["square"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 16, "rows": 8}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ({"k": "counters", "n": 21, "rows": 7}, {"k": "numberline", "from": 0, "to": 21, "step": 7}),
        ({"k": "counters", "n": 11, "rows": 11}, {"k": "array", "rows": 1, "cols": 11, "showTotal": True}),
    ],
    "ido": [
        ({"k": "counters", "n": 10, "rows": 10}, {"k": "array", "rows": 1, "cols": 10, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "venn", "rules": ["factor of 12", "factor of 8"], "items": [1, 2, 3, 4, 6, 8, 12], "type": "venn"}),
        ({"k": "counters", "n": 45, "rows": 15}, {"k": "array", "rows": 3, "cols": 15, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "counters", "n": 15, "rows": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 12}, {"k": "array", "rows": 1, "cols": 12, "showTotal": True}),
        ({"k": "sharemat", "total": 35, "groups": 5, "mode": "share"}, {"k": "equalgroups", "groups": 5, "each": 7, "total": 35, "item": "candies"}),
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "counters", "n": 6, "rows": 6}, {"k": "array", "rows": 1, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 32, "rows": 4}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 20, "rows": 20}, {"k": "array", "rows": 1, "cols": 20, "showTotal": True}),
        ({"k": "counters", "n": 20, "rows": 5}, {"k": "multchart", "col": 6}),
        ({"k": "counters", "n": 15, "rows": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "counters", "n": 24, "rows": 24}, {"k": "array", "rows": 1, "cols": 24, "showTotal": True}),
        ({"k": "sharemat", "total": 24, "groups": 6, "mode": "share"}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 24}),
    ],
    "exit": [
        ({"k": "counters", "n": 24, "rows": 6}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 24, "rows": 24}, {"k": "array", "rows": 1, "cols": 24, "showTotal": True}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Common factors and the greatest common factor are Grade 6 (6.NS.B.4); factor pairs (4.OA.B.4) are taught in Factors and Factor pairs."
