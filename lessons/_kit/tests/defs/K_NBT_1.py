"""K.NBT.1 Place Value within 50 (Kindergarten, W19-W20). Read aloud. Exam mirrored: K NBT Q1-Q3 (teen numbers).
On-grade CCSS only: K.CC.A.1, K.CC.A.2, K.CC.B.4, K.NBT.A.1. Tens and ones above 20 (1.NBT.B.2) are not tested."""
from tests.items import I, B, frame, big, b10, ten_frames, counters, stars_set

U = dict(
    unit="K.NBT.1", name="Place Value within 50",
    skills=[
        dict(id="S1", name="Count from 20 to 50", steps=["Count from 20 to 50"], ccss="K.CC.A.1", type="fill blanks", anchor=True),
        dict(id="S2", name="Count in tens to 50", steps=["20, 30, 40 and 50", "Count by making groups of tens"], ccss="K.CC.A.1",
             type="fill blanks", anchor=True),
        dict(id="S3", name="Count a group (how many?)", steps=["Count by making groups of tens"], ccss="K.CC.B.4", type="write numeral"),
        dict(id="S4", name="Teen numbers: 1 ten and some ones", steps=["Groups of tens and ones", "Break apart into tens and ones"],
             ccss="K.NBT.A.1", type="fill two blanks", exam=["K NBT Q1"], anchor=True),
        dict(id="S5", name="Teen numbers: 10 + ones (ten frames)", steps=["Break apart into tens and ones"], ccss="K.NBT.A.1",
             type="fill blank", exam=["K NBT Q2", "K NBT Q3"]),
        dict(id="S6", name="1 more; count on from a number", steps=["The number line to 50", "1 more, 1 less"], ccss="K.CC.A.2",
             type="fill blank"),
    ],
    not_tested=[("1 more and 1 less (1 less)", "not in K CCSS"),
                ("tens and ones for 20-50", "1.NBT.B.2 (Grade 1)"), ("Estimate on a number line to 50", "no K standard")],
)

U["pre"] = [
    I("K.CC.2:S2", "ready", "How many stars?", svg=stars_set(15, per_row=5), work=frame(B(15)), ccss="K.CC.B.5", type="write numeral",
      wrong=[("14 or 16", "missed or counted a star twice")]),
    I("K.CC.2:S3", "ready", "Write the missing number.", work=big("16, ", B(17), ", 18"), ccss="K.CC.A.2", type="fill blank",
      wrong=[("71", "reversed the digits")]),
    I("S1", "new", "Write the missing numbers.", work=big("26, 27, ", B(28), ", ", B(29)), wrong=[("82, 92", "reversed digits")]),
    I("S5", "new", "Fill in.", svg=ten_frames(1, 8), work=frame("10 + 8 = ", B(18)), wide=True, wrong=[("8", "counted only the second frame")]),
    I("S4", "new", "How many tens? How many ones?", svg=b10(0, 1, 5, s=16),
      work=frame(B(1), " ten ", B(5), " ones"), wide=True, wrong=[("10 ten 5 ones", "counted the cubes in the rod")]),
    I("S6", "new", "Fill in.", work=frame("1 more than 32 is ", B(33), "."), wrong=[("31", "found 1 less")]),
    I("S3", "new", "How many?", svg=counters(14), work=frame(B(14)), wrong=[("13 or 15", "lost track while counting")]),
]

U["post"] = [
    I("S1", "new", "Write the missing numbers.", work=big("38, 39, ", B(40), ", ", B(41)), stars=2,
      wrong=[("310, 311", "does not know what comes after 39")]),
    I("S2", "new", "Count in tens.", work=big("20, 30, ", B(40), ", ", B(50))),
    I("S3", "new", "How many?", svg=stars_set(19, per_row=5), work=frame(B(19)), stars=2),
    I("S4", "new", "How many tens? How many ones?", svg=b10(0, 1, 7, s=16), work=frame(B(1), " ten ", B(7), " ones"), wide=True),
    I("S6", "new", "Fill in.", work=frame("1 more than 49 is ", B(50), "."), stars=2, wrong=[("410", "wrote 4 and 10")]),
    I("S5", "new", "Fill in.", svg=ten_frames(1, 6), work=frame("10 + 6 = ", B(16)), wide=True),
    I("S5", "exam", "Write the missing number.", work=frame("10 + ", B(1), " = 11"), exam="K NBT Q2",
      wrong=[("11", "copied the total")]),
    I("S5", "exam", "Look at the ten frames. Fill in.", svg=ten_frames(1, 2), work=frame("10 + ", B(2), " = ", B(12)), wide=True,
      exam="K NBT Q3", wrong=[("2", "wrote only the ones as the total")]),
]

U["diag"] = [
    I("S1", "new", "Write the missing number.", work=big("43, 44, ", B(45)), form="C"),
    I("S2", "new", "Count in tens.", work=big("10, 20, 30, ", B(40)), form="C"),
    I("S4", "new", "How many tens? How many ones?", svg=b10(0, 1, 4, s=16), work=frame(B(1), " ten ", B(4), " ones"), wide=True, form="C"),
]
