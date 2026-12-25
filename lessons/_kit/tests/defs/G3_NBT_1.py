"""G3.NBT.1 Place Value (Grade 3, W11-W14). Exam mirrored: G3 NBT Q1-Q4 (rounding), new numbers only.
Grade 3 CCSS for this unit is 3.NBT.A.1 only (round to the nearest 10 or 100), so the New part is rounding with
3- and 4-digit numbers (3.NBT.A.1 says "whole numbers"). The unit's other steps are not on the Grade 3 CCSS and are
not tested here (Tim's requirement 2): see not_tested."""
from tests.items import I, B, BS, BW, ch, frame, big, b10, round_line

U = dict(
    unit="G3.NBT.1", name="Place Value",
    skills=[
        dict(id="S1", name="Round to the nearest 10 on a number line", steps=["Round to the nearest 10"], ccss="3.NBT.A.1",
             type="write rounded number"),
        dict(id="S2", name="Round a 3-digit number to the nearest 10", steps=["Round to the nearest 10"], ccss="3.NBT.A.1",
             type="write rounded number", exam=["G3 NBT Q1"], anchor=True),
        dict(id="S3", name="Round to the nearest 100 on a number line", steps=["Round to the nearest 100"], ccss="3.NBT.A.1",
             type="write rounded number"),
        dict(id="S4", name="Round a 3-digit number to the nearest 100", steps=["Round to the nearest 100"], ccss="3.NBT.A.1",
             type="write rounded number", exam=["G3 NBT Q2"], anchor=True),
        dict(id="S5", name="Round a 4-digit number to the nearest 10", steps=["Round to the nearest 10, 100 or 1,000"], ccss="3.NBT.A.1",
             type="write rounded number", exam=["G3 NBT Q3"]),
        dict(id="S6", name="Round a 4-digit number to the nearest 100", steps=["Round to the nearest 10, 100 or 1,000"], ccss="3.NBT.A.1",
             type="write rounded number", exam=["G3 NBT Q4"], anchor=True),
        dict(id="S7", name="Which numbers round to ...? (circle all)", steps=["Round to the nearest 10", "Round to the nearest 100"],
             ccss="3.NBT.A.1", type="circle all"),
        dict(id="S8", name="Halfway rounds up (the 5 rule)", steps=["Round to the nearest 10"], ccss="3.NBT.A.1", type="write rounded number"),
        dict(id="S9", name="Explain rounding", steps=["Round to the nearest 100"], ccss="3.NBT.A.1", type="written explanation"),
    ],
    not_tested=[("Thousands; represent, break apart, compare and order numbers to 10,000; 1,000 more or less", "4.NBT.A.2 (Grade 4)"),
                ("Round to the nearest 1,000", "4.NBT.A.3 (Grade 4)"), ("Roman numerals", "not in CCSS"),
                ("Negative numbers", "6.NS.C.5-7 (Grade 6)"),
                ("Represent, break apart and number line to 1,000", "2.NBT (Grade 2): in the Ready part")],
)

RL = lambda lo, hi, v: round_line(lo, hi, v, fs=26)

