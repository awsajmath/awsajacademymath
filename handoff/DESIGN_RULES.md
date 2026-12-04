# Universal design rules and checks (Tim, 4 Dec)

**Every paper, slide, assessment, quiz, card and tool must follow these rules.** Check against them before you push. They come from Tim's 4 Dec decisions (`handoff/PICTURE_AUDIT_PLAN.md` and `handoff/README.md`, on the hands branch until merged) and the SPED/ELL decisions (`handoff/SPED_ELL_DECISIONS.md`).

**Students:** SPED and ELL; almost all at the very beginning level of English.

## Example pictures (look at them, on the hands branch `claude/keen-feynman-ve68yu`)
- Choices: `handoff/mockups/stacking/option-5.png`
- Answer boxes per grade: `handoff/mockups/answer-boxes/boxes-<grade>.png` (Option B is the chosen size)
- Hops: `handoff/mockups/hops/variant-1b.png`
- View one with `git show old-github/claude/keen-feynman-ve68yu:<path> > file.png`

## 1. Answer boxes
- **One box per digit for every number answer, everywhere** (lessons, sheets, assessments, quizzes, preskills, keys), like the slides. **Never one wide box for a number** (Tim, 4 Dec: "way too small"). The only exception is a number so long that digit boxes can't fit on one line even at the smallest allowed shrink; then say why in a code comment. Commas and decimal points are printed between the boxes.
- **Joined box with dashed dividers (Option 2, Tim, 4 Dec):** the digit spaces of one number touch, with no gaps, inside **one box with a thick solid outer border (about 2.5 px, slightly rounded corners)**. **Light gray dashed lines** (about 2 px, #888) divide the digit spaces, so it reads as one number and each digit still has its own space. Each digit space keeps the grade size below. Separate numbers in one answer (for example 518 = 500 + 10 + 8) each get their own joined box. A comma or decimal point sits on a divider line, between the digit spaces. Picture: `handoff/mockups/answer-boxes-joined/answer-box-options.png` (Option 2 row).
- **Sizes:** PK4 and K 2.0 cm; G1 and G2 1.5 cm; G3 to G5 1.2 cm. Shrink only as needed to stay on one line; **never wrap**.
- **Slides and paper match:** the same boxes (count and order) on the slide and the paper, drawn in paper style.
- **Keys** use the same boxes as the student paper, with the answer digits in **red**.
- The answer box sits in the **same place** on every problem.

## 2. Choices
- **Option 5** (picture: `handoff/mockups/stacking/option-5.png` on the hands branch): blue letter circles **A, B, C (D)**, then the bare number with **no box around it**, **one choice per line as a list at the bottom of the card**. Not boxed choice cards.
- **PK Warm-up picture choices:** a letter circle beside each picture box (option 4, also shown in option-5.png).
- **Always leave work room** in the middle of the card.
- **Questions are numbered; choices are lettered.** Check problems continue the Warm-up numbers (for example 5, 6, 7).
- **Warm-up picture problems:** option 4 (`mockups/stacking/option-5.png` combines both).
- **Wrong choices are common mistakes**, and the key names the mistake (for example "37 = tens and ones swapped").
- **When the choices ARE the question, circle them in place** (Tim, 4 Dec). For "Circle the greater number", "Which is longer?", "Circle the odd one out" and similar, the things being compared are the focus. Show them **big, in the center of the card, side by side on the same line, at the same size**, with even space between them. The student circles the right one; there are **no letters and no list at the bottom**. **Length comparisons** ("Which is longer?"): at easier levels, line the objects up, starting at the same left line; at harder levels they may be side by side or offset, so students must reason or measure (Tim, 4 Dec). Use the A, B, C list only when the choices are possible answers to work out (for example, a time, a total or a measure).

## 3. Spacing and layout
- **One question per problem.** Split problems that ask two things.
- **No big empty gaps:** size each card to its content plus work room.
- **Clear white space** around each problem, with a large, clear font.
- **Nothing cut off or overlapping:** text, pictures, answer boxes, tick lines and the green Answer box.
- **The focus of the question is centered and big** (Tim, 4 Dec). Whatever the student must look at to answer (a clock, a ruler, a scale, a shape, a number line, base-ten blocks, the numbers to compare) is **centered on the card** and is **the largest thing on it**. Make it fill most of the card's width and the space between the question and the answers. Never draw it small with empty space around it. A clock is at least about half the card width.

## 4. Pictures
- **Every picture helps solve the problem** (shows the groups, the numbers, the measure). **No decoration.** This applies to tools too.
- **If the words describe a picture, the picture is shown.**
- **Counts are right:** the number of objects drawn matches the number in the problem.
- **Drawn the same way across grades:** the same place value colors as the tools, the same ten frame, the same base-ten blocks.
- **Arrow and line ends meet their arrowheads.**
- **× and ÷ by 10ⁿ:** number-line **hops** on one digit (variant 1b), with a visible gap between hops. No arrowhead touches the next arc. Hop labels never give away the answer.
- **Hands:** the approved hand set, original drawings (never the reference art). Light, brown and dark brown, mixed on every page. Finger order: 1 index; 2 adds middle; 3 adds ring; 4 adds little; 5 open hand.

## 4b. Show answer and Show steps (Tim, 4 Dec)
- **Show steps teaches the problem one step at a time, like a teacher would.** Each press of **Next step** reveals ONE step only. A step is a short plain-English sentence plus **an action on the picture itself**: the blocks being counted light up, a ten is added and glows, a hop appears on the number line, a digit moves into its place value column. Earlier steps stay visible but dimmed; the current step is highlighted.
- **Buttons:** Next step, Back a step, Start over. The step counter reads "Step 2 of 4".
- **Teacher wording follows the steps:** the Guide panel shows the Say line for the current step.
- **The answer comes last:** the final step fills the joined answer box (red on keys). Never show the full list of steps at once.
- **Orderly, so students see the logic** (Tim, 4 Dec): steps build top to bottom in one fixed column, numbered 1, 2, 3, each on its own line, lined up on the left, with the same spacing. Each step says what we do and why in a few plain words ("10 more: add 1 ten."), and the matching number change is shown right beside it (5 tens, then 6 tens), so cause and effect are next to each other. The picture change and the written step use the same color. Nothing jumps around or reflows when a step appears; the space for all steps is reserved from the start. One idea per step.
- **Show answer** is separate: it shows only the final answer in the answer box, for checking.
- This applies everywhere there is a Show steps or Show answer: lessons, tools, warm-ups, homework, quizzes, assessments (key view), review lessons and Example mode in Regenerate.

## 5. Language (beginning English learners)
- **Beginning level only:** very short sentences, present tense, familiar Qatar settings and names, and the same question verbs every time ("How many in all?", "How many are left?"). **Simpler English, the same math.**
- **Key words** are part of the lesson. Give them good pictures on the slides. Keep them off the student sheets.
- **Wording:**
  - "assessment", never "test", in anything teachers or students see;
  - "Weekly quiz", "Preskills", "review lesson";
  - "instructional assistant", never "TA";
  - US spelling, no em dashes.

## 6. Access
- **Read-aloud:** every problem has a read-aloud line. A play button appears **only with a high-quality voice**; otherwise **no speaker icons**.
- **Assessments:** students may **point, say or write**; the key says so.
- **No-writing access** stays an **option**, and must be high quality.

## 7. Lessons
- **The same routine** in every lesson (Warm-up, Learn, Practice together, On your own, Check), with a small "you are here" step strip.
- **One new idea per lesson:** a fully worked example, then a partly worked one, then on your own. Plenty of practice of one problem type before switching.
- **Concrete, then pictures, then numbers.** A **picture option from the start**, for when there are no objects and for older students.
- **After each check for understanding**, a "what to do next" note names the **prerequisite skill to teach**, with a ready reteach.
- **Show steps / Show solution:** each click reveals the next step, cleanly animated, for every problem.

## 8. Data
- **No student data** in the repo, on the site or in the tracker; SAMPLE-0001 fixtures only. **Never real Qatar IDs.**

## Checks before you push
Run these on every page you changed, where they apply:
1. Render the page and **look at it** (screenshot each problem).
2. **Answer boxes:** one digit space per digit in a joined box with dashed dividers (Option 2), no wide undivided box for a number answer, the right size for the grade, the same count as the slide, red digits on keys.
3. **Choices:** lettered A, B, C as a list at the bottom (option 5), with work room above. When the choices are the things being compared, they are big, centered and on one line, to circle (no letters).
3b. **Focus picture:** the clock, ruler, numbers or other picture the question is about is centered and is the largest thing on the card.
4. **No dead space, nothing clipped or overlapping;** arrow ends meet their heads.
5. **Picture counts** match the numbers; every described picture is present; no decoration.
6. **Wording scan:** no "test", "TA", em dashes or UK spellings in teacher- or student-facing text.
7. **Speaker icons only** if a quality voice exists.
8. **Assessments:** re-run `lessons/_kit/paper_cutouts.py <port> <folder>`, then check 3 cut-outs show their own question number.
9. **Tests:** `menus_test.js` and the suite for what you touched, with 0 failed.
10. **Data:** no 11-digit numbers starting with 2 or 3; `lessons/index.json` not committed.

Automatic checks to build (`PICTURE_AUDIT_PLAN.md`, phase 2) and run on every page:
- the box count differs from the slide's, or a box is under the grade's minimum size;
- something is clipped or overlapping;
- an arrow end misses its head;
- a drawn count differs from the data;
- choices are boxed cards or unlettered.

## Slides: problems fill the space (Tim, 4 Dec)
Every problem on a slide is **large and centered, using the full slide area** below the bar: the numbers, the picture and the answer box are scaled up together until the content fills the space (keep the slide's margins). Example: on G2 Compare numbers to 1,000 many slides ("153 ☐ 160", "Write a digit to make it true", "489 498 849 839", the Exit ticket cards, the You Do answer list) use a small part of the slide.
**Exception:** when students need to work something out on the slide, keep a clear room-to-work area (the problem is still as large as possible in the rest). Report-first: the slide-size audit lists every small slide before any fix.
