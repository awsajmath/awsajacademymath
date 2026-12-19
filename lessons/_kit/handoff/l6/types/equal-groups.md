# equal-groups: the problems (L6 type, CATALOG #38, other account)

180 problems after the design check fixes (19 Dec; 169 at the build): K 33, G1 79, G2 50, G3 15, G4 3. Modes: line 94, quick 40, full 33, pill 13. Catalog estimate 207 (K 34, G1 93, G2 50, G3 24, G4 3, G5 3): the difference is cards left to other types (sharing and grouping, doubles, money, arrays, tens) and picture-choice cards (below). No problem changed type and no other type's steps changed (all 19,798 problems dumped one grade at a time and diffed against /tmp/base: only untyped -> equal-groups).

The block sits in the TYPES 11-20 slot of lessons/player/cpa_types.js, so it only sees problems no earlier type takes (times-table-array keeps every card with a written fact such as 3 × 2 =).

## Kinds (approximate counts)
- groups in the card's picture (60): plates, rings, bags, boxes, dice or shoes read from the card's one picture (egRead: big closed shapes holding like objects; a plate's rim is part of the plate; touching parts of another shape kind or heavily overlapping parts make one object). Make it: "Put out a plate for each group on the card." (empty plates) / "Put the same counters on each plate as the card." / "Count the plates. That is the number of groups." / "Count the counters on 1 plate. That is how many in each group." / total: "Count in 6s, one plate at a time." (size given in the words or the × fact) or "Count all the counters, plate by plate.". See it: rings of dots; "Write how many rings. Write how many dots in 1 ring."; jumps of the given size; "Write the addition: the number in 1 ring, once for each ring, with + between."; "In the ×, the number of groups comes first. The number in each group comes next." No step names a number the student has to find. Only in lessons on equal groups and the early times tables (allow list in the block); the size in the words must match the picture or the problem is declined.
- repeated addition and groups from the words (55): "5 + 5 + 5 + 5 =", "3 + 3 + 3 + 3 = 12. Complete the sentence. equal groups of", "Write 3 + 3 + 3 + 3 with ×", "7 equal groups of 5", "3 equal groups. 6 in each group", "7 plates. 4 apples on each plate", "Draw 4 equal groups of 2", "5 plates. 0 on each plate". Make it: plates with the same number on each ("Put out a plate for each 3 in the addition" when the number of groups is asked); running count under the plates with the last in an empty box. See it: a number line from 0 with equal jumps (+5 on each), the end in an empty box; "Count the jumps. That is the number of groups." Quick: one See it step.
- equal or not (21): "Are the groups equal?", "Equal Unequal", "The groups look different", says-cards about equal groups. Make it: card's plates, "Line up the counters of each plate in a row, one row under the other." (rows on one left edge, a gold dashed line at the end of the first row), "Are all the rows the same length?"; See it: rings with an empty box under each. "Spread out or close, it does not matter." where the card says the groups look different.
- correspondence (17 + 5 missing number): "4 hats. 3 scarves.", "3 shirts. 2 shorts. How many outfits?", "A menu has 4 breads and 5 fillings". Make it: red counters for the first things, blue for the second, a row of blue counters for each red one, count the pairs in 3s row by row (last in a box). See it: a table, first things down the side, second across the top, a red and blue dot in every box, running count by row. Says-cards (4 + 3 = 7 outfits) end "Is it 7, as Mo says?". Missing number ("8 flavors ... 24 ways. How many sauces?"): 1 blue counter for each red, then 1 more, "Stop at 24 ways. Count the blue counters in 1 row."; See it: count up in 8s to 24, count the jumps.
- two sets to compare (3): "5 + 5 = 2 + 2 + 2 + 2 + 2", "10 + 10 and 5 + 5 + 5 + 5", "4 groups of 2. 2 groups of 4": both on plates (red, then blue), two number lines on one scale with the ends in boxes.
- make the groups equal (3): "Draw 1 more counter", "Draw the missing group": the added counters in gold.
- picture choice with numbers in the words (3): "Circle the picture that shows 5 groups of 3": plates, then "Look at each picture. Find 5 groups with 3 in each group."
- missing number with counters (2): g1 "Use counters. 3 × ☐ = 12" (deal 12 onto 3 plates), "☐ × 4 = 8" (fill plates with 4).

## The problems
| lesson | q | mode | problem |
|---|---|---|---|
| k-add-equal-groups | ido-0 | full | Count the groups. Add the groups. groups of 2 + 2 + 2 = |
| k-add-equal-groups | ido-1 | full | Add the groups. Count in 5s. 5 + 5 + 5 + 5 = |
| k-add-equal-groups | wedo-0 | full | Each rod is 10 cubes. Add the groups. 10 + 10 + 10 = |
| k-add-equal-groups | wedo-2 | line | Add the groups. Count in 2s. 2 + 2 + 2 + 2 + 2 = |
| k-add-equal-groups | wedo-3 | line | Jassim says: “Each plate has 2. There are 8 sweets.” Circle True or False. True False |
| k-add-equal-groups | youdo-0 | line | ★ Add the groups. 2 + 2 + 2 + 2 = |
| k-add-equal-groups | youdo-1 | line | ★ Add the groups. 5 + 5 = |
| k-add-equal-groups | youdo-2 | line | ★ Count the groups. Count in each group. groups of |
| k-add-equal-groups | youdo-3 | line | ★★ Add the groups. Count in 10s. 10 + 10 + 10 + 10 = |
| k-add-equal-groups | exit-0 | pill | Write the number sentence. + + = |
| k-add-equal-groups | youdo-4 | line | ★★ Write the number sentence. + + = |
| k-add-equal-groups | youdo-6 | line | ★★★ Laith says: “10 + 10 and 5 + 5 + 5 + 5 make the same total.” Circle True or False. Tru |
| k-add-equal-groups | youdo-7 | line | ★★★ There are 7 equal groups of 5. How many in all? Count in 5s. in all |
| k-add-equal-groups | exit-1 | line | Each hand has 5 fingers. How many fingers in all? 5 + 5 + 5 + 5 = |
| k-equal-parts | youdo-1 | line | ★ Are the groups equal? Circle. equalnot equal |
| k-equal-parts | youdo-3 | line | ★★ Are the groups equal? Circle. equalnot equal |
| k-equal-parts | exit-1 | line | Are the groups equal? Circle. YesNo |
| k-recognise-equal-groups | ido-0 | full | Are the groups equal? Circle Yes or No. YesNo |
| k-recognise-equal-groups | ido-1 | full | The groups look different. Are they equal? YesNo equal groups of |
| k-recognise-equal-groups | wedo-0 | full | Complete. equal groups of |
| k-recognise-equal-groups | wedo-1 | line | Are the groups equal? Circle Yes or No. YesNo |
| k-recognise-equal-groups | wedo-2 | line | Amal says: “The groups look different, so they are not equal.” Circle True or False. True  |
| k-recognise-equal-groups | wedo-3 | line | Draw 1 more counter to make the groups equal. |
| k-recognise-equal-groups | youdo-0 | line | ★ Are the groups equal? Circle Yes or No. YesNo |
| k-recognise-equal-groups | youdo-1 | line | ★ Complete. equal groups of |
| k-recognise-equal-groups | youdo-2 | line | ★ Are the groups equal? Circle Yes or No. YesNo |
| k-recognise-equal-groups | youdo-3 | line | ★★ Complete. equal groups of |
| k-recognise-equal-groups | exit-0 | pill | Are the groups equal? Circle Yes or No. YesNo |
| k-recognise-equal-groups | youdo-5 | line | ★★ Draw 2 dots on each plate. Make 3 equal groups of 2. |
| k-recognise-equal-groups | youdo-6 | line | ★★★ The groups look different. Are they equal? YesNo |
| k-recognise-equal-groups | exit-1 | line | Complete. equal groups of |
| g1-add-equal-groups | pre-0 | quick | 4 equal groups. Count how many in each group. |
| g1-add-equal-groups | ido-0 | full | Each box has 6 cakes. Complete the sentences. equal groups of + + = |
| g1-add-equal-groups | ido-1 | full | Draw a picture for 3 + 3 + 3 + 3 + 3 = 15. equal groups of |
| g1-add-equal-groups | wedo-3 | line | Esraa says: “5 + 5 = 2 + 2 + 2 + 2 + 2.” Circle True or False. True False Both make . |
| g1-add-equal-groups | youdo-0 | line | ★ Complete the sentences. equal groups of + + + = |
| g1-add-equal-groups | youdo-3 | line | ★★ Circle the addition that matches the picture. 4 + 4 + 43 + 3 + 33 + 44 + 4 |
| g1-add-equal-groups | exit-0 | pill | 3 equal groups. 6 in each group. Write the addition. + + = |
| g1-add-equal-groups | exit-1 | pill | Write the addition. + + = |
| g1-add-equal-groups | youdo-1 | line | ★ Write the addition. + = |
| g1-add-equal-groups | youdo-2 | line | ★ Work it out. 10 + 10 + 10 = |
| g1-add-equal-groups | youdo-4 | line | ★★ 3 + 3 + 3 + 3 = 12. Complete the sentence. equal groups of |
| g1-equal-and-unequal-parts | pre-0 | quick | Are the groups equal? Circle yes or no. |
| g1-equal-and-unequal-parts | ido-0 | full | 1. Count the groups. 2. Count the candies in each group. groups in each |
| g1-equal-and-unequal-parts | youdo-3 | line | ★★ 1. Count the groups. 2. Count the candies in each group. groups in each |
| g1-equal-and-unequal-parts | youdo-7 | line | ★★★ Ahmed says: “The groups look different, so they are unequal.” Is Ahmed right? Circle Y |
| g1-introduce-the-multiplication-symbol | pre-1 | quick | Count the groups. Count in each group. |
| g1-introduce-the-multiplication-symbol | pre-2 | quick | Add the 2s: 2 + 2 + 2 = |
| g1-introduce-the-multiplication-symbol | ido-0 | full | Complete the sentences. There are equal groups of . 3 + 3 + 3 + 3 = × = |
| g1-introduce-the-multiplication-symbol | ido-1 | full | Write the addition. Then write the multiplication. 4 + 4 + 4 + 4 + 4 = × 4 = |
| g1-introduce-the-multiplication-symbol | wedo-0 | full | Complete the sentences. There are equal groups of . × = 6 + = 6 |
| g1-introduce-the-multiplication-symbol | wedo-1 | line | Complete the sentences. There are equal groups of . × = 18 + + = 18 |
| g1-introduce-the-multiplication-symbol | wedo-2 | line | Write the addition as a multiplication. 5 + 5 + 5 = × |
| g1-introduce-the-multiplication-symbol | youdo-0 | line | ★ Complete the sentences. There are equal groups of . × = 20 |
| g1-introduce-the-multiplication-symbol | youdo-6 | line | ★★★ 1. Draw 2 groups of 5. 2. Write the multiplication. × = |
| g1-introduce-the-multiplication-symbol | exit-0 | pill | Write the addition. Then write the multiplication. + + = × = |
| g1-introduce-the-multiplication-symbol | youdo-1 | line | ★ Complete the sentences. + = 8 × = 8 |
| g1-introduce-the-multiplication-symbol | youdo-2 | line | ★ Write the addition as a multiplication. 2 + 2 + 2 + 2 = × |
| g1-introduce-the-multiplication-symbol | youdo-4 | line | ★★ Use counters. Find the missing number. 3 × = 12 |
| g1-introduce-the-multiplication-symbol | youdo-5 | line | ★★ Use counters. Find the missing number. × 4 = 8 |
| g1-introduce-the-multiplication-symbol | exit-1 | line | Write the addition as a multiplication. 2 + 2 + 2 + 2 + 2 = × |
| g1-make-equal-groups | pre-0 | quick | Are the groups equal? |
| g1-make-equal-groups | ido-0 | full | Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | ido-1 | full | Circle the picture that shows 5 groups of 3. |
| g1-make-equal-groups | wedo-0 | full | Look at the dice. Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | wedo-1 | line | Draw 4 equal groups of 2. |
| g1-make-equal-groups | wedo-2 | line | Lulwa says: “This shows 3 equal groups of 4.” Circle True or False. True False |
| g1-make-equal-groups | wedo-3 | line | Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | youdo-0 | line | ★ Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | youdo-3 | line | ★★ Circle all the pictures that show 4 equal groups of 3. |
| g1-make-equal-groups | exit-0 | pill | Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | youdo-1 | line | ★ Complete the sentence. There are equal groups of . |
| g1-make-equal-groups | youdo-2 | line | ★ Draw 3 equal groups of 4. |
| g1-make-equal-groups | exit-1 | line | Draw 2 equal groups of 6. |
| g1-multiplication-sentences | pre-0 | quick | Write 3 + 3 + 3 + 3 with ×: × |
| g1-multiplication-sentences | pre-2 | quick | Count the groups. Count in each group. |
| g1-multiplication-sentences | ido-0 | full | Complete the sentences. groups of = × = |
| g1-multiplication-sentences | ido-1 | full | Count the shoes. Complete the sentences. groups of = × = |
| g1-multiplication-sentences | wedo-0 | full | Count the eggs. Complete the sentences. groups of = × = |
| g1-multiplication-sentences | wedo-3 | line | Write the multiplication. × = |
| g1-multiplication-sentences | youdo-0 | line | ★ Write the multiplication. × = |
| g1-multiplication-sentences | youdo-3 | line | ★★ Count the shoes. Write the multiplication. × = |
| g1-multiplication-sentences | exit-0 | pill | Write the multiplication. × = |
| g1-multiplication-sentences | youdo-1 | line | ★ Write the multiplication. × = |
| g1-recognise-equal-groups | pre-2 | quick | Do the plates have the same number? |
| g1-recognise-equal-groups | ido-0 | full | Circle equal or unequal. Equal Unequal One group has . |
| g1-recognise-equal-groups | ido-1 | full | Complete the sentences. equal groups of altogether |
| g1-recognise-equal-groups | wedo-0 | full | The groups look different. Circle equal or unequal. Equal Unequal in each group |
| g1-recognise-equal-groups | wedo-1 | line | Draw the missing group. Make the groups equal. ___ groups of |
| g1-recognise-equal-groups | wedo-3 | line | Jassim says: “I see 5 equal groups of 2.” Circle true or false. True False equal groups of |
| g1-recognise-equal-groups | youdo-0 | line | ★ Complete the sentences. equal groups of |
| g1-recognise-equal-groups | youdo-1 | line | ★ Complete the sentences. equal groups of altogether |
| g1-recognise-equal-groups | youdo-6 | line | ★★★ 4 groups of 2. 2 groups of 4. They have the same number altogether. Circle true or fal |
| g1-recognise-equal-groups | exit-0 | pill | Draw 3 equal groups of 2. Complete the sentences. equal groups of altogether |
| g1-recognise-equal-groups | youdo-2 | line | ★ Draw the missing group. Make the groups equal. ___ groups of |
| g1-recognise-equal-groups | youdo-4 | line | ★★ 2 equal groups. 4 in each group. Circle the picture. |
| g1-recognise-equal-groups | youdo-5 | line | ★★ Draw 2 equal groups of 5. altogether |
| g1-recognise-equal-groups | youdo-7 | line | ★★★ Are the groups equal? Explain why. Yes No One group has . |
| g1-recognise-equal-groups | exit-1 | line | One group is joined. One is spread out. Circle equal or unequal. Equal Unequal in each gro |
| g1-the-2-times-table | pre-1 | quick | How many groups of 2? |
| g1-the-2-times-table | pre-2 | quick | Write 2 + 2 + 2 with ×: × |
| g1-the-2-times-table | ido-0 | full | Write the fact. × 2 = |
| g1-the-2-times-table | wedo-0 | full | Count the shoes. Write the fact. × 2 = |
| g1-the-2-times-table | youdo-0 | line | ★ Write the fact. × 2 = |
| g1-the-5-times-table | pre-1 | quick | 2 groups of 5. How many? |
| g1-the-5-times-table | pre-2 | quick | 5 + 5 + 5 = |
| g1-use-arrays | pre-0 | quick | 5 + 5 + 5 = |
| g1-use-arrays | pre-1 | quick | 3 groups of 2 = |
| g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones | warm-3 | quick | 4 times table4 groups of 4 = |
| g2-how-many-ways | pre-0 | quick | 2 + 2 + 2 = |
| g2-how-many-ways | ido-1 | full | 4 hats. 3 scarves. How many ways? For every hat, there are scarves. × = |
| g2-how-many-ways | ido-2 | full | There are 8 flavors of ice cream. Dhiyab picks 1 flavor and 1 sauce. There are 24 ways. Ho |
| g2-how-many-ways | wedo-0 | full | 4 fruits. 2 drinks. Pick 1 fruit and 1 drink. How many ways? For every fruit, there are dr |
| g2-how-many-ways | wedo-1 | line | 3 shirts. 2 shorts. How many outfits? × = |
| g2-how-many-ways | wedo-2 | line | Mo says, “4 shirts and 3 shorts make 4 + 3 = 7 outfits.” Is Mo correct? YesNo × = |
| g2-how-many-ways | wedo-3 | line | There are 2 kinds of bread. There are 10 ways to make a sandwich with 1 bread and 1 fillin |
| g2-how-many-ways | youdo-0 | line | ★ 2 hats. 2 scarves. How many ways? × = |
| g2-how-many-ways | youdo-1 | line | ★ 3 fruits. 2 drinks. How many ways? × = |
| g2-how-many-ways | youdo-3 | line | ★★ 4 shirts. 2 shorts. How many outfits? × = |
| g2-how-many-ways | youdo-6 | line | ★★★ Saad says, “4 shirts and 5 shorts make 9 outfits.” Is Saad correct? Explain. YesNo × = |
| g2-how-many-ways | exit-0 | pill | Rashid has 3 hats and 2 scarves. How many combinations? Write a multiplication. × = |
| g2-how-many-ways | exit-1 | pill | There are 5 fruits and 3 drinks. Ali says, “5 + 3 = 8 ways.” Is Ali correct? Explain. YesN |
| g2-how-many-ways | youdo-2 | line | ★ 2 hats. 3 scarves. Complete the table. ways |
| g2-how-many-ways | youdo-4 | line | ★★ 5 sandwiches. 3 juices. Pick 1 of each. How many ways? × = |
| g2-how-many-ways | youdo-5 | line | ★★ Khadija has 3 hats. There are 12 ways to pick 1 hat and 1 scarf. How many scarves? 3 ×  |
| g2-measure-and-estimate-in-inches-and-feet | warm-2 | quick | Multiply3 groups of 4. How many in all? |
| g2-multiples-of-2 | pre-0 | quick | 2 + 2 + 2 = |
| g2-multiples-of-2 | pre-2 | quick | How many groups of 2? |
| g2-multiples-of-2 | youdo-2 | line | ★ How many groups of 2? × 2 = |
| g2-multiplication-equal-groups | pre-1 | quick | Are the groups equal or not equal? |
| g2-multiplication-equal-groups | ido-0 | full | Describe the groups. There are equal groups of . There are altogether. |
| g2-multiplication-equal-groups | ido-1 | full | Describe the dice. Then write it as an addition. There are equal groups of . 4 + 4 + 4 + 4 |
| g2-multiplication-equal-groups | wedo-3 | line | Describe the bags. Then write it as an addition. There are equal groups of . 3 + 3 + 3 + 3 |
| g2-multiplication-equal-groups | youdo-0 | line | ★ Complete the sentence. There are equal groups of . |
| g2-multiplication-equal-groups | youdo-1 | line | ★ Complete the sentence. There are equal groups of . |
| g2-multiplication-equal-groups | youdo-6 | line | ★★★ 5 plates. 0 on each plate. Circle how many altogether. a) 0b) 1c) 5d) 50 |
| g2-multiplication-equal-groups | exit-0 | pill | Make 4 equal groups of 3. Draw them. There are altogether. |
| g2-multiply-by-3 | pre-1 | quick | How many groups of 3? |
| g2-multiply-by-3 | pre-2 | quick | Find the total. 3 + 3 + 3 = |
| g2-multiply-by-3 | ido-0 | full | Find how many altogether. groups of 3 3 + 3 + 3 + 3 + 3 = × 3 = |
| g2-multiply-by-3 | exit-0 | pill | There are 4 equal groups of 3. Write the addition and the multiplication. 3 + 3 + 3 + 3 =  |
| g2-multiply-by-3 | youdo-2 | line | ★ Write the addition and the multiplication. 3 + 3 + 3 = × 3 = |
| g2-multiply-by-3 | youdo-5 | line | ★★ Draw 6 equal groups of 3. × 3 = 18 |
| g2-multiply-by-4 | pre-2 | quick | How many groups of 4? |
| g2-multiply-by-4 | ido-0 | full | How many counters? × 4 = |
| g2-multiply-by-4 | youdo-0 | line | ★ Complete. boxes in each box in total |
| g2-scaling | pre-0 | quick | 2 groups of 5 = |
| g2-scaling | pre-1 | quick | 3 groups of 10 = |
| g2-the-3-times-table | pre-2 | quick | How many groups of 3? |
| g2-the-3-times-table | wedo-1 | line | How many counters? Write the × fact. × 3 = |
| g2-the-3-times-table | youdo-0 | line | ★ Count the groups of 3. Write the × fact. × 3 = |
| g2-the-4-times-table | wedo-1 | line | 7 plates. 4 apples on each plate. Find how many apples. × = |
| g2-the-4-times-table | youdo-0 | line | ★ Count the groups. Complete. groups of 4 = × 4 = |
| g2-use-arrays | pre-0 | quick | 4 groups of 2 = |
| g2-use-arrays | pre-1 | quick | Find the total. 5 + 5 + 5 = |
| g3-correspondence-problems | wedo-3 | line | 5 shirts. 2 shorts. How many outfits? × = |
| g3-correspondence-problems | youdo-3 | line | ★★ 6 sandwiches. 2 drinks. How many meals? × = |
| g3-correspondence-problems | youdo-4 | line | ★★ There are 12 combinations. There are 4 shirts. How many caps? 4 × = 12 |
| g3-correspondence-problems | youdo-5 | line | ★★ 3 cones. 6 flavors. How many ice creams? 3 + 63 × 6 = |
| g3-correspondence-problems | exit-0 | pill | A menu has 4 breads and 5 fillings. How many sandwiches? × = |
| g3-correspondence-problems | youdo-10 | line | ★★ 5 shirts. 3 caps. How many combinations? × = |
| g3-correspondence-problems | youdo-11 | line | ★★ There are 10 combinations. There are 5 sandwiches. How many drinks? 5 × = 10 |
| g3-count-squares | warm-2 | quick | Repeated addition5 + 5 + 5 = × 5 |
| g3-count-squares | pre-0 | quick | 3 rows of 4 counters: 4 + 4 + 4 = |
| g3-make-shapes | pre-0 | quick | 4 + 4 + 4 = |
| g3-multiply-by-1-and-0 | wedo-0 | full | Write a multiplication for the strawberries. × = |
| g3-multiply-by-1-and-0 | youdo-0 | line | ★ Write a multiplication for the strawberries. × = |
| g3-patterns-on-the-multiplication-table | warm-1 | quick | Multiplication3 groups of 6. How many dots? |
| g4-multiplicative-comparison-times-as-many | pre-0 | quick | 5 + 5 + 5 = × 5 = |

