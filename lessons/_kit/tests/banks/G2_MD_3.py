"""G2.MD.3 Money (Qatari riyals and dirhams: QR, dh; 100 dh = QR 1): unit test bank. 5 lessons a track: 2 items each."""
from tests.items import Q, B, frame, big
from tests.k2pics import money

UNIT = "G2.MD.3"

BANK = {
    "Riyals and dirhams": [
        Q("2.MD.C.8", "Count the money.", svg=money([("QR", 5), ("QR", 1), ("dh", 50), ("dh", 25)]), work=frame(B(6), " riyals and ", B(75), " dirhams"), wide=True,
          wrong=[("81", "added riyals and dirhams together")]),
        Q("2.MD.C.8", "Count the money.", svg=money([("QR", 10), ("QR", 1), ("QR", 1), ("dh", 50), ("dh", 10)]), work=frame(B(12), " riyals and ", B(60), " dirhams"), wide=True,
          wrong=[("3 riyals", "counted the notes, not their values")]),
    ],
    "Convert riyals and dirhams": [
        Q("2.MD.C.8", "Fill in.", work=big("QR 3 and 45 dh = ", B(345), " dh"), wrong=[("48", "added 3 and 45")]),
        Q("2.MD.C.8", "Fill in.", work=big("260 dh = QR ", B(2), " and ", B(60), " dh"), wrong=[("QR 26", "split the digits the wrong way")]),
    ],
    "Add money (riyals and dirhams)": [
        Q("2.MD.C.8", "Find the total.", work=big("QR 3 and 20 dh + QR 4 and 35 dh") + big("= QR ", B(7), " and ", B(55), " dh"), wrong=[("QR 7 and 15 dh", "subtracted the dirhams")]),
        Q("2.MD.C.8", "Find the total.", work=big("QR 2 and 50 dh + QR 1 and 25 dh") + big("= QR ", B(3), " and ", B(75), " dh"), wrong=[("QR 3 and 25 dh", "subtracted the dirhams")]),
    ],
    "Subtract money (riyals and dirhams)": [
        Q("2.MD.C.8", "Find the difference.", work=big("QR 8 and 90 dh − QR 3 and 40 dh") + big("= QR ", B(5), " and ", B(50), " dh"), wrong=[("QR 11 and 130 dh", "added")]),
        Q("2.MD.C.8", "Find the difference.", work=big("QR 6 and 85 dh − QR 2 and 30 dh") + big("= QR ", B(4), " and ", B(55), " dh"), wrong=[("QR 8 and 115 dh", "added")]),
    ],
    "Find change (riyals and dirhams)": [
        Q("2.MD.C.8", "Find the change.", work=frame("A ball costs QR 7. You pay QR 10.") + frame("change: QR ", B(3)), wrong=[("17", "added")]),
        Q("2.MD.C.8", "Find the change.", work=frame("A pen costs 65 dh. You pay QR 1.") + frame("change: ", B(35), " dh"), wrong=[("45", "made each digit up to 10")]),
    ],
}
