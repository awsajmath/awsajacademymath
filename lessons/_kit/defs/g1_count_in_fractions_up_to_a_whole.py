"""Grade 1 · Count in fractions up to a whole.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 15 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures redrawn: bars split into equal parts with more parts shaded each
time, a 0 to 1 number line in quarters, fraction cards and half apples. Every fraction is stacked (never a slash).
CCSS test formats added: 3-option multiple choice, true or false, "Explain why". Year build yb19 (24 Nov)."""
from lessons import lines
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, frl, sf, pick, wq, Wm, calc, TF, choices,
                        rect_parts, fbar_row, fbar_col, fcards, frac_line, apples_halves, yes_no)
from defs._yb18 import circle_parts
from defs._yb01 import nl100

S = "{S}"


def row(n, den):
    """n stacked fraction boxes over den, side by side."""
    return '<p class="frame">' + " &nbsp; ".join(sf(S, den) for _ in range(n)) + "</p>"


WARM4 = [
    calc("10 − 4 =", "6", "Subtraction", "fluency"),
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0,), w=200, h=70), None) + fr("1/{S}"), "1 quarter",
       "What fraction is shaded?", "Fractions", "last week"),
    Wm(wq("Count in 10s.", None, "40, 50, {B}"), "60", "Count in 10s: 40, 50, ___", "Counting", "last month"),
    Wm(wq("What number is the arrow on?", nl100(70), "{B}"), "70", "What number is the arrow on?", "Number line", "last term"),
]

