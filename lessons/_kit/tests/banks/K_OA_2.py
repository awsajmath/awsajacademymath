"""K.OA.2 Addition and Subtraction within 20: unit test bank. Tracks have 5-6 lessons: 1 item per lesson."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames, counters, stars_set, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.OA.2"
NL10 = nline(0, 10, 1, labels=list(range(11)), fs=22)

BANK = {
    "Add and subtract within 5 written vertically (column form)": [
        Q("K.OA.A.5", "Write the answer.", svg=colsum(3, "+", 2), work=frame(B(5)), wrong=[("1", "took away")]),
    ],
    "Add by counting on within 10": [
        Q("K.OA.A.2", "Count on from 6. Fill in.", svg=NL10, work=frame("6 + 3 = ", B(9)), wide=True,
          wrong=[("8", "counted the 6 again")]),
    ],
    "Doubles": [
        Q("K.OA.A.1", "Fill in.", svg=groups(2, 2), work=frame("Double 2 is ", B(4), "."), wrong=[("2", "did not double")]),
    ],
    "Subtraction - counting back": [
        Q("K.OA.A.2", "Use the number line. Fill in.", svg=NL10, work=frame("9 − 4 = ", B(5)), wide=True,
          wrong=[("6", "counted the 9 as a jump"), ("13", "added")]),
    ],
    "Subtraction - finding the difference": [
        Q("K.OA.A.1", "Fill in.", svg=match_rows(7, 3), work=frame("Ana has 7. Ben has 3.") + frame("Ana has ", B(4), " more."),
          wrong=[("10", "added"), ("7", "gave the bigger number")]),
    ],
    "Missing number problems": [
        Q("K.OA.A.1", "Find the missing number.", svg=NL10, work=frame("3 + ", B(5), " = 8"), wide=True,
          wrong=[("11", "added 3 and 8")]),
    ],
}
