"""K.CC.2 Place Value within 20: unit test bank (UNIT3_SCALE.md). Tracks have 5-7 lessons: 1 item per lesson."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames, counters, stars_set, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.CC.2"

BANK = {
    "Count within 20": [
        Q("K.CC.B.5", "Count the counters. How many?", svg=ten_frames(1, 7), work=frame(B(17)), wide=True,
          wrong=[("7", "counted only the second frame"), ("10", "counted only the full frame")]),
    ],
    "1 more and 1 less": [
        Q("K.CC.B.4", "Fill in.", work=frame("1 more than 16 is ", B(17), ".") + frame("1 less than 16 is ", B(15), "."),
          wrong=[("15 and 17", "swapped more and less")]),
    ],
    "The number line to 20": [
        Q("K.CC.A.3", "Write the missing numbers.", svg=nline(10, 20, 1, labels=[10, 11, 12, 15, 16, 17, 18, 19, 20], fs=24), work=big(B(13), ", ", B(14)), wide=True,
          wrong=[("31, 41", "reversed the digits")]),
    ],
    "Use a number line to 20": [
        Q("K.CC.A.3", "What number is the arrow on?", svg=nline(10, 20, 1, labels=[10, 15, 20], arrow=17, fs=28), work=frame(B(17)), wide=True,
          wrong=[("7", "counted the jumps from 10"), ("16", "counted from 11")]),
    ],
    "Estimate on a number line to 20": [
        Q("K.CC.A.3", "Circle the best estimate.", svg=nline(0, 20, 20, labels=[0, 20], arrow=15, fs=28), work=ch("5", "10", "15", right=2), wide=True,
          wrong=[("10", "did not see the arrow is past the middle")]),
    ],
    "Compare numbers to 20": [
        Q("K.CC.C.7", "Write &lt; or &gt;.", work=big("14 ", BS("&lt;"), " 17"), wrong=[("&gt;", "mixed up the signs")]),
    ],
    "Order numbers to 20": [
        Q("K.CC.C.7", "Order from smallest to greatest.", svg=numbers_row([19, 12, 15]), work=big(B(12), ", ", B(15), ", ", B(19)),
          wrong=[("19, 15, 12", "ordered greatest first")]),
    ],
}
