"""G2.NBT.2 Addition and Subtraction: unit test bank. Tracks have 14-23 lessons: 1 item per lesson (answers checked
in python; numbers kept off the G2 domain exam sets)."""
from tests.items import Q, B, ch, frame, big
import svg as SV

UNIT = "G2.NBT.2"
C = lambda ccss, q, a, w: Q(ccss, "Find the answer.", work=big(q + " = ", B(a)), wrong=w)

BANK = {
    "Add and subtract 1s": [C("2.NBT.B.5", "741 + 5", 746, [("791", "added 5 tens")])],
    "Add and subtract 10s": [C("2.NBT.B.8", "614 + 30", 644, [("617", "added 3 ones")])],
    "Add and subtract 100s": [C("2.NBT.B.8", "531 + 200", 731, [("551", "added 2 tens")])],
    "Spot the pattern": [
        Q("2.NBT.B.8", "Which digit changed? Circle.", work=big("524 + 100 = 624") + ch("hundreds", "tens", "ones", right=0),
          wrong=[("ones", "looked at the last digit")]),
    ],
    "Add 1s across a 10": [C("2.NBT.B.5", "267 + 8", 275, [("265", "did not exchange: 7 + 8 = 15, wrote 5")])],
    "Add 10s across a 100": [C("2.NBT.B.7", "287 + 50", 337, [("237", "did not cross the hundred")])],
    "Subtract 1s across a 10": [C("2.NBT.B.5", "563 − 8", 555, [("565", "took 3 from 8")])],
    "Subtract 10s across a 100": [C("2.NBT.B.7", "526 − 60", 466, [("566", "took 2 tens from 6 tens")])],
    "Make connections": [
        Q("2.NBT.B.5", "Use 3 + 5 = 8. Fill in.", work=big("30 + 50 = ", B(80)) + big("300 + 500 = ", B(800)), calc=False,
          wrong=[("8", "did not use the tens")]),
    ],
    "Add two numbers (no exchange)": [C("2.NBT.B.7", "524 + 263", 787, [("7,87", "did not line up the digits")])],
    "Subtract two numbers (no exchange)": [C("2.NBT.B.7", "869 − 425", 444, [("1,294", "added")])],
    "Add two numbers (across a 10)": [C("2.NBT.B.7", "247 + 318", 565, [("555", "did not exchange 10 ones")])],
    "Add two numbers (across a 100)": [C("2.NBT.B.7", "362 + 175", 537, [("437", "did not exchange 10 tens")])],
    "Subtract two numbers (across a 10)": [C("2.NBT.B.7", "73 − 29", 44, [("56", "took the smaller digit from the bigger")])],
    "Subtract two numbers (across a 100)": [C("2.NBT.B.7", "527 − 184", 343, [("463", "took the smaller digit from the bigger")])],
    "Add 2-digit and 3-digit numbers": [C("2.NBT.B.7", "248 + 75", 323, [("998", "did not line up the digits")])],
    "Subtract a 2-digit number from a 3-digit number": [C("2.NBT.B.7", "354 − 27", 327, [("333", "took 4 from 7")])],
    "Complements to 100": [
        Q("2.NBT.B.5", "Find the missing number.", work=big("38 + ", B(62), " = 100"), wrong=[("72", "made each digit up to 10")]),
    ],
    "Estimate answers": [
        Q("2.NBT.B.7", "Round to the hundreds. Estimate 712 − 389.", work=big(B(700), " − ", B(400), " = ", B(300)), wide=True,
          wrong=[("700 − 300", "rounded 389 down")]),
    ],
    "Inverse operations": [
        Q("2.NBT.B.7", "Write 2 subtractions for the bar.", svg=SV.bar_model([21, 35], 56, unit=5, fs=24),
          work=big("56 − 21 = ", B(35)) + big("56 − 35 = ", B(21)), wide=True, wrong=[("77", "added")]),
    ],
    "Make decisions": [
        Q("2.NBT.B.5", "Find how many cups in all.", work=frame("A shop sells 38 cups, then 45 more.") + frame("38 + 45 = ", B(83), " cups"),
          wrong=[("73", "did not exchange 10 ones"), ("7", "subtracted")]),
    ],
    "Add up to four two-digit numbers": [C("2.NBT.B.6", "23 + 41 + 15 + 12", 91, [("81", "lost the ten from the ones")])],
    "Apply number bonds within 10": [
        Q("2.OA.B.2", "Use 6 + 3 = 9. Fill in.", work=big("600 + 300 = ", B(900)), calc=False, wrong=[("9", "did not use the hundreds")]),
    ],
}
