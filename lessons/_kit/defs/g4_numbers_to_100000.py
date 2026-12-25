"""Grade 4 · Numbers to 100,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 3 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The new ten thousands place (TTh) sits left of the thousands; the value of each digit; read in
groups of three at the comma; adding 30 or 300 changes the tens or hundreds (exchange at 10); the 0 placeholder
(40,020); break apart 65,048; place a number on a 60,000 to 70,000 number line. Simplified for Grade 4 (SPED / ELL).
Test formats practised: 4-option multiple choice, circle all that apply, True / False, "Explain". Year build yb78."""
import svg
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl, nline,
                        PVT, lines, Q, bx, NL_T)
from lessons import notes_svg  # noqa: F401

C5 = ["TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("8 × 6 =", "48", "Multiply", "fluency"),
    Wm(wq("A bag costs QR 25. A ball costs QR 12. Find the total.", None, "QR {B}"), "37",
       "QR 25 + QR 12 = QR ___", "Money", "earlier grade"),
    Wm(wq("Circle the best unit for the mass of an apple.", None, None) + mc(["g", "kg", "L", "m"]), "a) g",
       "Mass of an apple: g, kg, L or m?", "Mass", "last term"),
    Wm(wq("Circle the greater fraction.", None, None) + choices(["1/3", "1/5"]), "1/3",
       "Which is greater: 1/3 or 1/5?", "Fractions", "last term"),
]

