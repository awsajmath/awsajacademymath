"""G4 · Common multiples.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 2 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a hundred square with two sets of
multiples (shaded and ringed), rows of multiples with the common ones ringed, and a Venn diagram to sort.
Number pairs differ from the G5 Common multiples lesson built from the same WRM step."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import says_t
from defs._w10_g4g5 import grid100
from defs._g5_w09 import venn, mult_rows, num_rows, LIST
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col

L = dict(
    id="G4_Common_multiples", warm_h=30, check_h=46,
    tools=["hundred", "multchart", "counters", "numberline"],
    grade="Grade 4",
    title="Common multiples",
    ican="I can find common multiples of two numbers.",
    ccss="4.OA.B.4, 6.NS.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 2",
    warm_domains=["Place value", "Add", "Money", "Shapes"],
    warm=[
        dict(low=dict(q=f'What is the value of the 6 in 4,629?<p class="big">{SBOX}</p>', a="600", slide="What is the value of the 6 in 4,629? ___"),
             high=dict(q=f'Write two hundred thousand, four hundred five in digits.<p class="big">{BOX}</p>', a="200,405", slide="Write two hundred thousand, four hundred five in digits.")),
        dict(low=dict(q=f'<p class="big">538 + 276 = {SBOX}</p>', a="814", slide="538 + 276 = ___"),
             high=dict(q=f'<p class="big">36,475 + 8,659 = {BOX}</p>', a="45,134", slide="36,475 + 8,659 = ___")),
        dict(low=dict(q=f'1 quarter + 2 dimes + 4 pennies =<p class="big">{SBOX}¢</p>', a="49¢", slide="1 quarter + 2 dimes + 4 pennies = ___¢"),
             high=dict(q=f'A pencil costs 37¢. You pay with 2 quarters. What is your change?<p class="big">{SBOX}¢</p>', a="13¢", slide="A pencil costs 37¢. You pay with 2 quarters. What is your change?")),
        dict(low=dict(q=f'How many edges does a cube have?<p class="big">{SBOX}</p>', a="12", slide="How many edges does a cube have? ___"),
             high=dict(q=f'How many vertices does a square pyramid have?<p class="big">{SBOX}</p>', a="5", slide="How many vertices does a square pyramid have? ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">9, 18, {SBOX}, {SBOX}, {SBOX}</p>', a="27, 36, 45", slide="Count in 9s: 9, 18, ___, ___, ___"),
        dict(q=f'Circle the multiples of 6.{choices(["12", "16", "24", "32", "36"])}', a="12, 24 and 36", slide="Circle the multiples of 6: 12, 16, 24, 32, 36"),
        dict(q=f'Write the first 5 multiples of 4.{lines(1)}', a="4, 8, 12, 16, 20", slide="Write the first 5 multiples of 4."),
    ],
    intro=dict(
        vocab=[("multiple", "a number in a times table: 10 is a multiple of 5"),
               ("common", "shared: in both lists"),
               ("common multiple", "a multiple of both numbers: 10 is a common multiple of 2 and 5")],
        svg=mult_rows([2, 5], count=10, ring=(10, 20)),
        rule="A common multiple is in the times tables of both numbers. List the multiples of each number and look for numbers in both lists.",
        stem="___ is a common multiple of ___ and ___ because it is in both lists.",
    ),
    ido=[
        dict(prompt="Multiples of 4 are shaded. Multiples of 10 are ringed. Find the common multiples.",
             svg=grid100(shade=range(4, 101, 4), ring=range(10, 101, 10), cell=40), a="20, 40, 60, 80 and 100",
             notes="SAY: 'Shaded means a multiple of 4. Ringed means a multiple of 10. I look for numbers that are shaded AND ringed.' Point: 20, 40, 60, 80, 100. ASK: 'Why is 30 not one?' (30 is not in the 4 times table.)"),
        dict(prompt="List the multiples of 3 and 5. Ring the common multiples.", svg=mult_rows([3, 5], count=10, blank_from=0),
             a="3s: 3 to 30. 5s: 5 to 50. In both lists: 15 and 30. (45 is a common multiple too: 3 × 15.)",
             notes="THINK ALOUD: 'Count in 3s along the top row, 5s along the bottom row.' Ring 15 and 30 in both rows. SAY: '15 is a common multiple of 3 and 5 because it is in both lists.'"),
        dict(prompt="Find the first common multiple of 8 and 12. List the greater number first.",
             svg=num_rows([("12s", [12, 24, 36, 48]), ("8s", [8, 16, 24, 32, 40, 48])], ring=(24, 48)), a="24 (the next is 48)",
             notes="SAY: 'Start with the greater number: 12, 24. Is 24 in the 8 times table? Yes: 3 × 8.' So 24 is the first common multiple. Point: listing the bigger number first is quicker."),
    ],
    wedo=[
        dict(prompt="List the multiples of 3 and 7. Ring the common multiples.",
             svg=num_rows([("3s", [None] * 14), ("7s", [None] * 6)], cell=46, fs=22), a="3s: 3 to 42. 7s: 7 to 42. Common multiples: 21 and 42",
             notes="Partner A counts in 3s, partner B counts in 7s. Ring numbers in both lists: 21 and 42. ASK: 'What is 3 × 7?' (21.)"),
        dict(wide=True, prompt="Sort the numbers into the Venn diagram.", svg=venn("Multiples of 2", "Multiples of 9", outside=["4, 9, 14, 18, 27, 36, 40, 45"], write=True, gap=0.105),
             a="Multiples of 2 only: 4, 14, 40. Both: 18, 36. Multiples of 9 only: 9, 27, 45",
             notes="ASK for each number: 'Is it even? Is it in the 9 times table?' Both: the middle. SAY: 'The middle holds the common multiples.'"),
        dict(prompt="Joud says the first common multiple of 6 and 10 is 60, because 6 × 10 = 60. Is Joud right?",
             svg=says_t("Joud", "6 × 10 = 60, so 60 is the first common multiple.", w=460, fs=22),
             work=yes_no() + f'<p class="frame">The first common multiple is {BOX}</p>', a="No. 60 is a common multiple, but 30 comes first (6 × 5 and 10 × 3)",
             notes="List 10s: 10, 20, 30. ASK: 'Is 30 in the 6 times table?' (Yes.) SAY: 'Multiplying the numbers gives a common multiple, but not always the first one.'"),
        dict(prompt="Bus A leaves school every 10 minutes. Bus B leaves every 15 minutes. Both leave at 8:00. When do they next leave together?",
             work=S("Bus A: 8:00, 8:10, □, □", "Bus B: 8:00, 8:15, □") + f'<p class="frame">Together at {BOX}</p>', a="8:30 (30 is the first common multiple of 10 and 15)",
             notes="List the times for each bus. ASK: 'Which time is in both lists?' (8:30.) SAY: '30 minutes is a common multiple of 10 and 15.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the common multiples of 5 and 10.", work=choices(["5", "10", "15", "20", "25", "30"]), a="10, 20 and 30"),
        dict(stars=1, prompt="Complete the lists. Ring the common multiples.", svg=mult_rows([3, 9], count=10, blank_from=1), a="3s: 3 to 30. 9s: 9 to 90. In both lists: 9, 18 and 27. (The other 9s, 36 to 90, are common multiples too.)"),
        dict(stars=1, prompt="Is 36 a common multiple of 4 and 9?", work=yes_no() + f'<p class="frame">4 × {SBOX} = 36 and 9 × {SBOX} = 36</p>', a="Yes: 4 × 9 = 36 and 9 × 4 = 36"),
        dict(stars=2, prompt="Find the first three common multiples of 2 and 7.", work=LIST("2s:", 34) + LIST("7s:", 34) + f'<p class="frame">{BOX}, {BOX}, {BOX}</p>', a="14, 28, 42"),
        dict(stars=2, prompt="Shade the multiples of 6. Ring the multiples of 9. Write the common multiples.", svg=grid100(upto=60, write=True, cell=40),
             work=f'<p class="frame">{BOX}, {BOX}, {BOX}</p>', a="18, 36 and 54"),
        dict(stars=2, prompt="Find the first common multiple.", work=S("9 and 12: □", "4 and 14: □"), a="36 · 28"),
        dict(stars=3, prompt="Noor swims every 3 days. Ali swims every 10 days. They both swim on March 1. When do they next swim on the same day?",
             work=lines(2) + f'<p class="frame">March {BOX}</p>', a="March 31 (30 is the first common multiple of 3 and 10)"),
        dict(stars=3, prompt="Find a common multiple of 5 and 9 between 60 and 100.", work=lines(2) + f'<p class="big">{BOX}</p>', a="90 (45 is too small, 135 is too big)"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Write the first three common multiples of 3 and 6.", a="6, 12, 18"),
        dict(wide=True, work=yes_no() + lines(1), prompt="Yusuf says the first common multiple of 8 and 10 is 80. Is Yusuf right? Explain.", a="No. 40 is the first common multiple (8 × 5 and 10 × 4)"),
    ],
)

# ---------- Guide D (Y5 Aut B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 2 · Common multiples"
L["guide_url"] = "https://drive.google.com/file/d/1f7i8-ZweNf44ekGCXHyyoe7tw7sIj20i/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A common multiple is a number in the times tables of both numbers; list the multiples of each and find the numbers in both lists: “___ is a common multiple of ___ and ___ because it is in both lists.”</p>
<div class="dnm"><b>Do not miss:</b> multiplying the two numbers gives a common multiple, but not always the first one. 6 × 10 = 60, but 30 comes first.</div>
<h4>Key model</h4><p>Two rows of multiples with the common ones ringed. A hundred square with one set shaded and the other ringed.</p>
<h4>Avoid</h4><p>“Least common multiple” (LCM) as a formal term: it comes in Grade 6 (6.NS.B.4). Say “the first common multiple”. Mixing up multiples and factors.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add, money, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 9s: 27, 36, 45.</li><li>Spot multiples of 6: 12, 24, 36.</li><li>List multiples of 4: 4, 8, 12, 16, 20.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in steps is not secure, use a multiplication chart and read down the column.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = a number in a times table</li><li><b>common</b> = shared, in both</li><li><b>common multiple</b> = a multiple of both numbers</li></ul>
<h4>Teacher words</h4><ul><li>“Is it in the 3 times table? Is it in the 5 times table?”</li><li>“Which numbers are in both lists?”</li><li>“Start with the greater number.”</li></ul>
<h4>Routine</h4><p>List the multiples of each number, ring the numbers in both lists, check each with a multiplication fact.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hundred square: multiples of 4 shaded, multiples of 10 ringed.</li><li>Lists of 3s and 5s: 15 and 30.</li><li>8 and 12: list the greater number first.</li></ol>
<h4>Watch for</h4><ul><li><b>Rings numbers in one list only:</b> “It must be in both lists.”</li><li><b>Stops the list too early:</b> “Keep counting until you find one.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A lists one number, partner B the other. Both ring and say the stem.</p>
<h4>Watch for</h4><ul><li><b>Joud's 60:</b> “Is there a smaller one? List the 10s.”</li><li><b>Venn: 18 in one circle only:</b> “Is 18 even? Is it in the 9 times table?”</li></ul>
<h4>If stuck</h4><p>A multiplication chart: read down the two columns and find the same number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred squares and multiplication charts (read down the columns) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: listing multiples and ringing common ones. Leave the ★★★ problems until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 and 6: 6, 12, 18. Shows: finds common multiples.</li><li>Yusuf's 80 for 8 and 10 is wrong: 40. Shows: finds the first common multiple.</li></ul>
<h4>Show call</h4><p>“Joud says every common multiple of 4 and 6 is a multiple of 12. True or false?” (True: 12, 24, 36 ...)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a common multiple of ___ and ___ because it is in both lists.”</p><h4>Support</h4><p>Hundred square, multiplication chart, colored pencils.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins, a cube and a place value chart ready.")
L["learn_guide"] = _gd(point="A common multiple is in both times tables.",
                       ell="Pre-teach 3 words: multiple, common, common multiple. Gesture “common” by linking two fingers.",
                       student="“10 is a common multiple of 2 and 5 because it is in both lists.” Rehearse: choral, partner, alone.",
                       tier2="Two colors: one for each list. Multiplication chart for counting on.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 9s.", say="“Add 9 each time.”",
        ell="Choral count in 9s.", tier2="Multiplication chart: read down the 9s column.",
        watch="Writing 26. Response: “18 + 9 is 27.”"),
    _gd(point="Recognize multiples of 6.", say="“Is it in the 6 times table?”",
        ell="Frame: “___ is a multiple of 6.”", tier2="Multiplication chart: 6s column.",
        watch="Circling 16. Response: “6 × 2 = 12, 6 × 3 = 18. 16 is not there.”",
        stuck="Gate: if multiples are not secure, count in steps on a number line first."),
    _gd(point="List multiples.", say="“4 × 1, 4 × 2 ...”",
        ell="Frame: “The multiples of 4 are ___.”", tier2="Number line jumps of 4.",
        watch="Writing 1, 2, 4. Response: “Multiples are in the 4 times table.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Shaded AND ringed.", say="“Which numbers are in both?”",
        student="“20 is a common multiple of 4 and 10.”",
        ell="Point to a shaded, ringed number. Frame: “___ is shaded and ringed.”", tier2="Color each set on a hundred square.",
        steps="1. Find the shaded numbers. 2. Find the ringed numbers. 3. Write the numbers that are both.",
        watch="Writing 30. Response: “Is 30 shaded?”"),
    _gd(point="Two lists, ring the common ones.", say="“Count in 3s. Count in 5s.”",
        student="“15 is a common multiple of 3 and 5 because it is in both lists.”",
        ell="Choral count in 3s, then 5s.", tier2="Multiplication chart: 3s and 5s columns.",
        steps="1. List the 3s. 2. List the 5s. 3. Ring numbers in both: 15, 30.",
        watch="Ringing 5. Response: “Is 5 in the 3 times table?”"),
    _gd(point="Start with the greater number.", say="“Is 24 in the 8 times table?”",
        student="“24 is the first common multiple of 8 and 12.”",
        ell="Frame: “___ is in the 8 times table.”", tier2="Multiplication chart: 8s column.",
        steps="1. List 12s: 12, 24. 2. Check each in the 8s. 3. 24 = 3 × 8.",
        watch="Saying 96 (8 × 12). Response: “Is there a smaller one?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Lists of 3s and 7s.", say="“Partner A: 3s. Partner B: 7s.”", student="“21 and 42 are common multiples of 3 and 7.”",
        ell="Partners count aloud in turns.", tier2="Multiplication chart.",
        watch="Stopping before 21. Response: “Keep counting until both lists meet.”"),
    _gd(point="Sort with a Venn diagram.", say="“Is it even? Is it in the 9 times table?”", student="“18 goes in the middle because it is a multiple of 2 and 9.”",
        ell="Frame: “___ goes in the middle because ___.”", tier2="Two yes or no questions for each number.",
        watch="Putting 9 in the 2s circle. Response: “Is 9 even?”"),
    _gd(point="The first common multiple (Joud).", say="“Is there a smaller one?”", student="“Joud is wrong. 30 comes first.”",
        ell="Frame: “The first common multiple is ___.”", tier2="List 10s: 10, 20, 30.",
        watch="Agreeing with 60. Response: “Is 30 in the 6 times table?”"),
    _gd(point="Common multiple in a time story.", say="“Which time is in both lists?”", student="“They leave together at 8:30.”",
        ell="Key words: every, together. Frame: “They leave together at ___.”", tier2="A clock to count on in 10s and 15s.",
        watch="Writing 9:50 (adding 10 and 15). Response: “List each bus's times.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Spot common multiples.",
        steps="1. Is it in the 5s? 2. Is it in the 10s? 3. Circle if both.",
        tell="“Both tables, then circle.”", ell="Frame: “___ is in both tables.”",
        tier2="Multiplication chart: 5s and 10s columns.", watch="Circling 15. Response: “Is 15 in the 10s?”"),
    _gd(point="Complete two lists.",
        steps="1. Count on in 3s. 2. Count on in 9s. 3. Ring numbers in both.",
        tell="“Keep the same step each time.”", ell="Choral count in 9s.",
        tier2="Multiplication chart: 9s column.", watch="Ringing 6. Response: “Is 6 in the 9s?”"),
    _gd(point="Check with facts.",
        steps="1. 4 × 9 = 36. 2. 9 × 4 = 36. 3. Both: yes.",
        tell="“Find a fact for each number.”", ell="Frame: “36 is a multiple of 4 because ___.”",
        tier2="Multiplication chart.", watch="Saying no for 9. Response: “9 × 4 = 36.”"),
    _gd(point="★★ First three common multiples.",
        steps="1. List 7s: 7, 14, 21, 28, 35, 42. 2. Which are even? 3. 14, 28, 42.",
        tell="“List the greater number and check each.”", ell="Frame: “The first three are ___.”",
        tier2="Even numbers are multiples of 2.", watch="Writing 7, 14, 21. Response: “Is 7 even?”"),
    _gd(point="★★ Hundred square to 60.",
        steps="1. Shade 6, 12, 18 ... 2. Ring 9, 18, 27 ... 3. Write shaded and ringed: 18, 36, 54.",
        tell="“Shaded AND ringed.”", ell="Frame: “___ is a common multiple of 6 and 9.”",
        tier2="Two colors.", watch="Writing 54 only. Response: “Look for every one up to 60.”"),
    _gd(point="★★ First common multiple.",
        steps="1. List the greater number. 2. Check each in the other table. 3. Stop at the first.",
        tell="“Start with the greater number.”", ell="Frame: “The first common multiple of ___ and ___ is ___.”",
        tier2="Multiplication chart.", watch="Writing 108 (9 × 12). Response: “Is there a smaller one?”"),
    _gd(point="★★★ Common multiple of days.", student="“30 days after March 1 is March 31.”",
        steps="1. List 10s: 10, 20, 30. 2. Check in 3s: 30. 3. 1 + 30 = March 31.",
        tell="“How many days until both swim?”", ell="Key words: every, same day. Frame: “They both swim on ___.”",
        tier2="A March calendar to mark days.", watch="Writing March 30. Response: “Count on 30 days from March 1.”",
        reveals="Applies common multiples to a story."),
    _gd(point="★★★ Common multiple in a range.", student="“90 is a common multiple of 5 and 9.”",
        steps="1. List 9s from 63: 63, 72, 81, 90, 99. 2. Which ends in 0 or 5? 90.",
        tell="“Which multiples of 9 are also multiples of 5?”", ell="Frame: “___ is between 60 and 100.”",
        tier2="Multiplication chart.", watch="Writing 45. Response: “Is 45 between 60 and 100?”",
        reveals="Combines conditions."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find common multiples.", ell="Read the prompt aloud. Frame: “The common multiples are ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 3, 6, 9. Response: “Is 3 in the 6s?”",
        reveals="Finds common multiples: 6, 12, 18."),
    _gd(point="The first common multiple.", ell="Frame: “Yusuf is ___ because ___.”",
        tier2="Allow a hundred square.", watch="Agreeing with 80. Response: “List the 10s and check.”",
        reveals="Finds the first common multiple: 40."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (no US
# money in the warm-up), test formats (true or false, multiple choice), grid paper beside the multi-step problems.
from defs._yb25 import up, mc, tf_rows
from defs._yb18 import nc
L["youdo"][2] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("36 is a common multiple of 4 and 9.", "20 is a common multiple of 4 and 6.", "30 is a common multiple of 3 and 5."),
                     a="True (4 × 9, 9 × 4), False (20 is not in the 6 times table), True (3 × 10, 5 × 6)",
                     guide=_gd(point="★ A common multiple is in BOTH times tables.",
                               steps="1. Is it in the first times table? 2. Is it in the second times table? 3. Both: True. Only one: False.",
                               tell="“Check both times tables. One is not enough.”", ell="Frame: “___ is a common multiple because ___ × ___ = ___ and ___ × ___ = ___.”",
                               tier2="Multiplication chart: read down the two columns and look for the number in both.",
                               watch="Circling True for 20 because 4 × 5 = 20. Response: “Is 20 in the 6 times table too? 6, 12, 18, 24.”"))
L["youdo"][5] = dict(stars=2, prompt="Find the first common multiple of 9 and 12. Circle it.", work=mc(["108", "36", "18", "3"]), a="b) 36",
                     guide=_gd(point="★★ Multiple choice: list the multiples of 12 and stop at the first one in the 9 times table: 36.",
                               steps="1. 12, 24, 36. 2. Is 24 a multiple of 9? No. 3. Is 36? Yes: 9 × 4. 4. Circle b) 36.",
                               tell="“The FIRST common multiple is the smallest one. 9 × 12 = 108 is not the first.”",
                               ell="Read the choices aloud. Frame: “36 is in the 9s and the 12s.”",
                               tier2="Two rows of multiples on squared paper. Ring the first match.",
                               watch="Circling 108 (9 × 12). Response: “108 works, but is there a smaller one?”"))
L["wedo"][1]["svg"] = nc(venn("Multiples of 2", "Multiples of 9", w=600, h=210, fs=30, gap=0.1))
L["wedo"][1]["prompt"] = "Sort the numbers into the Venn diagram: 4, 9, 14, 18, 27, 36, 40, 45."
L["wedo"][3]["multistep"] = True        # multi-step: grid paper beside them
L["youdo"][6]["multistep"] = True
up(L,
   warm4=[
       dict(q='<p class="big">7 × 9 =</p>', a="63", slide="7 × 9 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Round 638 to the nearest 10.<p class="frame">{BOX}</p>', a="640", slide="Round 638 to the nearest 10.", strand="Place value", when="earlier grade"),
       dict(q='<p class="big">347 + 586 =</p>', a="933", slide="347 + 586 = ___", strand="Add", when="last month", calc=True),
       dict(q=f'How many right angles does a rectangle have?<p class="frame">{BOX}</p>', a="4",
            slide="How many right angles does a rectangle have?", strand="Shapes", when="last term"),
   ],
   student_intro="In this lesson we will find common multiples. A common multiple is in both times tables.",
   strands=["multiply facts", "place value", "add", "shapes"],
   tier2="Read each box aloud. Allow a multiplication chart, grid paper and a paper rectangle to check the corners.",
   learn_intro="In this part we learn 3 words: multiple, common and common multiple.",
   prereq=["In this problem we continue the 9 times table.", "In this problem we circle the multiples of 6.",
           "In this problem we write the first 5 multiples of 4."],
   ido=["In this problem we find common multiples on a hundred square.", "In this problem we ring the common multiples of 3 and 5.",
        "In this problem we find the first common multiple of 8 and 12."],
   wedo=["In this problem we ring the common multiples of 3 and 7.", "In this problem we sort numbers into a Venn diagram.",
         "In this problem we check what Joud says.", "In this problem we find when 2 buses leave together."],
   youdo=["In this problem we circle the common multiples of 5 and 10.", "In this problem we ring the common multiples of 3 and 9.",
          "In this problem we decide true or false.", "In this problem we find 3 common multiples of 2 and 7.",
          "In this problem we shade and ring multiples on a hundred square.", "In this problem we choose the first common multiple.",
          "In this problem we find when Noor and Ali swim together.", "In this problem we find a common multiple between 60 and 100."],
   exit=["In this problem we write 3 common multiples of 3 and 6.", "In this problem we check what Yusuf says."])
from defs._yb25 import boxes
L["prereq"][0]["q"] = f'Count in 9s.<p class="frame">9, 18, {BOX},</p><p class="frame">{BOX}, {BOX}</p>'
L["prereq"][2]["q"] = "Write the first 5 multiples of 4." + boxes(5, per=2, sep=", ")


# ---- 27 Nov (QA qw7): tools pre-loaded on every problem (there were none), Visual / concrete support card on every
# problem, warm-up wording and tools. The notes here are plain _gd strings, so the tools row and the card are added around them.
def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


HM = lambda n, last=100: {"k": "hundred", "multiples": n, "window": [1, last]}
MC = lambda a, b=None: {"k": "multchart", "col": a, **({"row": b} if b else {})}
NLJ = lambda step, to: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all",
                        "jumps": [[k, k + step, f"+{step}"] for k in range(0, to, step)]}


def _cm(a, b, upto, common, say=None):
    c = ", ".join(str(x) for x in common)
    return _sup([f"Make towers of {a} cubes in one color and towers of {b} cubes in another color.",
                 f"Lay each color end to end in its own row. Count on: {a}, {2 * a}, ... and {b}, {2 * b}, ...",
                 f"Where both rows reach the same number: {c}."],
                [f"Hundred square: shade the multiples of {a}.", f"Ring the multiples of {b}.", f"Shaded and ringed: {c}."],
                say or f"“A common multiple is in both times tables, so both rows reach it.”",
                [HM(a, upto), NLJ(b, upto)])


SUP = {
    "prereq": [
        _sup(["Make towers of 9 cubes.", "Add 1 tower at a time: 9, 18, 27, 36, 45."], ["Number line: jumps of 9 from 0 to 45."],
             "“Each multiple of 9 is 9 more.”", [NLJ(9, 45), MC(9)]),
        _sup(["Make towers of 6 cubes: 6, 12, 18, 24, 30, 36.", "Is there a total of 16? No. 32? No."], ["Hundred square: shade the multiples of 6 to 36.", "Circle the shaded numbers in the list."],
             "“A multiple of 6 is in the 6 times table.”", [HM(6, 40), MC(6)]),
        _sup(["Make 5 towers of 4 cubes.", "Add them on one at a time: 4, 8, 12, 16, 20."], ["Number line: 5 jumps of 4 from 0."],
             "“The multiples of 4: 4 × 1, 4 × 2, 4 × 3 ...”", [NLJ(4, 20), MC(4)]),
    ],
    "ido": [_cm(4, 10, 100, [20, 40, 60, 80, 100]), _cm(3, 5, 30, [15, 30]),
            _cm(12, 8, 48, [24, 48], "“Count in the greater number, 12s, and check each in the 8s. 24 is first.”")],
    "wedo": [_cm(3, 7, 42, [21, 42]),
             _sup(["Write each number on a card: 4, 9, 14, 18, 27, 36, 40, 45.", "Make 2 hoops that overlap: multiples of 2, multiples of 9.",
                   "Ask 2 questions for each card: Is it even? Is it in the 9s? Both: the middle."],
                  ["Hundred square: shade the even numbers, ring the multiples of 9.", "Shaded and ringed go in the middle: 18, 36."],
                  "“The middle of the Venn diagram holds the common multiples.”", [HM(9, 50), MC(2), MC(9)]),
             _cm(10, 6, 60, [30, 60], "“6 × 10 = 60 is a common multiple, but 30 comes first.”"),
             _sup(["Set a clock to 8:00.", "Bus A: move the minute hand 10 minutes at a time. Bus B: 15 at a time.", "Both land on 8:30 first."],
                  ["Time line from 8:00 to 9:00: mark jumps of 10 above, jumps of 15 below.", "The first mark on both: 8:30."],
                  "“30 minutes is in the 10s and the 15s.”", [{"k": "clock", "time": "8:00", "to": "8:30"}, NLJ(15, 60), NLJ(10, 60)])],
    "youdo": [_cm(5, 10, 30, [10, 20, 30]), _cm(3, 9, 30, [9, 18, 27]),
              _sup(["Make towers: 4 cubes 9 times, 9 cubes 4 times: both 36.", "Towers of 4 to 20 and of 6: 20 is not in the 6s.", "Towers of 3 and 5: both reach 30."],
                   ["Hundred square: shade the multiples of 4, ring the multiples of 9: is 36 both?", "Do the same for each row."],
                   "“True only when the number is in both times tables.”", [MC(4, 9), MC(6), HM(4, 40)]),
              _cm(7, 2, 42, [14, 28, 42], "“Count in 7s, the greater number. The even ones are in the 2s too.”"),
              _cm(6, 9, 60, [18, 36, 54]),
              _cm(12, 9, 36, [36], "“Count in 12s: 12, 24, 36. 36 is the first in the 9s. 108 is not the first.”"),
              _sup(["Use a March calendar. Put a red counter every 3 days from March 1: 1, 4, 7 ...", "Put a blue counter every 10 days: 1, 11, 21, 31.", "The first day with both: March 31."],
                   ["Number line 0 to 30: jumps of 3 above, jumps of 10 below. They meet at 30.", "30 days after March 1 is March 31."],
                   "“They meet after 30 days: 30 is in the 3s and the 10s.”", [{"k": "calendar", "month": "March", "highlight": [1, 31]}, NLJ(10, 30), NLJ(3, 30)]),
              _sup(["Make towers of 9: 9, 18, ... 63, 72, 81, 90, 99.", "Which total also ends in 0 or 5? 90."],
                   ["Hundred square: shade the multiples of 9 from 60 to 100.", "Ring the multiples of 5. Shaded and ringed: 90."],
                   "“90 is 9 × 10 and 5 × 18.”", [HM(9, 100), MC(9)])],
    "exit": [_cm(6, 3, 18, [6, 12, 18]), _cm(10, 8, 80, [40, 80], "“List the 10s: 10, 20, 30, 40. 40 is in the 8s, so 40 is first, not 80.”")],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec])
    for p, sp in zip(L[sec], lst):
        p["guide"] = _gd(tools=sp["tools"]) + p["guide"] + _gd(support=sp)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 9.", steps=["Find 7 × 10 = 70.", "Take away 1 seven: 70 − 7.", "Write 63."],
        point="7 × 9 is 7 groups of 9. 7 tens are 70, and each group is 1 less than 10, so 70 − 7 = 63.", ell="Frame: “7 groups of 9 is 63.”",
        tier2="Read the chart down the 9 column to row 7.", watch="Writing 56 or 72. Response: “7 tens, then take 7.”",
        tools=[MC(9, 7)],
        support=_sup(["Make 7 rows of 9 counters.", "Add 1 counter to each row: 70. Take the 7 back: 63."], ["Draw a 7 by 9 array. Count in 9s."],
                     "“9 is 1 less than 10, so 7 × 9 is 7 less than 70.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we round 638 to the nearest 10.", steps=["Find the tens before and after: 630 and 640.", "The middle is 635. 638 is past it.", "Write 640."],
        point="638 is between 630 and 640. It is closer to 640, so it rounds to 640.", ell="Frame: “638 is closer to 640.”",
        tier2="Count the steps on a number line: 8 back to 630, 2 on to 640.", watch="Writing 630 or 600. Response: “Nearest ten: 630 or 640?”",
        tools=[{"k": "numberline", "from": 630, "to": 640, "step": 1, "labels": "all", "marks": [638]}],
        support=_sup(["Build 638 with base 10.", "2 more ones make 640. 8 ones back make 630."], ["Number line 630 to 640. Mark 635 and 638."],
                     "“Closer to 640, so 638 rounds to 640.”", [{"k": "numberline", "from": 630, "to": 640, "step": 1, "labels": "all", "marks": [635, 638]}])),
    _gd(intro="In this box we add 347 + 586.", steps=["Ones: 7 + 6 = 13. Write 3, exchange 1 ten.", "Tens: 4 + 8 + 1 = 13. Write 3, exchange 1 hundred.", "Hundreds: 3 + 5 + 1 = 9. Write 933."],
        point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange when a place has 10 or more.", ell="Frame: “347 + 586 = 933.”",
        tier2="Base 10 on a place value chart.", watch="Writing 8,133. Response: “Only 1 digit in each place. Exchange.”",
        tools=[{"k": "column", "op": "+", "a": 347, "b": 586}],
        support=_sup(["Build 347 and 586 with base 10.", "13 ones: swap 10 for 1 ten.", "13 tens: swap 10 for 1 hundred. Count: 933."],
                     ["Number line: 347, jump 500 to 847, jump 80 to 927, jump 6 to 933."], "“10 ones make 1 ten. 10 tens make 1 hundred.”",
                     [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347},
                      {"k": "numberline", "from": 300, "to": 950, "step": 50, "open": True, "jumps": [[347, 847, "+500"], [847, 927, "+80"], [927, 933, "+6"]]}])),
    _gd(intro="In this box we count the right angles in a rectangle.", steps=["Find each corner.", "Check it with a square corner card.", "4 right angles. Write 4."],
        point="A rectangle has 4 corners and every corner is a square corner, a right angle.", ell="Frame: “A rectangle has 4 right angles.”",
        tier2="Hold a paper corner on each corner of a paper rectangle.", watch="Writing 2. Response: “Check all 4 corners.”",
        tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}],
        support=_sup(["Take a paper rectangle and a square corner card.", "Fit the card in each corner: it fits 4 times."], ["Draw a rectangle. Mark each corner with a small square."],
                     "“Every corner of a rectangle is a right angle.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 7}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "numberline", "from": 630, "to": 640, "step": 1, "labels": "all", "marks": [638]}, {"k": "pvchart", "digits": 638}],
        [{"k": "column", "op": "+", "a": 347, "b": 586}, {"k": "base10", "a": 347, "b": 586, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "geoboard", "size": 5}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 45, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"], [36, 45, "+9"]]}, {"k": "multchart", "col": 9}, {"k": "hundred", "end": 100, "shade": [0, 9, 18, 27, 36, 45], "window": [1, 50]}],
        [{"k": "hundred", "multiples": 6, "window": [1, 40]}, {"k": "multchart", "col": 6}, {"k": "countingstick", "step": 6}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}, {"k": "multchart", "col": 4}, {"k": "hundred", "end": 100, "shade": [0, 4, 8, 12, 16, 20], "window": [1, 20]}],
    ],
    "ido": [
        [{"k": "hundred", "multiples": 4, "window": [1, 100]}, {"k": "multchart", "col": 4}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}],
        [{"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "hundred", "multiples": 12, "window": [1, 48]}, {"k": "multchart", "col": 12}, {"k": "numberline", "from": 0, "to": 48, "step": 8, "labels": "all", "jumps": [[0, 8, "+8"], [8, 16, "+8"], [16, 24, "+8"], [24, 32, "+8"], [32, 40, "+8"], [40, 48, "+8"]]}],
    ],
    "wedo": [
        [{"k": "hundred", "multiples": 3, "window": [1, 42]}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 42, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"], [35, 42, "+7"]]}],
        [{"k": "hundred", "multiples": 9, "window": [1, 50]}, {"k": "multchart", "col": 2}, {"k": "countingstick", "step": 9}],
        [{"k": "hundred", "multiples": 10, "window": [1, 60]}, {"k": "multchart", "col": 10}, {"k": "array", "rows": 10, "cols": 6, "showTotal": True}],
        [{"k": "clock", "time": "8:00", "to": "8:30"}, {"k": "hundred", "end": 100, "shade": [0, 15, 30, 45, 60], "window": [1, 60]}, {"k": "numberline", "from": 0, "to": 60, "step": 15, "labels": "all", "jumps": [[0, 15, "+15"], [15, 30, "+15"], [30, 45, "+15"], [45, 60, "+15"]]}],
    ],
    "youdo": [
        [{"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "multchart", "col": 5}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 30, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"]]}],
        [{"k": "multchart", "col": 4, "row": 9}, {"k": "hundred", "multiples": 4, "window": [1, 40]}, {"k": "countingstick", "step": 4}],
        [{"k": "hundred", "multiples": 7, "window": [1, 42]}, {"k": "multchart", "col": 7}, {"k": "numberline", "from": 0, "to": 42, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"], [20, 22, "+2"], [22, 24, "+2"], [24, 26, "+2"], [26, 28, "+2"], [28, 30, "+2"], [30, 32, "+2"], [32, 34, "+2"], [34, 36, "+2"], [36, 38, "+2"], [38, 40, "+2"], [40, 42, "+2"]]}],
        [{"k": "hundred", "multiples": 6, "window": [1, 60]}, {"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 60, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"], [36, 45, "+9"], [45, 54, "+9"], [54, 63, "+9"]]}],
        [{"k": "hundred", "multiples": 12, "window": [1, 36]}, {"k": "multchart", "col": 12}, {"k": "numberline", "from": 0, "to": 36, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"]]}],
        [{"k": "calendar", "month": "March", "highlight": [1, 31]}, {"k": "hundred", "end": 100, "shade": [0, 10, 20, 30], "window": [1, 30]}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "hundred", "multiples": 9, "window": [1, 100]}, {"k": "multchart", "col": 9}, {"k": "countingstick", "step": 9}],
    ],
    "exit": [
        [{"k": "hundred", "multiples": 6, "window": [1, 18]}, {"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"]]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 80]}, {"k": "multchart", "col": 10}, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": "all", "jumps": [[0, 8, "+8"], [8, 16, "+8"], [16, 24, "+8"], [24, 32, "+8"], [32, 40, "+8"], [40, 48, "+8"], [48, 56, "+8"], [56, 64, "+8"], [64, 72, "+8"], [72, 80, "+8"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "pvchart", "digits": 638}, {"k": "numberline", "from": 630, "to": 640, "step": 1, "labels": "all", "marks": [635, 638]}),
        ([{"k": "base10", "a": 347, "b": 586, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347}], {"k": "numberline", "from": 300, "to": 950, "step": 50, "open": True, "jumps": [[347, 847, "+500"], [847, 927, "+80"], [927, 933, "+6"]]}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, [{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}]),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 45, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"], [36, 45, "+9"]]}, {"k": "numberline", "from": 0, "to": 45, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"], [18, 27, "+9"], [27, 36, "+9"], [36, 45, "+9"]]}),
        ({"k": "hundred", "multiples": 6, "window": [1, 40]}, {"k": "hundred", "multiples": 6, "window": [1, 40]}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}, {"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}),
    ],
    "ido": [
        ({"k": "hundred", "multiples": 4, "window": [1, 100]}, {"k": "hundred", "multiples": 4, "window": [1, 100]}),
        ({"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "hundred", "multiples": 3, "window": [1, 30]}),
        ({"k": "hundred", "multiples": 12, "window": [1, 48]}, {"k": "hundred", "multiples": 12, "window": [1, 48]}),
    ],
    "wedo": [
        ({"k": "hundred", "multiples": 3, "window": [1, 42]}, {"k": "hundred", "multiples": 3, "window": [1, 42]}),
        ({"k": "hundred", "multiples": 9, "window": [1, 50]}, {"k": "hundred", "multiples": 9, "window": [1, 50]}),
        ({"k": "array", "rows": 10, "cols": 6, "showTotal": True}, {"k": "hundred", "multiples": 10, "window": [1, 60]}),
        ({"k": "clock", "time": "8:00", "to": "8:30"}, [{"k": "timeline", "start": "8:00", "end": "8:30", "ticks": 5}, {"k": "clock", "time": "8:00", "to": "8:30"}]),
    ],
    "youdo": [
        ({"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "hundred", "multiples": 5, "window": [1, 30]}),
        ({"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "hundred", "multiples": 3, "window": [1, 30]}),
        ({"k": "multchart", "col": 4, "row": 9}, {"k": "hundred", "multiples": 4, "window": [1, 40]}),
        ({"k": "hundred", "multiples": 7, "window": [1, 42]}, {"k": "hundred", "multiples": 7, "window": [1, 42]}),
        ({"k": "hundred", "multiples": 6, "window": [1, 60]}, {"k": "hundred", "multiples": 6, "window": [1, 60]}),
        ({"k": "hundred", "multiples": 12, "window": [1, 36]}, {"k": "hundred", "multiples": 12, "window": [1, 36]}),
        ({"k": "calendar", "month": "March", "highlight": [1, 31]}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}),
        ({"k": "hundred", "multiples": 9, "window": [1, 100]}, {"k": "hundred", "multiples": 9, "window": [1, 100]}),
    ],
    "exit": [
        ({"k": "hundred", "multiples": 6, "window": [1, 18]}, {"k": "hundred", "multiples": 6, "window": [1, 18]}),
        ({"k": "hundred", "multiples": 10, "window": [1, 80]}, {"k": "hundred", "multiples": 10, "window": [1, 80]}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Common multiples and the least common multiple are Grade 6 (6.NS.B.4); multiples (4.OA.B.4) are taught in Multiples."
