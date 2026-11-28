"""G2.MD.4 Time: unit test bank. Intervention and priority have 3 lessons (2 items each); normal 7 (1 each)."""
from tests.items import Q, B, ch, frame, big, labeled
from tests.k2pics import clock4

UNIT = "G2.MD.4"
CL = lambda h, m, r=80: clock4(h, m, r=r)

BANK = {
    "Tell the time to 5 minutes": [
        Q("2.MD.C.7", "Write the time.", svg=CL(3, 25), work=frame(B("3:25")), wrong=[("5:15", "read the hands the wrong way round")]),
        Q("2.MD.C.7", "Write the time.", svg=CL(7, 50), work=frame(B("7:50")), wrong=[("8:50", "read the hour the hand is close to"), ("7:10", "counted 10 not 50")]),
    ],
    "Read time on a digital clock": [
        Q("2.MD.C.7", "Write the time as on a digital clock.", svg=CL(11, 35), work=frame(B("11:35")), wrong=[("11:07", "wrote the number the hand points to")]),
        Q("2.MD.C.7", "Circle the clock that shows 4:10.", svg=labeled(("A", CL(4, 10, 62)), ("B", CL(2, 20, 62))), work=ch("A", "B", right=0),
          wrong=[("B", "mixed up the hands")]),
    ],
    "Use am and pm": [
        Q("2.MD.C.7", "Circle a.m. or p.m. You go to bed at 8:30.", work=ch("a.m.", "p.m.", right=1), wrong=[("a.m.", "mixed up morning and evening")]),
        Q("2.MD.C.7", "Circle a.m. or p.m. School starts at 7:30.", work=ch("a.m.", "p.m.", right=0), wrong=[("p.m.", "mixed up morning and evening")]),
    ],
    "Years, months and days": [
        Q("2.MD.C.7", "Fill in.", work=big("1 year = ", B(12), " months"), wrong=[("365", "gave the days")]),
    ],
    "Days and hours": [
        Q("2.MD.C.7", "Fill in.", work=big("2 days = ", B(48), " hours"), wrong=[("24", "gave 1 day")]),
    ],
    "Minutes and seconds": [
        Q("2.MD.C.7", "Write 3 minutes and 10 seconds in seconds.", work=frame(B(190), " seconds"), wrong=[("40", "used 10 seconds in a minute")]),
    ],
    "Units of time": [
        Q("2.MD.C.7", "Circle the unit. It takes about 2 ___ to brush your teeth.", work=ch("seconds", "minutes", "hours", right=1),
          wrong=[("hours", "does not have a feel for the units")]),
    ],
}
