"""G5.NBT.1 Place Value: unit test bank. Pilot items reused (tests/defs/G5_NBT_1.py); whole numbers only (decimal
place value is taught later, W06-W07)."""
from tests.items import Q, B, BS, frame, big, pvchart, nline, numbers_row

UNIT = "G5.NBT.1"
NL = lambda lo, hi, step, a, minor=None: nline(lo, hi, step, labels=[lo, hi], arrow=a, minor=minor, fs=24, W=640)

BANK = {
    "Numbers to 1,000,000": [
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("905162", cw=78), work=frame(B("905,162")), wide=True,
          wrong=[("95,162", "left out the zero")]),
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("640073", cw=78), work=frame(B("640,073")), wide=True, wrong=[("64,073", "left out the zero")]),
        Q("4.NBT.A.2", "Write the value of the 8 in 482,315.", work=frame(B("80,000")), wrong=[("8,000", "one place off")]),
        Q("4.NBT.A.2", "Write the value of the 3 in 735,104.", work=frame(B("30,000")), wrong=[("3,000", "one place off")]),
    ],
    "Numbers to 10,000,000": [
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("4206318", cw=72), work=frame(B("4,206,318")), wide=True,
          wrong=[("426,318", "left out the zero")]),
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("7051432", cw=72), work=frame(B("7,051,432")), wide=True, wrong=[("751,432", "left out the zero")]),
        Q("5.NBT.A.1", "Write the value of the 6 in 3,650,000.", work=frame(B("600,000")), wrong=[("60,000", "one place off")]),
        Q("5.NBT.A.1", "Write the value of the 4 in 8,247,000.", work=frame(B("40,000")), wrong=[("4,000", "one place off")]),
    ],
    "Read and write numbers to 10,000,000": [
        Q("4.NBT.A.2", "Write the number: two million, forty thousand, nine.", work=frame(B("2,040,009")),
          wrong=[("2,409", "left out the zeros")]),
        Q("4.NBT.A.2", "Write the number: five million, sixty thousand, three.", work=frame(B("5,060,003")), wrong=[("5,603", "left out the zeros")]),
        Q("4.NBT.A.2", "Fill in.", work=frame("6,300,000 = 6,000,000 + ", B("300,000")), wrong=[("3", "wrote the digit")]),
        Q("4.NBT.A.2", "Fill in.", work=frame("9,050,000 = 9,000,000 + ", B("50,000")), wrong=[("5", "wrote the digit")]),
    ],
    "Powers of 10": [
        Q("5.NBT.A.2", "Fill in.", work=frame("36 × 100 = ", B("3,600")), wrong=[("360", "multiplied by 10 only"), ("36,100", "wrote 100 at the end")]),
        Q("5.NBT.A.2", "Fill in.", work=frame("54 × 100 = ", B("5,400")), wrong=[("540", "multiplied by 10 only"), ("54,100", "wrote 100 at the end")]),
        Q("5.NBT.A.2", "Fill in.", work=frame("4,800 ÷ 10 = ", B(480)), wrong=[("48", "divided by 100")]),
        Q("5.NBT.A.2", "Fill in.", work=frame("7,200 ÷ 10 = ", B(720)), wrong=[("72", "divided by 100")]),
    ],
    "Number line to 10,000,000": [
        Q("5.NBT.A.1", "Write the number at the arrow.", svg=NL(0, 10000000, 1000000, 6000000), work=frame(B("6,000,000")), wide=True,
          wrong=[("6", "counted the jumps, not their value")]),
        Q("5.NBT.A.1", "Write the number at the arrow.", svg=NL(0, 10000000, 1000000, 3000000), work=frame(B("3,000,000")), wide=True, wrong=[("3", "counted the jumps, not their value")]),
        Q("5.NBT.A.1", "Write the number at the arrow.", svg=NL(2000000, 3000000, 100000, 2700000), work=frame(B("2,700,000")), wide=True,
          wrong=[("2,000,007", "counted the jumps as ones")]),
        Q("5.NBT.A.1", "Write the number at the arrow.", svg=NL(5000000, 6000000, 100000, 5400000), work=frame(B("5,400,000")), wide=True, wrong=[("5,000,004", "counted the jumps as ones")]),
    ],
    "Compare and order any integers": [
        Q("4.NBT.A.2", "Write &lt;, &gt; or =.", work=big("4,605,210 ", BS("&lt;"), " 4,650,210"), wrong=[("&gt;", "compared the ones first")]),
        Q("4.NBT.A.2", "Write &lt;, &gt; or =.", work=big("7,380,145 ", BS("&gt;"), " 7,308,145"), wrong=[("&lt;", "compared the ones first")]),
        Q("4.NBT.A.2", "Write in order. Start with the smallest.", svg=numbers_row(["3,021,450", "3,201,450", "3,012,450"], fs=32),
          work=frame(B("3,012,450")) + frame(B("3,021,450")) + frame(B("3,201,450")), wide=True,
          wrong=[("3,021,450 first", "compared the wrong place")]),
        Q("4.NBT.A.2", "Write in order. Start with the smallest.", svg=numbers_row(["5,143,020", "5,134,020", "5,413,020"], fs=32), work=frame(B("5,134,020")) + frame(B("5,143,020")) + frame(B("5,413,020")), wide=True, wrong=[("5,143,020 first", "compared the wrong place")]),
    ],
    "Round any integer": [
        Q("4.NBT.A.3", "Round 3,428,614 to the nearest 100,000.", work=frame(B("3,400,000")), wrong=[("3,500,000", "rounded up")]),
        Q("4.NBT.A.3", "Round 6,271,940 to the nearest 100,000.", work=frame(B("6,300,000")), wrong=[("6,200,000", "rounded down")]),
        Q("4.NBT.A.3", "Round 7,961,305 to the nearest 1,000,000.", work=frame(B("8,000,000")), wrong=[("7,000,000", "rounded down")]),
        Q("4.NBT.A.3", "Round 4,382,116 to the nearest 1,000,000.", work=frame(B("4,000,000")), wrong=[("5,000,000", "rounded up")]),
    ],
}
