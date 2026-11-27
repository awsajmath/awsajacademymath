"""G5.NBT.1 Place Value (Grade 5, W01-W02). Exam style: G5 NBT Q1's format (a digit worth 10 times / one tenth) with
whole numbers, new numbers only. Alignment rule (27 Nov): the calendar teaches decimal digit values (W06) and powers of
10 with exponents and decimals (W07, G5 NBT Q2) after this unit, so this test has no decimal or exponent item; they are
tested with G5.NBT.3 (the G5.NBT.90 supplement).
On grade: 5.NBT.A.1, 5.NBT.A.2. The unit's whole-number steps (read, compare, round, number line to 10,000,000) are
Grade 4 standards used as review (4.NBT.A.2, 4.NBT.A.3). Negative numbers (6.NS) are not tested.
Ready? comes from G4.NBT.1 (the map's comes_from is G4.NBT.5 Negative Numbers, which has no K-5 CCSS)."""
from tests.items import I, B, BS, ch, frame, big, pvchart, nline, numbers_row, frac

U = dict(
    unit="G5.NBT.1", name="Place Value",
    skills=[
        dict(id="S1", name="Read and write numbers to 10,000,000", steps=["Numbers to 1,000,000", "Numbers to 10,000,000",
             "Read and write numbers to 10,000,000"], ccss="4.NBT.A.2", type="write numeral"),
        dict(id="S2", name="Value of a digit: 10 times and one tenth (whole numbers)",
             steps=["Numbers to 10,000,000", "Powers of 10"],
             ccss="5.NBT.A.1", type="circle letter", exam=["G5 NBT Q1"], anchor=True),
        dict(id="S3", name="Multiply and divide by 10, 100 and 1,000", steps=["Powers of 10"],
             ccss="5.NBT.A.2", type="3 answers", anchor=True),
        # alignment rule (27 Nov): decimal digit values (W06) and exponents with decimals (W07) are taught after this unit
        # (W01-W02, the G5.NBT.90 supplement is tested with G5.NBT.3): G5 NBT Q1 decimals and Q2 are not on these tests
        dict(id="S8", name="Decimal digit values (10 times, one tenth)", test=False,
             steps=["Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left"],
             ccss="5.NBT.A.1", type="circle letter"),
        dict(id="S9", name="Powers of 10 with exponents and decimals", test=False,
             steps=["Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern"],
             ccss="5.NBT.A.2", type="3 answers + written explanation", exam=["G5 NBT Q2"]),
        dict(id="S4", name="Compare and order", steps=["Compare and order any integers"], ccss="4.NBT.A.2", type="symbol in circle"),
        dict(id="S5", name="Round any whole number", steps=["Round any integer"], ccss="4.NBT.A.3", type="write rounded number", anchor=True),
        dict(id="S6", name="Number line to 10,000,000", steps=["Number line to 10,000,000"], ccss="4.NBT.A.2", type="write numeral"),
        dict(id="S7", name="Explain multiplying by 100", steps=["Powers of 10"], ccss="5.NBT.A.2", type="written explanation"),
    ],
    not_tested=[("Negative numbers; compare and order negative integers", "6.NS.C.5-7 (Grade 6): enrichment"),
                ("Decimal digit values and powers of 10 with exponents (G5 NBT Q1 decimals, Q2)", "taught W06-W07, after this unit: tested with G5.NBT.3")],
)

NL = lambda lo, hi, step, a, minor=None: nline(lo, hi, step, labels=[lo, hi], arrow=a, minor=minor, fs=24, W=640)

