"""K.OA.1 Addition and Subtraction within 10: unit test bank. Tracks have 12-17 lessons: 1 item per lesson."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames, counters, stars_set, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.OA.1"
NL10 = nline(0, 10, 1, labels=list(range(11)), fs=19, W=360)

BANK = {
    "Introduce parts and wholes": [
        Q("K.OA.A.1", "Find the whole.", svg=two_colour(3, 4), work=frame("3 + 4 = ", B(7)),
          wrong=[("34", "wrote the parts side by side")]),
    ],
    "Part-whole model": [
        Q("K.OA.A.3", "Find the whole.", svg=pw("?", 2, 6), work=frame("2 + 6 = ", B(8)), wrong=[("4", "took away")]),
    ],
    "Write number sentences": [
        Q("K.OA.A.1", "Write the number sentence.", svg=pw(9, 5, 4), work=big(B(5), " + ", B(4), " = ", B(9)), accept="4 + 5 = 9",
          wrong=[("9 + 5 = 4", "put the whole first")]),
    ],
    "Fact families - addition facts": [
        Q("K.OA.A.1", "Fill in. Put the whole first.", svg=pw(6, 4, 2), work=big(B(6), " = 4 + ", B(2)),
          wrong=[("2 = 4 + 6", "put a part first")]),
    ],
    "Number bonds within 10": [
        Q("K.OA.A.3", "Find the other part.", svg=pw(9, 3, "?"), work=frame("3 + ", B(6), " = 9"), wrong=[("12", "added 3 and 9")]),
    ],
    "Systematic number bonds within 10": [
        Q("K.OA.A.3", "Write the missing bonds to 4.", work=big("4 + 0 = 4") + big("3 + ", B(1), " = 4") + big(B(2), " + 2 = 4"),
          wrong=[("4", "wrote the whole")]),
    ],
    "Number bonds to 10": [
        Q("K.OA.A.4", "Find the other part.", svg=ten_frames(0, 4), work=frame("4 + ", B(6), " = 10"), wrong=[("4", "counted the counters")]),
    ],
    "Addition - add together": [
        Q("K.OA.A.1", "Find the whole.", svg=two_colour(6, 2), work=frame("6 + 2 = ", B(8)), wrong=[("4", "took away")]),
    ],
    "Addition - add more": [
        Q("K.OA.A.2", "Use the number line. Jump 5 more from 4.", svg=NL10, work=frame("4 + 5 = ", B(9)),
          wrong=[("8", "counted the 4 as a jump")]),
    ],
    "Addition problems": [
        Q("K.OA.A.2", "Fill in.", work=frame("Ali has 4 stickers. Mo has 3 stickers.") + frame("4 + 3 = ", B(7), " stickers"),
          wrong=[("1", "took away")]),
    ],
    "Find a part": [
        Q("K.OA.A.3", "Find the missing part.", work=big("2 + ", B(4), " = 6"), wrong=[("8", "added 2 and 6")]),
    ],
    "Fact families - the eight facts": [
        Q("K.OA.A.1", "Fill in the subtraction facts.", svg=pw(9, 6, 3), work=big("9 − 6 = ", B(3)) + big("9 − 3 = ", B(6)),
          wrong=[("15", "added")]),
    ],
    "Subtraction - find a part": [
        Q("K.OA.A.1", "Find the other part.", svg=pw(7, 3, "?"), work=frame("7 − 3 = ", B(4)), wrong=[("10", "added")]),
    ],
    "Subtraction - take away cross out (How many left )": [
        Q("K.OA.A.1", "Count how many are left.", svg=crossed(8, 3), work=frame("Now there are ", B(5), "."),
          wrong=[("8", "counted the crossed out ones too"), ("3", "counted the crossed out ones")]),
    ],
    "Subtraction - take away (How many left )": [
        Q("K.OA.A.2", "Write the subtraction.", svg=crossed(9, 4), work=big(B(9), " − ", B(4), " = ", B(5)),
          wrong=[("4 − 9 = 5", "put the part first")]),
    ],
    "Subtraction on a number line": [
        Q("K.OA.A.1", "Use the number line. Jump back 6 from 10.", svg=NL10, work=frame("10 − 6 = ", B(4)),
          wrong=[("5", "counted 10 as a jump")]),
    ],
    "Add or subtract 1 or 2": [
        Q("K.OA.A.5", "Fill in.", work=frame("6 + 2 = ", B(8)) + frame("5 − 1 = ", B(4)), calc=False, wrong=[("4 and 6", "mixed up + and −")]),
    ],
}
