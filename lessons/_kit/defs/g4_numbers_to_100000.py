"""Grade 4 · Numbers to 100,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 3 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The new ten thousands place (TTh) sits left of the thousands; the value of each digit; read in
groups of three at the comma; adding 30 or 300 changes the tens or hundreds (exchange at 10); the 0 placeholder
(40,020); partition 65,048; place a number on a 60,000 to 70,000 number line. Simplified for Grade 4 (SPED / ELL).
Test formats practised: 4-option multiple choice, circle all that apply, True / False, "Explain". Year build yb78."""
import svg
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl, nline,
                        PVT, lines, Q, bx, NL_T)
from lessons import notes_svg  # noqa: F401

C5 = ["TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("8 × 6 =", "48", "Multiply", "fluency"),
    Wm(wq("A pen costs QR 2.50. A ruler costs QR 1.25. Find the total.", None, "QR {B}"), "3.75",
       "QR 2.50 + QR 1.25 = QR ___", "Money", "last term"),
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
        dict(prompt="Tiny says: “40,020 is 4,020.” Circle True or False.", work=TF + fr(f"40,020 = {bx(6)} + 20"),
             a="False. 40,020 = 40,000 + 20: the 0s hold the thousands and hundreds."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(24153, C5), work=fr(bx("24,153")), a="24,153"),
        dict(stars=1, prompt="What is the value of the 3 in 36,847?", work=mc(["3", "300", "3,000", "30,000"]), a="d) 30,000"),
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
        dict(wide=True, prompt="Write 65,048 in words. What is the value of the 6?", work=lines(1) + fr(f"The 6 is worth {bx(6)}."),
             a="sixty-five thousand, forty-eight; 60,000"),
        dict(wide=True, prompt="Complete.", svg=pwl("40,020", [None, None]), work=fr(f"40,020 = {bx(6)} + {bx(2)}"), a="40,000 + 20"),
    ],
)
L["prereq"][2]["q"] += choices(["hundreds", "tens"])
L["student_intro"] = "In this lesson we will read and write numbers to 100,000. We use the ten thousands place."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, QR coin and note cards for box 2, an apple and a bag of rice to hold for box 3 and fraction strips for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 3 · Numbers to 100,000"
L["guide_url"] = "https://drive.google.com/file/d/1VuVBkIYKEvditSvyvb0WxVE49wDP1DZO/view"
L["guide"] = guide(
    one="A new ten thousands place sits left of the thousands, so every digit's value comes from its place; read 5-digit numbers in two parts at the comma: “The value of the ___ in ___ is ___.”",
    dnm="read in groups of three at the comma (36 thousand, 847). Keep the 0 placeholders (40,020 is not 4,020).",
    model="A TTh Th H T O place value chart with counters; a part-whole model; a number line from 60,000 to 65,000.",
    avoid="Reading digit by digit (“three, six, eight ...”); numbers past 100,000 (next step); rounding.",
    strands=["multiply (fluency)", "money (last term)", "mass (last term)", "fractions (last term)"],
    checks=["2,571 from a chart.", "The 5 in 5,402 is 5,000.", "The 0 in 2,050 holds the hundreds."],
    gate="if reading a Th H T O chart is not secure, build 2,571 with counters first (TA pre-teach).",
    vocab=[("ten thousands", "10 thousands"), ("place value", "what a digit is worth in its place"), ("comma", "splits the thousands from the ones")],
    words=["“What number is shown?”", "“What is the value of this digit? How do you know?”", "“Read it in two parts. Where is the comma?”", "“Which places changed? Why?”"],
    routine="Read it, put it on the chart, say each digit's value, write it in numerals and words, explain the 0.",
    route=["Add the ten thousands place.", "Read 36,847 from counters, then in words.", "+ 30 and + 300: which places change?",
           "Partition 65,048.", "Find the 6 in the thousands.", "Place 62,000 on a number line."],
    ido_watch=["<b>Says “thirty-six eight hundred ...”:</b> “Say thousand at the comma.”", "<b>Writes 36,1147:</b> “11 hundreds: exchange 10 for 1 thousand.”"],
    talk="Partner A reads the part before the comma, partner B reads the part after it; then swap.",
    wedo_watch=["<b>Writes 50 for the missing part:</b> “The 5 is in the thousands place.”", "<b>Counts marks wrong:</b> “What is each mark worth? Count in 1,000s.”"],
    stuck="Cover the ones part with a card. Read the thousands part. Then show the ones part.",
    indep="Check every student's first ★ problem within 2 minutes. Charts, counters and number lines on the tables.",
    skip="Protect: read, value of a digit, partition. Leave the + 300 exchange and the Explain until reading is secure.",
    exits=["sixty-five thousand, forty-eight; 60,000. Shows: read in two parts and value of a digit.", "40,000 + 20. Shows: partition with 0 placeholders."],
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

attach(L, {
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
        N("In this problem we partition 65,048.", "6 ten thousands = 60,000; 5 thousands = 5,000; 0 hundreds; 4 tens; 8 ones.",
          ["Read each place.", "The 5 is in the thousands.", "Write 5,000."], "Frame: “The 5 is worth ___.”", "Part-whole model with counters.",
          "Writing 500. Response: “Count the places from the right.”", tools=[{"k": "partwhole", "whole": 65048, "parts": [60000, 5000, 40, 8]}]),
        N("In this problem we find a 6 in the thousands.", "The thousands is the 4th place from the right. Only 16,520 has a 6 there.",
          ["Count 4 places from the right.", "Is it a 6?", "Circle it."], "Frame: “The 6 is in the ___ place.”", "Write each in a chart.",
          "Circling 61,520. Response: “That 6 is in the ten thousands.”", tools=[PVT(16520, C5)]),
        N("In this problem we read a number line.", "60,000 to 65,000 has 5 jumps, so each mark is 1,000. The arrow is 2 marks on: 62,000.",
          ["Read the ends.", "Each mark: 1,000.", "Count: 61,000, 62,000."], "Frame: “Each mark is worth ___.”", "Count the jumps with a finger.",
          "Writing 60,002. Response: “What is each mark worth?”", tools=[NL_T(60000, 65000, 1000)]),
        N("In this problem we check Tiny.", "4,020 is 4 thousands and 2 tens. 40,020 is 4 ten thousands and 2 tens: the 0s hold the thousands and hundreds.",
          ["Build 40,020.", "Build 4,020.", "Compare.", "Circle False."], "Frame: “Tiny forgot the ___.”", "Two charts side by side.",
          "Circling True. Response: “Is the 4 worth 40,000 or 4,000?”", tools=[PVT(40020, C5)]),
    ],
    "youdo": [
        N("In this problem we read a number from counters.", "2 ten thousands, 4 thousands, 1 hundred, 5 tens, 3 ones: 24,153.",
          ["Count each place.", "Write it.", "Put the comma."], "Frame: “There are ___ ten thousands ...”", "Point and count.",
          "Writing 2,4153. Response: “The comma goes before the last 3 digits.”", tell="“Count every place.”", tools=[PVT(24153, C5)]),
        N("In this problem we choose a value.", "The 3 is in the ten thousands place: 30,000.", ["Find the 3.", "Name its place.", "Circle d)."],
          "Read the choices aloud.", "Write 36,847 in a chart.", "Circling c) 3,000. Response: “Count the places from the right.”",
          tell="“Find the place first.”", tools=[PVT(36847, C5)]),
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
        N("In this problem we write words and a value.", "65 thousand, 48: sixty-five thousand, forty-eight. The 6 is in the ten thousands: 60,000.",
          ["Read in 2 parts.", "Write the words.", "Write the value."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing six thousand. Note it.", reveals="Read in two parts and the value of a digit."),
        N("In this problem we partition 40,020.", "4 ten thousands and 2 tens: 40,000 + 20.", ["Read each place.", "Write the 2 parts."], "Read aloud.",
          "Read aloud.", "Writing 4,000 + 20. Note it.", reveals="Partition with 0 placeholders."),
    ],
})
