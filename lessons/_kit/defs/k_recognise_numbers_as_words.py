"""Kindergarten · Recognise numbers as words (0 to 10). K W02.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 5 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A numeral and a number word name the same number: dots, numeral, word in one
column (the grid). Children match words to numerals, write the numeral for a word, draw or circle that many. They
are not asked to spell or write the words. Pictures are our own: ten frame grids, word cards, matching cards with dots
to join, scattered cubes.
Test formats practised: count a set and WRITE the numeral (CCSS test K.CC.A.3), match, circle 1 of 3, True / False.
K rules: at most 2 frame lines a problem, 4-page sheet. Year build yb76."""
from defs._yb76_k import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, choices, TRK, NT, TF_T, tfn, wshapes,
                          group, match, wgrid, wcards, cubes, TOW)

TEN = lambda n, cell=56, **k: nc(tfn(n, cell=cell, **k))
EMPTY = lambda: tfn(0, cell=64, frames=1, write=True)
WORD = lambda w: nc(wcards([w], w=200, h=84, fs=46))

WARM4 = [
    Wm(wq("Count the cubes.", cubes(3), "{B}"), "3", "Count the cubes.", "Counting", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("circle", "square", "tri")), "the triangle (on the right)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("Write the missing number.", TRK([6, 7, None, 9])), "8", "6, 7, ___, 9", "Number order", "last week"),
    Wm(wq("Circle the <b>bigger</b> number.", None) + choices([10, 6]), "10", "Circle the bigger number: 10 or 6.", "Compare", "last month"),
]

L = dict(
    id="K_Recognise_numbers_as_words", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "numbertrack", "cube"],
    grade="Kindergarten",
    title="Recognise numbers as words",
    ican="I can match numbers to their words, zero to ten.",
    ccss="K.CC.A.3, 2.NBT.A.3",
    wrm="WRM Year 1 · Autumn Block 1 · Step 5",
    prereq=[
        dict(q=wq("Count the counters. Write the number.", TEN(6, cell=44), "{B}"), a="6", slide="Count the counters. Write the number."),
        dict(q=wq("Circle 9.", None) + choices([6, 9, 3]), a="9", slide="Circle the number 9."),
        dict(q=wq("Count the apples. Write the number.", nc(group("apple", 4, s=46, per=4)), "{B}"), a="4", slide="How many apples?"),
    ],
    intro=dict(
        vocab=[("numeral", "a number symbol: 5"), ("word", "the number in letters: five"), ("zero", "none: 0")],
        svg=wgrid([0, 1, 2, 3, 4, 5], cw=150),
        rule="5 and five are the same number. Count the dots, read the numeral, read the word.",
        stem="The numeral for ___ is ___. The word for ___ is ___.",
    ),
    ido=[
        dict(prompt="Match the numerals to the words.", svg=match(["3", "1", "5"], ["five", "three", "one"]), a="3: three · 1: one · 5: five",
             notes="Read each word: “three” starts with t-h. Find 3. Draw a line from dot to dot."),
        dict(prompt="Count the counters. Circle the word.", svg=TEN(4, cell=60), work=choices(["four", "five", "six"]), a="four",
             notes="Count: 4. Which word says four? four and five both start with f: look at the next letter."),
    ],
    wedo=[
        dict(prompt="Match the numerals to the words.", svg=match(["2", "8", "6"], ["six", "two", "eight"]), a="2: two · 8: eight · 6: six"),
        dict(prompt="Write the numeral for each word.", work=frs("seven {B}", "zero {B}"), a="7 · 0"),
        dict(prompt="Draw nine counters.", svg=EMPTY(), a="9 counters (1 box empty)"),
        dict(prompt="Tiny says: “This word is four.” Circle True or False.", svg=WORD("five"), work=TF, a="False. The word is five."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numeral for each word.", work=frs("one {B}", "ten {B}"), a="1 · 10"),
        dict(stars=1, prompt="Draw two counters.", svg=EMPTY(), a="2 counters"),
        dict(stars=1, prompt="Circle four cubes.", svg=cubes(7), a="Any 4 cubes circled."),
        dict(stars=2, wide=True, prompt="Match the numerals to the words.", svg=match(["4", "9", "0"], ["nine", "zero", "four"]), a="4: four · 9: nine · 0: zero"),
        dict(stars=2, prompt="Count the cubes. Circle the word.", svg=cubes(8, s=64), work=choices(["six", "eight", "three"]), a="eight"),
        dict(stars=2, prompt="Circle the word for 7.", work=choices(["six", "seven", "ten"]), a="seven"),
        dict(stars=3, prompt="Tiny says: “seven is bigger than ten. The word is longer.” Circle True or False.", svg=nc(wcards(["seven", "ten"], w=170)),
             work=TF, a="False. 7 is less than 10. A long word is not a big number."),
        dict(stars=3, prompt="Write the numerals in order.", svg=nc(wcards(["three", "one", "two"], w=150)), work=fr("{B}, {B}, {B}"), a="1, 2, 3"),
    ],
    exit=[
        dict(wide=True, prompt="Write the numeral for each word.", work=frs("eight {B}", "three {B}"), a="8 · 3"),
        dict(wide=True, prompt="Circle the word for 5.", work=choices(["four", "five", "nine"]), a="five"),
    ],
)
L["student_intro"] = "In this lesson we will read number words. We match each word to its numeral."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 5 · Recognise numbers as words"
L["guide_url"] = "https://drive.google.com/file/d/1j8MrRVF3j0ZRddkH2VaJs3ycRfNAIkl6/view"
L["guide"] = guide(
    one="Each numeral 0 to 10 has a number word; dots, numeral and word are 3 names for the same number: “The word for ___ is ___.”",
    dnm="match and read only: children do not spell or write the words. A longer word is not a bigger number (seven, ten).",
    model="The grid: ten frame dots, numeral, word in one column for each number.",
    avoid="Asking children to write the words; look-alike words without a check (four and five, six and seven).",
    strands=["counting (fluency)", "shape (last term)", "number order (last week)", "compare (last month)"],
    checks=["Count 6 counters and write 6.", "Find the numeral 9.", "Count 4 apples and write 4."],
    gate="if children cannot read the numerals 0 to 10, read digit cards first (TA pre-teach).",
    vocab=[("numeral", "a number symbol: 5"), ("word", "the number in letters: five"), ("zero", "none: 0")],
    words=["“Same number, 2 ways.”", "“The numeral for five is 5.”", "“Which word starts with s?”", "“How do you know?”"],
    routine="Count the dots, read the numeral, read the word, say the stem.",
    route=["Build the grid 0 to 5: dots, numeral, word.", "Then 6 to 10.", "Match 3 words to numerals.", "Count, then circle the word.",
           "Write the numeral for a word; draw that many counters.", "Tiny: a long word is not a big number."],
    ido_watch=["<b>Mixes four and five:</b> “Both start with f. Look at the next letter: o or i?”", "<b>Mixes six and seven:</b> “Count the letters: six is short.”"],
    talk="Partner A shows a word card. Partner B finds the numeral and says “The word for ___ is ___.”",
    wedo_watch=["<b>zero: writes nothing:</b> “zero is a number. Write 0.”", "<b>Draws 10 for nine:</b> “Count them: one box stays empty.”"],
    stuck="Put the grid on the table. Find the word in the grid, then read the numeral above it.",
    indep="Check every child's first ★ problem within 2 minutes. The 0 to 10 grid, word cards and counters on every table. Read each question aloud.",
    skip="Protect: write the numeral for a word and match. Leave Tiny's longer word and the order task (★★★) until matching is secure.",
    exits=["8 and 3. Shows: reads a number word and writes the numeral.", "five. Shows: tells look-alike words apart."],
    show="Hold up “six” and “seven”. “Which says 7? How do you know?” (seven: s-e-v.)",
    stems="“The numeral for ___ is ___.” “The word for ___ is ___.”",
    support="A 0 to 10 grid (dots, numeral, word), word cards, digit cards, counters.",
)
finish_warm(L, WARM4, "Touch each cube; trace the triangle; count along the track; show each number with counters.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: numeral, word and zero.",
                      point="The dots, the numeral and the word all show the same number: 5 dots, 5, five.",
                      ell="Point to 5, then to five: “Same number, 2 ways.” Students echo. Say the first sound of each word.",
                      student="“The numeral for five is 5. The word for 5 is five.” Choral, partner, alone.",
                      tier2="Give each child a column of the grid: count the dots, put the numeral card and the word card under it.",
                      watch="Children who read the word by its length. Response: “Count the dots. Which numeral?”")

