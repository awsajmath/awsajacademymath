"""G5.NBT.2 Four Operations: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.NBT.2"

BANK = {
    # G5_Add_and_subtract_integers (W02) codes: 4.NBT.B.4
    #   youdo: 8,113 + 3,926 = 12,039
    #   youdo: 4,214 − 2,539 = 1,675
    #   exit: 46,729 + 28,456 = 75,185
    #   exit: Find 625,300 − 199,999. Circle the quick way. a) − 200,000, then + 1 b) − 200,000, then − 1 c) − 100,000, then
    "Add and subtract integers": [
        Q("4.NBT.B.4", "Add.", work=big("7,256 + 4,879 = ", B("12,135")), wrong=[("11,035", "did not carry")]),
        Q("4.NBT.B.4", "Add.", work=big("9,342 + 3,768 = ", B("13,110")), wrong=[("12,000", "did not carry")]),
    ],
    # G5_Multiply_up_to_a_4_digit_number_by_a_2_digit_number (W03) codes: 5.NBT.B.5
    #   youdo: Find 4,036 × 24. Complete the column method. 16,144; 80,720; 96,864
    #   youdo: Find 2,413 × 23. Complete the column method. 7,239; 48,260; 55,499
    #   exit: Find 312 × 23. Complete the column method. 936; 6,240; 7,176
    #   exit: 43 × 6 = 258. Find 43 × 60. 43 × 60 = 2,580
    "Multiply up to a 4-digit number by a 2-digit number": [
        Q("5.NBT.B.5", "Multiply.", work=big("3,124 × 32 = ", B("99,968")), wrong=[("15,620", "multiplied 30 as 3")]),
        Q("5.NBT.B.5", "Multiply.", work=big("2,315 × 41 = ", B("94,915")), wrong=[("11,575", "multiplied 40 as 4")]),
    ],
    # G5_Solve_problems_with_multiplication (W03) codes: 5.NBT.B.5, 4.OA.A.3
    #   youdo: Find 514 × 21. Use the bar model. 514 × 10 = + + 514 = 5,140; 5,140 + 5,140 + 514 = 10,794
    #   youdo: Find 86 × 5. Multiply by 10, then halve. 86 × 10 = ÷ 2 = 860; 430
    #   exit: Find 53 × 99. Use 53 × 100, then adjust. 53 × 100 = − 53 = 5,300; 5,247
    #   exit: A machine packs 1,010 boxes in 1 day. There are 32 machines. How many boxes in 1 day? boxes 32,320 boxes
    "Solve problems with multiplication": [
        Q("5.NBT.B.5", "Find 46 × 5. Multiply by 10, then halve.", work=big("46 × 10 = ", B(460)) + big("460 ÷ 2 = ", B(230)), wrong=[("920", "doubled")]),
        Q("5.NBT.B.5", "Find 74 × 5. Multiply by 10, then halve.", work=big("74 × 10 = ", B(740)) + big("740 ÷ 2 = ", B(370)), wrong=[("1,480", "doubled")]),
    ],
    # G5_Short_division (W03) codes: 5.NBT.B.6
    #   youdo: Find 8,564 ÷ 4. Use short division. 2,141
    #   youdo: Find 7,085 ÷ 5. Use short division. 1,417
    #   exit: Find 6,252 ÷ 4. Use short division. 1,563
    #   exit: 349 guests come to a party. 8 guests sit at each table. How many tables do we need? tables 44 tables (349 ÷ 8 
    "Short division": [
        Q("5.NBT.B.6", "Divide.", work=big("9,636 ÷ 3 = ", B("3,212")), wrong=[("3,221", "mixed up two digits")]),
        Q("5.NBT.B.6", "Divide.", work=big("7,248 ÷ 6 = ", B("1,208")), wrong=[("128", "left out the zero tens")]),
    ],
    # G5_Division_using_factors (W04) codes: 5.NBT.B.6, 3.OA.B.5
    #   youdo: Complete. 30 = 10 × 3. 360 ÷ 30 = 36, 12. 360 ÷ 30 = 12
    #   youdo: Complete. 24 = 4 × 6. 480 ÷ 24 = 120, 20. 480 ÷ 24 = 20
    #   exit: Use factors. 864 ÷ 24 = 36 (÷ 4, then ÷ 6: 216, then 36)
    #   exit: Tommy says: “To find 4,320 ÷ 15, I divide by 5, then by 10.” Is Tommy correct? Circle it. a) Yes: 5 + 10 = 15 
    "Division using factors": [
        Q("5.NBT.B.6", "Use 20 = 10 × 2. Divide.", work=big("840 ÷ 20 = ", B(42)), wrong=[("420", "divided by 2 only")]),
        Q("5.NBT.B.6", "Use 30 = 10 × 3. Divide.", work=big("750 ÷ 30 = ", B(25)), wrong=[("250", "divided by 3 only")]),
    ],
    # G5_Introduction_to_long_division (W04) codes: 5.NBT.B.6
    #   youdo: Divide 273 ÷ 13. Multiples of 13: 13, 26, 39, 52. 21
    #   youdo: Divide 442 ÷ 13. Multiples of 13: 13, 26, 39, 52, 65. 34
    #   exit: Divide 714 ÷ 42. Use long division. 17
    #   exit: 6,120 ÷ 17 = 360. Find the missing number. 6,480 ÷ ___ = 360. 18 (360 × 18 = 6,480)
    "Introduction to long division": [
        Q("5.NBT.B.6", "Divide.", work=big("312 ÷ 12 = ", B("26")), wrong=[("206", "brought down a zero")]),
        Q("5.NBT.B.6", "Divide.", work=big("391 ÷ 17 = ", B("23")), wrong=[("203", "brought down a zero")]),
    ],
    # G5_Long_division_with_remainders (W04) codes: 5.NBT.B.6
    #   youdo: Divide 760 ÷ 15. Multiples of 15: 15, 30, 45, 60, 75. 50 r 10
    #   youdo: Divide 946 ÷ 15. Multiples of 15: 15, 30, 45, 60, 75, 90. 63 r 1
    #   exit: Divide 834 ÷ 18. Use long division. 46 r 6
    #   exit: A baker has 500 cookies. 1 box holds 18 cookies. How many boxes are needed for all the cookies? boxes 28 boxes
    "Long division with remainders": [
        Q("5.NBT.B.6", "Divide. Write the remainder.", work=big("850 ÷ 14 = ", B(60), " r ", B(10)), accept=["60 r 10", "60r10", "60 remainder 10"], wrong=[("60", "left out the remainder")]),
        Q("5.NBT.B.6", "Divide. Write the remainder.", work=big("537 ÷ 16 = ", B(33), " r ", B(9)), accept=["33 r 9", "33r9", "33 remainder 9"], wrong=[("33", "left out the remainder")]),
    ],
    # G5_Solve_problems_with_division (W05) codes: 5.NBT.B.6, 4.OA.A.3
    #   youdo: Use a part-whole model: 840 ÷ 4. 800 ÷ 4 = 40 ÷ 4 = 840 ÷ 4 = 200; 10; 210
    #   youdo: Use a part-whole model: 636 ÷ 6. 600 ÷ 6 = 36 ÷ 6 = 636 ÷ 6 = 100; 6; 106
    #   exit: Use a part-whole model: 868 ÷ 4. 800 ÷ 4 = 68 ÷ 4 = 868 ÷ 4 = 200; 17; 217
    #   exit: A coach seats 24 people. 768 people travel. How many coaches are needed? 768 ÷ 24 = coaches are needed. 32 coa
    "Solve problems with division": [
        Q("5.NBT.B.6", "Use 900 ÷ 6 and 54 ÷ 6. Divide.", work=big("954 ÷ 6 = ", B(159)), wrong=[("150", "divided the hundreds only")]),
        Q("5.NBT.B.6", "Use 700 ÷ 7 and 28 ÷ 7. Divide.", work=big("728 ÷ 7 = ", B(104)), wrong=[("14", "left out the zero tens")]),
    ],
    # G5_Reason_from_known_facts (W05) codes: 5.NBT.B.5, 3.OA.B.5
    #   youdo: Use 7 × 6 = 42. I know: 7 × 6 = 42 70 × 6 = 7 × 600 = 0.7 × 6 = 420; 4,200; 4.2
    #   youdo: Use 9 × 4 = 36. I know: 9 × 4 = 36 360 ÷ 4 = 360 ÷ 9 = 90; 40
    #   exit: Use 8 × 9 = 72. 720 ÷ 9 = 720 ÷ 8 = 80; 90
    #   exit: The bar shows 85 × 5 = 425. Work out 85 × 6. 85 × 6 = 510
    "Reason from known facts": [
        Q("5.NBT.B.5", "Use 8 × 7 = 56. Fill in.", work=big("80 × 7 = ", B(560)) + big("8 × 700 = ", B("5,600")), wrong=[("5,600 and 560", "swapped the places")]),
        Q("5.NBT.B.5", "Use 6 × 9 = 54. Fill in.", work=big("60 × 9 = ", B(540)) + big("6 × 900 = ", B("5,400")), wrong=[("5,400 and 540", "swapped the places")]),
    ],
    # G5_Multiply_by_10_100_and_1000 (W07) codes: 5.NBT.A.2
    #   youdo: Follow the arrows. 5.7 × 10 = ? 5.7 × 10 = 57
    #   youdo: Which is equal to 3.6 × 100? Circle it. a) 36 b) 360 c) 3.600 d) 3,600 b) 360 (the digits move 2 places to the
    #   exit: Find 4.7 × 100. How many places do the digits move? 4.7 × 100 = The digits move places to the left. 470. 2 pla
    #   exit: Find 0.629 × 1,000. Do the digits change? 0.629 × 1,000 = Yes No 629. No: the same digits move 3 places to the
    "Multiply by 10, 100 and 1,000": [
        Q("5.NBT.A.2", "Multiply.", work=big("4.6 × 100 = ", B(460)), wrong=[("4.600", "wrote two zeros after the decimal")]),
        Q("5.NBT.A.2", "Multiply.", work=big("2.8 × 100 = ", B(280)), wrong=[("2.800", "wrote two zeros after the decimal")]),
    ],
    # G5_Divide_by_10_100_and_1000 (W07) codes: 5.NBT.A.2, 5.NBT.B.7
    #   youdo: Follow the arrows. 64 ÷ 10 = ? 64 ÷ 10 = 6.4
    #   youdo: Which is equal to 48 ÷ 100? Circle it. a) 4.8 b) 0.48 c) 0.048 d) 4,800 b) 0.48 (the digits move 2 places to t
    #   exit: Find 506 ÷ 100 and 2.4 ÷ 100. 506 ÷ 100 = 2.4 ÷ 100 = 5.06 and 0.024
    #   exit: Jo says: “63 ÷ 100 = 63.00.” Is Jo correct? Explain. Yes No No. 63 ÷ 100 = 0.63. Both digits move 2 places to 
    "Divide by 10, 100 and 1,000": [
        Q("5.NBT.A.2", "Divide.", work=big("57 ÷ 100 = ", B("0.57")), wrong=[("5.7", "divided by 10")]),
        Q("5.NBT.A.2", "Divide.", work=big("36 ÷ 100 = ", B("0.36")), wrong=[("3.6", "divided by 10")]),
    ],
    # G5_Common_factors (W09) codes: 4.OA.B.4, 6.NS.B.4
    #   youdo: Ring the common factors of 6 and 9. Common factors: and 1 and 3
    #   youdo: Sort into the Venn: 1, 2, 4, 5, 8, 10 8 only: 4, 8. Both: 1, 2. 10 only: 5, 10.
    #   exit: List all the factors of 24. 24: ____________________ 1, 2, 3, 4, 6, 8, 12, 24
    #   exit: What are the common factors of 24 and 30? 30: ____________________ Common: ____________________ 30: 1, 2, 3, 5
    "Common factors": [
        Q("4.OA.B.4", "Write the common factors of 8 and 12.", work=big(B(1), ", ", B(2), ", ", B(4)), wrong=[("2, 4", "missed 1")]),
        Q("4.OA.B.4", "Write the common factors of 9 and 15.", work=big(B(1), ", ", B(3)), wrong=[("3", "missed 1")]),
    ],
    # G5_Common_multiples (W10) codes: 4.OA.B.4, 6.NS.B.4
    #   youdo: Ring the common multiples of 2 and 3. Common multiples: and 6 and 12
    #   youdo: Is 36 a common multiple of 4 and 9? Yes No 4 × = 36   9 × = 36 Yes. 4 × 9 = 36 and 9 × 4 = 36.
    #   exit: Find the first three common multiples of 4 and 8. 4: ____________________ 8: ____________________ Common: 8, 1
    #   exit: Nia plays every 4 days. Kim plays every 6 days. They both play today. In how many days will they next play on 
    "Common multiples": [
        Q("4.OA.B.4", "Circle the common multiples of 3 and 4.", work=ch("8", "12", "18", "24", right=[1, 3]), wrong=[("8 or 18", "a multiple of only one number")]),
        Q("4.OA.B.4", "Circle the common multiples of 2 and 5.", work=ch("4", "10", "15", "20", right=[1, 3]), wrong=[("4 or 15", "a multiple of only one number")]),
    ],
    # G5_Mental_calculations_and_estimation (W10) codes: 5.OA.A.2, 4.NBT.A.3
    #   youdo: Partition to add. 25 + 48 20 + 40 =   5 + 8 = 25 + 48 = 60, 13, 73
    #   youdo: Round and adjust: QR 49 + QR 79 QR 50 + QR 80 = QR 49 + QR 79 = QR 130. QR 130 − QR 2 = QR 128.
    #   exit: Work out 57 + 35 in your head. Say your strategy. 57 + 35 = I used ______________________ 92 (e.g. 50 + 30 = 8
    #   exit: Estimate 790 − 210. ≈ − = ≈ 800 − 200 = 600
    "Mental calculations and estimation": [
        Q("4.NBT.A.3", "Round and adjust.", work=big("39 + 59 = 40 + 60 − 2 = ", B(98)), wrong=[("100", "did not adjust")]),
        Q("4.NBT.A.3", "Round and adjust.", work=big("68 + 29 = 70 + 30 − 3 = ", B(97)), wrong=[("100", "did not adjust")]),
    ],
    # G5_Rules_of_divisibility (W10) codes: 4.OA.B.4
    #   youdo: Circle all the numbers divisible by 5. 35 52 70 91 125 35, 70, 125
    #   youdo: Circle all the numbers divisible by 2. 46 73 108 251 990 46, 108, 990
    #   exit: Test 702 for 3, 6 and 9. Explain. ÷ 3? ÷ 6? ÷ 9? Yes to all. Digit sum 9 (÷3, ÷9); even and ÷3, so ÷6.
    #   exit: Circle True or False: every number ending in 4 is divisible by 4. True False False. 14 ends in 4 but 14 ÷ 4 = 
    "Rules of divisibility": [
        Q("4.OA.B.4", "Circle the numbers divisible by 5.", work=ch("45", "52", "80", "93", "115", right=[0, 2, 4]), wide=True, wrong=[("52", "looked at the first digit")]),
        Q("4.OA.B.4", "Circle the numbers divisible by 2.", work=ch("38", "61", "74", "105", "216", right=[0, 2, 4]), wide=True, wrong=[("61", "looked at the first digit")]),
    ],
    # G5_Primes_to_100 (W10) codes: 4.OA.B.4
    #   youdo: Circle all the prime numbers. 1 2 3 4 5 6 7 2, 3, 5, 7
    #   youdo: Circle all the prime numbers. 17 22 9 36 21 35 23 17, 23
    #   exit: Is 2 prime? Circle. Explain. Yes No 2 has factors: and . Yes. Its only factors are 1 and 2. It is the only eve
    #   exit: Write the prime factors of 30. Use a factor tree. 30 = × × 30 = 2 × 3 × 5
    "Primes to 100": [
        Q("4.OA.B.4", "Circle the prime numbers.", work=ch("21", "29", "33", "37", "39", right=[1, 3]), wide=True, wrong=[("21 or 39", "thought odd means prime")]),
        Q("4.OA.B.4", "Circle the prime numbers.", work=ch("41", "49", "51", "53", "57", right=[0, 3]), wide=True, wrong=[("49 or 51", "thought odd means prime")]),
    ],
    # G5_Solve_multi_step_problems (W11) codes: 4.OA.A.3
    #   youdo: There are 8 pencils in a pack. Ms Lee buys 5 packs. Ms Lee gives out 26 pencils. How many are left? 5 × 8 = − 
    #   youdo: A cinema has 9 rows of 12 seats. 85 people come. How many seats are empty? 9 × 12 = − 85 = seats 9 × 12 = 108 
    #   exit: There are 12 sweets in a bag. There are 16 bags. They eat 9 sweets. How many sweets are left? sweets 12 × 16 =
    #   exit: A school has 561 textbooks. 45 are given out. The rest go in boxes of 24. How many FULL boxes? full boxes 561 
    "Solve multi-step problems": [
        Q("4.OA.A.3", "Find how many pens are left.", work=frame("5 packs of 9 pens. 17 pens are given out.") + frame(B(28), " pens"), wrong=[("45", "did one step")]),
        Q("4.OA.A.3", "Find how many seats are empty.", work=frame("7 rows of 11 seats. 52 people sit down.") + frame(B(25), " seats"), wrong=[("77", "did one step")]),
    ],
    # G5_Order_of_operations (W11) codes: 5.OA.A.1
    #   youdo: Number the steps. Then work it out. 3 × 5 = 15, 4 + 15 = 19
    #   youdo: Number the steps. Then work it out. 17 − 8 = 9, 45 ÷ 9 = 5
    #   exit: Work it out: 25 + 9 × 13 9 × 13 = 117, 25 + 117 = 142
    #   exit: Draw brackets to make it correct: 5 + 5 × 5 = 50 (5 + 5) × 5 = 50
    "Order of operations": [
        Q("5.OA.A.1", "Work it out. Multiply or divide first.", work=big("5 + 4 × 6 = ", B(29)), wrong=[("54", "added first")]),
        Q("5.OA.A.1", "Work it out. Multiply or divide first.", work=big("30 − 18 ÷ 3 = ", B(24)), wrong=[("4", "subtracted first")]),
    ],
}