## Left out (declined) and why
- Sharing and grouping (share-group-divide, a later type): "Share 12 counters into 3 equal groups", "Put the 6 coins into 3 equal groups", "Ring groups of 3. There are equal groups of" (g1-make-equal-groups ido-2, youdo-4), "Make the groups equal. Move counters." (youdo-5), every lesson with share, grouping, sharing or divide in its name.
- Doubles and odd/even (doubles-halves): 2-term sums (a + a) outside the equal-groups lessons, odd-and-even lessons.
- Money (type 1-10): g1-add-equal-groups wedo-2 (10 dh coins), youdo-5 (20 dirhams); angle sums (30 + 30 + 30, 90 + 90 + 90); 12 + 12 hours.
- Tens (tens-ones, count-sequence): "groups of 10 and 3 more", "Each pack has 10 pencils", count-in-2s and count-in-10s cards.
- Arrays (times-table-array): "Draw an array to show 3 + 3 + 3 + 3 + 3", "Circle 4 groups of 2 in the array".
- Missing facts in the times-table lessons (× 2 = 18, 22 × ☐ = 88, × 8 = 40 8 × = 64): a times-table fact, not taken here.
- Pictures with two sets (A and B, "A has groups of . B has groups of"), "Circle all the pictures with equal groups", "Which picture shows equal groups?", "Match the words to the pictures", "Which group is not equal? Circle the letter", "Circle the picture for 3 + 3": several sets in one picture; the reader cannot tell which set is which.
- Pictures the reader cannot read: towers of cubes (g1-add-equal-groups wedo-0), fingers on hands (wedo-1, k-recognise-equal-groups youdo-7), g1-the-10-times-table ido-0 (cookies read as 1 a box, the words say × 10).
- Open or reasoning cards: "The answer is 12. Write a multiplication" (many answers), "Are cheese + white bread and white bread + cheese the same combination?", "Faisal has 5 equal groups of 3. Draw more counters" (g2 youdo-7), "Ali has 2 bags ... Sara has 2 bags" (g1-make-equal-groups youdo-6), 3 kinds of thing (2 × 3 × 2 ways, g2-how-many-ways youdo-7), "Circle all the additions that make 12" (garbled chips), "Circle. 5 + 5 + 5 = 10 15 5555" (g1-add-equal-groups pre-1).

