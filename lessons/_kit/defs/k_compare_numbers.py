"""Kindergarten · Compare numbers.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 13 teaching slides, worksheet, answers, true or false,
TA pre-teach and TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two cube towers
with a write-in circle between them, two ten frames, statement cards and a 0 to 10 number track, big and uncluttered
for SPED / ELL Kindergarten students. Year build yb18 (24 Nov): new design from the start."""
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, PH, choices, wq, Wm, nc, W,
                        towers, towers_sym, obj_rows, frames2, cards, track, group, wshapes, nl20)
import svg
from lessons import yes_no
from defs._k_w09 import tfn
from defs._w07_k import cmpc

WARM4 = [
    Wm(wq("Count the balls.", group("ball", 7, s=44), "{B}"), "7", "Count the balls.", "Counting", "fluency"),
    Wm(wq("Circle the <b>circle</b>.", wshapes("square", "circle", "tri")), "the circle (in the middle)", "Circle the circle.", "Shape", "last term"),
    Wm(wq("4 frogs. <b>1 more</b> frog comes. Write how many now.", svg.side_by_side(group("frog", 4, s=40, per=2), svg._svg(64, 56, '<text x="32" y="40" font-size="32" font-weight="700" text-anchor="middle" font-family="Andika,sans-serif" fill="#d62828">+1</text>'), group("frog", 1, s=40), gap=8), "{B}"), "5",
       "4 frogs. 1 more frog comes. How many now?", "1 more", "last month"),
    Wm(wq("Write the number the arrow is on.", nl20(arrow=13, lo=10, hi=20, unit=42, fs=26), "{B}"), "13", "What number is the arrow on?", "Number line", "last week"),
]

