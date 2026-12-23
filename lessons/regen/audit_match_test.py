"""Wording -> settings, checked against what each lesson problem really asks (audit, 22 Dec). Run: python3 lessons/regen/audit_match_test.py
A lesson that rounds to the nearest 100,000 must not regenerate as nearest 100; a line in tens must not regenerate in ones."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage as C

bad = 0


def eq(got, want, what):
    global bad
    if got != want:
        bad += 1
        print("FAIL", what, "got", got, "want", want)


for text, place in [("Round 32,442 to the nearest 10,000. | It is closer to .", 10000), ("Round 370,000 to the nearest 100,000. |", 100000),
                    ("Round 3,250,000 to the nearest 1,000,000. |", 1000000), ("| Round 4,567 to the nearest 100:", 100), ("| 39 rounded to the nearest 10 is", 10),
                    ("Round 7,451 to the nearest hundred. |", 100), ("Round 3,650 to the nearest thousand. |", 1000), ("| Round 647 to the nearest ten:", 10),
                    ("Round 4,562,318 to the nearest million. |", 1000000), ("Round 432,442. | Nearest hundred: Nearest thousand:", 100),
                    ("Round 2,755 to the nearest 10, 100 and 1,000. |", 10), ("Round 362,815 to the nearest hundred thousand and ten thousand. |", 100000)]:
    eq(C.classify(text, "G4", "1"), "round", text)
    eq(C.wording_params("round", text, "")["place"], place, text)
for text in ("Round 4.7 to the nearest whole number. |", "Round 3.47 to the nearest tenth. |", "| Round 4.67 to 1 decimal place."):
    eq(C.classify(text, "G4", "5"), None, text)  # decimals: the strand rules' fractions_dec_round
for text, ans, step, back in [("Fill in the number line. |", "30, 40 · 60, 70, 80, 90", 10, None), ("Fill in the number line. |", "23, 24 · 26, 27", 1, None),
                              ("Complete the number line. |", "200 · 300", 100, None), ("Complete the number line. | It goes up in .", "10, 20, 30. It goes up in 10s.", 10, None),
                              ("Write the missing multiples of 9. |", "9; 36; 54", 9, None), ("Complete the number line. | 9 × 3 =", "15, 18, 21, 24, 27. 9 × 3 = 27", 3, None),
                              ("Count in 10s back. | [PIC]", "60", 10, "back"), ("Find the jump. Fill in the tracks. |", "90, 80 · 330, 335, 340", 10, "back"),
                              ("Write the missing numbers. |", "3, 1", 1, None), ("Circle what comes next. |", "20 (after 19), then 30 (after 29)", 1, None),
                              ("What comes before 7? | Before 7 is .", "6", 1, "back")]:
    P = C.wording_params("sequence", text, ans)
    eq((P["step"], P.get("dir")), (step, back), text + " A: " + ans)
for t, text, g, ans, tier in [("est_half", "Write the number halfway. |", "G2", "650", 8), ("est_half", "Find halfway between 600 and 800. |", "G2", "700", 8),
                              ("est_half", "| What number is halfway between 0 and 10? [PIC]", "G1", "5", 0), ("est_half", "| What is halfway between 20,000 and 30,000?", "G4", "25,000", 14),
                              ("est_closer", "Is 19 closer to 10 or to 20? Circle. | 10 20", "K", "20", 6), ("est_closer", "Is 934 closer to 900 or 1,000? |", "G2", "900", 19),
                              ("est_which", "Which arrow shows 18? Circle. | A B C", "K", "C", 7), ("est_which", "Where does 94 go? Circle the arrow. | A B C", "K", "C", 10),
                              ("est_arrow", "Estimate the number at the arrow. Circle it. | a) 220,000 b) 250,000 c) 280,000", "G4", "c) 280,000", 38),
                              ("est_arrow", "Estimate the number the arrow points to. | It is about .", "G1", "About 42 (41 to 43).", 10)]:
    eq(C.params_for(t, text, g, ans).get("tier"), tier, t + " " + text)
eq(C.classify("Circle what comes next. | [PIC][PIC][PIC] [PIC][PIC]", "PK", "the blue circle (on the left)"), "pk_pattern", "PK pattern")
eq(C.classify("Circle what comes next. |", "PK", "20 (after 19), then 30 (after 29)"), "sequence", "PK numbers")
eq(C.classify("The arrow makes a quarter turn clockwise. Which way does it face now? | [PIC] N E S W", "G2", "E"), "pk_turn", "a turn")
print("0 failed" if not bad else str(bad) + " failed")
sys.exit(1 if bad else 0)
