"""G1.MD.4 Time: unit test bank. 1-3 lessons a track: 2 items each."""
from tests.items import Q, B, BW, ch, frame
from tests.k2pics import clock4

UNIT = "G1.MD.4"
CL = lambda h, m: clock4(h, m)

BANK = {
    "O'clock and half past": [
        Q("1.MD.B.3", "Write the time.", svg=CL(4, 30), work=frame("half past ", B(4)), wrong=[("5", "read the hour the hand is moving to"), ("6", "read the minute hand as the hour")]),
        Q("1.MD.B.3", "Write the time.", svg=CL(9, 0), work=frame(B(9), " o'clock"), wrong=[("12", "read the minute hand")]),
    ],
    "Hours in a day": [
        Q("1.MD.B.3", "Fill in.", work=frame("1 day = ", B(24), " hours"), wrong=[("12", "counted one turn of the clock")]),
        Q("1.MD.B.3", "Circle the time when we eat lunch.", work=ch("noon", "midnight", right=0), wrong=[("midnight", "mixed up noon and midnight")]),
    ],
    "Minutes in an hour": [
        Q("1.MD.B.3", "Fill in.", work=frame("1 hour = ", B(60), " minutes"), wrong=[("12", "counted the numbers on the clock")]),
        Q("1.MD.B.3", "Fill in.", work=frame("half an hour = ", B(30), " minutes"), wrong=[("6", "read the number the minute hand points to")]),
    ],
}
