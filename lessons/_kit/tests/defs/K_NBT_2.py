"""K.NBT.2 Place Value within 100 (Kindergarten, W20). Read aloud. No exam items are matched to this unit, but it sits
under the same domain exam (W21), so the Exam style part mirrors the K NBT Q1 and Q3 formats with new numbers.
On-grade CCSS only: comparing 2-digit numbers (1.NBT.B.3) and tens and ones above 20 (1.NBT.B.2) are not tested."""
from tests.items import I, B, frame, big, b10, ten_frames, counters, stars_set, nline

U = dict(
    unit="K.NBT.2", name="Place Value within 100",
    skills=[
        dict(id="S1", name="Count from 50 to 100", steps=["Count from 50 to 100"], ccss="K.CC.A.1", type="fill blanks", anchor=True),
        dict(id="S2", name="Count in tens to 100", steps=["Tens to 100"], ccss="K.CC.A.1", type="fill blanks", anchor=True),
        dict(id="S3", name="Number line to 100", steps=["The number line to 100"], ccss="K.CC.A.2", type="write numeral"),
        dict(id="S4", name="1 more", steps=["1 more, 1 less"], ccss="K.CC.A.2", type="fill blank", anchor=True),
        dict(id="S5", name="Teen numbers: 10 and some ones", steps=["Break apart into tens and ones"], ccss="K.NBT.A.1",
             type="fill blank", exam=["K NBT Q1", "K NBT Q3"]),
        dict(id="S6", name="Count a group (how many?)", steps=["Count from 50 to 100"], ccss="K.CC.B.4", type="write numeral"),
    ],
    not_tested=[("Compare numbers with the same number of tens; compare any two numbers", "1.NBT.B.3 (Grade 1)"),
                ("Break apart 2-digit numbers above 20 into tens and ones", "1.NBT.B.2 (Grade 1)")],
)

NL = lambda lo, hi, a: nline(lo, hi, 1, labels=[lo, hi], arrow=a, fs=28)

U["pre"] = [
    I("K.NBT.1:S1", "ready", "Write the missing number.", work=big("34, 35, ", B(36)), ccss="K.CC.A.1", type="fill blank"),
    I("K.NBT.1:S5", "ready", "Fill in.", svg=ten_frames(1, 3), work=frame("10 + 3 = ", B(13)), wide=True, ccss="K.NBT.A.1", type="fill blank"),
    I("S1", "new", "Write the missing numbers.", work=big("57, 58, ", B(59), ", ", B(60))),
    I("S2", "new", "Count in tens.", work=big("50, 60, ", B(70), ", ", B(80))),
    I("S3", "new", "What number is the arrow on?", svg=NL(70, 80, 74), work=frame(B(74)), wide=True,
      wrong=[("75 or 73", "counted the tick marks from the wrong end")]),
    I("S5", "new", "Fill in.", svg=ten_frames(1, 8), work=frame("18 = 10 + ", B(8)), wide=True, wrong=[("18", "copied the total")]),
    I("S6", "new", "How many?", svg=counters(13), work=frame(B(13))),
]

U["post"] = [
    I("S1", "new", "Write the missing numbers.", work=big("86, 87, ", B(88), ", ", B(89))),
    I("S2", "new", "Count in tens.", work=big("70, 80, ", B(90), ", ", B(100)), stars=2, wrong=[("90, 110", "does not know 100")]),
    I("S3", "new", "What number is the arrow on?", svg=NL(90, 100, 96), work=frame(B(96)), wide=True),
    I("S4", "new", "Fill in.", work=frame("1 more than 79 is ", B(80), "."), stars=2, wrong=[("710", "wrote 7 and 10")]),
    I("S5", "new", "Fill in.", svg=ten_frames(1, 1), work=frame("11 = 10 + ", B(1)), wide=True),
    I("S6", "new", "How many?", svg=stars_set(20, per_row=5), work=frame(B(20)), stars=2),
    I("S5", "exam", "How many tens? How many ones?", svg=b10(0, 1, 9, s=16), work=frame(B(1), " ten ", B(9), " ones"), wide=True,
      exam="K NBT Q1", type="fill two blanks"),
    I("S5", "exam", "Look at the ten frames. Fill in.", svg=ten_frames(1, 2), work=frame("10 + ", B(2), " = ", B(12)), wide=True,
      exam="K NBT Q3"),
]

U["diag"] = [
    I("S1", "new", "Write the missing number.", work=big("67, 68, ", B(69)), form="C"),
    I("S2", "new", "Count in tens.", work=big("40, 50, ", B(60)), form="C"),
    I("S4", "new", "Fill in.", work=frame("1 more than 89 is ", B(90), "."), form="C"),
]
