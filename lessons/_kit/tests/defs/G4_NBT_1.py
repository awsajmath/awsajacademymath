"""G4.NBT.1 Place Value (Grade 4, W01-W03; with the supplement G4.NBT.90, W05-W06: one tenth / 10 times a digit,
multiply and divide multiples of 10). Exam mirrored: G4 NBT Q1-Q5, new numbers only. No decimals (this unit is whole
numbers; Grade 4 decimals are G4.NF.3)."""
from tests.items import I, B, BS, BW, ch, frame, big, pvchart, nline, numbers_row, speech, frac

U = dict(
    unit="G4.NBT.1", name="Place Value",
    skills=[
        dict(id="S1", name="Read and write numbers to 1,000,000 (chart)", steps=["Numbers to 10,000", "Numbers to 100,000",
             "Numbers to 1,000,000", "Read and write numbers to 1,000,000"], ccss="4.NBT.A.2", type="write numeral"),
        dict(id="S2", name="Value of a digit; 10 times and one tenth", steps=["Powers of 10",
             "Place value: 10 times and one tenth of a digit's value"], ccss="4.NBT.A.1", type="circle letter",
             exam=["G4 NBT Q2"], anchor=True),
        dict(id="S3", name="Expanded form and number names", steps=["Break apart numbers to 1,000,000", "Read and write numbers to 1,000,000"],
             ccss="4.NBT.A.2", type="write forms", exam=["G4 NBT Q3"]),
        dict(id="S4", name="10 / 100 / 1,000 / 10,000 / 100,000 more or less",
             steps=["10 / 100 / 1,000 / 10,000 / 100,000 more or less"], ccss="4.NBT.A.2", type="fill blank"),
        dict(id="S5", name="Compare with <, > and =", steps=["Compare and order numbers to 100,000", "Compare and order numbers to 1,000,000"],
             ccss="4.NBT.A.2", type="symbol in circle", exam=["G4 NBT Q4"], anchor=True),
        dict(id="S6", name="Order numbers", steps=["Compare and order numbers to 100,000", "Compare and order numbers to 1,000,000"],
             ccss="4.NBT.A.2", type="write in order"),
        dict(id="S7", name="Round within 1,000,000", steps=["Round to the nearest 10, 100 or 1,000", "Round within 100,000",
             "Round within 1,000,000"], ccss="4.NBT.A.3", type="4 rounded numbers", exam=["G4 NBT Q5"], anchor=True),
        dict(id="S8", name="Number line to 1,000,000", steps=["Number line to 1,000,000"], ccss="4.NBT.A.2", type="write numeral"),
        dict(id="S9", name="Multiply and divide multiples of 10 (basic facts)",
             steps=["Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30)"], ccss="4.NBT.B.5",
             type="fill blank", exam=["G4 NBT Q1"]),
        dict(id="S10", name="Explain a comparison", steps=["Compare and order numbers to 1,000,000"], ccss="4.NBT.A.2",
             type="written explanation"),
    ],
    not_tested=[("Roman numerals to 1,000", "not in CCSS"), ("Negative numbers", "6.NS.C.5-7 (Grade 6)")],
)

NLM = lambda a, minor=None: nline(0, 1000000, 100000, labels=[0, 1000000], arrow=a, minor=minor, fs=24, W=620)

U["pre"] = [
    I("G3.NBT.1:S2", "ready", "Round 453 to the nearest 10.", work=frame(B(450)), ccss="3.NBT.A.1", type="write rounded number"),
    I("G3.NBT.1:S6", "ready", "Round 6,817 to the nearest 100.", work=frame(B("6,800")), ccss="3.NBT.A.1", type="write rounded number"),
    I("G3.NBT.1:S4", "ready", "Round 247 to the nearest 100.", work=frame(B(200)), ccss="3.NBT.A.1", type="write rounded number"),
    I("S1", "new", "Write the number.", svg=pvchart("304519", cw=78), work=frame(B("304,519")), wide=True,
      wrong=[("34,519", "left out the zero ten thousands")]),
    I("S2", "new", "Write the value of the 7 in 472,105.", work=frame(B("70,000")), wrong=[("7", "wrote the digit"), ("7,000", "one place off")]),
    I("S3", "new", "Fill in the expanded form of 251,846.",
      work=frame("200,000 + ", B("50,000"), " + 1,000 + ", B(800), " + 40 + 6"), wide=True, wrong=[("5,000 and 80", "one place off")]),
    I("S4", "new", "Find 10,000 more than 245,300.", work=frame(B("255,300")), wrong=[("246,300", "added 1,000")]),
    I("S5", "new", "Write &lt;, &gt; or =.", work=big("438,207 ", BS("&gt;"), " 437,207")),
    I("S7", "new", "Round 362,718 to the nearest 1,000.", work=frame(B("363,000")), wrong=[("362,000", "rounded down")]),
    I("S8", "new", "Write the number at the arrow.", svg=NLM(700000), work=frame(B("700,000")), wide=True,
      wrong=[("7", "counted the tick marks"), ("70,000", "one place off")]),
    I("S6", "new", "Write in order. Start with the smallest.", svg=numbers_row([74311, 74131, 71431], fs=34),
      work=frame(B("71,431")) + frame(B("74,131")) + frame(B("74,311")), wide=True),
]

