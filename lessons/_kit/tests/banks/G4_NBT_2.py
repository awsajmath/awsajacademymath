"""G4.NBT.2 Addition and Subtraction: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.NBT.2"

BANK = {
    # G4_Mental_strategies (W03) codes: 4.NBT.B.4, 3.NBT.A.2
    #   youdo: Find 3,425 + 2,316. Use the column method. 5,741
    #   youdo: 6 + 3 = 9. Complete. 600 + 300 = 6,000 + 3,000 = 900. 9,000.
    #   exit: Use 7 + 3 = 10. Find the sum. 70,000 + 30,000 = 100,000
    #   exit: Find 3,724 − 999. Round and adjust. 3,724 − 1,000 = + 1 = 2,724. 2,725.
    "Mental strategies": [
        Q("4.NBT.B.4", "Find the sum.", work=big("80,000 + 20,000 = ", B("100,000")), wrong=[("10,000", "added the digits only")]),
        Q("4.NBT.B.4", "Find the sum.", work=big("40,000 + 60,000 = ", B("100,000")), wrong=[("10,000", "added the digits only")]),
        Q("4.NBT.B.4", "Find 5,316 − 999. Round and adjust.", work=big("5,316 − 1,000 + 1 = ", B("4,317")), wrong=[("4,315", "took away 1 instead of adding it")]),
        Q("4.NBT.B.4", "Find 6,482 − 999. Round and adjust.", work=big("6,482 − 1,000 + 1 = ", B("5,483")), wrong=[("5,481", "took away 1 instead of adding it")]),
    ],
    # G4_Add_whole_numbers_more_than_four_digits (W04) codes: 4.NBT.B.4
    #   youdo: Add. Use the columns. 68,647
    #   youdo: Add. Is there an exchange? 57,785
    #   exit: Add. Use the columns. 36,813
    #   exit: Add. Use the column method. 54,937 + 23,592 = 78,529
    "Add whole numbers with more than four digits": [
        Q("4.NBT.B.4", "Add.", work=big("45,316 + 23,472 = ", B("68,788")), wrong=[("68,778", "added a column wrong")]),
        Q("4.NBT.B.4", "Add.", work=big("32,145 + 41,623 = ", B("73,768")), wrong=[("73,758", "added a column wrong")]),
        Q("4.NBT.B.4", "Add.", work=big("37,658 + 24,579 = ", B("62,237")), wrong=[("51,127", "did not carry the exchanges")]),
        Q("4.NBT.B.4", "Add.", work=big("46,385 + 28,947 = ", B("75,332")), wrong=[("64,222", "did not carry the exchanges")]),
    ],
    # G4_Subtract_whole_numbers_more_than_four_digits (W04) codes: 4.NBT.B.4
    #   youdo: Subtract. Use the columns. 35,211
    #   youdo: Subtract. Is there an exchange? 27,808
    #   exit: Subtract. Use the columns. 34,148
    #   exit: Subtract. Use the column method. 10,000 − 3,456 = 6,544
    "Subtract whole numbers with more than four digits": [
        Q("4.NBT.B.4", "Subtract.", work=big("78,964 − 35,431 = ", B("43,533")), wrong=[("43,535", "subtracted a column wrong")]),
        Q("4.NBT.B.4", "Subtract.", work=big("69,857 − 24,315 = ", B("45,542")), wrong=[("45,552", "subtracted a column wrong")]),
        Q("4.NBT.B.4", "Subtract.", work=big("52,304 − 17,568 = ", B("34,736")), wrong=[("45,264", "took the smaller digit from the bigger one")]),
        Q("4.NBT.B.4", "Subtract.", work=big("60,000 − 4,725 = ", B("55,275")), wrong=[("64,725", "did not exchange across the zeros")]),
    ],
    # G4_Round_to_check_answers (W04) codes: 4.NBT.A.3, 4.NBT.B.4
    #   youdo: Estimate 3,912 + 2,104. Round to the nearest 1,000. 3,912 → 2,104 → Estimate: 4,000 + 2,000 = 6,000
    #   youdo: Estimate 8,207 − 2,950. Round to the nearest 1,000. 8,207 → 2,950 → Estimate: 8,000 − 3,000 = 5,000
    #   exit: Estimate 6,789 + 2,870. Round to the nearest 1,000. The actual answer is 9,659. Is it reasonable? + = Yes No 7
    #   exit: Mo says 5,312 + 3,875 = 4,187. Estimate. Circle Yes or No. + = Yes No 5,000 + 4,000 = 9,000. No. (Actual 9,187
    "Round to check answers": [
        Q("4.NBT.A.3", "Estimate 4,872 + 3,109. Round to the nearest 1,000.", work=big(B("5,000"), " + ", B("3,000"), " = ", B("8,000")), wrong=[("4,000 + 3,000", "rounded 4,872 down")]),
        Q("4.NBT.A.3", "Estimate 6,215 + 2,784. Round to the nearest 1,000.", work=big(B("6,000"), " + ", B("3,000"), " = ", B("9,000")), wrong=[("6,000 + 2,000", "rounded 2,784 down")]),
        Q("4.NBT.A.3", "Estimate 7,684 − 3,215. Round to the nearest 1,000.", work=big(B("8,000"), " − ", B("3,000"), " = ", B("5,000")), wrong=[("7,000 − 3,000", "rounded 7,684 down")]),
        Q("4.NBT.A.3", "Estimate 9,132 − 4,860. Round to the nearest 1,000.", work=big(B("9,000"), " − ", B("5,000"), " = ", B("4,000")), wrong=[("9,000 − 4,000", "rounded 4,860 down")]),
    ],
    # G4_Inverse_operations_add_sub (W04) codes: 4.NBT.B.4
    #   youdo: 4,096 − 2,356 = 1,740. Circle the addition that checks it. 4,096 + 2,356 1,740 + 2,356 4,096 + 1,740 1,740 + 2
    #   youdo: Complete the fact family. 1,800 + 1,200 = 3,000 − 1,200 = 3,000 · 1,800
    #   exit: 1,346 + 2,518 = 3,864. Write a subtraction that checks it. 3,864 − = 3,864 − 2,518 = 1,346 (or 3,864 − 1,346 =
    #   exit: Find the missing part. 10,735
    "Inverse operations (addition and subtraction)": [
        Q("4.NBT.B.4", "Find the missing number.", work=big(B("4,415"), " + 2,415 = 6,830"), wrong=[("9,245", "added instead of subtracting")]),
        Q("4.NBT.B.4", "Find the missing number.", work=big(B("4,775"), " + 3,276 = 8,051"), wrong=[("11,327", "added instead of subtracting")]),
        Q("4.NBT.B.4", "Fill in the addition that checks it.", work=big("5,284 − 1,936 = 3,348") + big("3,348 + ", B("1,936"), " = 5,284"), wrong=[("5,284", "copied the total")]),
        Q("4.NBT.B.4", "Fill in the addition that checks it.", work=big("7,105 − 2,468 = 4,637") + big("4,637 + ", B("2,468"), " = 7,105"), wrong=[("7,105", "copied the total")]),
    ],
    # G4_Multi_step_addition_and_subtraction_problems (W05) codes: 4.NBT.B.4, 4.OA.A.3
    #   youdo: A book has 123 pages. Sara reads 38 pages on Monday and 44 pages on Tuesday. Find the pages left. Pages read =
    #   youdo: Ali has 250 stickers. Ben has 75 more stickers than Ali. Find the stickers altogether. Ben = Altogether = Ben 
    #   exit: Huda runs 45 laps on Monday. On Tuesday Huda runs 8 laps more. Find the laps altogether. Tuesday = Altogether 
    #   exit: Two numbers have a total of 3,500. One number is 900. Find the difference between the numbers. Other number = 
    "Multi-step addition and subtraction problems": [
        Q("4.OA.A.3", "Find the pages left.", work=frame("A book has 240 pages. Omar reads 65, then 87.") + frame(B(88), " pages"), wrong=[("175", "did one step")]),
        Q("4.OA.A.3", "Find the laps left.", work=frame("Lina must swim 150 laps. She swims 48, then 56.") + frame(B(46), " laps"), wrong=[("102", "did one step")]),
        Q("4.OA.A.3", "Find how many stamps they have altogether.", work=frame("Amal has 320 stamps. Noor has 85 more than Amal.") + frame(B(725), " stamps"), wrong=[("405", "found Noor only")]),
        Q("4.OA.A.3", "Find how many cards they have altogether.", work=frame("Ali has 460 cards. Sam has 70 more than Ali.") + frame(B(990), " cards"), wrong=[("530", "found Sam only")]),
    ],
    # G4_Compare_calculations (W05) codes: 4.NBT.B.4
    #   youdo: Write or =. 345 + 120 345 + 150 <
    #   youdo: Write or =. 72 + 19 19 + 72 =
    #   exit: Write or =. 4,560 − 917 4,560 − 1,380 >
    #   exit: Which answer is greater? Circle. 872 + 316 872 + 416 872 + 416
    "Compare calculations": [
        Q("4.NBT.B.4", "Write &lt;, &gt; or =.", work=big("538 + 240 ", BS("&lt;"), " 538 + 290"), wrong=[("&gt;", "did not compare the parts")]),
        Q("4.NBT.B.4", "Write &lt;, &gt; or =.", work=big("6,250 − 815 ", BS("&gt;"), " 6,250 − 1,140"), wrong=[("&lt;", "thought taking away more leaves more")]),
        Q("4.NBT.B.4", "Write &lt;, &gt; or =.", work=big("64 + 27 ", BS("="), " 27 + 64"), wrong=[("&gt;", "did not see the same numbers")]),
        Q("4.NBT.B.4", "Write &lt;, &gt; or =.", work=big("315 + 486 ", BS("="), " 486 + 315"), wrong=[("&lt;", "did not see the same numbers")]),
    ],
    # G4_Find_missing_numbers (W10) codes: 4.OA.A.3
    #   youdo: 36 + 45 = 35 + □ 36 + 45 = 35 + 46
    #   youdo: 53 + 28 = 50 + □ 53 + 28 = 50 + 31
    #   exit: 536 + 275 = 540 + □ 536 + 275 = 540 + 271 (+4 to the first number, so −4 from the second).
    #   exit: 3,000 − 513 = 2,999 − □ 3,000 − 513 = 2,999 − 512 (−1 from both numbers).
    "Find missing numbers": [
        Q("4.OA.A.3", "Find the missing number.", work=big("47 + 38 = 50 + ", B(35)), wrong=[("41", "added 3 to both numbers")]),
        Q("4.OA.A.3", "Find the missing number.", work=big("264 + 129 = 260 + ", B(133)), wrong=[("125", "took 4 from both numbers")]),
        Q("4.OA.A.3", "Find the missing number.", work=big("4,000 − 627 = 3,999 − ", B(626)), wrong=[("628", "added 1 to the second number")]),
        Q("4.OA.A.3", "Find the missing number.", work=big("5,000 − 348 = 4,999 − ", B(347)), wrong=[("349", "added 1 to the second number")]),
    ],
}
