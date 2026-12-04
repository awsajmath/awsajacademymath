# Match audit of the Regenerate rules (`lessons/regen/coverage.py`), report first

Tim (4 Dec): trust the matching rules and turn the corner buttons on, but run a report-first audit of the matches and fix the wrong ones from it. This file is that report. The **Before the fix** section was written and pushed before any rule was changed.

## How it was checked
- `python3 lessons/regen/audit.py --md handoff/regen-engine/MATCH_AUDIT.md --section before|after` reads every CPV lesson problem (Check, I Do, We Do, You Do, Exit ticket), takes the ones the rules match to a generator, and makes **one regenerated problem for each** (`lessons/regen/audit_gen.js`, code v1, level Same, with the parameters the problem's wording gives).
- **Type:** I read all the matched problems by hand and wrote down the signs of a wrong match for each type (`WRONG` in `audit.py`, with what the problem really is). Each wrong match below names the rule (the regular expression in `coverage.py`) that matched it and the words it matched.
- **Range:** the original's number (the count, the start number, the number to round ...) against the regenerated one, in bands: 1 to 5, 6 to 10, 11 to 20, 21 to 99, then by number of digits.
- **Picture:** one has a picture and the other has none.
- **Wording:** the original asks to choose (circle, point, a b c) where the regenerated problem asks to write in boxes, or the original asks for two or more answers where the regenerated one asks one.
- The lessons on main have grown since the first report: the rules now see **2,833** CPV lesson problems (was 2,476) and match **1,310** (was 1,125).

## What the before numbers say
- **311 of 1,310 matches (24%) are the wrong type.** The first report's spot check (about 34 of 40 right) was too kind. Most wrong matches come from a few loose rules:
  - **count** (`How many|Count the|...`, 120 wrong): part-whole and number bonds ("How many are in the pool?"), subitizing ("Do not count"), take-away stories ("How many fish now?"), "How many tens?", jumps on a number line, counting in 2s, 3s, 5s.
  - **sequence** (`Count (on|back|in \d)...`, 49 wrong): "Count only the red cubes" (the rule's "Count on" matches "Count only"), "Start at 3. Count on 4" (addition), number lines where students first work out what each interval is worth, "How many? Count in 10s" pictures.
  - **numberline** (`arrow|number line|halfway`, 49 wrong): "Fill in the number line" (a sequence), halfway, "Which arrow shows 12?" and "What number could it be?" (estimating), comparing and ordering on a number line.
  - **round**, **tensones**, **partition**, **compare**, **moreless**, **times10**: inverse problems (find the start number, the smallest number that rounds to 400, a digit to make it true), flexible partitions (45 = 30 + 15), exchanges, and reasoning ("Circle all ...", "Which digit changes?").
- **Range is off for 509 of the right-type matches**, because the rules only give the type and the wording parameters (10 more, nearest 100, × 1,000), not the lesson problem's own level. A PK4 count of 8 is regenerated as a count of 4 or 5; a G3 "Round 73 to the nearest 10" as a 3-digit number. The fix is to set the tier from the problem's own numbers.
- **Picture differs for 242:** for example rounding lessons draw a number line and the round generator draws none; bare "1 more than 8 is" checks get blocks from the generator.
- **120 ask to circle or point** (the generator always asks to write in boxes) and **151 ask for two or more answers**; these are the same skill, so they stay matched; the corner menu regenerates one answer in boxes. Listed for the player work: a "choose" form of each generator would match them better.
- **51 count problems use objects that are not in the picture set yet** (pom-poms, beads, straws, spots, crabs, starfish, cups, bowls, spoons, bears); they regenerate with other lesson objects.

<!-- before -->
## Before the fix

1,310 matched problems of 2,833 CPV lesson problems. **Wrong type: 311**. Right type with nothing to fix: 263. Right type but: range off 509, picture differs 242, asks to choose 120, asks more than one thing 151, object not in the picture set 51, engine could not make it 0.

| Type | Matched | Wrong type | Right, nothing to fix | Range off | Picture differs | Choose (circle) | Two or more asks |
|---|---|---|---|---|---|---|---|
| count | 318 | 120 | 69 | 96 | 0 | 63 | 6 |
| sequence | 231 | 49 | 52 | 111 | 22 | 15 | 15 |
| round | 112 | 16 | 1 | 67 | 64 | 4 | 33 |
| tensones | 110 | 20 | 37 | 34 | 6 | 2 | 15 |
| numberline | 109 | 49 | 23 | 19 | 0 | 1 | 27 |
| compare | 108 | 13 | 19 | 48 | 40 | 15 | 16 |
| moreless | 105 | 13 | 19 | 55 | 22 | 9 | 8 |
| partition | 82 | 16 | 17 | 18 | 32 | 0 | 15 |
| order | 59 | 7 | 16 | 13 | 33 | 0 | 2 |
| times10 | 38 | 6 | 5 | 26 | 17 | 2 | 6 |
| digitvalue | 28 | 0 | 4 | 17 | 4 | 8 | 4 |
| numwords | 10 | 2 | 1 | 5 | 2 | 1 | 4 |

### Every wrong match

Grouped by the rule that matched it. Each line: grade, lesson, part and number, the problem, what it really is.

**count** rule `How many|Count the|\bCount\.|Touch and count` (120):

- PK PK_1_less, We Do 4: "4 cubes in the bag. I take 1 out. How many in the bag now?" (matched "How many"): take-away story, not counting.
- PK PK_1_less, You Do 1: "1 fish swims away. How many fish now? Circle the number." (matched "How many"): take-away story, not counting.
- PK PK_1_less, You Do 2: "1 car drives away. How many cars now? Circle the number." (matched "How many"): take-away story, not counting.
- PK PK_1_less, You Do 3: "1 apple is taken away. How many apples now? Circle the number." (matched "How many"): take-away story, not counting.
- PK PK_Composition_of_1_2_and_3, I Do 1: "2 sheep. How many could go in each field?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_2_and_3, I Do 2: "3 sheep. How many could go in each field?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_2_and_3, We Do 1: "3 sheep. How many are in each field?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_2_and_3, We Do 2: "All 3 sheep go in 1 field. How many in the other field?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_2_and_3, We Do 3: "3 beanbags. How many could each hoop have?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Find_4_and_5, I Do 2: "How many strawberries? How many dots?" (matched "How many"): two counts to match, not one count.
- PK PK_Composition_of_4_and_5, I Do 1: "How many frogs are on the log? How many are in the pool?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, I Do 2: "One more frog jumps in. How many on the log now?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, We Do 1: "How many frogs are on the log? How many are in the pool? / On the log: 2. In the pool: ___" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, We Do 2: "All the frogs jump in. How many are on the log? How many are in the pool?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, We Do 3: "How many frogs are on the log? How many are in the pool?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, We Do 4: "Now there are 4 frogs. How many on the log? How many in the pool?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, You Do 1: "Count the frogs in the pool. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, You Do 2: "Count the frogs on the log. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, You Do 3: "Count the frogs in the pool. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_4_and_5, Exit ticket 1: "There are 5 frogs. 2 are on the log. How many are in the pool?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, I Do 1: "5 beanbags. How many are inside the hoop? How many are outside?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, We Do 1: "5 beanbags. How many are inside? How many are outside? / Inside: 2. Outside: ___" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, We Do 2: "4 beanbags. How many are inside? How many are outside?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, We Do 3: "3 beanbags. How many are inside? How many are outside?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, We Do 4: "5 beanbags. They all land inside. How many are outside?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, We Do 5: "5 teddies. Some hide under the blanket. How many are hiding?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, You Do 1: "Count the beanbags outside. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, You Do 3: "Count the beanbags inside. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_1_5, Exit ticket 1: "5 beanbags. 1 is inside. How many are outside?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Introduce_zero, I Do 1: "Find zero. Count the fish." (matched "Count the"): find zero (the empty set), not counting.
- PK PK_Introduce_zero, I Do 2: "Find zero. Count the apples." (matched "Count the"): find zero (the empty set), not counting.
- PK PK_Introduce_zero, We Do 1: "Find zero. Count the fish." (matched "Count the"): find zero (the empty set), not counting.
- PK PK_Introduce_zero, We Do 3: "Count the dates on each plate. Find zero." (matched "Count the"): find zero (the empty set), not counting.
- PK PK_Subitise_0_to_5, Check 1: "Show how many dots. Do not count. [PIC]" (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, I Do 2: "Show how many candles." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, We Do 3: "Show how many dots. Do not count." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, You Do 1: "Circle how many candles." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, You Do 2: "Circle how many dots." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, You Do 3: "Circle how many dots." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Subitise_0_to_5, Exit ticket 1: "Show how many dots." (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Composition, Check 1: "Show how many dots. Do not count. [PIC]" (matched "how many"): subitizing (see at a glance), not counting.
- PK PK_Composition, We Do 2: "Count the bean bags in and out." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition, You Do 1: "Count the whole. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition, You Do 2: "Count the whole. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition, You Do 3: "Count the whole. Circle the number." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Conceptual_subitising_to_5, Check 2: "Count the parts. Circle the whole. [PIC][PIC] [PIC][PIC]" (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Represent_6_7_and_8, Check 2: "How many? Do not count. [PIC]" (matched "How many"): subitizing (see at a glance), not counting.
- PK PK_Composition_of_6_7_and_8, Check 2: "How many dots? Do not count. [PIC][PIC]" (matched "How many"): subitizing (see at a glance), not counting.
- PK PK_Composition_of_6_7_and_8, You Do 1: "Count the spots. Circle the whole." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_6_7_and_8, You Do 2: "Count the spots. Circle the whole." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_6_7_and_8, You Do 3: "Count the spots. Circle the whole." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Composition_of_6_7_and_8, Exit ticket 1: "The whole is 6. How many spots on the other wing?" (matched "How many"): part-whole or number bonds, not counting.
- PK PK_Combine_2_groups, Check 2: "How many dots? Do not count. [PIC]" (matched "How many"): subitizing (see at a glance), not counting.
- PK PK_Conceptual_subitising, Check 1: "How many dots? Do not count. [PIC]" (matched "How many"): subitizing (see at a glance), not counting.
- PK PK_Find_9_and_10, Exit ticket 1: "1. Count the strawberries. 2. Find the picture with 10." (matched "Count the"): two counts to match, not one count.
- PK PK_Bonds_to_10_2_parts, You Do 4: "Count the gaps. Circle the number." (matched "Count the"): count the empty spaces (bonds to 10), not counting objects.
- PK PK_Make_arrangements_of_10, We Do 1: "Count each part. Count all of them. Circle how many." (matched "how many"): part-whole or number bonds, not counting.
- PK PK_Make_arrangements_of_10, You Do 1: "Count 5 and 5. Circle how many." (matched "how many"): part-whole or number bonds, not counting.
- PK PK_Make_arrangements_of_10, You Do 2: "Count each tray. Circle how many." (matched "how many"): part-whole or number bonds, not counting.
- PK PK_Make_arrangements_of_10, You Do 3: "Count each tray. Circle how many." (matched "how many"): part-whole or number bonds, not counting.
- PK PK_Bonds_to_10_3_parts, We Do 1: "Count the ducks. 4 here, 3 there and ___ there." (matched "Count the"): part-whole or number bonds, not counting.
- PK PK_Bonds_to_10_3_parts, We Do 4: "Count red and yellow. How many blue make 10?" (matched "How many"): part-whole or number bonds, not counting.
- K K_Count_objects_from_a_larger_group, We Do 3: "Circle 3 apples. How many apples are not circled? / are not circled." (matched "How many"): count the rest (subtraction), not counting.
- K K_Count_objects_from_a_larger_group, You Do 7: "Circle 2 frogs. How many frogs are not circled? / are not circled." (matched "How many"): count the rest (subtraction), not counting.
- K K_Count_objects_from_a_larger_group, Exit ticket 2: "Circle 4 balls. How many balls are not circled? / are not circled." (matched "How many"): count the rest (subtraction), not counting.
- K K_Represent_objects, I Do 2: "Count the cars. Count the counters. / There are cars." (matched "Count the"): two counts to match, not one count.
- K K_Recognise_numbers_as_words, I Do 2: "Count the counters. Circle the word. / four five six" (matched "Count the"): number words or comparison words, not counting.
- K K_Recognise_numbers_as_words, You Do 7: "Count the cubes. Circle the word. / six eight three" (matched "Count the"): number words or comparison words, not counting.
- K K_Count_backwards_within_10, We Do 3: "Count the counters. Write the numbers. / , ," (matched "Count the"): count back (a sequence), not counting.
- K K_Count_backwards_within_10, You Do 1: "Count the cubes. Write the numbers. / 4, 3, ," (matched "Count the"): count back (a sequence), not counting.
- K K_Count_backwards_within_10, You Do 2: "Count the cubes. Write the numbers. / 7, 6, ," (matched "Count the"): count back (a sequence), not counting.
- K K_Count_backwards_within_10, You Do 3: "Count the cubes. Write the numbers. / 6, 5, 4, ," (matched "Count the"): count back (a sequence), not counting.
- K K_Fewer_more_same, You Do 8: "Hamad has more than 3 cubes. Hamad has fewer than 6 cubes. How many cubes could Hamad have?" (matched "How many"): reasoning (more than, fewer than), not counting.
- K K_Less_than_greater_than_equal_to, I Do 1: "Count. Circle the words. / 2 is less than greater than 3." (matched "Count."): number words or comparison words, not counting.
- K K_Less_than_greater_than_equal_to, We Do 1: "Count. Circle the words. / 4 is taller. 4 is more. 4 is less than greater than 2." (matched "Count."): number words or comparison words, not counting.
- K K_The_number_line, I Do 3: "How many jumps from 8 to 5? / jumps" (matched "How many"): number line jumps or intervals, not counting objects.
- K K_The_number_line, You Do 7: "How many jumps from 1 to 5? / jumps" (matched "How many"): number line jumps or intervals, not counting objects.
- K K_The_number_line, Exit ticket 2: "How many jumps from 3 to 6? / jumps" (matched "How many"): number line jumps or intervals, not counting objects.
- K K_Compare_numbers_to_20, We Do 5: "Jar B has more candies than jar A. Jar B has fewer candies than jar C. How many candies are in jar B? Write 1 " (matched "How many"): reasoning (more than, fewer than), not counting.
- K K_Order_numbers_to_20, You Do 5: "Count the tiles in each row. Write the numbers, greatest first. / [PIC]" (matched "Count the"): order numbers, not counting.
- K K_20_30_40_and_50, Check 2: "12 counters. How many full tens? [PIC]" (matched "How many"): tens (place value), not counting objects.
- K K_20_30_40_and_50, We Do 4: "Mona gets 10 points for each bean bag in the hoop. Mona has 50 points. How many bean bags are in the hoop? / 1" (matched "How many"): addition story, not counting.
- K K_1_more_1_less, Check 2: "34. How many tens? [PIC]" (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, Check 3: "How many ones make 1 ten? 1 10" (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, We Do 2: "How many? / tens and 5 is ." (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, You Do 1: "How many tens? What number? / There are tens. This is equal to ." (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, You Do 2: "How many tens? What number? / There are tens. This is equal to ." (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, You Do 3: "How many tens? What number? / There are tens. This is equal to ." (matched "How many"): tens (place value), not counting objects.
- K K_Tens_to_100, Exit ticket 1: "7 full ten frames. How many tens? What number? / There are tens. This is equal to ." (matched "How many"): tens (place value), not counting objects.
- K K_Understand_10, You Do 8: "Count the cubes in the ten. / There are ones in 1 ten." (matched "Count the"): tens (place value), not counting objects.
- K K_Understand_11_12_and_13, You Do 5: "How many tens? How many ones? / ten ones" (matched "How many"): tens (place value), not counting objects.
- K K_Understand_14_15_and_16, You Do 4: "How many tens? How many ones? / ten ones" (matched "How many"): tens (place value), not counting objects.
- K K_Understand_17_18_and_19, You Do 5: "Count the empty spaces. / Empty spaces:" (matched "Count the"): count the empty spaces (bonds to 10), not counting objects.
- K K_Understand_20, You Do 1: "How many tens? / tens" (matched "How many"): tens (place value), not counting objects.
- K K_Understand_20, You Do 2: "How many tens? / tens" (matched "How many"): tens (place value), not counting objects.
- K K_Understand_20, You Do 3: "How many tens? / tens" (matched "How many"): tens (place value), not counting objects.
- K K_Count_by_making_groups_of_tens, You Do 2: "Count the groups of ten. / tens" (matched "Count the"): tens (place value), not counting objects.
- K K_Groups_of_tens_and_ones, You Do 3: "Count the tens. Count the ones. Complete. / ten and ones" (matched "Count the"): tens (place value), not counting objects.
- K K_Partition_into_tens_and_ones, We Do 2: "How many tens? How many ones? / ten ones" (matched "How many"): tens (place value), not counting objects.
- K K_Partition_into_tens_and_ones, You Do 4: "How many tens? How many ones? / ten ones" (matched "How many"): tens (place value), not counting objects.
- G1 G1_Numbers_to_20, You Do 10: "Fatima has 10 dirhams. Fatima gets 5 dirhams. Then Fatima gets 3 dirhams. How many dirhams does Fatima have no" (matched "How many"): addition story, not counting.
- G1 G1_Flexibly_partition_numbers_to_100, You Do 1: "Count. Complete. / 27 = 10 +" (matched "Count."): partition, not counting.
- G1 G1_Flexibly_partition_numbers_to_100, You Do 2: "Count. Complete. / 36 = 20 +" (matched "Count."): partition, not counting.
- G1 G1_Write_numbers_to_100_in_expanded_form, Check 3: "Count the tens. [PIC]" (matched "Count the"): tens (place value), not counting objects.
- G1 G1_Write_numbers_to_100_in_expanded_form, We Do 2: "How many tens? How many ones? Write the number. / tens ones + =" (matched "How many"): tens (place value), not counting objects.
- G1 G1_10s_on_the_number_line_to_100, Check 3: "Count the intervals. [PIC]" (matched "Count the"): number line jumps or intervals, not counting objects.
- G1 G1_10s_and_1s_on_the_number_line_to_100, Check 3: "Count the intervals (gaps) from 30 to 40. [PIC] intervals" (matched "Count the"): number line jumps or intervals, not counting objects.
- G1 G1_Compare_objects, Check 3: "Write how many tens are in 50. tens" (matched "how many"): tens (place value), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, Check 3: "How many counters on each plate? [PIC] on each plate" (matched "How many"): equal groups, not counting.
- G1 G1_Count_in_2s_5s_and_10s, I Do 2: "Count the counters in 5s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, I Do 3: "Count the rods in 10s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, We Do 1: "Count the cubes in 2s." (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, You Do 1: "Count the counters in 2s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, You Do 2: "Count the counters in 5s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_2s_5s_and_10s, You Do 3: "Count the rods in 10s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_3s, Check 3: "How many on each plate? [PIC] 2 3 4" (matched "How many"): equal groups, not counting.
- G1 G1_Count_in_3s, We Do 1: "Count the cubes in 3s." (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_3s, You Do 1: "Count the counters in 3s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_3s, You Do 2: "Count the cubes in 3s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.
- G1 G1_Count_in_3s, You Do 3: "Count the counters in 3s. / [PIC]" (matched "Count the"): counting in steps (skip counting), not counting objects.

**numberline** rule `arrow|number line|halfway` (49):

- K K_Use_a_number_line_to_20, Exit ticket 2: "The arrow points to 14. Write 1 more and 1 less. / 1 more is . 1 less is ." (matched "arrow"): 1 more and 1 less, not reading an arrow.
- K K_Estimate_on_a_number_line_to_20, Check 2: "Write the number halfway. [PIC]" (matched "halfway"): halfway between two numbers, not reading an arrow.
- K K_Estimate_on_a_number_line_to_20, I Do 1: "Find halfway on the 10 to 20 line." (matched "halfway"): halfway between two numbers, not reading an arrow.
- K K_Estimate_on_a_number_line_to_20, We Do 2: "Which arrow shows 12? Circle. / A B" (matched "arrow"): estimate: find the arrow for a number.
- K K_Estimate_on_a_number_line_to_20, We Do 5: "The arrow is close to 20. What number could it be? / It could be ." (matched "arrow"): estimate on a number line.
- K K_Estimate_on_a_number_line_to_20, You Do 6: "Which arrow shows 18? Circle. / A B C" (matched "arrow"): estimate: find the arrow for a number.
- K K_Estimate_on_a_number_line_to_20, You Do 9: "This line is 0 to 20. Write the number halfway." (matched "halfway"): halfway between two numbers, not reading an arrow.
- K K_Estimate_on_a_number_line_to_20, Exit ticket 1: "Which arrow shows 14? Circle. / A B" (matched "arrow"): estimate: find the arrow for a number.
- K K_Compare_numbers_to_20, You Do 4: "Circle the greater number. Use the number line. / 12 19" (matched "number line"): compare numbers, not reading an arrow.
- K K_The_number_line_to_50, I Do 1: "A number track and a number line. On a number line, where do the numbers go? Circle. / on the marks in boxes" (matched "number line"): reasoning about a number line, not reading an arrow.
- K K_The_number_line_to_50, Exit ticket 2: "A number line goes 0, 10, ___, ___, 40, 50. Fill the gaps. What does it go up in? / It goes up in ." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- K K_Estimate_on_a_number_line_to_50, Check 2: "What number is halfway ? [PIC]" (matched "halfway"): halfway between two numbers, not reading an arrow.
- K K_Estimate_on_a_number_line_to_50, We Do 2: "Which arrow shows 24? Circle. / A B C" (matched "arrow"): estimate: find the arrow for a number.
- K K_Estimate_on_a_number_line_to_50, We Do 4: "The arrow is close to 40. What number could it be? / It could be ." (matched "arrow"): estimate on a number line.
- K K_Estimate_on_a_number_line_to_50, You Do 4: "Write the number at halfway." (matched "halfway"): halfway between two numbers, not reading an arrow.
- K K_Estimate_on_a_number_line_to_50, You Do 8: "Which arrow shows 46? Circle it. / A B C" (matched "arrow"): estimate: find the arrow for a number.
- K K_Estimate_on_a_number_line_to_50, You Do 10: "What number could each arrow show? / A is about . B is about . C is about ." (matched "arrow"): estimate on a number line.
- K K_The_number_line_to_100, We Do 5: "Where does 94 go? Circle the arrow. / A B C" (matched "arrow"): estimate: find the arrow for a number.
- G1 G1_10s_on_the_number_line_to_100, I Do 2: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_on_the_number_line_to_100, We Do 2: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_on_the_number_line_to_100, You Do 1: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_on_the_number_line_to_100, You Do 2: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_on_the_number_line_to_100, You Do 3: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_on_the_number_line_to_100, You Do 6: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, I Do 1: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, We Do 4: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, You Do 1: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, You Do 2: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, You Do 3: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_10s_and_1s_on_the_number_line_to_100, You Do 6: "Fill in the number line." (matched "number line"): fill in a number line (a sequence), not reading an arrow.
- G1 G1_Estimate_numbers_on_a_number_line, Check 2: "What number is halfway between 0 and 10? [PIC] Halfway is" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G1 G1_Estimate_numbers_on_a_number_line, You Do 9: "Salma spills paint on the number line. The paint covers a number. What can the number be? / It could be or ." (matched "number line"): estimate on a number line.
- G1 G1_Compare_numbers, We Do 2: "Find 41 and 38 on the number line. Compare them. / 41 is less than greater than equal to 38." (matched "number line"): compare numbers, not reading an arrow.
- G1 G1_Compare_numbers, You Do 4: "Find 27 and 23 on the number line. Compare them. / 27 is less than greater than equal to 23." (matched "number line"): compare numbers, not reading an arrow.
- G1 G1_Order_objects_and_numbers, I Do 2: "Find 64, 58 and 68 on the number line. Write them from smallest to greatest. / , ," (matched "number line"): order numbers, not reading an arrow.
- G1 G1_Order_objects_and_numbers, You Do 4: "Find 27, 22 and 30 on the number line. Write them from smallest to greatest. / , ," (matched "number line"): order numbers, not reading an arrow.
- G1 G1_Count_in_3s, I Do 2: "Count in 3s on the number line." (matched "number line"): count in steps, not reading an arrow.
- G2 G2_Number_line_to_1000, I Do 2: "Write the number halfway." (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Number_line_to_1000, We Do 4: "Write the number halfway." (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Number_line_to_1000, You Do 4: "Write the number halfway." (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Estimate_on_a_number_line_to_1000, We Do 5: "Halfway is 500. Circle left or right. / 300 is to the left / right 800 is to the left / right" (matched "Halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Estimate_on_a_number_line_to_1000, You Do 1: "Find halfway between 600 and 800. / Halfway is" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Estimate_on_a_number_line_to_1000, You Do 2: "Find halfway between 200 and 400. / Halfway is" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Estimate_on_a_number_line_to_1000, You Do 3: "Find halfway between 100 and 200. / Halfway is" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G2 G2_Estimate_on_a_number_line_to_1000, You Do 4: "Circle the closer number. / The arrow is closer to 300 / 400" (matched "arrow"): estimate on a number line.
- G2 G2_Estimate_on_a_number_line_to_1000, You Do 5: "Halfway is 500. Circle left or right. / 99 is to the left / right 501 is to the left / right" (matched "Halfway"): halfway between two numbers, not reading an arrow.
- G4 G4_Round_to_nearest_10_100_or_1000, Check 3: "What is halfway? 700, , 800" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G4 G4_Round_within_1000000, Check 3: "What is halfway between 20,000 and 30,000?" (matched "halfway"): halfway between two numbers, not reading an arrow.
- G5 G5_Number_line_to_10000000, We Do 5: "The line goes from 0 to 10,000,000 in 5 equal parts. Is the arrow at 7,500,000? Circle it. / a) Yes, 7,500,000" (matched "arrow"): reasoning about a number line, not reading an arrow.

**sequence** rule `Count (on|back|in \d)|number track|What comes (after|before)|missing number|Keep counting|comes next` (45):

- PK PK_Build_numbers_beyond_10_10_13, We Do 5: "Find 11, 12 and 13 on the number track." (matched "number track"): find a number, not a number track.
- PK PK_Build_numbers_beyond_10_14_20, We Do 1: "A tower of 10 yellow and 6 blue. Count on. How many cubes?" (matched "Count on"): count objects, not a number track.
- PK PK_Verbal_counting_beyond_20, We Do 1: "20 crabs are counted. Count on. How many crabs?" (matched "Count on"): count objects, not a number track.
- K K_Count_objects_from_a_larger_group, I Do 1: "Count only the red cubes. / There are red cubes." (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_objects_from_a_larger_group, We Do 1: "Count only the red cubes. 1 and 2 are counted. / There are red cubes." (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_objects_from_a_larger_group, We Do 2: "Count only the yellow cubes. / There are yellow cubes." (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_objects_from_a_larger_group, You Do 1: "Count only the red cubes. / There are red cubes." (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_objects_from_a_larger_group, You Do 2: "Count only the yellow cubes. / There are yellow cubes." (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_objects_from_a_larger_group, You Do 3: "Count only the yellow counters. / yellow" (matched "Count on"): count objects of one color, not a number track (the rule 'Count on' matched 'Count only').
- K K_Count_on_from_any_number, I Do 3: "Start at 3. Count on 4. Where do you end? / I end at ." (matched "Count on"): count on a number of steps (addition), not a number track.
- K K_Count_on_from_any_number, We Do 4: "Start at 6. Count on 3. Where do you end? / I end at ." (matched "Count on"): count on a number of steps (addition), not a number track.
- K K_Count_on_from_any_number, You Do 6: "Start at 2. Count on 5. Where do you end? / I end at ." (matched "Count on"): count on a number of steps (addition), not a number track.
- K K_Count_on_from_any_number, You Do 9: "Start at 7. Count on 3. Where do you end? / I end at ." (matched "Count on"): count on a number of steps (addition), not a number track.
- K K_Count_on_from_any_number, Exit ticket 2: "Start at 4. Count on 3. Where do you end? / I end at ." (matched "Count on"): count on a number of steps (addition), not a number track.
- K K_The_number_line, We Do 1: "Circle the number 8. / 0, 1, 2, 3, 4, 5. Keep counting." (matched "Keep counting"): find a number, not a number track.
- K K_Understand_14_15_and_16, We Do 2: "Find the missing number. / 10 + = 15" (matched "missing number"): missing addend (10 + ? = 15), not a number track.
- K K_Understand_14_15_and_16, You Do 6: "Find the missing number. / 10 + = 14" (matched "missing number"): missing addend (10 + ? = 15), not a number track.
- K K_Understand_14_15_and_16, You Do 10: "Find the missing number. / 10 + = 16" (matched "missing number"): missing addend (10 + ? = 15), not a number track.
- K K_Understand_14_15_and_16, Exit ticket 2: "Find the missing number. / 10 + = 15" (matched "missing number"): missing addend (10 + ? = 15), not a number track.
- K K_Count_by_making_groups_of_tens, Check 2: "Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- K K_Groups_of_tens_and_ones, Check 3: "Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G1 G1_10s_on_the_number_line_to_100, Check 1: "Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G1 G1_Count_on_to_120, We Do 5: "Start at 89. Count on 7. Write where you land. / I land on ." (matched "Count on"): count on a number of steps (addition), not a number track.
- G1 G1_Count_on_to_120, You Do 9: "Start at 100. Count on 10. Circle where you land. / 120 109 110 111" (matched "Count on"): count on a number of steps (addition), not a number track.
- G1 G1_Count_in_2s_5s_and_10s, You Do 8: "Circle the number that does not belong. / Count in 2s: 2 4 6 9 10 Count in 5s: 15 20 26 30 35" (matched "Count in 2"): reasoning, not a number track.
- G1 G1_Count_in_3s, You Do 10: "Count in 2s from 2 to 20. Count in 3s from 3 to 18. Which numbers are in both counts? / , ," (matched "Count in 2"): reasoning, not a number track.
- G2 G2_Represent_numbers_to_100, Check 1: "Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G2 G2_Hundreds, Check 1: "How many? Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G2 G2_Hundreds, Check 3: "Count in 100s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G2 G2_Hundreds, I Do 1: "What number is shown? Count in 100s." (matched "Count in 1"): place value (hundreds), not a number track.
- G2 G2_Hundreds, We Do 1: "What number is shown? Count in 100s. / 100, 200, 300," (matched "Count in 1"): place value (hundreds), not a number track.
- G2 G2_Represent_numbers_to_1000, Check 1: "How many? Count in 10s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G2 G2_Represent_numbers_to_1000, Check 2: "How many? Count in 100s. [PIC]" (matched "Count in 1"): count a picture in tens or hundreds (how many), not a number track.
- G2 G2_Count_in_50s, I Do 1: "Each box has 50 pencils. Count in 50s. How many pencils? / There are pencils." (matched "Count in 5"): count objects, not a number track.
- G2 G2_Count_in_50s, I Do 2: "Count in 5s. Then count in 50s. What do you see? / Under 15 is . Under 25 is ." (matched "Count in 5"): reasoning, not a number track.
- G2 G2_Count_in_50s, We Do 1: "Each box has 50 pencils. Count in 50s. How many pencils? / 50, 100, 150, 200," (matched "Count in 5"): count objects, not a number track.
- G2 G2_Number_line_to_100, I Do 1: "What are the missing numbers? / Each interval is worth" (matched "missing number"): number line: work out what each interval is worth.
- G2 G2_Number_line_to_100, I Do 2: "What are the missing numbers? / Each interval is worth" (matched "missing number"): number line: work out what each interval is worth.
- G2 G2_Number_line_to_100, We Do 1: "What are the missing numbers? / Start 0. End 40. There are 4 intervals. 40 ÷ 4 = 10. Each interval is worth 10" (matched "missing number"): number line: work out what each interval is worth.
- G2 G2_Number_line_to_100, We Do 2: "What are the missing numbers? / Each interval is worth" (matched "missing number"): number line: work out what each interval is worth.
- G2 G2_Number_line_to_1000, I Do 1: "1. Write the missing numbers. 2. Complete. / Each interval is" (matched "missing number"): number line: work out what each interval is worth.
- G2 G2_Number_line_to_1000, I Do 3: "1. Complete. 2. Write the missing numbers. / Each interval is" (matched "missing number"): number line: work out what each interval is worth.
- G3 G3_Represent_numbers_to_1000, Check 2: "Count in 100s. 4 hundreds =" (matched "Count in 1"): place value (hundreds), not a number track.
- G3 G3_Partition_numbers_to_1000, You Do 10: "Find the missing numbers. / [PIC][PIC][PIC][PIC]" (matched "missing number"): partition (missing parts), not a number track.
- G4 G4_Numbers_to_1000000, Check 2: "What comes after ten thousands? Circle. hundred thousands millions" (matched "What comes after"): place value names, not a number track.

**tensones** rule `Write the number shown|tens and .*ones|Write the number\.? \| \[PIC\]|How many .*(blocks|counters)\?|The number is` (20):

- K K_Count_objects, Exit ticket 2: "1 space is empty. How many counters? / There are counters." (matched "How many counters?"): count objects, not tens and ones.
- K K_Represent_objects, You Do 1: "How many counters? Write the number." (matched "How many counters?"): count objects, not tens and ones.
- K K_Represent_objects, You Do 2: "How many counters? Write the number." (matched "How many counters?"): count objects, not tens and ones.
- K K_Represent_objects, You Do 3: "How many counters? Write the number." (matched "How many counters?"): count objects, not tens and ones.
- K K_Represent_objects, Exit ticket 2: "How many counters? Write the number." (matched "How many counters?"): count objects, not tens and ones.
- K K_Understand_20, Exit ticket 1: "Complete the sentence. / 20 is tens and ones." (matched "tens and ones"): say the tens and ones of a number (reverse), not write the number shown.
- K K_Groups_of_tens_and_ones, You Do 6: "Complete. Use the picture to help. / 2 tens and 10 ones =" (matched "tens and 10 ones"): more than 9 of a place (regroup), not tens and ones.
- G1 G1_Use_a_place_value_chart, Check 2: "43 is tens and ones" (matched "tens and ones"): say the tens and ones of a number (reverse), not write the number shown.
- G1 G1_Partition_numbers_to_100, We Do 3: "Complete the sentence. / 79 has tens and ones." (matched "tens and ones"): say the tens and ones of a number (reverse), not write the number shown.
- G1 G1_Partition_numbers_to_100, You Do 6: "Complete the sentences. / 93 has tens and ones. has 8 tens and 5 ones." (matched "tens and ones. has 8 tens and 5 ones"): say the tens and ones of a number (reverse), not write the number shown.
- G1 G1_Write_numbers_to_100_in_words, I Do 1: "76 is 7 tens and 6 ones. Write 76 in words. Use the word bank." (matched "tens and 6 ones"): number words, not tens and ones.
- G1 G1_Flexibly_partition_numbers_to_100, We Do 1: "1 ten is broken into 10 ones. Complete. / 47 = 40 + 7. Break 1 ten: 3 tens and 17 ones. 47 = 30 +" (matched "tens and 17 ones"): exchange a ten (flexible), not tens and ones.
- G1 G1_Flexibly_partition_numbers_to_100, You Do 7: "2 tens and 15 ones. Which number is it? Circle it. / a) 215 b) 35 c) 25" (matched "tens and 15 ones"): more than 9 of a place (regroup), not tens and ones.
- G1 G1_Compare_numbers, Check 1: "Write the tens and ones in 45. [PIC] tens ones" (matched "tens and ones in 45. [PIC] tens ones"): say the tens and ones of a number (reverse), not write the number shown.
- G2 G2_Represent_numbers_to_100, We Do 3: "Exchange 1 ten for 10 ones. Complete. / 41 = 4 tens and one 41 = 3 tens and ones" (matched "tens and one 41 = 3 tens and ones"): exchange a ten (flexible), not tens and ones.
- G2 G2_Represent_numbers_to_100, You Do 5: "Exchange 1 ten for 10 ones. Complete. / 47 = 4 tens and ones 47 = 3 tens and ones" (matched "tens and ones 47 = 3 tens and ones"): exchange a ten (flexible), not tens and ones.
- G2 G2_Represent_numbers_to_100, You Do 8: "Use the cards 7, 0 and 2. Make the smallest 2-digit number. / 7 0 2 The number is ." (matched "The number is"): an open task, not tens and ones.
- G2 G2_Represent_numbers_to_1000, We Do 4: "The number is 327. Some pieces are hidden. Find the hidden pieces. / hundred ten ones" (matched "The number is"): find the hidden pieces (missing part), not tens and ones.
- G2 G2_Represent_numbers_to_1000, You Do 6: "The number is 573. Some pieces are hidden. Find the hidden pieces. / hundreds tens ones" (matched "The number is"): find the hidden pieces (missing part), not tens and ones.
- G2 G2_Hundreds_tens_and_ones, You Do 8: "Omar has 4 hundreds, 21 tens and 14 ones. What is Omar’s number?" (matched "tens and 14 ones"): more than 9 of a place (regroup), not tens and ones.

**partition** rule `\bPartition\b|expanded form|= \s*\+|Find the whole` (16):

- K K_Partition_into_tens_and_ones, I Do 2: "The parts are 1 and 30. Find the whole. / is the whole." (matched "Find the whole"): find the whole from its parts (inverse), not partition.
- K K_Partition_into_tens_and_ones, Exit ticket 2: "Find the whole." (matched "Find the whole"): find the whole from its parts (inverse), not partition.
- G1 G1_Partition_numbers_to_100, You Do 7: "Find the whole. / 50 + 9 =" (matched "Find the whole"): find the whole from its parts (inverse), not partition.
- G1 G1_Partition_numbers_to_100, You Do 10: "Use 2 cards. Make a number. Partition it. / = +" (matched "Partition"): an open task, not partition.
- G1 G1_Flexibly_partition_numbers_to_100, You Do 4: "Partition 45 in 2 ways. / 45 = 40 + 45 = 30 +" (matched "Partition"): flexible partition (not place value parts).
- G1 G1_Flexibly_partition_numbers_to_100, You Do 5: "Partition 63 in 2 ways. / 63 = 50 + 63 = 40 +" (matched "Partition"): flexible partition (not place value parts).
- G1 G1_Flexibly_partition_numbers_to_100, You Do 8: "Find the missing number. / 81 = + 21" (matched "= +"): flexible partition (not place value parts).
- G1 G1_Flexibly_partition_numbers_to_100, Exit ticket 1: "Partition 53 in 2 ways. / 53 = 50 + 53 = 40 +" (matched "Partition"): flexible partition (not place value parts).
- G2 G2_Partition_numbers_to_100, I Do 2: "Break 1 ten into 10 ones. Partition 53 a new way. / 53 = 40 +" (matched "Partition"): flexible partition (not place value parts).
- G2 G2_Partition_numbers_to_100, You Do 5: "Find the whole. / 70 + 4 =" (matched "Find the whole"): find the whole from its parts (inverse), not partition.
- G2 G2_Partition_numbers_to_100, You Do 7: "Find the missing numbers. / 62 = 50 + 62 = + 32" (matched "= +"): flexible partition (not place value parts).
- G2 G2_Partition_numbers_to_100, You Do 9: "Find 3 ways to partition 45. / 45 = 40 + 45 = 30 + 45 = 20 +" (matched "partition"): flexible partition (not place value parts).
- G2 G2_Partition_numbers_to_1000, You Do 8: "Find the whole. / = 700 + 5 = 60 + 2 + 400" (matched "Find the whole"): find the whole from its parts (inverse), not partition.
- G2 G2_Flexible_partitioning_of_numbers_to_1000, I Do 1: "Exchange 1 hundred for 10 tens. Complete. / 234 = 200 + 30 + 4 234 = + + 4" (matched "= +"): flexible partition (not place value parts).
- G2 G2_Flexible_partitioning_of_numbers_to_1000, You Do 9: "Partition 352 in 2 new ways. / 352 = + + 352 = + +" (matched "Partition"): flexible partition (not place value parts).
- G3 G3_Partition_numbers_to_1000, You Do 9: "Use all 3 cards. Make a number greater than 500. Partition it. / [PIC][PIC]" (matched "Partition"): an open task, not partition.

**round** rule `\bRound [\d,]+|rounds to|nearest (10|100|1,000)` (16):

- G3 G3_Round_to_the_nearest_100, You Do 7: "What is the smallest and the greatest whole number that rounds to 400? / smallest greatest" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G3 G3_Round_to_nearest_10_100_or_1000, You Do 6: "Circle the numbers that round to 5,000 to the nearest 1,000. / 4,499 4,500 4,950 5,050 5,499 5,500" (matched "nearest 1,000"): find a number that rounds to a given number (inverse), not round.
- G3 G3_Round_to_nearest_10_100_or_1000, You Do 7: "Fatima rounds 4,549 to 4,550. Then she rounds 4,550 to 4,600. Does 4,549 round to 4,600 to the nearest 100? / " (matched "nearest 10"): find a number that rounds to a given number (inverse), not round.
- G3 G3_Round_to_nearest_10_100_or_1000, You Do 8: "A number rounds to 2,600 to the nearest 100. It rounds to 3,000 to the nearest 1,000. What could the number be" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_to_nearest_10_100_or_1000, We Do 3: "Circle all the numbers that round to 650 (nearest 10). / 653 655 645 545 648 641" (matched "nearest 10"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_to_nearest_10_100_or_1000, You Do 5: "Circle all the numbers that round to 5,400 (nearest 100). / 5,430 5,450 5,380 5,340 5,425 5,325" (matched "nearest 10"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_to_nearest_10_100_or_1000, You Do 9: "A number rounds to 370 (nearest 10). What are the smallest and the greatest whole numbers it can be? / smalles" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_within_100000, We Do 4: "Circle all the numbers that round to 90,000 (nearest 10,000). / 84,999 85,000 91,500 95,000" (matched "nearest 10"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_within_100000, You Do 6: "Which number rounds to 40,000 (nearest 10,000)? Circle. / a) 34,999 b) 35,000 c) 45,000 d) 46,000" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_within_100000, You Do 8: "A number rounds to 90,000 (nearest 10,000). What are the smallest and the greatest whole numbers? / smallest: " (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_within_1000000, You Do 7: "Circle the number that rounds to 300,000 (nearest 100,000). / a) 249,999 b) 351,000 c) 275,600 d) 350,000" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G4 G4_Round_within_1000000, You Do 9: "A number rounds to 600,000 to the nearest 100,000. Write the smallest and greatest whole numbers it can be. / " (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G5 G5_Round_any_integer, We Do 4: "Circle all the numbers that round to 38,000 (nearest 1,000). / 37,500 38,499 38,500 37,499 38,050" (matched "nearest 1,000"): find a number that rounds to a given number (inverse), not round.
- G5 G5_Round_any_integer, You Do 6: "Which rounds to 500,000 (nearest 100,000)? Circle it. / a) 449,999 b) 550,000 c) 512,300" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G5 G5_Round_any_integer, You Do 7: "It rounds to 14,000 (nearest 1,000). Write all the digits that work. / 14, 00" (matched "rounds to"): find a number that rounds to a given number (inverse), not round.
- G5 G5_Round_any_integer, You Do 8: "Find the greatest whole number that rounds to 70,000 (nearest 10,000)." (matched "rounds to"): find a number that rounds to a given number (inverse), not round.

**compare** rule `[<>]|or =|Which (number )?is (greater|less|bigger|smaller)|Circle the (bigger|greater|smaller)` (13):

- K K_Less_than_greater_than_equal_to, You Do 8: "Circle all the numbers that make it true. / 6 < 3 7 9 6" (matched "<"): find a missing number or digit to make it true, not compare.
- K K_Compare_numbers, Check 3: "Circle the sign for less than . < > =" (matched "<"): name a sign, not compare.
- K K_Compare_numbers, We Do 5: "Write a number. Make 4 > ___ true. / 4 >" (matched ">"): find a missing number or digit to make it true, not compare.
- G1 G1_Compare_numbers, We Do 5: "Write <, > or =. / 60 + 7 87 5 tens 1 one 2 tens 8 ones" (matched "<"): compare an expression with a number, not two numbers.
- G1 G1_Compare_numbers, You Do 8: "Write <, > or =. / 50 50 + 7 40 + 5 45 10 + 20 10 + 16" (matched "<"): compare an expression with a number, not two numbers.
- G2 G2_Compare_numbers_to_1000, You Do 6: "Write <, > or =. / 392 300 + 90 + 2" (matched "<"): compare an expression with a number, not two numbers.
- G2 G2_Compare_numbers_to_1000, You Do 9: "Write a digit to make it true. / 621 > 6 4" (matched ">"): find a missing number or digit to make it true, not compare.
- G4 G4_Compare_and_order_numbers_to_100000, You Do 5: "Write <, > or =. / 4,000 + 10,000 13,000" (matched "<"): compare an expression with a number, not two numbers.
- G4 G4_Compare_and_order_numbers_to_100000, You Do 7: "Write a digit to make it true. / 6,473 > 6, 73" (matched ">"): find a missing number or digit to make it true, not compare.
- G4 G4_Compare_and_order_numbers_to_1000000, You Do 3: "Write <, > or =. / 600,000 599,999 40,000 + 6 40,006" (matched "<"): compare an expression with a number, not two numbers.
- G4 G4_Compare_and_order_numbers_to_1000000, You Do 7: "Write a digit to make it true. / 43 ,500 > 438,500 9 5,000 < 915,000" (matched ">"): find a missing number or digit to make it true, not compare.
- G5 G5_Compare_and_order_any_integers, We Do 3: "Write a digit to make it true. / 127,345 > 12 ,345" (matched ">"): find a missing number or digit to make it true, not compare.
- G5 G5_Compare_and_order_any_integers, You Do 8: "Write a digit to make it true. Find all the digits. / 5, 48,000 > 5,648,000" (matched ">"): find a missing number or digit to make it true, not compare.

**moreless** rule `\b(1|10|100|1,000|10,000|100,000) (more|less)\b` (13):

- K K_1_more, We Do 5: "Write the missing number. / 1 more than is 5." (matched "1 more"): find the start number (inverse), not 1 more or 1 less.
- K K_1_more, You Do 10: "Write the missing number. / 1 more than is 9." (matched "1 more"): find the start number (inverse), not 1 more or 1 less.
- K K_1_more, Exit ticket 2: "Write the missing number. / 1 more than is 4." (matched "1 more"): find the start number (inverse), not 1 more or 1 less.
- K K_1_less, You Do 10: "1 less each time. Write the numbers." (matched "1 less"): count back or on (a sequence), not one step.
- K K_1_more_and_1_less, You Do 10: "Complete the sentence. / 1 less than is 1 more than ." (matched "1 less"): find the start number (inverse), not 1 more or 1 less.
- K K_Count_from_20_to_50, I Do 1: "Count forwards. 1 more each time. Complete the number track. / After 20:" (matched "1 more"): count back or on (a sequence), not one step.
- K K_20_30_40_and_50, You Do 6: "Ali has 2 tens. Noor has 1 more ten than Ali. What is Noor's number? / Noor:" (matched "1 more"): 1 more ten = 10 more, written as tens (the rule read it as 1 more).
- K K_20_30_40_and_50, Exit ticket 2: "Omar has 4 tens. Khalid has 1 more ten than Omar. What is Khalid's number? / Khalid:" (matched "1 more"): 1 more ten = 10 more, written as tens (the rule read it as 1 more).
- K K_1_more_1_less, You Do 9: "Fill in the missing numbers. / 1 more than is 24. 1 less than is 27." (matched "1 more"): find the start number (inverse), not 1 more or 1 less.
- K K_1_more_1_less, Exit ticket 2: "What is 1 more than 34? Which digit changed? / 1 more: The tens ones digit changed." (matched "1 more"): name the digit that changes (reasoning).
- G2 G2_Find_1_10_or_100_more_or_less, You Do 6: "What is 100 more than 718? Circle the digit that changes. / 100 more: ones tens hundreds" (matched "100 more"): name the digit that changes (reasoning).
- G2 G2_Find_1_10_or_100_more_or_less, You Do 7: "Complete. / 10 more than is 297" (matched "10 more"): find the start number (inverse), not 1 more or 1 less.
- G2 G2_Find_1_10_or_100_more_or_less, Exit ticket 2: "1. Complete. 2. Circle the digit that changes. / is 1 less than 699 ones tens hundreds" (matched "1 less"): name the digit that changes (reasoning).

**order** rule `smallest to greatest|greatest to smallest|in order|\bOrder\b` (7):

- K K_Order_objects_and_numbers, You Do 8: "The order is 2, ___, 8. Circle all the numbers that fit. / 1 5 7 9" (matched "order"): reasoning or an open task, not ordering.
- G1 G1_Order_objects_and_numbers, You Do 1: "Count each group. Write the numbers from smallest to greatest. / , ," (matched "smallest to greatest"): count groups, then order (two skills).
- G1 G1_Order_objects_and_numbers, You Do 2: "Count each group. Write the numbers from smallest to greatest. / , ," (matched "smallest to greatest"): count groups, then order (two skills).
- G1 G1_Order_objects_and_numbers, You Do 3: "Count each group. Write the numbers from smallest to greatest. / , ," (matched "smallest to greatest"): count groups, then order (two skills).
- G1 G1_Order_objects_and_numbers, You Do 10: "Use two cards to make a number. Make 3 different numbers. Write them from smallest to greatest. / , ," (matched "smallest to greatest"): reasoning or an open task, not ordering.
- G2 G2_Order_numbers_to_1000, We Do 5: "Which list is in ascending order? Circle it. / a) 123, 132, 213 b) 312, 231, 123 c) 132, 123, 213" (matched "order"): reasoning or an open task, not ordering.
- G2 G2_Order_numbers_to_1000, You Do 7: "The numbers are in ascending order. Write the missing digit. / 325, 3 5, 345" (matched "order"): reasoning or an open task, not ordering.

**times10** rule `(×|÷) ?(10|100|1,000)\b|one-tenth|10 times (the size|greater)|times the size` (6):

- G4 G4_Powers_of_10, We Do 3: "Complete. / 430 is times the size of 43." (matched "times the size"): find the factor (inverse), not × or ÷ 10.
- G4 G4_Powers_of_10, You Do 8: "Circle all the numbers that are 10 times the size of a number in the box: 8, 15, 120. / 80 150 1,200 18" (matched "10 times the size"): reasoning, not × or ÷ 10.
- G4 G4_Number_line_to_1000000, We Do 1: "Write the number at the arrow. / 500,000 ÷ 10 = 50,000. Each interval is worth 50,000. The arrow points to ." (matched "÷ 10"): number line: the number at the arrow, not × or ÷ 10.
- G5 G5_Powers_of_10, You Do 6: "Circle all the ways to make 4,700 from 47. / × 100 × 10 × 10 × 20 × 1,000 ÷ 10" (matched "× 100"): reasoning, not × or ÷ 10.
- G5 G5_Powers_of_10, You Do 7: "Complete. / × 100 = 52,000 ÷ 10 = 306" (matched "× 100"): find the start number (inverse), not × or ÷ 10.
- G5 G5_Powers_of_10, Exit ticket 2: "Is 46 × 10 × 10 the same as 46 × 20? Circle Yes or No. / Yes No 46 × 10 × 10 = 46 × 20 =" (matched "× 10"): reasoning, not × or ÷ 10.

**sequence** rule `Complete the number line` (4):

- G2 G2_Number_line_to_100, You Do 3: "Complete the number line. / Each interval is worth" (matched "Complete the number line"): number line: work out what each interval is worth.
- G3 G3_Number_line_to_1000, I Do 1: "Complete the number line. / ÷ = each" (matched "Complete the number line"): number line: work out what each interval is worth.
- G3 G3_Number_line_to_1000, We Do 1: "Complete the number line. / The difference is 500. There are 5 intervals. 500 ÷ 5 = 100 each." (matched "Complete the number line"): number line: work out what each interval is worth.
- G3 G3_Number_line_to_1000, We Do 2: "Complete the number line. / ÷ = each" (matched "Complete the number line"): number line: work out what each interval is worth.

**numwords** rule `numeral for` (2):

- G2 G2_Read_write_numbers_to_1000, We Do 4: "Write the numeral for 600 + 5." (matched "numeral for"): expanded form to a numeral, not number words.
- G2 G2_Read_write_numbers_to_1000, You Do 7: "Write the numeral for 40 + 7 + 900." (matched "numeral for"): expanded form to a numeral, not number words.

### Right type, but different (examples, 3 per kind and type)

- choose, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Order_objects_and_numbers, Check 1: "Which number is greater? Circle it. 4 6": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, We Do 1: "Count the ducks. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 1: "Count the fish. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 2: "Count the cars. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, We Do 3: "Circle the value of the 6 in 462. | 462 6 60 600": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, Exit ticket 2: "Circle the value of the 3 in 390. | 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Flexible_partitioning_of_numbers_to_1000, Check 2: "Circle the value of the 3 in 234. 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, We Do 3: "Circle 1 more than 6.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 5: "Circle 1 more than 1.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 7: "Which is 1 more than 7? Circle it. | 6 8 9": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numberline: G1 G1_10s_on_the_number_line_to_100, Exit ticket 2: "The line starts at 20. Circle the number the arrow is on. | 50 60": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numwords: G2 G2_Read_write_numbers_to_1000, We Do 5: "Circle the numeral for six hundred fifty. | 615 650 6050": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, You Do 6: "Round 21,075 to the nearest 1,000. Circle the answer. | a) 20,000 b) 21,000 c) 2": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, Exit ticket 2: "Round 8,500 to the nearest 1,000. Circle the answer. | a) 8,000 b) 8,500 c) 9,00": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_within_1000000, We Do 4: "Round 82,519 to the nearest 1,000. Circle the answer. | a) 82,000 b) 83,000 c) 8": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Represent_9_and_10, We Do 5: "Find the missing number card.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, Check 1: "Count on. Circle what comes next. [PIC][PIC][PIC]": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, I Do 1: "The children count around the circle. What comes after 10?": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G1 G1_Count_objects_to_100_by_making_10s, I Do 2: "Circle groups of 10. Count. | groups of 10 and more The number is .": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G2 G2_Represent_numbers_to_100, You Do 6: "Which number is 8 tens and 5 ones? Circle it. | a) 58 b) 85 c) 805": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G4 G4_Powers_of_10, You Do 6: "Which number is 100 times the size of 35? Circle. | a) 350 b) 3,500 c) 35,000 d)": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G5 G5_Powers_of_10, You Do 5: "Circle the number that is 1,000 times the size of 85. | a) 850 b) 8,500 c) 85,00": the original asks to circle or point; regenerated asks to write in boxes.
- picture, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": regenerated has a picture, original has none.
- picture, digitvalue: G4 G4_Numbers_to_10000, Exit ticket 1: "What is the value of the 7 in 7,004?": original has a picture, regenerated has none.
- picture, digitvalue: G4 G4_Numbers_to_1000000, Exit ticket 1: "What is the value of the 4 in 245,812?": original has a picture, regenerated has none.
- picture, digitvalue: G4 G4_Place_value_10_times_and_one_tenth, Check 1: "Write the value of the 4. [PIC]": original has a picture, regenerated has none.
- picture, moreless: K K_1_less, You Do 6: "Circle 1 less than 10. | 11 9 8": regenerated has a picture, original has none.
- picture, moreless: K K_1_less, Exit ticket 2: "Find 1 less than 9. | 1 less than 9 is .": regenerated has a picture, original has none.
- picture, moreless: K K_The_number_line, Check 2: "1 more than 8 is": regenerated has a picture, original has none.
- picture, numwords: G2 G2_Read_write_numbers_to_1000, We Do 2: "Write the numeral for four hundred twenty-three.": original has a picture, regenerated has none.
- picture, numwords: G4 G4_Numbers_to_1000000, Exit ticket 2: "Write the numeral for three hundred thousand, forty-two.": original has a picture, regenerated has none.
- picture, order: K K_Recognise_numbers_as_words, You Do 10: "Write the numerals in order. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, I Do 2: "Order the cube trains from greatest to smallest. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, We Do 3: "Order from smallest to greatest. | , ,": original has a picture, regenerated has none.
- picture, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, You Do 5: "Write 52 in expanded form. | 52 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, Exit ticket 1: "Write 68 in expanded form. | 68 = +": regenerated has a picture, original has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 1: "Round 73 to the nearest 10. | 73 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 2: "Round 75 to the nearest 10. | 75 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 3: "Round 144 to the nearest 10. | 144 rounds to": original has a picture, regenerated has none.
- picture, sequence: K K_Count_backwards_within_10, You Do 7: "What comes before 9? Circle it. | 10 8 7": regenerated has a picture, original has none.
- picture, sequence: K K_Count_backwards_within_10, Exit ticket 2: "What comes before 8? | Before 8 is .": regenerated has a picture, original has none.
- picture, sequence: K K_Count_from_20_to_50, Check 2: "What comes after 19?": regenerated has a picture, original has none.
- picture, tensones: K K_Groups_of_tens_and_ones, You Do 5: "Complete. | = 3 tens and 9 ones": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Use_a_place_value_chart, Check 1: "2 tens and 6 ones is": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Partition_numbers_to_100, Exit ticket 2: "Find the number. | has 5 tens and 8 ones.": regenerated has a picture, original has none.
- picture, times10: G3 G3_Number_line_to_1000, Check 2: "1,000 ÷ 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, Check 2: "Complete. 6 × 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, You Do 5: "What is one-tenth the size of 7,200? | one-tenth of 7,200 =": regenerated has a picture, original has none.
- range, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": original 5, regenerated 17.
- range, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": original 7, regenerated 17.
- range, compare: K K_Less_than_greater_than_equal_to, I Do 2: "Count. Write <, > or =. | 4 4": original 4, regenerated 17.
- range, count: PK PK_Find_6_7_and_8, I Do 1: "How many can you see?": original 8, regenerated 4.
- range, count: PK PK_Find_6_7_and_8, We Do 1: "How many can you see? Circle the number.": original 7, regenerated 4.
- range, count: PK PK_Find_6_7_and_8, We Do 3: "Count the pencils. How many?": original 8, regenerated 4.
- range, digitvalue: G2 G2_Partition_numbers_to_1000, Check 2: "What is the 3 worth in 38? 3 30": original 38, regenerated 506.
- range, digitvalue: G4 G4_Numbers_to_10000, Check 2: "What is the value of the 4 in 348?": original 348, regenerated 21,668.
- range, digitvalue: G4 G4_Numbers_to_10000, We Do 2: "What is the value of the 7 in each number? | 7,692: 1,074: 1,711:": original 7,692, regenerated 21,668.
- range, moreless: K K_1_more, You Do 5: "Circle 1 more than 1.": original 1, regenerated 6.
- range, moreless: K K_1_more, You Do 9: "Use the track. Find 1 more than 0. | 1 more than 0 is .": original 0, regenerated 6.
- range, moreless: K K_1_less, Check 2: "Find 1 more than 3. [PIC]": original 3, regenerated 6.
- range, numberline: K K_Use_a_number_line_to_20, I Do 1: "What number is the arrow pointing to? | The arrow points to .": original 8, regenerated 13.
- range, numberline: K K_Use_a_number_line_to_20, We Do 1: "What number is the arrow pointing to? | The arrow points to .": original 6, regenerated 13.
- range, numberline: K K_Use_a_number_line_to_20, You Do 1: "What number is the arrow pointing to? | The arrow points to .": original 3, regenerated 13.
- range, numwords: K K_Recognise_numbers_as_words, You Do 1: "Write the numeral for each word. | one ten": original 10, regenerated 48.
- range, numwords: K K_Recognise_numbers_as_words, You Do 2: "Write the numeral for each word. | four six": original 6, regenerated 48.
- range, numwords: K K_Recognise_numbers_as_words, You Do 3: "Write the numeral for each word. | two nine": original 9, regenerated 48.
- range, order: K K_Recognise_numbers_as_words, You Do 10: "Write the numerals in order. | , ,": original 3, regenerated 19.
- range, order: K K_Order_objects_and_numbers, I Do 2: "Order the cube trains from greatest to smallest. | , ,": original 9, regenerated 17.
- range, order: K K_Order_objects_and_numbers, We Do 3: "Order from smallest to greatest. | , ,": original 9, regenerated 19.
- range, partition: K K_Partition_into_tens_and_ones, I Do 1: "Partition 47 into tens and ones. Write the parts. | is a part and is a part.": original 47, regenerated 18.
- range, partition: K K_Partition_into_tens_and_ones, We Do 1: "Partition 26 into tens and ones. Write the parts. | 20 is a part and is a part.": original 26, regenerated 18.
- range, partition: K K_Partition_into_tens_and_ones, We Do 3: "Partition 35 into tens and ones.": original 35, regenerated 18.
- range, round: G3 G3_Round_to_the_nearest_10, I Do 1: "Round 73 to the nearest 10. | 73 rounds to": original 73, regenerated 763.
- range, round: G3 G3_Round_to_the_nearest_10, I Do 2: "Round 75 to the nearest 10. | 75 rounds to": original 75, regenerated 763.
- range, round: G3 G3_Round_to_the_nearest_10, We Do 1: "Round 86 to the nearest 10. | 86 is between 80 and 90. It is after halfway. 86 r": original 86, regenerated 763.
- range, sequence: PK PK_1_more, Check 2: "Which number comes next? [PIC][PIC][PIC] [PIC]": original 4, regenerated 8.
- range, sequence: PK PK_1_less, Check 1: "Count back. Which number is next? [PIC][PIC][PIC] [PIC]": original 2, regenerated 8.
- range, sequence: PK PK_1_less, We Do 3: "Count back: 5, 4, 3, 2, 1, blast off! What number is before 3?": original 5, regenerated 8.
- range, tensones: K K_Groups_of_tens_and_ones, I Do 1: "Count the pencils. Complete. | tens and ones": original 28, regenerated 16.
- range, tensones: K K_Groups_of_tens_and_ones, I Do 2: "Count the tens and ones. Complete. | tens and ones": original 47, regenerated 16.
- range, tensones: K K_Groups_of_tens_and_ones, We Do 1: "Count the pencils. Complete. | 10, 20, 30: 3 tens. 3 tens and ones": original 37, regenerated 16.
- range, times10: G3 G3_Number_line_to_1000, Check 2: "1,000 ÷ 10 =": original 1,000, regenerated 560.
- range, times10: G4 G4_Powers_of_10, Check 2: "Complete. 6 × 10 =": original 60, regenerated 960.
- range, times10: G4 G4_Powers_of_10, I Do 1: "What is 10 times the size of 513? What is 100 times the size? | 513 × 10 = 513 ×": original 51,300, regenerated 960.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 6: "Write <, > or =. | 0 3 9 10": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, Exit ticket 1: "Write <, > or =. | 4 4 3 7": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Composition_of_1_2_and_3, We Do 4: "Shake and drop 3 counters. How many red? How many yellow?": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Find_6_7_and_8, Exit ticket 1: "Count the dots. Point to the number.": the original asks for more than one answer; regenerated asks one.
- two asks, count: K K_Count_objects, I Do 1: "Count the cubes. Touch each one. | The last number I said was . There are in tot": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G2 G2_Partition_numbers_to_1000, You Do 6: "Write the value of the 3. | 137: 390:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_10000, We Do 2: "What is the value of the 7 in each number? | 7,692: 1,074: 1,711:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_100000, Exit ticket 1: "Write 58,036 in words. Write the value of the 5. | The 5 is worth .": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_and_1_less, You Do 8: "Write 1 less and 1 more than 15.": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 5: "What is 1 more and 1 less than 14? Use the track. | 1 more: · 1 less:": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 7: "Write 1 less and 1 more.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_50, You Do 6: "Write the numbers at the arrows.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, We Do 2: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, You Do 6: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 1: "Write the numeral for each word. | one ten": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 2: "Write the numeral for each word. | four six": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 3: "Write the numeral for each word. | two nine": the original asks for more than one answer; regenerated asks one.
- two asks, order: G1 G1_Order_objects_and_numbers, We Do 4: "Write as numbers, then from smallest to greatest. | forty-eight fourteen eighty-": the original asks for more than one answer; regenerated asks one.
- two asks, order: G2 G2_Order_numbers_to_1000, You Do 8: "Order from smallest to greatest. | 909 99 990 900 , , ,": the original asks for more than one answer; regenerated asks one.
- two asks, partition: K K_Partition_into_tens_and_ones, Exit ticket 1: "Partition 35 into tens and ones. | tens and ones": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Write_numbers_to_100_in_expanded_form, I Do 1: "How many tens? How many ones? Complete. | 53 = tens + ones 53 = +": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 4: "Round each number to the nearest 10. | 41 rounds to 79 rounds to 99 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 5: "Round each number to the nearest 10. | 712 rounds to 125 rounds to 697 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, Exit ticket 1: "Round each number to the nearest 10. Write it in the box. | 34 → 145 → 898 →": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_Count_within_20, You Do 4: "Count on. Then count back. Fill in the tracks.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, I Do 3: "Complete the number line. Count on and back.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, We Do 4: "Complete the number line.": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 1: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 2: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, We Do 1: "Write the number. | 2 full ten frames: 10, 20. The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G4 G4_Powers_of_10, I Do 1: "What is 10 times the size of 513? What is 100 times the size? | 513 × 10 = 513 ×": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, I Do 1: "Find 256 × 100. Then 256 × 1,000. | 256 × 100 = 256 × 1,000 =": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, We Do 1: "Find 314 × 100. Then 314 × 1,000. | 314 × 100 = 31,400. 314 × 1,000 =": the original asks for more than one answer; regenerated asks one.

Counting objects the lessons use that are not in the picture set: dots (8), pom-poms (8), beads (7), straws (5), bears (3), red (3), cups (2), can (2), starfish (2), bowls (1), spoons (1), candles (1), beanbags (1), bean (1), children (1), top (1), crabs (1), dogs (1), single (1), in (1).

<!-- end before -->

<!-- after -->
## After the fix

992 matched problems of 2,833 CPV lesson problems. **Wrong type: 0**. Right type with nothing to fix: 511. Right type but: range off 51, picture differs 244, asks to choose 120, asks more than one thing 159, object not in the picture set 51, engine could not make it 0.

| Type | Matched | Wrong type | Right, nothing to fix | Range off | Picture differs | Choose (circle) | Two or more asks |
|---|---|---|---|---|---|---|---|
| count | 198 | 0 | 128 | 1 | 0 | 63 | 6 |
| sequence | 175 | 0 | 115 | 16 | 12 | 15 | 23 |
| round | 96 | 0 | 7 | 2 | 64 | 4 | 33 |
| compare | 95 | 0 | 41 | 13 | 40 | 15 | 16 |
| moreless | 92 | 0 | 54 | 0 | 27 | 9 | 8 |
| tensones | 90 | 0 | 67 | 1 | 6 | 2 | 15 |
| partition | 66 | 0 | 36 | 0 | 20 | 0 | 15 |
| numberline | 60 | 0 | 31 | 1 | 0 | 1 | 27 |
| order | 52 | 0 | 17 | 1 | 33 | 0 | 2 |
| times10 | 32 | 0 | 9 | 12 | 17 | 2 | 6 |
| digitvalue | 28 | 0 | 5 | 0 | 23 | 8 | 4 |
| numwords | 8 | 0 | 1 | 4 | 2 | 1 | 4 |

### Every wrong match

Grouped by the rule that matched it. Each line: grade, lesson, part and number, the problem, what it really is.

### Right type, but different (examples, 3 per kind and type)

- choose, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Order_objects_and_numbers, Check 1: "Which number is greater? Circle it. 4 6": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, We Do 1: "Count the ducks. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 1: "Count the fish. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 2: "Count the cars. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, We Do 3: "Circle the value of the 6 in 462. | 462 6 60 600": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, Exit ticket 2: "Circle the value of the 3 in 390. | 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Flexible_partitioning_of_numbers_to_1000, Check 2: "Circle the value of the 3 in 234. 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, We Do 3: "Circle 1 more than 6.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 5: "Circle 1 more than 1.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 7: "Which is 1 more than 7? Circle it. | 6 8 9": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numberline: G1 G1_10s_on_the_number_line_to_100, Exit ticket 2: "The line starts at 20. Circle the number the arrow is on. | 50 60": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numwords: G2 G2_Read_write_numbers_to_1000, We Do 5: "Circle the numeral for six hundred fifty. | 615 650 6050": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, You Do 6: "Round 21,075 to the nearest 1,000. Circle the answer. | a) 20,000 b) 21,000 c) 2": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, Exit ticket 2: "Round 8,500 to the nearest 1,000. Circle the answer. | a) 8,000 b) 8,500 c) 9,00": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_within_1000000, We Do 4: "Round 82,519 to the nearest 1,000. Circle the answer. | a) 82,000 b) 83,000 c) 8": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Represent_9_and_10, We Do 5: "Find the missing number card.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, Check 1: "Count on. Circle what comes next. [PIC][PIC][PIC]": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, I Do 1: "The children count around the circle. What comes after 10?": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G1 G1_Count_objects_to_100_by_making_10s, I Do 2: "Circle groups of 10. Count. | groups of 10 and more The number is .": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G2 G2_Represent_numbers_to_100, You Do 6: "Which number is 8 tens and 5 ones? Circle it. | a) 58 b) 85 c) 805": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G4 G4_Powers_of_10, You Do 6: "Which number is 100 times the size of 35? Circle. | a) 350 b) 3,500 c) 35,000 d)": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G5 G5_Powers_of_10, You Do 5: "Circle the number that is 1,000 times the size of 85. | a) 850 b) 8,500 c) 85,00": the original asks to circle or point; regenerated asks to write in boxes.
- picture, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, We Do 3: "Circle the value of the 6 in 462. | 462 6 60 600": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, You Do 6: "Write the value of the 3. | 137: 390:": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, Exit ticket 2: "Circle the value of the 3 in 390. | 3 30 300": regenerated has a picture, original has none.
- picture, moreless: K K_1_less, You Do 6: "Circle 1 less than 10. | 11 9 8": regenerated has a picture, original has none.
- picture, moreless: K K_1_less, Exit ticket 2: "Find 1 less than 9. | 1 less than 9 is .": regenerated has a picture, original has none.
- picture, moreless: K K_The_number_line, Check 2: "1 more than 8 is": regenerated has a picture, original has none.
- picture, numwords: G2 G2_Read_write_numbers_to_1000, We Do 2: "Write the numeral for four hundred twenty-three.": original has a picture, regenerated has none.
- picture, numwords: G4 G4_Numbers_to_1000000, Exit ticket 2: "Write the numeral for three hundred thousand, forty-two.": original has a picture, regenerated has none.
- picture, order: K K_Recognise_numbers_as_words, You Do 10: "Write the numerals in order. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, I Do 2: "Order the cube trains from greatest to smallest. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, We Do 3: "Order from smallest to greatest. | , ,": original has a picture, regenerated has none.
- picture, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, You Do 5: "Write 52 in expanded form. | 52 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, Exit ticket 1: "Write 68 in expanded form. | 68 = +": regenerated has a picture, original has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 1: "Round 73 to the nearest 10. | 73 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 2: "Round 75 to the nearest 10. | 75 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 3: "Round 144 to the nearest 10. | 144 rounds to": original has a picture, regenerated has none.
- picture, sequence: K K_Count_backwards_within_10, You Do 7: "What comes before 9? Circle it. | 10 8 7": regenerated has a picture, original has none.
- picture, sequence: K K_Count_backwards_within_10, Exit ticket 2: "What comes before 8? | Before 8 is .": regenerated has a picture, original has none.
- picture, sequence: K K_Count_from_20_to_50, Check 2: "What comes after 19?": regenerated has a picture, original has none.
- picture, tensones: K K_Groups_of_tens_and_ones, You Do 5: "Complete. | = 3 tens and 9 ones": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Use_a_place_value_chart, Check 1: "2 tens and 6 ones is": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Partition_numbers_to_100, Exit ticket 2: "Find the number. | has 5 tens and 8 ones.": regenerated has a picture, original has none.
- picture, times10: G3 G3_Number_line_to_1000, Check 2: "1,000 ÷ 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, Check 2: "Complete. 6 × 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, You Do 5: "What is one-tenth the size of 7,200? | one-tenth of 7,200 =": regenerated has a picture, original has none.
- range, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": original 5, regenerated 9.
- range, compare: K K_Less_than_greater_than_equal_to, I Do 2: "Count. Write <, > or =. | 4 4": original 4, regenerated 9.
- range, compare: K K_Less_than_greater_than_equal_to, You Do 1: "Count. Write <, > or =. | 5 3": original 5, regenerated 9.
- range, count: G1 G1_Count_on_to_120, Check 3: "Count the straws. [PIC]": original 100, regenerated 30.
- range, numberline: K K_Use_a_number_line_to_20, You Do 1: "What number is the arrow pointing to? | The arrow points to .": original 3, regenerated 6.
- range, numwords: K K_Recognise_numbers_as_words, You Do 1: "Write the numeral for each word. | one ten": original 10, regenerated 16.
- range, numwords: K K_Recognise_numbers_as_words, You Do 2: "Write the numeral for each word. | four six": original 6, regenerated 16.
- range, numwords: K K_Recognise_numbers_as_words, You Do 3: "Write the numeral for each word. | two nine": original 9, regenerated 16.
- range, order: K K_Recognise_numbers_as_words, You Do 10: "Write the numerals in order. | , ,": original 3, regenerated 9.
- range, round: G3 G3_Round_to_the_nearest_100, We Do 4: "Round 31 to the nearest 100. | 31 rounds to": original 31, regenerated 422.
- range, round: G3 G3_Round_to_the_nearest_100, Exit ticket 2: "Round 44 and 250 to the nearest 100. | 44 rounds to 250 rounds to": original 44, regenerated 422.
- range, sequence: PK PK_1_more, Check 2: "Which number comes next? [PIC][PIC][PIC] [PIC]": original 4, regenerated 6.
- range, sequence: PK PK_1_less, Check 1: "Count back. Which number is next? [PIC][PIC][PIC] [PIC]": original 2, regenerated 6.
- range, sequence: PK PK_1_less, We Do 3: "Count back: 5, 4, 3, 2, 1, blast off! What number is before 3?": original 5, regenerated 6.
- range, tensones: G1 G1_Use_a_place_value_chart, You Do 5: "Complete the sentences. | tens and ones The number is .": original 9, regenerated 13.
- range, times10: G4 G4_Powers_of_10, I Do 1: "What is 10 times the size of 513? What is 100 times the size? | 513 × 10 = 513 ×": original 51,300, regenerated 1,830.
- range, times10: G4 G4_Powers_of_10, We Do 1: "What is 100 times the size of 361? | 361 × 10 = 3,610. 361 × 100 =": original 36,100, regenerated 1,830.
- range, times10: G4 G4_Powers_of_10, You Do 3: "What is 10 times the size of 1,306?": original 13,060, regenerated 1,830.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 6: "Write <, > or =. | 0 3 9 10": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, Exit ticket 1: "Write <, > or =. | 4 4 3 7": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Composition_of_1_2_and_3, We Do 4: "Shake and drop 3 counters. How many red? How many yellow?": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Find_6_7_and_8, Exit ticket 1: "Count the dots. Point to the number.": the original asks for more than one answer; regenerated asks one.
- two asks, count: K K_Count_objects, I Do 1: "Count the cubes. Touch each one. | The last number I said was . There are in tot": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G2 G2_Partition_numbers_to_1000, You Do 6: "Write the value of the 3. | 137: 390:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_10000, We Do 2: "What is the value of the 7 in each number? | 7,692: 1,074: 1,711:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_100000, Exit ticket 1: "Write 58,036 in words. Write the value of the 5. | The 5 is worth .": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_and_1_less, You Do 8: "Write 1 less and 1 more than 15.": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 5: "What is 1 more and 1 less than 14? Use the track. | 1 more: · 1 less:": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 7: "Write 1 less and 1 more.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_50, You Do 6: "Write the numbers at the arrows.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, We Do 2: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, You Do 6: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 1: "Write the numeral for each word. | one ten": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 2: "Write the numeral for each word. | four six": the original asks for more than one answer; regenerated asks one.
- two asks, numwords: K K_Recognise_numbers_as_words, You Do 3: "Write the numeral for each word. | two nine": the original asks for more than one answer; regenerated asks one.
- two asks, order: G1 G1_Order_objects_and_numbers, We Do 4: "Write as numbers, then from smallest to greatest. | forty-eight fourteen eighty-": the original asks for more than one answer; regenerated asks one.
- two asks, order: G2 G2_Order_numbers_to_1000, You Do 8: "Order from smallest to greatest. | 909 99 990 900 , , ,": the original asks for more than one answer; regenerated asks one.
- two asks, partition: K K_Partition_into_tens_and_ones, Exit ticket 1: "Partition 35 into tens and ones. | tens and ones": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Write_numbers_to_100_in_expanded_form, I Do 1: "How many tens? How many ones? Complete. | 53 = tens + ones 53 = +": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 4: "Round each number to the nearest 10. | 41 rounds to 79 rounds to 99 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 5: "Round each number to the nearest 10. | 712 rounds to 125 rounds to 697 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, Exit ticket 1: "Round each number to the nearest 10. Write it in the box. | 34 → 145 → 898 →": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_Count_within_20, You Do 4: "Count on. Then count back. Fill in the tracks.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, I Do 3: "Complete the number line. Count on and back.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, We Do 4: "Complete the number line.": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 1: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 2: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, We Do 1: "Write the number. | 2 full ten frames: 10, 20. The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G4 G4_Powers_of_10, I Do 1: "What is 10 times the size of 513? What is 100 times the size? | 513 × 10 = 513 ×": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, I Do 1: "Find 256 × 100. Then 256 × 1,000. | 256 × 100 = 256 × 1,000 =": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, We Do 1: "Find 314 × 100. Then 314 × 1,000. | 314 × 100 = 31,400. 314 × 1,000 =": the original asks for more than one answer; regenerated asks one.

Counting objects the lessons use that are not in the picture set: dots (8), pom-poms (8), beads (7), straws (5), bears (3), red (3), cups (2), can (2), starfish (2), bowls (1), spoons (1), candles (1), beanbags (1), bean (1), children (1), top (1), crabs (1), dogs (1), single (1), in (1).

<!-- end after -->

## What changed, and what the after numbers say
- **The rules (`coverage.py`).** Two rules were too loose: `Count (on|back|in \d)` now needs whole words (it no longer matches "Count only"), and "Fill in the number line" / "Fill the gaps" now go to **sequence**, not numberline. Each type got an `EXCLUDE` list: the wording of the wrong matches above (part-whole, number bonds, subitizing, take-away stories, place value, halfway, estimating, inverse and reasoning problems). A problem that matches it stays "not yet": no corner button. That moves **318 problems** out (1,310 to 992 matched). They are the work for the new types in Job 2 (true or false, Tiny's mistakes, estimating) and later types (part-whole, number bonds).
- **The level.** Each matched problem now carries its own tier (`params.tier`). `coverage.py` reads the problem's own number (the count, the start number, the number to round, "4 tens and 5 ones" is 45). Then `Regen.tierFor(type, params, n)` picks the lowest tier whose problems are the same size. **Range off went from 509 to 51.**
- **The engine (`regen.js`), only additions.** Three tiers fill gaps the audit found:
  - **1 more / 1 less in the teens** (11 to 19, then 20 to 99).
  - **K count on to 10.**
  - **K count to 100, and PK past 20.**

  All the regen assessments still pass.
- **Wrong type 0 is partly circular.** The `EXCLUDE` lists were written from the same wrong matches. So I read the problems that changed type by hand ("Fill in the number line", "Fill the gaps") and a sample of 6 per type from the after list. All were the right skill. New lessons can still bring new wrong matches: run `audit.py` again after a big lesson push.
- **Still different, kept on purpose:**
  - **Range (51).**
    - K compare with 1 to 5 against 1 to 9: same tier, a band apart.
    - K compare of two teens: there is no teen tier. Adding one would break the easier-to-harder order the assessment checks, because two teens compare like 2-digit numbers with the same tens.
    - PK counting past 30.
    - G1 counting in 2s from 10.
    - × 10 then × 100 two-part problems: the second number is bigger.
    - K "numeral for each word" pairs.
  - **Picture (244).** Rounding lessons draw a number line and the round generator does not. Bare "1 more than" checks get blocks. Higher tiers of place value drop the place chart. **Question for Tim:** give round a number line picture? Recommended yes, the lessons always use one.
  - **Choose (120) and two asks (159).** Same skill, so they stay matched. The corner menu makes one problem with write-in boxes. A "choose" form (circle the answer) would match the 63 PK and K count checks better. It is a player look, so it needs mockups first.
  - **Objects (51).** The pictures have no pom-poms, beads, straws, dots, cups, bowls or spoons yet. These regenerate with other lesson objects.

## The 51 out of range, fixed (Job 2, 4 Dec)
After the rule fix, 51 matched problems were a size band away from their regenerated version. All 51 are fixed: **range off 0, wrong type 0, 983 matched**.
- **New tiers (`regen.js`, additions only; other grades keep their tier numbers):**
  - **compare:** PK and K start with numbers to 5 (the "far" and "near" tiers now use a number over 5); K compares two teens (13 and 19), after the 2-digit and 1-digit tier. 20 problems.
  - **sequence:** PK counts to 5 (lowest tier, so Easier is hidden there); PK and G1 get a track that ends in the teens (8 to 13, 10 to 20 in 2s, 3 to 18 in 3s). 18 problems.
  - **round:** to the nearest 100 or more, a number below the place rounds to 0 ("Round 31 to the nearest 100"). 2 problems.
  - **times10:** G4 and G5 get big round numbers, one tier per number of digits (100,000 ÷ 10, 3,000 × 100), only up to the grade's top number. 12 problems.
- **Reading the lesson problem (`coverage.py`):** a two-part × or ÷ problem ("10 times the size of 513? What is 100 times the size?") takes its operation and number from the first ask, from the prompt before the work line.
- **Moved to "not yet" (7), because they are another skill:** K "Write the numeral for each word" pairs to 10 (two asks below the teens), K "Write the numerals in order" (from word cards), G1 "Count the straws" (bundles of ten), and G1 "0 tens and 9 ones" (a 1-digit number; read from the lesson's answer).
- **Audit reading:** a number line arrow from 1 to 10 sits on the same 0 to 10 line, so it is not a range difference (1 problem).
- The checker's difficulty measure for compare now counts "a number over 5" and for × and ÷ the size of the bigger number first, so Easier < Same < Harder still holds for every code. `regen_test.js 60`: 0 failed.

<!-- range fix -->
## After the fix (range fix)

983 matched problems of 2,833 CPV lesson problems. **Wrong type: 0**. Right type with nothing to fix: 531. Right type but: range off 0, picture differs 243, asks to choose 120, asks more than one thing 155, object not in the picture set 48, engine could not make it 0.

| Type | Matched | Wrong type | Right, nothing to fix | Range off | Picture differs | Choose (circle) | Two or more asks |
|---|---|---|---|---|---|---|---|
| count | 195 | 0 | 126 | 0 | 0 | 63 | 6 |
| sequence | 175 | 0 | 127 | 0 | 12 | 15 | 23 |
| round | 96 | 0 | 7 | 0 | 64 | 4 | 33 |
| compare | 95 | 0 | 47 | 0 | 40 | 15 | 16 |
| moreless | 92 | 0 | 54 | 0 | 27 | 9 | 8 |
| tensones | 89 | 0 | 67 | 0 | 6 | 2 | 15 |
| partition | 66 | 0 | 36 | 0 | 20 | 0 | 15 |
| numberline | 60 | 0 | 32 | 0 | 0 | 1 | 27 |
| order | 51 | 0 | 17 | 0 | 32 | 0 | 2 |
| times10 | 32 | 0 | 12 | 0 | 17 | 2 | 6 |
| digitvalue | 28 | 0 | 5 | 0 | 23 | 8 | 4 |
| numwords | 4 | 0 | 1 | 0 | 2 | 1 | 0 |

### Every wrong match

Grouped by the rule that matched it. Each line: grade, lesson, part and number, the problem, what it really is.

### Right type, but different (examples, 3 per kind and type)

- choose, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": the original asks to circle or point; regenerated asks to write in boxes.
- choose, compare: K K_Order_objects_and_numbers, Check 1: "Which number is greater? Circle it. 4 6": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, We Do 1: "Count the ducks. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 1: "Count the fish. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, count: PK PK_Find_1_2_and_3, You Do 2: "Count the cars. Circle the number.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, We Do 3: "Circle the value of the 6 in 462. | 462 6 60 600": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Partition_numbers_to_1000, Exit ticket 2: "Circle the value of the 3 in 390. | 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, digitvalue: G2 G2_Flexible_partitioning_of_numbers_to_1000, Check 2: "Circle the value of the 3 in 234. 3 30 300": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, We Do 3: "Circle 1 more than 6.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 5: "Circle 1 more than 1.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, moreless: K K_1_more, You Do 7: "Which is 1 more than 7? Circle it. | 6 8 9": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numberline: G1 G1_10s_on_the_number_line_to_100, Exit ticket 2: "The line starts at 20. Circle the number the arrow is on. | 50 60": the original asks to circle or point; regenerated asks to write in boxes.
- choose, numwords: G2 G2_Read_write_numbers_to_1000, We Do 5: "Circle the numeral for six hundred fifty. | 615 650 6050": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, You Do 6: "Round 21,075 to the nearest 1,000. Circle the answer. | a) 20,000 b) 21,000 c) 2": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_to_nearest_10_100_or_1000, Exit ticket 2: "Round 8,500 to the nearest 1,000. Circle the answer. | a) 8,000 b) 8,500 c) 9,00": the original asks to circle or point; regenerated asks to write in boxes.
- choose, round: G4 G4_Round_within_1000000, We Do 4: "Round 82,519 to the nearest 1,000. Circle the answer. | a) 82,000 b) 83,000 c) 8": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Represent_9_and_10, We Do 5: "Find the missing number card.": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, Check 1: "Count on. Circle what comes next. [PIC][PIC][PIC]": the original asks to circle or point; regenerated asks to write in boxes.
- choose, sequence: PK PK_Continue_patterns_beyond_10_10_13, I Do 1: "The children count around the circle. What comes after 10?": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G1 G1_Count_objects_to_100_by_making_10s, I Do 2: "Circle groups of 10. Count. | groups of 10 and more The number is .": the original asks to circle or point; regenerated asks to write in boxes.
- choose, tensones: G2 G2_Represent_numbers_to_100, You Do 6: "Which number is 8 tens and 5 ones? Circle it. | a) 58 b) 85 c) 805": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G4 G4_Powers_of_10, You Do 6: "Which number is 100 times the size of 35? Circle. | a) 350 b) 3,500 c) 35,000 d)": the original asks to circle or point; regenerated asks to write in boxes.
- choose, times10: G5 G5_Powers_of_10, You Do 5: "Circle the number that is 1,000 times the size of 85. | a) 850 b) 8,500 c) 85,00": the original asks to circle or point; regenerated asks to write in boxes.
- picture, compare: K K_Fewer_more_same, Check 3: "Which number is bigger? Circle it. 2 5": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, Check 3: "Which number is smaller? Circle it. 4 7": regenerated has a picture, original has none.
- picture, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, We Do 3: "Circle the value of the 6 in 462. | 462 6 60 600": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, You Do 6: "Write the value of the 3. | 137: 390:": regenerated has a picture, original has none.
- picture, digitvalue: G2 G2_Partition_numbers_to_1000, Exit ticket 2: "Circle the value of the 3 in 390. | 3 30 300": regenerated has a picture, original has none.
- picture, moreless: K K_1_less, You Do 6: "Circle 1 less than 10. | 11 9 8": regenerated has a picture, original has none.
- picture, moreless: K K_1_less, Exit ticket 2: "Find 1 less than 9. | 1 less than 9 is .": regenerated has a picture, original has none.
- picture, moreless: K K_The_number_line, Check 2: "1 more than 8 is": regenerated has a picture, original has none.
- picture, numwords: G2 G2_Read_write_numbers_to_1000, We Do 2: "Write the numeral for four hundred twenty-three.": original has a picture, regenerated has none.
- picture, numwords: G4 G4_Numbers_to_1000000, Exit ticket 2: "Write the numeral for three hundred thousand, forty-two.": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, I Do 2: "Order the cube trains from greatest to smallest. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, We Do 3: "Order from smallest to greatest. | , ,": original has a picture, regenerated has none.
- picture, order: K K_Order_objects_and_numbers, You Do 4: "Order the cube trains from smallest to greatest. | , ,": original has a picture, regenerated has none.
- picture, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, You Do 5: "Write 52 in expanded form. | 52 = +": regenerated has a picture, original has none.
- picture, partition: G1 G1_Write_numbers_to_100_in_expanded_form, Exit ticket 1: "Write 68 in expanded form. | 68 = +": regenerated has a picture, original has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 1: "Round 73 to the nearest 10. | 73 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 2: "Round 75 to the nearest 10. | 75 rounds to": original has a picture, regenerated has none.
- picture, round: G3 G3_Round_to_the_nearest_10, I Do 3: "Round 144 to the nearest 10. | 144 rounds to": original has a picture, regenerated has none.
- picture, sequence: K K_Count_backwards_within_10, You Do 7: "What comes before 9? Circle it. | 10 8 7": regenerated has a picture, original has none.
- picture, sequence: K K_Count_backwards_within_10, Exit ticket 2: "What comes before 8? | Before 8 is .": regenerated has a picture, original has none.
- picture, sequence: K K_Count_from_20_to_50, Check 2: "What comes after 19?": regenerated has a picture, original has none.
- picture, tensones: K K_Groups_of_tens_and_ones, You Do 5: "Complete. | = 3 tens and 9 ones": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Use_a_place_value_chart, Check 1: "2 tens and 6 ones is": regenerated has a picture, original has none.
- picture, tensones: G1 G1_Partition_numbers_to_100, Exit ticket 2: "Find the number. | has 5 tens and 8 ones.": regenerated has a picture, original has none.
- picture, times10: G3 G3_Number_line_to_1000, Check 2: "1,000 ÷ 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, Check 2: "Complete. 6 × 10 =": regenerated has a picture, original has none.
- picture, times10: G4 G4_Powers_of_10, You Do 5: "What is one-tenth the size of 7,200? | one-tenth of 7,200 =": regenerated has a picture, original has none.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 5: "Write <, > or =. | five 5 8 2": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, You Do 6: "Write <, > or =. | 0 3 9 10": the original asks for more than one answer; regenerated asks one.
- two asks, compare: K K_Less_than_greater_than_equal_to, Exit ticket 1: "Write <, > or =. | 4 4 3 7": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Composition_of_1_2_and_3, We Do 4: "Shake and drop 3 counters. How many red? How many yellow?": the original asks for more than one answer; regenerated asks one.
- two asks, count: PK PK_Find_6_7_and_8, Exit ticket 1: "Count the dots. Point to the number.": the original asks for more than one answer; regenerated asks one.
- two asks, count: K K_Count_objects, I Do 1: "Count the cubes. Touch each one. | The last number I said was . There are in tot": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G2 G2_Partition_numbers_to_1000, You Do 6: "Write the value of the 3. | 137: 390:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_10000, We Do 2: "What is the value of the 7 in each number? | 7,692: 1,074: 1,711:": the original asks for more than one answer; regenerated asks one.
- two asks, digitvalue: G4 G4_Numbers_to_100000, Exit ticket 1: "Write 58,036 in words. Write the value of the 5. | The 5 is worth .": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_and_1_less, You Do 8: "Write 1 less and 1 more than 15.": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 5: "What is 1 more and 1 less than 14? Use the track. | 1 more: · 1 less:": the original asks for more than one answer; regenerated asks one.
- two asks, moreless: K K_1_more_1_less, You Do 7: "Write 1 less and 1 more.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_50, You Do 6: "Write the numbers at the arrows.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, We Do 2: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, numberline: K K_The_number_line_to_100, You Do 6: "Write the number at each arrow.": the original asks for more than one answer; regenerated asks one.
- two asks, order: G1 G1_Order_objects_and_numbers, We Do 4: "Write as numbers, then from smallest to greatest. | forty-eight fourteen eighty-": the original asks for more than one answer; regenerated asks one.
- two asks, order: G2 G2_Order_numbers_to_1000, You Do 8: "Order from smallest to greatest. | 909 99 990 900 , , ,": the original asks for more than one answer; regenerated asks one.
- two asks, partition: K K_Partition_into_tens_and_ones, Exit ticket 1: "Partition 35 into tens and ones. | tens and ones": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Partition_numbers_to_100, Exit ticket 1: "Partition 74. | 74 has tens and ones. 74 = +": the original asks for more than one answer; regenerated asks one.
- two asks, partition: G1 G1_Write_numbers_to_100_in_expanded_form, I Do 1: "How many tens? How many ones? Complete. | 53 = tens + ones 53 = +": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 4: "Round each number to the nearest 10. | 41 rounds to 79 rounds to 99 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, You Do 5: "Round each number to the nearest 10. | 712 rounds to 125 rounds to 697 rounds to": the original asks for more than one answer; regenerated asks one.
- two asks, round: G3 G3_Round_to_the_nearest_10, Exit ticket 1: "Round each number to the nearest 10. Write it in the box. | 34 → 145 → 898 →": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_Count_within_20, You Do 4: "Count on. Then count back. Fill in the tracks.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, I Do 3: "Complete the number line. Count on and back.": the original asks for more than one answer; regenerated asks one.
- two asks, sequence: K K_The_number_line_to_20, We Do 4: "Complete the number line.": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 1: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, I Do 2: "Write the number. | The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, tensones: G1 G1_Recognise_tens_and_ones, We Do 1: "Write the number. | 2 full ten frames: 10, 20. The number is .": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G4 G4_Powers_of_10, I Do 1: "What is 10 times the size of 513? What is 100 times the size? | 513 × 10 = 513 ×": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, I Do 1: "Find 256 × 100. Then 256 × 1,000. | 256 × 100 = 256 × 1,000 =": the original asks for more than one answer; regenerated asks one.
- two asks, times10: G5 G5_Powers_of_10, We Do 1: "Find 314 × 100. Then 314 × 1,000. | 314 × 100 = 31,400. 314 × 1,000 =": the original asks for more than one answer; regenerated asks one.

Counting objects the lessons use that are not in the picture set: dots (8), pom-poms (8), beads (7), bears (3), red (3), cups (2), can (2), starfish (2), straws (2), bowls (1), spoons (1), candles (1), beanbags (1), bean (1), children (1), top (1), crabs (1), dogs (1), single (1), in (1).

<!-- end range fix -->