L = dict(
    id="G4_Numbers_to_100000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "partwhole", "grid"],
    grade="Grade 4",
    title="Numbers to 100,000",
    ican="I can read, write and show numbers to 100,000 and say the value of each digit.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 3",
    prereq=[
        Q("What number is shown?", "2,571", "What number is shown? ___", pvc(2571, ["Th", "H", "T", "O"]), bx("2,571")),
        Q("What is the value of the 5 in 5,402?", "5,000", "The value of the 5 in 5,402 is ___.", None, bx("5,000")),
        Q("Which place is empty in 2,050? Circle.", "hundreds", "Which place is empty in 2,050: hundreds or tens?", None, None),
    ],
    intro=dict(
        vocab=[("ten thousands", "10 thousands: the place left of the thousands"), ("place value", "what a digit is worth in its place"),
               ("comma", "it splits the thousands from the ones: 36,847")],
        svg=pvc(36847, C5, vals=True),
        rule="Read the part before the comma, say “thousand”, then read the part after the comma.",
        stem="The value of the ___ in ___ is ___.",
    ),
    ido=[
        dict(prompt="What number is shown? Write it in words.", svg=pvc(36847, C5), work=fr(bx("36,847")) + lines(1),
             a="36,847; thirty-six thousand, eight hundred forty-seven",
             notes="3 ten thousands, 6 thousands: 36 thousand. Then 8 hundreds, 4 tens, 7 ones: 847. Read 36, say “thousand”, read 847."),
        dict(wide=True, prompt="Add 30 to 36,847. Then add 300 to 36,847.", svg=pvc(36847, C5, mode="digits"),
             work=frs("36,847 + 30 = {B}", "36,847 + 300 = {B}"), a="36,877; 37,147",
             notes="+ 30: 4 tens + 3 tens = 7 tens. + 300: 8 hundreds + 3 hundreds = 11 hundreds = 1 thousand and 1 hundred: 37,147."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=pwl("65,048", ["60,000", None, "40", "8"]), work=fr(f"65,048 = 60,000 + {bx(5)} + 40 + 8"), a="5,000"),
        dict(prompt="Find the number with a 6 in the thousands place. Circle.", work=choices(["16,520", "61,520", "15,620", "15,260"]),
             a="16,520"),
        dict(prompt="Write the number the arrow points to.", svg=nline(60000, 65000, 1000, at=62000), work=fr(bx("62,000")), a="62,000"),
        dict(prompt="Tariq says: “40,020 is 4,020.” Circle True or False.", work=TF + fr(f"40,020 = {bx(6)} + 20"),
             a="False. 40,020 = 40,000 + 20: the 0s hold the thousands and hundreds."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(24153, C5), work=fr(bx("24,153")), a="24,153"),
        dict(stars=1, prompt="What is the value of the 3 in 83,145?", work=mc(["3", "300", "3,000", "30,000"]), a="c) 3,000"),
        dict(stars=1, prompt="Complete.", work=fr(f"52,306 = 50,000 + 2,000 + {bx(3)} + 6"), a="300"),
        dict(stars=2, prompt="Circle all the numbers with a 7 in the ten thousands place.", work=choices(["71,035", "17,350", "70,503", "7,350"]),
             a="71,035 and 70,503"),
        dict(stars=2, prompt="Write the numeral.", work=fr("forty-one thousand, two&nbsp;hundred&nbsp;six") + fr(bx("41,206")), a="41,206"),
        dict(stars=2, prompt="Write the number the arrow points to.", svg=nline(40000, 50000, 1000, at=47000), work=fr(bx("47,000")), a="47,000"),
        dict(stars=3, prompt="Find 28,950 + 300.", work=fr("28,950 + 300 = {B}"), a="29,250"),
        dict(stars=3, prompt="Explain why 30,500 and 3,500 are not the same.", work=fr("In 30,500 the 3 is worth {B}.") + lines(1),
             a="30,000. In 3,500 the 3 is worth 3,000. The 0 holds the thousands place."),
    ],
    exit=[
        dict(wide=True, prompt="Write 58,036 in words. Write the value of the 5.", work=lines(1) + fr(f"The 5 is worth {bx(6)}."),
             a="fifty-eight thousand, thirty-six; 50,000"),
        dict(wide=True, prompt="Complete.", svg=pwl("70,300", [None, None]), work=fr(f"70,300 = {bx(6)} + {bx(3)}"), a="70,000 + 300"),
    ],
)
L["prereq"][2]["q"] += choices(["hundreds", "tens"])
L["student_intro"] = "In this lesson we will read and write numbers to 100,000. We use the ten thousands place."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, QR note cards for box 2, an apple and a bag of rice to hold for box 3 and fraction strips for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 3 · Numbers to 100,000"
L["guide_url"] = "https://drive.google.com/file/d/1VuVBkIYKEvditSvyvb0WxVE49wDP1DZO/view"
L["guide"] = guide(
    one="A new ten thousands place sits left of the thousands, so every digit's value comes from its place; read 5-digit numbers in two parts at the comma: “The value of the ___ in ___ is ___.”",
    dnm="read in groups of three at the comma (36 thousand, 847). Keep the 0 placeholders (40,020 is not 4,020).",
    model="A TTh Th H T O place value chart with counters; a part-whole model; a number line from 60,000 to 65,000.",
    avoid="Reading digit by digit (“three, six, eight ...”); numbers past 100,000 (next step); rounding.",
    strands=["multiply (fluency)", "money (last term)", "mass (last term)", "fractions (last term)"],
    checks=["2,571 from a chart.", "The 5 in 5,402 is 5,000.", "The 0 in 2,050 holds the hundreds."],
    gate="if reading a Th H T O chart is not secure, build 2,571 with counters first (instructional assistant pre-teach).",
    vocab=[("ten thousands", "10 thousands"), ("place value", "what a digit is worth in its place"), ("comma", "splits the thousands from the ones")],
    words=["“What number is shown?”", "“What is the value of this digit? How do you know?”", "“Read it in two parts. Where is the comma?”", "“Which places changed? Why?”"],
    routine="Read it, put it on the chart, say each digit's value, write it in numerals and words, explain the 0.",
    route=["Add the ten thousands place.", "Read 36,847 from counters, then in words.", "+ 30 and + 300: which places change?",
           "Break apart 65,048.", "Find the 6 in the thousands.", "Place 62,000 on a number line."],
    ido_watch=["<b>Says “thirty-six eight hundred ...”:</b> “Say thousand at the comma.”", "<b>Writes 36,1147:</b> “11 hundreds: exchange 10 for 1 thousand.”"],
    talk="Partner A reads the part before the comma, partner B reads the part after it; then swap.",
    wedo_watch=["<b>Writes 50 for the missing part:</b> “The 5 is in the thousands place.”", "<b>Counts marks wrong:</b> “What is each mark worth? Count in 1,000s.”"],
    stuck="Cover the ones part with a card. Read the thousands part. Then show the ones part.",
    indep="Check every student's first ★ problem within 2 minutes. Charts, counters and number lines on the tables.",
    skip="Protect: read, value of a digit, break apart. Leave the + 300 exchange and the Explain until reading is secure.",
    exits=["fifty-eight thousand, thirty-six; 50,000. Shows: read in two parts and value of a digit.", "70,000 + 300. Shows: break apart with 0 placeholders."],
    show="Show 48,215, then take away 1 thousand counter. “What number now? Which digit changed?” (47,215.)",
    stems="“The value of the ___ in ___ is ___.” “There are ___ ten thousands, ___ thousands ...” “The 0 is a placeholder.”",
    support="A TTh Th H T O chart, counters, number lines, a card to cover part of a number.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten thousands, place value, comma.",
                      point="10 thousands make 1 ten thousand, so the new place is 10 times the thousands place. 36,847: the 3 is worth 30,000.",
                      ell="Point to each place and say its name. Students echo. Show the comma and say “thousand”.",
                      student="“The value of the 3 in 36,847 is 30,000.” Choral, partner, on your own.",
                      tier2="Build 36,847 with counters. Cover the ones part, read the thousands part.",
                      watch="Students who read digit by digit. Response: “Read the part before the comma, then say thousand.”")