L = dict(
    id="G1_Count_in_fractions_up_to_a_whole", warm_h=30, check_h=46,
    tools=["fractionbar", "numberline", "fractionlines", "counters"],
    grade="Grade 1",
    title="Count in fractions up to a whole",
    ican="I can count in fractions up to a whole.",
    ccss="3.NF.A.1, 3.NF.A.3.C",
    wrm="WRM Year 2 · Summer Block 1 · Step 15",
    prereq=[
        dict(q=wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0,), w=220, h=70)) + fr("1/{S}"), a="1 quarter (1 of 4 equal parts shaded)",
             slide="What fraction is shaded?"),
        dict(q=wq("How many equal parts?", circle_parts([120, 120, 120], r=50), "{B}"), a="3", slide="How many equal parts?"),
        dict(q=wq("All the parts are shaded. Is it 1 whole?", rect_parts([1, 1], shaded=(0, 1), w=200, h=70)) + yes_no(), a="yes",
             slide="All the parts are shaded. Is it 1 whole?"),
    ],
    intro=dict(
        vocab=[("whole", "all the parts"), ("quarter", "1 of 4 equal parts"), ("numerator", "the top number")],
        svg=fbar_row(4, [1, 2, 3, 4], w=110, h=46, gap=18),
        rule="Count in quarters: 1/4, 2/4, 3/4, 4/4 = 1 whole.",
        stem="___ quarters are shaded. 4/4 is 1 whole.",
    ),
    ido=[
        dict(prompt="Write the fractions.", svg=fbar_col(4, [1, 2, 3, 4], w=54, h=120, gap=20), work=row(4, 4),
             a="1/4, 2/4, 3/4, 4/4", notes="The bottom number stays 4: 4 equal parts. The top number counts the shaded parts: 1, 2, 3, 4. 4/4 is 1 whole."),
        dict(prompt="Complete the number line.", svg=frac_line(4, blanks=(2, 3)), a="2/4 and 3/4",
             notes="0 to 1 is split into 4 equal jumps. Count the jumps: 1/4, 2/4, 3/4, then 4/4 = 1."),
    ],
    wedo=[
        dict(prompt="Color 2 of the 3 parts. Write the fraction.", svg=circle_parts([120, 120, 120], r=56).replace('<svg ', '<svg data-write="1" ', 1),
             work=row(1, 3), a="2/3 (2 parts colored)", notes="3 equal parts. Color 2. Top number 2, bottom number 3: 2/3."),
        dict(prompt="Write the missing fraction.", svg=fcards([(1, 4), (2, 4), None, (4, 4)]), a="3/4",
             notes="Count in quarters: 1/4, 2/4, 3/4, 4/4. The missing card is 3/4."),
        dict(prompt="Saad cuts some apples in half. How many halves? How many whole apples?", svg=apples_halves(6),
             work=frs("{B} halves", "{B} whole apples"), a="6 halves. 3 whole apples.",
             notes="Count the halves: 6. 2 halves make 1 whole: 2/2 = 1. Pair them up: 3 wholes."),
        dict(prompt="True or false? 4/4 is 1 whole.", svg=rect_parts([1, 1, 1, 1], shaded=(0, 1, 2, 3), w=220, h=70), work=TF, a="True. All 4 parts are shaded.",
             notes="All 4 of the 4 equal parts are shaded: the whole bar. 4/4 = 1."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fractions.", svg=fbar_col(3, [0, 1, 2, 3], w=54, h=110, gap=20), work=row(4, 3), a="0/3, 1/3, 2/3, 3/3"),
        dict(stars=1, prompt="Color 3 of the 4 parts. Write the fraction.", svg=rect_parts([1, 1, 1, 1], w=220, h=70, write=True),
             work=row(1, 4), a="3/4 (3 parts colored)"),
        dict(stars=1, prompt="Write the missing fraction.", svg=fcards([(1, 5), (2, 5), (3, 5), None, (5, 5)]), a="4/5"),
        dict(stars=2, prompt="Complete the number line.", svg=frac_line(3, blanks=(1, 2)), a="1/3 and 2/3"),
        dict(stars=2, prompt="Count in quarters. What comes next? Circle.", svg=fcards([(1, 4), (2, 4), (3, 4)]),
             work=choices([sf(4, 4), sf(3, 5), sf(5, 4)]), a="4/4"),
        dict(stars=2, prompt="Is the pattern counting up or down?", svg=fcards([(5, 5), (4, 5), (3, 5), (2, 5)]), work=fr(pick("up", "down")), a="down"),
        dict(stars=3, prompt="Saad cuts some apples in half. How many whole apples did Saad start with?", svg=apples_halves(8),
             work=frs("{B} halves", "{B} whole apples"), a="8 halves. 4 whole apples."),
        dict(stars=3, prompt="Explain why 3/3 is 1 whole.", svg=rect_parts([1, 1, 1], shaded=(0, 1, 2), w=220, h=70), work=lines(2),
             a="There are 3 equal parts and all 3 are shaded, so the whole bar is shaded."),
    ],
    exit=[
        dict(wide=True, prompt="Write the fractions.", svg=fbar_col(4, [1, 2, 3, 4], w=54, h=110, gap=24), work=row(4, 4), a="1 quarter, 2 quarters, 3 quarters, 4 quarters (4 quarters = 1 whole)"),
        dict(wide=True, prompt="How many halves make 1 whole?", svg=circle_parts([180, 180], shaded=(0, 1), r=48), work=fr("{B} halves"), a="2 halves"),
    ],
)
L["student_intro"] = "In this lesson we will count in fractions. We will count up to 1 whole and back down."
finish_warm(L, WARM4, "Take 4 away from 10 cubes; count the shaded part of a paper strip; count rods in 10s; count in 10s along the line.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 15 · Count in fractions up to a whole"
L["guide_url"] = "https://drive.google.com/file/d/1UXb4rCWZwUuoW8kVHD5_ut5zHPWtwA1N/view"
L["guide"] = guide(
    one="We count in equal parts like we count in 1s: the top number goes up by 1 each time until all the parts make 1 whole.",
    dnm="the bottom number stays the same (the number of equal parts); only the top number changes. 4/4, 3/3 and 2/2 are each 1 whole.",
    model="A bar split into equal parts, shaded 1 more part each time, and a 0 to 1 number line in equal jumps.",
    avoid="Changing the bottom number as you count (1/4, 2/5, 3/6). Fractions bigger than 1 (not in this lesson).",
    strands=["subtraction (fluency)", "fractions (last week)", "counting (last month)", "number line (last term)"],
    checks=["1/4 of a bar is shaded.", "A circle in 3 equal parts.", "2/2 shaded is 1 whole."],
    gate="if a student cannot name a unit fraction, stop: run the instructional assistant pre-teach (fold a strip into 4, shade 1 part at a time).",
    vocab=[("whole", "all the parts"), ("quarter", "1 of 4 equal parts"), ("numerator", "the top number")],
    words=["“How many equal parts? That is the bottom number.”", "“How many are shaded now?”", "“1 more part. What is the next fraction?”", "“When do we reach 1 whole?”"],
    routine="Shade 1 more part, say the fraction, write it, check: is it 1 whole yet?",
    route=["Bar in 4 equal parts, none shaded: 0/4.", "Shade 1 part each time: 1/4, 2/4, 3/4.", "All 4 shaded: 4/4 = 1 whole.",
           "The same count on a number line."],
    ido_watch=["<b>Writes 1/4, 2/5, 3/6:</b> “How many equal parts? Still 4.”", "<b>Thinks 0/4 is not a fraction:</b> “0 parts shaded: 0/4, the start of the line.”"],
    talk="Partner A shades 1 more part, partner B says the fraction. Swap at 1 whole.",
    wedo_watch=["<b>Says 6 apples:</b> “Count the halves, then pair 2 halves for each apple.”", "<b>Calls 4/4 less than 1:</b> “Is any part not shaded?”"],
    stuck="Fold a paper strip into equal parts; shade 1 part at a time and say each fraction.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper strips and fraction bars on the tables. Read each question aloud.",
    skip="Protect: count in one family (quarters) up to 4/4. Leave the ★★★ apples and the explain item until counting is secure.",
    exits=["1/4 to 4/4: counts in quarters to 1 whole.", "2 halves: knows 2/2 is 1 whole."],
    show="Show bars with 1, 2, 3, 4 of 4 parts shaded. “What comes after 3/4? Why is 4/4 one whole?”",
    stems="“___ parts are shaded.” “The next fraction is ___.” “4/4 is 1 whole because all 4 parts are shaded.”",
    support="Paper strips to fold, fraction bars, a 0 to 1 number line and counters on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: whole, quarter, numerator.",
                      point="The bottom number is how many equal parts; the numerator counts the shaded parts. When all are shaded we have 1 whole.",
                      ell="Fold a strip in 4: “quarters”. Shade 1, then 2, then 3, then 4, saying each. Point to the top number: “numerator”.",
                      student="“3 quarters are shaded. 3/4. 4/4 is 1 whole.” Choral, partner, alone.",
                      tier2="Shade a real paper strip 1 part at a time before writing. The strip shows why 4/4 is the whole strip.")

FB = lambda d, s=1, b=1: {"k": "fractionbar", "den": d, "shaded": s, "bars": b}
NLF = lambda d: {"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we name a unit fraction.", "4 equal parts, 1 shaded: 1/4.", ["Count the parts: 4.", "1 is shaded.", "Write 1 on top, 4 below."],
          "Say “one quarter”.", "Fold a strip into 4.", "Writing 4/1. Response: “Shaded parts on top.”", tools=[FB(4, 1)]),
        N("In this problem we count equal parts.", "The circle has 3 equal parts: thirds.", ["Touch each part.", "Count: 3.", "Write 3."],
          "Frame: “There are 3 equal parts.”", "Put a counter on each part.", "Counting the lines (3 lines, ok) or 2. Response: “Count the parts.”",
          tools=[{"k": "shapes2d", "shape": "circle"}]),
        N("In this problem we check for 1 whole.", "Both parts shaded: the whole bar. 2/2 is 1 whole.", ["Look: are all parts shaded?", "Yes.", "Circle yes."],
          "Frame: “All the parts are shaded.”", "Cover the bar with 2 paper halves.", "Circling no (sees 2 parts). Response: “Is any part white?”",
          stuck="Gate: if unit fractions are not secure, run the instructional assistant pre-teach first.", tools=[FB(2, 2)]),
    ],
    "ido": [
        N("In this problem we count in quarters.", "The bottom stays 4; the top counts shaded parts 0 to 4. 4/4 is 1 whole.",
          ["Count the parts: 4.", "Bar 1: 1 shaded, 1/4.", "1 more each bar: 2/4, 3/4.", "Last bar: 4/4 = 1 whole."],
          "Say “zero quarters, one quarter, two quarters…”.", "Shade a paper strip 1 part at a time.", "Writing 1/4, 2/5. Response: “How many parts? Still 4.”",
          say="“The bottom number stays 4. The top number goes up by 1.”", student="“4/4 is 1 whole.”", tools=[FB(4, 4), NLF(4)]),
        N("In this problem we count on a number line.", "0 to 1 has 4 equal jumps. Each jump is 1/4.", ["Count the jumps: 4.", "First mark 1/4.", "Then 2/4, 3/4.", "The end is 1."],
          "Frame: “The next fraction is ___.”", "Jump a finger along the line.", "Writing 2 and 3. Response: “What fraction of the way?”",
          student="“1/4, 2/4, 3/4, 1.”", tools=[NLF(4)]),
    ],
    "wedo": [
        N("In this problem we color 2 thirds.", "3 equal parts, 2 colored: 2/3.", ["Color 2 parts.", "Top: 2.", "Bottom: 3."], "Partner A colors, B writes.",
          "Cover 1 part with a hand.", "Writing 2/2. Response: “How many parts in all?”", tools=[FB(3, 2)]),
        N("In this problem we find the missing card.", "Count in quarters: 3/4 comes between 2/4 and 4/4.", ["Read 1/4, 2/4.", "Next: 3/4.", "Then 4/4."],
          "Say the count together.", "Use a quarter strip.", "Writing 3/5. Response: “The bottom stays 4.”", tools=[FB(4, 3)]),
        N("In this problem we count halves of apples.", "2 halves make 1 whole apple, so 6 halves make 3 apples.", ["Count halves: 6.", "Pair 2 halves.", "3 pairs: 3 apples."],
          "Pre-teach “half” with a paper apple cut in 2.", "Circle each pair of halves.", "Writing 6 apples. Response: “How many halves make 1 apple?”",
          tools=[FB(2, 6, 3)]),
        N("In this problem we check 4/4.", "All 4 equal parts are shaded, so it is 1 whole: true.", ["Count shaded: 4.", "Count parts: 4.", "All shaded: true."],
          "Thumbs up for true.", "Shade a strip fully.", "Circling false (4 is not 1). Response: “Is any part white?”", tools=[FB(4, 4)]),
    ],
    "youdo": [
        N("In this problem we count in thirds.", "The bottom stays 3; the top goes 0, 1, 2, 3.", ["Bottom: 3 each time.", "Count the shaded parts.", "Write 0/3 to 3/3."],
          "Say each fraction aloud.", "Shade a strip 1 part at a time.", "Changing the bottom number. Response: “Still 3 parts.”",
          tell="“Count the parts first. That stays the same.”", tools=[FB(3, 3), NLF(3)]),
        N("In this problem we color 3 quarters.", "3 of 4 equal parts colored: 3/4.", ["Color 3 parts.", "Top: 3.", "Bottom: 4."], "Frame: “3/4 is colored.”",
          "Count each part as you color.", "Coloring 4. Response: “3 parts only.”", tell="“Color 3. Count all 4.”", tools=[FB(4, 3)]),
        N("In this problem we find the missing card.", "Count in fifths: 4/5 is missing.", ["Read 1/5, 2/5, 3/5.", "Next: 4/5."], "Say “fifths”.",
          "Count on fingers: 1, 2, 3, 4, 5.", "Writing 4/4. Response: “The bottom stays 5.”", tell="“The bottom number stays the same.”", tools=[FB(5, 4)]),
        N("In this problem we fill a number line.", "0 to 1 in 3 equal jumps: 1/3, 2/3.", ["Count the jumps: 3.", "Write 1/3.", "Write 2/3."], "Frame: “The jumps are thirds.”",
          "Jump a finger.", "Writing 1/2. Response: “How many jumps to 1?”", tell="“Count the jumps to 1.”", tools=[NLF(3)]),
        N("In this problem we choose the next fraction.", "After 3/4 comes 4/4: the bottom stays 4.", ["Read the cards.", "Add 1 to the top.", "Circle 4/4."],
          "Read each choice aloud.", "Use a quarter strip.", "Circling 3/5. Response: “Does the bottom change?”", tell="“Only the top number changes.”", tools=[FB(4, 4)]),
        N("In this problem we spot the direction.", "The top number goes 5, 4, 3, 2: down.", ["Read the top numbers.", "Getting smaller.", "Circle down."],
          "Gesture down.", "Count back on fingers.", "Circling up. Response: “Is 4 more or less than 5?”", tell="“Look at the top numbers.”", tools=[FB(5, 5)]),
        N("In this problem we find whole apples from halves.", "2 halves make 1 apple: 8 halves make 4 apples.", ["Count halves: 8.", "Pair them in 2s.", "4 apples."],
          "Frame: “8 halves make 4 apples.”", "Circle pairs of halves.", "Writing 8 apples. Response: “2 halves for 1 apple.”", tell="“2 halves make 1 whole.”",
          reveals="Links halves to wholes. Skip if overloaded.", tools=[FB(2, 8, 4)]),
        N("In this problem we explain 3/3.", "All 3 equal parts are shaded, so the whole bar is shaded: 1 whole.", ["Count the parts: 3.", "Count shaded: 3.", "Write: all the parts are shaded."],
          "Frame: “3/3 is 1 whole because ___.”", "Give the frame on a card.", "Writing “it is 3”. Response: “Is all the bar shaded?”", tell="“Use the words all and whole.”",
          reveals="Explains a whole as all the equal parts. Skip if overloaded.", tools=[FB(3, 3)]),
    ],
    "exit": [
        N("In this problem we count in quarters.", "1/4, 2/4, 3/4, 4/4.", ["Count shaded parts.", "Bottom 4.", "Write each."], "Read the question aloud.", "Read aloud.",
          "Changing the bottom number. Note it; do not correct now.", reveals="Counts in quarters to 1 whole."),
        N("In this problem we find halves in a whole.", "2 halves make 1 whole.", ["Count the parts: 2.", "Write 2."], "Read the question aloud.", "Read aloud.",
          "Writing 1. Note it for tomorrow.", reveals="Knows 2/2 is 1 whole."),
    ],
})