## Card faults found
- g1-add-equal-groups youdo-6: the choice chips run together in the text ("6 + 64 + 4 + 45 + 53 + 3 + 3 + 3"), likewise pre-1 ("1015555") and g1-add-equal-groups youdo-3 ("4 + 4 + 43 + 3 + 33 + 44 + 4").
- No wrong answer keys found: every picture read (78 cards) agrees with its key.

## Doubtful (kept)
- Quick picture cards in times-table lessons ("How many groups of 2?", 6): See it rings only. Coordinator ruling (19 Dec): the same "How many groups of N?" picture cards in division and grouping lessons (g1-divide-by-5 pre-2, g1-make-equal-groups-grouping pre-2, g2-divide-by-8 warm-2, g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders pre-0, g5-use-ratio-language pre-1, g2-sharing-and-grouping warm-2) stay untyped and are left to share-group-divide; the times-table ones stay here.
- k-equal-parts: the "Are the groups equal?" plate cards are claimed though the lesson is about equal parts (coordinator ruling: the "share" cards ido-1 and wedo-2 only ask equal or not, so they are claimed too). wedo-0 stays untyped: its card picture is 3 method panels (MAKE IT / SEE IT / WRITE IT), which egRead now refuses.
- g3-count-squares pre-0 "3 rows of 4 counters: 4 + 4 + 4 =" is drawn as plates and jumps, not rows.
- The says-cards end with "Is it what Jassim says?"; Write it gives the verdict.