attach(L, {
    "prereq": [
        N("In this problem we count and write.", "5 in the top row and 1 more: 6. We write the numeral 6.", ["Count the counters.", "Write 6."],
          "Frame: “There are 6 counters.”", "Touch each counter.", "Writing 9 for 6. Response: “6 has a round part at the bottom.”", tools=[TF_T(6)]),
        N("In this problem we find 9.", "9 is the numeral for nine.", ["Look at each number.", "Circle 9."], "Say “nine” and point.", "Trace 9 with a finger.",
          "Circling 6 (turned 9). Response: “9 has the circle at the top.”", stuck="Gate: if this fails, read digit cards 0 to 10 first.", tools=[NT(0, 10)]),
        N("In this problem we count apples.", "4 apples: write 4.", ["Touch each apple.", "Write 4."], "Frame: “There are 4 apples.”", "Real counters.",
          "Writing 5. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 4}]),
    ],
    "ido": [
        N("In this problem we match numerals to words.", "A word names the same number as the numeral: three is 3.",
          ["Read the word “five”.", "Find 5.", "Draw a line dot to dot."], "Say the first sound: “f-f-five”. Students echo.", "Use the grid to check each word.",
          "Matching by position (top to top). Response: “Read the word first. Which numeral?”", say="“The word for 3 is three.”", tools=[NT(0, 10)]),
        N("In this problem we count, then circle the word.", "4 dots is four. four and five both start with f: look at the next letter.",
          ["Count the counters: 4.", "Read the 3 words.", "Circle four."], "Frame: “The word for 4 is four.”", "Point to the word in the grid.",
          "Circling five. Response: “f-o-u-r: four. f-i-v-e: five.”", tools=[TF_T(4)]),
    ],
    "wedo": [
        N("In this problem we match 3 more.", "two is 2, six is 6, eight is 8.", ["Read each word.", "Find the numeral.", "Draw the line."],
          "Partners read the words to each other.", "Use the grid.", "Mixing six and eight. Response: “Count the letters, then check the grid.”", tools=[NT(0, 10)]),
        N("In this problem we write the numeral.", "seven is 7; zero is 0, none.", ["Read “seven”.", "Write 7.", "Read “zero”. Write 0."],
          "Frame: “The numeral for seven is 7.”", "Find each word in the grid.", "Leaving zero blank. Response: “zero is a number: 0.”", tools=[NT(0, 10)]),
        N("In this problem we draw nine.", "nine is 9: a full frame has 10, so 1 box stays empty.", ["Read “nine”.", "Draw 1 counter in each box.", "Stop at 9."],
          "Frame: “I drew nine counters.”", "Put real counters first.", "Drawing 10. Response: “Count as you draw. Stop at 9.”", tools=[TF_T(9)]),
        N("In this problem we check Tiny.", "The card says f-i-v-e: five, not four. False.", ["Read the word.", "Look at the second letter: i.", "Circle False."],
          "Frame: “The word is five.”", "Put the four and five cards side by side.", "Circling True. Response: “four has o-u. Is it there?”", tools=[NT(0, 10)]),
    ],
    "youdo": [
        N("In this problem we write numerals.", "one is 1; ten is 10.", ["Read each word.", "Write the numeral."], "Frame: “The numeral for ten is 10.”",
          "Use the grid.", "Writing 1 for ten. Response: “ten has 2 digits: 1 and 0.”", tell="“Read the word. Find it on the grid.”", tools=[NT(0, 10)]),
        N("In this problem we draw two.", "two is 2: draw 2 counters.", ["Read “two”.", "Draw 2 counters."], "Frame: “I drew two counters.”", "Real counters first.",
          "Drawing 3. Response: “Count as you draw.”", tell="“Count as you draw.”", tools=[TF_T(2)]),
        N("In this problem we circle four cubes.", "four is 4: circle any 4 cubes.", ["Read “four”.", "Touch and count 4 cubes.", "Circle them."],
          "Frame: “I circled four cubes.”", "Touch each cube as you count.", "Circling all 7. Response: “four. Stop at 4.”", tell="“Count 4, then stop.”",
          tools=[{"k": "cube", "n": 4}]),
        N("In this problem we match numerals to words.", "four is 4, nine is 9, zero is 0.", ["Read each word.", "Find the numeral.", "Draw the line."],
          "Frame: “The word for 9 is nine.”", "Use the grid.", "Matching zero to 10. Response: “zero means none: 0.”", tell="“Read the word first.”", tools=[NT(0, 10)]),
        N("In this problem we count cubes and circle the word.", "8 cubes: eight.", ["Count the cubes: 8.", "Read the words.", "Circle eight."],
          "Frame: “The word for 8 is eight.”", "Build 8 cubes.", "Circling six. Response: “Count again. Check the grid.”", tell="“Count first. Then find the word.”",
          tools=[{"k": "cube", "n": 8}]),
        N("In this problem we find the word for 7.", "7 is seven: s-e-v-e-n. six is s-i-x.", ["Read all 3 words.", "Circle seven."], "Frame: “The word for 7 is seven.”",
          "Point to the grid column for 7.", "Circling six (both start with s). Response: “Look at the next letter.”", tell="“Look past the first letter.”", tools=[NT(0, 10)]),
        N("In this problem we check Tiny.", "seven is a longer word, but 7 is less than 10. A long word is not a big number. False.",
          ["Read seven: 7. Read ten: 10.", "Which is bigger? 10.", "Circle False."], "Frame: “10 is bigger than 7.”", "Show 7 and 10 counters side by side.",
          "Circling True. Response: “Count the counters, not the letters.”", tell="“Think about the number, not the word.”", reveals="Knows word length does not show size.",
          tools=[TF_T(10)]),
        N("In this problem we order words.", "one is 1, two is 2, three is 3: 1, 2, 3.", ["Read each word.", "Write each numeral.", "Put them in order: 1, 2, 3."],
          "Frame: “one, two, three.”", "Put numeral cards under the words first.", "Writing 3, 1, 2 (copying the order). Response: “Count: which comes first?”",
          tell="“Smallest first.”", reveals="Reads words and orders numbers. Skip if overloaded.", tools=[NT(0, 10)]),
    ],
    "exit": [
        N("In this problem we write numerals.", "eight is 8; three is 3.", ["Read each word.", "Write the numeral."], "Read the question aloud.", "Read aloud; no prompting.",
          "Mixing eight and three. Note it.", reveals="Reads a word and writes the numeral."),
        N("In this problem we circle the word for 5.", "five.", ["Read the words.", "Circle five."], "Read the question aloud.", "Read aloud.",
          "Circling four. Note it.", reveals="Tells look-alike words apart."),
    ],
})