L = dict(
    id="K_Compare_numbers", warm_h=30, check_h=46,
    tools=["compare", "counters", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Compare numbers",
    ican="I can compare 2 numbers: greater than, less than or equal to.",
    ccss="K.CC.C.7",
    wrm="WRM Year 1 · Autumn Block 1 · Step 13",
    prereq=[
        dict(q=wq("Count the cubes.", towers(6), "{B}"), a="6", slide="Count the cubes in the tower."),
        dict(q=wq("Circle the tower with <b>more</b> cubes.", towers(3, 7)), a="the 2nd tower (7 cubes)", slide="Which tower has more cubes?"),
        dict(q=f'Circle the sign for <b>less than</b>.{choices(["&lt;", "&gt;", "="])}', a="&lt;", slide="Circle the sign for less than: <, > or =."),
    ],
    intro=dict(
        vocab=[("greater than", "more"), ("less than", "fewer"), ("equal to", "the same")],
        svg=towers_sym(4, 7, sym="&lt;"),
        rule="Count each tower. The open side of the sign faces the greater number. 4 is less than 7: 4 < 7.",
        stem="___ is greater than ___. ___ is less than ___. ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="Count the cubes. Write &lt;, &gt; or =.", svg=towers_sym(4, 7),
             work=big("4 {B} 7"), a="4 is less than 7. 4 &lt; 7",
             notes="Count each tower: 4, then 7. Say: “4 is less than 7.” Draw &lt;: the open side faces 7."),
        dict(prompt="Compare five and two. Count the cubes. Write &lt;, &gt; or =.", svg=towers_sym(5, 2),
             work=big("5 {B} 2"), a="five is greater than two. 5 &gt; 2",
             notes="Read the words as numbers: five is 5, two is 2. Say: “5 is greater than 2.” The open side faces 5."),
        dict(prompt="Count the cubes. Write &lt;, &gt; or =.", svg=towers_sym(3, 3),
             work=big("3 {B} 3"), a="3 is equal to 3. 3 = 3",
             notes="Same height, same number. Say: “3 is equal to 3.” Write =."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=frames2(8, 6), work=big("8 {B} 6"), a="8 &gt; 6",
             notes="Count each frame: 8 and 6. Partner A says: “8 is greater than 6.” Partner B writes &gt;."),
        dict(prompt="One card is false. Use cubes. Circle the false card.", svg=nc(cards(["8 &gt; 4", "3 &gt; 6", "7 &lt; 10"], w=120)),
             a="3 &gt; 6 is false. 3 is less than 6.",
             notes="Build each card with cubes. 3 and 6: the 6 tower is taller, so 3 is less than 6. Circle 3 &gt; 6."),
        dict(prompt="Count the cars. Write &lt;, &gt; or =.", svg=obj_rows("car", 3, 5), work=big("3 {B} 5"), a="3 &lt; 5",
             notes="Count the top row: 3. Count the bottom row: 5. Match them: the bottom row has more, so 3 is less than 5. 3 &lt; 5."),
        dict(prompt="Write a number. Make 4 &gt; ___ true.", svg=towers(4), work=big("4 &gt; {B}"),
             a="3, 2, 1 or 0 (any one)",
             notes="4 is greater than ...? Any number less than 4: 3, 2, 1 or 0. Ask for a second answer."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the words that fit.", svg=towers(4, 5, nums=True), work=fr("4 is " + pick("greater than", "less than") + " 5."), a="4 is less than 5."),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=towers_sym(5, 9), work=big("5 {B} 9"), a="5 &lt; 9"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=frames2(7, 7), work=big("7 {B} 7"), a="7 = 7"),
        dict(stars=2, prompt="Count. Write &lt;, &gt; or =.", svg=frames2(6, 0), work=big("6 {B} 0"), a="6 &gt; 0"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=big("1 {B} 2") + big("9 {B} 4"), a="1 &lt; 2 · 9 &gt; 4"),
        dict(stars=2, prompt="Circle the words that fit.", work=fr("7 is " + pick("equal to", "greater than") + " seven."), a="7 is equal to seven."),
        dict(stars=3, wide=True, prompt="Nouf says: “5 is greater than my number.” Color all the numbers Nouf could have.", svg=track(0, 10, cell=56, fs=30),
             a="0, 1, 2, 3 and 4"),
        dict(stars=3, prompt="Write a number that makes each one true.", work=frs("{S} &lt; 2", "9 = {S}"), a="0 or 1 · 9"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=big("3 {B} 8") + big("7 {B} 7"), a="3 &lt; 8 · 7 = 7"),
        dict(wide=True, prompt="8 is greater than my number. Circle the numbers it could be.", work=choices([9, 7, 8, 2]), a="7 and 2"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 numbers. We will say greater than, less than or equal to, then write &lt;, &gt; or =."
finish_warm(L, WARM4, "Point to each ball as you count; trace the circle with a finger; add 1 real frog or counter and count again; "
                       "put a finger on 10 and count on to the arrow.")

# ---------- Guide D (Y1 Aut B1 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 13 · Compare numbers"
L["guide_url"] = "https://drive.google.com/file/d/1tlDXhUhLmtozIVTgc3qr4CjmkBrYuwJo/view"
L["guide"] = guide(
    one="One number can be greater than, less than or equal to another. Count, say it in words, then write &gt;, &lt; or =: “4 is less than 7.” 4 &lt; 7.",
    dnm="compare by counting, not by how it looks. The open side of &lt; or &gt; faces the greater number. Say the words before the sign.",
    model="Two cube towers side by side with the sign between them, then a 0 to 10 number track.",
    avoid="Ordering 3 or more numbers (next step). Only “bigger” or “smaller”: use greater than, less than, equal to.",
    strands=["counting (fluency)", "shape (last term)", "1 more (last month)", "number line (last week)"],
    checks=["Count a tower of 6 cubes.", "Circle the tower with more cubes (7, not 3).", "Name the sign for less than: &lt;."],
    gate="if a child cannot say what &lt;, &gt; and = mean, stop. Run the instructional assistant pre-teach: build 2 towers, put a sign between them, read it aloud.",
    vocab=[("greater than", "more"), ("less than", "fewer"), ("equal to", "the same")],
    words=["“Count each tower. Which is greater?”", "“The open side faces the greater number.”", "“Say it in words first, then write the sign.”",
           "“If 3 is less than 6, what else do we know?”"],
    routine="See it (towers), touch it (count), say it (stem), write it (sign).",
    route=["Count each tower.", "Say the stem: “4 is less than 7.”", "Draw the sign: the open side faces 7.", "Read number words as numbers: five is 5.",
           "Equal towers: “3 is equal to 3.” Write =."],
    ido_watch=["<b>&lt; and &gt; swapped:</b> “Point to the greater number. The open side faces it.”",
               "<b>Judges by looks:</b> “Count each tower. How many?”"],
    talk="Partner A counts and says the sentence. Partner B writes the sign. Swap.",
    wedo_watch=["<b>6 ○ 0 stuck:</b> build 6 cubes, then none. “0 is less than 6.”", "<b>Says 7 &gt; 10 is true:</b> build 7 and 10. “Which tower is taller?”"],
    stuck="Use the 0 to 10 number track: the number further along is greater.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a 0 to 10 track on the tables. Read each question aloud.",
    skip="Protect: compare 2 numbers, say the stem, write the sign. Leave the ★★★ “all the numbers” problems until the 2-tower compare is secure.",
    exits=["3 &lt; 8 and 7 = 7: chooses the right sign, including equal.", "8 is greater than 7 and 2: reasons about numbers less than 8."],
    show="Show 2 towers of 8 and 2. “Which sign? Say it in words. Which number does the open side face?” (8 &gt; 2.)",
    stems="“___ is greater than ___.” “___ is less than ___.” “___ is equal to ___.”",
    support="Cubes, 2 ten frames and a 0 to 10 number track on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than, equal to.",
                        point="We compare by counting. The tower with more cubes shows the greater number. The open side of the sign faces it.",
                        ell="Pre-teach 3 words: greater than (hands far apart), less than (hands close), equal to (hands level).",
                        student="“4 is less than 7.” Rehearse: choral, partner, on your own.",
                        tier2="Build the 2 towers with real cubes. Stand them side by side before any sign.")

attach(L, {
    "prereq": [
        N("In this problem we count the cubes in a tower.", "The last number we say is how many cubes.",
          ["Touch the bottom cube.", "Count up: 1, 2, 3 ...", "Stop at the top: 6.", "Write 6."],
          "Frame: “There are 6 cubes.”", "Give a real tower of 6; move each cube as you count.",
          "Counting a cube twice. Response: “Touch each cube once.”", tools=[{"k": "counters", "n": 6}]),
        N("In this problem we find the tower with more cubes.", "More cubes means a taller tower when the cubes are the same size.",
          ["Count the first tower: 3.", "Count the second tower: 7.", "7 is more.", "Circle the 7 tower."],
          "Arms wide for “more”. Frame: “This tower has more.”", "Build both towers with real cubes and stand them side by side.",
          "Circling the shorter tower. Response: “Count each tower. Which number is more?”",
          stuck="Gate: if “more” is not secure, run the instructional assistant pre-teach before the lesson.", tools=[{"k": "compare", "a": 3, "b": 7}]),
        N("In this problem we find the sign for less than.", "&lt; is less than: the small, closed side is next to the smaller number.",
          ["Look at each sign.", "Find the one that opens to the right: &lt;.", "Say: “less than.”", "Circle it."],
          "Read each sign aloud with you: less than, greater than, equal to.", "Match sign cards to word cards first.",
          "Circling &gt;. Response: “Which way is it open? &lt; opens to the right.”"),
    ],
    "ido": [
        N("In this problem we compare 4 cubes and 7 cubes.", "7 cubes is more than 4 cubes, so 7 is greater. The open side of the sign faces 7.",
          ["Count each tower: 4 and 7.", "Say: “4 is less than 7.”", "Circle less than.", "Draw &lt; in the circle."],
          "Point to the shorter tower and say “less than”.", "Use real towers of 4 and 7; keep them next to the picture.",
          "Drawing &gt;. Response: “Which is greater, 4 or 7? Open side to 7.”", say="“4 is less than 7. The open side faces 7.”",
          student="“4 is less than 7.”", tools=[{"k": "compare", "a": 4, "b": 7}, {"k": "counters", "n": 7}]),
        N("In this problem we compare five and two.", "Number words are numbers too: five is 5. Count the cubes to check.",
          ["Read five: 5. Read two: 2.", "Count the towers: 5 and 2.", "Say: “5 is greater than 2.”", "Draw &gt;."],
          "Point to the word, then the number card: five, 5.", "Write 5 and 2 under the words first.",
          "Comparing the word lengths. Response: “Count the cubes, not the letters.”", student="“Five is greater than two.”",
          tools=[{"k": "compare", "a": 5, "b": 2}, {"k": "numbertrack", "from": 0, "to": 10}]),
        N("In this problem the towers are the same.", "Same number of cubes means equal: 3 is equal to 3. We write =.",
          ["Count each tower: 3 and 3.", "Same height, same number.", "Say: “3 is equal to 3.”", "Write =."],
          "Hands level for “equal to”.", "Put the 2 real towers side by side: same height.",
          "Writing &lt; or &gt; every time. Response: “Is one greater? No. They are the same: =.”", student="“3 is equal to 3.”",
          tools=[{"k": "compare", "a": 3, "b": 3}]),
    ],
    "wedo": [
        N("In this problem we compare 2 ten frames: 8 and 6.", "8 counters is more than 6 counters, so 8 is greater.",
          ["Count each frame: 8 and 6.", "Say: “8 is greater than 6.”", "Draw &gt; in the circle."],
          "Partner A says the sentence. Partner B writes the sign.", "Put real counters on 2 ten frames.",
          "Drawing &lt;. Response: “Point to 8. Is it greater? Open side to 8.”", tools=[{"k": "tenframe", "count": 8, "frames": 2, "count2": 6}, {"k": "compare", "a": 8, "b": 6}]),
        N("In this problem we find the card that is not true.", "We check each card with cubes. A card is true only when the sign matches the towers.",
          ["Build 8 and 4. Is 8 greater? Yes.", "Build 3 and 6. Is 3 greater? No.", "Build 7 and 10. Is 7 less? Yes.", "Circle 3 &gt; 6."],
          "Thumbs up for true, thumbs down for false.", "Give cubes; check one card at a time, cover the others.",
          "Circling 7 &lt; 10 (thinks 7 is greater). Response: “Build 7 and 10. Which tower is taller?”", tools=[{"k": "compare", "a": 3, "b": 6}]),
        N("In this problem we compare 3 cars and 5 cars.", "Match the cars one to one: the row with cars left over has more, so 5 is greater.",
          ["Count the top row: 3.", "Count the bottom row: 5.", "Match the cars. 2 are left over.", "Write &lt;: 3 &lt; 5."],
          "Frame: “3 is less than 5.” Check on the number track: 5 is further along.", "Put a counter on each car and match them in pairs.",
          "Writing &gt;. Response: “Which row has more? Open side to that number.”", tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 3}, {"k": "compare", "a": 3, "b": 5}]),
        N("In this problem we find a number less than 4.", "4 is greater than every number before it: 3, 2, 1 and 0. Many answers are right.",
          ["Read: “4 is greater than ___.”", "Find 4 on the track.", "Pick a number before 4.", "Write it."],
          "Frame: “4 is greater than ___.”", "Show 4 cubes; take some away. “Is 4 greater?”",
          "Writing 5. Response: “Is 4 greater than 5? Check on the track.”", stuck="Use the tower of 4: make a shorter tower.",
          tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 4}, {"k": "counters", "n": 4}]),
    ],
    "youdo": [
        N("In this problem we compare 4 and 5.", "5 cubes is more than 4 cubes, so 4 is less than 5.",
          ["Count each tower.", "Which tower has fewer cubes?", "Circle less than."], "Frame: “4 is less than 5.”",
          "Use real towers of 4 and 5.", "Circling greater than. Response: “Is 4 more than 5? Count again.”",
          tell="“Count both towers first. Then circle the words.”", tools=[{"k": "compare", "a": 4, "b": 5}]),
        N("In this problem we compare 5 and 9.", "9 cubes is more, so 5 is less than 9.",
          ["Count each tower: 5 and 9.", "Say: “5 is less than 9.”", "Draw &lt;."], "Say the sentence to a partner before writing.",
          "Use the 0 to 10 track: 9 is further along.", "Drawing &gt;. Response: “Point to the greater number. Open side to it.”",
          tell="“Say it first. Then draw the sign.”", tools=[{"k": "compare", "a": 5, "b": 9}]),
        N("In this problem both frames show 7.", "Same number of counters means equal: 7 = 7.",
          ["Count each frame: 7 and 7.", "Same number.", "Write =."], "Hands level: “7 is equal to 7.”",
          "Put real counters on 2 ten frames.", "Writing &gt;. Response: “Is one greater? Count both.”",
          tell="“If they are the same, write =.”", tools=[{"k": "tenframe", "count": 7, "frames": 2, "count2": 7}]),
        N("In this problem we compare 6 and 0.", "0 means none. 6 counters is more than none, so 6 &gt; 0.",
          ["Count the first frame: 6.", "The second frame is empty: 0.", "Say: “6 is greater than 0.”", "Draw &gt;."],
          "Show an empty hand: “zero, none.”", "Build 6 cubes, then no cubes.",
          "Writing &lt; (stuck on 0). Response: “0 is none. Is none more than 6?”",
          tell="“An empty frame is 0.”", tools=[{"k": "tenframe", "count": 6, "frames": 2, "count2": 0}]),
        N("In this problem we compare 2 pairs with no picture.", "Find both numbers on the track: further along is greater.",
          ["Find 1 and 2. 2 is further along: 1 &lt; 2.", "Find 9 and 4. 9 is further along: 9 &gt; 4."],
          "Say each sentence aloud before writing.", "Give the 0 to 10 track and 2 counters.",
          "Drawing the same sign twice. Response: “Look at each pair again.”", tell="“Do one pair, then the next pair.”",
          tools=[{"k": "numbertrack", "from": 0, "to": 10}, {"k": "compare", "a": 9, "b": 4}]),
        N("In this problem we compare 7 and seven.", "seven is the word for 7, so they are equal.",
          ["Read seven: 7.", "7 and 7 are the same.", "Circle equal to."], "Match the word card seven to the number card 7.",
          "Write 7 under the word seven.", "Circling greater than (the word is long). Response: “seven means 7. Same number?”",
          tell="“Change the word to a number first.”", tools=[{"k": "numcards", "from": 0, "to": 10}]),
        N("In this problem we find all the numbers less than 5.", "5 is greater than 0, 1, 2, 3 and 4: all the numbers before 5.",
          ["Find 5 on the track.", "Color every number before 5.", "Check: is 5 greater? Yes."], "Frame: “5 is greater than ___.”",
          "Give 5 cubes; make every shorter tower.", "Coloring 5 or 6. Response: “Is 5 greater than 5?”",
          tell="“Color more than 1 number.”", reveals="Reasons about all possible numbers. Skip if overloaded.",
          tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 5}]),
        N("In this problem we write numbers to make it true.", "&lt; 2 means a number less than 2: 0 or 1. = means the same: 9.",
          ["Read: “___ is less than 2.”", "Write 0 or 1.", "Read: “9 is equal to ___.”", "Write 9."],
          "Read each sentence aloud with the student.", "Use the track for the first one; cubes for the second.",
          "Writing 3 in the first box. Response: “Is 3 less than 2? Check on the track.”",
          tell="“Read the sign as words first.”", reveals="Reads &lt; and = as words. Skip if overloaded.",
          tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 2}]),
    ],
    "exit": [
        N("In this problem we compare 2 pairs.", "Choose the right sign, including =.",
          ["Compare 3 and 8.", "Write &lt;.", "Compare 7 and 7.", "Write =."], "Read the pairs aloud.",
          "Read aloud; allow cubes.", "Writing &gt; for 3 ○ 8. Note it; do not correct during the exit ticket.",
          reveals="3 &lt; 8 and 7 = 7. Students who swap the signs need tomorrow's pre-teach."),
        N("In this problem we find numbers less than 8.", "8 is greater than every number before it.",
          ["Read: “8 is greater than my number.”", "Look at 9, 7, 8, 2.", "Circle the ones before 8: 7 and 2."],
          "Read the sentence aloud.", "Read aloud; allow the number track.",
          "Circling 8 or 9. Note it for tomorrow.", reveals="Circles 7 and 2."),
    ],
})

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = gd(**{**p["guide"].kw, "support": s})


CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
NT10 = lambda **k: {"k": "numbertrack", "from": 0, "to": 10, **k}


def TW(a, b, word):
    return S([f"Build a tower of {a} cubes and a tower of {b} cubes.", "Stand them side by side on the table.", f"Say: “{a} is {word} {b}.”"],
             [f"Draw 2 towers: {a} squares and {b} squares.", "Draw lines to match the cubes. Look for cubes left over."],
             f"“{a} is {word} {b}. The open side of the sign faces the greater number.”" if a != b else f"“{a} is equal to {b}: no cubes left over.”",
             [CMP(a, b), NT10()])


L["prereq"][2]["guide"] = gd(**{**L["prereq"][2]["guide"].kw, "tools": [CMP(3, 7)]})
L["exit"][0]["guide"] = gd(**{**L["exit"][0]["guide"].kw, "tools": [CMP(3, 8), CMP(7, 7)]})
L["exit"][1]["guide"] = gd(**{**L["exit"][1]["guide"].kw, "tools": [NT10(marker=8)]})
add_support(L, {
    "prereq": [
        S(["Build a tower of 6 cubes.", "Take each cube off as you count: 1 to 6."], ["Draw 6 squares in a tower.", "Number them from the bottom: 1 to 6."],
          "“The last number we say tells how many: 6.”", [{"k": "counters", "n": 6}]),
        S(["Build towers of 3 and 7 cubes.", "Stand them side by side.", "Match the cubes. The 7 tower has 4 left over."], ["Draw 3 squares and 7 squares side by side.", "Ring the taller tower."],
          "“7 is more cubes than 3, so the 7 tower has more.”", [CMP(3, 7)]),
        S(["Hold up the 3 sign cards: &lt;, &gt;, =.", "Put 3 cubes and 7 cubes either side of &lt;.", "Read it: “3 is less than 7.”"],
          ["Draw a small tower, then a tall tower.", "Draw &lt; between them: the open side faces the tall tower."],
          "“&lt; means less than. The small, closed side is next to the smaller number.”", [CMP(3, 7)]),
    ],
    "ido": [
        TW(4, 7, "less than"),
        S(["Match the word cards five and two to number cards 5 and 2.", "Build towers of 5 and 2 cubes.", "Say: “5 is greater than 2.”"],
          ["Write 5 under five and 2 under two.", "Draw 5 dots and 2 dots. Match them: 3 left over."], "“five is 5. 5 is greater than 2, so the open side faces 5.”",
          [CMP(5, 2), {"k": "numcards", "from": 0, "to": 10}]),
        TW(3, 3, "equal to"),
    ],
    "wedo": [
        S(["Put 8 counters on one ten frame and 6 on another.", "Compare the empty boxes: 2 and 4."], ["Draw 2 ten frames with 8 and 6 dots.", "Match the dots row by row. 2 are left over."],
          "“8 has 2 more than 6, so 8 is greater than 6.”", [{"k": "tenframe", "count": 8, "frames": 2, "count2": 6}, CMP(8, 6)]),
        S(["Build each card with 2 cube towers.", "Check the sign against the towers.", "3 and 6: the 6 tower is taller, so 3 &gt; 6 is false."],
          ["Draw dots for 3 and 6.", "Match them. 3 left over on the 6 side."], "“A card is true only when the sign matches the towers. 3 is less than 6.”",
          [CMP(8, 4), CMP(3, 6), CMP(7, 10)]),
        S(["Put a counter on each car.", "Pair a top car with a bottom car.", "2 bottom cars have no partner: 5 is more."], ["Draw 3 dots and 5 dots in 2 rows.", "Draw lines to pair them. Ring the 2 left over."],
          "“3 is less than 5, so we write 3 &lt; 5.”", [CMP(3, 5), NT10(marker=3)]),
        S(["Build a tower of 4.", "Build a shorter tower: 3, 2, 1 or none.", "Say: “4 is greater than ___.”"], ["Draw a track 0 to 10. Ring 4.", "Color a number before 4."],
          "“Every number before 4 is less than 4. There is more than 1 answer.”", [NT10(marker=4), {"k": "counters", "n": 4}]),
    ],
    "youdo": [
        TW(4, 5, "less than"),
        TW(5, 9, "less than"),
        S(["Put 7 counters on each of 2 ten frames.", "Match them row by row: none left over."], ["Draw 2 frames with 7 dots each.", "Pair the dots. None left over."],
          "“Same number, no counters left over: 7 = 7.”", [{"k": "tenframe", "count": 7, "frames": 2, "count2": 7}, CMP(7, 7)]),
        S(["Put 6 counters on a ten frame. Leave the other frame empty.", "Show an empty hand for 0."], ["Draw 6 dots and an empty frame.", "Write 0 under the empty frame."],
          "“0 is none. 6 is more than none, so 6 &gt; 0.”", [{"k": "tenframe", "count": 6, "frames": 2, "count2": 0}, CMP(6, 0)]),
        S(["Put a counter on 1 and on 2 on a track.", "Then on 9 and on 4. The one further along is greater."], ["Draw a track 0 to 10.", "Ring each pair. Point to the one further along."],
          "“Further along the track is greater: 1 &lt; 2 and 9 &gt; 4.”", [CMP(1, 2), CMP(9, 4), NT10()]),
        S(["Match the word card seven to the number card 7.", "Build 2 towers of 7."], ["Write 7 under seven.", "Draw 2 towers of 7: same height."], "“seven is 7, so 7 is equal to seven.”",
          [CMP(7, 7), {"k": "numcards", "from": 0, "to": 10}]),
        S(["Build a tower of 5.", "Build every shorter tower: 4, 3, 2, 1 and none."], ["Draw a track 0 to 10. Ring 5.", "Color every number before 5."],
          "“5 is greater than every number before it: 0, 1, 2, 3 and 4.”", [NT10(marker=5)]),
        S(["Build a tower of 2. Make a shorter one: 1 or none.", "Build a tower of 9. Make one the same: 9."], ["Draw a track. Ring 2. Color 0 and 1.", "Draw 2 towers of 9."],
          "“Less than 2 is 0 or 1. Equal to 9 is 9.”", [NT10(marker=2), CMP(9, 9)]),
    ],
    "exit": [
        S(["Build towers of 3 and 8, then 7 and 7.", "Compare each pair side by side."], ["Draw dots for each pair.", "Match them. Look for dots left over."],
          "“3 is less than 8. 7 is equal to 7.”", [CMP(3, 8), CMP(7, 7)]),
        S(["Build a tower of 8.", "Build towers of 9, 7, 8 and 2. Keep the shorter ones."], ["Draw a track 0 to 10. Ring 8.", "Color the numbers before 8."],
          "“8 is greater than 7 and 2. It is not greater than 8 or 9.”", [NT10(marker=8)]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we count 7 balls.", steps=["Touch each ball once.", "Say one number for each ball.", "Write the last number: 7."],
       point="The last number we say tells how many: 7.", ell="Frame: “There are 7 balls.”",
       tier2="Move a counter onto each ball as you count.", watch="Counting a ball twice. Response: “Touch each ball once.”",
       tools=[{"k": "objects", "kind": "ball", "n": 7}],
       support=S(["Put 7 balls or counters in a line.", "Move each one as you count: 1 to 7."], ["Draw 7 dots on a ten frame.", "Check off each dot as you count."],
                 "“The last number tells how many: 7.”", [{"k": "tenframe", "count": 7}])),
    gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round shape with no corners.", "Circle it."],
       point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
       tier2="Trace each shape with a finger. Feel for corners.", watch="Circling the square. Response: “Does it have corners?”",
       tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "hideNames": True}],
       support=S(["Hold a square, a circle and a triangle block.", "Roll each one. Only the circle rolls all the way."], ["Draw a circle.", "Run a finger around it: no corners."],
                 "“A circle is round with no corners.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    gd(intro="In this box 1 more frog comes.", steps=["Count the frogs: 4.", "Add 1 more.", "Say the next number: 5. Write 5."],
       point="1 more is the next number when we count.", ell="Frame: “4 and 1 more is 5.”",
       tier2="Use 4 counters. Add 1 and count again.", watch="Writing 4. Response: “1 more came. Count again.”",
       tools=[{"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}],
       support=S(["Put 4 counters for the frogs.", "Add 1 more counter. Count: 5."], ["Draw 4 dots. Draw 1 more dot.", "Count all: 5."],
                 "“1 more than 4 is 5.”", [{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 4, "hide": [5]}])),
    gd(intro="In this box we read a number line.", steps=["Find 10 at the start.", "Count the tick marks: 11, 12, 13.", "Write 13."],
       point="Each tick mark is 1 more. We count on from 10 to the arrow.", ell="Frame: “The arrow is on 13.”",
       tier2="Put a finger on 10 and jump along the tick marks.", watch="Writing 12 or 31. Response: “Count each tick mark once: 11, 12, 13.”",
       tools=[{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 13, "show": "?"}], "answer": 13}],
       support=S(["Make a floor line 10 to 20 with tape.", "Stand on 10. Jump and count: 11, 12, 13."], ["Draw a line 10 to 20 with tick marks.", "Jump from 10 to the arrow, counting each tick mark."],
                 "“3 jumps after 10 is 13.”", [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 13, "show": "?"}], "answer": 13},
                                               {"k": "tenframe", "count": 13, "frames": 2}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 7}, {"k": "countmat", "n": 7, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "hideNames": True}, {"k": "sorter", "items": ["square", "circle", "triangle"], "groups": ["curved", "straight sides"]}],
        [{"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}, {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2, "parts": [4, 1]}, {"k": "tenframe", "count": 5}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 13, "show": "?"}], "answer": 13}, {"k": "numbertrack", "from": 10, "to": 20}],
    ],
    "prereq": [
        [{"k": "counters", "n": 6}, {"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 6}],
        [{"k": "compare", "a": 3, "b": 7}, {"k": "matchline", "a": 3, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 7]}],
        [{"k": "compare", "a": 3, "b": 7}, {"k": "matchline", "a": 3, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 7]}],
    ],
    "ido": [
        [{"k": "compare", "a": 4, "b": 7}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [4, 7]}],
        [{"k": "compare", "a": 5, "b": 2}, {"k": "matchline", "a": 5, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 2]}],
        [{"k": "compare", "a": 3, "b": 3}, {"k": "matchline", "a": 3, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 3]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 8, "b": 6}, {"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [8, 6]}],
        [{"k": "compare", "a": 3, "b": 6}, {"k": "matchline", "a": 3, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 6]}],
        [{"k": "compare", "a": 3, "b": 5}, {"k": "matchline", "a": 3, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 5]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 4}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4]}, {"k": "numcards", "from": 0, "to": 10}],
    ],
    "youdo": [
        [{"k": "compare", "a": 4, "b": 5}, {"k": "matchline", "a": 4, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [4, 5]}],
        [{"k": "compare", "a": 5, "b": 9}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 9]}],
        [{"k": "compare", "a": 7, "b": 7}, {"k": "matchline", "a": 7, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [7, 7]}],
        [{"k": "compare", "a": 6, "b": 0}, {"k": "matchline", "a": 6, "b": 0, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [6, 0]}],
        [{"k": "compare", "a": 9, "b": 4}, {"k": "matchline", "a": 9, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [9, 4]}],
        [{"k": "numcards", "from": 0, "to": 10}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 5}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5]}, {"k": "numcards", "from": 0, "to": 10}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 2}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [2]}, {"k": "numcards", "from": 0, "to": 10}],
    ],
    "exit": [
        [{"k": "compare", "a": 3, "b": 8}, {"k": "matchline", "a": 3, "b": 8, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 8]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 8}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [8]}, {"k": "numcards", "from": 0, "to": 10}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 7, "kind": "ball", "layout": "line"}, {"k": "tenframe", "count": 7}),
        ({"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "hideNames": True}, {"k": "sorter", "items": ["square", "circle", "triangle"], "groups": ["curved", "straight sides"]}),
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 10}, {"k": "numbertrack", "from": 10, "to": 20}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [1, 2, 3, 4, 5, 6]}, {"k": "counters", "n": 6}),
        ({"k": "cube", "towers": [3, 7]}, {"k": "cube", "n": 3}),
        ({"k": "cube", "n": 3}, {"k": "cube", "towers": [3, 7]}),
    ],
    "ido": [
        ({"k": "cube", "n": 4}, {"k": "cube", "towers": [2, 4, 7]}),
        ({"k": "cube", "towers": [5, 2]}, {"k": "compare", "a": 5, "b": 2}),
        ({"k": "cube", "n": 3}, {"k": "cube", "towers": [2, 3, 3]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 2}),
        ({"k": "cube", "n": 2}, {"k": "compare", "a": 3, "b": 6}),
        ({"k": "compare", "a": 3, "b": 5}, {"k": "matchline", "a": 3, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}),
        ({"k": "cube", "n": 4}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 4}),
    ],
    "youdo": [
        ({"k": "cube", "n": 4}, {"k": "cube", "towers": [2, 4, 5]}),
        ({"k": "cube", "n": 5}, {"k": "cube", "towers": [2, 5, 9]}),
        ({"k": "tenframe", "count": 7}, {"k": "compare", "a": 7, "b": 7}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "numbertrack", "from": 1, "to": 2}, {"k": "numbertrack", "from": 0, "to": 10}),
        ({"k": "cube", "n": 7}, {"k": "numcards", "from": 0, "to": 10}),
        ({"k": "cube", "n": 5}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}),
        ({"k": "cube", "n": 2}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 2}),
    ],
    "exit": [
        ({"k": "cube", "towers": [3, 8, 7, 7]}, {"k": "compare", "a": 3, "b": 8}),
        ({"k": "cube", "n": 8}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 8}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'ball', 'n': 7}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'line', 'parts': [4, 1]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [{'at': 13, 'show': '?'}], 'answer': 13}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6}),
        dict(mode='point', prompt='Point to the tower with more cubes.', at=2, correct_when='Points to the 2nd tower (7 cubes)', tool={'k': 'compare', 'a': 3, 'b': 7}),
        dict(mode='point', prompt='Point to the sign for less than.', correct_when='Points to <', tool={'k': 'compare', 'a': 3, 'b': 7}),
    ],
    "ido": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='4 is ___ 7.', correct_when='Says it: 4 is less than 7. 4 < 7', tool={'k': 'compare', 'a': 4, 'b': 7}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='five is ___ two.', correct_when='Says it: five is greater than two. 5 > 2', tool={'k': 'compare', 'a': 5, 'b': 2}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='3 is ___ 3.', correct_when='Says it: 3 is equal to 3. 3 = 3', tool={'k': 'compare', 'a': 3, 'b': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='8 is ___ 6.', correct_when='Says it: 8 > 6 (8 is greater than 6)', tool={'k': 'compare', 'a': 8, 'b': 6}),
        dict(mode='point', prompt='Point to the false card.', correct_when='Points to 3 > 6 is false. 3 is less than 6.', tool={'k': 'compare', 'a': 3, 'b': 6}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='3 is ___ 5.', correct_when='Says it: 3 < 5 (3 is less than 5)', tool={'k': 'compare', 'a': 3, 'b': 5}),
        dict(mode='say', prompt='Say the numbers.', frame='Make 4 > ___ true.', correct_when='Says it (or points while the adult says it): 3, 2, 1 or 0 (any one)', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: 4 is less than 5.', tool={'k': 'compare', 'a': 4, 'b': 5}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='5 is ___ 9.', correct_when='Says it: 5 < 9 (5 is less than 9)', tool={'k': 'compare', 'a': 5, 'b': 9}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='7 is ___ 7.', correct_when='Says it: 7 = 7 (7 is equal to 7)', tool={'k': 'compare', 'a': 7, 'b': 7}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='6 is ___ 0.', correct_when='Says it: 6 > 0 (6 is greater than 0)', tool={'k': 'compare', 'a': 6, 'b': 0}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='1 is ___ 2.', correct_when='Says it: 1 < 2 · 9 > 4 (1 is less than 2)', tool={'k': 'compare', 'a': 9, 'b': 4}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='7 is ___ seven.', correct_when='Says it: 7 is equal to seven.', tool={'k': 'numcards', 'from': 0, 'to': 10}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to 0, 1, 2, 3 and 4', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 5}),
        dict(mode='say', prompt='Say the numbers.', frame='0 or 1 · ___', correct_when='Says it (or points while the adult says it): 0 or 1 · 9', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='3 is ___ 8.', correct_when='Says it: 3 < 8 · 7 = 7 (3 is less than 8)', tool={'k': 'compare', 'a': 3, 'b': 8}),
        dict(mode='tap', card='number', prompt='Point to the numbers it could be.', choices=[9, 7, 8, 2], answers=[7, 2], correct_when='Points to 7 and 2', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 8}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _tw(a, b, stars=None, done=False):
    """the I Do 1 type: 2 cube towers with a write-in circle; write <, > or =. done: the words are written, students write the sign."""
    word = "less than" if a < b else "greater than" if a > b else "equal to"
    sign = "&lt;" if a < b else "&gt;" if a > b else "="
    work = (fr(f"{a} is {word} {b}.") if done else "") + big(f"{a} {{B}} {b}")
    p = dict(prompt="Count the cubes. Write &lt;, &gt; or =." if done else "Count. Write &lt;, &gt; or =.", svg=towers_sym(a, b), work=work, a=f"{a} {sign} {b}")
    if stars: p["stars"] = stars
    best = [CMP(a, b), {"k": "matchline", "a": a, "b": b, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [a, b]}]
    tools = ({"k": "cube", "towers": [a, b]}, CMP(a, b))
    np = dict(mode='say', prompt='Say greater than, less than or equal to.', frame=f'{a} is ___ {b}.',
              correct_when=f'Says it: {a} {sign.replace("&lt;", "<").replace("&gt;", ">")} {b} ({a} is {word} {b})', tool=CMP(a, b))
    return p, TW(a, b, word), best, tools, np, word


