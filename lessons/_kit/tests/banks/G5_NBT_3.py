"""G5.NBT.3 Decimals: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.NBT.3"

BANK = {
    # G5_Place_value_within_1 (W05) codes: 5.NBT.A.1, 5.NBT.A.3
    #   youdo: Write the number. The number is . 0.257
    #   youdo: Write the number. The number is . 0.704
    #   exit: Write the number. The number is . 0.463
    #   exit: Partition 0.573. 0.573 = + + 0.5 + 0.07 + 0.003
    "Place value within 1": [
        Q("5.NBT.A.1", "Write the number.", work=frame("3 tenths, 6 hundredths, 2 thousandths = ", B("0.362")), wrong=[("362", "wrote the digits as a whole number")]),
        Q("5.NBT.A.1", "Write the number.", work=frame("5 tenths, 0 hundredths, 9 thousandths = ", B("0.509")), wrong=[("0.59", "left out the zero hundredths")]),
    ],
    # G5_Place_value_integers_and_decimals (W05) codes: 5.NBT.A.1, 5.NBT.A.3
    #   youdo: Complete the sentences. tens, ones, tenths, hundredths, thousandths The number is . 1, 4, 0, 6, 2. 14.062.
    #   youdo: Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths. 50.38
    #   exit: Write the value of the 3 in each number. 3.041: 70.36: 0.003: 3; 0.3; 0.003
    #   exit: Write the number: 6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths. 61.059
    "Place value - integers and decimals": [
        Q("5.NBT.A.3", "Write the number.", work=frame("4 tens, 7 ones, 2 tenths, 5 hundredths = ", B("47.25")), wrong=[("4,725", "left out the decimal point")]),
        Q("5.NBT.A.3", "Write the number.", work=frame("6 tens, 0 ones, 8 tenths, 3 hundredths = ", B("60.83")), wrong=[("6.83", "left out the zero ones")]),
    ],
    # G5_Compare_digit_values (W06) codes: 5.NBT.A.1
    #   youdo: Write the value of each 5. tens: ones: 50 · 5
    #   youdo: Complete. 10 × 40 = 400
    #   exit: Which number has an 8 worth 1/10 of the 8 in 157.82? Circle it. a) 82.4 b) 3.08 c) 618.5 d) 0.8 b) 3.08 (0.08 
    #   exit: Compare the 4 in the ones place and the 4 in the tenths place. 4 = × 0.4 10 (4 is 10 times 0.4)
    "Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left": [
        Q("5.NBT.A.1", "Fill in.", work=big("10 × 0.06 = ", B("0.6")), wrong=[("0.006", "moved the wrong way")]),
        Q("5.NBT.A.1", "Fill in.", work=big("10 × 0.008 = ", B("0.08")), wrong=[("0.0008", "moved the wrong way")]),
    ],
    # G5_Read_write_decimals_thousandths (W06) codes: 5.NBT.A.3.A
    #   youdo: Circle the word form of 0.7. 7 tenths 7 hundredths 7 tenths
    #   youdo: Write 0.25 in expanded form. 0.25 = + 0.2 + 0.05
    #   exit: Write 5.093 in expanded form with fractions. 5 × 1 + × 1/100 + × 1/1,000 5 × 1 + 9 × 1/100 + 3 × 1/1,000 (0 te
    #   exit: Complete the expanded form of 2.375. 2.375 = 2 × 1 + × 1/10 + × 1/100 + × 1/1000 3, 7, 5 (2 × 1 + 3 × 1/10 + 7
    "Read and write decimals to thousandths in word form and expanded form": [
        Q("5.NBT.A.3.a", "Write in expanded form.", work=big("0.47 = ", B("0.4"), " + ", B("0.07")), wrong=[("4 + 7", "wrote the digits, not their values")]),
        Q("5.NBT.A.3.a", "Write in expanded form.", work=big("0.83 = ", B("0.8"), " + ", B("0.03")), wrong=[("8 + 3", "wrote the digits, not their values")]),
    ],
    # G5_Round_decimals (W06) codes: 5.NBT.A.4
    #   youdo: Round 3.3 to the nearest whole number. 3
    #   youdo: Round 5.63 to the nearest tenth. 5.6
    #   exit: Round 6.84. nearest whole number: nearest tenth: 7; 6.8
    #   exit: Round 22.745 to the nearest hundredth. 22.745 rounds to 22.75
    "Round decimals": [
        Q("5.NBT.A.4", "Round 6.48 to the nearest tenth.", work=frame(B("6.5")), wrong=[("6.4", "rounded down")]),
        Q("5.NBT.A.4", "Round 3.72 to the nearest tenth.", work=frame(B("3.7")), wrong=[("3.8", "rounded up")]),
    ],
    # G5_Add_and_subtract_decimals (W07) codes: 5.NBT.B.7
    #   youdo: Use the place value chart. 12.35 + 4.12 = ? 12.35 + 4.12 = 16.47
    #   youdo: Use the place value chart. 18.62 − 4.31 = ? 18.62 − 4.31 = 14.31
    #   exit: 12.25 + 3.09 = 15.34
    #   exit: Find 12.25 − 3.09. Where did you exchange? 12.25 − 3.09 = 9.16. Exchange 1 tenth for 10 hundredths (5 − 9) and
    "Add and subtract decimals": [
        Q("5.NBT.B.7", "Add.", work=big("23.46 + 5.31 = ", B("28.77")), wrong=[("23.99", "lined up the last digits")]),
        Q("5.NBT.B.7", "Add.", work=big("14.27 + 3.62 = ", B("17.89")), wrong=[("14.63", "lined up the last digits")]),
    ],
    # G5_Multiply_by_10_100_and_1000 (W07) codes: 5.NBT.A.2
    #   youdo: Follow the arrows. 5.7 × 10 = ? 5.7 × 10 = 57
    #   youdo: Which is equal to 3.6 × 100? Circle it. a) 36 b) 360 c) 3.600 d) 3,600 b) 360 (the digits move 2 places to the
    #   exit: Find 4.7 × 100. How many places do the digits move? 4.7 × 100 = The digits move places to the left. 470. 2 pla
    #   exit: Find 0.629 × 1,000. Do the digits change? 0.629 × 1,000 = Yes No 629. No: the same digits move 3 places to the
    "Multiply by 10, 100 and 1,000": [
        Q("5.NBT.A.2", "Multiply.", work=big("0.38 × 100 = ", B(38)), wrong=[("3.8", "multiplied by 10")]),
        Q("5.NBT.A.2", "Multiply.", work=big("0.65 × 100 = ", B(65)), wrong=[("6.5", "multiplied by 10")]),
    ],
    # G5_Divide_by_10_100_and_1000 (W07) codes: 5.NBT.A.2, 5.NBT.B.7
    #   youdo: Follow the arrows. 64 ÷ 10 = ? 64 ÷ 10 = 6.4
    #   youdo: Which is equal to 48 ÷ 100? Circle it. a) 4.8 b) 0.48 c) 0.048 d) 4,800 b) 0.48 (the digits move 2 places to t
    #   exit: Find 506 ÷ 100 and 2.4 ÷ 100. 506 ÷ 100 = 2.4 ÷ 100 = 5.06 and 0.024
    #   exit: Jo says: “63 ÷ 100 = 63.00.” Is Jo correct? Explain. Yes No No. 63 ÷ 100 = 0.63. Both digits move 2 places to 
    "Divide by 10, 100 and 1,000": [
        Q("5.NBT.A.2", "Divide.", work=big("9.2 ÷ 10 = ", B("0.92")), wrong=[("92", "multiplied")]),
        Q("5.NBT.A.2", "Divide.", work=big("4.5 ÷ 10 = ", B("0.45")), wrong=[("45", "multiplied")]),
    ],
    # G5_Powers_of_10_with_exponents (W07) codes: 5.NBT.A.2
    #   youdo: Which is equal to 10³? Circle it. a) 30 b) 100 c) 1,000 d) 10,000 c) 1,000 (10 × 10 × 10)
    #   youdo: Follow the arrows. 3.4 × 10² = ? 3.4 × 10² = 340
    #   exit: Find 6.3 × 10². 6.3 × 10² = 630
    #   exit: Find 45 ÷ 10³. How many places did the digits move? Which way? 45 ÷ 10³ = The digits moved places to the . 0.0
    "Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern": [
        Q("5.NBT.A.2", "Multiply.", work=big("2.7 × " + sup(10, 2) + " = ", B(270)), wrong=[("27", "multiplied by 10")]),
        Q("5.NBT.A.2", "Multiply.", work=big("5.3 × " + sup(10, 3) + " = ", B("5,300")), wrong=[("530", "multiplied by 100")]),
    ],
    # G5_Multiply_decimals_by_integers (W08) codes: 5.NBT.B.7
    #   youdo: Use the counters. Work out 0.7 × 2. 0.7 × 2 = 1.4
    #   youdo: Use the counters. Work out 3.2 × 3. 3.2 × 3 = 9.6
    #   exit: Use the column method. Work out 4.3 × 4. 4.3 × 4 = 17.2
    #   exit: 5 × 3 = 15. Use it to work out 0.5 × 3 and 0.05 × 3. 0.5 × 3 = 0.05 × 3 = 1.5 and 0.15
    "Multiply decimals by integers": [
        Q("5.NBT.B.7", "Multiply.", work=big("0.8 × 3 = ", B("2.4")), wrong=[("0.24", "put the point in the wrong place")]),
        Q("5.NBT.B.7", "Multiply.", work=big("2.3 × 4 = ", B("9.2")), wrong=[("8.12", "multiplied each part without exchanging")]),
    ],
    # G5_Multiply_decimals_by_decimals (W08) codes: 5.NBT.B.7
    #   youdo: Circle True or False. 0.3 × 0.3 = 0.9 True False 0.1 × 0.1 = 0.01 True False 0.5 × 0.4 = 0.2 True False False 
    #   youdo: Use the grid. 0.2 × 0.3 = ? 0.2 × 0.3 = 0.06
    #   exit: Find 0.6 × 0.3. Use a fact. 6 × 3 = 0.6 × 0.3 = 0.18
    #   exit: Work out 1.4 × 0.2. 14 × 2 = 1.4 × 0.2 = 28. 0.28.
    "Multiply decimals by decimals": [
        Q("5.NBT.B.7", "Multiply.", work=big("0.4 × 0.2 = ", B("0.08")), wrong=[("0.8", "counted one decimal place")]),
        Q("5.NBT.B.7", "Multiply.", work=big("0.3 × 0.5 = ", B("0.15")), wrong=[("1.5", "counted one decimal place")]),
    ],
    # G5_Divide_decimals_by_integers (W08) codes: 5.NBT.B.7
    #   youdo: Share the counters into 3 equal groups. 3.9 ÷ 3 = ? 3.9 ÷ 3 = 1.3
    #   youdo: Circle True or False. 5.4 ÷ 6 = 0.9 True False 0.72 ÷ 9 = 0.8 True False 3.6 ÷ 4 = 0.9 True False True (54 ÷ 6
    #   exit: Work out 7.32 ÷ 3 using short division. 7.32 ÷ 3 = 2.44
    #   exit: 8.24 ÷ 4 = 2.06. What is 82.4 ÷ 4? How do you know? 82.4 ÷ 4 = 20.6. 82.4 is 10 times bigger than 8.24, so the
    "Divide decimals by integers": [
        Q("5.NBT.B.7", "Divide.", work=big("4.8 ÷ 4 = ", B("1.2")), wrong=[("12", "left out the point")]),
        Q("5.NBT.B.7", "Divide.", work=big("6.3 ÷ 3 = ", B("2.1")), wrong=[("21", "left out the point")]),
    ],
    # G5_Divide_by_a_decimal (W08) codes: 5.NBT.B.7
    #   youdo: How many 0.5s are in 1? 1 ÷ 0.5 = ? 1 ÷ 0.5 = 2
    #   youdo: How many 0.2s are in 0.8? 0.8 ÷ 0.2 = ? 0.8 ÷ 0.2 = 4
    #   exit: Work out 2.4 ÷ 0.3. ÷ = 24 ÷ 3 = 8
    #   exit: How many 0.2s are in 0.6? Draw or explain. 0.6 ÷ 0.2 = 3 (6 tenths ÷ 2 tenths = 3)
    "Divide by a decimal": [
        Q("5.NBT.B.7", "How many 0.5s are in 3?", work=big("3 ÷ 0.5 = ", B(6)), wrong=[("1.5", "halved")]),
        Q("5.NBT.B.7", "How many 0.3s are in 1.2?", work=big("1.2 ÷ 0.3 = ", B(4)), wrong=[("0.4", "divided the digits only")]),
    ],
    # G5_Multiply_and_divide_decimals_in_context (W09) codes: 5.NBT.B.7
    #   youdo: A cake has a mass of 0.3 kg. What is the mass of 6 cakes? 0.3 × 6 = kg 1.8 kg
    #   youdo: Circle True or False for each one. 0.12 × 9 = 1.08   True False 9.6 ÷ 4 = 2.4   True False 0.7 × 8 = 0.56   Tr
    #   exit: 7 rods have a total length of 0.84 m. How long is one rod? ÷ = m 0.84 ÷ 7 = 0.12 m
    #   exit: A bottle of milk costs QR 1.09. How much do 5 bottles cost? × = QR QR 1.09 × 5 = QR 5.45
    "Multiply and divide decimals in context": [
        Q("5.NBT.B.7", "Find the mass of 4 bags.", work=frame("1 bag has a mass of 0.6 kg.") + frame(B("2.4"), " kg"), accept=["2.4 kg"], wrong=[("0.24", "put the point in the wrong place")]),
        Q("5.NBT.B.7", "Find how much 5 jars hold.", work=frame("1 jar holds 0.7 L.") + frame(B("3.5"), " L"), accept=["3.5 L"], wrong=[("0.35", "put the point in the wrong place")]),
    ],
}
