"""Grade 3 · Order decimals (support block on the G4 calendar).
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 6 teaching slides, worksheet, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: numbers lined up in one Ones / Tenths / Hundredths chart
with the deciding column highlighted, a 0 to 2 number line with lettered points, number cards to order.
Test formats: 3-option multiple choice, circle all that apply, true or false with "Explain why".
Year build yb50 (24 Nov)."""
import svg
from lessons import lines, yes_no
from defs._yb37 import fr, frs, big, calc, Wm, sf, choices, tf_rows, mc, pick, big_boxes, finish
from defs._yb42_dec import pvrows, nline, cards
from defs._yb18 import N, attach, finish_warm, guide, gd

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
COLS = ("O", "t", "h")
B4 = "{B}, {B}, {B}, {B}"

WARM4 = [
    calc("54 ÷ 6 =", "9", "Division", "fluency"),
    Wm(f'Write the number of tenths.{big("0.7 = {B} tenths")}', "7", "0.7 = ___ tenths", "Decimals", "last week"),
    Wm(f'Find the perimeter.<br>A rectangle is 6 cm long<br>and 3 cm wide.{big("{B} cm")}', "18 cm",
       "A rectangle is 6 cm by 3 cm. Find the perimeter.", "Perimeter", "last month"),
    calc("602 − 245 =", "357", "Subtraction", "last term"),
]