U["pre"] = [
    I("G2.NBT.1:S2", "ready", "What number is shown?", svg=b10(2, 6, 3, s=8), work=frame(B(263)), ccss="2.NBT.A.1", type="write numeral"),
    I("G2.NBT.1:S6", "ready", "Fill in.", work=frame("10 more than 395 is ", B(405), "."), ccss="2.NBT.B.8", type="fill blank",
      wrong=[("495", "added 100"), ("3,105", "wrote 10 beside the number")]),
    I("G2.NBT.1:S8", "ready", "Write &lt;, &gt; or =.", work=big("618 ", '<span class="box"></span>⟦k:&lt;⟧', " 681"),
      ccss="2.NBT.A.4", type="symbol in circle"),
    I("S1", "new", "Round 34 to the nearest 10.", svg=RL(30, 40, 34), work=frame(B(30)), wide=True, wrong=[("40", "rounded up every time")]),
    I("S2", "new", "Round 72 to the nearest 10.", work=frame(B(70))),
    I("S8", "new", "Round 65 to the nearest 10.", work=frame(B(70)), wrong=[("60", "rounded the halfway number down")]),
    I("S3", "new", "Round 640 to the nearest 100.", svg=RL(600, 700, 640), work=frame(B(600)), wide=True),
    I("S4", "new", "Round 819 to the nearest 100.", work=frame(B(800)), wrong=[("820", "rounded to the nearest 10")]),
    I("S5", "new", "Round 4,237 to the nearest 10.", work=frame(B("4,240")), wrong=[("4,200", "rounded to the nearest 100")]),
    I("S6", "new", "Round 5,182 to the nearest 100.", work=frame(B("5,200")), wrong=[("5,100", "rounded down"), ("5,180", "rounded to 10")]),
    I("S7", "new", "Circle the numbers that round to 50 (nearest 10).", work=ch("46", "54", "57", "44", right=[0, 1]),
      wrong=[("57 circled", "57 is nearer 60"), ("44 circled", "44 is nearer 40")]),
]

U["post"] = [
    I("S1", "new", "Round 257 to the nearest 10.", svg=RL(250, 260, 257), work=frame(B(260)), wide=True),
    I("S2", "new", "Round 96 to the nearest 10.", work=frame(B(100)), stars=2, wrong=[("90", "rounded down"), ("910", "wrote 9 tens + 10")]),
    I("S8", "new", "Round 745 to the nearest 10.", work=frame(B(750)), wrong=[("740", "rounded the halfway number down")]),
    I("S3", "new", "Round 350 to the nearest 100.", svg=RL(300, 400, 350), work=frame(B(400)), wide=True, stars=2,
      wrong=[("300", "rounded the halfway number down")]),
    I("S4", "new", "Round 962 to the nearest 100.", work=frame(B("1,000")), stars=2, wrong=[("900", "rounded down"), ("960", "rounded to 10")]),
    I("S5", "new", "Round 7,995 to the nearest 10.", work=frame(B("8,000")), stars=2, wrong=[("7,990", "rounded the 5 down"), ("7,1000", "did not regroup")]),
    I("S6", "new", "Round 2,961 to the nearest 100.", work=frame(B("3,000")), stars=2, wrong=[("2,900", "rounded down")]),
    I("S7", "new", "Circle the numbers that round to 300 (nearest 100).", work=ch("251", "349", "352", "296", right=[0, 1, 3]), stars=2,
      wrong=[("352 circled", "352 is nearer 400")]),
    I("S2", "exam", "Round to the nearest 10.", work=frame("286 → ", B(290)) + frame("607 → ", B(610)), exam="G3 NBT Q1",
      wrong=[("600", "rounded 607 to the nearest 100")]),
    I("S4", "exam", "Round to the nearest 100.", work=frame("470 → ", B(500)) + frame("138 → ", B(100)), exam="G3 NBT Q2"),
    I("S5", "exam", "Round 6,358.", work=frame("nearest 10: ", B("6,360")) + frame("nearest 100: ", B("6,400")), exam="G3 NBT Q3",
      wide=True, ccss="3.NBT.A.1", wrong=[("6,300", "rounded down to the nearest 100")]),
    I("S9", "explain", "Sara says 450 rounds to 400. Circle. Then fill in.",
      work=ch("True", "False", right=1) + frame("Halfway rounds ", BW("up"), ". 450 rounds to ", B(500), "."),
      rubric="2 = False and both boxes right; 1 = False or the boxes right; 0 = neither."),
]

U["diag"] = [
    I("S2", "new", "Round 438 to the nearest 10.", work=frame(B(440)), form="C"),
    I("S6", "new", "Round 3,482 to the nearest 100.", work=frame(B("3,500")), form="C"),
    I("S4", "new", "Round 162 to the nearest 100.", work=frame(B(200)), form="C"),
]
