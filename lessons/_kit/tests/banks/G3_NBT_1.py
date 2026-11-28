"""G3.NBT.1 Place Value: lesson test bank. Per lesson [pre, post, pre, post]: each pair the same skill, new numbers.
The first three lessons are Grade 2 review (their own codes, 2.NBT / 2.MD); rounding reuses the pilot (tests/defs)."""
from tests.items import Q, B, frame, b10, nline, round_line

UNIT = "G3.NBT.1"
RL = lambda lo, hi, v: round_line(lo, hi, v, fs=26)
NL = lambda lo, hi, step, a: nline(lo, hi, step, labels=[lo, hi], arrow=a, fs=24)

BANK = {
    "Represent numbers to 1,000": [
        Q("2.NBT.A.1", "What number is shown?", svg=b10(3, 2, 8, s=8), work=frame(B(328)), wrong=[("823", "read the ones first")]),
        Q("2.NBT.A.1", "What number is shown?", svg=b10(4, 1, 6, s=8), work=frame(B(416)), wrong=[("614", "read the ones first")]),
        Q("2.NBT.A.1", "Write the number.", work=frame("5 hundreds, 0 tens, 9 ones = ", B(509)), wrong=[("59", "left out the zero tens")]),
        Q("2.NBT.A.1", "Write the number.", work=frame("6 hundreds, 3 tens, 0 ones = ", B(630)), wrong=[("63", "left out the zero ones")]),
    ],
    "Partition numbers to 1,000": [
        Q("2.NBT.A.3", "Partition 746.", work=frame("746 = ", B(700), " + ", B(40), " + ", B(6)), wrong=[("7 + 4 + 6", "wrote the digits, not their values")]),
        Q("2.NBT.A.3", "Partition 285.", work=frame("285 = ", B(200), " + ", B(80), " + ", B(5)), wrong=[("2 + 8 + 5", "wrote the digits, not their values")]),
        Q("2.NBT.A.3", "Fill in.", work=frame("538 = 500 + ", B(30), " + 8"), wrong=[("3", "wrote the digit, not its value")]),
        Q("2.NBT.A.3", "Fill in.", work=frame("917 = 900 + ", B(10), " + 7"), wrong=[("1", "wrote the digit, not its value")]),
    ],
    "Number line to 1,000": [
        Q("2.MD.B.6", "Write the number at the arrow.", svg=NL(0, 1000, 100, 600), work=frame(B(600)), wide=True, wrong=[("6", "counted the jumps, not their value")]),
        Q("2.MD.B.6", "Write the number at the arrow.", svg=NL(0, 1000, 100, 800), work=frame(B(800)), wide=True, wrong=[("8", "counted the jumps, not their value")]),
        Q("2.MD.B.6", "Write the number at the arrow.", svg=NL(300, 400, 10, 370), work=frame(B(370)), wide=True, wrong=[("307", "counted 7 ones, not 7 tens")]),
        Q("2.MD.B.6", "Write the number at the arrow.", svg=NL(500, 600, 10, 530), work=frame(B(530)), wide=True, wrong=[("503", "counted 3 ones, not 3 tens")]),
    ],
    "Round to the nearest 10": [
        Q("3.NBT.A.1", "Round 34 to the nearest 10.", svg=RL(30, 40, 34), work=frame(B(30)), wide=True, wrong=[("40", "rounded up every time")]),
        Q("3.NBT.A.1", "Round 67 to the nearest 10.", svg=RL(60, 70, 67), work=frame(B(70)), wide=True, wrong=[("60", "rounded down every time")]),
        Q("3.NBT.A.1", "Round 745 to the nearest 10.", work=frame(B(750)), wrong=[("740", "rounded the halfway number down")]),
        Q("3.NBT.A.1", "Round 285 to the nearest 10.", work=frame(B(290)), wrong=[("280", "rounded the halfway number down")]),
    ],
    "Round to the nearest 100": [
        Q("3.NBT.A.1", "Round 640 to the nearest 100.", svg=RL(600, 700, 640), work=frame(B(600)), wide=True, wrong=[("700", "rounded up every time")]),
        Q("3.NBT.A.1", "Round 360 to the nearest 100.", svg=RL(300, 400, 360), work=frame(B(400)), wide=True, wrong=[("300", "rounded down every time")]),
        Q("3.NBT.A.1", "Round 819 to the nearest 100.", work=frame(B(800)), wrong=[("820", "rounded to the nearest 10")]),
        Q("3.NBT.A.1", "Round 152 to the nearest 100.", work=frame(B(200)), wrong=[("150", "rounded to the nearest 10")]),
    ],
    "Round to the nearest 10, 100 or 1,000": [
        Q("3.NBT.A.1", "Round 4,237 to the nearest 10.", work=frame(B("4,240")), wrong=[("4,200", "rounded to the nearest 100")]),
        Q("3.NBT.A.1", "Round 6,583 to the nearest 10.", work=frame(B("6,580")), wrong=[("6,600", "rounded to the nearest 100")]),
        Q("3.NBT.A.1", "Round 5,182 to the nearest 100.", work=frame(B("5,200")), wrong=[("5,100", "rounded down"), ("5,180", "rounded to 10")]),
        Q("3.NBT.A.1", "Round 2,749 to the nearest 100.", work=frame(B("2,700")), wrong=[("2,800", "rounded up"), ("2,750", "rounded to 10")]),
    ],
}