## Added by the design check fixes (19 Dec)
| lesson | q | mode | problem |
|---|---|---|---|
| k-equal-parts | ido-1 | full | Sara and Omar share 6 dates. Are the groups equal? equalnot equal |
| k-equal-parts | wedo-2 | line | Ali and Noor share 6 grapes. Are the groups equal? equalnot equal |
| g1-add-equal-groups | youdo-7 | line | ★★★ Are 2, 2, 2 and 3 equal groups? Circle Yes or No. Explain why. Yes No One group has , not 2. |
| g1-odd-and-even-numbers | pre-0 | quick | 2 + 2 + 2 = |
| g2-partition-a-rectangle-into-rows-and-columns-of-squares | pre-1 | quick | 4 + 4 + 4 = |
| g2-sharing-and-grouping | pre-1 | quick | Are the groups equal? 3, 3 and 2 |
| g2-what-is-perimeter | warm-0 | quick | Add 5 + 5 + 5 + 5 = |
| g3-multiply-and-divide-by-7 | pre-2 | quick | 5 + 5 + 5 = × 5 |
| g3-multiply-by-1-and-0 | ido-1 | full | There are 4 plates. There are 0 strawberries on each plate. 4 × 0 = |
| g4-multiply-a-non-unit-fraction-by-an-integer | pre-1 | quick | 2 + 2 + 2 is lots of 2. |
| g4-multiply-a-unit-fraction-by-an-integer | pre-2 | quick | 3 + 3 + 3 + 3 = × 3 |

