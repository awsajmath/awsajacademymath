"""Grade 5 · Read and write numbers to 10,000,000 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 3 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Commas split a number into parts (millions, thousands, ones); read each part in full, then say
its label (1,250,341 is one million, two hundred fifty thousand, three hundred forty-one); 0 placeholders (2,046,143);
teen and -ty words (5,317,418); a part-whole model to build the words (4,326,509 = 4,000,000 + 326,000 + 509); half a
million is 500,000. US number words (no “and” inside a whole number). Simplified for Grade 5 (SPED / ELL). Test
formats practised: word form, standard form, expanded form, 4-option multiple choice, circle all that apply,
True / False, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        eq_svg, expand, PVT, lines, Q, bx, KEYS)

C7 = KEYS
WRD = lines(1)
WRD2 = lines(2)

WARM4 = [
    calc("96 ÷ 4 =", "24", "Divide", "fluency"),
    Wm(wq("Circle all the factors of 12.", None, None) + choices(["1", "2", "5", "6", "8", "12"]), "1, 2, 6, 12",
       "Which are factors of 12: 1, 2, 5, 6, 8, 12?", "Factors", "last term"),
    Wm(wq("How many grams are in 2 kg?", None, "{B} g"), "2,000", "2 kilograms = ___ grams", "Mass", "last term"),
    Wm(wq("Circle the greater decimal.", None, None) + choices(["0.45", "0.5"]), "0.5", "Which is greater: 0.45 or 0.5?", "Decimals", "last term"),
]

L = dict(
    id="G5_Read_and_write_numbers_to_10000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "grid"],
    grade="Grade 5",
    title="Read and write numbers to 10,000,000",
    ican="I can read and write numbers to 10,000,000 in words and in digits.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 3",
    prereq=[
        Q("Write 326 in words.", "three hundred twenty-six", "Say 326 in words.", None, None),
        Q("Write 4326509 with commas.", "4,326,509", "Put commas in 4326509.", None, bx("4,326,509")),
        Q("What is the value of the 2 in 2,046,143?", "2,000,000", "The value of the 2 in 2,046,143 is ___.", None, bx("2,000,000")),
    ],
    intro=dict(
        vocab=[("word form", "a number in words: one million, two hundred fifty thousand, three hundred forty-one"),
               ("standard form", "a number in digits: 1,250,341"), ("hyphen", "the short line in twenty-six, forty-one")],
        svg=pwl("1,250,341", ["1,000,000", "250,000", "341"], fs=36),
        rule="Read each part between the commas. Then say its label: million, thousand. The ones part has no label.",
        stem="The part before the first comma is ___ million. The next part is ___ thousand. The last part is ___.",
    ),
    ido=[
        dict(prompt="Write 1,250,341 in words.", svg=pwl("1,250,341", ["1,000,000", "250,000", "341"], fs=36), work=WRD2,
             a="one million, two hundred fifty thousand, three hundred forty-one",
             notes="Part 1: one, say “million”. Part 2: two hundred fifty, say “thousand”. Part 3: three hundred forty-one. A comma in the words at each comma."),
        dict(prompt="Write two million, forty-six thousand, one hundred forty-three in digits.", svg=pvc(None, C7, mode="write", group=True), work="",
             a="2,046,143", notes="Millions: 2. Thousands part: forty-six = 046 (3 places, so a 0 holds the hundreds). Ones part: 143."),
    ],
    wedo=[
        dict(prompt="Complete. Then write 4,326,509 in words.", svg=pwl("4,326,509", ["4,000,000", None, "509"], fs=36), work=WRD2,
             a="326,000; four million, three hundred twenty-six thousand, five hundred nine"),
        dict(prompt="Write in digits.", work=fr("five million, three hundred seventeen thousand, four hundred eighteen") + fr(bx("5,317,418")),
             a="5,317,418"),
        dict(prompt="Complete.", work=frs(f"half a million = {bx('', 8)}", f"three and a half million = {bx('', 9)}"), a="500,000; 3,500,000"),
        dict(prompt="Hamad says: “7,010,005 is seven million, ten thousand, five.” Circle True or False.", work=TF, a="True"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 2,615,307 in words.", svg=pwl("2,615,307", ["2,000,000", "615,000", "307"], fs=36), work=WRD2,
             a="two million, six hundred fifteen thousand, three hundred seven"),
        dict(stars=1, prompt="Write in digits.", work=fr("four million, two hundred thousand, sixty") + fr(bx("4,200,060")), a="4,200,060"),
        dict(stars=1, prompt="Write 3,704,215 in expanded form.", svg=expand(3704215, per=2)[0], work="", calc=False,
             a="3,000,000 + 700,000 + 4,000 + 200 + 10 + 5"),
        dict(stars=2, prompt="Which is six million, thirteen thousand, thirty? Circle.", work=mc(["6,130,030", "6,013,030", "6,013,300", "6,300,013"]),
             a="b) 6,013,030"),
        dict(stars=2, prompt="Circle all the numbers that are greater than half a million.", work=choices(["499,000", "550,000", "1,500,000", "50,000"]),
             a="550,000 and 1,500,000"),
        dict(stars=2, prompt="Write 9,080,800 in words.", work=WRD2, a="nine million, eighty thousand, eight hundred"),
        dict(stars=3, prompt="Ali writes one million, seventy thousand, twelve as 1,700,012. Circle True or False. Write the correct number.", work=TF + fr(bx("1,070,012")),
             a="False: 1,070,012. Seventy thousand is 070 in the thousands part."),
        dict(stars=3, prompt="Explain why 1,505,000 says “five hundred five thousand”, not “five hundred, five thousand”.",
             work=fr("505 is one {B} part.") + WRD, a="thousands. The three digits between the commas make one number: five hundred five thousand."),
    ],
    exit=[
        dict(wide=True, prompt="Write in digits: two million, eighty-three thousand, twelve. Then write half a million.", work=frs(f"Digits: {bx('2,083,012')}", f"Half a million: {bx('500,000')}"),
             a="2,083,012; 500,000"),
        dict(wide=True, prompt="Write 4,505,604 in words.", work=WRD2, a="four million, five hundred five thousand, six hundred four"),
    ],
)
L["prereq"][0]["q"] += WRD
L["student_intro"] = "In this lesson we will read and write numbers to 10,000,000 in words and in digits."
finish_warm(L, WARM4, "Give a multiplication chart for box 1 and box 2, a 1 kg and a 1 g picture card for box 3 and a hundredths grid for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 3 · Read and write numbers to 10,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1tuyZuU4Dh9QdapLnnAbrl_o-4oR615nH/view"
L["guide"] = guide(
    one="A big number is read and written in parts split by commas (millions, thousands, ones); say each part in full, then its label: “The part before the first comma is ___ million ...”",
    dnm="every part between commas has 3 digits (forty-six thousand = 046). US words: no “and” inside a whole number; hyphens in twenty-six, forty-one.",
    model="A part-whole model that splits the number at the commas (1,250,341 = 1,000,000 + 250,000 + 341); a grouped place value chart.",
    avoid="Reading digit by digit; “and” after million or thousand; decimals and rounding (later).",
    strands=["divide (fluency)", "factors (last term)", "mass (last term)", "decimals (last term)"],
    checks=["326 in words.", "4,326,509 with commas.", "The 2 in 2,046,143 is 2,000,000."],
    gate="if 3-digit words or commas are not secure, practice reading 6-digit numbers in 2 parts first.",
    vocab=[("word form", "a number in words"), ("standard form", "a number in digits"), ("hyphen", "the short line in twenty-six")],
    words=["“What does each part between the commas tell you?”", "“Read the part, then say its label.”", "“Which places hold 0? We do not say them.”"],
    routine="Split at the commas, read each part, add its label, write it, check the 0s.",
    route=["1,250,341 in words.", "Words to digits: 2,046,143 (the 0 in 046).", "We Do 1, partly worked: 3,140,256 with the first 2 parts in words; students write the last part.", "4,326,509 with a part-whole model.",
           "Teen words: 5,317,418.", "Half a million and three and a half million.", "Hamad: 7,010,005."],
    ido_watch=["<b>Writes 2,46,143:</b> “Each part has 3 digits. Forty-six is 046.”", "<b>Says “and”:</b> “No and. Say the label, then the next part.”"],
    talk="Partner A reads one part, partner B says its label; then swap and write the number.",
    wedo_watch=["<b>Writes 5,370,480:</b> “thir-TEEN or THIR-ty? Say it slowly.”", "<b>Writes 3,05,000 for 3 and a half million:</b> “Half a million is 500,000.”"],
    stuck="Write the number in a grouped chart first. Cover all but one part. Read that part, then its label.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and a number word card on the tables.",
    skip="Protect: read and write with the comma split. Leave the error and Explain items until the split is secure.",
    exits=["2,083,012; 500,000. Shows: 0 placeholders and half a million.", "four million, five hundred five thousand, six hundred four. Shows: 505 is one part."],
    show="Show 8,040,900 on the chart. “Read it. Which parts have 0s? Why do we still write them?”",
    stems="“The part before the first comma is ___ million.” “The next part is ___ thousand.” “The last part is ___.”",
    support="A grouped place value chart, a part-whole model, a number word card, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: word form, standard form, hyphen.",
                      point="Commas split the number into parts. Each part is read like a 3-digit number, then we say its label: million, thousand.",
                      ell="Point to each comma and say the label: “million”, “thousand”. Students echo.",
                      student="“The part before the first comma is 1 million. The next part is 250 thousand. The last part is 341.” Choral, partner, on your own.",
                      tier2="Cover all but one part. Read it. Then show the next part.",
                      watch="Students who read straight across. Response: “Stop at each comma. Say the label.”")

attach(L, {
    "prereq": [
        N("In this problem we write a 3-digit number in words.", "326 = three hundred twenty-six. The hyphen joins twenty and six.", ["Say the hundreds.", "Say the tens and ones.", "Write it."],
          "Word card.", "Say it first, then write.", "Writing “three two six”. Response: “Say the place words.”", stuck="Gate: if this is not secure, practice 3-digit words first."),
        N("In this problem we put in commas.", "From the right, every 3 digits: 509, 326, 4. 4,326,509.", ["Start at the ones.", "Comma every 3 digits."],
          "Frame: “Group in 3s from the right.”", "Chart.", "Grouping from the left. Response: “Start at the ones.”", tools=[PVT(4326509, C7)]),
        N("In this problem we find a value.", "The 2 is in the millions: 2,000,000.", ["Find the 2.", "Which group?", "Write the value."],
          "Frame: “The 2 is worth ___.”", "Grouped chart.", "Writing 2,000. Response: “Which group is it in?”", tools=[PVT(2046143, C7)]),
    ],
    "ido": [
        N("In this problem we write words.", "1,250,341 = 1 million + 250 thousand + 341. Read each part, then say its label.",
          ["Part 1: one, say “million”.", "Part 2: two hundred fifty, say “thousand”.", "Part 3: three hundred forty-one.", "Commas in the words too."],
          "Point to each part as you say it.", "Cover all but one part.", "Saying “one million and ...”. Response: “No and. Label, then the next part.”",
          say="“What does this part tell you?”", tools=[{"k": "partwhole", "whole": 1250341, "parts": [1000000, 250000, 341]}]),
        N("In this problem we write digits.", "two million: 2. forty-six thousand: 046 (3 digits, so 0 hundreds). one hundred forty-three: 143.",
          ["Write 2 in the millions.", "Thousands part: 0, 4, 6.", "Ones part: 1, 4, 3.", "2,046,143."], "Frame: “The thousands part is ___.”",
          "Grouped chart.", "Writing 2,46,143. Response: “Each part has 3 digits.”", student="“The 0 holds the hundred thousands.”", tools=[PVT(2046143, C7)]),
    ],
    "wedo": [
        N("In this problem we use a part-whole model.", "4,326,509 = 4,000,000 + 326,000 + 509. Each part gives words: four million, three hundred twenty-six thousand, five hundred nine.",
          ["Find the middle part: 326,000.", "Read each part.", "Add the labels.", "Write the words."], "Frame: “The next part is ___ thousand.”",
          "Part-whole model.", "Writing 326 for the part. Response: “It is 326 thousand.”", tools=[{"k": "partwhole", "whole": 4326509, "parts": [4000000, 326000, 509]}]),
        N("In this problem we listen for teen and -ty.", "three hundred seventeen thousand: 317. four hundred eighteen: 418. 5,317,418.",
          ["Millions: 5.", "Thousands: 317.", "Ones: 418."], "Say “seven-TEEN”, “eigh-TEEN” slowly.", "Word card: teen and -ty words.",
          "Writing 5,370,480. Response: “teen is 1 ten.”", tools=[PVT(5317418, C7)]),
        N("In this problem we use half a million.", "1 million = 1,000,000. Half of it is 500,000. 3 and a half million = 3,000,000 + 500,000 = 3,500,000.",
          ["Half of 1,000,000: 500,000.", "3 million + half a million.", "3,500,000."], "Frame: “Half a million is ___.”", "Number line 0 to 1,000,000.",
          "Writing 3,050,000. Response: “Half a million is 500,000.”", tools=[{"k": "numberline", "from": 0, "to": 1000000, "step": 100000}]),
        N("In this problem we check Hamad.", "7,010,005: 7 millions, 010 thousands = ten thousand, 005 = five. True.", ["Read each part.", "Say the labels.", "Circle True."],
          "Frame: “It is true because ___.”", "Grouped chart.", "Circling False because of the 0s. Response: “Read each part.”", tools=[PVT(7010005, C7)]),
    ],
    "youdo": [
        N("In this problem we write words.", "2 million, 615 thousand, 307: two million, six hundred fifteen thousand, three hundred seven.",
          ["Read each part.", "Say each label.", "Write with commas."], "Frame: “___ million, ___ thousand, ___.”", "Part-whole model.",
          "Writing “sixty-fifteen”. Response: “615 is six hundred fifteen.”", tell="“Stop at each comma.”", tools=[{"k": "partwhole", "whole": 2615307, "parts": [2000000, 615000, 307]}]),
        N("In this problem we write digits.", "4 million, 200 thousand, 060: 4,200,060.", ["Millions: 4.", "Thousands: 200.", "Ones: 060."], "Frame: “The ones part is ___.”",
          "Grouped chart.", "Writing 4,200,60. Response: “3 digits after each comma.”", tell="“3 digits in each part.”", tools=[PVT(4200060, C7)]),
        N("In this problem we write expanded form.", "3,000,000 + 700,000 + 4,000 + 200 + 10 + 5. No part for the 0.", ["Chart.", "Write each value.", "Skip the 0."],
          "Frame: “The ___ is worth ___.”", "Values under a chart.", "Writing 70,000 for the 7. Response: “Count the places.”", tell="“6 digits are not 0: 6 parts.”",
          tools=[PVT(3704215, C7)]),
        N("In this problem we choose digits.", "six million: 6. thirteen thousand: 013. thirty: 030. 6,013,030.", ["Millions: 6.", "Thousands: 013.", "Ones: 030.", "Circle b)."],
          "Read the choices aloud.", "Grouped chart.", "Circling a) 6,130,030. Response: “Thirteen or one hundred thirty?”", tell="“Write it first, then find it.”",
          tools=[PVT(6013030, C7)]),
        N("In this problem we compare with half a million.", "Half a million is 500,000. 550,000 and 1,500,000 are greater. 499,000 and 50,000 are less.",
          ["Write 500,000.", "Compare each number.", "Circle all greater."], "Frame: “___ is greater than 500,000.”", "Number line to 1,500,000.",
          "Circling 499,000. Response: “Compare the hundred thousands.”", tell="“Half a million: 500,000.”", tools=[{"k": "numberline", "from": 0, "to": 1500000, "step": 100000}]),
        N("In this problem we write words with 0s.", "9 million, 080 thousand, 800: nine million, eighty thousand, eight hundred.", ["Read each part.", "Skip the 0s.", "Write it."],
          "Frame: “___ million, ___ thousand, ___.”", "Chart.", "Writing “eight hundred thousand”. Response: “080 is eighty.”", tell="“We do not say 0.”", tools=[PVT(9080800, C7)]),
        N("In this problem we find an error.", "seventy thousand is 070 in the thousands part, so 1,070,012. 1,700,012 is seven hundred thousand.",
          ["Write each part: 1, 070, 012.", "Compare.", "Circle False.", "Write 1,070,012."], "Frame: “seventy thousand is ___.”", "Chart.",
          "Agreeing. Response: “Is the 7 worth 700,000 or 70,000?”", tell="“3 digits in each part.”", reveals="Words to digits with 0s. Skip if overloaded.",
          tools=[PVT(1070012, C7)]),
        N("In this problem we explain.", "The 3 digits between 2 commas are one part. 505 thousand = five hundred five thousand.",
          ["Find the thousands part: 505.", "Read it as one number.", "Write the reason."], "Frame: “505 is one ___ part.”", "Cover the other parts.",
          "Reading “five hundred, five thousand”. Response: “Read the whole part, then the label.”", tell="“Read the whole part.”", tools=[PVT(1505000, C7)]),
    ],
    "exit": [
        N("In this problem we write digits.", "2,083,012 and half a million = 500,000.", ["Millions: 2.", "Thousands: 083.", "Ones: 012.", "500,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 2,83,12. Note it.", reveals="0 placeholders and half a million."),
        N("In this problem we write words.", "4 million, 505 thousand, 604: four million, five hundred five thousand, six hundred four.", ["Read each part.", "Add labels."],
          "Read aloud.", "Read aloud.", "Writing “five hundred, five thousand”. Note it.", reveals="505 is one part."),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
PW = lambda n, parts: {"k": "partwhole", "whole": n, "parts": parts}
def _RW(n, parts, words, todo="Read"):
    a, b, c = (f"{p:,}" for p in parts)
    return _S([f"Build {n:,} with place value counters on a grouped chart (millions, thousands, ones).", "Put a ruler at each comma to split the parts.", f"{todo} each part, then its label: {words}."],
              [f"Draw a part-whole model: {a}, {b}, {c}.", "Write the words for each part under it.", "Join them with commas."],
              "“Read the part, then say its label.”", [PVT(n, C7), PW(n, list(parts))])
_SUP = {
    "prereq": [
        _S(["Build 326 with base-10: 3 hundreds, 2 tens, 6 ones.", "Say: three hundred, twenty-six."], ["Write 300 + 20 + 6. Write the word under each."], "“Hundreds, then tens and ones.”",
           [{"k": "pvchart", "digits": 326, "cols": ["H", "T", "O"]}]),
        _S(["Write each digit on a card: 4 3 2 6 5 0 9.", "From the ones, count 3 cards and put a comma card. Do it again."], ["Draw the digits in a grouped chart. Mark the commas between the groups."],
           "“Group in 3s from the right.”", [PVT(4326509, C7)]),
        _S(["Build 2,046,143 on a grouped chart.", "The 2 is in the millions: 2 millions = 2,000,000."], ["Circle the 2. Write its value under it."], "“Which group is it in?”", [PVT(2046143, C7)]),
    ],
    "ido": [
        _RW(1250341, (1000000, 250000, 341), "one million, two hundred fifty thousand, three hundred forty-one"),
        _RW(2046143, (2000000, 46000, 143), "2, 046, 143 (0 holds the hundred thousands)", "Write"),
    ],
    "wedo": [
        _RW(4326509, (4000000, 326000, 509), "four million, three hundred twenty-six thousand, five hundred nine"),
        _RW(5317418, (5000000, 317000, 418), "5, 317, 418", "Write"),
        _S(["Lay a 0 to 1 million number line on the floor. Stand at halfway: 500,000.", "From 3 million, walk half a million more: 3,500,000."],
           ["Number line 0 to 1,000,000 with 500,000 marked.", "3,000,000 + 500,000."], "“Half a million is 500,000.”",
           [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "marks": [500000]}, PW(3500000, [3000000, 500000])]),
        _RW(7010005, (7000000, 10000, 5), "seven million, ten thousand, five"),
    ],
    "youdo": [
        _RW(2615307, (2000000, 615000, 307), "two million, six hundred fifteen thousand, three hundred seven"),
        _RW(4200060, (4000000, 200000, 60), "4, 200, 060", "Write"),
        _S(["Build 3,704,215 with place value counters.", "Lift out each column and say its value: 3,000,000, 700,000, 4,000, 200, 10, 5."], ["Write each value under the chart. Skip the 0."],
           "“Each digit is worth its place.”", [PVT(3704215, C7)]),
        _RW(6013030, (6000000, 13000, 30), "6, 013, 030", "Write"),
        _S(["Mark 500,000 on a floor number line to 1,500,000.", "Put each number card on the line. Which are to the right?"], ["Number line 0 to 1,500,000. Mark the 4 numbers."], "“Greater is further right.”",
           [{"k": "numberline", "from": 0, "to": 1500000, "step": 100000, "marks": [50000, 499000, 500000, 550000, 1500000]}]),
        _RW(9080800, (9000000, 80000, 800), "nine million, eighty thousand, eight hundred"),
        _RW(1070012, (1000000, 70000, 12), "1, 070, 012", "Write"),
        _S(["Build 1,505,000 on a grouped chart.", "Cover the millions and the ones parts. Read the thousands part as 1 number: 505.", "Say its label: five hundred five thousand."],
           ["Part-whole model: 1,000,000 and 505,000.", "Write the words under each part."], "“The 3 digits between the commas are 1 number.”", [PVT(1505000, C7), PW(1505000, [1000000, 505000])]),
    ],
    "exit": [
        _RW(2083012, (2000000, 83000, 12), "2, 083, 012", "Write"),
        _RW(4505604, (4000000, 505000, 604), "four million, five hundred five thousand, six hundred four"),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we divide 96 by 4.", steps=["80 ÷ 4 = 20.", "16 ÷ 4 = 4.", "20 + 4 = 24."], point="We split 96 into 80 and 16 and share each part into 4.",
          ell="Frame: “96 divided by 4 is ___.”", tier2="Base-10 shared into 4 groups.", watch="Writing 21 or 92. Response: “Share 9 tens: exchange the 1 ten left.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": 24}],
          support=_S(["Make 96 with 9 tens and 6 ones.", "Share into 4 groups: 2 tens each, exchange the last ten for 10 ones.", "Each group: 24."], ["Bar of 96 in 4 parts: 24 each."],
                     "“Share the tens, then the ones.”", [{"k": "equalgroups", "groups": 4, "each": 24, "total": 96}])),
    _gd26(intro="In this box we circle the factors of 12.", steps=["Find the pairs: 1 × 12, 2 × 6, 3 × 4.", "Circle 1, 2, 6, 12."], point="A factor makes 12 in equal rows with none left over; 5 and 8 leave some over.",
          ell="Frame: “___ is a factor of 12 because ___ × ___ = 12.”", tier2="12 counters in rows.", watch="Circling 8. Response: “8 × what = 12?”",
          tools=[{"k": "array", "rows": 2, "cols": 6}, {"k": "array", "rows": 3, "cols": 4}],
          support=_S(["Take 12 counters.", "Try rows of 1, 2, 5, 6, 8, 12: keep the ones with none left over."], ["Draw arrays 1 by 12, 2 by 6, 3 by 4."], "“Factors make equal rows.”",
                     [{"k": "array", "rows": 2, "cols": 6}])),
    _gd26(intro="In this box we change 2 kg to grams.", steps=["1 kg = 1,000 g.", "2 kg = 2 × 1,000 = 2,000 g."], point="Kilo means 1,000, so each kilogram is 1,000 grams.",
          ell="Frame: “2 kilograms is ___ grams.”", tier2="A 1 kg bag and a 1 g clip.", watch="Writing 200. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2]}],
          support=_S(["Hold two 1 kg bags.", "Each is 1,000 g: 2,000 g."], ["Bar: 2 parts of 1,000 g."], "“2 groups of 1,000.”", [{"k": "convert", "pair": "kg-g", "rows": [1, 2]}])),
    _gd26(intro="In this box we compare 0.45 and 0.5.", steps=["0.5 = 50 hundredths.", "0.45 = 45 hundredths.", "0.5 is greater."], point="Write both as hundredths: 50 is more than 45.",
          ell="Frame: “0.5 is greater than 0.45.”", tier2="Hundred squares.", watch="Circling 0.45 (more digits). Response: “Shade both. Which is more?”", tools=[{"k": "decimalgrid", "shaded": 45}],
          support=_S(["Shade 45 squares on one hundred square and 50 on another.", "Compare: 50 is more."], ["Number line 0 to 1: mark 0.45 and 0.5."], "“Compare hundredths, not the number of digits.”",
                     [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "marks": [0.45, 0.5]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart arrowcards partwhole numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": 24}, {"k": "equalgroups", "groups": 4, "each": 24, "total": 96}, {"k": "barbuilder", "story": "96 ÷ 4 =", "target": {"mode": "share", "total": 96, "groups": 4, "each": 24, "k": "barmodel"}}],
        [{"k": "array", "rows": 2, "cols": 6}, {"k": "multchart", "col": 6, "hit": [2, 6]}, {"k": "areamodel", "a": 2, "b": 6, "split": [[2], [5, 1]]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000]]}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000]], "moves": True}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "digits": "0.45", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 450}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 326, "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "326"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [326]}],
        [{"k": "pvchart", "digits": 4326509, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4326509"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4326509]}],
        [{"k": "pvchart", "digits": 2046143, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2046143"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2046143]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 1250341, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1250341"}, {"k": "partwhole", "whole": 1250341, "parts": [1000000, 250000, 341]}],
        [{"k": "pvchart", "digits": 2046143, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2046143"}, {"k": "partwhole", "whole": 2046143, "parts": [2000000, 46000, 143]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 4326509, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4326509"}, {"k": "partwhole", "whole": 4326509, "parts": [4000000, 326000, 509]}],
        [{"k": "pvchart", "digits": 5317418, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "5317418"}, {"k": "partwhole", "whole": 5317418, "parts": [5000000, 317000, 418]}],
        [{"k": "partwhole", "whole": 3500000, "parts": [3000000, 500000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000}, {"k": "barmodel", "mode": "partwhole", "whole": 3500000, "parts": [3000000, 500000]}],
        [{"k": "pvchart", "digits": 7010005, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "7010005"}, {"k": "partwhole", "whole": 7010005, "parts": [7000000, 10000, 5]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 2615307, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2615307"}, {"k": "partwhole", "whole": 2615307, "parts": [2000000, 615000, 307]}],
        [{"k": "pvchart", "digits": 4200060, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4200060"}, {"k": "partwhole", "whole": 4200060, "parts": [4000000, 200000, 60]}],
        [{"k": "pvchart", "digits": 3704215, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "3704215"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3704215]}],
        [{"k": "pvchart", "digits": 6013030, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "6013030"}, {"k": "partwhole", "whole": 6013030, "parts": [6000000, 13000, 30]}],
        [{"k": "numberline", "from": 0, "to": 1500000, "step": 100000}, {"k": "numberline", "from": 0, "to": 1500000, "step": 100000, "marks": [50000, 499000, 500000, 550000, 1500000]}],
        [{"k": "pvchart", "digits": 9080800, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "9080800"}, {"k": "partwhole", "whole": 9080800, "parts": [9000000, 80000, 800]}],
        [{"k": "pvchart", "digits": 1070012, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1070012"}, {"k": "partwhole", "whole": 1070012, "parts": [1000000, 70000, 12]}],
        [{"k": "pvchart", "digits": 1505000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1505000"}, {"k": "partwhole", "whole": 1505000, "parts": [1000000, 505000]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 2083012, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2083012"}, {"k": "partwhole", "whole": 2083012, "parts": [2000000, 83000, 12]}],
        [{"k": "pvchart", "digits": 4505604, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4505604"}, {"k": "partwhole", "whole": 4505604, "parts": [4000000, 505000, 604]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 24, "total": 96}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 4, "each": 24}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000]]}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "marks": [0.45, 0.5]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 326, "op": "show"}, {"k": "pvchart", "digits": 326, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 4326509, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4326509]}),
        ({"k": "pvchart", "digits": 2046143, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2046143]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 1250341, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 1250341, "parts": [1000000, 250000, 341]}),
        ({"k": "pvchart", "digits": 2046143, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 2046143, "parts": [2000000, 46000, 143]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 4326509, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 4326509, "parts": [4000000, 326000, 509]}),
        ({"k": "pvchart", "digits": 5317418, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 5317418, "parts": [5000000, 317000, 418]}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "marks": [500000]}, {"k": "partwhole", "whole": 3500000, "parts": [3000000, 500000]}),
        ({"k": "pvchart", "digits": 7010005, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 7010005, "parts": [7000000, 10000, 5]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 2615307, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 2615307, "parts": [2000000, 615000, 307]}),
        ({"k": "pvchart", "digits": 4200060, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 4200060, "parts": [4000000, 200000, 60]}),
        ({"k": "pvchart", "digits": 3704215, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3704215]}),
        ({"k": "pvchart", "digits": 6013030, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 6013030, "parts": [6000000, 13000, 30]}),
        ({"k": "numberline", "from": 0, "to": 1500000, "step": 100000, "marks": [50000, 499000, 500000, 550000, 1500000]}, {"k": "numberline", "from": 0, "to": 1500000, "step": 100000}),
        ({"k": "pvchart", "digits": 9080800, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 9080800, "parts": [9000000, 80000, 800]}),
        ({"k": "pvchart", "digits": 1070012, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 1070012, "parts": [1000000, 70000, 12]}),
        ({"k": "pvchart", "digits": 1505000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 1505000, "parts": [1000000, 505000]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 2083012, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 2083012, "parts": [2000000, 83000, 12]}),
        ({"k": "pvchart", "digits": 4505604, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 4505604, "parts": [4000000, 505000, 604]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402


def _bt(n, parts):
    pv = {"k": "pvchart", "digits": n, "show": "hidden", "cols": C7}
    return [pv, {"k": "arrowcards", "n": str(n)}, PW(n, list(parts))], (pv, PW(n, list(parts)))


# decision 7: a partly worked We Do 1 (the I Do 1 type): the millions and thousands parts are in words; students write the last part
_pp = (3000000, 140000, 256)
_b, _t = _bt(3140256, _pp)
add_problem(L, "wedo", dict(prompt="Write 3,140,256 in words.", svg=pwl("3,140,256", ["3,000,000", "140,000", "256"], fs=36),
                            work=fr("three million, one hundred forty thousand,") + WRD,
                            a="three million, one hundred forty thousand, two hundred fifty-six",
                            notes="Partly worked: the millions part and the thousands part are in words. Students write the last part: two hundred fifty-six."),
            dict(intro="In this problem we finish the last step.", point="The first 2 parts are written: three million, one hundred forty thousand. The last part, 256, has no label: two hundred fifty-six.",
                 steps=["Read the first 2 parts together: three million, one hundred forty thousand.", "Point to the last part: 256.", "Students write two hundred fifty-six (with a hyphen)."],
                 say="“The first 2 parts are done. Read the last part: 256. Write it in words.”", student="“The last part is two hundred fifty-six.”",
                 ell="Frame: “The last part is ___.” Number word card on the table.", tier2="Cover the first 2 parts. Build 256 with base 10 and say it.",
                 watch="Writing “two five six” or adding “and”. Response: “Say the hundreds, then the tens and ones: two hundred fifty-six.”",
                 stuck="Reteach the prerequisite: 3-digit numbers in words. Build 256 with base 10: two hundred, fifty-six.", tools=[PW(3140256, list(_pp))]),
            _RW(3140256, _pp, "three million, one hundred forty thousand, two hundred fifty-six"), best=_b, tools=_t, at=0)
# decision 7: 3 ★ problems of one type in a row (write a number in words, with a part-whole picture)
for _i, _n, _pp, _w in ((1, 5408190, (5000000, 408000, 190), "five million, four hundred eight thousand, one hundred ninety"),
                        (2, 7362045, (7000000, 362000, 45), "seven million, three hundred sixty-two thousand, forty-five")):
    _b, _t = _bt(_n, _pp)
    add_problem(L, "youdo", dict(stars=1, prompt=f"Write {_n:,} in words.", svg=pwl(f"{_n:,}", [f"{x:,}" for x in _pp], fs=36), work=WRD2, a=_w),
                dict(intro="In this problem we write words.", point=f"★ Read each part, then its label: {_w}.",
                     steps=["Read each part.", "Say each label: million, thousand.", "Write the words with commas."],
                     tell="“Stop at each comma. Say the label.”", ell="Frame: “___ million, ___ thousand, ___.”", tier2="Cover all but one part.",
                     watch="Saying “and” or reading digit by digit. Response: “Read the whole part, then its label.”",
                     stuck="Reteach the prerequisite: 3-digit numbers in words. Build the part with base 10 and say it.", tools=[PW(_n, list(_pp))]),
                _RW(_n, _pp, _w), best=_b, tools=_t, at=_i)
set_stars(L["youdo"][3], 2)     # words to digits and expanded form follow as ★★
set_stars(L["youdo"][4], 2)
_3 = "Reteach the prerequisite: 3-digit numbers in words. Build 326 with base 10: three hundred, twenty-six."
_C = "Reteach the prerequisite: group in 3s from the right. Put digit cards in a chart and ring 3 cards from the ones."
_D = "Reteach the prerequisite: each part has 3 digits. Write forty-six as 046 in a grouped chart."
_V = "Reteach the prerequisite: the value of a digit. Build 2,046,143 on a grouped chart and point to each column."
_H = "Reteach the prerequisite: half of 1,000,000. Fold a 0 to 1,000,000 paper strip in half: 500,000."
fill_teacher(L, {
    "prereq": [("“Say the hundreds. Then the tens and ones.”", None), ("“Start at the ones. Count 3. Comma.”", _C), ("“Which group is the 2 in?”", _V)],
    "ido": [(None, _3), (None, _D)],
    "wedo": [(None, None), ("“What is the middle part? Read each part, then its label.”", _3), ("“Listen: teen or -ty? Write each part.”", _D),
             ("“Half a million is ___? Add it to 3 million.”", _H), ("“Read each part. Say the labels.”", _D)],
    "youdo": [(None, _3), (None, _3), (None, _3), (None, _D), (None, "Reteach the prerequisite: expanded form. Write 3,704 in a chart and write the value under each digit."),
              (None, _D), (None, _H), (None, _3), (None, _D), (None, _3)],
    "exit": [("“Read it yourself. 3 digits in each part.”", _D), ("“Read it yourself. Read each part, then its label.”", _3)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write in words" problems
