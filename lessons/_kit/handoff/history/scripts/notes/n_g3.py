"""G3_Understand_improper_fractions. Words: improper fraction, numerator, denominator, whole, equal parts, shade.
Stem: There are ___ thirds in 1 whole, so there are ___ thirds in ___ wholes."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def FB(den, shaded, bars, **k):
    d = {"k": "fractionbar", "den": den, "shaded": shaded, "bars": bars}
    d.update(k)
    return d


def NL(to, den, **k):
    d = {"k": "numberline", "from": 0, "to": to, "den": den}
    d.update(k)
    return d


NOTES = {
    "prereq": [
        N("We count the thirds in 1 whole.",
          ["Touch each equal part.", "Count the parts: 1, 2, 3.", "Say: “There are 3 thirds in 1 whole.”"],
          [FB(3, 3, 1, labelParts=True), NL(1, 3)]),
        N("4 quarters out of 4 quarters. How many wholes?",
          ["Look at the denominator: 4 parts in 1 whole.", "Look at the numerator: 4 parts.", "All 4 parts make 1 whole."],
          [FB(4, 4, 1), NL(1, 4, marks=[1])]),
        N("We count in quarters.",
          ["Read 1/4, 2/4.", "The denominator stays 4.", "Count on the numerator: 3/4, 4/4."],
          [NL(1, 4, labels=[0, 0.25, 0.5], marks=[{"at": 0.75, "show": "?"}, {"at": 1, "show": "?"}], answers=["3/4", "4/4"]),
           FB(4, 2, 1)]),
    ],
    "ido": [
        N("The bars are cut into quarters. How many wholes?",
          ["Count the parts in 1 whole: 4.", "Count all the equal parts: 4, 8, 12.", "Write the improper fraction: 12/4.", "Count the wholes: 12/4 = 3 wholes."],
          [FB(4, 12, 3), NL(3, 4)]),
        N("Three fractions. All are 3 wholes.",
          ["Count the wholes in each row: 3.", "Count the parts in 1 whole: 3, 5, 10.", "Say: “9/3, 15/5 and 30/10 are all 3 wholes.”"],
          [FB(3, 9, 3, label="9/3"), FB(5, 15, 3, label="15/5"), FB(10, 30, 3, label="30/10")]),
        N("We find 5/4 on the double number line.",
          ["Count in quarters from 0.", "Stop at 4/4: 1 whole.", "Count on 1 more quarter: 5/4.", "Look up: 5/4 is 1 1/4."],
          [NL(2, 4, marks=[{"at": 1.25, "show": "?"}], answer="1 1/4"), FB(4, 5, 2)]),
    ],
    "wedo": [
        N("We count the thirds in 4 wholes.",
          ["Count the parts in 1 whole: 3.", "Count all the parts: 3, 6, 9, 12.", "Say the stem: “so there are 12 thirds in 4 wholes.”", "Write 12/3."],
          [FB(3, 12, 4), NL(4, 3)]),
        N("We write the improper fraction for each picture.",
          ["Count the parts in 1 whole: the denominator.", "Count all the shaded parts: the numerator.", "Halves: write 5/2.", "Quarters: write 9/4."],
          [FB(2, 5, 3, label="5/2"), FB(4, 9, 3, label="9/4")]),
        N("Jack says 7/6 is 2. Do you agree?",
          ["Find 6/6 on the number line: 1 whole.", "Count on 1 more sixth: 7/6.", "7/6 is 1 and 1/6, not 2.", "Circle Disagree."],
          [FB(6, 7, 2), NL(2, 6)]),
        N("Tiny says there are 2 improper fractions. Is Tiny right?",
          ["Read each fraction.", "Is the numerator the same as or greater than the denominator?", "Yes: it is an improper fraction.", "Count them: 3. Circle No."],
          [FB(4, 7, 2, label="7/4"), FB(5, 5, 1, label="5/5")]),
    ],
    "youdo": [
        N("We find the wholes for 4/4 and 8/4.",
          ["Count the bars that are full.", "4/4: 1 whole.", "8/4: 2 wholes."],
          [FB(4, 4, 1, label="4/4"), FB(4, 8, 2, label="8/4")]),
        N("We find the wholes for 12/2, 12/4 and 12/6.",
          ["Look at the denominator: the parts in 1 whole.", "Count in the denominator to 12.", "Write the wholes: 6, 3, 2."],
          [FB(2, 12, 6, label="12/2"), FB(4, 12, 3, label="12/4"), FB(6, 12, 2, label="12/6")]),
        N("We write the improper fraction for each picture.",
          ["Count the parts in 1 whole: the denominator.", "Count all the shaded parts: the numerator.", "Write 8/3 and 12/5."],
          [FB(3, 8, 3, label="8/3"), FB(5, 12, 3, label="12/5")]),
        N("We shade bars to show 5/3 and 8/5.",
          ["Look at the denominator: parts in 1 whole.", "Shade 1 whole bar first.", "Shade the rest in the next bar.", "Count the shaded parts: 5, then 8."],
          [FB(3, "?", 2, answer=5, label="5/3"), FB(5, "?", 2, answer=8, label="8/5")]),
        N("We fill the gaps on the number line in thirds.",
          ["Count in thirds from 0.", "The denominator is always 3.", "Write each missing fraction: 3/3, 4/3, 6/3, 9/3.", "Check: 3/3 is at 1 whole."],
          [NL(3, 3), FB(3, 9, 3)]),
        N("We find the wholes for 15/3, 15/5 and 20/10.",
          ["Look at the denominator: the parts in 1 whole.", "Count in the denominator to the numerator.", "Write the wholes: 5, 3, 2."],
          [FB(3, 15, 5, label="15/3"), FB(5, 15, 3, label="15/5"), FB(10, 20, 2, label="20/10")]),
        N("Dexter says 3 2/3. Kim says 11/3. Who is right?",
          ["Count all the thirds: 11/3.", "Count the full bars: 3 wholes.", "Count the thirds left: 2/3.", "Both are right: 11/3 = 3 2/3."],
          [FB(3, 11, 4), NL(4, 3)]),
        N("Which fractions are between 1 and 3?",
          ["Write 1 whole as sixths: 6/6.", "Write 3 wholes as sixths: 18/6.", "Find numerators between 6 and 18.", "Circle 13/6 and 17/6."],
          [NL(4, 6, marks=[1, 3]), FB(6, 18, 3)]),
    ],
    "exit": [
        N("We count the quarters in 3 wholes.",
          ["Count the parts in 1 whole: 4.", "Count all the quarters: 12.", "Write 12/4."],
          [FB(4, 12, 3), NL(3, 4)]),
        N("We find the improper fractions.",
          ["Read each fraction.", "Is the numerator the same as or greater than the denominator?", "Circle each improper fraction."],
          [FB(5, 5, 1, label="5/5"), FB(4, 7, 2, label="7/4")]),
    ],
}
