# Class echo (was "Students say"): how to write the script (Tim, 11 Dec 2026)

**Class echo** (Tim, 11 Dec): most of our students do not read yet, so the teacher says each chunk first and the
class echoes it. The label on the strip, the PDF banner and the Guide card is "Class echo".

- Each line is split into short **echo chunks** with ` / `. A chunk is at most **7 spoken words** (a number or a sign
  counts as a word), and a line has at most 3 chunks. `students_say.py check` enforces this.
- Keep all the conceptual material: break a long idea into more chunks, never drop it.
  e.g. `18 is 1 ten, 8 ones. / The *ten stays*. | 8 − 3 = [5]. / So 18 − 3 = [15].`
- On screen a chunk break is a small light blue dot (Tim, 11 Dec).


One script per problem, PK4 to G5. It replaces the problem's ELL frame and the old "Students say" line. It shows in the
blue Students say strip on slides and the large banner in the PDF view, and the class echoes it. It is for SPED and ELL
students first: simple words, and it reinforces the key math idea.

## Tim's five tests (11 Dec): every script must

1. **Be simple** for ELL and SPED students: short everyday words, one idea at a time.
2. **Be consistent across the curriculum:** the same idea is always said the same way, in every grade and lesson. Use
   the phrase bank below; add to it rather than invent a new way to say an old idea.
3. **Reinforce the deep math idea, correctly:** the idea line names WHY it works (place value, equal parts, inverse,
   make 10), not only the steps. Check every word is mathematically true.
4. **Reinforce fluency:** the answer line is the fact or number sentence itself, said in full, so saying it is practice.
5. **Be quick to say:** about 3 seconds per line; the whole script under about 20 words.

## Phrase bank (the same words everywhere)

| Idea | Say |
|---|---|
| Ten | 10 ones make 1 ten. A rod is 1 ten. |
| Exchange | I exchange 10 ones for 1 ten. |
| Teen numbers | 10 and some ones is a teen number. |
| Make 10 | 6 and 4 make 10. 8 needs 2 to make 10. |
| Subtract ones from a teen | The ten stays. |
| Take away | Take away makes it less. |
| Add | Add makes it more. |
| Equal | Equal means the same amount. Is the same as means both sides are equal. |
| Fractions | Equal parts. More equal parts means smaller parts. 4 fourths make 1 whole. |
| Multiply | 3 groups of 4. Multiply is equal groups. |
| Divide | Divide is sharing equally. Divide undoes multiply. |
| Inverse | Subtract undoes add. |
| Place value | The digit's place gives its value. |
| Columns | Ones under ones, tens under tens. |

## Form

    idea line | answer line

- **Idea line:** the key math idea or the method for THIS problem, in plain house words. One or two short sentences.
  Put the one key word or phrase in `*stars*` (shown bold).
- **Answer line:** the answer as a sentence the class can say. Each answer goes in `[square brackets]`: it is a blank
  until the teacher taps Show answer or presses Next, then it fills in, bold blue.
- Echo chunks of at most 7 spoken words, split with ` / ` (see Class echo above). At most about 150 characters in all. Numbers as digits.

Examples:

    19 is 1 ten and 9 ones. The *ten stays*. | 9 − 4 = 5, so 19 − 4 = [15].
    6 and 4 *make 10*. | 6 + 4 = [10].
    More equal parts means *smaller parts*. | 1 half is [greater] than 1 fourth.
    I multiply by the *ones*, then by the *tens*. | 35 × 3 = [105] and 35 × 20 = [700], so 35 × 23 = [805].

## Rules

1. **Say only what the problem shows.** Name a picture or tool (ten frame, number line, rods) only when the problem
   has it. "6 + 4 =" with no picture: "6 and 4 make 10", not "a full ten frame" (Tim, 11 Dec).
2. **The answer must be this problem's answer.** Check it against the How to do it steps and the Look for answer.
   Never use numbers from another problem.
3. **Given numbers are not in brackets**, only what the student works out. A known fact on the slide ("I know 9 − 4 = 5")
   stays plain.
   **Hide the answer everywhere (Tim, 22 Dec).** Students see everything outside `[ ]` while they work, in the ELL box and
   the strip. Put brackets round the answer each time it is said: also in the idea line, at the end of a count
   (`5, 10, [15]. / 3 × 5 = [15].`), as a worked-out value in the next step (`6 × 4 = [24]. / [24] × 2 = [48].`) and in the
   reason for a yes/no choice (`1 bird has [no] worm. / I circle [No].`). A definition or a method stays visible.
4. **House words:** exchange (not swap, regroup, trade); fourth leads ("fourth (quarter)" first time in a lesson is in
   the teacher notes, the script just says fourth); take away or subtract (minus only when reading the sign aloud);
   "assessment", not test. US spelling. No em dashes.
5. **Short, simple, the same patterns:** "I ...", "... is ...", "... means ...", "... so ...". PK4 and K: one idea of
   3 to 8 words. G3 to G5 may use two short sentences.
6. **Choice, true/false, circle:** the answer line says the choice and why: "17 + 5 = [22], not 21. I circle [No]."
7. **Several answers** (a pattern, a list): "The answers are [21], [22] and [25]."
8. Warm-up and check boxes get scripts too (they show in the PDF banner).

## Data and tools

- `lessons/_kit/students_say/<slug>.json`: `{"slug": ..., "scripts": {"<key>": "<script>"}}`
- `python3 lessons/_kit/students_say.py dump <slug>`: the lesson's problems (key, slides, label, intro, how to do it,
  teaching point, old ELL line, old Students say, Look for answer of the slide).
- `python3 lessons/_kit/students_say.py check <slug>`: every problem has a script in the right form.
- `python3 lessons/_kit/students_say.py apply <slug>`: writes the scripts into the lesson (slide notes and PDF notes).
