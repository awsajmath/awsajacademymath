"""Grade 5 · Percentage of an amount – multi-step (G5 W36).
Sources: WRM Year 6 Spring Block 4 (Fractions, decimals and percentages) Step 8 teaching slides, worksheet, answers,
true or false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Any percent is built from the one-step
percents (50%, 25%, 10%, 5%, 1%) by multiplying (30% = 3 lots of 10%), adding (15% = 10% + 5%) or subtracting
(99% = 100% − 1%). Pictures: a percent bar model and a "find 10%, then scale" ladder. Test formats practised: 4-option
multiple choice, circle all that apply, True / False, "Explain why", a 2-step money word problem with its own working
grid. Year build yb70."""
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cq
from defs._yb70_pct import pb, ladder, SF, BAR_T, GRID_T, COL_T

WARM4 = [
    calc("6 × 45 =", "270", "Multiply", "fluency"),
    Wm(big(f"{SF(3, 10)} = {{B}}%"), "30", "Write 3 tenths as a percent.", "Percentages", "last week"),
    Wm(wq("For every 2 red cubes there are 3 blue cubes. There are 10 red cubes.", None, "{B} blue cubes"), "15",
       "For every 2 red cubes there are 3 blue cubes. 10 red cubes: how many blue?", "Ratio", "last month"),
    calc("3.6 × 4 =", "14.4", "Decimals", "last term"),
]