from defs._yb19 import stack_all  # noqa: E402
stack_all(L)


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, FB, HUND, CNT, OBJ  # noqa: E402
_FL = lambda den: {"k": "numberline", "from": 0, "to": 1, "den": den, "labels": "all"}
_FC = lambda n: {"k": "fractioncircles", "den": n, "shaded": 0}

add_support(L, {
    "prereq": [
        S(["Fold a paper strip in half, then in half again: 4 equal parts.", "Color 1 part."], ["Draw a bar in 4 equal parts.", "Shade 1 part: 1 quarter."],
          "“4 equal parts. 1 is shaded: 1 quarter.”", [FB(4, 1, 1)]),
        S(["Cut a paper circle into 3 equal parts.", "Count the parts: 3."], ["Draw a circle in 3 parts.", "Number each part: 1, 2, 3."],
          "“Count the equal parts.”", [_FC(3), {"k": "shapes2d", "shape": "circle"}]),
        S(["Fold a strip in half. Color both halves.", "All of it is colored: 1 whole."], ["Draw a bar in 2 parts.", "Shade both parts."],
          "“All the parts shaded is 1 whole.”", [FB(2, 2, 1)]),
    ],
    "ido": [
        S(["Fold a strip into 4 equal parts.", "Color 1 part: 1 quarter. Color 1 more: 2 quarters.", "Keep going to 4 quarters: 1 whole."], ["Draw 4 bars in quarters.", "Shade 1, then 2, then 3, then 4 parts."],
          "“1 quarter, 2 quarters, 3 quarters, 4 quarters.”", [FB(4, 4, 1), _FL(4)]),
        S(["Walk a floor line from 0 to 1 in 4 equal steps.", "Say each step: 1 quarter, 2 quarters ..."], ["Draw a line 0 to 1 with 4 equal jumps.", "Write the fraction at each jump."],
          "“Each jump is 1 quarter.”", [_FL(4), FB(4, 3, 1)]),
    ],
    "wedo": [
        S(["Cut a paper circle into 3 equal parts.", "Color 2 parts.", "2 of 3 parts: 2 thirds."], ["Draw a circle in 3 parts.", "Shade 2 parts."],
          "“2 parts of 3 are colored: 2 thirds.”", [FB(3, 2, 1), _FC(3)]),
        S(["Fold a strip into 4. Color 1, then 2, then 3, then 4.", "The missing one has 3 colored."], ["Draw 4 bars in quarters.", "Shade 1, 2, 3, 4 parts."],
          "“Count up 1 quarter each time: 3 quarters.”", [FB(4, 3, 1), _FL(4)]),
        S(["Cut 3 paper apples in half.", "Count the halves: 6.", "Put 2 halves back together each time: 3 apples."], ["Draw 6 halves.", "Ring 2 halves at a time: 3 wholes."],
          "“2 halves make 1 whole.”", [FB(2, 6, 3), NL(0, 3, labels="all")]),
        S(["Fold a strip into 4. Color all 4 parts.", "The whole strip is colored."], ["Draw a bar in 4 parts.", "Shade all 4."],
          "“4 quarters is 1 whole. True.”", [FB(4, 4, 1)]),
    ],
    "youdo": [
        S(["Fold a strip into 3 equal parts.", "Color 0, then 1, then 2, then 3 parts."], ["Draw 4 bars in thirds.", "Shade 0, 1, 2, 3 parts."],
          "“0 thirds, 1 third, 2 thirds, 3 thirds.”", [FB(3, 3, 1), _FL(3)]),
        S(["Fold a strip into 4 equal parts.", "Color 3 parts.", "3 of 4 parts: 3 quarters."], ["Draw a bar in 4 parts.", "Shade 3."],
          "“3 parts of 4: 3 quarters.”", [FB(4, 3, 1)]),
        S(["Fold a strip into 5 equal parts.", "Color 1, 2, 3, then 4 parts.", "The missing one has 4 colored."], ["Draw a line 0 to 1 with 5 jumps.", "Count the jumps: 4 fifths comes next."],
          "“Count up 1 fifth each time.”", [FB(5, 4, 1), _FL(5)]),
        S(["Walk a floor line from 0 to 1 in 3 equal steps.", "Say each step: 1 third, 2 thirds, 3 thirds."], ["Draw a line 0 to 1 with 3 equal jumps.", "Write the fraction at each jump."],
          "“Each jump is 1 third.”", [_FL(3), FB(3, 2, 1)]),
        S(["Fold a strip into 4. Color 1, 2, 3 parts.", "Color 1 more part: 4 quarters."], ["Draw a line 0 to 1 in quarters.", "Jump on 1 more from 3 quarters."],
          "“After 3 quarters comes 4 quarters.”", [FB(4, 4, 1), _FL(4)]),
        S(["Fold a strip into 5. Color all 5.", "Uncolor 1 part at a time: 4, 3, 2."], ["Draw a line 0 to 1 in fifths.", "Jump back 1 fifth each time."],
          "“The numbers get smaller: counting down.”", [FB(5, 5, 1), _FL(5)]),
        S(["Cut 4 paper apples in half.", "Count the halves: 8.", "Put 2 halves back together each time: 4 apples."], ["Draw 8 halves.", "Ring 2 halves at a time: 4 wholes."],
          "“2 halves make 1 whole.”", [FB(2, 8, 4), NL(0, 4, labels="all")]),
        S(["Fold a strip into 3. Color all 3 parts.", "Nothing is left uncolored: the whole."], ["Draw a bar in 3 parts.", "Shade all 3."],
          "“3 thirds: all the parts. That is 1 whole.”", [FB(3, 3, 1)]),
    ],
    "exit": [
        S(["Fold a strip into 4 equal parts.", "Color 1, then 2, then 3, then 4."], ["Draw 4 bars in quarters.", "Shade 1, 2, 3, 4 parts."],
          "“1 quarter, 2 quarters, 3 quarters, 4 quarters.”", [FB(4, 4, 1), _FL(4)]),
        S(["Cut a paper circle in half.", "Count the halves: 2. Put them together: 1 whole."], ["Draw a circle in 2 parts.", "Shade both: 1 whole."],
          "“2 halves make 1 whole.”", [FB(2, 2, 1), _FC(2)]),
    ],
})

