"""G3 · Efficient subtraction.
Sources: WRM Y4 Autumn Block 2 Step 8 teaching slides (3,008 − 2,990 in columns: many exchanges; the same on a number
line, count on + 10, + 8; cubes: 6 − 4 = 5 − 3 = 4 − 2; 700 − 348 as 699 − 348 then + 1, and as 699 − 347; 5,900 − 1,652
as 5,899 − 1,651), the worksheet (704 − 696 two ways, count on, Rosie's and Amir's methods for 700 − 348 and
6,000 − 2,145, column subtractions from round numbers, the theme park lights, Eva's 7,385 − 1,999, mental subtractions),
TA pre-teach and its Guide D. Simplified for SPED/ELL to 2 strategies: numbers close together, count on on a number line
(jumps); a round number or a number near one, change both numbers by the same amount (the difference stays the same)."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import guide, finish5, warm_note
from defs._wk14g3 import Q, frame, learn_note2
from defs._b013 import fbar
from defs._b019 import colsub, jumps, CMS, NLJ

NL = lambda a, b, mid: NLJ(a, b, [[a, mid, f"+{mid - a}"], [mid, b, f"+{b - mid}"]])
BAL = lambda l, r: {"k": "balance", "left": l, "right": r}

L = dict(
    id="G3_Efficient_subtraction", warm_h=30, check_h=48,
    tools=["numberline", "columnmethod", "balance", "cube"],
    grade="Grade 3",
    title="Efficient subtraction",
    ican="I can choose a quick way to subtract. I look at the numbers first.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 8",
    student_intro="In this lesson we will look at the numbers first. We will choose a quick way to subtract.",
    warm4=[
        dict(q='<p class="big">9 × 3 =</p>', a="27", slide="9 × 3 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the time.<div class="vis">{svg.clock(6, 30, r=62)}</div>' + frame(f'{BOX} : {BOX}'), a="6:30",
             slide="Write the time: ___ : ___", strand="Time", when="last term", calc=False),
        dict(q=f'Write the fraction that is shaded.<div class="vis">{fbar(3, 8, 1, uw=240, h=50)}</div>' + frame(f'{BOX} eighths'),
             a="3 eighths (3/8)", slide="Write the fraction that is shaded: ___ eighths", strand="Fractions", when="last month", calc=False),
        dict(q='Complete.' + frame(f'2 m = {BOX} cm'), a="200 cm", slide="2 m = ___ cm", strand="Length", when="last term", calc=False),
    ],
    prereq=[
        dict(q='<p class="big">700 − 348 =</p>', a="352", slide="700 − 348 = ___", calc=True),
        dict(q=f'Count on from 2,990 to 3,000.<div class="vis">{jumps([2990, 3000], [None], W=420)}</div>', a="+ 10",
             slide="Count on from 2,990 to 3,000. How far?"),
        dict(q='Complete. 1,999 is 1 less than ___.' + frame(f'{BOX}'), a="2,000", slide="1,999 is 1 less than ___"),
    ],
    intro=dict(
        vocab=[("difference", "how far apart two numbers are: we subtract"), ("efficient", "quick and simple"),
               ("adjust", "change both numbers by the same amount")],
        svg=jumps([4995, 5000, 5003], ["+ 5", "+ 3"], W=560),
        rule="Look at the numbers first. Close numbers: count on. Near a round number: change both numbers the same. The difference stays the same.",
        stem="The numbers are close, so I will count on. The difference is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 3,008 − 2,990. Count on.", svg=jumps([2990, 3000, 3008], ["+ 10", "+ 8"], W=640),
             work=frame(f'3,008 − 2,990 = {BOX}'), a="18 (+ 10 to 3,000, then + 8). In columns it needs 3 exchanges."),
        dict(prompt="Find 700 − 348. Subtract 1 from both numbers.", svg=colsub("699", "347"),
             work=frame(f'{BOX}'), a="699 − 347 = 352, so 700 − 348 = 352. No exchanges."),
    ],
    wedo=[
        dict(prompt="Find 902 − 897. Count on.", svg=jumps([897, 900, 902], [None, None], W=400), work=frame(f'{BOX}'), a="5 (+ 3, + 2)"),
        dict(prompt="Find 2,027 − 1,999. Count on.", svg=jumps([1999, 2000, 2027], [None, None], W=400), work=frame(f'{BOX}'),
             a="28 (+ 1, + 27)"),
        dict(prompt="Find 500 − 341. Subtract 1 from both numbers.", calc=False, work=frame(f'499 − 340 = {BOX}') + frame(f'500 − 341 = {BOX}'),
             a="159 and 159: the difference stays the same"),
        dict(prompt="Eva says, “7,385 − 1,999 = 5,386.” Is Eva correct?", svg=svg.speech("Eva", "7,385 − 2,000 = 5,385. Then I add 1.", w=300),
             work=choices(["Yes", "No"]), a="Yes. 1,999 is 1 less than 2,000, so add 1 back: 5,386."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1,902 − 1,894. Count on.", svg=jumps([1894, 1900, 1902], [None, None], W=400), work=frame(f'{BOX}'), a="8 (+ 6, + 2)"),
        dict(stars=1, prompt="Find 5,005 − 4,990. Count on.", svg=jumps([4990, 5000, 5005], [None, None], W=400), work=frame(f'{BOX}'), a="15 (+ 10, + 5)"),
        dict(stars=1, prompt="Find 1,000 − 729. Subtract 1 from both numbers.", calc=False, work=frame(f'999 − 728 = {BOX}'), a="271"),
        dict(stars=2, prompt="Find QR 3,000 − QR 2,782. Subtract 1 from both numbers.", calc=False, work=frame(f'2,999 − 2,781 = {BOX}'),
             a="QR 2,999 − QR 2,781 = QR 218"),
        dict(stars=2, prompt="Find 4,512 − 2,999. Add 1 to both numbers.", calc=False, work=frame(f'4,513 − 3,000 = {BOX}'), a="1,513"),
        dict(stars=2, prompt="A park has 3,002 lights. 1,785 lights are blue. Find the lights that are not blue.",
             calc=False, work=frame(f'2,999 − 1,782 = {BOX}'), a="1,217 lights (subtract 3 from both numbers)"),
        dict(stars=3, prompt="1. Circle the subtraction to count on. 2. Find it.", work=choices(["6,005 − 5,996", "4,836 − 1,521"]) + frame(f'{BOX}'),
             a="6,005 − 5,996: the numbers are close. + 4 to 6,000, + 5: 9."),
        dict(stars=3, prompt="Find the differences. Change both numbers first.", calc=False, work=frame(f'3,704 − 2,998 = {BOX}') + frame(f'5,147 − 997 = {BOX}'),
             a="706 (3,706 − 3,000) and 4,150 (5,150 − 1,000)"),
    ],
    exit=[
        dict(prompt="Find 2,907 − 1,999. Use a quick way.", work=frame(f'{BOX}'), a="908 (2,908 − 2,000)"),
        dict(prompt="True or false? 5,000 − 3,724 = 4,999 − 3,723", work=choices(["True", "False"]), a="True: both numbers are 1 less, so the difference is the same."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 8 · Efficient subtraction"
L["guide_url"] = "https://drive.google.com/file/d/1aHHCZiA2utZ54clDCPBtLT_EQDiJDgy5/view"
STRANDS = ["multiply facts", "time", "fractions", "length"]
L["guide"] = guide(
    one="Some subtractions are quicker without the column method: look at the numbers first, then count on (“The numbers are close, so I will count on”) or change both numbers by the same amount.",
    dnm="the method is a choice. Change both numbers the SAME way (both − 1 or both + 1); the difference stays the same.",
    model="A number line with jumps to the next round number (count on), and cubes or a balance to show the difference stays the same.",
    avoid="One fixed rule; drilling column exchanges; changing the numbers in opposite directions.",
    strands=STRANDS,
    checks=["700 − 348 = 352 in columns.", "2,990 to 3,000 is + 10.", "1,999 is 1 less than 2,000."],
    gate="if students cannot see subtraction as finding the difference, run the WR TA pre-teach (65 − 9 on a number line) first.",
    vocab=[("difference", "how far apart two numbers are: we subtract"), ("efficient", "quick and simple"),
           ("adjust", "change both numbers by the same amount")],
    words=["“Look at the numbers first. Which way is quick?”", "“The numbers are close. How far from one to the other?”",
           "“If I subtract 1 from both, what happens to the difference?”"],
    routine="Look at the numbers, choose count on or change both, do it, say the difference, check.",
    route=["3,008 − 2,990: count on + 10, + 8 = 18.", "700 − 348 = 699 − 347 = 352."],
    ido_watch=["<b>Always uses the column method:</b> “Try both. Which was quicker for these numbers?”",
               "<b>Changes only one number:</b> “Change both the same, or the difference changes.”"],
    talk="Partner A says which way and why (“The numbers are close, so …”); partner B does it. Swap each problem.",
    wedo_watch=["<b>Counts the ticks, not the jumps:</b> “Write each jump, then add the jumps.”",
                "<b>Eva: subtracts 1 instead of adding 1:</b> “She took away too much. Add 1 back.”"],
    stuck="Use cubes: 6 − 4, then take 1 from each tower: 5 − 3. The difference is still 2.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and cubes on the tables.",
    skip="Protect: count on for close numbers and change both for round numbers. Leave the ★★★ choose-a-method problems until both ways are secure.",
    exits=["908. Shows: changes both numbers to a round number.", "True. Shows: the difference stays the same."],
    show="“3,002 − 1,999: columns or a quick way? Why?” (3,003 − 2,000 = 1,003.)",
    stems="“The numbers are close, so I will count on.” “I change both numbers the same. The difference stays the same.” “The difference is ___.”",
    support="Blank number lines, cubes, and a 0 to 10,000 number line.",
)
L["warm_guide"] = warm_note(STRANDS, "Give a multiplication chart for box 1, a clock for box 2, fraction strips for box 3 and a meter stick for box 4.")
L["learn_guide"] = learn_note2(
    ["difference", "efficient", "adjust"], "Look at the numbers first. Close numbers: count on. Near a round number: change both the same.",
    "“The numbers are close. How far is it from 4,995 to 5,003?”", "“The numbers are close, so I will count on. The difference is ___.”",
    "Use cubes: two towers, take 1 from each. The difference stays the same.",
    "Changing only one number. Response: “Change both numbers the same.”",
    ["difference", "efficient", "subtract", "number line"])

finish5(L, {
    "prereq": [
        Q("In this problem we subtract 700 − 348 in columns.", "Column method with exchanges.",
          ["Ones: 0 − 8? Exchange across the 0s.", "Ones: 10 − 8 = 2. Tens: 9 − 4 = 5.", "Hundreds: 6 − 3 = 3. Write 352."],
          "“How many exchanges did you need?”", "“I needed ___ exchanges.”", "Point to each place.", "Build 700 with counters.",
          "Writing 448 (8 − 0). Response: “Top number first. Exchange.”", [CMS(700, 348)], words=["subtract", "exchange"]),
        Q("In this problem we count on from 2,990 to 3,000.", "Count on to the next round number.",
          ["Start at 2,990.", "Count on in 1s or one jump of 10.", "Write + 10."],
          "“How far is it to 3,000?”", "“It is ___ from 2,990 to 3,000.”", "Point to the start, then the end.", "Count on with fingers.",
          "Writing 3,000. Response: “How far, not where. Count the jump.”", [NLJ(2990, 3000, [[2990, 3000, "+10"]])], words=["number line", "difference"],
          stuck="Gate: run the TA pre-teach (65 − 9 on a number line)."),
        Q("In this problem we find the round number after 1,999.", "1,999 is 1 less than 2,000.", ["Count on 1 from 1,999.", "Write 2,000."],
          "“What comes after 1,999?”", "“1,999 is 1 less than ___.”", "Count on aloud.", "Use a number line.",
          "Writing 1,000. Response: “Count on 1: 1,999, 2,000.”", [NLJ(1995, 2000, [[1999, 2000, "+1"]])], words=["number line"]),
    ],
    "ido": [
        Q("In this problem we find 3,008 − 2,990 by counting on.", "Close numbers: count on.",
          ["The numbers are close.", "Jump from 2,990 to 3,000: + 10.", "Jump from 3,000 to 3,008: + 8.", "Add the jumps: 18."],
          "“The columns need 3 exchanges. Is there a quick way?”", "“The numbers are close, so I will count on.”",
          "Trace each jump with a finger.", "Write each jump above the line.", "Writing 3,008. Response: “Add the jumps, not the end number.”",
          [NL(2990, 3008, 3000), CMS(3008, 2990)], words=["difference", "number line"]),
        Q("In this problem we find 700 − 348 by changing both numbers.", "Subtract 1 from both: no exchanges.",
          ["700 − 1 = 699.", "348 − 1 = 347.", "699 − 347 = 352.", "So 700 − 348 = 352."],
          "“If I subtract 1 from both, what happens to the difference?”", "“The difference stays the same.”",
          "Show 2 towers of cubes; take 1 from each.", "Use cubes: 6 − 4 and 5 − 3.", "Subtracting 1 from one number only (351). Response: “Change both.”",
          [BAL("700 − 348", "699 − 347"), CMS(699, 347)], words=["difference", "subtract"]),
    ],
    "wedo": [
        Q("In this problem we find 902 − 897 by counting on.", "Close numbers: count on.", ["897 to 900: + 3.", "900 to 902: + 2.", "3 + 2 = 5."],
          "“How far to 900?”", "“The difference is ___.”", "Partners say each jump.", "Count on with fingers.",
          "Writing 15. Response: “Count the jumps: 3 and 2.”", [NL(897, 902, 900)], words=["difference", "number line"]),
        Q("In this problem we find 2,027 − 1,999 by counting on.", "Jump to the round number first.", ["1,999 to 2,000: + 1.", "2,000 to 2,027: + 27.", "1 + 27 = 28."],
          "“What is the next round number?”", "“The numbers are close, so I will count on.”", "Point to 2,000.", "Write the jumps above the line.",
          "Writing 27. Response: “Add the first jump too.”", [NL(1999, 2027, 2000)], words=["difference"]),
        Q("In this problem we find 500 − 341 by changing both numbers.", "Subtract 1 from both.", ["500 − 1 = 499. 341 − 1 = 340.", "499 − 340 = 159.", "So 500 − 341 = 159."],
          "“What is the difference? Does it change?”", "“The difference stays the same.”", "Partners check with cubes.", "Use cubes.",
          "Writing 161. Response: “Subtract, then check both answers match.”", [BAL("500 − 341", "499 − 340")], words=["difference", "subtract"]),
        Q("In this problem we check Eva's way for 7,385 − 1,999.", "Subtract 2,000, then add 1 back.", ["7,385 − 2,000 = 5,385.", "2,000 is 1 too many.", "Add 1: 5,386. Circle Yes."],
          "“Eva took away 2,000. Is that too many?”", "“Eva is correct because ___.”", "Thumbs up or down, then the stem.", "Use a number line.",
          "Subtracting 1 (5,384). Response: “She took away too much. Add 1 back.”", [NLJ(5385, 7385, [[7385, 5385, "−2,000"], [5385, 5386, "+1"]])],
          words=["subtract", "check"]),
    ],
    "youdo": [
        Q("In this problem we find 1,902 − 1,894 by counting on.", "★ Count on to 1,900.", ["1,894 to 1,900: + 6.", "1,900 to 1,902: + 2.", "6 + 2 = 8."],
          "“How far to 1,900?”", "“The difference is ___.”", "Say each jump.", "Count on with fingers.",
          "Writing 12. Response: “1,894 to 1,900 is 6.”", [NL(1894, 1902, 1900)], words=["difference"], tell="“Jump to 1,900 first.”"),
        Q("In this problem we find 5,005 − 4,990 by counting on.", "★ Count on to 5,000.", ["4,990 to 5,000: + 10.", "5,000 to 5,005: + 5.", "10 + 5 = 15."],
          "“What is the round number?”", "“The numbers are close, so I will count on.”", "Point to 5,000.", "Count on with fingers.",
          "Writing 5. Response: “Add the first jump too.”", [NL(4990, 5005, 5000)], words=["difference"], tell="“Write each jump in a box.”"),
        Q("In this problem we find 1,000 − 729.", "★ Subtract 1 from both.", ["999 − 728.", "Ones: 9 − 8. Tens: 9 − 2. Hundreds: 9 − 7.", "Write 271."],
          "“No exchanges with 999.”", "“The difference stays the same.”", "Point to the 9s.", "Use cubes.",
          "Writing 371. Response: “Hundreds: 9 − 7 = 2.”", [BAL("1,000 − 729", "999 − 728"), CMS(999, 728)], words=["difference"],
          tell="“999 has no exchanges.”"),
        Q("In this problem we find QR 3,000 − QR 2,782.", "★★ Subtract 1 from both.", ["3,000 − 1 = 2,999.", "2,782 − 1 = 2,781.", "2,999 − 2,781 = 218."],
          "“Which numbers do you write?”", "“I change both numbers the same.”", "Point to each box.", "Use cubes.",
          "Changing only 3,000 (219). Response: “Change both numbers.”", [BAL("3,000 − 2,782", "2,999 − 2,781"), CMS(2999, 2781)], words=["difference", "riyal"],
          tell="“Write the new numbers first.”"),
        Q("In this problem we find 4,512 − 2,999.", "★★ Add 1 to both.", ["4,512 + 1 = 4,513.", "2,999 + 1 = 3,000.", "4,513 − 3,000 = 1,513."],
          "“Why add 1 to 2,999?”", "“I add 1 to both. The difference stays the same.”", "Point: 2,999 becomes 3,000.", "Use a number line.",
          "Writing 1,511. Response: “Add to both, not subtract.”", [BAL("4,512 − 2,999", "4,513 − 3,000")], words=["difference", "add"],
          tell="“Make 2,999 a round number.”"),
        Q("In this problem we find the lights that are not blue.", "★★ Subtract 3 from both.", ["3,002 − 3 = 2,999.", "1,785 − 3 = 1,782.", "2,999 − 1,782 = 1,217."],
          "“Not blue: add or subtract?”", "“There are ___ lights that are not blue.”", "Draw a bar: blue and not blue.", "Use a bar model.",
          "Adding (4,787). Response: “Some are blue. Take them away.”", [BAL("3,002 − 1,785", "2,999 − 1,782"), {"k": "barmodel", "mode": "partwhole", "whole": 3002, "parts": [1785, "?"], "answer": 1217}],
          words=["subtract", "difference"], tell="“Subtract 3 from both numbers.”"),
        Q("In this problem we choose the subtraction to count on.", "★★★ Close numbers: count on.", ["6,005 and 5,996 are close.", "Count on: + 4 to 6,000, + 5.", "4 + 5 = 9."],
          "“Which numbers are close?”", "“The numbers are close, so I will count on.”", "Point to each pair.", "Use a number line.",
          "Circling 4,836 − 1,521. Response: “Are these close? No: use columns.”", [NL(5996, 6005, 6000)], words=["difference", "efficient"],
          tell="“Look at the numbers first.”"),
        Q("In this problem we change both numbers for 2 subtractions.", "★★★ Add to both to make a round number.",
          ["3,704 + 2 and 2,998 + 2: 3,706 − 3,000 = 706.", "5,147 + 3 and 997 + 3.", "5,150 − 1,000 = 4,150."],
          "“How much do you add to make a round number?”", "“I add ___ to both.”", "Point to 2,998 and 997.", "Use a number line.",
          "Adding to one number only. Response: “Both numbers, the same amount.”", [BAL("3,704 − 2,998", "3,706 − 3,000"), BAL("5,147 − 997", "5,150 − 1,000")],
          words=["difference", "add"], tell="“Make the second number round.”"),
    ],
    "exit": [
        Q("In this problem we find 2,907 − 1,999.", "Add 1 to both.", ["2,907 + 1 = 2,908.", "1,999 + 1 = 2,000.", "2,908 − 2,000 = 908."],
          "“Use a quick way.”", "“The difference is ___.”", "Read the problem aloud once.", "Allow a number line.",
          "Writing 906. Response: “Add to both numbers.”", [BAL("2,907 − 1,999", "2,908 − 2,000")], words=["difference"], reveals="Changes both numbers to a round number."),
        Q("In this problem we decide true or false.", "Both 1 less: the difference stays the same.", ["5,000 − 1 = 4,999.", "3,724 − 1 = 3,723.", "Both changed the same: True."],
          "“Did both numbers change the same?”", "“It is true because ___.”", "Read the problem aloud once.", "Allow cubes.",
          "Circling False. Response: “Both are 1 less. The difference stays.”", [BAL("5,000 − 3,724", "4,999 − 3,723")], words=["difference", "equal"],
          reveals="Reasons with the same difference."),
    ],
})