L = dict(
    id="G5_Percentage_of_an_amount_multi_step", warm_h=30, check_h=46,
    tools=["barmodel", "decimalgrid", "column", "multchart"],
    grade="Grade 5",
    title="Percentage of an amount – multi-step",
    ican="I can find any percent of an amount from percents I know.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 8",
    prereq=[
        dict(q=big("50% of 620 = {B}"), a="310", slide="Find 50% of 620."),
        dict(q=big("10% of 620 = {B}"), a="62", slide="Find 10% of 620."),
        dict(q=big("10% of 500 = 50<br>20% of 500 = {B}"), a="100", slide="10% of 500 is 50. Find 20% of 500."),
    ],
    intro=dict(
        vocab=[("made up of", "built from parts: 30% is 10% + 10% + 10%"), ("combine", "put together: add"),
               ("efficient", "the fewest steps")],
        svg=pb(10, top="500", cells=["50", "50", "50"] + [None] * 7, shade=3, brace=(0, 2, "30% = 150")),
        rule="Find a percent you know: 50%, 25%, 10% or 1%. Then multiply, add or subtract to make the percent you need.",
        stem="___% is made up of ___% and ___%.",
    ),
    ido=[
        dict(wide=True, prompt="Find 30% of 500.", svg=pb(10, top="500", shade=3, brace=(0, 2, "30% = ?")),
             work=frs("10% of 500 = {B}", "30% of 500 = {B}"), a="50; 150",
             notes="10% is 500 ÷ 10 = 50. 30% is made up of 3 lots of 10%: 50 × 3 = 150."),
        dict(prompt="Find 15% of 80.", svg=ladder([("100%", "80"), ("10%", "?"), ("5%", "?")], ["÷ 10", "÷ 2"]),
             work=fr("15% = 10% + 5% = {B}"), a="10% = 8, 5% = 4, 15% = 12",
             notes="10% is 8. 5% is half of 10%: 4. 15% is made up of 10% and 5%: 8 + 4 = 12."),
        dict(wide=True, prompt="Find 99% of 8,000.", svg=pb(10, top="8,000", shade=10), work=frs("1% of 8,000 = {B}", "99% = 8,000 − {B} = {B}"),
             a="80; 8,000 − 80 = 7,920", notes="99% is 1% less than the whole. 1% is 80, so 8,000 − 80 = 7,920."),
    ],
    wedo=[
        dict(prompt="Find 75% of 340.", svg=pb(4, top="340", shade=3, brace=(0, 2, "75% = ?")), work=frs("25% of 340 = {B}", "75% of 340 = {B}"),
             a="85; 255", notes="25% is 340 ÷ 4 = 85. 75% is 3 lots of 25%: 85 × 3 = 255."),
        dict(prompt="A school bag costs QR 500. Find 45% of QR 500.", work=frs("50% = QR {B}", "5% = QR {B}", "45% = QR {B}"),
             a="QR 250; QR 25; QR 225", notes="45% is 50% − 5%. 50% is QR 250, 5% is QR 25: QR 250 − QR 25 = QR 225."),
        dict(prompt="True or False? 60% of 80 = 80% of 60. Circle.", work=TF + fr("60% of 80 = {B}&nbsp;&nbsp; 80% of 60 = {B}"),
             a="True: both are 48.", notes="60% of 80: 10% = 8, × 6 = 48. 80% of 60: 10% = 6, × 8 = 48. Both are 48."),
        dict(prompt="Circle all the ways to find 90% of 400.", work=choices(["100% − 10%", "9 × 10%", "50% + 40%", "90 × 400"]),
             a="100% − 10%, 9 × 10%, 50% + 40% (all give 360)",
             notes="400 − 40 = 360. 9 × 40 = 360. 200 + 160 = 360. 90 × 400 is far too big."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Use 10% of 500 to complete.", svg=pb(10, top="500", cells=["50"] + [None] * 9, shade=1),
             work=frs("20% of 500 = {B}", "70% of 500 = {B}"), a="100; 350"),
        dict(stars=1, **cq("Find 5% of 400.", "5% of 400 =", "20")),
        dict(stars=1, prompt="Find 30% of 90.", work=frs("10% of 90 = {B}", "30% of 90 = {B}"), a="9; 27"),
        dict(stars=2, prompt="Find 15% of 300.", work=frs("10% of 300 = {B}", "5% of 300 = {B}", "15% of 300 = {B}"), a="30; 15; 45"),
        dict(stars=2, prompt="What is 55% of 1,000? Circle one.", work=mc(["55", "550", "5,500", "505"]), a="b) 550"),
        dict(stars=2, prompt="Dora says: “To find 5%, I find 10% and halve it.” Explain why Dora is right.",
             work=fr("5% is {B} of 10%, so") + lines(1), a="5% is half of 10%: 2 lots of 5% make 10%."),
        dict(stars=3, prompt="A school buys a tablet for QR 1,200. It pays 60% in March. It pays 15% in April. How much is left to pay?",
             work=frs("60% = QR {B}", "15% = QR {B}", "Left: QR {B}"), a="QR 720; QR 180; QR 300", multistep=True),
        dict(stars=3, prompt="Ron says: “20% of 10 = 10% of 20.” Circle True or False. Explain why.",
             work=TF + fr("20% of 10 = {B}&nbsp;&nbsp; 10% of 20 = {B}") + fr("because") + lines(1),
             a="True. Both are 2. 20% of 10 is 2 lots of 1; 10% of 20 is 2.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 30% of 600 and 75% of 320.", work=fr("30% of 600 = {B}&nbsp;&nbsp;&nbsp; 75% of 320 = {B}"), a="180; 240"),
        dict(wide=True, prompt="Find 99% of 6,000. Show how.", work=fr("1% = {B}&nbsp;&nbsp;&nbsp; 99% = {B}"), a="60; 5,940"),
    ],
)
L["student_intro"] = "In this lesson we will find any percent of an amount. We build it from percents we know."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred square for box 2, red and blue cubes for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 8 · Percentage of an amount – multi-step"
L["guide_url"] = "https://drive.google.com/file/d/1fkIAUQBp4s50tVDnUhPxEwt_AGurvKdc/view"
L["guide"] = guide(
    one="Any percent is built from percents we know (50%, 25%, 10%, 5%, 1%) by multiplying, adding or subtracting: “___% is made up of ___% and ___%.”",
    dnm="break the percent into known parts, find each amount, then combine. Subtraction is often quickest: 99% = 100% − 1%, 45% = 50% − 5%.",
    model="A bar in 10% parts with the parts for the target percent shaded, and a “find 10%, then scale” ladder (× n, halve for 5%).",
    avoid="Always using 1% × the percent (75% = 25% × 3 is quicker); dividing by the percent number (÷ 60 for 60%); percent increase and decrease (later).",
    strands=["multiply (fluency)", "percentages (last week)", "ratio (last month)", "decimals (last term)"],
    checks=["50% of 620 = 310.", "10% of 620 = 62.", "10% is 50, so 20% is 100."],
    gate="if any one-step percent is shaky (50%, 25%, 10%, 1%), go back to the bar from the last lesson first.",
    vocab=[("made up of", "built from parts"), ("combine", "put together: add"), ("efficient", "the fewest steps")],
    words=["“How can you use 10% to find 30%?”", "“How is 15% made up?”", "“Is there a quicker way? Can you subtract?”",
           "“99%: how far is that from the whole?”"],
    routine="Read the percent, say what it is made up of, find each part, combine, check on the bar.",
    route=["30% = 3 lots of 10%: 150.", "15% = 10% + 5% (halve 10%): 12.", "99% = 100% − 1%: 7,920.",
           "75% = 3 lots of 25%: 255.", "45% = 50% − 5%.", "60% of 80 = 80% of 60."],
    ido_watch=["<b>15% = 10% + 10%:</b> “Shade 10% and half of the next part.”", "<b>Adds 1% 99 times:</b> “How far is 99% from 100%?”"],
    talk="Partner A says how the percent is made up, partner B finds the amounts. Compare 2 ways for the same percent.",
    wedo_watch=["<b>Says 90 × 400:</b> “Would 90% of 400 be bigger than 400?”", "<b>60% → ÷ 60:</b> “60% is 6 lots of 10%.”"],
    stuck="Draw the bar in 10 parts. Write 10% in each part. Shade the parts you need and add them.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips and grid paper on the tables.",
    skip="Protect: multiples of 10% and 15% (★, ★★). Leave the tablet story and Ron until combining is secure.",
    exits=["180 and 240. Shows: 10% × 3 and 25% × 3.", "60, then 5,940. Shows: 100% − 1%."],
    show="Show 90% of 400 found 3 ways (100% − 10%, 9 × 10%, 50% + 40%). “Which is the most efficient? Why?”",
    stems="“___% is made up of ___% and ___%.” “___% is ___ lots of ___%.” “To find 5%, I halve 10%.” “99% = 100% − 1%.”",
    support="Bar model strips in 10 parts, a hundred square, a multiplication chart, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: made up of, combine and efficient.",
                      point="The bar is 500 in 10 parts of 50. 30% is made up of 3 parts: 50 + 50 + 50 = 150.",
                      ell="Point to each shaded part: “10%, 10%, 10%.” Say: “30% is made up of 10%, 10% and 10%.” Students echo.",
                      student="“30% is made up of 3 lots of 10%.” Choral, partner, alone.",
                      tier2="Give a bar strip in 10 parts. Write 50 in each part. Shade 3 and add.",
                      watch="Students who divide 500 by 30. Response: “How many 10% parts make 30%?”")

