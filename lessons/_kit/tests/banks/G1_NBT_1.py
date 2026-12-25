"""G1.NBT.1 Place Value (+ G1.NBT.2 tested with it): unit test bank. Pilot items reused (tests/defs/G1_NBT_1.py)."""
from tests.items import Q, B, BS, ch, frame, big, b10, cubes_rows, nline, pvchart, labeled, numbers_row

UNIT = "G1.NBT.1"

BANK = {
    "Numbers to 20": [
        Q("1.NBT.B.2", "How many tens? How many ones?", svg=b10(0, 1, 6, s=14), work=frame(B(1), " ten ", B(6), " ones"), wide=True,
          wrong=[("16 ones", "did not see the rod as a ten")]),
    ],
    "Count objects to 100 by making 10s": [
        Q("1.NBT.A.1", "Count the cubes. How many?", svg=cubes_rows(47), work=frame(B(47)), wide=True,
          wrong=[("74", "wrote the ones first")]),
    ],
    "Recognize tens and ones": [
        Q("1.NBT.B.2", "How many tens? How many ones?", svg=b10(0, 3, 5, s=12), work=frame(B(3), " tens ", B(5), " ones"), wide=True,
          wrong=[("5 tens 3 ones", "swapped tens and ones")]),
    ],
    "Use a place value chart": [
        Q("1.NBT.B.2", "What number is shown?", svg=pvchart("72", ["T", "O"], cw=90), work=frame(B(72)), wrong=[("27", "read the ones first")]),
    ],
    "Break apart numbers to 100": [
        Q("1.NBT.B.2", "Fill in.", work=frame("64 = ", B(60), " + ", B(4)), wrong=[("6 + 4", "wrote the digit, not the value of the tens")]),
    ],
    "Write numbers to 100 in words": [
        Q("1.NBT.A.1", "Write the number.", work=frame("eighty-three = ", B(83)), wrong=[("803", "wrote 80 and 3 side by side")]),
    ],
    "Break apart numbers to 100 in different ways": [
        Q("1.NBT.B.2", "Fill in.", work=frame("73 = 60 + ", B(13)), wrong=[("3", "used 70 + 3, not 60")]),
    ],
    "Write numbers to 100 in expanded form": [
        Q("1.NBT.B.2", "Fill in.", work=frame("91 = ", B(90), " + ", B(1)), wrong=[("9 + 1", "wrote the digits, not their values")]),
    ],
    "10s on the number line to 100": [
        Q("1.NBT.A.1", "What number is the arrow on?", svg=nline(0, 100, 10, labels=[0, 50, 100], arrow=70, fs=22),
          work=frame(B(70)), wide=True, wrong=[("7", "counted the jumps, not the tens")]),
    ],
    "10s and 1s on the number line to 100": [
        Q("1.NBT.A.1", "What number is the arrow on?", svg=nline(30, 40, 1, labels=[30, 40], arrow=37, fs=24), work=frame(B(37)), wide=True,
          wrong=[("7", "counted the jumps from 30")]),
    ],
    "Estimate numbers on a number line": [
        Q("1.NBT.A.1", "Circle the number at the arrow.", svg=nline(0, 100, 100, labels=[0, 100], arrow=48, fs=24),
          work=ch("18", "48", "88", right=1), wide=True, wrong=[("88", "did not use halfway (50)")]),
    ],
    "Compare objects": [
        Q("1.NBT.B.3", "Write &lt;, &gt; or =.", svg=labeled(("A", b10(0, 2, 8, s=13)), ("B", b10(0, 3, 1, s=13)), gap=90),
          work=big("A ", BS("&lt;"), " B"), wide=True, wrong=[("&gt;", "counted more pieces in A")]),
    ],
    "Compare numbers": [
        Q("1.NBT.B.3", "Write &lt;, &gt; or =.", work=big("39 ", BS("&lt;"), " 93"), wrong=[("&gt;", "compared the ones first")]),
    ],
    "Order objects and numbers": [
        Q("1.NBT.B.3", "Write in order. Start with the smallest.", svg=numbers_row([45, 54, 41]),
          work=big(B(41), ", ", B(45), ", ", B(54)), wrong=[("45, 41, 54", "looked at the ones only")]),
    ],
    "Count in 2s, 5s and 10s": [
        Q("1.NBT.A.1", "Count in 5s.", work=big("15, 20, ", B(25), ", ", B(30)), wrong=[("21, 22", "counted in 1s")]),
    ],
    "Count in 3s": [
        Q("1.NBT.A.1", "Count in 3s.", work=big("12, 15, ", B(18), ", ", B(21)), wrong=[("16, 17", "counted in 1s")]),
    ],
    "Count on to 120": [
        Q("1.NBT.A.1", "Write the next 3 numbers.", work=big("106, 107, ", B(108), ", ", B(109), ", ", B(110)),
          wrong=[("1,008", "wrote 100 and 8 side by side")]),
    ],
}