NOTES = {
    "prereq": [
        N("In this problem we read a 4-digit number.", "2 thousands, 5 hundreds, 7 tens, 1 one: 2,571.", ["Count each place.", "Write it with a comma."],
          "Frame: “There are ___ thousands ...”", "Counters on a chart.", "Writing 2571. Response: “Comma after the thousands.”",
          stuck="Gate: if this is not secure, build 2,571 with counters first.", tools=[PVT(2571, ["Th", "H", "T", "O"])]),
        N("In this problem we find a value.", "The 5 is in the thousands place: 5,000.", ["Find the 5.", "Name its place.", "Say its value."],
          "Frame: “The 5 is in the ___ place.”", "Point on a chart.", "Writing 5. Response: “5 what?”", tools=[PVT(5402, ["Th", "H", "T", "O"])]),
        N("In this problem we explain the 0.", "Without the 0, 2,050 becomes 250: the 2 drops to the hundreds. The 0 holds the empty hundreds place.",
          ["Cover the 0.", "Read what is left: 250.", "Circle the reason."], "Read both choices aloud.", "Chart with the hundreds empty.",
          "Circling tens. Response: “The tens hold 5. Which place has the 0?”", tools=[PVT(2050, ["Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a 5-digit number.", "36 thousands and 847 ones: thirty-six thousand, eight hundred forty-seven. The comma is where we say “thousand”.",
          ["Count each place.", "Write 36,847.", "Read 36, say “thousand”.", "Read 847."], "Say it together, slowly.", "Cover the ones part with a card.",
          "Reading “three six eight ...”. Response: “Read in 2 parts.”", say="“Where is the comma?”", tools=[PVT(36847, C5)]),
        N("In this problem we add 30 and 300.", "+ 30 adds 3 tens: 36,877. + 300 makes 11 hundreds; 10 hundreds = 1 thousand, so 37,147.",
          ["+ 30: 3 more tens.", "+ 300: 3 more hundreds.", "11 hundreds: exchange 10 for 1 thousand.", "Read 37,147."],
          "Frame: “Adding 300 changes the ___ and the ___.”", "Counters: exchange.", "Writing 36,1147. Response: “10 hundreds make 1 thousand.”",
          student="“The hundreds and the thousands changed.”", tools=[PVT(36847, C5)]),
    ],
    "wedo": [
        N("In this problem we break apart 65,048.", "6 ten thousands = 60,000; 5 thousands = 5,000; 0 hundreds; 4 tens; 8 ones.",
          ["Read each place.", "The 5 is in the thousands.", "Write 5,000."], "Frame: “The 5 is worth ___.”", "Part-whole model with counters.",
          "Writing 500. Response: “Count the places from the right.”", tools=[{"k": "partwhole", "whole": 65048, "parts": [60000, 5000, 40, 8]}]),
        N("In this problem we find a 6 in the thousands.", "The thousands is the 4th place from the right. Only 16,520 has a 6 there.",
          ["Count 4 places from the right.", "Is it a 6?", "Circle it."], "Frame: “The 6 is in the ___ place.”", "Write each in a chart.",
          "Circling 61,520. Response: “That 6 is in the ten thousands.”", tools=[PVT(16520, C5)]),
        N("In this problem we read a number line.", "60,000 to 65,000 has 5 jumps, so each mark is 1,000. The arrow is 2 marks on: 62,000.",
          ["Read the ends.", "Each mark: 1,000.", "Count: 61,000, 62,000."], "Frame: “Each mark is worth ___.”", "Count the jumps with a finger.",
          "Writing 60,002. Response: “What is each mark worth?”", tools=[NL_T(60000, 65000, 1000)]),
        N("In this problem we check Tariq.", "4,020 is 4 thousands and 2 tens. 40,020 is 4 ten thousands and 2 tens: the 0s hold the thousands and hundreds.",
          ["Build 40,020.", "Build 4,020.", "Compare.", "Circle False."], "Frame: “Tariq forgot the ___.”", "Two charts side by side.",
          "Circling True. Response: “Is the 4 worth 40,000 or 4,000?”", tools=[PVT(40020, C5)]),
    ],
    "youdo": [
        N("In this problem we read a number from counters.", "2 ten thousands, 4 thousands, 1 hundred, 5 tens, 3 ones: 24,153.",
          ["Count each place.", "Write it.", "Put the comma."], "Frame: “There are ___ ten thousands ...”", "Point and count.",
          "Writing 2,4153. Response: “The comma goes before the last 3 digits.”", tell="“Count every place.”", tools=[PVT(24153, C5)]),
        N("In this problem we choose a value.", "The 3 is in the thousands place: 3,000.", ["Find the 3.", "Name its place.", "Circle c)."],
          "Read the choices aloud.", "Write 83,145 in a chart.", "Circling d) 30,000. Response: “Count the places from the right.”",
          tell="“Find the place first.”", tools=[PVT(83145, C5)]),
        N("In this problem we find a missing part.", "52,306: 5 ten thousands, 2 thousands, 3 hundreds, 0 tens, 6 ones. The missing part is 300.",
          ["Read each place.", "Which part is missing?", "Write 300."], "Frame: “The 3 is worth ___.”", "Part-whole model.",
          "Writing 30. Response: “Which place is the 3 in?”", tell="“One part for each place.”", tools=[{"k": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}]),
        N("In this problem we find 7 ten thousands.", "Ten thousands is the 5th place from the right. 71,035 and 70,503 have 7 there.",
          ["Count 5 places from the right.", "Is it a 7?", "Circle all that are."], "Frame: “The 7 is worth ___.”", "Write each in a chart.",
          "Circling 7,350. Response: “It has only 4 digits.”", tell="“There may be more than 1.”", tools=[PVT(71035, C5)]),
        N("In this problem we write a numeral.", "forty-one thousand: 41 before the comma. two hundred six: 206 after the comma. 41,206.",
          ["Write the thousands part: 41.", "Write a comma.", "Write 206: 3 digits."], "Pre-teach “six” vs “sixty”. Frame: “___ thousand, ___.”",
          "A chart to write the digits in.", "Writing 41,26. Response: “After the comma we need 3 digits.”", tell="“3 digits after the comma.”",
          tools=[PVT(41206, C5)]),
        N("In this problem we read a number line.", "40,000 to 50,000 in 10 jumps: each mark is 1,000. The arrow is 7 marks on: 47,000.",
          ["Read the ends.", "Each mark is 1,000.", "Count the marks."], "Frame: “Each mark is worth ___.”", "Count with a finger.",
          "Writing 40,007. Response: “Count in 1,000s.”", tell="“Find what each mark is worth.”", tools=[NL_T(40000, 50000, 1000)]),
        N("In this problem we add 300 across 10 hundreds.", "9 hundreds + 3 hundreds = 12 hundreds = 1 thousand and 2 hundreds: 29,250.",
          ["Add 3 hundreds: 12 hundreds.", "Exchange 10 hundreds for 1 thousand.", "Read 29,250."], "Frame: “10 hundreds make ___.”",
          "Counters: exchange.", "Writing 28,1250. Response: “Exchange 10 hundreds.”", tell="“Watch the 9 hundreds.”", tools=[PVT(28950, C5)]),
        N("In this problem we explain why 2 numbers differ.", "30,500: the 3 is in the ten thousands (30,000). 3,500: the 3 is in the thousands (3,000). The 0 changes the place.",
          ["Write both in charts.", "Find the 3 in each.", "Compare the values."], "Frame: “In 30,500 the 3 is worth ___.”",
          "Two charts side by side.", "Saying “they have the same digits”. Response: “Is the 3 in the same place?”", tell="“Look at the place of the 3.”",
          tools=[PVT(30500, C5)]),
    ],
    "exit": [
        N("In this problem we write words and a value.", "58 thousand, 36: fifty-eight thousand, thirty-six. The 5 is in the ten thousands: 50,000.",
          ["Read in 2 parts.", "Write the words.", "Write the value."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing five thousand or fifty-eight thousand, three hundred six. Note it.", reveals="Read in two parts and the value of a digit.", tools=[PVT(58036, C5)]),
        N("In this problem we break apart 70,300.", "7 ten thousands and 3 hundreds: 70,000 + 300.", ["Read each place.", "Write the 2 parts."], "Read aloud.",
          "Read aloud.", "Writing 7,000 + 300 or 70,000 + 3. Note it.", reveals="Break apart with 0 placeholders.", tools=[{"k": "partwhole", "whole": 70300, "parts": [70000, 300]}]),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


C4 = ["Th", "H", "T", "O"]
PS = lambda n, cols=C5: {"k": "pvchart", "digits": n, "cols": list(cols)}
SUP = {
    "prereq": [
        S(["Build 2,571 with place value counters on a Th H T O chart.", "Count each column: 2, 5, 7, 1.", "Write 2,571."], ["Draw the chart. Write the count under each column."],
          "“Count each column. The comma goes after the thousands.”", [PS("2,571", C4)]),
        S(["Build 5,402 with counters.", "Point to the 5 thousands counters.", "5 thousands = 5,000."], ["Draw the chart. Shade the Th column. Write 5,000 under it."],
          "“The 5 is in the thousands place, so it is worth 5,000.”", [PS("5,402", C4)]),
        S(["Build 2,050 with counters.", "Which column has no counters? The hundreds.", "Write a 0 there."], ["Draw the chart: 2 | 0 | 5 | 0.", "Cover the hundreds 0: 250 is wrong."],
          "“The 0 holds the empty hundreds place.”", [PS("2,050", C4)]),
    ],
    "ido": [
        S(["Build 36,847 with counters on a TTh to O chart.", "Cover the H T O part with a card. Read 36 thousand.", "Uncover. Read 847."],
          ["Write 36,847. Circle the 2 parts at the comma.", "Write the words under each part."], "“Read the part before the comma, say thousand, then read the rest.”", [PS("36,847")]),
        S(["Build 36,847. Add 3 tens counters: 7 tens. Read 36,877.", "Build 36,847 again. Add 3 hundreds counters: 11 hundreds.", "Exchange 10 hundreds for 1 thousand. Read 37,147."],
          ["Number line 36,800 to 37,200 in 100s.", "Jump 300 from 36,847: it passes 37,000."], "“10 hundreds make 1 thousand. We exchange.”",
          [PS("36,847"), NL_T(36800, 37200, 100, labels="ends", marks=[36847, 37147])]),
    ],
    "wedo": [
        S(["Build 65,048 with counters.", "Move each column into its own part: 60,000, 5,000, 0, 40, 8.", "The thousands part is 5,000."],
          ["Draw a part-whole model. One part for each place that is not 0."], "“Each digit makes a part. The 5 is worth 5,000.”",
          [{"k": "partwhole", "whole": 65048, "parts": [60000, 5000, 40, 8]}, PS("65,048")]),
        S(["Write each number on a place value chart.", "Point to the Th column each time.", "Only 16,520 has a 6 there."], ["Draw 4 charts. Shade the Th column in each."],
          "“The thousands is the 4th place from the right.”", [PS("16,520"), PS("61,520")]),
        S(["Make a paper strip 60,000 to 65,000. Fold into 5 equal parts.", "Each fold is 1,000. Count to the arrow: 61,000, 62,000."],
          ["Write the number under every mark: 60,000, 61,000 ... 65,000."], "“5 jumps from 60,000 to 65,000: each jump is 1,000.”",
          [NL_T(60000, 65000, 1000, labels="all", marks=[62000])]),
        S(["Build 40,020: 4 counters in TTh, 2 in T.", "Build 4,020: 4 counters in Th, 2 in T.", "The 4 is in a different place."],
          ["Draw 2 charts, one above the other.", "40,020: 4 | 0 | 0 | 2 | 0. 4,020: 4 | 0 | 2 | 0."], "“The 0s hold the places. 40,020 is 10 times as many thousands.”",
          [PS("40,020"), PS("4,020")]),
    ],
    "youdo": [
        S(["Build the number with counters like the picture.", "Count each column: 2, 4, 1, 5, 3.", "Write 24,153."], ["Write the count under each column of the chart."],
          "“Count each column. 5 digits: the comma goes after the thousands.”", [PS("24,153")]),
        S(["Build 83,145 with counters.", "Point to the 3: Th column.", "3 thousands = 3,000."], ["Chart: shade the Th column. Write 3,000."],
          "“The place tells the value. The 3 is in the thousands.”", [PS("83,145")]),
        S(["Build 52,306 with counters.", "Make a part for each column: 50,000, 2,000, 300, 6.", "The missing part is 300."],
          ["Draw a part-whole model with 4 parts."], "“The 3 is in the hundreds: it is worth 300.”", [{"k": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}]),
        S(["Write each number on a chart.", "Point to the TTh column each time.", "71,035 and 70,503 have 7 there."], ["Draw 4 charts. Shade the TTh column."],
          "“7,350 has only 4 digits: no ten thousands.”", [PS("71,035"), PS("70,503")]),
        S(["Build forty-one thousand: 4 TTh counters, 1 Th counter.", "Build two hundred six: 2 H, 0 T, 6 O.", "Read 41,206."],
          ["Draw the chart. Write 4 1 | 2 0 6."], "“3 digits after the comma: 206.”", [PS("41,206")]),
        S(["Make a paper strip 40,000 to 50,000. Mark 10 equal jumps.", "Count jumps to the arrow: 7.", "Read 47,000."],
          ["Write the number under every mark: 40,000, 41,000 ... 50,000."], "“10 jumps from 40,000 to 50,000: each jump is 1,000.”",
          [NL_T(40000, 50000, 1000, labels="all", marks=[47000])]),
        S(["Build 28,950. Add 3 hundreds counters: 12 hundreds.", "Exchange 10 hundreds for 1 thousand.", "Read 29,250."],
          ["Number line 28,900 to 29,300 in 100s.", "Jump 300 from 28,950: it passes 29,000."], "“10 hundreds make 1 thousand.”",
          [PS("28,950"), NL_T(28900, 29300, 100, labels="ends", marks=[28950, 29250])]),
        S(["Build 30,500: 3 TTh, 5 H.", "Build 3,500: 3 Th, 5 H.", "Compare where the 3 is."], ["Draw 2 charts, one above the other. Circle the 3 in each."],
          "“Same digits, different places. The 0 holds the thousands.”", [PS("30,500"), PS("3,500")]),
    ],
    "exit": [
        S(["Build 58,036 with counters.", "Cover H T O. Read fifty-eight thousand.", "Uncover. Read thirty-six. The 5 is in TTh: 50,000."],
          ["Write 58,036. Circle the 2 parts at the comma."], "“Read in 2 parts. Find the place of the 5.”", [PS("58,036")]),
        S(["Build 70,300: 7 TTh, 3 H.", "Make a part for each column with counters: 70,000 and 300."], ["Draw a part-whole model with 2 parts."],
          "“The 0s are empty places. Only 2 parts.”", [{"k": "partwhole", "whole": 70300, "parts": [70000, 300]}, PS("70,300")]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 6.", steps=["Find column 8 on the chart.", "Go down to row 6.", "Write 48."],
       point="8 × 6 is 8 groups of 6. 5 sixes are 30 and 3 more sixes are 18: 48.", ell="Frame: “8 times 6 is 48.”",
       tier2="Double 4 × 6 = 24: 48.", watch="Writing 42 or 56. Response: “Count 8 groups of 6.”",
       tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}],
       support=S(["Make 8 rows of 6 counters.", "Count 4 rows: 24. 4 more rows: 24. Total 48."], ["Draw an 8 by 6 array. Split it after 4 rows: 24 + 24."],
                 "“8 sixes is double 4 sixes.”", [{"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}])),
    gd(intro="In this box we add 2 prices: QR 25 and QR 12.", steps=["Add the tens: 20 + 10 = 30.", "Add the ones: 5 + 2 = 7.", "Write QR 37."],
       point="The total is what we pay for both. We add the riyals.", ell="Frame: “The total is QR 37.”",
       tier2="Use QR notes: 2 tens and 5 ones, then 1 ten and 2 ones.", watch="Writing 13 (subtracted). Response: “Total means add.”",
       tools=[{"k": "coins", "bills": [10, 10, 5, 10, 1, 1], "total": False}],
       support=S(["Lay out QR 25 in notes: 10, 10, 5.", "Lay out QR 12: 10, 1, 1.", "Count all the notes: QR 37."], ["Bar model: QR 25 and QR 12, whole is ?"],
                 "“Both prices together: add.”", [{"k": "coins", "bills": [10, 10, 5, 10, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 12], "unit": "QR", "answer": 37}])),
    gd(intro="In this box we choose the unit for the mass of an apple.", steps=["Mass is how heavy.", "An apple is light: grams.", "Circle a) g."],
       point="Grams measure light things; kilograms measure heavy things. L is for capacity and m is for length.", ell="Frame: “An apple is measured in grams.”",
       tier2="Hold an apple and a 1 kg bag of rice.", watch="Circling kg. Response: “Is an apple as heavy as a bag of rice?”",
       tools=[{"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}],
       support=S(["Hold an apple in one hand and a 1 kg bag in the other.", "The apple is much lighter: grams."], ["Draw a dial scale. The apple's needle is near 150 g."],
                 "“Light things: grams. Heavy things: kilograms.”", [{"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}])),
    gd(intro="In this box we compare 1 third and 1 fifth.", steps=["Both have 1 part.", "Thirds are bigger parts than fifths.", "Circle 1 third."],
       point="The whole is split into fewer parts for thirds, so each third is bigger. 1 third is greater than 1 fifth.", ell="Frame: “1 third is greater than 1 fifth.”",
       tier2="Fraction strips: put 1 third over 1 fifth.", watch="Circling 1 fifth because 5 is bigger. Response: “More parts means smaller parts.”",
       tools=[{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}],
       support=S(["Lay a 1 third strip over a 1 fifth strip.", "The third is longer."], ["Draw 2 bars the same length: one in 3 parts, one in 5 parts.", "Shade 1 part of each."],
                 "“Fewer parts: bigger parts.”", [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "coins", "bills": [10, 10, 5, 10, 1, 1], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 12], "unit": "QR", "answer": 37}],
        [{"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [150]}],
        [{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}, {"k": "fractionstrips", "dens": [1, 3, 5], "line": "1/3"}, {"k": "fractionbar", "den": 3, "shaded": 1}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 2571, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 2571, "split": True}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2571]}],
        [{"k": "pvchart", "digits": 5402, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 5402, "split": True}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5402]}],
        [{"k": "pvchart", "digits": 2050, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 2050, "split": True}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2050]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 36847, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 36847, "split": True}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [36847]}],
        [{"k": "pvchart", "digits": 36847, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 36847, "split": True}, {"k": "numberline", "from": 36800, "to": 37200, "step": 100, "labels": "ends", "marks": [36847, 37147]}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 65048, "parts": [60000, 5000, 40, 8]}, {"k": "arrowcards", "n": 65048, "split": True}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [65048]}],
        [{"k": "pvchart", "digits": 16520, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 16520, "split": True}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [16520]}],
        [{"k": "numberline", "from": 60000, "to": 65000, "step": 1000}, {"k": "pvchart", "digits": 62000}, {"k": "estimateline", "from": 60000, "to": 65000, "n": "?", "at": 62000, "half": True, "ticks": "all"}],
        [{"k": "pvchart", "digits": 40020, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 40020, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [40020]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 24153, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 24153, "split": True}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": "ends", "marks": [24153]}],
        [{"k": "pvchart", "digits": 83145, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 83145, "split": True}, {"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "labels": "ends", "marks": [83145]}],
        [{"k": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}, {"k": "barmodel", "mode": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}],
        [{"k": "pvchart", "digits": 71035, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 71035, "split": True}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "ends", "marks": [71035]}],
        [{"k": "pvchart", "digits": 41206, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 41206, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [41206]}],
        [{"k": "numberline", "from": 40000, "to": 50000, "step": 1000}, {"k": "pvchart", "digits": 47000}, {"k": "estimateline", "from": 40000, "to": 50000, "n": "?", "at": 47000, "half": True, "ticks": "all"}],
        [{"k": "pvchart", "digits": 28950, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 28950, "split": True}, {"k": "partwhole", "whole": "?", "parts": [28950, 300], "answer": 29250}],
        [{"k": "pvchart", "digits": 30500, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 30500, "split": True}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [30500]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 58036, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 58036, "split": True}, {"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "labels": "ends", "marks": [58036]}],
        [{"k": "partwhole", "whole": 70300, "parts": [70000, 300]}, {"k": "arrowcards", "n": 70300, "split": True}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "ends", "marks": [70300]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}),
        ({"k": "coins", "bills": [10, 10, 5, 10, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 12], "unit": "QR", "answer": 37}),
        ({"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [150]}),
        ({"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "2,571", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "2,571", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "5,402", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "5,402", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "2,050", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "2,050", "cols": ["Th", "H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "36,847", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 36847, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "36,847", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 36800, "to": 37200, "step": 100, "labels": "ends", "marks": [36847, 37147]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "65,048", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 65048, "parts": [60000, 5000, 40, 8]}),
        ({"k": "pvchart", "digits": "16,520", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "16,520", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "numberline", "from": 60000, "to": 65000, "step": 1000, "labels": "all", "marks": [62000]}, {"k": "numberline", "from": 60000, "to": 65000, "step": 1000}),
        ({"k": "pvchart", "digits": "40,020", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "40,020", "cols": ["TTh", "Th", "H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "24,153", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "24,153", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "83,145", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "83,145", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}, {"k": "partwhole", "whole": 52306, "parts": [50000, 2000, 300, 6]}),
        ({"k": "pvchart", "digits": "71,035", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "71,035", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "41,206", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "41,206", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "all", "marks": [47000]}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000}),
        ({"k": "pvchart", "digits": "28,950", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 28900, "to": 29300, "step": 100, "labels": "ends", "marks": [28950, 29250]}),
        ({"k": "pvchart", "digits": "30,500", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "30,500", "cols": ["TTh", "Th", "H", "T", "O"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "58,036", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 58036, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "70,300", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 70300, "parts": [70000, 300]}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_PL = ("ten thousands", "thousands", "hundreds", "tens", "ones")


def _read(n, say=None):
    """a "What number is shown?" support card for a 5-digit number"""
    d = [int(c) for c in f"{n:05d}"]
    return S([f"Put {d[0]}, {d[1]}, {d[2]}, {d[3]} and {d[4]} counters in the TTh, Th, H, T, O columns.", "Count each column. Write the digits.", "Put the comma before the last 3 digits."],
             [f"Write {d[0] * 10000:,} + {d[1] * 1000:,} + {d[2] * 100} + {d[3] * 10} + {d[4]}.", f"Write {n:,}."],
             say or "“How many in each place? That is the digit.”", [PS(f"{n:,}")])


# decision 7: a partly worked We Do 1 (the I Do 1 type): each place is counted; students write the number
add_problem(L, "wedo", dict(prompt="What number is shown?", svg=pvc(21314, C5), work=fr("2 ten thousands, 1 thousand, 3 hundreds, 1 ten, 4 ones is " + bx("21,314") + "."),
                            a="21,314", notes="Partly worked: each place is counted. Students write the number with the comma."),
            dict(intro="In this problem we finish the last step.", point="Each place is counted: 2 ten thousands, 1 thousand, 3 hundreds, 1 ten, 4 ones. Students write 21,314. The comma comes before the last 3 digits.",
                 steps=["Read the line: 2 ten thousands, 1 thousand, 3 hundreds, 1 ten, 4 ones.", "Write the digits in order: 2, 1, 3, 1, 4.", "Put the comma: 21,314."],
                 say="“Each place is counted. Write the number. Where does the comma go?”", student="“The number is 21,314. Twenty-one thousand, three hundred fourteen.”",
                 ell="Frame: “The number is ___.”", tier2="Counters on a chart: count each column again.",
                 watch="Writing 2,1314. Response: “The comma goes before the last 3 digits.”",
                 stuck="Reteach the prerequisite: read a 4-digit number from counters. Build 1,314 on a Th H T O chart.", tools=[PVT(21314, C5)]),
            _read(21314, "“Read 21, say thousand, read 314.”"),
            best=[PVT(21314, C5), {"k": "base10", "a": 21314, "op": "show"}], tools=(PVT(21314, C5), PVT(21314, C5)), at=0)
# decision 7: 3 ★ problems of one type in a row (What number is shown?): 24,153 and new 31,205 and 42,163; then the value of the 3 and the missing part
for _n, _at in ((31205, 1), (42163, 2)):
    _ds = f"{_n:,}"; _d = [int(c) for c in f"{_n:05d}"]
    add_problem(L, "youdo", dict(stars=1, prompt="What number is shown?", svg=pvc(_n, C5), work=fr(bx(_ds)), a=_ds),
                dict(intro="In this problem we read a number from counters.",
                     point=", ".join(f"{v} {p}" for v, p in zip(_d, _PL)) + f": {_ds}." + (" No tens: write 0." if _d[3] == 0 else ""),
                     steps=["Count each place.", "Write it." + (" Write 0 for the empty tens." if _d[3] == 0 else ""), "Put the comma."],
                     ell="Frame: “There are ___ ten thousands ...”", tier2="Point and count.",
                     watch=("Writing 3,125. Response: “The tens are empty. Write 0.”" if _d[3] == 0 else f"Writing {str(_n)[0]},{str(_n)[1:]}. Response: “The comma goes before the last 3 digits.”"),
                     tell="“Count every place.”", stuck="Reteach the prerequisite: read a 4-digit number from counters. Build 2,571 on a Th H T O chart.", tools=[PVT(_n, C5)]),
                _read(_n), best=[PVT(_n, C5), {"k": "base10", "a": _n, "op": "show"}], tools=(PVT(_n, C5), PVT(_n, C5)), at=_at)
_R = "Reteach the prerequisite: read a 4-digit number from counters. Build 2,571 on a Th H T O chart and count each column."
_V = "Reteach the prerequisite: the value of a digit in a 4-digit number. In 5,402, the 5 is 5 thousands: 5,000."
_X = "Reteach the prerequisite: 10 hundreds make 1 thousand. Swap 10 hundred counters for 1 thousand counter."
_N = "Reteach the prerequisite: count in 1,000s on a number line: 60,000, 61,000, 62,000."
fill_teacher(L, {
    "prereq": [("“Count each column. Where does the comma go?”", None), ("“Which place is the 5 in?”", "Reteach the prerequisite: the value of a digit in a 3-digit number. In 348, the 4 is 40."),
               ("“Cover the 0. What number is left?”", "Reteach the prerequisite: the 0 placeholder. Build 2,050 with no hundreds counters.")],
    "ido": [(None, _R), ("“3 more tens. 3 more hundreds. Which places change?”", _X)],
    "wedo": [(None, None), ("“Which place is the 5 in? What is it worth?”", _V), ("“Count 4 places from the right. Is it a 6?”", _V),
             ("“What is each mark worth? Count in 1,000s.”", _N), ("“Is Tariq right? Build 40,020.”", "Reteach the prerequisite: the 0 placeholder. Build 4,020 and 40,020 side by side.")],
    "youdo": [(None, _R), (None, None), (None, None), (None, _V), (None, _V), (None, _V),
              (None, "Reteach the prerequisite: read a number in 2 parts. Say 41, then thousand, then 206."), (None, _N), (None, _X),
              (None, "Reteach the prerequisite: the 0 placeholder. Build 30,500 and 3,500 side by side.")],
    "exit": [("“Read it yourself. Read it in 2 parts.”", _V), ("“Read it yourself. One part for each place that is not 0.”", _V)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What number is shown?" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