U["post"] = [
    I("S1", "new", "Write the number.", svg=pvchart("602073", cw=78), work=frame(B("602,073")), wide=True, stars=2,
      wrong=[("62,073 or 6,273", "left out a zero")]),
    I("S2", "new", "Write the value of the 5 in 358,914.", work=frame(B("50,000"))),
    I("S3", "new", "Write the number: forty-two thousand, six hundred five.", work=frame(B("42,605")), stars=2,
      wrong=[("42,650", "wrote five as 50"), ("4,265", "left out the zero")]),
    I("S4", "new", "Find 10,000 less than 503,600.", work=frame(B("493,600")), stars=2, wrong=[("502,600", "took away 1,000")]),
    I("S5", "new", "Write &lt;, &gt; or =.", work=big("92,618 ", BS("&lt;"), " 92,681")),
    I("S7", "new", "Round 815,467 to the nearest 10,000.", work=frame(B("820,000")), wrong=[("810,000", "rounded down")]),
    I("S8", "new", "Write the number at the arrow.", svg=NLM(350000, minor=50000), work=frame(B("350,000")), wide=True, stars=2),
    I("S6", "new", "Write in order. Start with the greatest.", svg=numbers_row([405312, 450312, 45312], fs=34),
      work=frame(B("450,312")) + frame(B("405,312")) + frame(B("45,312")), wide=True, stars=2,
      wrong=[("45,312 first", "looked at the first digit, not the number of digits")]),
    I("S7", "exam", "Round 683,452 to the nearest:", wide=True, exam="G4 NBT Q5",
      work=frame("hundred: ", B("683,500")) + frame("thousand: ", B("683,000")) + frame("ten thousand: ", B("680,000"))
      + frame("hundred thousand: ", B("700,000")), wrong=[("683,400", "rounded down at 5")]),
    I("S2", "exam", "Which number has a 6 worth this? Circle.", exam="G4 NBT Q2",
      work=frame(frac(1, 10), " of the 6 in 15,673") + ch("a) 61,205", "b) 38,062", "c) 6,140", "d) 26,300", right=1), wide=True,
      wrong=[("c) or d)", "chose 10 times (6,000), not one tenth (60)")]),
    I("S9", "exam", "Fill in.", work=big("400 ÷ 40 = ", B(10)) + big("70 × 60 = ", B("4,200")), exam="G4 NBT Q1",
      ccss="4.NBT.B.5 4.NBT.B.6", wrong=[("420", "70 × 6"), ("100", "400 ÷ 4")]),
    I("S10", "explain", "Bilal says this. Is Bilal right? Circle. Then fill in.", svg=speech("Bilal", "58,342 is greater than 58,432."),
      work=ch("True", "False", right=1) + frame("Look at the ", BW("hundreds", 9), " first. ", B("58,432"), " is greater."), wide=True,
      rubric="2 = False, the hundreds and 58,432; 1 = False or the reason; 0 = neither."),
]

U["diag"] = [
    I("S2", "new", "Write the value of the 4 in 641,370.", work=frame(B("40,000")), form="C"),
    I("S7", "new", "Round 527,384 to the nearest 10,000.", work=frame(B("530,000")), form="C"),
    I("S5", "new", "Write &lt;, &gt; or =.", work=big("519,340 ", BS("&gt;"), " 518,340"), form="C"),
]
