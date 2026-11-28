"""G4.NBT.3 Multiplication and Division B: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.NBT.3"

BANK = {
    # G4_Multiply_up_to_4digit_by_1digit (W06) codes: 4.NBT.B.5
    #   youdo: Multiply. 9,378
    #   youdo: Multiply. 7,510
    #   exit: Multiply. Use the column method. 8,580
    #   exit: Estimate 2,607 × 4. Then multiply. Estimate: 2,607 × 4 = about 10,400 (2,600 × 4) or 12,000 (3,000 × 4); 10,42
    "Multiply up to a 4-digit number by a 1-digit number": [
        Q("4.NBT.B.5", "Multiply.", work=big("2,134 × 3 = ", B("6,402")), wrong=[("5,302", "added instead of multiplying the hundreds")]),
        Q("4.NBT.B.5", "Multiply.", work=big("1,423 × 4 = ", B("5,692")), wrong=[("4,692", "did not carry")]),
        Q("4.NBT.B.5", "Multiply.", work=big("3,256 × 6 = ", B("19,536")), wrong=[("18,336", "did not carry")]),
        Q("4.NBT.B.5", "Multiply.", work=big("2,718 × 7 = ", B("19,026")), wrong=[("14,766", "did not carry")]),
    ],
    # G4_Multiply_2digit_by_2digit_area_model (W06) codes: 4.NBT.B.5
    #   youdo: Find 21 × 12. Complete the area model. Total: 200 + 10 + 40 + 2 = 252
    #   youdo: Find 13 × 24. Complete the area model. Total: 200 + 60 + 40 + 12 = 312
    #   exit: Find 26 × 31. Complete the area model. Total: 600 + 180 + 20 + 6 = 806
    #   exit: Tiny finds 34 × 26 with only 30 × 20 and 4 × 6. Circle what is missing. a) 30 × 6 and 4 × 20 b) Nothing c) 34 
    "Multiply a 2-digit number by a 2-digit number (area model)": [
        Q("4.NBT.B.5", "Use the area model. Fill in.", work=frame("31 × 14 = 300 + 120 + 10 + 4 = ", B(434)), wrong=[("68", "multiplied tens by tens and ones by ones only")]),
        Q("4.NBT.B.5", "Use the area model. Fill in.", work=frame("41 × 13 = 400 + 120 + 10 + 3 = ", B(533)), wrong=[("43", "multiplied tens by tens and ones by ones only")]),
        Q("4.NBT.B.5", "Multiply.", work=big("26 × 15 = ", B("390")), wrong=[("230", "left out 20 × 5 and 6 × 10")]),
        Q("4.NBT.B.5", "Multiply.", work=big("34 × 12 = ", B("408")), wrong=[("308", "left out 4 × 10")]),
    ],
    # G4_Multiply_2digit_by_2digit (W07) codes: 4.NBT.B.5
    #   youdo: Use the facts. 8 × 7 = 8 × 70 = 23 × 3 = 23 × 30 = 56 · 560 · 69 · 690
    #   youdo: Use the area model: 31 × 12. + + + = 300 + 10 + 60 + 2 = 372
    #   exit: Work out 23 × 14. Use the column method. 23 × 4 = 92, 23 × 10 = 230, 92 + 230 = 322
    #   exit: Kim says 47 × 63 = 423. Estimate. Explain why Kim is wrong. 50 × 60 = 50 × 60 = 3,000, so 423 is far too small
    "Multiply a 2-digit number by a 2-digit number": [
        Q("4.NBT.B.5", "Multiply.", work=big("37 × 24 = ", B("888")), wrong=[("148", "multiplied by 4 only")]),
        Q("4.NBT.B.5", "Multiply.", work=big("46 × 23 = ", B("1,058")), wrong=[("138", "multiplied by 3 only")]),
        Q("4.NBT.B.5", "Circle the best estimate for 48 × 31.", work=ch("150", "1,500", "15,000", right=1), wrong=[("150", "lost a zero")]),
        Q("4.NBT.B.5", "Circle the best estimate for 62 × 39.", work=ch("240", "2,400", "24,000", right=1), wrong=[("24,000", "added a zero")]),
    ],
    # G4_Short_division (W07) codes: 4.NBT.B.6
    #   youdo: Find 648 ÷ 2, one place at a time. 6 hundreds ÷ 2 = hundreds 4 tens ÷ 2 = tens 8 ones ÷ 2 = ones 648 ÷ 2 = 3 ·
    #   youdo: 78 ÷ 3. Use the counters to help. 7 ÷ 3 = 2 r 1, 18 ÷ 3 = 6. 78 ÷ 3 = 26
    #   exit: Ali has 236 marbles. He shares them equally with himself and his 3 friends. How many marbles does each person 
    #   exit: Find 552 ÷ 6. Write the digit in the hundreds place. In the hundreds place I write 552 ÷ 6 = 0 (no 6s in 5 hun
    "Short division": [
        Q("4.NBT.B.6", "Divide.", work=big("846 ÷ 2 = ", B("423")), wrong=[("432", "wrote the digits backwards")]),
        Q("4.NBT.B.6", "Divide.", work=big("963 ÷ 3 = ", B("321")), wrong=[("123", "wrote the digits backwards")]),
        Q("4.NBT.B.6", "Divide.", work=big("92 ÷ 4 = ", B("23")), wrong=[("22", "dropped the remainder from the tens")]),
        Q("4.NBT.B.6", "Divide.", work=big("87 ÷ 3 = ", B("29")), wrong=[("26", "dropped the remainder from the tens")]),
    ],
    # G4_Divide_4digit_by_1digit (W07) codes: 4.NBT.B.6
    #   youdo: Work out 4,628 ÷ 2, one place at a time. 4 thousands ÷ 2 = thousands 6 hundreds ÷ 2 = hundreds 2 tens ÷ 2 = te
    #   youdo: 3,696 ÷ 3 1,232
    #   exit: Work out 6,115 ÷ 5. Use short division. 6 ÷ 5 = 1 r 1, 11 ÷ 5 = 2 r 1, 11 ÷ 5 = 2 r 1, 15 ÷ 5 = 3. 6,115 ÷ 5 =
    #   exit: Work out 9,306 ÷ 3. What goes in the tens place? In the tens place I write 9,306 ÷ 3 = 0 (no 3s in 0 tens). 9 
    "Divide a 4-digit number by a 1-digit number": [
        Q("4.NBT.B.6", "Divide.", work=big("8,642 ÷ 2 = ", B("4,321")), wrong=[("4,312", "mixed up two digits")]),
        Q("4.NBT.B.6", "Divide.", work=big("6,939 ÷ 3 = ", B("2,313")), wrong=[("2,331", "mixed up two digits")]),
        Q("4.NBT.B.6", "Divide.", work=big("7,215 ÷ 5 = ", B("1,443")), wrong=[("1,403", "dropped a remainder")]),
        Q("4.NBT.B.6", "Divide.", work=big("5,236 ÷ 4 = ", B("1,309")), wrong=[("139", "left out the zero tens")]),
    ],
    # G4_Divide_with_remainders (W07) codes: 4.NBT.B.6
    #   youdo: Ring groups of 4. Then complete. 27 ÷ 4 = r 27 ÷ 4 = 6 r 3
    #   youdo: 3,947 ÷ 3 3 ÷ 3 = 1, 9 ÷ 3 = 3, 4 ÷ 3 = 1 r 1, 17 ÷ 3 = 5 r 2. 3,947 ÷ 3 = 1,315 r 2
    #   exit: Work out 8,407 ÷ 4. Use short division. 8 ÷ 4 = 2, 4 ÷ 4 = 1, 0 ÷ 4 = 0, 7 ÷ 4 = 1 r 3. 8,407 ÷ 4 = 2,101 r 3
    #   exit: Sam divides a number by 8. Sam gets a remainder of 9. Can Sam be right? Explain. Yes No No. 9 has another grou
    "Divide with remainders": [
        Q("4.NBT.B.6", "Divide. Write the remainder.", work=big("29 ÷ 4 = ", B(7), " r ", B(1)), accept=["7 r 1", "7r1", "7 remainder 1"], wrong=[("6 r 5", "the remainder is bigger than 4")]),
        Q("4.NBT.B.6", "Divide. Write the remainder.", work=big("38 ÷ 5 = ", B(7), " r ", B(3)), accept=["7 r 3", "7r3", "7 remainder 3"], wrong=[("6 r 8", "the remainder is bigger than 5")]),
        Q("4.NBT.B.6", "Divide. Write the remainder.", work=big("2,357 ÷ 3 = ", B(785), " r ", B(2)), accept=["785 r 2", "785r2", "785 remainder 2"], wrong=[("785", "left out the remainder")]),
        Q("4.NBT.B.6", "Divide. Write the remainder.", work=big("4,629 ÷ 4 = ", B(1157), " r ", B(1)), accept=["1157 r 1", "1157r1", "1157 remainder 1"], wrong=[("1,157", "left out the remainder")]),
    ],
    # G4_Efficient_division (W07) codes: 4.NBT.B.6
    #   youdo: 24 ÷ 6. Split the array in half, then into 3 rows. 24 ÷ 2 = ÷ 3 = 24 ÷ 6 = 12 · 12 ÷ 3 = 4 · 4
    #   youdo: Circle the way that is the same as ÷ 8. ÷ 4, then ÷ 4 ÷ 2, then ÷ 4 ÷ 6, then ÷ 2 ÷ 2, then ÷ 4 (2 × 4 = 8)
    #   exit: Work out 396 ÷ 6. Split 6 into 2 × 3: divide by 2, then by 3. 396 ÷ 6 = 396 ÷ 2 = 198, 198 ÷ 3 = 66. 396 ÷ 6 =
    #   exit: 12 ÷ 4 = 3. Use this fact to work out 1,200 ÷ 4. 1,200 ÷ 4 = 300 (12 hundreds ÷ 4 = 3 hundreds)
    "Efficient division": [
        Q("4.NBT.B.6", "Find 252 ÷ 6. Divide by 2, then by 3.", work=big("252 ÷ 2 = ", B(126)) + big("126 ÷ 3 = ", B(42)), wrong=[("84", "divided by 3 only")]),
        Q("4.NBT.B.6", "Find 408 ÷ 6. Divide by 2, then by 3.", work=big("408 ÷ 2 = ", B(204)) + big("204 ÷ 3 = ", B(68)), wrong=[("136", "divided by 3 only")]),
        Q("4.NBT.B.6", "Use 15 ÷ 5 = 3. Fill in.", work=big("1,500 ÷ 5 = ", B(300)), wrong=[("30", "lost a zero")]),
        Q("4.NBT.B.6", "Use 35 ÷ 5 = 7. Fill in.", work=big("3,500 ÷ 5 = ", B(700)), wrong=[("70", "lost a zero")]),
    ],
    # G4_Solve_problems_with_multiplication (W10) codes: 4.OA.A.3
    #   youdo: Find 41 × 99. Use 41 × 100 first. 41 × 100 = − 41 = 4,100 and 4,100 − 41 = 4,059
    #   youdo: Find 32 × 99. Circle the answer. a) 3,199 b) 3,168 c) 3,232 d) 3,100 b) 3,168 (3,200 − 32)
    #   exit: Find 51 × 99 in a quick way. 51 × 100 = 51 × 99 = − = 5,100 − 51 = 5,049
    #   exit: 1,462 × 27 = 39,474. Use it to work out 1,462 × 28. 39,474 + = 39,474 + 1,462 = 40,936
    "Solve problems with multiplication": [
        Q("4.OA.A.3", "Find 23 × 99. Use 23 × 100 first.", work=big("23 × 100 = ", B("2,300")) + big("23 × 99 = ", B("2,277")), wrong=[("2,299", "took away 1, not 23")]),
        Q("4.OA.A.3", "Find 46 × 99. Use 46 × 100 first.", work=big("46 × 100 = ", B("4,600")) + big("46 × 99 = ", B("4,554")), wrong=[("4,599", "took away 1, not 46")]),
        Q("4.OA.A.3", "Use 36 × 25 = 900. Find 36 × 26.", work=big("36 × 26 = ", B(936)), wrong=[("901", "added 1, not 36")]),
        Q("4.OA.A.3", "Use 48 × 15 = 720. Find 48 × 16.", work=big("48 × 16 = ", B(768)), wrong=[("721", "added 1, not 48")]),
    ],
}
