"""K.NBT.2 Place Value within 100: unit test bank (see tests/banks/K_NBT_1.py). Pilot items reused (tests/defs/K_NBT_2.py)."""
from tests.items import Q, B, frame, big, ten_frames, counters, nline

UNIT = "K.NBT.2"
NL = lambda lo, hi, a: nline(lo, hi, 1, labels=[lo, hi], arrow=a, fs=28)

BANK = {
    "1 more and 1 less": [
        Q("K.CC.B.4", "Fill in.", svg=counters(12), work=frame("1 more than 12 is ", B(13), "."), wide=True,
          wrong=[("11", "found 1 less")]),
    ],
    "1 more, 1 less": [
        Q("K.CC.B.4", "Fill in.", work=frame("1 more than 79 is ", B(80), "."), wrong=[("710", "wrote 7 and 10")]),
    ],
    "Count from 50 to 100": [
        Q("K.CC.A.1", "Write the missing numbers.", work=big("57, 58, ", B(59), ", ", B(60)), wrong=[("510", "wrote 5 and 10")]),
    ],
    "Tens to 100": [
        Q("K.CC.A.1", "Count in tens.", work=big("50, 60, ", B(70), ", ", B(80)), wrong=[("61, 62", "counted in ones")]),
    ],
    "The number line to 100": [
        Q("K.CC.A.2", "What number is the arrow on?", svg=NL(70, 80, 74), work=frame(B(74)), wide=True,
          wrong=[("4", "counted the jumps from 70")]),
    ],
    "Break apart into tens and ones": [
        Q("K.NBT.A.1", "Fill in.", svg=ten_frames(1, 6), work=frame("16 = 10 + ", B(6)), wide=True, wrong=[("16", "copied the total")]),
    ],
}
