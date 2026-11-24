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
    Wm(wq("Count in 10s.", None, "30, 40, 50, {B}"), "60", "Count in 10s: 30, 40, 50, ___", "Counting", "last month"),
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
        dict(prompt="Sam cuts some apples in half. How many halves? How many whole apples?", svg=apples_halves(6),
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
        dict(stars=3, prompt="Sam cuts some apples in half. How many whole apples did Sam start with?", svg=apples_halves(8),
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
    gate="if a student cannot name a unit fraction, stop: run the TA pre-teach (fold a strip into 4, shade 1 part at a time).",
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
          stuck="Gate: if unit fractions are not secure, run the TA pre-teach first.", tools=[FB(2, 2)]),
    ],
    "ido": [
        N("In this problem we count in quarters.", "The bottom stays 4; the top counts shaded parts 0 to 4. 4/4 is 1 whole.",
          ["Count the parts: 4.", "Bar 1: 1 shaded, 1/4.", "1 more each bar: 2/4, 3/4.", "Last bar: 4/4 = 1 whole."],
          "Say “zero quarters, one quarter, two quarters…”.", "Shade a paper strip 1 part at a time.", "Writing 1/4, 2/5. Response: “How many parts? Still 4.”",
          say="“The bottom number stays 4. The top number goes up by 1.”", student="“4/4 is 1 whole.”", tools=[FB(4, 4), NLF(4)]),
        N("In this problem we count on a number line.", "0 to 1 has 4 equal jumps. Each jump is 1/4.", ["Count the jumps: 4.", "First mark 1/4.", "Then 2/4, 3/4.", "The end is 1."],
          "Frame: “The next fraction is ___.”", "Hop a finger along the line.", "Writing 2 and 3. Response: “What fraction of the way?”",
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
          "Hop a finger.", "Writing 1/2. Response: “How many jumps to 1?”", tell="“Count the jumps to 1.”", tools=[NLF(3)]),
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
