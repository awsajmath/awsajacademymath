"""G2.NBT.1 Place Value (+ G2.NBT.90 tested with it): unit test bank. Pilot items reused (tests/defs/G2_NBT_1.py)."""
from tests.items import Q, B, BS, frame, big, b10, numbers_row

UNIT = "G2.NBT.1"

BANK = {
    "Represent numbers to 100": [
        Q("2.NBT.A.1", "What number is shown?", svg=b10(0, 6, 3, s=10), work=frame(B(63)), wrong=[("36", "read the ones first")]),
    ],
    "Break apart numbers to 100": [
        Q("2.NBT.A.3", "Fill in.", work=frame("85 = ", B(80), " + ", B(5)), wrong=[("8 + 5", "wrote the digits, not their values")]),
    ],
    "Hundreds": [
        Q("2.NBT.A.1", "How many hundreds?", svg=b10(6, 0, 0, s=8), work=frame(B(6), " hundreds"),
          wrong=[("600", "wrote the value, not how many hundreds"), ("60", "counted the flats as tens")]),
    ],
    "Represent numbers to 1,000": [
        Q("2.NBT.A.1", "What number is shown?", svg=b10(3, 4, 6, s=8), work=frame(B(346)),
          wrong=[("643", "read the ones first"), ("13", "counted the blocks, not their value")]),
    ],
    "Break apart numbers to 1,000": [
        Q("2.NBT.A.3", "Break apart 361.", work=frame("361 = ", B(300), " + ", B(60), " + ", B(1)),
          wrong=[("3 + 6 + 1", "wrote the digits, not their values")]),
    ],
    "Break apart numbers to 1,000 in different ways": [
        Q("2.NBT.A.3", "Fill in.", work=frame("452 = 400 + ", B(40), " + 12"), wrong=[("50", "used 400 + 50 + 2")]),
    ],
    "Read and write numbers to 1,000 in words, numerals and expanded form": [
        Q("2.NBT.A.3", "Write the number.", work=frame("five hundred forty = ", B(540)),
          wrong=[("50,040 or 5,040", "wrote 500 and 40 side by side")]),
    ],
    "Hundreds, tens and ones": [
        Q("2.NBT.A.1", "Write the number.", work=frame("4 hundreds, 2 tens, 9 ones = ", B(429)),
          wrong=[("4,029 or 40,209", "wrote the values side by side"), ("924", "wrote the ones first")]),
    ],
    "Find 1, 10 or 100 more or less": [
        Q("2.NBT.B.8", "Fill in.", work=frame("10 more than 296 is ", B(306), "."),
          wrong=[("396", "added 100"), ("2,106 or 2,916", "wrote 10 beside the number")]),
    ],
    "Compare numbers to 1,000": [
        Q("2.NBT.A.4", "Write &lt;, &gt; or =.", work=big("472 ", BS("&gt;"), " 427"), wrong=[("&lt;", "compared the ones (2 < 7) first")]),
    ],
    "Order numbers to 1,000": [
        Q("2.NBT.A.4", "Write in order. Start with the smallest.", svg=numbers_row([518, 581, 158]),
          work=big(B(158), ", ", B(518), ", ", B(581)), wrong=[("518, 581, 158", "looked at the tens or ones first")]),
    ],
    "Count in 50s": [
        Q("2.NBT.A.2", "Count in 50s.", work=big("150, 200, ", B(250), ", ", B(300)), wrong=[("210, 220", "counted in 10s")]),
    ],
}