U["pre"] = [
    I("G4.NBT.1:S2", "ready", "Write the value of the 3 in 438,120.", work=frame(B("30,000")), ccss="4.NBT.A.1", type="fill blank"),
    I("G4.NBT.1:S7", "ready", "Round 248,613 to the nearest 1,000.", work=frame(B("249,000")), ccss="4.NBT.A.3", type="write rounded number"),
    I("G4.NBT.1:S5", "ready", "Write &lt;, &gt; or =.", work=big("305,214 ", BS("&lt;"), " 350,214"), ccss="4.NBT.A.2", type="symbol in circle"),
    I("S1", "new", "Write the number.", svg=pvchart("4206318", cw=72), work=frame(B("4,206,318")), wide=True),
    I("S2", "new", "Write the value of the 6 in 3,650,000.", work=frame(B("600,000")), wrong=[("60,000", "one place off")]),
    I("S2", "new", "Fill in.", work=frame("700 is 10 times ", B(70), "."), wrong=[("7,000", "multiplied by 10")]),
    I("S3", "new", "Fill in.", work=frame("36 × 100 = ", B("3,600")), wrong=[("360", "multiplied by 10 only"), ("36,100", "wrote 100 at the end")]),
    I("S3", "new", "Fill in.", work=frame("4,800 ÷ 10 = ", B(480)), wrong=[("48", "divided by 100")]),
    I("S4", "new", "Write &lt;, &gt; or =.", work=big("4,605,210 ", BS("&lt;"), " 4,650,210")),
    I("S5", "new", "Round 3,428,614 to the nearest 100,000.", work=frame(B("3,400,000")), wrong=[("3,500,000", "rounded up")]),
    I("S6", "new", "Write the number at the arrow.", svg=NL(0, 10000000, 1000000, 6000000), work=frame(B("6,000,000")), wide=True),
]

U["post"] = [
    I("S1", "new", "Write the number.", svg=pvchart("8030405", cw=72), work=frame(B("8,030,405")), wide=True, stars=2,
      wrong=[("834,050", "left out the zeros")]),
    I("S2", "new", "Write the value of the 9 in 6,092,118.", work=frame(B("90,000"))),
    I("S2", "new", "Fill in.", work=frame("The 5 in 500 is ", B(10), " times the 5 in 50."), wrong=[("100", "compared 500 with 5")]),
    I("S3", "new", "Fill in.", work=frame("52 × 1,000 = ", B("52,000")), stars=2, wrong=[("5,200", "multiplied by 100")]),
    I("S3", "new", "Fill in.", work=frame("27 × 100 = ", B("2,700")) + frame("2,500 ÷ 100 = ", B(25)), stars=2,
      wrong=[("270", "multiplied by 10"), ("250", "divided by 10")]),
    I("S4", "new", "Write in order. Start with the smallest.", svg=numbers_row(["3,021,450", "3,201,450", "3,012,450"], fs=32),
      work=frame(B("3,012,450")) + frame(B("3,021,450")) + frame(B("3,201,450")), wide=True, stars=2),
    I("S5", "new", "Round 7,961,305 to the nearest 1,000,000.", work=frame(B("8,000,000")), stars=2, wrong=[("7,000,000", "rounded down")]),
    I("S6", "new", "Write the number at the arrow.", svg=NL(2000000, 3000000, 100000, 2500000), work=frame(B("2,500,000")), wide=True),
    I("S2", "exam", "Which number has a 7 worth this? Circle.", exam="G5 NBT Q1",
      work=frame("10 times the 7 in 26,371") + ch("a) 7,150", "b) 51,207", "c) 86,170", "d) 1,724", right=3), wide=True,
      wrong=[("c)", "chose the same place (7 tens)"), ("a)", "chose 100 times")]),
    I("S2", "exam", "Which number has a 3 worth this? Circle.", exam="G5 NBT Q1",
      work=frame(frac(1, 10), " of the 3 in 45,382") + ch("a) 3,105", "b) 96,350", "c) 21,036", "d) 30,814", right=2), wide=True,
      wrong=[("b)", "chose the same place (3 hundreds)"), ("a)", "chose 10 times")]),
    I("S3", "exam", "Fill in.", wide=True,
      work=frame("58 × 10 = ", B(580)) + frame("58 × 100 = ", B("5,800")) + frame("58 × 1,000 = ", B("58,000")),
      wrong=[("5,810", "wrote 10 at the end")]),
    I("S7", "explain", "Sam says 45 × 100 = 450. Is Sam right? Circle. Then fill in.",
      work=ch("True", "False", right=1) + frame("45 × 100 = 45 × 10 × 10 = ", B("4,500")), wide=True,
      rubric="2 = False and 4,500; 1 = one of them; 0 = neither."),
]

U["diag"] = [
    I("S2", "new", "Write the value of the 8 in 5,837,104.", work=frame(B("800,000")), form="C"),
    I("S3", "new", "Fill in.", work=frame("4,100 ÷ 10 = ", B(410)), form="C"),
    I("S5", "new", "Round 3,684,512 to the nearest 100,000.", work=frame(B("3,700,000")), form="C"),
]
