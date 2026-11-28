"""G5.OA.2 Algebra: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.OA.2"

BANK = {
    # G5_Evaluate_expressions_with_brackets (W11) codes: 5.OA.A.1
    #   youdo: Work it out. Write the value of each layer. ( ) = 8 · Answer 16
    #   youdo: Work from the inside out. ( ) = 5 · [ ] = 5 · Answer 20
    #   exit: Work from the inside out: [(8 + 2) × 3] − 4 ( ) = 10 · [ ] = 30 · Answer 26
    #   exit: Work from the inside out: {24 ÷ [2 × (1 + 2)]} + 5 ( ) = 3 · [ ] = 6 · { } = 4 · Answer 9
    "Evaluate expressions with parentheses, brackets and braces": [
        Q("5.OA.A.1", "Work it out. Start inside the parentheses.", work=big("3 × (6 + 2) = ", B(24)), calc=False, wrong=[("20", "multiplied first")]),
        Q("5.OA.A.1", "Work it out. Start inside the parentheses.", work=big("5 × (7 − 3) = ", B(20)), calc=False, wrong=[("32", "multiplied first")]),
        Q("5.OA.A.1", "Work it out from the inside out.", work=big("[2 + (8 − 3)] × 4 = ", B(28)), calc=False, wrong=[("22", "multiplied before the brackets")]),
        Q("5.OA.A.1", "Work it out from the inside out.", work=big("[10 − (2 + 3)] × 6 = ", B(30)), calc=False, wrong=[("50", "worked left to right")]),
    ],
    # G5_Write_and_interpret_numerical_expressions (W11) codes: 5.OA.A.2
    #   youdo: Write an expression: add 4 and 5, then multiply by 3. Expression: 3 × (4 + 5)
    #   youdo: Write an expression: subtract 2 from 9, then multiply by 6. Expression: 6 × (9 − 2)
    #   exit: Write an expression: add 9 and 6, then multiply by 5. Expression: 5 × (9 + 6)
    #   exit: Do not work it out. How does 2 × (3,456 + 128) compare with 3,456 + 128? It is times as large. 2 times as larg
    "Write and interpret numerical expressions (words to expressions, expressions to words)": [
        Q("5.OA.A.2", "Circle the expression: add 3 and 7, then multiply by 2.", work=ch("2 × (3 + 7)", "2 × 3 + 7", right=0), calc=False, wrong=[("2 × 3 + 7", "left out the parentheses")]),
        Q("5.OA.A.2", "Circle the expression: subtract 4 from 10, then multiply by 5.", work=ch("5 × 10 − 4", "5 × (10 − 4)", right=1), calc=False, wrong=[("5 × 10 − 4", "left out the parentheses")]),
        Q("5.OA.A.2", "Circle the words for 4 × (6 + 1).", work=ch("add 6 and 1, then multiply by 4", "multiply 4 by 6, then add 1", right=0), wide=True, calc=False, wrong=[("multiply 4 by 6, then add 1", "did not do the parentheses first")]),
        Q("5.OA.A.2", "Circle the words for (9 − 2) × 3.", work=ch("multiply 2 by 3, then subtract from 9", "subtract 2 from 9, then multiply by 3", right=1), wide=True, calc=False, wrong=[("multiply 2 by 3, then subtract from 9", "did not do the parentheses first")]),
    ],
    # G5_1_step_function_machines (W12) codes: 5.OA.A.2
    #   youdo: Find the output. 50 − 7 = 43
    #   youdo: Find the output. 50 ÷ 10 = 5
    #   exit: Find the output. Input 50, rule × 2. The output is 100
    #   exit: Find the input. Rule + 9, output 45. The input is 36 (45 − 9)
    "1-step function machines": [
        Q("5.OA.A.2", "Find the output.", work=big("36 → [× 3] → ", B(108)), calc=False, wrong=[("39", "added 3")]),
        Q("5.OA.A.2", "Find the output.", work=big("84 → [÷ 4] → ", B(21)), calc=False, wrong=[("80", "subtracted 4")]),
        Q("5.OA.A.2", "Find the output.", work=big("57 → [+ 18] → ", B(75)), calc=False, wrong=[("39", "subtracted")]),
        Q("5.OA.A.2", "Find the output.", work=big("92 → [− 27] → ", B(65)), calc=False, wrong=[("119", "added")]),
    ],
    # G5_2_step_function_machines (W12) codes: 5.OA.A.2
    #   youdo: Find the output. 10, then 12
    #   youdo: Find the output. 10, then 5
    #   exit: Find the output. Input 3, then × 5, then + 4. The output is 15, then 19
    #   exit: Find the input. × 5, then − 4, output 51. The input is 51 + 4 = 55, 55 ÷ 5 = 11. The input is 11.
    "2-step function machines": [
        Q("5.OA.A.2", "Find the output.", work=big("7 → [× 4] → [+ 5] → ", B(33)), calc=False, wrong=[("63", "added first")]),
        Q("5.OA.A.2", "Find the output.", work=big("40 → [÷ 5] → [− 3] → ", B(5)), calc=False, wrong=[("37", "did only the second step")]),
        Q("5.OA.A.2", "Find the input.", work=big(B(5), " → [× 3] → [+ 4] → 19"), calc=False, wrong=[("61", "did the steps forward")]),
        Q("5.OA.A.2", "Find the input.", work=big(B(6), " → [× 2] → [− 1] → 11"), calc=False, wrong=[("21", "did the steps forward")]),
    ],
    # G5_Generate_two_sequences (W13) codes: 5.OA.B.3
    #   youdo: Start at 0. The rule is Add 5. Write the next terms. 15, 20
    #   youdo: Both start at 0. Fill in both patterns. Each B term is times the A term. 0, 4, 8, 12, 16 · 0, 12, 24, 36, 48 ·
    #   exit: Add 4 and Add 8. Both start at 0. Write the first 4 terms of each. 0, 4, 8, 12 · 0, 8, 16, 24
    #   exit: Each Add 8 term is ___ times the Add 4 term. times 2 times
    "Generate two sequences using two different rules": [
        Q("5.OA.B.3", "Start at 0. Add 3 each time.", work=big("0, 3, 6, ", B(9), ", ", B(12)), calc=False, wrong=[("7, 8", "added 1")]),
        Q("5.OA.B.3", "Start at 0. Add 6 each time.", work=big("0, 6, 12, ", B(18), ", ", B(24)), calc=False, wrong=[("13, 14", "added 1")]),
        Q("5.OA.B.3", "Fill in.", work=frame("A (add 2): 0, 2, 4, 6") + frame("B (add 6): 0, 6, 12, 18") + frame("Each B term is ", B(3), " times the A term."), calc=False, wrong=[("4", "found the difference of the rules")]),
        Q("5.OA.B.3", "Fill in.", work=frame("A (add 5): 0, 5, 10, 15") + frame("B (add 10): 0, 10, 20, 30") + frame("Each B term is ", B(2), " times the A term."), calc=False, wrong=[("5", "found the difference of the rules")]),
    ],
    # G5_Form_ordered_pairs (W13) codes: 5.OA.B.3
    #   youdo: Make an ordered pair from each column. (0, 0), (1, 3), (2, 6), (3, 9)
    #   youdo: Plot the pairs. Join them. (0, 0), (3, 2), (6, 4), (9, 6) make a straight line.
    #   exit: x: Add 2 from 0 gives 0, 2, 4, 6. y: Add 6 from 0 gives 0, 6, 12, 18. Write the ordered pairs. (0, 0), (2, 6),
    #   exit: Look at the pairs. Complete the sentence. Each y is times x. 3 times
    "Form ordered pairs from corresponding terms": [
        Q("5.OA.B.3", "Write the ordered pair from the last column.", svg=table_svg([["A", "0", "1", "2"], ["B", "0", "4", "8"]], cw=80), work=big("(", B(2), ", ", B(8), ")"), accept=["(2, 8)", "(2,8)"], calc=False, wrong=[("(8, 2)", "swapped the terms")]),
        Q("5.OA.B.3", "Write the ordered pair from the last column.", svg=table_svg([["A", "0", "1", "2"], ["B", "0", "5", "10"]], cw=80), work=big("(", B(2), ", ", B(10), ")"), accept=["(2, 10)", "(2,10)"], calc=False, wrong=[("(10, 2)", "swapped the terms")]),
        Q("5.OA.B.3", "Write the missing term.", work=big("(0, 0), (1, 3), (2, 6), (3, ", B(9), ")"), calc=False, wrong=[("7", "added 1")]),
        Q("5.OA.B.3", "Write the missing term.", work=big("(0, 0), (1, 4), (2, 8), (3, ", B(12), ")"), calc=False, wrong=[("9", "added 1")]),
    ],
}