L = dict(
    id="G3_Order_decimals", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "decimalgrid", "counters"],
    grade="Grade 3",
    title="Order decimals",
    ican="I can order decimals from smallest to greatest and from greatest to smallest.",
    ccss="4.NF.C.7",
    wrm="WRM Year 4 · Summer Block 1 · Step 6",
    prereq=[
        dict(q=big("6.19 {B} 4.76") + "<p>Write &lt; or &gt;.</p>", a="&gt;", slide="Write < or >. 6.19 ___ 4.76"),
        dict(q="Circle the greater number." + choices(["2.31", "2.38"]), a="2.38", slide="Which is greater: 2.31 or 2.38?"),
        dict(q="Circle the smallest." + choices(["257", "252", "207", "527"]), a="207", slide="Which is the smallest: 257, 252, 207, 527?"),
    ],
    intro=dict(
        vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
        svg=pvrows(["5.21", "3.36", "4.23", "3.53"], cols=COLS, hl="O", cw=120, rh=54, fs=36),
        rule="Find the smallest. Write it. Cross it out. Do it again. Ascending: 3.36, 3.53, 4.23, 5.21.",
        stem="___ is the smallest because the ___ digit is less. I cross it out.",
    ),
    ido=[
        dict(prompt="Order in descending order.", svg=pvrows(["1.68", "1.35", "1.32", "1.18"], cols=COLS, hl="t", cw=120, rh=54, fs=36),
             work=big(B4), a="1.68, 1.35, 1.32, 1.18"),
        dict(prompt="Order in ascending order.", svg=pvrows(["5.21", "3.36", "4.23", "3.53"], cols=COLS, hl="O", cw=120, rh=54, fs=36),
             work=big(B4), a="3.36, 3.53, 4.23, 5.21"),
    ],
    wedo=[
        dict(prompt="Write the numbers A, B, C and D. Order them in ascending order.", wide=True,
             svg=nline(0, 2, 20, dp=1, labels={0, 10, 20}, mid=10, letters={0.3: "A", 1.4: "B", 0.8: "C", 1.1: "D"}, w=700, fs=24),
             work=big(B4), a="0.3, 0.8, 1.1, 1.4"),
        dict(prompt="Nouf orders in ascending order. Is Nouf right? Write the correct order.",
             svg=svg.speech("Nouf", "0.07, 0.36,|1.56, 0.98", 190), work=yes_no() + big(B4), a="No. 0.07, 0.36, 0.98, 1.56"),
        dict(prompt="Order in descending order.", svg=cards(["1.42", "4.12", "1.24", "2.41"]), work=big(B4), a="4.12, 2.41, 1.42, 1.24"),
    ],
    youdo=[
        dict(stars=1, prompt="Order in ascending order.", svg=cards(["2.38", "0.97", "1.45", "1.81"]), work=big(B4), a="0.97, 1.45, 1.81, 2.38"),
        dict(stars=1, prompt="Write &lt; or &gt;. Then circle the order.", work=big("3.2 {B} 3.8 {B} 3.9") + fr(pick("ascending", "descending")),
             a="&lt;, &lt;. ascending"),
        dict(stars=1, prompt="Order in descending order.", svg=cards(["0.64", "0.71", "0.09", "0.46"]), work=big(B4), a="0.71, 0.64, 0.46, 0.09"),
        dict(stars=2, prompt="Which list is in ascending order? Circle it.", work=mc(["4.2, 4.17, 4.08", "4.08, 4.17, 4.2", "4.17, 4.08, 4.2"]),
             a="b) 4.08, 4.17, 4.2"),
        dict(stars=2, prompt="Circle all the numbers between 1.5 and 2.", work=choices(["1.05", "1.62", "2.1", "1.9", "1.48"]), a="1.62 and 1.9"),
        dict(stars=2, wide=True, prompt="True or false? 0.9, 0.45, 0.3 is in descending order. Explain why.",
             work=tf_rows("0.9, 0.45, 0.3") + fr("because") + lines(1), a="True. 9 tenths, then 4 tenths, then 3 tenths: greatest first."),
        dict(stars=3, wide=True, prompt="Running times in seconds: Amir 12.07, Huda 12.70, Omar 12.17, Sara 12.71. The smallest time is the fastest. Order the names from fastest to slowest.",
             work=lines(1), a="Amir, Omar, Huda, Sara"),
        dict(stars=3, prompt="Write a number to complete the ascending order. Explain how you know.", work=fr("1.25, {B}, 1.4, 1.62") + lines(1),
             a="Any number from 1.26 to 1.39, for example 1.3."),
    ],
    exit=[
        dict(wide=True, prompt="Order in ascending order: 3.65, 6.53, 3.56, 5.63", work=big(B4), a="3.56, 3.65, 5.63, 6.53"),
        dict(wide=True, prompt="Order in descending order: 0.82, 0.28, 0.8", work=big("{B}, {B}, {B}"), a="0.82, 0.8, 0.28"),
    ],
)
L["student_intro"] = "In this lesson we will order decimals. We find the smallest or the greatest, then do it again."
finish_warm(L, WARM4, "Multiplication chart for box 1; a decimal grid for box 2; a ruler and squared paper for box 3; base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 6 · Order decimals"
L["guide_url"] = "https://drive.google.com/file/d/1GIKKF1DfsE9xnJSdqBBXAnEThRLlpHjr/view"
L["guide"] = guide(
    one="To order decimals we compare again and again from the greatest column: “Find the greatest (or smallest), write it, cross it out, then do it again.”",
    dnm="say the direction first: ascending = smallest first, descending = greatest first. Cross out each number once it is placed.",
    model="Numbers lined up in one place value chart, decimal points in a line; a number line for the same numbers.",
    avoid="Ordering by the hundredths digit. Comparing only the digits after the point (1.47 is not less than 0.76). Mixing up ascending and descending.",
    strands=["division (fluency)", "decimals (last week)", "perimeter (last month)", "subtraction (last term)"],
    checks=["6.19 &gt; 4.76.", "2.38 is greater than 2.31.", "207 is the smallest."],
    gate="ordering is comparing again and again. If comparing 2 decimals is shaky, reteach it on a place value chart first (Compare decimals).",
    vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
    words=["“Are we ordering ascending or descending?”", "“Which is the greatest now? How do you know?”",
           "“Which column did you compare first? Why?”", "“Cross it out so you do not use it twice.”"],
    routine="Say the direction, line up the numbers, find the greatest or smallest from the left column, write it, cross it out, repeat.",
    route=["Descending 1.68, 1.35, 1.32, 1.18: ones the same, tenths decide.", "Cross out each one as it is written.",
           "Ascending 5.21, 3.36, 4.23, 3.53: ones first, then tenths for the two 3s.", "Number line: further right is greater.",
           "Nouf ordered by the hundredths: fix it."],
    ido_watch=["<b>Orders by the last digit:</b> “Start in the greatest column. Move right only if it is equal.”",
               "<b>Uses a number twice:</b> “Cross it out when you write it.”"],
    talk="Partner A says the direction and the first number. Partner B says why. Swap for each number.",
    wedo_watch=["<b>Puts 1.56 before 0.98:</b> “Compare the ones first: 1 one or 0 ones?”", "<b>Writes descending for ascending:</b> point up and down; say the direction again."],
    stuck="Ask only “Which is the smallest now?” Place it, cross it out, then ask again.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and number lines on the tables. Read each question aloud.",
    skip="Protect: order 3 or 4 numbers from the greatest column with cross-out, in both directions. Leave the ★★★ problems until ordering is secure.",
    exits=["3.56, 3.65, 5.63, 6.53: ascending, ones then tenths.", "0.82, 0.8, 0.28: descending; 0.8 = 0.80 is less than 0.82."],
    show="Show Nouf: 0.07, 0.36, 1.56, 0.98. “What mistake did Nouf make? Fix it.” (Ones first: 0.07, 0.36, 0.98, 1.56.)",
    stems="“There are ___ ones, ___ tenths and ___ hundredths.” “This number is the smallest, so I write it first.” “I cross it out.”",
    support="Ones / Tenths / Hundredths charts, place value counters, number lines 0 to 2 in tenths.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: order, ascending, descending.",
                      point="Ordering is comparing again and again. The left column decides first, the same as with whole numbers: 3.36 and 3.53 have 3 ones, so their tenths decide.",
                      ell="Gesture: hand going up for “ascending”, down for “descending”. Choral, partner, alone.",
                      student="“3.36 is the smallest because the ones digit is less. I cross it out.”",
                      tier2="Write each number on a card. Move the cards into order, then copy them.",
                      watch="Ordering by the hundredths digit. Response: “Which column is worth the most? Start there.”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 decimals.", "The ones decide: 6 ones are more than 4 ones.", ["Compare the ones.", "6 is more.", "6.19 &gt; 4.76."],
          "Frame: “6.19 is greater than 4.76.”", "Write both in a chart.", "Writing &lt; because 7 &gt; 1. Response: “Ones first.”", tools=[PV("6.19")]),
        N("In this problem the tenths are the same.", "Ones and tenths are the same, so the hundredths decide: 1 &lt; 8.",
          ["Ones: same.", "Tenths: same.", "Hundredths: 1 and 8.", "Circle 2.38."], "Frame: “The tenths are equal, so I look at the hundredths.”",
          "Cover the hundredths, then uncover them.", "Circling 2.31 or saying equal. Response: “Look at every column.”",
          stuck="Gate: if comparing 2 decimals is not secure, reteach it first.", tools=[PV("2.38")]),
        N("In this problem we find the smallest whole number.", "527 has the most hundreds. 207 has the fewest tens, so it is the smallest.",
          ["Hundreds: 2, 2, 2, 5.", "527 is greatest.", "Tens for the 2s: 0, 5, 5.", "207 is the smallest."],
          "Frame: “The smallest is ___.”", "Write the numbers lined up in a chart.", "Writing 252 first. Response: “Compare the tens: 0 or 5?”"),
    ],
    "ido": [
        N("In this problem we order greatest first.", "All have 1 one, so the tenths decide: 6, 3, 3, 1. 1.35 and 1.32: the hundredths decide.",
          ["Ones: all 1.", "Tenths: 6 is greatest: 1.68. Cross it out.", "1.35 and 1.32: hundredths 5 &gt; 2.", "1.18 is last."],
          "Say “descending” with a hand moving down.", "Order with counters on 4 charts.", "Writing 1.18 first. Response: “Descending: greatest first.”",
          say="“Find the greatest, write it, cross it out.”", student="“1.68 is the greatest because 6 tenths is the most.”", tools=[PV("1.68")]),
        N("In this problem we order smallest first.", "The ones decide: 3, 3, 4, 5. The 2 numbers with 3 ones: tenths 3 &lt; 5.",
          ["Ones: 3.36 and 3.53 are smallest.", "Tenths: 3 &lt; 5, so 3.36 first.", "Then 3.53, 4.23, 5.21."],
          "Say “ascending” with a hand moving up.", "Cross out each number in the chart.", "Writing 5.21 first. Response: “Ascending: smallest first.”",
          student="“3.36 is the smallest because it has 3 ones and 3 tenths.”", tools=[PV("3.36")]),
    ],
    "wedo": [
        N("In this problem we use a number line.", "Numbers further right are greater: A 0.3, C 0.8, D 1.1, B 1.4.",
          ["Read each letter's number.", "Smallest is furthest left.", "Write them left to right."],
          "Frame: “A is ___.”", "Count the tenths from 0 with a finger.", "Writing 1.4 first. Response: “Ascending: start on the left.”",
          tools=[{"k": "numberline", "from": 0, "to": 2, "step": 0.1}]),
        N("In this problem we check Nouf.", "Nouf forgot the ones: 1.56 has 1 one, so it is greatest. 0.07, 0.36, 0.98, 1.56.",
          ["Compare the ones: only 1.56 has 1 one.", "So 1.56 goes last.", "Tenths for the rest: 0, 3, 9."],
          "Frame: “Nouf is not right because ___.”", "Write the 4 numbers in a chart.", "Agreeing with Nouf. Response: “Compare the ones first.”",
          tools=[PV("1.56")]),
        N("In this problem we order greatest first.", "Ones: 4, 2, 1, 1. 1.42 and 1.24: tenths 4 &gt; 2.",
          ["4.12 is greatest.", "Then 2.41.", "1.42 and 1.24: tenths decide.", "4.12, 2.41, 1.42, 1.24."],
          "Point to each card as you say it.", "Move the cards into order.", "Ordering 1.42 and 1.24 by the 2s and 4s at the end. Response: “Tenths first.”",
          tools=[PV("4.12")]),
    ],
    "youdo": [
        N("In this problem we order smallest first.", "The ones decide: 0, 1, 1, 2. 1.45 and 1.81: tenths 4 &lt; 8.",
          ["Compare the ones.", "Same ones? Compare the tenths.", "Write the smallest first. Cross it out."], "Say “ascending” with a hand moving up.",
          "Write the numbers in a chart.", "Writing 2.38 first. Response: “Ascending: smallest first.”", tell="“Cross out each number when you write it.”",
          tools=[PV("0.97")]),
        N("In this problem we compare and name the order.", "3.2 &lt; 3.8 &lt; 3.9: getting greater, so ascending.",
          ["Compare 3.2 and 3.8.", "Compare 3.8 and 3.9.", "Getting greater: ascending."], "Frame: “The numbers get greater, so it is ascending.”",
          "Use a number line from 3 to 4.", "Circling descending. Response: “Are they getting greater or smaller?”", tell="“Ascending goes up.”",
          tools=[{"k": "numberline", "from": 3, "to": 4, "step": 0.1}]),
        N("In this problem we order greatest first.", "All have 0 ones, so the tenths decide: 7, 6, 4, 0.",
          ["Look at the tenths.", "Greatest first: 0.71.", "Then 0.64, 0.46, 0.09."], "Say “descending” with a hand moving down.",
          "Shade each on a decimal grid.", "Writing 0.09 first. Response: “Descending: greatest first.”", tell="“Look at the tenths first.”",
          tools=[{"k": "decimalgrid", "shaded": 71}]),
        N("In this problem we choose the ascending list.", "Ascending is smallest first: 4.08 &lt; 4.17 &lt; 4.2 (0, 1, 2 tenths).",
          ["Compare the tenths in each list.", "Look for 0, then 1, then 2 tenths.", "Circle b."], "Read each list aloud.", "Write 4.2 as 4.20 in a chart.",
          "Circling a (more digits looks bigger). Response: “4.2 has 2 tenths. That is the most.”", tell="“Check every number in the list.”",
          tools=[PV("4.08")]),
        N("In this problem we circle all that apply.", "Between 1.5 and 2 means 1 one and more than 5 tenths: 1.62 and 1.9.",
          ["Ones must be 1.", "Tenths must be more than 5.", "Circle 1.62 and 1.9."], "Frame: “___ is between 1.5 and 2.”",
          "Use a number line from 1 to 2.", "Circling 1.05. Response: “Compare the tenths: 0 or 5?”", tell="“More than one answer can be right.”",
          tools=[{"k": "numberline", "from": 1, "to": 2.2, "step": 0.1}]),
        N("In this problem we decide true or false.", "9 tenths, 4 tenths, 3 tenths: greatest first, so it is descending: true.",
          ["Compare the tenths.", "Are they getting smaller?", "Circle True or False.", "Write why."], "Frame: “It is true because ___.”",
          "Shade each on a decimal grid.", "False because 0.45 has more digits. Response: “Tenths first.”", tell="“Use a column name in your reason.”",
          tools=[{"k": "decimalgrid", "shaded": 45}]),
        N("In this problem we order running times.", "The smallest time is the fastest. Ones are all 12, so tenths decide: 0, 1, 7, 7; then hundredths 0 &lt; 1.",
          ["Ones: all 12.", "Tenths: 0 (Amir), 1 (Omar), 7, 7.", "Huda 12.70 and Sara 12.71: hundredths.", "Amir, Omar, Huda, Sara."],
          "Pre-teach “fastest” = smallest time.", "Write the 4 times in a chart.", "Putting Sara first (biggest number). Response: “Fastest is the smallest time.”",
          tell="“Order the numbers. Then write the names.”", reveals="Orders in context. Skip if overloaded.", tools=[PV("12.07")]),
        N("In this problem we find a missing number.", "It must be greater than 1.25 and less than 1.4, for example 1.3.",
          ["Look before and after the box.", "Choose a number in between.", "Check both."], "Frame: “___ is between 1.25 and 1.4.”",
          "A number line from 1.2 to 1.5.", "Writing 1.5. Response: “Is it less than 1.4?”", tell="“Check it fits between its 2 neighbors.”",
          reveals="Uses place value to build a number. Skip if overloaded.", tools=[{"k": "numberline", "from": 1.2, "to": 1.5, "step": 0.01}]),
    ],
    "exit": [
        N("In this problem we order smallest first.", "3.56, 3.65, 5.63, 6.53.", ["Ones first.", "Tenths for the 3s."], "Read it aloud.", "Allow a chart.",
          "Ordering 3.65 before 3.56. Note it; reteach tenths first.", reveals="Orders ascending from the greatest column."),
        N("In this problem we order greatest first.", "0.82, 0.8, 0.28.", ["Tenths: 8, 8, 2.", "0.82 and 0.80: hundredths 2 &gt; 0."], "Read it aloud.", "Allow a chart.",
          "Putting 0.8 last (fewer digits). Note it for tomorrow.", reveals="Rejects “more digits is bigger”."),
    ],
})
big_boxes(L)
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wdiv, wsub, PVD, DG, NL, GRID, CMP  # noqa: E402