_MORE = "Reteach the prerequisite: more and fewer. Build 2 real towers side by side: which is taller?"
_SIGN = "Reteach the prerequisite: the signs. Match sign cards to word cards: less than, greater than, equal to."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 6 and 9 cubes, “6 is less than 9.” is written; students write the sign
p, sup, best, tools, np, word = _tw(6, 9, done=True)
p["notes"] = "Partly worked: the towers are counted and “6 is less than 9.” is written. Students draw &lt; in the circle."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="6 is less than 9. The open side of the sign faces 9: 6 < 9.",
                 steps=["Read the first line together: 6 is less than 9.", "Point to the greater number: 9. The open side faces 9.", "Students draw < in the circle."],
                 say="“6 is less than 9. Which way does the sign open?”", student="“6 is less than 9.”",
                 ell="Frame: “6 is less than 9.” Show the open side with your hands.", tier2="Build both towers with real cubes.",
                 watch="Drawing >. Response: “Which number is greater? The open side faces it.”", stuck=_SIGN, tools=[CMP(6, 9)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (2 towers, write <, > or =): 5 and 9, and new 8 and 3, 2 and 6
move(L, "youdo", 1, 0)
for (a, b), at in (((8, 3), 1), ((2, 6), 2)):
    p, sup, best, tools, np, word = _tw(a, b, stars=1)
    add_problem(L, "youdo", p,
                dict(intro=f"In this problem we compare {a} cubes and {b} cubes.", point=f"★ {a} is {word} {b}. The open side faces the greater number.",
                     steps=[f"Count each tower: {a} and {b}.", f"Say: “{a} is {word} {b}.”", "Draw the sign."],
                     tell="“Say it first. Then draw the sign.”", ell=f"Frame: “{a} is {word} {b}.”", tier2="Build both towers with real cubes.",
                     watch="Drawing the sign the wrong way. Response: “Which number is greater? The open side faces it.”", stuck=_SIGN, tools=[CMP(a, b)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [("“Touch each cube once. How many?”", "Reteach the prerequisite: touch and count. Move each cube as you count."), ("“Count each tower. Which has more?”", None),
               ("“Which sign is less than?”", "Reteach the prerequisite: the words greater and less. Point to the taller tower: greater.")],
    "ido": [(None, _MORE), (None, "Reteach the prerequisite: number words. Match the word cards one to ten to number cards."), (None, _MORE)],
    "wedo": [(None, None), ("“Count each frame. Say it, then write the sign.”", _MORE), ("“Build each card with cubes. Is it true?”", _SIGN),
             ("“Match the cars. Which row has more?”", "Reteach the prerequisite: 1 to 1 matching. Draw lines from the top row to the bottom row."),
             ("“4 is greater than what? Find a number less than 4.”", "Reteach the prerequisite: numbers less than 4. Count back on a track: 3, 2, 1, 0.")],
    "youdo": [(None, _SIGN), (None, None), (None, None), (None, _MORE), (None, _MORE), (None, "Reteach the prerequisite: 0 means none. Show an empty ten frame."),
              (None, _SIGN), (None, "Reteach the prerequisite: number words. Match seven to 7 with a word card."),
              (None, "Reteach the prerequisite: numbers less than 5. Count back on a track from 5."), (None, _SIGN)],
    "exit": [("“Read it yourself. Say it, then write the sign.”", _SIGN), ("“Read it yourself. Which numbers are less than 8?”", "Reteach the prerequisite: count back from 8 on a 0 to 10 track.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “2 towers, write the sign” problems
