"""G1.NBT.1 Place Value (Grade 1, W04-W08; with the supplement G1.NBT.2 Count on to 120, W09). Read aloud.
Exam mirrored: G1 NBT Q1-Q6 (coverage.json), new numbers only."""
from tests.items import I, B, BS, frame, big, b10, ten_frames, cubes_rows, nline, pvchart, labeled

U = dict(
    unit="G1.NBT.1", name="Place Value",
    skills=[
        dict(id="S1", name="Tens and ones (base ten)", steps=["Recognize tens and ones"], ccss="1.NBT.B.2", type="write 'tens / ones'",
             exam=["G1 NBT Q3"], anchor=True),
        dict(id="S2", name="Place value chart", steps=["Use a place value chart"], ccss="1.NBT.B.2", type="write numeral"),
        dict(id="S3", name="Break apart (and flexibly)", steps=["Break apart numbers to 100", "Break apart numbers to 100 in different ways",
             "Write numbers to 100 in expanded form"], ccss="1.NBT.B.2", type="fill blank", anchor=True),
        dict(id="S4", name="Count on to 120", steps=["Numbers to 20", "Count on to 120"], ccss="1.NBT.A.1", type="fill blanks",
             exam=["G1 NBT Q1"]),
        dict(id="S5", name="Count objects by making 10s", steps=["Count objects to 100 by making 10s"], ccss="1.NBT.A.1",
             type="write numeral", exam=["G1 NBT Q2"]),
        dict(id="S6", name="Number line to 100", steps=["10s on the number line to 100", "10s and 1s on the number line to 100",
             "Estimate numbers on a number line"], ccss="1.NBT.A.1", type="write numeral"),
        dict(id="S7", name="Compare with <, > and =", steps=["Compare numbers", "Compare objects", "Order objects and numbers"],
             ccss="1.NBT.B.3", type="symbol in circle", exam=["G1 NBT Q5", "G1 NBT Q6"], anchor=True),
        dict(id="S8", name="Count in 2s, 5s and 10s", steps=["Count in 2s, 5s and 10s", "Count in 3s"], ccss="1.NBT.A.1",
             type="fill blanks", anchor=True),
        dict(id="S9", name="Draw tens and ones", steps=["Recognize tens and ones"], ccss="1.NBT.B.2", type="draw rods+cubes",
             exam=["G1 NBT Q4"]),
    ],
    not_tested=[("Write numbers to 100 in words", "number names are not in 1.NBT (and add reading load)")],
)

U["pre"] = [
    I("K.NBT.2:S2", "ready", "Count in tens.", work=big("10, 20, 30, ", B(40), ", ", B(50)), ccss="K.CC.A.1", type="fill blanks"),
    I("K.CC.2:S1", "ready", "Fill in.", svg=ten_frames(1, 2), work=frame("10 + 2 = ", B(12)), wide=True, ccss="K.NBT.A.1", type="fill blank"),
    I("K.NBT.2:S4", "ready", "Fill in.", work=frame("1 more than 59 is ", B(60), "."), ccss="K.CC.A.2", type="fill blank"),
    I("S1", "new", "How many tens? How many ones?", svg=b10(0, 3, 5, s=12), work=frame(B(3), " tens ", B(5), " ones"), wide=True,
      wrong=[("5 tens 3 ones", "read the ones first")]),
    I("S2", "new", "What number is shown?", svg=pvchart("72", ["T", "O"], cw=90), work=frame(B(72)), wrong=[("27", "read the ones first")]),
    I("S3", "new", "Fill in.", work=frame("64 = ", B(60), " + ", B(4)), wrong=[("6 + 4", "wrote the digit, not the value of the tens")]),
    I("S4", "new", "Write the next 3 numbers.", work=big("86, 87, ", B(88), ", ", B(89), ", ", B(90))),
    I("S6", "new", "What number is the arrow on?", svg=nline(0, 100, 10, labels=list(range(0, 101, 10)), arrow=70, fs=22),
      work=frame(B(70)), wide=True, wrong=[("7", "counted the jumps, not the tens")]),
    I("S8", "new", "Count in 5s.", work=big("15, 20, ", B(25), ", ", B(30))),
    I("S7", "new", "Write &lt;, &gt; or =.", work=big("39 ", BS("&lt;"), " 93"), wrong=[("&gt;", "compared the ones first")]),
]

U["post"] = [
    I("S1", "new", "How many tens? How many ones?", svg=b10(0, 6, 0, s=12), work=frame(B(6), " tens ", B(0), " ones"), wide=True, stars=2,
      wrong=[("60 tens", "wrote the value")]),
    I("S2", "new", "What number is shown?", svg=pvchart("53", ["T", "O"], cw=90), work=frame(B(53))),
    I("S3", "new", "Fill in.", work=frame("73 = 70 + ", B(3)) + frame("73 = 60 + ", B(13)), stars=2,
      wrong=[("3 for the second", "did not see that 1 ten moved to the ones")]),
    I("S4", "new", "Write the next 3 numbers.", work=big("117, ", B(118), ", ", B(119), ", ", B(120)), stars=2,
      wrong=[("1,018", "wrote 100 and 18 side by side")]),
    I("S6", "new", "What number is the arrow on?", svg=nline(30, 40, 1, labels=[30, 40], arrow=37, fs=24), work=frame(B(37)), wide=True,
      stars=2),
    I("S8", "new", "Count in 2s.", work=big("36, 38, ", B(40), ", ", B(42))),
    I("S7", "new", "Write &lt;, &gt; or =.", work=big("71 ", BS("&gt;"), " 17") + big("58 ", BS("="), " 58")),
    I("S5", "exam", "Count the cubes. How many?", svg=cubes_rows(63), work=frame(B(63)), exam="G1 NBT Q2", wide=True,
      wrong=[("36", "wrote the ones first"), ("60 or 66", "miscounted the last row")]),
    I("S9", "exam", "Draw 46 with tens and ones.", work='<div class="drawbox"></div>', a="4 tens (rods) and 6 ones (cubes)",
      exam="G1 NBT Q4", accept="Any clear drawing of 4 tens and 6 ones (sticks and dots are fine)."),
    I("S7", "exam", "Write &lt;, &gt; or =.", svg=labeled(("A", b10(0, 3, 6, s=14)), ("B", b10(0, 4, 1, s=14)), gap=90),
      work=big("A ", BS("&lt;"), " B"), exam="G1 NBT Q6", wide=True, wrong=[("&gt;", "counted more blocks in A (9 pieces)")]),
]

U["diag"] = [
    I("S3", "new", "Fill in.", work=frame("58 = 50 + ", B(8)), form="C"),
    I("S8", "new", "Count in 10s.", work=big("46, 56, ", B(66)), form="C"),
    I("S7", "new", "Write &lt;, &gt; or =.", work=big("82 ", BS("&gt;"), " 28"), form="C"),
]