## Design check fixes (19 Dec)
From the Fable design check (/tmp/review-equal-groups/REPORT.md, 21 faults):
- Words: correspondence takes the "what" word only from "How many ...?" and never one of the two item words (a pair is a way or a meal, not a sandwich); missing-number cards keep "combinations"; "Put out 4 red counters" (not "Make"); the table has 1 dot a box ("Each dot is 1 way" now matches the picture).
- Totals: "There are altogether." counts as an ask (only "12 altogether." tells); repeated additions that ask both the groups and the total end with "Write the number where the last jump lands." (quick: "... Count the jumps. Write where you land."); "5 + 5 + 5 = ×" no longer counts a total.
- Make it is two steps everywhere: "Put out 4 plates." (empty plates) / "Put 5 counters on each plate."; See it "Draw 3 rings." / "Draw 2 dots in each ring.".
- K See it follows the K cards: rings, then "Count in 5s. Write the number under each ring." (running count, last in a box). G1 up keep the number line.
- Tens (a = 10) are ten rods (egRods), in Make it and in K See it, also in the two-sum cards.
- Picture choice: "Count the plates: that is the number of groups. Count 1 plate: ..." / "Under each picture, write how many groups and how many in each group." / "Find the picture (every picture) with 5 groups and 3 in each group.".
- Make-equal: "Put the same number on the empty plate" when a plate is empty; the "groups of" sentence gets its steps.
- Quick "4 equal groups": no "Count the rings.".
- Pictures: number line view box 14 px taller (the next step no longer touches the box), jump labels (+10, +5) on the two-line picture, row name of the table on the title row, 6 to 9 plates as two even rows (3 + 3, 4 + 3 ...), missing-number correspondence: last step has a picture with the running count of ways under each blue column (8, 16, 24, the given 24 in red), no red-only picture when there are 6 or more, no step 3 picture when it would be the end state, headings on one line and apart; blue counters set aside level with the first red one.
- Claims: lesson filter `(?:^|-)angles?(?:-|$)` (rectangle and triangle lessons pass); a bare repeated addition in quick mode passes the lesson filter (not money, angle or time lessons); "4 plates, 0 on each, 4 × 0 =" passes the × test; "Are 2, 2, 2 and 3 equal groups?" and "Are the groups equal? 3, 3 and 2" are read from the words; "share ... Are the groups equal?" with a plate picture is claimed (k-equal-parts).
- Not done: k-recognise-equal-groups youdo-7 (2 hands: the fingers picture cannot be read), g2-sharing-and-grouping warm-2 (quick picture card in a grouping lesson, left to share-group-divide by the ruling), recommendations 1 to 6 (wording, fewer correspondence pictures, card nouns, rows for "rows of", running count under G1-G2 rings, plate marks on rows).