warm_guides(L, [
    W("In this box we take 4 from 10.", ["Show 10 on a ten frame.", "Take away 4.", "Count what is left: 6."], "10 − 4 = 6, because 4 and 6 make 10.",
      "Frame: “10 − 4 = ___.”", "Use a ten frame and counters.", "Writing 14 (added). Response: “Take away means fewer.”", [TF(10), NL(0, 10, [10, 6, "−4"])],
      S(["Fill a ten frame with 10 counters.", "Take 4 off. Count: 6."], ["Draw a ten frame with 10 dots.", "Cross out 4. Count what is left."], "“4 and 6 make 10.”", [TF(10), NL(0, 10, [10, 6, "−4"])])),
    W("In this box we name the shaded part.", ["Count the equal parts: 4.", "Count the shaded parts: 1.", "1 of 4 is 1 quarter."], "4 equal parts, 1 shaded: 1 quarter.",
      "Frame: “1 of 4 equal parts is shaded.”", "Fold a paper strip into 4.", "Writing 1 half. Response: “How many equal parts?”", [FB(4, 1, 1)],
      S(["Fold a strip in half, then in half again.", "Color 1 part."], ["Draw a bar in 4 equal parts.", "Shade 1 part."], "“4 equal parts. 1 is shaded.”", [FB(4, 1, 1)])),
    W("In this box we count in 10s.", ["Say 40, 50.", "Add 1 ten each time.", "Next is 60."], "Counting in 10s: the tens digit goes up 1.",
      "Frame: “After 50 comes ___.”", "Count rods: 4, 5, 6 tens.", "Writing 51. Response: “10 more, not 1 more.”", [HUND([40, 50, 60]), NL(0, 100, step=10, marks=[40, 50, 60])],
      S(["Put out 4 rods. Add 1: 50. Add 1 more: 60."], ["Draw a number line in 10s.", "Jump 10 from 50: 60."], "“10 more each time.”", [HUND([40, 50, 60])])),
    W("In this box we read a number line.", ["The line counts in 10s: 0, 10, 20 ...", "Follow the arrow down to a mark.", "Read the number: 70."], "This number line counts in 10s.",
      "Frame: “The arrow is on ___.”", "Put a finger on the arrow. Go straight down.", "Writing 60 or 80. Response: “Go straight down from the arrow.”", [NL(0, 100, step=10, marks=[70])],
      S(["Make a floor number line: 0, 10, 20 ... 100.", "Walk in 10s. Stop at 70."], ["Draw 7 sticks of 10.", "Count in 10s: 10, 20 ... 70."], "“Count in 10s to the arrow: 70.”", [NL(0, 100, step=10, marks=[70])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Counting in fractions is Grade 3 (3.NF.A.1, 3.NF.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 4 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'frames': 2}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1, 'bars': 1}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'shade': [40, 50, 60]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [70]}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter (1 of 4 equal parts shaded)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'circle'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it 1 whole?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 2, 'bars': 1}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Count in quarters with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['0 quarters', '1 quarter', '2 quarters'], 'answer': '1 quarter', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['1 quarter', '2 quarters', '3 quarters'], 'answer': '2 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 3.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '3 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 4.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '4 quarters', 'card': 'picture'}], correct_when='Taps each fraction in turn: a quarter, two quarters, three quarters, four quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Count in quarters with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['1 quarter', '2 quarters', '3 quarters'], 'answer': '2 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '3 quarters', 'card': 'picture'}], correct_when='Taps each fraction in turn: two quarters and three quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all'}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='2 thirds', correct_when='Points to or taps 2 thirds: two thirds (2 parts colored)', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ halves.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ whole apples.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 6 and 3 (or holds up the cards): 6 halves. 3 whole apples.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 6, 'bars': 3}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. All 4 parts are shaded.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4, 'bars': 1}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Count in thirds with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['0 thirds', '1 third', '2 thirds'], 'answer': '0 thirds', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['0 thirds', '1 third', '2 thirds'], 'answer': '1 third', 'card': 'picture'}, {'prompt': 'Show fraction 3.', 'choices': ['1 third', '2 thirds', '3 thirds'], 'answer': '2 thirds', 'card': 'picture'}, {'prompt': 'Show fraction 4.', 'choices': ['1 third', '2 thirds', '3 thirds'], 'answer': '3 thirds', 'card': 'picture'}], correct_when='Taps each fraction in turn: 0 thirds, a third, two thirds, three thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters (3 parts colored)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 fifths', '4 fifths', '5 fifths'], answer='4 fifths', correct_when='Points to or taps 4 fifths: four fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 4, 'bars': 1}),
        dict(mode='tap', card='picture', prompt='Count in thirds with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['0 thirds', '1 third', '2 thirds'], 'answer': '1 third', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['1 third', '2 thirds', '3 thirds'], 'answer': '2 thirds', 'card': 'picture'}], correct_when='Taps each fraction in turn: a third and two thirds', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 3, 'labels': 'all'}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='4 quarters', correct_when='Points to or taps 4 quarters: four quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4, 'bars': 1}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['up', 'down'], answer='down', correct_when='Shows down: down', tool={'k': 'fractionbar', 'den': 5, 'shaded': 5, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ halves.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '___ whole apples.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 8 and 4 (or holds up the cards): 8 halves. 4 whole apples.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 8, 'bars': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal parts and all ... are shaded.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'There are 3 equal parts and all ___ are shaded.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): There are 3 equal parts and all 3 are shaded, so the whole bar ...', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3, 'bars': 1}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Count in quarters with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['0 quarters', '1 quarter', '2 quarters'], 'answer': '1 quarter', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['1 quarter', '2 quarters', '3 quarters'], 'answer': '2 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 3.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '3 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 4.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '4 quarters', 'card': 'picture'}, {'prompt': 'Show fraction 5.', 'choices': ['2 quarters', '3 quarters', '4 quarters'], 'answer': '4 quarters', 'card': 'picture'}], correct_when='Taps each fraction in turn: 1 quarter, 2 quarters, 3 quarters, 4 quarters (4 quarters = 1 whole)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4, 'bars': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 halves', tool={'k': 'fractionbar', 'den': 2, 'shaded': 2, 'bars': 1}),
    ],
})
