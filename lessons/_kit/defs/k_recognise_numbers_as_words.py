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
    Wm(wq("Circle the triangle.", wshapes("circle", "square", "tri")), "the triangle (on the right)", "Circle the triangle.", "Shape", "earlier grade"),
    Wm(wq("Write the missing number.", TRK([6, 7, None, 9])), "8", "6, 7, ___, 9", "Number order", "last week"),
    Wm(wq("Circle the <b>bigger</b> number.", None) + choices([10, 6]), "10", "Circle the bigger number: 10 or 6.", "Compare", "earlier grade"),
]

L = dict(
    id="K_Recognise_numbers_as_words", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "numbertrack", "cube"],
    grade="Kindergarten",
    title="Recognize numbers as words",
    slug="k-recognise-numbers-as-words",  # old title "Recognise numbers as words" (UK spelling): the slug keeps the live URL
    ican="I can match numbers to their words, zero to ten.",
    ccss="K.CC.A.3, 2.NBT.A.3",
    wrm="WRM Year 1 · Autumn Block 1 · Step 5",
    prereq=[
        dict(q=wq("Count the counters. Write the number.", TEN(6, cell=44), "{B}"), a="6", slide="Count the counters. Write the number."),
        dict(q=wq("Circle 9.", None) + choices([6, 9, 3]), a="9", slide="Circle the number 9: 6, 9, 3."),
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
        dict(prompt="Maha says: “This word is four.” Circle True or False.", svg=WORD("five"), work=TF, a="False. The word is five."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numeral for each word.", work=frs("one {B}", "ten {B}"), a="1 · 10"),
        dict(stars=1, prompt="Draw two counters.", svg=EMPTY(), a="2 counters"),
        dict(stars=1, prompt="Circle four cubes.", svg=cubes(7), a="Any 4 cubes circled."),
        dict(stars=2, wide=True, prompt="Match the numerals to the words.", svg=match(["4", "9", "0"], ["nine", "zero", "four"]), a="4: four · 9: nine · 0: zero"),
        dict(stars=2, prompt="Count the cubes. Circle the word.", svg=cubes(8, s=64), work=choices(["six", "eight", "three"]), a="eight"),
        dict(stars=2, prompt="Circle the word for 7.", work=choices(["six", "seven", "ten"]), a="seven"),
        dict(stars=3, prompt="Rashid says: “seven is bigger than ten. The word is longer.” Circle True or False.", svg=nc(wcards(["seven", "ten"], w=170)),
             work=TF, a="False. 7 is less than 10. A long word is not a big number."),
        dict(stars=3, prompt="Write the numerals in order.", svg=nc(wcards(["three", "one", "two"], w=150)), work=fr("{B}, {B}, {B}"), a="1, 2, 3"),
    ],
    exit=[
        dict(wide=True, prompt="Write the numeral for each word.", work=frs("eight {B}", "three {B}"), a="8 · 3"),
        dict(wide=True, prompt="Circle the word for 5.", work=choices(["four", "five", "nine"]), a="five"),
    ],
)
L["student_intro"] = "In this lesson we will read number words. We match each word to its numeral."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 5 · Recognize numbers as words"
L["guide_url"] = "https://drive.google.com/file/d/1j8MrRVF3j0ZRddkH2VaJs3ycRfNAIkl6/view"
L["guide"] = guide(
    one="Each numeral 0 to 10 has a number word; dots, numeral and word are 3 names for the same number: “The word for ___ is ___.”",
    dnm="match and read only: children do not spell or write the words. A longer word is not a bigger number (seven, ten).",
    model="The grid: ten frame dots, numeral, word in one column for each number.",
    avoid="Asking children to write the words; look-alike words without a check (four and five, six and seven).",
    strands=["counting (fluency)", "shape (earlier grade)", "number order (last week)", "compare (earlier grade)"],
    checks=["Count 6 counters and write 6.", "Find the numeral 9.", "Count 4 apples and write 4."],
    gate="if children cannot read the numerals 0 to 10, read digit cards first (instructional assistant pre-teach).",
    vocab=[("numeral", "a number symbol: 5"), ("word", "the number in letters: five"), ("zero", "none: 0")],
    words=["“Same number, 2 ways.”", "“The numeral for five is 5.”", "“Which word starts with s?”", "“How do you know?”"],
    routine="Count the dots, read the numeral, read the word, say the stem.",
    route=["Build the grid 0 to 5: dots, numeral, word.", "Then 6 to 10.", "Match 3 words to numerals.", "Count, then circle the word.",
           "Write the numeral for a word; draw that many counters.", "Rashid: a long word is not a big number.", "We Do 1, partly worked: 2 lines are drawn; students draw the last line, 9 to nine."],
    ido_watch=["<b>Mixes four and five:</b> “Both start with f. Look at the next letter: o or i?”", "<b>Mixes six and seven:</b> “Count the letters: six is short.”"],
    talk="Partner A shows a word card. Partner B finds the numeral and says “The word for ___ is ___.”",
    wedo_watch=["<b>zero: writes nothing:</b> “zero is a number. Write 0.”", "<b>Draws 10 for nine:</b> “Count them: one box stays empty.”"],
    stuck="Put the grid on the table. Find the word in the grid, then read the numeral above it.",
    indep="Check every child's first ★ problem within 2 minutes. The 0 to 10 grid, word cards and counters on every table. Read each question aloud.",
    skip="Protect: write the numeral for a word and match. Leave Rashid's longer word and the order task (★★★) until matching is secure.",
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
        N("In this problem we check Maha.", "The card says f-i-v-e: five, not four. False.", ["Read the word.", "Look at the second letter: i.", "Circle False."],
          "Frame: “The word is five.”", "Put the four and five cards side by side.", "Circling True. Response: “four has o-u. Is it there?”", tools=[NT(0, 10)]),
    ],
    "youdo": [
        N("In this problem we write numerals.", "one is 1; ten is 10.", ["Read each word.", "Write the numeral."], "Frame: “The numeral for ten is 10.”",
          "Use the grid.", "Writing 1 for ten. Response: “ten has 2 digits: 1 and 0.”", tell="“Read the word. Find it on the grid.”", tools=[NT(0, 10)]),
        N("In this problem we draw two.", "two is 2: draw 2 counters.", ["Read “two”.", "Draw 2 counters."], "Frame: “I drew two counters.”", "Real counters first.",
          "Drawing 3. Response: “Count as you draw.”", tell="“Count as you draw.”", tools=[TF_T(2)]),
        N("In this problem we circle four cubes.", "four is 4: circle any 4 cubes.", ["Read “four”.", "Touch and count 4 cubes.", "Circle them."],
          "Frame: “I circled four cubes.”", "Touch each cube as you count.", "Circling all 7. Response: “four. Stop at 4.”", tell="“Count 4, then stop.”",
          tools=[{"k": "objects", "kind": "cube", "n": 7, "color": "yellow"}]),
        N("In this problem we match numerals to words.", "four is 4, nine is 9, zero is 0.", ["Read each word.", "Find the numeral.", "Draw the line."],
          "Frame: “The word for 9 is nine.”", "Use the grid.", "Matching zero to 10. Response: “zero means none: 0.”", tell="“Read the word first.”", tools=[NT(0, 10)]),
        N("In this problem we count cubes and circle the word.", "8 cubes: eight.", ["Count the cubes: 8.", "Read the words.", "Circle eight."],
          "Frame: “The word for 8 is eight.”", "Build 8 cubes.", "Circling six. Response: “Count again. Check the grid.”", tell="“Count first. Then find the word.”",
          tools=[{"k": "objects", "kind": "cube", "n": 8, "color": "yellow"}]),
        N("In this problem we find the word for 7.", "7 is seven: s-e-v-e-n. six is s-i-x.", ["Read all 3 words.", "Circle seven."], "Frame: “The word for 7 is seven.”",
          "Point to the grid column for 7.", "Circling six (both start with s). Response: “Look at the next letter.”", tell="“Look past the first letter.”", tools=[NT(0, 10)]),
        N("In this problem we check Rashid.", "seven is a longer word, but 7 is less than 10. A long word is not a big number. False.",
          ["Read seven: 7. Read ten: 10.", "Which is bigger? 10.", "Circle False."], "Frame: “10 is bigger than 7.”", "Show 7 and 10 counters side by side.",
          "Circling True. Response: “Count the counters, not the letters.”", tell="“Think about the number, not the word.”", reveals="Knows word length does not show size.",
          tools=[TF_T(10)]),
        N("In this problem we order words.", "one is 1, two is 2, three is 3: 1, 2, 3.", ["Read each word.", "Write each numeral.", "Put them in order: 1, 2, 3."],
          "Frame: “one, two, three.”", "Put numeral cards under the words first.", "Writing 3, 1, 2 (copying the order). Response: “Count: which comes first?”",
          tell="“Smallest first.”", reveals="Reads words and orders numbers. Skip if overloaded.", tools=[NT(0, 10)]),
    ],
    "exit": [
        N("In this problem we write numerals.", "eight is 8; three is 3.", ["Read each word.", "Write the numeral."], "Read the question aloud.", "Read aloud; no prompting.",
          "Mixing eight and three. Note it.", reveals="Reads a word and writes the numeral.", tools=[NT(0, 10)]),
        N("In this problem we circle the word for 5.", "five.", ["Read the words.", "Circle five."], "Read the question aloud.", "Read aloud.",
          "Circling four. Note it.", reveals="Tells look-alike words apart.", tools=[{"k": "fingers", "n": 5}]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

NC = lambda a, b: {"k": "numcards", "from": a, "to": b}


def WC(pairs):
    return [f"Lay word cards {', '.join(w for w, _ in pairs)}.", "Put that many counters under each word, using the grid.", "Put the numeral card under the counters."]


add_support(L, {
    "prereq": [
        S(["Put 6 counters on a ten frame.", "Touch each one: 1 to 6.", "Find the 6 card."], ["Draw 6 dots: 5 in the top row and 1 more.", "Write 6 next to them."], "“5 and 1 more is 6.”", [TF_T(6)]),
        S(["Lay digit cards 6, 9 and 3.", "Trace each with a finger. 9 has the circle at the top."], ["Draw 9 dots in a ten frame.", "Write 9 next to them."], "“9 is the numeral for nine.”", [NC(0, 10)]),
        S(["Put 4 real counters in a line.", "Touch each one: 4."], ["Draw 4 dots.", "Write 4 next to them."], "“The last number tells how many: 4.”", [{"k": "objects", "kind": "apple", "n": 4}]),
    ],
    "ido": [
        S(WC([("five", 5), ("three", 3), ("one", 1)]), ["Draw the grid column for 1, 3, 5: dots, numeral, word.", "Draw a line from each numeral to its word."], "“Dots, numeral and word all show the same number.”", [NC(0, 5), TF_T(3)]),
        S(["Put 4 counters on a ten frame.", "Lay word cards four and five. Read them: f-o-u-r, f-i-v-e."], ["Draw 4 dots.", "Copy the word four under the dots."], "“4 dots is four. Look past the f.”", [TF_T(4)]),
    ],
    "wedo": [
        S(WC([("six", 6), ("two", 2), ("eight", 8)]), ["Draw dots for 2, 6, 8.", "Join each to its word."], "“two is 2, six is 6, eight is 8.”", [NC(0, 10)]),
        S(["Find seven on the grid. Put 7 counters out.", "Find zero. Put out no counters: 0."], ["Draw 7 dots by seven.", "Draw an empty frame by zero."], "“zero is a number: none, 0.”", [TF_T(7), NC(0, 10)]),
        S(["Put counters on a ten frame, 1 in each box.", "Stop at nine: 1 box is empty."], ["Draw dots in the frame.", "Count as you draw. Stop at 9."], "“nine is 9: 1 less than a full frame.”", [TF_T(9)]),
        S(["Lay the four and five cards side by side.", "Point to each letter: o-u or i-v?"], ["Copy f-o-u-r and f-i-v-e.", "Ring the letters that are different."], "“The card says f-i-v-e: five. Maha is wrong.”", [{"k": "fingers", "n": 5}]),
    ],
    "youdo": [
        S(["Find one and ten on the grid.", "Put 1 counter and 10 counters out."], ["Draw 1 dot by one, a full ten frame by ten.", "Write 1 and 10."], "“ten has 2 digits: 1 and 0.”", [TF_T(10), NC(0, 10)]),
        S(["Read two. Put 2 counters on the ten frame."], ["Draw 1 dot, then 1 more.", "Count: 2. Stop."], "“two is 2. Count as you draw.”", [TF_T(2)]),
        S(["Put 7 cubes out.", "Move 4 cubes to one side: 1, 2, 3, 4."], ["Draw 7 cubes.", "Ring 4 of them, counting as you ring."], "“four is 4. Count 4, then stop.”", [{"k": "objects", "kind": "cube", "n": 7, "color": "yellow"}]),
        S(WC([("nine", 9), ("zero", 0), ("four", 4)]), ["Draw dots for 4 and 9 and an empty frame for 0.", "Join each to its word."], "“zero means none: 0.”", [NC(0, 10)]),
        S(["Build 8 cubes. Count them.", "Lay six, eight, three. Find eight on the grid."], ["Draw 8 dots.", "Copy eight next to them."], "“8 cubes is eight.”", [{"k": "objects", "kind": "cube", "n": 8, "color": "yellow"}]),
        S(["Show 7 fingers.", "Lay six, seven, ten. Find seven on the grid."], ["Draw 7 dots.", "Copy seven: s-e-v-e-n."], "“six and seven both start with s. Look at the next letter.”", [{"k": "fingers", "n": 7}]),
        S(["Put out 7 counters and 10 counters in 2 rows.", "Match them: 10 has more."], ["Draw 7 dots and 10 dots in rows.", "Ring the longer row of dots, not the longer word."], "“7 is less than 10. A long word is not a big number.”", [{"k": "compare", "a": 7, "b": 10}]),
        S(["Put 1, 2 and 3 counters under the word cards.", "Order the cards: fewest counters first."], ["Draw the dots under each word.", "Write the numerals: 1, 2, 3."], "“one, two, three: smallest first.”", [NC(1, 3)]),
    ],
    "exit": [
        S(["Find eight and three on the grid.", "Put 8 and 3 counters out."], ["Draw 8 dots and 3 dots.", "Write 8 and 3."], "“eight is 8. three is 3.”", [NC(0, 10)]),
        S(["Show 5 fingers.", "Lay four, five, nine. Find five on the grid."], ["Draw 5 dots.", "Copy five next to them."], "“f-i-v-e: five.”", [{"k": "fingers", "n": 5}]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count cubes.", ["Touch each cube.", "Say one number for each.", "Write 3."], "The last number we say is how many: 3.",
       "Frame: “There are 3 cubes.”", "Use 3 real cubes.", "Counting a cube twice. Response: “Touch each one once.”", [{"k": "objects", "kind": "cube", "n": 3, "color": "yellow"}],
       S(["Put 3 cubes in a line.", "Move each as you count."], ["Draw 3 squares.", "Check off each one."], "“The last number tells how many.”", [TF_T(3)])),
    WG("In this box we find the triangle.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 3 sides."], "A triangle has 3 straight sides and 3 corners.",
       "Frame: “This is a triangle.”", "Trace each shape with a finger.", "Circling the square. Response: “Count the sides.”",
       [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
       S(["Hold a circle, square and triangle block.", "Count the sides of each."], ["Draw a triangle.", "Number its 3 sides."], "“3 sides: a triangle.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    WG("In this box we find a missing number.", ["Say 6, 7.", "Say the next number: 8.", "Write 8."], "Each box is 1 more: 7, then 8.",
       "Frame: “After 7 comes 8.”", "Point along a number track.", "Writing 9. Response: “9 is there. What comes after 7?”", [NT(5, 10, hide=[8])],
       S(["Build towers of 6, 7, ___, 9 cubes.", "Build the missing tower: 8."], ["Draw the track 6 to 9.", "Jump 1 box from 7: 8."], "“1 more than 7 is 8.”", [{"k": "objects", "kind": "cube", "n": 8}])),
    WG("In this box we find the bigger number.", ["Build 10 cubes and 6 cubes.", "Which tower is taller?", "Circle 10."], "10 is bigger than 6: 10 cubes make a taller tower.",
       "Frame: “10 is bigger than 6.”", "Build the two cube towers.", "Circling 6. Response: “Which has more cubes?”", [{"k": "compare", "a": 10, "b": 6}],
       S(["Build towers of 10 and 6 cubes.", "Stand them side by side."], ["Draw 10 dots and 6 dots in rows.", "Match them. 10 has more."], "“10 is more than 6.”", [{"k": "compare", "a": 10, "b": 6}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A number word, its numeral and its amount are one number: the amount on a ten frame (the lesson's grid row: dots,
# numeral, word) first; the numeral with its amount and its word together (planned numeralwrite, which shows all three
# and traces the numeral) second; the number cards 0 to 10 (find the numeral, put them in order) third. Comparing words:
# the amounts, never the word length (compare towers).
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda n: {"k": "tenframe", "count": n, "frames": 1}
NW = lambda n: {"k": "numeralwrite", "n": n, "show_amount": True}
NC = lambda **k: dict({"k": "numcards", "from": 0, "to": 10}, **k)
MATCH = lambda a, b, c: [TF(a), NW(b), {"k": "seqcards", "set": "events", "cards": [{0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}[x] for x in (a, b, c)]}]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 3, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "dice"}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [8]}, {"k": "cube", "towers": [6, 7, 8, 9]}, {"k": "numcards", "from": 5, "to": 10, "hide": [8]}],
        [{"k": "compare", "a": 10, "b": 6}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [10, 6]}],
    ],
    "prereq": [
        [TF(6), NW(6), NC()],
        [NC(), NW(9), TF(9)],
        [{"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}, NW(4), {"k": "objects", "kind": "apple", "n": 4}],
    ],
    "ido": [MATCH(3, 1, 5), [TF(4), NW(4), {"k": "fingers", "n": 4}]],
    "wedo": [
        MATCH(2, 8, 6),
        [NW(7), TF(7), NW(0)],
        [TF(9), NW(9), {"k": "countmat", "n": 9, "kind": "cube", "layout": "array"}],
        [NW(5), {"k": "fingers", "n": 5}, NW(4)],
    ],
    "youdo": [
        [NW(1), TF(10), NW(10)],
        [TF(2), NW(2), {"k": "fingers", "n": 2}],
        [{"k": "countmat", "n": 7, "kind": "cube", "layout": "line", "target": 4}, {"k": "objects", "kind": "cube", "n": 7, "color": "yellow"}, NW(4)],
        MATCH(4, 9, 0),
        [{"k": "countmat", "n": 8, "kind": "cube", "layout": "line"}, NW(8), {"k": "objects", "kind": "cube", "n": 8, "color": "yellow"}],
        [NW(7), {"k": "fingers", "n": 7}, TF(7)],
        [{"k": "compare", "a": 7, "b": 10}, {"k": "matchline", "a": 7, "b": 10, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [7, 10]}],
        [{"k": "numcards", "from": 1, "to": 3, "order": "shuffle"}, {"k": "cube", "towers": [1, 2, 3]}, NW(3)],
    ],
    "exit": [[NW(8), TF(8), NW(3)], [NW(5), {"k": "fingers", "n": 5}, TF(5)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "cube", "towers": [6, 7, 8, 9]}, {"k": "numbertrack", "from": 6, "to": 9, "hide": [8]}),
        ({"k": "cube", "towers": [10, 6]}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
    ],
    "prereq": [(TF(6), NW(6)), (NC(), NW(9)), ({"k": "counters", "n": 4, "rows": 4}, NW(4))],
    "ido": [([TF(5), NC(to=5)], MATCH(3, 1, 5)[2]), (TF(4), NW(4))],
    "wedo": [([TF(8), NC()], MATCH(2, 8, 6)[2]), (TF(7), [NW(7), NW(0)]), (TF(9), TF(9)), ({"k": "seqcards", "set": "events", "cards": ["four", "five"]}, NW(5))],
    "youdo": [([TF(1), TF(10)], [NW(1), NW(10)]), (TF(2), NW(2)), ({"k": "objects", "kind": "cube", "n": 7, "color": "yellow"}, {"k": "countmat", "n": 7, "kind": "cube", "layout": "line", "target": 4}),
              ([TF(9), NC()], MATCH(4, 9, 0)[2]), ({"k": "cube", "n": 8}, NW(8)), ({"k": "fingers", "n": 7}, NW(7)),
              ({"k": "counters", "n": 17, "rows": 10}, {"k": "matchline", "a": 7, "b": 10, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
              ({"k": "cube", "towers": [1, 2, 3]}, {"k": "numcards", "from": 1, "to": 3})],
    "exit": [([TF(8), TF(3)], [NW(8), NW(3)]), ({"k": "fingers", "n": 5}, NW(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the triangle.', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [8]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 6], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'compare', 'a': 10, 'b': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6, 'frames': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9, 3], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numcards', 'from': 0, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'apple', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3: three · 1: one · 5: five', tool={'k': 'tenframe', 'count': 3, 'frames': 1}),
        dict(mode='tap', card='word', prompt='Point to the word for how many.', choices=['three', 'four', 'five'], answer='four', correct_when='Points to or taps four: four', tool={'k': 'tenframe', 'count': 4, 'frames': 1}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2: two · 8: eight · 6: six', tool={'k': 'tenframe', 'count': 2, 'frames': 1}),
        dict(mode='say', prompt='Say the answer.', frame='7 · ___', correct_when='Says it (or points while the adult says it): 7 · 0', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='build', prompt='Put nine counters.', correct_when='Builds it: 9 counters (1 box empty)', tool={'k': 'tenframe', 'count': 9, 'frames': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Maha right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The word is five.', tool={'k': 'fingers', 'n': 5}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the answer.', frame='1 · ___', correct_when='Says it (or points while the adult says it): 1 · 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='build', prompt='Put two counters.', correct_when='Builds it: 2 counters', tool={'k': 'tenframe', 'count': 2, 'frames': 1}),
        dict(mode='point', prompt='Point to four cubes.', correct_when='Points to Any 4 cubes circled.', tool={'k': 'countmat', 'n': 7, 'kind': 'cube', 'layout': 'line', 'target': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4: four · 9: nine · 0: zero', tool={'k': 'tenframe', 'count': 4, 'frames': 1}),
        dict(mode='tap', card='word', prompt='Point to the word for how many.', choices=['seven', 'eight', 'nine'], answer='eight', correct_when='Points to or taps eight: eight', tool={'k': 'countmat', 'n': 8, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='tap', card='word', prompt='Point to the word for 7.', choices=['six', 'seven', 'eight'], answer='seven', correct_when='Points to or taps seven: seven', tool={'k': 'fingers', 'n': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 7 is less than 10. A long word is not a big number.', tool={'k': 'compare', 'a': 7, 'b': 10}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 1, 2, 3', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the answer.', frame='8 · ___', correct_when='Says it (or points while the adult says it): 8 · 3', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='tap', card='word', prompt='Point to the word for 5.', choices=['four', 'five', 'six'], answer='five', correct_when='Points to or taps five: five', tool={'k': 'fingers', 'n': 5}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def match_part(left, right, done, w=96, h=72, gap=30, sep=96):
    """match() with some lines already drawn (a partly worked match): done = [(left index, right index), ...]."""
    s_ = match(left, right, w=w, h=h, gap=gap, sep=sep)
    ln = "".join(f'<line x1="{6 + w + 14}" y1="{6 + i * (h + gap) + h / 2}" x2="{6 + w + sep - 14}" y2="{6 + j * (h + gap) + h / 2}" stroke="#1F5FA8" stroke-width="4" stroke-linecap="round"/>'
                 for i, j in done)
    k = s_.rfind("</svg>")
    return s_[:k] + ln + s_[k:]


# decision 7: a partly worked We Do 1 (the I Do 1 type): 7 and 4 are joined to their words; students draw the last line, 9 to nine
add_problem(L, "wedo", dict(prompt="Match the numerals to the words.", svg=match_part(["7", "4", "9"], ["four", "nine", "seven"], [(0, 2), (1, 0)]),
                            a="7: seven · 4: four · 9: nine", notes="Partly worked: 7 and 4 are joined to their words. Students draw the last line: 9 to nine."),
            dict(intro="In this problem we finish the last step.", point="7 is joined to seven and 4 to four. 1 numeral and 1 word are left: 9 and nine.",
                 steps=["Read the 2 lines: 7, seven. 4, four.", "Read the word that is left: nine.", "Students draw a line from 9 to nine."],
                 say="“2 lines are done. Which numeral is left? Which word is left? Join them.”", student="“The word for 9 is nine.”",
                 ell="Say the first sound: “n-n-nine”. Students echo.", tier2="Use the grid to check each word.", watch="Joining 9 to seven. Response: “seven has a line. Which word is left?”",
                 stuck="Reteach the prerequisite: read the numerals 0 to 10. Point to digit cards in order and say each one.", tools=[NT(0, 10)]),
            S(WC([("four", 4), ("nine", 9), ("seven", 7)]), ["Draw dots for 4, 7 and 9.", "Join each to its word."], "“seven is 7, four is 4, nine is 9.”", [NC()]),
            best=MATCH(7, 4, 9), tools=([TF(9), NC()], MATCH(7, 4, 9)[2]),
            nopencil=dict(mode='tap', card='word', prompt='Point to the word for 9.', choices=['four', 'nine', 'seven'], answer='nine', correct_when='Points to or taps nine: 9: nine',
                          tool={'k': 'tenframe', 'count': 9, 'frames': 1}), at=0)
# decision 7: 3 ★ problems of one type in a row (write the numeral for each word): one and ten, and new four and six, two and nine.
for _at, (_w1, _n1, _w2, _n2) in enumerate((("four", 4, "six", 6), ("two", 2, "nine", 9)), 1):
    add_problem(L, "youdo", dict(stars=1, prompt="Write the numeral for each word.", work=frs(f"{_w1} {{B}}", f"{_w2} {{B}}"), a=f"{_n1} · {_n2}"),
                dict(intro="In this problem we write numerals.", point=f"★ {_w1} is {_n1}; {_w2} is {_n2}.", steps=["Read each word.", "Write the numeral."],
                     tell="“Read the word. Find it on the grid.”", ell=f"Frame: “The numeral for {_w2} is {_n2}.”", tier2="Use the grid.",
                     watch=f"Mixing up {_w1} and {_w2}. Response: “Find each word on the grid.”",
                     stuck=f"Reteach the prerequisite: count and write the numeral. Put {_n1} counters on a ten frame and write {_n1}.", tools=[NT(0, 10)]),
                S([f"Find {_w1} and {_w2} on the grid.", f"Put {_n1} counters and {_n2} counters out."], [f"Draw {_n1} dots by {_w1} and {_n2} dots by {_w2}.", f"Write {_n1} and {_n2}."],
                  f"“{_w1} is {_n1}. {_w2} is {_n2}.”", [TF_T(_n2), NC()]),
                best=[NW(_n1), TF(_n2), NW(_n2)], tools=([TF(_n1), TF(_n2)], [NW(_n1), NW(_n2)]),
                nopencil=dict(mode='say', prompt='Say the answer.', frame=f'{_n1} · ___', correct_when=f'Says it (or points while the adult says it): {_n1} · {_n2}',
                              tool={'k': 'tenframe', 'count': _n2, 'frames': 1}), at=_at)
_R = "Reteach the prerequisite: read the numerals 0 to 10. Point to digit cards in order and say each one."
_C = "Reteach the prerequisite: count with 1 touch for each object. Touch each counter and say 1 number."
_G = "Reteach the prerequisite: the grid. Find the word in the grid and read the numeral above it."
fill_teacher(L, {
    "prereq": [("“Count the counters. Write the number.”", _C), ("“Which one is 9?”", None), ("“Touch each apple. How many?”", _C)],
    "ido": [(None, _G), ("“Count first. Then find the word.”", _G)],
    "wedo": [(None, None), ("“Read each word. Find the numeral.”", _G), ("“Read the word. Find it on the grid.”", _G),
             ("“Read nine. Draw 1 counter in each box. Stop at 9.”", _C), ("“Read the card. Is it four?”", _G)],
    "youdo": [(None, _G), (None, None), (None, None), (None, _C), (None, _C), (None, _G), (None, _C), (None, _G),
              (None, "Reteach the prerequisite: compare 2 numbers. Build 7 and 10 cubes and stand the towers side by side."),
              (None, "Reteach the prerequisite: count to 3. Put 1, 2 and 3 counters in a row.")],
    "exit": [("“Read it yourself. Write the numeral.”", _G), ("“Read it yourself. Circle the word.”", _G)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the numeral for each word" problems