def order(nums, up=True, extra=None):
    """support card: order decimals (strings)."""
    s = sorted(nums, key=float, reverse=not up)
    lo, hi = float(min(nums, key=float)), float(max(nums, key=float))
    return S(["Write each number on a card. Build each with ones, tenths and hundredths counters.", "Sort by the ones first. Same ones? Sort by the tenths, then the hundredths.",
              ("Smallest first: " if up else "Greatest first: ") + ", ".join(s) + "."],
             ["Write all the numbers in an O t h chart, one under the other. Line up the points.", "Ring the first column that is different."],
             "“Compare from the left. Ones, then tenths, then hundredths.”", [PVD(s[0]), PVD(s[-1])], extra)


done(L, warm=[
    wdiv(54, 6),
    W("In this box we write 0.7 as tenths.", ["0.7 has 0 ones.", "The 7 is in the tenths column.", "0.7 = 7 tenths."],
      "The first place after the point is tenths.", "Frame: “0.7 is ___ tenths.”", "Shade 7 parts of a tenths strip.",
      "Writing 70 or 0.7 tenths. Response: “How many tenths? Count the shaded parts.”", [DG(7, grid=10)],
      S(["Fold a strip into 10 parts. Shade 7.", "Count the shaded tenths: 7."], ["Draw an O t chart: 0, 7.", "The 7 is in the tenths."], "“0.7 is 7 tenths.”", [DG(7, grid=10)])),
    W("In this box we find the perimeter of a rectangle 6 cm by 3 cm.", ["Label all 4 sides: 6, 3, 6, 3.", "Add them: 6 + 3 + 6 + 3.", "18 cm."],
      "Perimeter is the distance all the way around.", "Frame: “The perimeter is ___ cm.”", "Draw the rectangle on cm grid paper and count around the edge.",
      "Writing 9 (2 sides) or 18 squares inside. Response: “Walk a finger around the edge.”", [GRID(6, 3)],
      S(["Make the rectangle with straws: 2 of 6 cm and 2 of 3 cm.", "Lay them end to end: 18 cm."], ["Draw the rectangle. Write 6, 3, 6, 3 on the sides.", "Check off each side as you add it."], "“All 4 sides.”", [GRID(6, 3)])),
    wsub(602, 245),
], sup={
    "prereq": [
        S(["Build 6.19 and 4.76 with counters.", "Compare the ones: 6 > 4."], ["Write both in an O t h chart.", "Ring the ones."], "“Compare the ones first.”", [PVD("6.19"), PVD("4.76")]),
        S(["Build 2.31 and 2.38 with counters.", "Ones and tenths are the same. Hundredths: 1 < 8."], ["Write both in the chart.", "Ring the hundredths."], "“Same ones, same tenths: compare hundredths.”", [PVD("2.31"), PVD("2.38")]),
        S(["Build each number with base 10 blocks.", "Sort by the hundreds: 207, 252, 257 have 2 hundreds. Then the tens: 207 has 0 tens."], ["Write the numbers in an H T O chart.", "Ring the first different column."], "“Compare from the biggest place.”", [CMP(207, 252)]),
    ],
    "ido": [order(["1.68", "1.35", "1.32", "1.18"], up=False), order(["3.36", "3.53", "4.23", "5.21"])],
    "wedo": [
        S(["Make a floor line from 0 to 2 in tenths.", "Stand on each arrow. Read the mark: 0.3, 0.8, 1.1, 1.4."], ["Draw the line. Write each tenth.", "Left to right is ascending."], "“Further right is greater.”", [NL(0, 2, 0.1, labels="all", decimals=1, marks=[0.3, 0.8, 1.1, 1.4])]),
        order(["0.07", "0.36", "0.98", "1.56"]),
        order(["4.12", "2.41", "1.42", "1.24"], up=False),
    ],
    "youdo": [
        order(["0.97", "1.45", "1.81", "2.38"]),
        S(["Make a floor line from 3 to 4 in tenths.", "Stand on each number. Smaller numbers are on the left."], ["Draw the line. Mark each number.", "Left to right is ascending."], "“Further right is greater.”", [NL(3, 4, 0.1, labels="all", decimals=1)]),
        order(["0.71", "0.64", "0.46", "0.09"], up=False),
        order(["4.08", "4.17", "4.2"]),
        S(["Make a floor line from 1 to 2.2. Put sticky notes on 1.5 and 2.", "Stand on each number: is it between the notes?"], ["Draw the line. Mark 1.5 and 2.", "Circle the numbers between them."], "“Between 1.5 and 2.”", [NL(1, 2.2, 0.1, labels="all", decimals=1, marks=[1.5, 2])]),
        order(["0.9", "0.45", "0.3"], up=False),
        order(["12.07", "12.70", "12.17", "12.71"], extra="The smallest time is the fastest: Amir, Omar, Huda, Sara."),
        S(["Make a floor line from 1.2 to 1.5.", "Stand on the 2 numbers you are given. Step to a mark between them."], ["Draw the line in hundredths. Mark the 2 numbers.", "Write a number for one mark between them."], "“Bigger than the first, smaller than the last.”", [NL(1.2, 1.5, 0.01, labels="ends", decimals=2, marks=[1.25, 1.4])]),
    ],
    "exit": [order(["3.65", "6.53", "3.56", "5.63"]), order(["0.82", "0.28", "0.8"], up=False)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "barmodel", "mode": "group", "total": 54, "groups": 6, "each": 9}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "grid", "cols": 6, "rows": 3}, {"k": "areatiles", "cols": 6, "rows": 3}, {"k": "geoboard", "size": 6}],
        [{"k": "base10", "a": 602, "b": 245, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 602, "b": 245, "mode": "steps"}, {"k": "pvchart", "digits": 602}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.19"}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.19, "show": "?", "answer": "6.19"}]}, {"k": "zoomline", "n": 6.19, "from": 6, "to": 7, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.38"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.38, "show": "?", "answer": "2.38"}]}, {"k": "zoomline", "n": 2.38, "from": 2, "to": 3, "levels": 2}],
        [{"k": "compare", "a": 207, "b": 252, "towers": False}, {"k": "numberline", "from": 200, "to": 260, "step": 10, "labels": "ends", "marks": [207, 252]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 207}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.68"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.68, "show": "?", "answer": "1.68"}]}, {"k": "zoomline", "n": 1.68, "from": 1, "to": 2, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.36"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.36, "show": "?", "answer": "3.36"}]}, {"k": "zoomline", "n": 3.36, "from": 3, "to": 4, "levels": 2}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1}, {"k": "zoomline", "n": 0.3, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.56"}, {"k": "decimalgrid", "grid": 100, "shaded": 7}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.56, "show": "?", "answer": "1.56"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.12"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.12, "show": "?", "answer": "4.12"}]}, {"k": "zoomline", "n": 4.12, "from": 4, "to": 5, "levels": 2}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.97"}, {"k": "decimalgrid", "grid": 100, "shaded": 97}, {"k": "numberline", "from": 0.9, "to": 1.0, "decimals": 2, "labels": "ends", "marks": [{"at": 0.97, "show": "?", "answer": "0.97"}]}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "labels": "all", "decimals": 1}, {"k": "zoomline", "from": 3, "to": 4, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 0}],
        [{"k": "decimalgrid", "shaded": 71}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.71, "show": "?", "answer": "0.71"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.71"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.08"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.08, "show": "?", "answer": "4.08"}]}, {"k": "zoomline", "n": 4.08, "from": 4, "to": 5, "levels": 2}],
        [{"k": "numberline", "from": 1, "to": 2.2, "step": 0.1}, {"k": "zoomline", "n": 1.5, "from": 1, "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.5"}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "fractionbar", "den": 10, "shaded": 9, "labelParts": True}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "12.07"}, {"k": "numberline", "from": 12, "to": 13, "decimals": 1, "labels": "ends", "marks": [{"at": 12.07, "show": "?", "answer": "12.07"}]}, {"k": "zoomline", "n": 12.07, "from": 12, "to": 13, "levels": 2}],
        [{"k": "numberline", "from": 1.2, "to": 1.5, "step": 0.01}, {"k": "zoomline", "n": 1.25, "from": 1, "to": 2, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.25"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.56"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.56, "show": "?", "answer": "3.56"}]}, {"k": "zoomline", "n": 3.56, "from": 3, "to": 4, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}, {"k": "decimalgrid", "grid": 100, "shaded": 82}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.82, "show": "?", "answer": "0.82"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 9, "total": 54}, {"k": "equalgroups", "groups": 6, "each": 9, "total": 54}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "decimalgrid", "shaded": 7, "grid": 10}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 6, "rows": 3}),
        ({"k": "base10", "a": 602, "b": 245, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 602}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.19"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.19"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.31"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.38"}),
        ({"k": "base10", "a": 207, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 207}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.68"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.68, "show": "?", "answer": "1.68"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.36"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.36, "show": "?", "answer": "3.36"}]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.56, "show": "?", "answer": "1.56"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.12"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.12, "show": "?", "answer": "4.12"}]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.97"}, {"k": "numberline", "from": 0.9, "to": 1.0, "decimals": 2, "labels": "ends", "marks": [{"at": 0.97, "show": "?", "answer": "0.97"}]}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.71"}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.71, "show": "?", "answer": "0.71"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.08"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.08, "show": "?", "answer": "4.08"}]}),
        ({"k": "numberline", "from": 1, "to": 2.2, "step": 0.1}, {"k": "numberline", "from": 1, "to": 2.2, "step": 0.1}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.9"}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "12.07"}, {"k": "numberline", "from": 12, "to": 13, "decimals": 1, "labels": "ends", "marks": [{"at": 12.07, "show": "?", "answer": "12.07"}]}),
        ({"k": "numberline", "from": 1.2, "to": 1.5, "step": 0.01}, {"k": "numberline", "from": 1.2, "to": 1.5, "step": 0.01}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.56"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.56, "show": "?", "answer": "3.56"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.82"}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.82, "show": "?", "answer": "0.82"}]}),
    ],
})