attach(L, {
    "prereq": [
        N("In this problem we find 50%.", "50% is half: 2 equal parts, 620 ÷ 2 = 310.", ["Halve 600: 300.", "Halve 20: 10."],
          "Frame: “50% of 620 is ___.”", "Bar in 2 parts.", "Writing 31. Response: “Half, not ÷ 20.”", tools=[BAR_T(620, 2)]),
        N("In this problem we find 10%.", "10 equal parts: 620 ÷ 10 = 62.", ["÷ 10.", "Each digit moves 1 place right."],
          "Frame: “10% of 620 is ___.”", "Place value chart.", "Writing 6.2. Response: “÷ 10 once.”",
          stuck="Gate: if one-step percents are shaky, go back to the last lesson's bar.", tools=[BAR_T(620, 10)]),
        N("In this problem we double 10%.", "20% is 2 lots of 10%: 50 × 2 = 100.", ["10% is 50.", "Double: 100."], "Frame: “20% is 2 lots of 10%.”",
          "Shade 2 parts of a bar.", "Writing 25. Response: “20% is more than 10%.”", tools=[BAR_T(500, 10)]),
    ],
    "ido": [
        N("In this problem we find 30%.", "30% is made up of 3 lots of 10%. 10% = 50, so 30% = 150.",
          ["Find 10%: 500 ÷ 10 = 50.", "30% is 3 lots: 50 × 3.", "Write 150."], "Frame: “30% is made up of 10%, 10% and 10%.”",
          "Point to the 3 shaded parts.", "Dividing by 30. Response: “How many 10% parts?”", say="“How can you use 10% to find 30%?”",
          tools=[BAR_T(500, 10)]),
        N("In this problem we find 15%.", "5% is half of 10%. 15% = 10% + 5% = 8 + 4 = 12.",
          ["10% of 80 = 8.", "5% = half of 8 = 4.", "Add: 12."], "Frame: “15% is made up of 10% and 5%.”", "Bar: 1 part and half a part.",
          "Doubling 10% (16). Response: “15% is 10% and half of 10%.”", tools=[BAR_T(80, 10)]),
        N("In this problem we subtract from 100%.", "99% is 1% less than the whole: 8,000 − 80 = 7,920.",
          ["1% = 8,000 ÷ 100 = 80.", "Take it from the whole.", "7,920."], "Frame: “99% = 100% − 1%.”", "Hundred square: shade all but 1.",
          "Finding 1% and multiplying by 99. Response: “Quicker: take 1% away.”", tools=[GRID_T(99)]),
    ],
    "wedo": [
        N("In this problem we find 75%.", "75% is 3 lots of 25%. 340 ÷ 4 = 85, 85 × 3 = 255.", ["Find 25%: ÷ 4.", "× 3."],
          "Frame: “75% is 3 lots of 25%.”", "Bar in 4 parts.", "Finding 1% then × 75. Response: “Fewer steps: 25% × 3.”", tools=[BAR_T(340, 4)]),
        N("In this problem we find 45% of money.", "45% = 50% − 5%: QR 250 − QR 25 = QR 225.", ["50% = QR 250.", "5% = half of 10% = QR 25.", "Subtract."],
          "Frame: “45% is 50% take away 5%.”", "Bar in 10 parts: shade 4 and a half.", "Adding 50% + 5%. Response: “45 is less than 50.”",
          tools=[BAR_T(500, 10, unit="QR")]),
        N("In this problem we check a statement.", "60% of 80 = 6 × 8 = 48; 80% of 60 = 8 × 6 = 48. True.",
          ["Find 60% of 80.", "Find 80% of 60.", "Compare."], "Frame: “Both are ___, so it is true.”", "2 bars in 10 parts.",
          "Guessing False. Response: “Work out both.”", tools=[BAR_T(80, 10)]),
        N("In this problem we find all the ways.", "Every way that makes 90% gives 360. 90 × 400 is not a percent.",
          ["Work out each way.", "Circle the ones that make 360."], "Frame: “90% is made up of ___.”", "Bar in 10 parts.",
          "Circling 90 × 400. Response: “Is 90% bigger or smaller than 400?”", tools=[BAR_T(400, 10)]),
    ],
    "youdo": [
        N("In this problem we use 10%.", "10% = 50. 20% = 2 × 50 = 100. 70% = 7 × 50 = 350.", ["10% is 50.", "× 2.", "× 7."],
          "Frame: “70% is 7 lots of 10%.”", "Bar in 10 parts.", "Writing 5,000 for 70%. Response: “7 × 50.”", tell="“Count the 10% parts.”",
          tools=[BAR_T(500, 10)]),
        N("In this problem we find 5% on grid paper.", "10% = 40, half of 40 = 20.", ["10% = 40.", "Halve: 20."], "Frame: “5% of 400 is ___.”",
          "Bar: half a part.", "Dividing by 5. Response: “Find 10% first.”", tell="“5% is half of 10%.”", tools=[BAR_T(400, 10)]),
        N("In this problem we find 30%.", "10% = 9; 30% = 9 × 3 = 27.", ["÷ 10.", "× 3."], "Frame: “30% of 90 is ___.”", "Bar in 10 parts.",
          "Dividing by 30. Response: “3 lots of 10%.”", tell="“Find 10% first.”", tools=[BAR_T(90, 10)]),
        N("In this problem we find 15%.", "10% = 30, 5% = 15, so 15% = 45.", ["10%.", "Halve for 5%.", "Add."], "Frame: “15% is made up of ___.”",
          "Bar: 1 part and half a part.", "Writing 60. Response: “5% is half, not double.”", tell="“10% + 5%.”", tools=[BAR_T(300, 10)]),
        N("In this problem we choose an answer.", "55% = 50% + 5% = 500 + 50 = 550.", ["50% = 500.", "5% = 50.", "Add: circle b)."],
          "Frame: “55% is made up of ___.”", "Forced choice between 550 and 5,500.", "Circling 5,500. Response: “55% is about half of 1,000.”",
          tell="“Is it about half?”", tools=[BAR_T(1000, 10)]),
        N("In this problem we explain Dora's idea.", "2 lots of 5% make 10%, so 5% is half of 10%.", ["10% is 2 lots of 5%.", "Write half."],
          "Frame: “5% is half of 10%, so ___.”", "Bar: split 1 part in 2.", "Writing double. Response: “Is 5% bigger or smaller than 10%?”",
          tell="“Use the word half.”", tools=[BAR_T(100, 10)]),
        N("In this problem we solve a money story.", "60% = QR 720, 15% = QR 180. Paid QR 900. Left: QR 1,200 − QR 900 = QR 300.",
          ["10% = QR 120.", "60% = QR 720.", "15% = QR 180.", "Subtract the total from QR 1,200."],
          "Pre-teach “pays”, “left to pay”. Frame: “QR ___ is left to pay.”", "Bar in 10 parts: shade 6, then 1 and a half.",
          "Stopping at QR 900. Response: “How much is left?”", tell="“Find each part. Then subtract.”",
          reveals="Combines percents in a 2-step story. Note: 25% is left, QR 300. Skip if overloaded.", tools=[BAR_T(1200, 10, unit="QR")]),
        N("In this problem we check Ron.", "20% of 10 = 2 and 10% of 20 = 2. True: the percent and the number can swap.",
          ["Find 20% of 10.", "Find 10% of 20.", "Compare."], "Frame: “Both are ___, so it is true.”", "2 bars in 10 parts.",
          "Circling False. Response: “Work out both.”", tell="“Work out both first.”", reveals="Sees that a% of b = b% of a."),
    ],
    "exit": [
        N("In this problem we find 30% and 75%.", "10% of 600 = 60, × 3 = 180. 25% of 320 = 80, × 3 = 240.", ["10% × 3.", "25% × 3."],
          "Read the question aloud.", "Read aloud; no prompting.", "Dividing by 30 or 75. Note it.", reveals="Multiples of 10% and 25%."),
        N("In this problem we find 99%.", "1% = 60, 6,000 − 60 = 5,940.", ["Find 1%.", "Subtract."], "Read the question aloud.", "Read aloud.",
          "Writing 60 as the answer. Note it.", reveals="Subtraction from 100%."),
    ],
})
