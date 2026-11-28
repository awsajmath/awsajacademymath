"""K.OA.3 Multiplication and Division (Count in 10s, Make doubles): unit test bank. 1-2 lessons a track: 2 items each."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames, counters, stars_set, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.OA.3"

BANK = {
    "Count in 10s": [
        Q("K.CC.A.1", "Count in 10s. Write the missing numbers.", work=big("10, 20, ", B(30), ", ", B(40)),
          wrong=[("21, 22", "counted in ones")]),
        Q("K.CC.A.1", "Count back in 10s. Write the missing numbers.", work=big("70, 60, ", B(50), ", ", B(40)),
          wrong=[("59, 58", "counted back in ones")]),
    ],
    "Make doubles": [
        Q("K.OA.A.1", "Fill in the double.", svg=counters(4), work=frame("Double 4 is ", B(8), "."),
          wrong=[("4", "did not add the same again")]),
        Q("K.OA.A.1", "Fill in.", svg=ten_frames(0, 3) , work=frame("3 + 3 = ", B(6)), wrong=[("33", "wrote the 3 twice")]),
    ],
}
