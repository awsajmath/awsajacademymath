"""K.NBT.1 Place Value within 50: unit test bank (one entry per lesson the calendar teaches; tests/tracks.py picks the
lessons each track taught). Items reuse the pilot (tests/defs/K_NBT_1.py) where it had one; new numbers otherwise."""
from tests.items import Q, B, ch, frame, big, b10, ten_frames, counters, nline

UNIT = "K.NBT.1"
NL = lambda lo, hi, step, a: nline(lo, hi, step, labels=[lo, hi], arrow=a, fs=28)

BANK = {
    "1 more and 1 less": [
        Q("K.CC.B.4", "Fill in.", svg=counters(16), work=frame("1 more than 16 is ", B(17), "."), wide=True,
          wrong=[("15", "found 1 less")]),
        Q("K.CC.B.4", "Fill in.", svg=counters(13), work=frame("1 more than 13 is ", B(14), "."), wide=True, wrong=[("12", "found 1 less")]),
    ],
    "Count from 20 to 50": [
        Q("K.CC.A.1", "Write the missing numbers.", work=big("26, 27, ", B(28), ", ", B(29)), wrong=[("82, 92", "reversed digits")]),
        Q("K.CC.A.1", "Write the missing numbers.", work=big("37, 38, ", B(39), ", ", B(40)), wrong=[("310", "wrote 3 and 10")]),
    ],
    "20, 30, 40 and 50": [
        Q("K.CC.A.1", "Count in tens.", work=big("20, 30, ", B(40), ", ", B(50)), wrong=[("31, 32", "counted in ones")]),
        Q("K.CC.A.1", "Count in tens.", work=big("10, 20, ", B(30), ", ", B(40)), wrong=[("21, 22", "counted in ones")]),
    ],
    "The number line to 50": [
        Q("K.CC.A.2", "What number is the arrow on?", svg=NL(40, 50, 1, 43), work=frame(B(43)), wide=True,
          wrong=[("3", "counted the jumps from 40")]),
        Q("K.CC.A.2", "What number is the arrow on?", svg=NL(30, 40, 1, 36), work=frame(B(36)), wide=True, wrong=[("6", "counted the jumps from 30")]),
    ],
    "Estimate on a number line to 50": [
        Q("K.CC.A.2", "Circle the number at the arrow.", svg=NL(20, 30, 10, 29), work=ch("21", "29", right=1), wide=True,
          wrong=[("21", "did not look at which end the arrow is near")]),
        Q("K.CC.A.2", "Circle the number at the arrow.", svg=NL(40, 50, 10, 42), work=ch("42", "48", right=0), wide=True, wrong=[("48", "did not look at which end the arrow is near")]),
    ],
    "1 more, 1 less": [
        Q("K.CC.B.4", "Fill in.", work=frame("1 more than 32 is ", B(33), "."), wrong=[("31", "found 1 less")]),
        Q("K.CC.B.4", "Fill in.", work=frame("1 more than 45 is ", B(46), "."), wrong=[("44", "found 1 less")]),
    ],
    "Count by making groups of tens": [
        Q("K.NBT.A.1", "Circle 10. How many in all?", svg=counters(14), work=frame(B(14)), wide=True,
          wrong=[("13 or 15", "lost track while counting")]),
        Q("K.NBT.A.1", "Circle 10. How many in all?", svg=counters(17), work=frame(B(17)), wide=True, wrong=[("16 or 18", "lost track while counting")]),
    ],
    "Groups of tens and ones": [
        Q("K.NBT.A.1", "How many tens? How many ones?", svg=b10(0, 1, 7, s=16), work=frame(B(1), " ten ", B(7), " ones"), wide=True,
          wrong=[("10 ten 7 ones", "counted the cubes in the rod")]),
        Q("K.NBT.A.1", "How many tens? How many ones?", svg=b10(0, 1, 5, s=16), work=frame(B(1), " ten ", B(5), " ones"), wide=True, wrong=[("10 ten 5 ones", "counted the cubes in the rod")]),
    ],
    "Partition into tens and ones": [
        Q("K.NBT.A.1", "Fill in.", svg=ten_frames(1, 8), work=frame("10 + 8 = ", B(18)), wide=True,
          wrong=[("8", "counted only the second frame")]),
        Q("K.NBT.A.1", "Fill in.", svg=ten_frames(1, 3), work=frame("10 + 3 = ", B(13)), wide=True, wrong=[("3", "counted only the second frame")]),
    ],
}
