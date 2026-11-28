"""G1.OA.1 Addition and Subtraction: unit test bank. Intervention has 6 lessons (2 items each); priority and normal
10 (1 each, the first)."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames
from tests.k2pics import *
import svg as SV

UNIT = "G1.OA.1"
BAR = lambda parts, whole: SV.bar_model(parts, whole, unit=14, fs=24)

BANK = {
    "Bonds to 10": [
        Q("1.OA.C.6", "Find the missing number.", work=big("4 + ", B(6), " = 10"), wrong=[("14", "added 4 and 10")]),
        Q("1.OA.C.6", "Find the missing number.", work=big("10 = ", B(2), " + 8"), wrong=[("18", "added")]),
    ],
    "Fact families - addition and subtraction bonds within 20": [
        Q("1.OA.B.3", "Fill in the fact family for 7, 9 and 16.", work=big("7 + 9 = ", B(16)) + big("16 − 7 = ", B(9)),
          wrong=[("1", "subtracted the parts")]),
        Q("1.OA.B.4", "Find the missing numbers.", work=big("12 + ", B(4), " = 16") + big("16 − ", B(4), " = 12"),
          wrong=[("28", "added the two numbers")]),
    ],
    "Related facts": [
        Q("1.NBT.C.4", "Find 5 + 4. Then find 50 + 40.", work=big("5 + 4 = ", B(9)) + big("50 + 40 = ", B(90)),
          wrong=[("9", "did not use tens"), ("94", "added 50 and 4")]),
    ],
    "Add and subtract 1s": [
        Q("1.NBT.C.4", "Find the answer.", work=big("43 + 5 = ", B(48)), wrong=[("93", "added 5 to the tens")]),
    ],
    "Add by making 10": [
        Q("1.OA.C.6", "Use make 10 to add 7 + 5.", svg=ten_frames(0, 7), work=frame("7 + ", B(3), " = 10") + frame("10 + ", B(2), " = ", B(12)),
          wrong=[("12", "lost one when making 10")]),
        Q("1.OA.C.6", "Fill in.", work=frame("8 + 7 is the same as 10 + ", B(5), "."), wrong=[("7", "did not move 2 to make 10")]),
    ],
    "Add three 1-digit numbers": [
        Q("1.OA.A.2", "Find the total.", work=big("7 + 2 + 3 = ", B(12)), wrong=[("11", "lost one")]),
    ],
    "Subtract across 10": [
        Q("1.OA.C.6", "Find the answer.", work=big("13 − 4 = ", B(9)), wrong=[("11", "took 4 − 3 = 1 the wrong way")]),
        Q("1.OA.C.6", "Find the answer.", work=big("12 − 5 = ", B(7)), wrong=[("13", "took 2 from 5 and added")]),
    ],
    "Compare number sentences": [
        Q("1.OA.D.7", "Write &lt;, &gt; or =.", work=big("12 + 4 ", BS("&lt;"), " 12 + 7"), wrong=[("&gt;", "compared 4 and 7 the wrong way")]),
    ],
    "Missing number problems": [
        Q("1.OA.D.8", "Find the missing number.", work=big("40 + 8 = 45 + ", B(3)), wrong=[("48", "wrote the total")]),
        Q("1.OA.D.8", "Find the missing number.", work=big("15 − ", B(6), " = 9"), wrong=[("24", "added")]),
    ],
    "Solve one-step word problems within 20 using bar models": [
        Q("1.OA.A.1", "Fill in.", svg=BAR([12, 5], "?"), work=frame("There are 12 apples. 5 more come.") + frame("12 + 5 = ", B(17), " apples"),
          wrong=[("7", "took away")]),
        Q("1.OA.A.1", "Fill in.", svg=BAR([(7, "?"), 8], 15), work=frame("There are 15 cups. 8 cups break.") + frame(B(7), " cups are left."),
          wrong=[("23", "added")]),
    ],
}
