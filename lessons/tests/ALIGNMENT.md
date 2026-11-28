# Unit test alignment

Built by `lessons/_kit/render_unit_test.py` (Tim, 28 Nov: one unit test per unit in three versions, intervention / priority / normal; each covers only the lessons that track taught). Per unit and track: the lessons the pacing calendar (index.html PACING) gives that track in the unit by its test week -> week -> the lesson's codes -> the test items (number and printed CCSS code). Enrichment lessons are never taught here and never tested. The pilot pre-tests and the diagnostic follow at the end (render_test.py).

## K.CC.1 Place Value within 10 (W01-W05)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 11 | 11 | W05 |
| Priority | 14 | 14 | W05 |
| Normal | 14 | 14 | W05 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count objects | `K_Count_objects` | W01 | K.CC.B.4, K.CC.B.5 | 1 (K.CC.B.5) |
| Count objects from a larger group | `K_Count_objects_from_a_larger_group` | W01 | K.CC.B.5 | 2 (K.CC.B.5) |
| Represent objects | `K_Represent_objects` | W02 | K.CC.A.3, K.CC.B.4 | 3 (K.CC.B.4) |
| Count on from any number | `K_Count_on_from_any_number` | W02 | K.CC.A.2 | 4 (K.CC.A.2) |
| 1 more | `K_1_more` | W02 | K.CC.B.4 | 5 (K.CC.B.4) |
| Count backwards within 10 | `K_Count_backwards_within_10` | W03 | K.CC.A.1 | 6 (K.CC.A.1) |
| 1 less | `K_1_less` | W03 | K.CC.B.4 | 7 (K.CC.B.4) |
| Compare groups by matching | `K_Compare_groups_by_matching` | W04 | K.CC.C.6 (readiness), K.CC.C.6 | 8 (K.CC.C.6) |
| Less than, greater than, equal to | `K_Less_than_greater_than_equal_to` | W04 | K.CC.C.6, K.CC.C.7 | 9 (K.CC.C.7) |
| Compare numbers | `K_Compare_numbers` | W05 | K.CC.C.7 | 10 (K.CC.C.7) |
| The number line | `K_The_number_line` | W05 | K.CC.A.2 | 11 (K.CC.A.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count objects | `K_Count_objects` | W01 | K.CC.B.4, K.CC.B.5 | 1 (K.CC.B.5) |
| Count objects from a larger group | `K_Count_objects_from_a_larger_group` | W01 | K.CC.B.5 | 2 (K.CC.B.5) |
| Represent objects | `K_Represent_objects` | W01 | K.CC.A.3, K.CC.B.4 | 3 (K.CC.B.4) |
| Recognise numbers as words | `K_Recognise_numbers_as_words` | W02 | K.CC.A.3, 2.NBT.A.3 | 4 (K.CC.A.3) |
| Count on from any number | `K_Count_on_from_any_number` | W02 | K.CC.A.2 | 5 (K.CC.A.2) |
| 1 more | `K_1_more` | W02 | K.CC.B.4 | 6 (K.CC.B.4) |
| Count backwards within 10 | `K_Count_backwards_within_10` | W03 | K.CC.A.1 | 7 (K.CC.A.1) |
| 1 less | `K_1_less` | W03 | K.CC.B.4 | 8 (K.CC.B.4) |
| Compare groups by matching | `K_Compare_groups_by_matching` | W03 | K.CC.C.6 (readiness), K.CC.C.6 | 9 (K.CC.C.6) |
| Fewer, more, same | `K_Fewer_more_same` | W03 | K.CC.C.6 | 10 (K.CC.C.6) |
| Less than, greater than, equal to | `K_Less_than_greater_than_equal_to` | W04 | K.CC.C.6, K.CC.C.7 | 11 (K.CC.C.7) |
| Compare numbers | `K_Compare_numbers` | W04 | K.CC.C.7 | 12 (K.CC.C.7) |
| Order objects and numbers | `K_Order_objects_and_numbers` | W05 | K.CC.C.6, K.CC.C.7 | 13 (K.CC.C.7) |
| The number line | `K_The_number_line` | W05 | K.CC.A.2 | 14 (K.CC.A.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count objects | `K_Count_objects` | W01 | K.CC.B.4, K.CC.B.5 | 1 (K.CC.B.5) |
| Count objects from a larger group | `K_Count_objects_from_a_larger_group` | W01 | K.CC.B.5 | 2 (K.CC.B.5) |
| Represent objects | `K_Represent_objects` | W01 | K.CC.A.3, K.CC.B.4 | 3 (K.CC.B.4) |
| Recognise numbers as words | `K_Recognise_numbers_as_words` | W02 | K.CC.A.3, 2.NBT.A.3 | 4 (K.CC.A.3) |
| Count on from any number | `K_Count_on_from_any_number` | W02 | K.CC.A.2 | 5 (K.CC.A.2) |
| 1 more | `K_1_more` | W02 | K.CC.B.4 | 6 (K.CC.B.4) |
| Count backwards within 10 | `K_Count_backwards_within_10` | W03 | K.CC.A.1 | 7 (K.CC.A.1) |
| 1 less | `K_1_less` | W03 | K.CC.B.4 | 8 (K.CC.B.4) |
| Compare groups by matching | `K_Compare_groups_by_matching` | W03 | K.CC.C.6 (readiness), K.CC.C.6 | 9 (K.CC.C.6) |
| Fewer, more, same | `K_Fewer_more_same` | W03 | K.CC.C.6 | 10 (K.CC.C.6) |
| Less than, greater than, equal to | `K_Less_than_greater_than_equal_to` | W04 | K.CC.C.6, K.CC.C.7 | 11 (K.CC.C.7) |
| Compare numbers | `K_Compare_numbers` | W04 | K.CC.C.7 | 12 (K.CC.C.7) |
| Order objects and numbers | `K_Order_objects_and_numbers` | W04 | K.CC.C.6, K.CC.C.7 | 13 (K.CC.C.7) |
| The number line | `K_The_number_line` | W05 | K.CC.A.2 | 14 (K.CC.A.2) |

## K.CC.2 Place Value within 20 (W05-W07)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 5 | W07 |
| Priority | 7 | 7 | W07 |
| Normal | 7 | 7 | W07 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count within 20 | `K_Count_within_20` | W06 | K.CC.A.1, K.CC.A.2, K.CC.B.5 | 1 (K.CC.B.5) |
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 2 (K.CC.B.4) |
| The number line to 20 | `K_The_number_line_to_20` | W07 | K.CC.A.3 | 3 (K.CC.A.3) |
| Compare numbers to 20 | `K_Compare_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 4 (K.CC.C.7) |
| Order numbers to 20 | `K_Order_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 5 (K.CC.C.7) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count within 20 | `K_Count_within_20` | W05 | K.CC.A.1, K.CC.A.2, K.CC.B.5 | 1 (K.CC.B.5) |
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 2 (K.CC.B.4) |
| The number line to 20 | `K_The_number_line_to_20` | W06 | K.CC.A.3 | 3 (K.CC.A.3) |
| Use a number line to 20 | `K_Use_a_number_line_to_20` | W06 | K.CC.A.3 | 4 (K.CC.A.3) |
| Estimate on a number line to 20 | `K_Estimate_on_a_number_line_to_20` | W07 | K.CC.A.3 | 5 (K.CC.A.3) |
| Compare numbers to 20 | `K_Compare_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 6 (K.CC.C.7) |
| Order numbers to 20 | `K_Order_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 7 (K.CC.C.7) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count within 20 | `K_Count_within_20` | W05 | K.CC.A.1, K.CC.A.2, K.CC.B.5 | 1 (K.CC.B.5) |
| 1 more and 1 less | `K_1_more_and_1_less` | W05 | K.CC.B.4 | 2 (K.CC.B.4) |
| The number line to 20 | `K_The_number_line_to_20` | W06 | K.CC.A.3 | 3 (K.CC.A.3) |
| Use a number line to 20 | `K_Use_a_number_line_to_20` | W06 | K.CC.A.3 | 4 (K.CC.A.3) |
| Estimate on a number line to 20 | `K_Estimate_on_a_number_line_to_20` | W06 | K.CC.A.3 | 5 (K.CC.A.3) |
| Compare numbers to 20 | `K_Compare_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 6 (K.CC.C.7) |
| Order numbers to 20 | `K_Order_numbers_to_20` | W07 | K.CC.C.7, 1.NBT.B.3 | 7 (K.CC.C.7) |

## K.G.1 Shape (W27-W29)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 4 | 8 | W30 |
| Priority | 6 | 6 | W30 |
| Normal | 7 | 7 | W29 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Recognise and name 3D shapes | `K_Recognise_and_name_3D_shapes` | W27 | K.G.A.2, K.G.A.3 | 1 (K.G.A.2), 2 (K.G.A.2) |
| Recognize and name 2D shapes | `K_Recognise_and_name_2D_shapes` | W28 | K.G.A.2, K.G.A.3 | 3 (K.G.A.2), 4 (K.G.A.2) |
| Build and draw shapes | `K_Build_and_draw_shapes` | W29 | K.G.B.5 | 5 (K.G.B.5), 6 (K.G.B.5) |
| Compose shapes from smaller shapes | `K_Compose_shapes` | W30 | K.G.B.6 | 7 (K.G.B.6), 8 (K.G.B.6) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Recognise and name 3D shapes | `K_Recognise_and_name_3D_shapes` | W27 | K.G.A.2, K.G.A.3 | 1 (K.G.A.2) |
| Sort 3D shapes | `K_Sort_3D_shapes` | W27 | K.G.A.2, K.G.B.4 | 2 (K.G.B.4) |
| Recognize and name 2D shapes | `K_Recognise_and_name_2D_shapes` | W28 | K.G.A.2, K.G.A.3 | 3 (K.G.A.2) |
| Sort 2D shapes | `K_Sort_2D_shapes` | W29 | K.G.A.2, K.G.B.4 | 4 (K.G.B.4) |
| Build and draw shapes | `K_Build_and_draw_shapes` | W30 | K.G.B.5 | 5 (K.G.B.5) |
| Compose shapes from smaller shapes | `K_Compose_shapes` | W30 | K.G.B.6 | 6 (K.G.B.6) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Recognise and name 3D shapes | `K_Recognise_and_name_3D_shapes` | W27 | K.G.A.2, K.G.A.3 | 1 (K.G.A.2) |
| Sort 3D shapes | `K_Sort_3D_shapes` | W27 | K.G.A.2, K.G.B.4 | 2 (K.G.B.4) |
| Recognize and name 2D shapes | `K_Recognise_and_name_2D_shapes` | W28 | K.G.A.2, K.G.A.3 | 3 (K.G.A.2) |
| Sort 2D shapes | `K_Sort_2D_shapes` | W29 | K.G.A.2, K.G.B.4 | 4 (K.G.B.4) |
| Patterns with 2D and 3D shapes | `K_Patterns_with_2D_and_3D_shapes` | W29 | K.G.A.2 | 5 (K.G.A.2) |
| Build and draw shapes | `K_Build_and_draw_shapes` | W29 | K.G.B.5 | 6 (K.G.B.5) |
| Compose shapes from smaller shapes | `K_Compose_shapes` | W29 | K.G.B.6 | 7 (K.G.B.6) |

Calendar notes:

- priority: test week W30 (standard W29)
- intervention: test week W30 (standard W29)

## K.G.3 Position and Direction (W25-W27)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W27 |
| Priority | 4 | 8 | W27 |
| Normal | 5 | 5 | W27 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Describe position - left and right | `K_Describe_position_left_and_right` | W25 | K.G.A.1 | 1 (K.G.A.1), 2 (K.G.A.1) |
| Describe position - forwards and backwards | `K_Describe_position_forwards_and_backwards` | W26 | K.G.A.1 | 3 (K.G.A.1), 4 (K.G.A.1) |
| Describe position - above and below | `K_Describe_position_above_and_below` | W26 | K.G.A.1 | 5 (K.G.A.1), 6 (K.G.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Describe position - left and right | `K_Describe_position_left_and_right` | W25 | K.G.A.1 | 1 (K.G.A.1), 2 (K.G.A.1) |
| Describe position - forwards and backwards | `K_Describe_position_forwards_and_backwards` | W25 | K.G.A.1 | 3 (K.G.A.1), 4 (K.G.A.1) |
| Describe position - above and below | `K_Describe_position_above_and_below` | W26 | K.G.A.1 | 5 (K.G.A.1), 6 (K.G.A.1) |
| Ordinal numbers | `K_Ordinal_numbers` | W26 | K.CC.B.4 (readiness) | 7 (K.CC.B.4), 8 (K.CC.B.4) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Describe turns | `K_Describe_turns` | W25 | K.G.A.1 | 1 (K.G.A.1) |
| Describe position - left and right | `K_Describe_position_left_and_right` | W26 | K.G.A.1 | 2 (K.G.A.1) |
| Describe position - forwards and backwards | `K_Describe_position_forwards_and_backwards` | W26 | K.G.A.1 | 3 (K.G.A.1) |
| Describe position - above and below | `K_Describe_position_above_and_below` | W26 | K.G.A.1 | 4 (K.G.A.1) |
| Ordinal numbers | `K_Ordinal_numbers` | W27 | K.CC.B.4 (readiness) | 5 (K.CC.B.4) |

## K.MD.1 Length and Height (W21-W21)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 2 | 4 | W21 |
| Priority | 2 | 4 | W21 |
| Normal | 2 | 4 | W21 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Sort into categories, count each group and find the total | `K_Sort_count_find_total` | W21 | K.MD.B.3, K.CC.B.5 | 1 (K.MD.B.3), 2 (K.MD.B.3) |
| Compare lengths and heights | `K_Compare_lengths_and_heights` | W21 | K.MD.A.1, K.MD.A.2, 1.MD.A.1 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Sort into categories, count each group and find the total | `K_Sort_count_find_total` | W21 | K.MD.B.3, K.CC.B.5 | 1 (K.MD.B.3), 2 (K.MD.B.3) |
| Compare lengths and heights | `K_Compare_lengths_and_heights` | W21 | K.MD.A.1, K.MD.A.2, 1.MD.A.1 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Sort into categories, count each group and find the total | `K_Sort_count_find_total` | W21 | K.MD.B.3, K.CC.B.5 | 1 (K.MD.B.3), 2 (K.MD.B.3) |
| Compare lengths and heights | `K_Compare_lengths_and_heights` | W21 | K.MD.A.1, K.MD.A.2, 1.MD.A.1 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

## K.MD.2 Mass and Volume (W22-W25)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W25 |
| Priority | 5 | 5 | W25 |
| Normal | 7 | 7 | W25 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Heavier and lighter | `K_Heavier_and_lighter` | W23 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 1 (K.MD.A.2), 2 (K.MD.A.2) |
| Compare mass | `K_Compare_mass` | W23 | K.MD.A.2 | 3 (K.MD.A.2), 4 (K.MD.A.2) |
| Compare capacity | `K_Compare_capacity` | W25 | K.MD.A.2 | 5 (K.MD.A.2), 6 (K.MD.A.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Heavier and lighter | `K_Heavier_and_lighter` | W23 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 1 (K.MD.A.2) |
| Measure mass | `K_Measure_mass` | W23 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 2 (K.MD.A.2) |
| Compare mass | `K_Compare_mass` | W23 | K.MD.A.2 | 3 (K.MD.A.2) |
| Measure capacity | `K_Measure_capacity` | W25 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 4 (K.MD.A.2) |
| Compare capacity | `K_Compare_capacity` | W25 | K.MD.A.2 | 5 (K.MD.A.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Heavier and lighter | `K_Heavier_and_lighter` | W22 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 1 (K.MD.A.2) |
| Measure mass | `K_Measure_mass` | W22 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 2 (K.MD.A.2) |
| Compare mass | `K_Compare_mass` | W23 | K.MD.A.2 | 3 (K.MD.A.2) |
| Full and empty | `K_Full_and_empty` | W23 | K.MD.A.1 | 4 (K.MD.A.1) |
| Compare volume | `K_Compare_volume` | W23 | K.MD.A.2 | 5 (K.MD.A.2) |
| Measure capacity | `K_Measure_capacity` | W24 | K.MD.A.1, K.MD.A.2 (readiness), K.MD.A.2 | 6 (K.MD.A.2) |
| Compare capacity | `K_Compare_capacity` | W25 | K.MD.A.2 | 7 (K.MD.A.2) |

## K.NBT.1 Place Value within 50 (W19-W20)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 7 | 7 | W21 |
| Priority | 9 | 9 | W21 |
| Normal | 9 | 9 | W20 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 1 (K.CC.B.4) |
| Count from 20 to 50 | `K_Count_from_20_to_50` | W08 | K.CC.A.1, 1.NBT.A.1 | 2 (K.CC.A.1) |
| 20, 30, 40 and 50 | `K_20_30_40_and_50` | W08 | K.CC.A.1, 1.NBT.B.2 | 3 (K.CC.A.1) |
| 1 more, 1 less | `K_1_more_1_less` | W09 | K.CC.B.4 | 4 (K.CC.B.4) |
| Count by making groups of tens | `K_Count_by_making_groups_of_tens` | W20 | K.NBT.A.1, 1.NBT.A.1 | 5 (K.NBT.A.1) |
| Groups of tens and ones | `K_Groups_of_tens_and_ones` | W20 | K.NBT.A.1, 1.NBT.B.2 | 6 (K.NBT.A.1) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W21 | K.NBT.A.1, 1.NBT.B.2 | 7 (K.NBT.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 1 (K.CC.B.4) |
| Count from 20 to 50 | `K_Count_from_20_to_50` | W08 | K.CC.A.1, 1.NBT.A.1 | 2 (K.CC.A.1) |
| 20, 30, 40 and 50 | `K_20_30_40_and_50` | W08 | K.CC.A.1, 1.NBT.B.2 | 3 (K.CC.A.1) |
| The number line to 50 | `K_The_number_line_to_50` | W08 | K.CC.A.2, 1.NBT.A.1 | 4 (K.CC.A.2) |
| Estimate on a number line to 50 | `K_Estimate_on_a_number_line_to_50` | W08 | K.CC.A.2, 1.NBT.A.1 | 5 (K.CC.A.2) |
| 1 more, 1 less | `K_1_more_1_less` | W09 | K.CC.B.4 | 6 (K.CC.B.4) |
| Count by making groups of tens | `K_Count_by_making_groups_of_tens` | W20 | K.NBT.A.1, 1.NBT.A.1 | 7 (K.NBT.A.1) |
| Groups of tens and ones | `K_Groups_of_tens_and_ones` | W20 | K.NBT.A.1, 1.NBT.B.2 | 8 (K.NBT.A.1) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W21 | K.NBT.A.1, 1.NBT.B.2 | 9 (K.NBT.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W05 | K.CC.B.4 | 1 (K.CC.B.4) |
| Count from 20 to 50 | `K_Count_from_20_to_50` | W07 | K.CC.A.1, 1.NBT.A.1 | 2 (K.CC.A.1) |
| 20, 30, 40 and 50 | `K_20_30_40_and_50` | W07 | K.CC.A.1, 1.NBT.B.2 | 3 (K.CC.A.1) |
| The number line to 50 | `K_The_number_line_to_50` | W08 | K.CC.A.2, 1.NBT.A.1 | 4 (K.CC.A.2) |
| Estimate on a number line to 50 | `K_Estimate_on_a_number_line_to_50` | W08 | K.CC.A.2, 1.NBT.A.1 | 5 (K.CC.A.2) |
| 1 more, 1 less | `K_1_more_1_less` | W08 | K.CC.B.4 | 6 (K.CC.B.4) |
| Count by making groups of tens | `K_Count_by_making_groups_of_tens` | W19 | K.NBT.A.1, 1.NBT.A.1 | 7 (K.NBT.A.1) |
| Groups of tens and ones | `K_Groups_of_tens_and_ones` | W20 | K.NBT.A.1, 1.NBT.B.2 | 8 (K.NBT.A.1) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W20 | K.NBT.A.1, 1.NBT.B.2 | 9 (K.NBT.A.1) |

Calendar notes:

- priority: test week W21 (standard W20)
- intervention: test week W21 (standard W20)
- intervention: taught before the unit weeks (W19): 1 more and 1 less (W06); Count from 20 to 50 (W08); 20, 30, 40 and 50 (W08); 1 more, 1 less (W09)
- intervention: on the calendar more than once: 1 more, 1 less (W09, W10); Partition into tens and ones (W21, W21)
- priority: taught before the unit weeks (W19): 1 more and 1 less (W06); Count from 20 to 50 (W08); 20, 30, 40 and 50 (W08); The number line to 50 (W08); Estimate on a number line to 50 (W08); 1 more, 1 less (W09)
- priority: on the calendar more than once: 1 more, 1 less (W09, W10); Partition into tens and ones (W21, W21)
- standard: taught before the unit weeks (W19): 1 more and 1 less (W05); Count from 20 to 50 (W07); 20, 30, 40 and 50 (W07); The number line to 50 (W08); Estimate on a number line to 50 (W08); 1 more, 1 less (W08)
- standard: on the calendar more than once: 1 more, 1 less (W08, W10); Partition into tens and ones (W20, W20)

## K.NBT.2 Place Value within 100 (W20-W20)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 5 | W21 |
| Priority | 6 | 6 | W21 |
| Normal | 6 | 6 | W20 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 1 (K.CC.B.4) |
| 1 more, 1 less | `K_1_more_1_less` | W09 | K.CC.B.4 | 2 (K.CC.B.4) |
| Count from 50 to 100 | `K_Count_from_50_to_100` | W09 | K.CC.A.1, 1.NBT.A.1 | 3 (K.CC.A.1) |
| Tens to 100 | `K_Tens_to_100` | W10 | K.CC.A.1, 1.NBT.B.2 | 4 (K.CC.A.1) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W21 | K.NBT.A.1, 1.NBT.B.2 | 5 (K.NBT.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W06 | K.CC.B.4 | 1 (K.CC.B.4) |
| 1 more, 1 less | `K_1_more_1_less` | W09 | K.CC.B.4 | 2 (K.CC.B.4) |
| Count from 50 to 100 | `K_Count_from_50_to_100` | W09 | K.CC.A.1, 1.NBT.A.1 | 3 (K.CC.A.1) |
| Tens to 100 | `K_Tens_to_100` | W10 | K.CC.A.1, 1.NBT.B.2 | 4 (K.CC.A.1) |
| The number line to 100 | `K_The_number_line_to_100` | W10 | K.CC.A.2, 1.NBT.A.1 | 5 (K.CC.A.2) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W21 | K.NBT.A.1, 1.NBT.B.2 | 6 (K.NBT.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| 1 more and 1 less | `K_1_more_and_1_less` | W05 | K.CC.B.4 | 1 (K.CC.B.4) |
| 1 more, 1 less | `K_1_more_1_less` | W08 | K.CC.B.4 | 2 (K.CC.B.4) |
| Count from 50 to 100 | `K_Count_from_50_to_100` | W09 | K.CC.A.1, 1.NBT.A.1 | 3 (K.CC.A.1) |
| Tens to 100 | `K_Tens_to_100` | W09 | K.CC.A.1, 1.NBT.B.2 | 4 (K.CC.A.1) |
| The number line to 100 | `K_The_number_line_to_100` | W09 | K.CC.A.2, 1.NBT.A.1 | 5 (K.CC.A.2) |
| Partition into tens and ones | `K_Partition_into_tens_and_ones` | W20 | K.NBT.A.1, 1.NBT.B.2 | 6 (K.NBT.A.1) |

Calendar notes:

- priority: test week W21 (standard W20)
- intervention: test week W21 (standard W20)
- intervention: taught before the unit weeks (W20): 1 more and 1 less (W06); 1 more, 1 less (W09); Count from 50 to 100 (W09); Tens to 100 (W10)
- intervention: on the calendar more than once: 1 more, 1 less (W09, W10); Partition into tens and ones (W21, W21)
- priority: taught before the unit weeks (W20): 1 more and 1 less (W06); 1 more, 1 less (W09); Count from 50 to 100 (W09); Tens to 100 (W10); The number line to 100 (W10)
- priority: on the calendar more than once: 1 more, 1 less (W09, W10); Partition into tens and ones (W21, W21)
- standard: taught before the unit weeks (W20): 1 more and 1 less (W05); 1 more, 1 less (W08); Count from 50 to 100 (W09); Tens to 100 (W09); The number line to 100 (W09)
- standard: on the calendar more than once: 1 more, 1 less (W08, W10); Partition into tens and ones (W20, W20)

## K.OA.1 Addition and Subtraction within 10 (W10-W15)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 12 | 12 | W16 |
| Priority | 17 | 17 | W16 |
| Normal | 17 | 17 | W15 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Part-whole model | `K_Part_whole_model` | W10 | K.OA.A.3 | 1 (K.OA.A.3) |
| Write number sentences | `K_Write_number_sentences` | W10 | K.OA.A.1 | 2 (K.OA.A.1) |
| Fact families - addition facts | `K_Fact_families_addition_facts` | W11 | K.OA.A.1, K.OA.A.3, 1.OA.B.3 | 3 (K.OA.A.1) |
| Number bonds within 10 | `K_Number_bonds_within_10` | W11 | K.OA.A.3 | 4 (K.OA.A.3) |
| Systematic number bonds within 10 | `K_Systematic_number_bonds_within_10` | W12 | K.OA.A.3 | 5 (K.OA.A.3) |
| Number bonds to 10 | `K_Number_bonds_to_10` | W12 | K.OA.A.4 | 6 (K.OA.A.4) |
| Addition - add together | `K_Addition_add_together` | W13 | K.OA.A.1 | 7 (K.OA.A.1) |
| Addition - add more | `K_Addition_add_more` | W13 | K.OA.A.2 | 8 (K.OA.A.2) |
| Subtraction - find a part | `K_Subtraction_find_a_part` | W14 | K.OA.A.1 | 9 (K.OA.A.1) |
| Subtraction - take away cross out (How many left ) | `K_Subtraction_take_away_cross_out` | W15 | K.OA.A.1 | 10 (K.OA.A.1) |
| Subtraction - take away (How many left ) | `K_Subtraction_take_away_How_many_left` | W15 | K.OA.A.2 | 11 (K.OA.A.2) |
| Add or subtract 1 or 2 | `K_Add_or_subtract_1_or_2` | W16 | K.OA.A.5 | 12 (K.OA.A.5) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Introduce parts and wholes | `K_Introduce_parts_and_wholes` | W10 | K.OA.A.1 | 1 (K.OA.A.1) |
| Part-whole model | `K_Part_whole_model` | W10 | K.OA.A.3 | 2 (K.OA.A.3) |
| Write number sentences | `K_Write_number_sentences` | W10 | K.OA.A.1 | 3 (K.OA.A.1) |
| Fact families - addition facts | `K_Fact_families_addition_facts` | W11 | K.OA.A.1, K.OA.A.3, 1.OA.B.3 | 4 (K.OA.A.1) |
| Number bonds within 10 | `K_Number_bonds_within_10` | W11 | K.OA.A.3 | 5 (K.OA.A.3) |
| Systematic number bonds within 10 | `K_Systematic_number_bonds_within_10` | W11 | K.OA.A.3 | 6 (K.OA.A.3) |
| Number bonds to 10 | `K_Number_bonds_to_10` | W12 | K.OA.A.4 | 7 (K.OA.A.4) |
| Addition - add together | `K_Addition_add_together` | W12 | K.OA.A.1 | 8 (K.OA.A.1) |
| Addition - add more | `K_Addition_add_more` | W13 | K.OA.A.2 | 9 (K.OA.A.2) |
| Addition problems | `K_Addition_problems` | W13 | K.OA.A.2 | 10 (K.OA.A.2) |
| Find a part | `K_Find_a_part` | W13 | K.OA.A.3 | 11 (K.OA.A.3) |
| Fact families - the eight facts | `K_Fact_families_the_eight_facts` | W14 | K.OA.A.1, 1.OA.B.3, 1.OA.B.4 | 12 (K.OA.A.1) |
| Subtraction - find a part | `K_Subtraction_find_a_part` | W14 | K.OA.A.1 | 13 (K.OA.A.1) |
| Subtraction - take away cross out (How many left ) | `K_Subtraction_take_away_cross_out` | W15 | K.OA.A.1 | 14 (K.OA.A.1) |
| Subtraction - take away (How many left ) | `K_Subtraction_take_away_How_many_left` | W15 | K.OA.A.2 | 15 (K.OA.A.2) |
| Subtraction on a number line | `K_Subtraction_on_a_number_line` | W15 | K.OA.A.1 | 16 (K.OA.A.1) |
| Add or subtract 1 or 2 | `K_Add_or_subtract_1_or_2` | W16 | K.OA.A.5 | 17 (K.OA.A.5) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Introduce parts and wholes | `K_Introduce_parts_and_wholes` | W10 | K.OA.A.1 | 1 (K.OA.A.1) |
| Part-whole model | `K_Part_whole_model` | W10 | K.OA.A.3 | 2 (K.OA.A.3) |
| Write number sentences | `K_Write_number_sentences` | W11 | K.OA.A.1 | 3 (K.OA.A.1) |
| Fact families - addition facts | `K_Fact_families_addition_facts` | W11 | K.OA.A.1, K.OA.A.3, 1.OA.B.3 | 4 (K.OA.A.1) |
| Number bonds within 10 | `K_Number_bonds_within_10` | W11 | K.OA.A.3 | 5 (K.OA.A.3) |
| Systematic number bonds within 10 | `K_Systematic_number_bonds_within_10` | W11 | K.OA.A.3 | 6 (K.OA.A.3) |
| Number bonds to 10 | `K_Number_bonds_to_10` | W12 | K.OA.A.4 | 7 (K.OA.A.4) |
| Addition - add together | `K_Addition_add_together` | W12 | K.OA.A.1 | 8 (K.OA.A.1) |
| Addition - add more | `K_Addition_add_more` | W12 | K.OA.A.2 | 9 (K.OA.A.2) |
| Addition problems | `K_Addition_problems` | W13 | K.OA.A.2 | 10 (K.OA.A.2) |
| Find a part | `K_Find_a_part` | W13 | K.OA.A.3 | 11 (K.OA.A.3) |
| Fact families - the eight facts | `K_Fact_families_the_eight_facts` | W13 | K.OA.A.1, 1.OA.B.3, 1.OA.B.4 | 12 (K.OA.A.1) |
| Subtraction - find a part | `K_Subtraction_find_a_part` | W14 | K.OA.A.1 | 13 (K.OA.A.1) |
| Subtraction - take away cross out (How many left ) | `K_Subtraction_take_away_cross_out` | W14 | K.OA.A.1 | 14 (K.OA.A.1) |
| Subtraction - take away (How many left ) | `K_Subtraction_take_away_How_many_left` | W14 | K.OA.A.2 | 15 (K.OA.A.2) |
| Subtraction on a number line | `K_Subtraction_on_a_number_line` | W14 | K.OA.A.1 | 16 (K.OA.A.1) |
| Add or subtract 1 or 2 | `K_Add_or_subtract_1_or_2` | W15 | K.OA.A.5 | 17 (K.OA.A.5) |

Calendar notes:

- priority: test week W16 (standard W15)
- intervention: test week W16 (standard W15)

## K.OA.2 Addition and Subtraction within 20 (W15-W17)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 5 | W18 |
| Priority | 5 | 5 | W18 |
| Normal | 6 | 6 | W17 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 5 written vertically (column form) | `K_Add_subtract_within_5_column` | W16 | K.OA.A.5 | 1 (K.OA.A.5) |
| Add by counting on within 10 | `K_Add_by_counting_on_within_20` | W17 | K.OA.A.2, K.OA.A.1, K.CC.A.2, 1.OA.C.6 | 2 (K.OA.A.2) |
| Doubles | `K_Doubles` | W17 | K.OA.A.1, 1.OA.C.6 | 3 (K.OA.A.1) |
| Subtraction - counting back | `K_Subtraction_counting_back` | W18 | K.OA.A.2, K.OA.A.1, 1.OA.C.5 | 4 (K.OA.A.2) |
| Subtraction - finding the difference | `K_Subtraction_finding_the_difference` | W18 | K.OA.A.1, 1.OA.C.5 | 5 (K.OA.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 5 written vertically (column form) | `K_Add_subtract_within_5_column` | W16 | K.OA.A.5 | 1 (K.OA.A.5) |
| Add by counting on within 10 | `K_Add_by_counting_on_within_20` | W17 | K.OA.A.2, K.OA.A.1, K.CC.A.2, 1.OA.C.6 | 2 (K.OA.A.2) |
| Doubles | `K_Doubles` | W17 | K.OA.A.1, 1.OA.C.6 | 3 (K.OA.A.1) |
| Subtraction - counting back | `K_Subtraction_counting_back` | W18 | K.OA.A.2, K.OA.A.1, 1.OA.C.5 | 4 (K.OA.A.2) |
| Subtraction - finding the difference | `K_Subtraction_finding_the_difference` | W18 | K.OA.A.1, 1.OA.C.5 | 5 (K.OA.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 5 written vertically (column form) | `K_Add_subtract_within_5_column` | W15 | K.OA.A.5 | 1 (K.OA.A.5) |
| Add by counting on within 10 | `K_Add_by_counting_on_within_20` | W15 | K.OA.A.2, K.OA.A.1, K.CC.A.2, 1.OA.C.6 | 2 (K.OA.A.2) |
| Doubles | `K_Doubles` | W16 | K.OA.A.1, 1.OA.C.6 | 3 (K.OA.A.1) |
| Subtraction - counting back | `K_Subtraction_counting_back` | W16 | K.OA.A.2, K.OA.A.1, 1.OA.C.5 | 4 (K.OA.A.2) |
| Subtraction - finding the difference | `K_Subtraction_finding_the_difference` | W17 | K.OA.A.1, 1.OA.C.5 | 5 (K.OA.A.1) |
| Missing number problems | `K_Missing_number_problems` | W17 | K.OA.A.1, 1.OA.D.8 | 6 (K.OA.A.1) |

Calendar notes:

- priority: test week W18 (standard W17)
- intervention: test week W18 (standard W17)

## K.OA.3 Multiplication and Division (W08-W17)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 1 | 2 | W17 |
| Priority | 1 | 2 | W17 |
| Normal | 2 | 4 | W17 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count in 10s | `K_Count_in_10s` | W09 | K.CC.A.1, 2.NBT.A.2 | 1 (K.CC.A.1), 2 (K.CC.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count in 10s | `K_Count_in_10s` | W09 | K.CC.A.1, 2.NBT.A.2 | 1 (K.CC.A.1), 2 (K.CC.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count in 10s | `K_Count_in_10s` | W08 | K.CC.A.1, 2.NBT.A.2 | 1 (K.CC.A.1), 2 (K.CC.A.1) |
| Make doubles | `K_Make_doubles` | W17 | K.OA.A.1, 1.OA.C.6 | 3 (K.OA.A.1), 4 (K.OA.A.1) |

## G1.G.1 Shape (W12-W15)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 10 | W15 |
| Priority | 7 | 7 | W15 |
| Normal | 10 | 10 | W15 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count sides on 2D shapes | `G1_Count_sides_on_2D_shapes` | W12 | 1.G.A.1 | 1 (1.G.A.1), 2 (1.G.A.1) |
| Count vertices on 2D shapes | `G1_Count_vertices_on_2D_shapes` | W12 | 1.G.A.1 | 3 (1.G.A.1), 4 (1.G.A.1) |
| Sort 2D shapes | `G1_Sort_2D_shapes` | W13 | 1.G.A.1, K.G.B.4 | 5 (1.G.A.1), 6 (1.G.A.1) |
| Make patterns with 2D and 3D shapes | `G1_Make_patterns_with_2D_and_3D_shapes` | W14 | K.G.A.2 | 7 (K.G.A.2), 8 (K.G.A.2) |
| Recognise 2D and 3D shapes | `G1_Recognise_2D_and_3D_shapes` | W14 | 1.G.A.1 | 9 (1.G.A.1), 10 (1.G.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count sides on 2D shapes | `G1_Count_sides_on_2D_shapes` | W12 | 1.G.A.1 | 1 (1.G.A.1) |
| Count vertices on 2D shapes | `G1_Count_vertices_on_2D_shapes` | W12 | 1.G.A.1 | 2 (1.G.A.1) |
| Sort 2D shapes | `G1_Sort_2D_shapes` | W13 | 1.G.A.1, K.G.B.4 | 3 (1.G.A.1) |
| Count faces on 3D shapes | `G1_Count_faces_on_3D_shapes` | W13 | 1.G.A.1, 2.G.A.1 | 4 (1.G.A.1) |
| Sort 3D shapes | `G1_Sort_3D_shapes` | W14 | 1.G.A.1, K.G.B.4 | 5 (1.G.A.1) |
| Make patterns with 2D and 3D shapes | `G1_Make_patterns_with_2D_and_3D_shapes` | W14 | K.G.A.2 | 6 (K.G.A.2) |
| Recognise 2D and 3D shapes | `G1_Recognise_2D_and_3D_shapes` | W15 | 1.G.A.1 | 7 (1.G.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Count sides on 2D shapes | `G1_Count_sides_on_2D_shapes` | W12 | 1.G.A.1 | 1 (1.G.A.1) |
| Count vertices on 2D shapes | `G1_Count_vertices_on_2D_shapes` | W13 | 1.G.A.1 | 2 (1.G.A.1) |
| Draw 2D shapes | `G1_Draw_2D_shapes` | W13 | 1.G.A.1, 2.G.A.1, K.G.B.5 | 3 (1.G.A.1) |
| Sort 2D shapes | `G1_Sort_2D_shapes` | W13 | 1.G.A.1, K.G.B.4 | 4 (1.G.A.1) |
| Count faces on 3D shapes | `G1_Count_faces_on_3D_shapes` | W14 | 1.G.A.1, 2.G.A.1 | 5 (1.G.A.1) |
| Count edges on 3D shapes | `G1_Count_edges_on_3D_shapes` | W14 | 1.G.A.1, 2.G.A.1 | 6 (1.G.A.1) |
| Count vertices on 3D shapes | `G1_Count_vertices_on_3D_shapes` | W14 | 1.G.A.1, 2.G.A.1 | 7 (1.G.A.1) |
| Sort 3D shapes | `G1_Sort_3D_shapes` | W14 | 1.G.A.1, K.G.B.4 | 8 (1.G.A.1) |
| Make patterns with 2D and 3D shapes | `G1_Make_patterns_with_2D_and_3D_shapes` | W15 | K.G.A.2 | 9 (K.G.A.2) |
| Recognise 2D and 3D shapes | `G1_Recognise_2D_and_3D_shapes` | W15 | 1.G.A.1 | 10 (1.G.A.1) |

Calendar notes:

- standard: on the calendar more than once: Sort 2D shapes (W13, W15)

## G1.G.2 Fractions (W16-W18)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 8 | 8 | W19 |
| Priority | 9 | 9 | W19 |
| Normal | 9 | 9 | W18 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Introduction to parts and whole | `G1_Introduction_to_parts_and_whole` | W15 | 1.G.A.3 | 1 (1.G.A.3) |
| Equal and unequal parts | `G1_Equal_and_unequal_parts` | W16 | 1.G.A.3 | 2 (1.G.A.3) |
| Recognise a half | `G1_Recognise_a_half` | W16 | 1.G.A.3 | 3 (1.G.A.3) |
| Find a half | `G1_Find_a_half` | W17 | 1.G.A.3 | 4 (1.G.A.3) |
| Recognise a quarter | `G1_Recognise_a_quarter` | W17 | 1.G.A.3 | 5 (1.G.A.3) |
| Find a quarter | `G1_Find_a_quarter` | W18 | 1.G.A.3 | 6 (1.G.A.3) |
| Find the whole | `G1_Find_the_whole` | W18 | 1.G.A.3 | 7 (1.G.A.3) |
| Recognise three quarters | `G1_Recognise_three_quarters` | W19 | 1.G.A.3 | 8 (1.G.A.3) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Introduction to parts and whole | `G1_Introduction_to_parts_and_whole` | W16 | 1.G.A.3 | 1 (1.G.A.3) |
| Equal and unequal parts | `G1_Equal_and_unequal_parts` | W16 | 1.G.A.3 | 2 (1.G.A.3) |
| Recognise a half | `G1_Recognise_a_half` | W16 | 1.G.A.3 | 3 (1.G.A.3) |
| Find a half | `G1_Find_a_half` | W17 | 1.G.A.3 | 4 (1.G.A.3) |
| Recognise a quarter | `G1_Recognise_a_quarter` | W17 | 1.G.A.3 | 5 (1.G.A.3) |
| Find a quarter | `G1_Find_a_quarter` | W17 | 1.G.A.3 | 6 (1.G.A.3) |
| Find the whole | `G1_Find_the_whole` | W18 | 1.G.A.3 | 7 (1.G.A.3) |
| Unit fractions | `G1_Unit_fractions` | W18 | 1.G.A.3, 3.NF.A.1 | 8 (1.G.A.3) |
| Recognise three quarters | `G1_Recognise_three_quarters` | W19 | 1.G.A.3 | 9 (1.G.A.3) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Introduction to parts and whole | `G1_Introduction_to_parts_and_whole` | W16 | 1.G.A.3 | 1 (1.G.A.3) |
| Equal and unequal parts | `G1_Equal_and_unequal_parts` | W16 | 1.G.A.3 | 2 (1.G.A.3) |
| Recognise a half | `G1_Recognise_a_half` | W16 | 1.G.A.3 | 3 (1.G.A.3) |
| Find a half | `G1_Find_a_half` | W17 | 1.G.A.3 | 4 (1.G.A.3) |
| Recognise a quarter | `G1_Recognise_a_quarter` | W17 | 1.G.A.3 | 5 (1.G.A.3) |
| Find a quarter | `G1_Find_a_quarter` | W17 | 1.G.A.3 | 6 (1.G.A.3) |
| Find the whole | `G1_Find_the_whole` | W17 | 1.G.A.3 | 7 (1.G.A.3) |
| Unit fractions | `G1_Unit_fractions` | W18 | 1.G.A.3, 3.NF.A.1 | 8 (1.G.A.3) |
| Recognise three quarters | `G1_Recognise_three_quarters` | W18 | 1.G.A.3 | 9 (1.G.A.3) |

Calendar notes:

- priority: test week W19 (standard W18)
- intervention: test week W19 (standard W18)
- intervention: taught before the unit weeks (W16): Introduction to parts and whole (W15)

## G1.G.3 Position and Direction (W18-W20)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W20 |
| Priority | 4 | 8 | W20 |
| Normal | 6 | 12 | W20 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compose and recompose shapes | `G1_Compose_and_recompose_shapes` | W15 | 1.G.A.2 | 1 (1.G.A.2), 2 (1.G.A.2) |
| Language of position | `G1_Language_of_position` | W20 | K.G.A.1 | 3 (K.G.A.1), 4 (K.G.A.1) |
| Describe turns | `G1_Describe_turns` | W20 | K.G.A.1 | 5 (K.G.A.1), 6 (K.G.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compose and recompose shapes | `G1_Compose_and_recompose_shapes` | W15 | 1.G.A.2 | 1 (1.G.A.2), 2 (1.G.A.2) |
| Language of position | `G1_Language_of_position` | W19 | K.G.A.1 | 3 (K.G.A.1), 4 (K.G.A.1) |
| Describe movement | `G1_Describe_movement` | W20 | K.G.A.1 | 5 (K.G.A.1), 6 (K.G.A.1) |
| Describe turns | `G1_Describe_turns` | W20 | K.G.A.1 | 7 (K.G.A.1), 8 (K.G.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compose and recompose shapes | `G1_Compose_and_recompose_shapes` | W16 | 1.G.A.2 | 1 (1.G.A.2), 2 (1.G.A.2) |
| Language of position | `G1_Language_of_position` | W18 | K.G.A.1 | 3 (K.G.A.1), 4 (K.G.A.1) |
| Describe movement | `G1_Describe_movement` | W19 | K.G.A.1 | 5 (K.G.A.1), 6 (K.G.A.1) |
| Describe turns | `G1_Describe_turns` | W19 | K.G.A.1 | 7 (K.G.A.1), 8 (K.G.A.1) |
| Describe movement and turns | `G1_Describe_movement_and_turns` | W19 | K.G.A.1 | 9 (K.G.A.1), 10 (K.G.A.1) |
| Shape patterns with turns | `G1_Shape_patterns_with_turns` | W20 | 1.G.A.1 | 11 (1.G.A.1), 12 (1.G.A.1) |

Calendar notes:

- intervention: taught before the unit weeks (W18): Compose and recompose shapes (W15)
- priority: taught before the unit weeks (W18): Compose and recompose shapes (W15)
- standard: taught before the unit weeks (W18): Compose and recompose shapes (W16)

## G1.MD.2 Length and Height (W20-W21)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W22 |
| Priority | 3 | 6 | W21 |
| Normal | 3 | 6 | W21 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Measure length with cubes | `G1_Measure_in_centimetres` | W20 | 1.MD.A.2, 1.MD.A.1, 2.MD.A.1 | 1 (1.MD.A.2), 2 (1.MD.A.2) |
| Compare lengths and heights | `G1_Compare_lengths_and_heights` | W21 | 1.MD.A.1, 2.MD.A.4 | 3 (1.MD.A.1), 4 (1.MD.A.1) |
| Order lengths and heights | `G1_Order_lengths_and_heights` | W22 | 1.MD.A.1, 2.MD.A.4 | 5 (1.MD.A.1), 6 (1.MD.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Measure length with cubes | `G1_Measure_in_centimetres` | W20 | 1.MD.A.2, 1.MD.A.1, 2.MD.A.1 | 1 (1.MD.A.2), 2 (1.MD.A.2) |
| Compare lengths and heights | `G1_Compare_lengths_and_heights` | W21 | 1.MD.A.1, 2.MD.A.4 | 3 (1.MD.A.1), 4 (1.MD.A.1) |
| Order lengths and heights | `G1_Order_lengths_and_heights` | W21 | 1.MD.A.1, 2.MD.A.4 | 5 (1.MD.A.1), 6 (1.MD.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Measure length with cubes | `G1_Measure_in_centimetres` | W20 | 1.MD.A.2, 1.MD.A.1, 2.MD.A.1 | 1 (1.MD.A.2), 2 (1.MD.A.2) |
| Compare lengths and heights | `G1_Compare_lengths_and_heights` | W21 | 1.MD.A.1, 2.MD.A.4 | 3 (1.MD.A.1), 4 (1.MD.A.1) |
| Order lengths and heights | `G1_Order_lengths_and_heights` | W21 | 1.MD.A.1, 2.MD.A.4 | 5 (1.MD.A.1), 6 (1.MD.A.1) |

Calendar notes:

- intervention: test week W22 (standard W21)

## G1.MD.3 Mass, Capacity and Temperature (W22-W22)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 2 | 4 | W23 |
| Priority | 2 | 4 | W22 |
| Normal | 2 | 4 | W22 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compare mass | `G1_Compare_mass` | W22 | K.MD.A.2 | 1 (K.MD.A.2), 2 (K.MD.A.2) |
| Compare volume and capacity | `G1_Compare_volume_and_capacity` | W23 | K.MD.A.2, 1.MD.A.1 (readiness), 3.MD.A.2 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compare mass | `G1_Compare_mass` | W22 | K.MD.A.2 | 1 (K.MD.A.2), 2 (K.MD.A.2) |
| Compare volume and capacity | `G1_Compare_volume_and_capacity` | W22 | K.MD.A.2, 1.MD.A.1 (readiness), 3.MD.A.2 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Compare mass | `G1_Compare_mass` | W22 | K.MD.A.2 | 1 (K.MD.A.2), 2 (K.MD.A.2) |
| Compare volume and capacity | `G1_Compare_volume_and_capacity` | W22 | K.MD.A.2, 1.MD.A.1 (readiness), 3.MD.A.2 | 3 (K.MD.A.2), 4 (K.MD.A.2) |

Calendar notes:

- intervention: test week W23 (standard W22)

## G1.MD.4 Time (W22-W23)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 1 | 2 | W23 |
| Priority | 1 | 2 | W23 |
| Normal | 3 | 6 | W23 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| O'clock and half past | `G1_Oclock_and_half_past` | W23 | 1.MD.B.3 | 1 (1.MD.B.3), 2 (1.MD.B.3) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| O'clock and half past | `G1_Oclock_and_half_past` | W23 | 1.MD.B.3 | 1 (1.MD.B.3), 2 (1.MD.B.3) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| O'clock and half past | `G1_Oclock_and_half_past` | W22 | 1.MD.B.3 | 1 (1.MD.B.3), 2 (1.MD.B.3) |
| Hours in a day | `G1_Hours_in_a_day` | W22 | 1.MD.B.3 (readiness), 2.MD.C.7 (readiness), 1.MD.B.3 | 3 (1.MD.B.3), 4 (1.MD.B.3) |
| Minutes in an hour | `G1_Minutes_in_an_hour` | W23 | 1.MD.B.3 (readiness), 2.MD.C.7 (readiness), 1.MD.B.3, 4.MD.A.1 | 5 (1.MD.B.3), 6 (1.MD.B.3) |

## G1.MD.5 Statistics (W23-W25)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W25 |
| Priority | 4 | 8 | W25 |
| Normal | 5 | 10 | W25 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Make tally charts | `G1_Make_tally_charts` | W23 | 1.MD.C.4 | 1 (1.MD.C.4), 2 (1.MD.C.4) |
| Draw pictograms (1-1) | `G1_Draw_pictograms_1_1` | W25 | 1.MD.C.4, 2.MD.D.10 | 3 (1.MD.C.4), 4 (1.MD.C.4) |
| Interpret pictograms (1-1) | `G1_Interpret_pictograms_1_1` | W25 | 1.MD.C.4, 2.MD.D.10 | 5 (1.MD.C.4), 6 (1.MD.C.4) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Make tally charts | `G1_Make_tally_charts` | W23 | 1.MD.C.4 | 1 (1.MD.C.4), 2 (1.MD.C.4) |
| Tables | `G1_Tables` | W23 | 1.MD.C.4 | 3 (1.MD.C.4), 4 (1.MD.C.4) |
| Draw pictograms (1-1) | `G1_Draw_pictograms_1_1` | W25 | 1.MD.C.4, 2.MD.D.10 | 5 (1.MD.C.4), 6 (1.MD.C.4) |
| Interpret pictograms (1-1) | `G1_Interpret_pictograms_1_1` | W25 | 1.MD.C.4, 2.MD.D.10 | 7 (1.MD.C.4), 8 (1.MD.C.4) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Make tally charts | `G1_Make_tally_charts` | W23 | 1.MD.C.4 | 1 (1.MD.C.4), 2 (1.MD.C.4) |
| Tables | `G1_Tables` | W23 | 1.MD.C.4 | 3 (1.MD.C.4), 4 (1.MD.C.4) |
| Block diagrams | `G1_Block_diagrams` | W23 | 1.MD.C.4, 2.MD.D.10 | 5 (1.MD.C.4), 6 (1.MD.C.4) |
| Draw pictograms (1-1) | `G1_Draw_pictograms_1_1` | W24 | 1.MD.C.4, 2.MD.D.10 | 7 (1.MD.C.4), 8 (1.MD.C.4) |
| Interpret pictograms (1-1) | `G1_Interpret_pictograms_1_1` | W25 | 1.MD.C.4, 2.MD.D.10 | 9 (1.MD.C.4), 10 (1.MD.C.4) |

## G1.NBT.1 Place Value (W04-W08)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 12 | 12 | W09 |
| Priority | 16 | 16 | W09 |
| Normal | 17 | 17 | W09 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 20 | `G1_Numbers_to_20` | W04 | 1.NBT.B.2 | 1 (1.NBT.B.2) |
| Count objects to 100 by making 10s | `G1_Count_objects_to_100_by_making_10s` | W04 | 1.NBT.A.1, 1.NBT.B.2 | 2 (1.NBT.A.1) |
| Recognize tens and ones | `G1_Recognise_tens_and_ones` | W05 | 1.NBT.B.2 | 3 (1.NBT.B.2) |
| Use a place value chart | `G1_Use_a_place_value_chart` | W05 | 1.NBT.B.2 | 4 (1.NBT.B.2) |
| Partition numbers to 100 | `G1_Partition_numbers_to_100` | W06 | 1.NBT.B.2 | 5 (1.NBT.B.2) |
| Flexibly partition numbers to 100 | `G1_Flexibly_partition_numbers_to_100` | W06 | 1.NBT.B.2, 2.NBT.A.1 | 6 (1.NBT.B.2) |
| 10s on the number line to 100 | `G1_10s_on_the_number_line_to_100` | W06 | 1.NBT.A.1, 2.MD.B.6 | 7 (1.NBT.A.1) |
| 10s and 1s on the number line to 100 | `G1_10s_and_1s_on_the_number_line_to_100` | W07 | 1.NBT.A.1, 2.MD.B.6 | 8 (1.NBT.A.1) |
| Compare numbers | `G1_Compare_numbers` | W07 | 1.NBT.B.3 | 9 (1.NBT.B.3) |
| Order objects and numbers | `G1_Order_objects_and_numbers` | W08 | 1.NBT.B.3 | 10 (1.NBT.B.3) |
| Count in 2s, 5s and 10s | `G1_Count_in_2s_5s_and_10s` | W08 | 1.NBT.A.1, 2.NBT.A.2 | 11 (1.NBT.A.1) |
| Count on to 120 | `G1_Count_on_to_120` | W08 | 1.NBT.A.1 | 12 (1.NBT.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 20 | `G1_Numbers_to_20` | W04 | 1.NBT.B.2 | 1 (1.NBT.B.2) |
| Count objects to 100 by making 10s | `G1_Count_objects_to_100_by_making_10s` | W04 | 1.NBT.A.1, 1.NBT.B.2 | 2 (1.NBT.A.1) |
| Recognize tens and ones | `G1_Recognise_tens_and_ones` | W04 | 1.NBT.B.2 | 3 (1.NBT.B.2) |
| Use a place value chart | `G1_Use_a_place_value_chart` | W05 | 1.NBT.B.2 | 4 (1.NBT.B.2) |
| Partition numbers to 100 | `G1_Partition_numbers_to_100` | W05 | 1.NBT.B.2 | 5 (1.NBT.B.2) |
| Write numbers to 100 in words | `G1_Write_numbers_to_100_in_words` | W06 | 1.NBT.A.1, 2.NBT.A.3 | 6 (1.NBT.A.1) |
| Flexibly partition numbers to 100 | `G1_Flexibly_partition_numbers_to_100` | W06 | 1.NBT.B.2, 2.NBT.A.1 | 7 (1.NBT.B.2) |
| Write numbers to 100 in expanded form | `G1_Write_numbers_to_100_in_expanded_form` | W06 | 1.NBT.B.2, 2.NBT.A.3 | 8 (1.NBT.B.2) |
| 10s on the number line to 100 | `G1_10s_on_the_number_line_to_100` | W06 | 1.NBT.A.1, 2.MD.B.6 | 9 (1.NBT.A.1) |
| 10s and 1s on the number line to 100 | `G1_10s_and_1s_on_the_number_line_to_100` | W07 | 1.NBT.A.1, 2.MD.B.6 | 10 (1.NBT.A.1) |
| Estimate numbers on a number line | `G1_Estimate_numbers_on_a_number_line` | W07 | 1.NBT.A.1, 2.MD.B.6 | 11 (1.NBT.A.1) |
| Compare numbers | `G1_Compare_numbers` | W07 | 1.NBT.B.3 | 12 (1.NBT.B.3) |
| Order objects and numbers | `G1_Order_objects_and_numbers` | W08 | 1.NBT.B.3 | 13 (1.NBT.B.3) |
| Count in 2s, 5s and 10s | `G1_Count_in_2s_5s_and_10s` | W08 | 1.NBT.A.1, 2.NBT.A.2 | 14 (1.NBT.A.1) |
| Count in 3s | `G1_Count_in_3s` | W08 | 1.NBT.A.1 | 15 (1.NBT.A.1) |
| Count on to 120 | `G1_Count_on_to_120` | W09 | 1.NBT.A.1 | 16 (1.NBT.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 20 | `G1_Numbers_to_20` | W04 | 1.NBT.B.2 | 1 (1.NBT.B.2) |
| Count objects to 100 by making 10s | `G1_Count_objects_to_100_by_making_10s` | W04 | 1.NBT.A.1, 1.NBT.B.2 | 2 (1.NBT.A.1) |
| Recognize tens and ones | `G1_Recognise_tens_and_ones` | W05 | 1.NBT.B.2 | 3 (1.NBT.B.2) |
| Use a place value chart | `G1_Use_a_place_value_chart` | W05 | 1.NBT.B.2 | 4 (1.NBT.B.2) |
| Partition numbers to 100 | `G1_Partition_numbers_to_100` | W05 | 1.NBT.B.2 | 5 (1.NBT.B.2) |
| Write numbers to 100 in words | `G1_Write_numbers_to_100_in_words` | W06 | 1.NBT.A.1, 2.NBT.A.3 | 6 (1.NBT.A.1) |
| Flexibly partition numbers to 100 | `G1_Flexibly_partition_numbers_to_100` | W06 | 1.NBT.B.2, 2.NBT.A.1 | 7 (1.NBT.B.2) |
| Write numbers to 100 in expanded form | `G1_Write_numbers_to_100_in_expanded_form` | W06 | 1.NBT.B.2, 2.NBT.A.3 | 8 (1.NBT.B.2) |
| 10s on the number line to 100 | `G1_10s_on_the_number_line_to_100` | W06 | 1.NBT.A.1, 2.MD.B.6 | 9 (1.NBT.A.1) |
| 10s and 1s on the number line to 100 | `G1_10s_and_1s_on_the_number_line_to_100` | W07 | 1.NBT.A.1, 2.MD.B.6 | 10 (1.NBT.A.1) |
| Estimate numbers on a number line | `G1_Estimate_numbers_on_a_number_line` | W07 | 1.NBT.A.1, 2.MD.B.6 | 11 (1.NBT.A.1) |
| Compare objects | `G1_Compare_objects` | W07 | 1.NBT.B.3 | 12 (1.NBT.B.3) |
| Compare numbers | `G1_Compare_numbers` | W07 | 1.NBT.B.3 | 13 (1.NBT.B.3) |
| Order objects and numbers | `G1_Order_objects_and_numbers` | W08 | 1.NBT.B.3 | 14 (1.NBT.B.3) |
| Count in 2s, 5s and 10s | `G1_Count_in_2s_5s_and_10s` | W08 | 1.NBT.A.1, 2.NBT.A.2 | 15 (1.NBT.A.1) |
| Count in 3s | `G1_Count_in_3s` | W08 | 1.NBT.A.1 | 16 (1.NBT.A.1) |
| Count on to 120 | `G1_Count_on_to_120` | W09 | 1.NBT.A.1 | 17 (1.NBT.A.1) |

## G1.OA.1 Addition and Subtraction (W01-W03)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 6 | 12 | W04 |
| Priority | 10 | 10 | W04 |
| Normal | 10 | 10 | W03 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Bonds to 10 | `G1_Bonds_to_10` | W01 | 1.OA.C.6, K.OA.A.4 | 1 (1.OA.C.6), 2 (1.OA.C.6) |
| Fact families - addition and subtraction bonds within 20 | `G1_Fact_families_addition_and_subtraction_bonds_within_20` | W01 | 1.OA.B.3, 1.OA.B.4, 1.OA.C.6 | 3 (1.OA.B.3), 4 (1.OA.B.4) |
| Add by making 10 | `G1_Add_by_making_10` | W03 | 1.OA.B.3, 1.OA.C.6 | 5 (1.OA.C.6), 6 (1.OA.C.6) |
| Subtract across 10 | `G1_Subtract_across_10` | W03 | 1.OA.C.6 | 7 (1.OA.C.6), 8 (1.OA.C.6) |
| Missing number problems | `G1_Missing_number_problems` | W04 | 1.OA.D.8 | 9 (1.OA.D.8), 10 (1.OA.D.8) |
| Solve one-step word problems within 20 using bar models | `G1_Word_problems_within_20_bar_models` | W04 | 1.OA.A.1 | 11 (1.OA.A.1), 12 (1.OA.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Bonds to 10 | `G1_Bonds_to_10` | W01 | 1.OA.C.6, K.OA.A.4 | 1 (1.OA.C.6) |
| Fact families - addition and subtraction bonds within 20 | `G1_Fact_families_addition_and_subtraction_bonds_within_20` | W01 | 1.OA.B.3, 1.OA.B.4, 1.OA.C.6 | 2 (1.OA.B.3) |
| Related facts | `G1_Related_facts` | W01 | 1.OA.B.4, 1.NBT.C.4, 1.NBT.C.6, 1.OA.B.3 | 3 (1.NBT.C.4) |
| Add and subtract 1s | `G1_Add_and_subtract_1s` | W02 | 1.OA.C.5, 1.NBT.C.4, 1.OA.C.6 | 4 (1.NBT.C.4) |
| Add by making 10 | `G1_Add_by_making_10` | W03 | 1.OA.B.3, 1.OA.C.6 | 5 (1.OA.C.6) |
| Add three 1-digit numbers | `G1_Add_three_1digit_numbers` | W03 | 1.OA.A.2, 1.OA.B.3 | 6 (1.OA.A.2) |
| Subtract across 10 | `G1_Subtract_across_10` | W03 | 1.OA.C.6 | 7 (1.OA.C.6) |
| Compare number sentences | `G1_Compare_number_sentences` | W04 | 1.OA.D.7 | 8 (1.OA.D.7) |
| Missing number problems | `G1_Missing_number_problems` | W04 | 1.OA.D.8 | 9 (1.OA.D.8) |
| Solve one-step word problems within 20 using bar models | `G1_Word_problems_within_20_bar_models` | W04 | 1.OA.A.1 | 10 (1.OA.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Bonds to 10 | `G1_Bonds_to_10` | W01 | 1.OA.C.6, K.OA.A.4 | 1 (1.OA.C.6) |
| Fact families - addition and subtraction bonds within 20 | `G1_Fact_families_addition_and_subtraction_bonds_within_20` | W01 | 1.OA.B.3, 1.OA.B.4, 1.OA.C.6 | 2 (1.OA.B.3) |
| Related facts | `G1_Related_facts` | W01 | 1.OA.B.4, 1.NBT.C.4, 1.NBT.C.6, 1.OA.B.3 | 3 (1.NBT.C.4) |
| Add and subtract 1s | `G1_Add_and_subtract_1s` | W01 | 1.OA.C.5, 1.NBT.C.4, 1.OA.C.6 | 4 (1.NBT.C.4) |
| Add by making 10 | `G1_Add_by_making_10` | W02 | 1.OA.B.3, 1.OA.C.6 | 5 (1.OA.C.6) |
| Add three 1-digit numbers | `G1_Add_three_1digit_numbers` | W02 | 1.OA.A.2, 1.OA.B.3 | 6 (1.OA.A.2) |
| Subtract across 10 | `G1_Subtract_across_10` | W03 | 1.OA.C.6 | 7 (1.OA.C.6) |
| Compare number sentences | `G1_Compare_number_sentences` | W03 | 1.OA.D.7 | 8 (1.OA.D.7) |
| Missing number problems | `G1_Missing_number_problems` | W03 | 1.OA.D.8 | 9 (1.OA.D.8) |
| Solve one-step word problems within 20 using bar models | `G1_Word_problems_within_20_bar_models` | W03 | 1.OA.A.1 | 10 (1.OA.A.1) |

Calendar notes:

- priority: test week W04 (standard W03)
- intervention: test week W04 (standard W03)

## G2.G.1 Fractions A (W27-W27)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 2 | 4 | W28 |
| Priority | 2 | 4 | W28 |
| Normal | 2 | 4 | W27 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Partition a rectangle into rows and columns of squares | `G2_Partition_rectangle_rows_columns_squares` | W26 | 2.G.A.2 | 1 (2.G.A.2), 2 (2.G.A.2) |
| Understand the whole | `G2_Understand_the_whole` | W28 | 2.G.A.3, 3.NF.A.1 | 3 (2.G.A.3), 4 (2.G.A.3) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Partition a rectangle into rows and columns of squares | `G2_Partition_rectangle_rows_columns_squares` | W26 | 2.G.A.2 | 1 (2.G.A.2), 2 (2.G.A.2) |
| Understand the whole | `G2_Understand_the_whole` | W28 | 2.G.A.3, 3.NF.A.1 | 3 (2.G.A.3), 4 (2.G.A.3) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Partition a rectangle into rows and columns of squares | `G2_Partition_rectangle_rows_columns_squares` | W26 | 2.G.A.2 | 1 (2.G.A.2), 2 (2.G.A.2) |
| Understand the whole | `G2_Understand_the_whole` | W27 | 2.G.A.3, 3.NF.A.1 | 3 (2.G.A.3), 4 (2.G.A.3) |

Calendar notes:

- priority: test week W28 (standard W27)
- intervention: test week W28 (standard W27)
- intervention: taught before the unit weeks (W27): Partition a rectangle into rows and columns of squares (W26)
- priority: taught before the unit weeks (W27): Partition a rectangle into rows and columns of squares (W26)
- standard: taught before the unit weeks (W27): Partition a rectangle into rows and columns of squares (W26)

## G2.G.2 Shape (W28-W29)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 10 | W30 |
| Priority | 5 | 10 | W30 |
| Normal | 7 | 7 | W29 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Recognise and describe 2D shapes | `G2_Recognise_and_describe_2D_shapes` | W28 | 2.G.A.1, K.G.A.2 | 1 (2.G.A.1), 2 (2.G.A.1) |
| Recognise and describe 3D shapes | `G2_Recognise_and_describe_3D_shapes` | W29 | 2.G.A.1, 1.G.A.1 | 3 (2.G.A.1), 4 (2.G.A.1) |
| Turns and angles | `G2_Turns_and_angles` | W29 | 2.G.A.1 | 5 (2.G.A.1), 6 (2.G.A.1) |
| Right angles | `G2_Right_angles` | W30 | 2.G.A.1, 4.G.A.2 | 7 (2.G.A.1), 8 (2.G.A.1) |
| Draw polygons | `G2_Draw_polygons` | W30 | 2.G.A.1 | 9 (2.G.A.1), 10 (2.G.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Recognise and describe 2D shapes | `G2_Recognise_and_describe_2D_shapes` | W28 | 2.G.A.1, K.G.A.2 | 1 (2.G.A.1), 2 (2.G.A.1) |
| Recognise and describe 3D shapes | `G2_Recognise_and_describe_3D_shapes` | W29 | 2.G.A.1, 1.G.A.1 | 3 (2.G.A.1), 4 (2.G.A.1) |
| Turns and angles | `G2_Turns_and_angles` | W29 | 2.G.A.1 | 5 (2.G.A.1), 6 (2.G.A.1) |
| Right angles | `G2_Right_angles` | W29 | 2.G.A.1, 4.G.A.2 | 7 (2.G.A.1), 8 (2.G.A.1) |
| Draw polygons | `G2_Draw_polygons` | W30 | 2.G.A.1 | 9 (2.G.A.1), 10 (2.G.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Measure and draw accurately | `G2_Measure_and_draw_accurately` | W23 | 2.MD.A.1, 3.MD.B.4 | 1 (2.MD.A.1) |
| Recognise and describe 2D shapes | `G2_Recognise_and_describe_2D_shapes` | W28 | 2.G.A.1, K.G.A.2 | 2 (2.G.A.1) |
| Recognise and describe 3D shapes | `G2_Recognise_and_describe_3D_shapes` | W28 | 2.G.A.1, 1.G.A.1 | 3 (2.G.A.1) |
| Turns and angles | `G2_Turns_and_angles` | W28 | 2.G.A.1 | 4 (2.G.A.1) |
| Make 3D shapes | `G2_Make_3D_shapes` | W28 | 2.G.A.1, 1.G.A.1, K.G.B.5, 1.G.A.2 | 5 (2.G.A.1) |
| Right angles | `G2_Right_angles` | W29 | 2.G.A.1, 4.G.A.2 | 6 (2.G.A.1) |
| Draw polygons | `G2_Draw_polygons` | W29 | 2.G.A.1 | 7 (2.G.A.1) |

Calendar notes:

- priority: test week W30 (standard W29)
- intervention: test week W30 (standard W29)
- priority: on the calendar more than once: Recognise and describe 2D shapes (W28, W30)
- standard: taught before the unit weeks (W28): Measure and draw accurately (W23)
- standard: on the calendar more than once: Recognise and describe 2D shapes (W28, W29); Recognise and describe 3D shapes (W28, W29); Make 3D shapes (W28, W29)

## G2.MD.1 Length and Perimeter (W14-W16)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 14 | 14 | W19 |
| Priority | 14 | 14 | W19 |
| Normal | 15 | 15 | W18 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 100 on a number line (jumps of tens and ones) | `G2_Add_and_subtract_on_a_number_line` | W13 | 2.MD.B.6, 2.NBT.B.5 | 1 (2.MD.B.6) |
| Measure in meters and centimeters | `G2_Measure_in_metres_and_centimetres` | W14 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 2 (2.MD.A.1) |
| Measure in millimeters | `G2_Measure_in_millimetres` | W14 | 2.MD.A.1 | 3 (2.MD.A.1) |
| Measure in centimeters and millimeters | `G2_Measure_in_centimetres_and_millimetres` | W15 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 4 (2.MD.A.1) |
| Compare lengths | `G2_Compare_lengths` | W16 | 2.MD.A.4 | 5 (2.MD.A.4) |
| Add lengths | `G2_Add_lengths` | W16 | 2.MD.B.5 | 6 (2.MD.B.5) |
| Subtract lengths | `G2_Subtract_lengths` | W16 | 2.MD.B.5 | 7 (2.MD.B.5) |
| Measure and estimate in inches and feet | `G2_Measure_estimate_inches_feet` | W17 | 2.MD.A.3 | 8 (2.MD.A.3) |
| Compare units: inches, feet, yards and centimeters | `G2_Compare_units_inches_feet_yards_cm` | W17 | 2.MD.A.2, 2.MD.A.3 | 9 (2.MD.A.2) |
| Measure lengths of a set of objects to the nearest whole unit | `G2_Measure_set_of_objects_nearest_unit` | W18 | 2.MD.D.9 | 10 (2.MD.D.9) |
| Record the measurement data in a table | `G2_Record_measurement_data_in_a_table` | W18 | 2.MD.D.9 | 11 (2.MD.D.9) |
| Show measurement data on a line plot | `G2_Show_measurement_data_on_a_line_plot` | W18 | 2.MD.D.9 | 12 (2.MD.D.9) |
| Solve 'longer by' problems using bar models | `G2_Solve_longer_by_problems_bar_models` | W19 | 2.MD.B.5 | 13 (2.MD.B.5) |
| Solve 'shorter by' problems using bar models | `G2_Solve_shorter_by_problems_bar_models` | W19 | 2.MD.B.5 | 14 (2.MD.B.5) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 100 on a number line (jumps of tens and ones) | `G2_Add_and_subtract_on_a_number_line` | W14 | 2.MD.B.6, 2.NBT.B.5 | 1 (2.MD.B.6) |
| Measure in meters and centimeters | `G2_Measure_in_metres_and_centimetres` | W14 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 2 (2.MD.A.1) |
| Measure in millimeters | `G2_Measure_in_millimetres` | W14 | 2.MD.A.1 | 3 (2.MD.A.1) |
| Measure in centimeters and millimeters | `G2_Measure_in_centimetres_and_millimetres` | W15 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 4 (2.MD.A.1) |
| Compare lengths | `G2_Compare_lengths` | W15 | 2.MD.A.4 | 5 (2.MD.A.4) |
| Add lengths | `G2_Add_lengths` | W16 | 2.MD.B.5 | 6 (2.MD.B.5) |
| Subtract lengths | `G2_Subtract_lengths` | W16 | 2.MD.B.5 | 7 (2.MD.B.5) |
| Measure and estimate in inches and feet | `G2_Measure_estimate_inches_feet` | W17 | 2.MD.A.3 | 8 (2.MD.A.3) |
| Compare units: inches, feet, yards and centimeters | `G2_Compare_units_inches_feet_yards_cm` | W17 | 2.MD.A.2, 2.MD.A.3 | 9 (2.MD.A.2) |
| Measure lengths of a set of objects to the nearest whole unit | `G2_Measure_set_of_objects_nearest_unit` | W18 | 2.MD.D.9 | 10 (2.MD.D.9) |
| Record the measurement data in a table | `G2_Record_measurement_data_in_a_table` | W18 | 2.MD.D.9 | 11 (2.MD.D.9) |
| Show measurement data on a line plot | `G2_Show_measurement_data_on_a_line_plot` | W18 | 2.MD.D.9 | 12 (2.MD.D.9) |
| Solve 'longer by' problems using bar models | `G2_Solve_longer_by_problems_bar_models` | W19 | 2.MD.B.5 | 13 (2.MD.B.5) |
| Solve 'shorter by' problems using bar models | `G2_Solve_shorter_by_problems_bar_models` | W19 | 2.MD.B.5 | 14 (2.MD.B.5) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract within 100 on a number line (jumps of tens and ones) | `G2_Add_and_subtract_on_a_number_line` | W14 | 2.MD.B.6, 2.NBT.B.5 | 1 (2.MD.B.6) |
| Measure in meters and centimeters | `G2_Measure_in_metres_and_centimetres` | W14 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 2 (2.MD.A.1) |
| Measure in millimeters | `G2_Measure_in_millimetres` | W14 | 2.MD.A.1 | 3 (2.MD.A.1) |
| Measure in centimeters and millimeters | `G2_Measure_in_centimetres_and_millimetres` | W14 | 2.MD.A.1, 2.MD.A.2, 4.MD.A.1 | 4 (2.MD.A.1) |
| Meters, centimeters and millimeters | `G2_Metres_centimetres_and_millimetres` | W14 | 2.MD.A.1, 4.MD.A.1 | 5 (2.MD.A.1) |
| Compare lengths | `G2_Compare_lengths` | W15 | 2.MD.A.4 | 6 (2.MD.A.4) |
| Add lengths | `G2_Add_lengths` | W16 | 2.MD.B.5 | 7 (2.MD.B.5) |
| Subtract lengths | `G2_Subtract_lengths` | W16 | 2.MD.B.5 | 8 (2.MD.B.5) |
| Measure and estimate in inches and feet | `G2_Measure_estimate_inches_feet` | W17 | 2.MD.A.3 | 9 (2.MD.A.3) |
| Compare units: inches, feet, yards and centimeters | `G2_Compare_units_inches_feet_yards_cm` | W17 | 2.MD.A.2, 2.MD.A.3 | 10 (2.MD.A.2) |
| Measure lengths of a set of objects to the nearest whole unit | `G2_Measure_set_of_objects_nearest_unit` | W17 | 2.MD.D.9 | 11 (2.MD.D.9) |
| Record the measurement data in a table | `G2_Record_measurement_data_in_a_table` | W17 | 2.MD.D.9 | 12 (2.MD.D.9) |
| Show measurement data on a line plot | `G2_Show_measurement_data_on_a_line_plot` | W18 | 2.MD.D.9 | 13 (2.MD.D.9) |
| Solve 'longer by' problems using bar models | `G2_Solve_longer_by_problems_bar_models` | W18 | 2.MD.B.5 | 14 (2.MD.B.5) |
| Solve 'shorter by' problems using bar models | `G2_Solve_shorter_by_problems_bar_models` | W18 | 2.MD.B.5 | 15 (2.MD.B.5) |

Calendar notes:

- priority: test week W19 (standard W18)
- intervention: test week W19 (standard W18)
- intervention: taught before the unit weeks (W14): Add and subtract within 100 on a number line (jumps of tens and ones) (W13)
- standard: on the calendar more than once: Compare lengths (W15, W16); Add lengths (W16, W18); Subtract lengths (W16, W18)

## G2.MD.3 Money (W19-W20)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 10 | W22 |
| Priority | 5 | 10 | W21 |
| Normal | 5 | 10 | W20 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Riyals and dirhams | `G2_Pounds_and_pence` | W20 | 2.MD.C.8 | 1 (2.MD.C.8), 2 (2.MD.C.8) |
| Convert riyals and dirhams | `G2_Convert_pounds_and_pence` | W21 | 2.MD.C.8 | 3 (2.MD.C.8), 4 (2.MD.C.8) |
| Add money (riyals and dirhams) | `G2_Add_money` | W21 | 2.MD.C.8 | 5 (2.MD.C.8), 6 (2.MD.C.8) |
| Subtract money (riyals and dirhams) | `G2_Subtract_money` | W21 | 2.MD.C.8 | 7 (2.MD.C.8), 8 (2.MD.C.8) |
| Find change (riyals and dirhams) | `G2_Find_change` | W22 | 1.OA.A.1, 2.MD.C.8 | 9 (2.MD.C.8), 10 (2.MD.C.8) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Riyals and dirhams | `G2_Pounds_and_pence` | W20 | 2.MD.C.8 | 1 (2.MD.C.8), 2 (2.MD.C.8) |
| Convert riyals and dirhams | `G2_Convert_pounds_and_pence` | W20 | 2.MD.C.8 | 3 (2.MD.C.8), 4 (2.MD.C.8) |
| Add money (riyals and dirhams) | `G2_Add_money` | W20 | 2.MD.C.8 | 5 (2.MD.C.8), 6 (2.MD.C.8) |
| Subtract money (riyals and dirhams) | `G2_Subtract_money` | W21 | 2.MD.C.8 | 7 (2.MD.C.8), 8 (2.MD.C.8) |
| Find change (riyals and dirhams) | `G2_Find_change` | W21 | 1.OA.A.1, 2.MD.C.8 | 9 (2.MD.C.8), 10 (2.MD.C.8) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Riyals and dirhams | `G2_Pounds_and_pence` | W19 | 2.MD.C.8 | 1 (2.MD.C.8), 2 (2.MD.C.8) |
| Convert riyals and dirhams | `G2_Convert_pounds_and_pence` | W19 | 2.MD.C.8 | 3 (2.MD.C.8), 4 (2.MD.C.8) |
| Add money (riyals and dirhams) | `G2_Add_money` | W19 | 2.MD.C.8 | 5 (2.MD.C.8), 6 (2.MD.C.8) |
| Subtract money (riyals and dirhams) | `G2_Subtract_money` | W20 | 2.MD.C.8 | 7 (2.MD.C.8), 8 (2.MD.C.8) |
| Find change (riyals and dirhams) | `G2_Find_change` | W20 | 1.OA.A.1, 2.MD.C.8 | 9 (2.MD.C.8), 10 (2.MD.C.8) |

Calendar notes:

- priority: test week W21 (standard W20)
- intervention: test week W22 (standard W20)

## G2.MD.4 Time (W20-W22)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W23 |
| Priority | 3 | 6 | W22 |
| Normal | 7 | 7 | W22 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Tell the time to 5 minutes | `G2_Tell_the_time_to_5_minutes` | W22 | 2.MD.C.7 | 1 (2.MD.C.7), 2 (2.MD.C.7) |
| Read time on a digital clock | `G2_Read_time_on_a_digital_clock` | W23 | 2.MD.C.7 | 3 (2.MD.C.7), 4 (2.MD.C.7) |
| Use am and pm | `G2_Use_am_and_pm` | W23 | 2.MD.C.7 | 5 (2.MD.C.7), 6 (2.MD.C.7) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Tell the time to 5 minutes | `G2_Tell_the_time_to_5_minutes` | W21 | 2.MD.C.7 | 1 (2.MD.C.7), 2 (2.MD.C.7) |
| Read time on a digital clock | `G2_Read_time_on_a_digital_clock` | W22 | 2.MD.C.7 | 3 (2.MD.C.7), 4 (2.MD.C.7) |
| Use am and pm | `G2_Use_am_and_pm` | W22 | 2.MD.C.7 | 5 (2.MD.C.7), 6 (2.MD.C.7) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Tell the time to 5 minutes | `G2_Tell_the_time_to_5_minutes` | W20 | 2.MD.C.7 | 1 (2.MD.C.7) |
| Read time on a digital clock | `G2_Read_time_on_a_digital_clock` | W21 | 2.MD.C.7 | 2 (2.MD.C.7) |
| Use am and pm | `G2_Use_am_and_pm` | W21 | 2.MD.C.7 | 3 (2.MD.C.7) |
| Years, months and days | `G2_Years_months_and_days` | W21 | 2.MD.C.7 | 4 (2.MD.C.7) |
| Days and hours | `G2_Days_and_hours` | W22 | 2.MD.C.7 | 5 (2.MD.C.7) |
| Minutes and seconds | `G2_Minutes_and_seconds` | W22 | 2.MD.C.7 | 6 (2.MD.C.7) |
| Units of time | `G2_Units_of_time` | W22 | 2.MD.C.7 | 7 (2.MD.C.7) |

Calendar notes:

- intervention: test week W23 (standard W22)

## G2.MD.5 Statistics (W23-W25)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 3 | 6 | W25 |
| Priority | 4 | 8 | W25 |
| Normal | 6 | 12 | W25 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Interpret pictograms | `G2_Interpret_pictograms` | W24 | 2.MD.D.10 | 1 (2.MD.D.10), 2 (2.MD.D.10) |
| Interpret bar charts | `G2_Interpret_bar_charts` | W25 | 2.MD.D.10 | 3 (2.MD.D.10), 4 (2.MD.D.10) |
| Draw bar charts | `G2_Draw_bar_charts` | W25 | 2.MD.D.10 | 5 (2.MD.D.10), 6 (2.MD.D.10) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Interpret pictograms | `G2_Interpret_pictograms` | W23 | 2.MD.D.10 | 1 (2.MD.D.10), 2 (2.MD.D.10) |
| Draw pictograms | `G2_Draw_pictograms` | W24 | 2.MD.D.10 | 3 (2.MD.D.10), 4 (2.MD.D.10) |
| Interpret bar charts | `G2_Interpret_bar_charts` | W25 | 2.MD.D.10 | 5 (2.MD.D.10), 6 (2.MD.D.10) |
| Draw bar charts | `G2_Draw_bar_charts` | W25 | 2.MD.D.10 | 7 (2.MD.D.10), 8 (2.MD.D.10) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Interpret pictograms | `G2_Interpret_pictograms` | W23 | 2.MD.D.10 | 1 (2.MD.D.10), 2 (2.MD.D.10) |
| Draw pictograms | `G2_Draw_pictograms` | W23 | 2.MD.D.10 | 3 (2.MD.D.10), 4 (2.MD.D.10) |
| Interpret bar charts | `G2_Interpret_bar_charts` | W24 | 2.MD.D.10 | 5 (2.MD.D.10), 6 (2.MD.D.10) |
| Draw bar charts | `G2_Draw_bar_charts` | W25 | 2.MD.D.10 | 7 (2.MD.D.10), 8 (2.MD.D.10) |
| Collect and represent data | `G2_Collect_and_represent_data` | W25 | 2.MD.D.10 | 9 (2.MD.D.10), 10 (2.MD.D.10) |
| Two-way tables | `G2_Two_way_tables` | W25 | 2.MD.D.10 | 11 (2.MD.D.10), 12 (2.MD.D.10) |

## G2.NBT.1 Place Value (W01-W03)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 9 | 9 | W04 |
| Priority | 12 | 12 | W04 |
| Normal | 12 | 12 | W03 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 100 | `G2_Represent_numbers_to_100` | W01 | 2.NBT.A.1 | 1 (2.NBT.A.1) |
| Partition numbers to 100 | `G2_Partition_numbers_to_100` | W01 | 2.NBT.A.1, 2.NBT.A.3, 1.NBT.B.2 | 2 (2.NBT.A.3) |
| Hundreds | `G2_Hundreds` | W01 | 2.NBT.A.1 | 3 (2.NBT.A.1) |
| Represent numbers to 1,000 | `G2_Represent_numbers_to_1000` | W02 | 2.NBT.A.1, 2.NBT.A.3 | 4 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G2_Partition_numbers_to_1000` | W02 | 2.NBT.A.1, 2.NBT.A.3 | 5 (2.NBT.A.3) |
| Read and write numbers to 1,000 in words, numerals and expanded form | `G2_Read_write_numbers_to_1000` | W02 | 2.NBT.A.3 | 6 (2.NBT.A.3) |
| Hundreds, tens and ones | `G2_Hundreds_tens_and_ones` | W03 | 2.NBT.A.1 | 7 (2.NBT.A.1) |
| Find 1, 10 or 100 more or less | `G2_Find_1_10_or_100_more_or_less` | W03 | 2.NBT.B.8 | 8 (2.NBT.B.8) |
| Compare numbers to 1,000 | `G2_Compare_numbers_to_1000` | W04 | 2.NBT.A.4 | 9 (2.NBT.A.4) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 100 | `G2_Represent_numbers_to_100` | W01 | 2.NBT.A.1 | 1 (2.NBT.A.1) |
| Partition numbers to 100 | `G2_Partition_numbers_to_100` | W01 | 2.NBT.A.1, 2.NBT.A.3, 1.NBT.B.2 | 2 (2.NBT.A.3) |
| Hundreds | `G2_Hundreds` | W01 | 2.NBT.A.1 | 3 (2.NBT.A.1) |
| Represent numbers to 1,000 | `G2_Represent_numbers_to_1000` | W01 | 2.NBT.A.1, 2.NBT.A.3 | 4 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G2_Partition_numbers_to_1000` | W02 | 2.NBT.A.1, 2.NBT.A.3 | 5 (2.NBT.A.3) |
| Flexible partitioning of numbers to 1,000 | `G2_Flexible_partitioning_of_numbers_to_1000` | W02 | 2.NBT.A.3 | 6 (2.NBT.A.3) |
| Read and write numbers to 1,000 in words, numerals and expanded form | `G2_Read_write_numbers_to_1000` | W02 | 2.NBT.A.3 | 7 (2.NBT.A.3) |
| Hundreds, tens and ones | `G2_Hundreds_tens_and_ones` | W03 | 2.NBT.A.1 | 8 (2.NBT.A.1) |
| Find 1, 10 or 100 more or less | `G2_Find_1_10_or_100_more_or_less` | W03 | 2.NBT.B.8 | 9 (2.NBT.B.8) |
| Compare numbers to 1,000 | `G2_Compare_numbers_to_1000` | W03 | 2.NBT.A.4 | 10 (2.NBT.A.4) |
| Order numbers to 1,000 | `G2_Order_numbers_to_1000` | W03 | 2.NBT.A.4 | 11 (2.NBT.A.4) |
| Count in 50s | `G2_Count_in_50s` | W04 | 2.NBT.A.2 | 12 (2.NBT.A.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 100 | `G2_Represent_numbers_to_100` | W01 | 2.NBT.A.1 | 1 (2.NBT.A.1) |
| Partition numbers to 100 | `G2_Partition_numbers_to_100` | W01 | 2.NBT.A.1, 2.NBT.A.3, 1.NBT.B.2 | 2 (2.NBT.A.3) |
| Hundreds | `G2_Hundreds` | W01 | 2.NBT.A.1 | 3 (2.NBT.A.1) |
| Represent numbers to 1,000 | `G2_Represent_numbers_to_1000` | W01 | 2.NBT.A.1, 2.NBT.A.3 | 4 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G2_Partition_numbers_to_1000` | W02 | 2.NBT.A.1, 2.NBT.A.3 | 5 (2.NBT.A.3) |
| Flexible partitioning of numbers to 1,000 | `G2_Flexible_partitioning_of_numbers_to_1000` | W02 | 2.NBT.A.3 | 6 (2.NBT.A.3) |
| Read and write numbers to 1,000 in words, numerals and expanded form | `G2_Read_write_numbers_to_1000` | W02 | 2.NBT.A.3 | 7 (2.NBT.A.3) |
| Hundreds, tens and ones | `G2_Hundreds_tens_and_ones` | W02 | 2.NBT.A.1 | 8 (2.NBT.A.1) |
| Find 1, 10 or 100 more or less | `G2_Find_1_10_or_100_more_or_less` | W02 | 2.NBT.B.8 | 9 (2.NBT.B.8) |
| Compare numbers to 1,000 | `G2_Compare_numbers_to_1000` | W03 | 2.NBT.A.4 | 10 (2.NBT.A.4) |
| Order numbers to 1,000 | `G2_Order_numbers_to_1000` | W03 | 2.NBT.A.4 | 11 (2.NBT.A.4) |
| Count in 50s | `G2_Count_in_50s` | W03 | 2.NBT.A.2 | 12 (2.NBT.A.2) |

Calendar notes:

- priority: test week W04 (standard W03)
- intervention: test week W04 (standard W03)

## G2.NBT.2 Addition and Subtraction (W04-W09)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 14 | 14 | W09 |
| Priority | 19 | 19 | W09 |
| Normal | 23 | 23 | W09 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract 1s | `G2_Add_and_subtract_1s` | W04 | 2.NBT.B.5 | 1 (2.NBT.B.5) |
| Add and subtract 10s | `G2_Add_and_subtract_10s` | W05 | 2.NBT.B.5, 2.NBT.B.8 | 2 (2.NBT.B.8) |
| Add and subtract 100s | `G2_Add_and_subtract_100s` | W05 | 2.NBT.B.7, 2.NBT.B.8 | 3 (2.NBT.B.8) |
| Add 1s across a 10 | `G2_Add_1s_across_a_10` | W06 | 2.NBT.B.5 | 4 (2.NBT.B.5) |
| Subtract 1s across a 10 | `G2_Subtract_1s_across_a_10` | W06 | 2.NBT.B.5 | 5 (2.NBT.B.5) |
| Add two numbers (no exchange) | `G2_Add_two_numbers_no_exchange` | W06 | 2.NBT.B.7 | 6 (2.NBT.B.7) |
| Subtract two numbers (no exchange) | `G2_Subtract_two_numbers_no_exchange` | W07 | 2.NBT.B.7 | 7 (2.NBT.B.7) |
| Add two numbers (across a 10) | `G2_Add_two_numbers_across_a_10` | W07 | 2.NBT.B.7 | 8 (2.NBT.B.7) |
| Subtract two numbers (across a 10) | `G2_Subtract_two_numbers_across_a_10` | W08 | 2.NBT.B.7 | 9 (2.NBT.B.7) |
| Add 2-digit and 3-digit numbers | `G2_Add_2digit_and_3digit_numbers` | W08 | 2.NBT.B.7 | 10 (2.NBT.B.7) |
| Subtract a 2-digit number from a 3-digit number | `G2_Subtract_2digit_from_3digit` | W08 | 2.NBT.B.7 | 11 (2.NBT.B.7) |
| Make decisions | `G2_Make_decisions` | W09 | 2.NBT.B.5, 2.NBT.B.7 | 12 (2.NBT.B.5) |
| Add up to four two-digit numbers | `G2_Add_up_to_four_two_digit_numbers` | W09 | 2.NBT.B.6 | 13 (2.NBT.B.6) |
| Apply number bonds within 10 | `G2_Apply_number_bonds_within_10` | W09 | 2.OA.B.2 | 14 (2.OA.B.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract 1s | `G2_Add_and_subtract_1s` | W04 | 2.NBT.B.5 | 1 (2.NBT.B.5) |
| Add and subtract 10s | `G2_Add_and_subtract_10s` | W05 | 2.NBT.B.5, 2.NBT.B.8 | 2 (2.NBT.B.8) |
| Add and subtract 100s | `G2_Add_and_subtract_100s` | W05 | 2.NBT.B.7, 2.NBT.B.8 | 3 (2.NBT.B.8) |
| Spot the pattern | `G2_Spot_the_pattern` | W05 | 2.NBT.B.5, 2.NBT.B.8 | 4 (2.NBT.B.8) |
| Add 1s across a 10 | `G2_Add_1s_across_a_10` | W06 | 2.NBT.B.5 | 5 (2.NBT.B.5) |
| Subtract 1s across a 10 | `G2_Subtract_1s_across_a_10` | W06 | 2.NBT.B.5 | 6 (2.NBT.B.5) |
| Make connections | `G2_Make_connections` | W06 | 2.NBT.B.5, 2.NBT.B.9 | 7 (2.NBT.B.5) |
| Add two numbers (no exchange) | `G2_Add_two_numbers_no_exchange` | W06 | 2.NBT.B.7 | 8 (2.NBT.B.7) |
| Subtract two numbers (no exchange) | `G2_Subtract_two_numbers_no_exchange` | W07 | 2.NBT.B.7 | 9 (2.NBT.B.7) |
| Add two numbers (across a 10) | `G2_Add_two_numbers_across_a_10` | W07 | 2.NBT.B.7 | 10 (2.NBT.B.7) |
| Subtract two numbers (across a 10) | `G2_Subtract_two_numbers_across_a_10` | W07 | 2.NBT.B.7 | 11 (2.NBT.B.7) |
| Add 2-digit and 3-digit numbers | `G2_Add_2digit_and_3digit_numbers` | W07 | 2.NBT.B.7 | 12 (2.NBT.B.7) |
| Subtract a 2-digit number from a 3-digit number | `G2_Subtract_2digit_from_3digit` | W08 | 2.NBT.B.7 | 13 (2.NBT.B.7) |
| Complements to 100 | `G2_Complements_to_100` | W08 | 2.NBT.B.5 | 14 (2.NBT.B.5) |
| Estimate answers | `G2_Estimate_answers` | W08 | 2.NBT.B.7, 3.NBT.A.1 | 15 (2.NBT.B.7) |
| Inverse operations | `G2_Inverse_operations` | W09 | 2.NBT.B.7, 3.NBT.A.2 | 16 (2.NBT.B.7) |
| Make decisions | `G2_Make_decisions` | W09 | 2.NBT.B.5, 2.NBT.B.7 | 17 (2.NBT.B.5) |
| Add up to four two-digit numbers | `G2_Add_up_to_four_two_digit_numbers` | W09 | 2.NBT.B.6 | 18 (2.NBT.B.6) |
| Apply number bonds within 10 | `G2_Apply_number_bonds_within_10` | W09 | 2.OA.B.2 | 19 (2.OA.B.2) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Add and subtract 1s | `G2_Add_and_subtract_1s` | W04 | 2.NBT.B.5 | 1 (2.NBT.B.5) |
| Add and subtract 10s | `G2_Add_and_subtract_10s` | W04 | 2.NBT.B.5, 2.NBT.B.8 | 2 (2.NBT.B.8) |
| Add and subtract 100s | `G2_Add_and_subtract_100s` | W04 | 2.NBT.B.7, 2.NBT.B.8 | 3 (2.NBT.B.8) |
| Spot the pattern | `G2_Spot_the_pattern` | W04 | 2.NBT.B.5, 2.NBT.B.8 | 4 (2.NBT.B.8) |
| Add 1s across a 10 | `G2_Add_1s_across_a_10` | W05 | 2.NBT.B.5 | 5 (2.NBT.B.5) |
| Add 10s across a 100 | `G2_Add_10s_across_a_100` | W05 | 2.NBT.B.7 | 6 (2.NBT.B.7) |
| Subtract 1s across a 10 | `G2_Subtract_1s_across_a_10` | W05 | 2.NBT.B.5 | 7 (2.NBT.B.5) |
| Subtract 10s across a 100 | `G2_Subtract_10s_across_a_100` | W05 | 2.NBT.B.7 | 8 (2.NBT.B.7) |
| Make connections | `G2_Make_connections` | W06 | 2.NBT.B.5, 2.NBT.B.9 | 9 (2.NBT.B.5) |
| Add two numbers (no exchange) | `G2_Add_two_numbers_no_exchange` | W06 | 2.NBT.B.7 | 10 (2.NBT.B.7) |
| Subtract two numbers (no exchange) | `G2_Subtract_two_numbers_no_exchange` | W06 | 2.NBT.B.7 | 11 (2.NBT.B.7) |
| Add two numbers (across a 10) | `G2_Add_two_numbers_across_a_10` | W06 | 2.NBT.B.7 | 12 (2.NBT.B.7) |
| Add two numbers (across a 100) | `G2_Add_two_numbers_across_a_100` | W07 | 2.NBT.B.7 | 13 (2.NBT.B.7) |
| Subtract two numbers (across a 10) | `G2_Subtract_two_numbers_across_a_10` | W07 | 2.NBT.B.7 | 14 (2.NBT.B.7) |
| Subtract two numbers (across a 100) | `G2_Subtract_two_numbers_across_a_100` | W07 | 2.NBT.B.7 | 15 (2.NBT.B.7) |
| Add 2-digit and 3-digit numbers | `G2_Add_2digit_and_3digit_numbers` | W07 | 2.NBT.B.7 | 16 (2.NBT.B.7) |
| Subtract a 2-digit number from a 3-digit number | `G2_Subtract_2digit_from_3digit` | W08 | 2.NBT.B.7 | 17 (2.NBT.B.7) |
| Complements to 100 | `G2_Complements_to_100` | W08 | 2.NBT.B.5 | 18 (2.NBT.B.5) |
| Estimate answers | `G2_Estimate_answers` | W08 | 2.NBT.B.7, 3.NBT.A.1 | 19 (2.NBT.B.7) |
| Inverse operations | `G2_Inverse_operations` | W08 | 2.NBT.B.7, 3.NBT.A.2 | 20 (2.NBT.B.7) |
| Make decisions | `G2_Make_decisions` | W08 | 2.NBT.B.5, 2.NBT.B.7 | 21 (2.NBT.B.5) |
| Add up to four two-digit numbers | `G2_Add_up_to_four_two_digit_numbers` | W09 | 2.NBT.B.6 | 22 (2.NBT.B.6) |
| Apply number bonds within 10 | `G2_Apply_number_bonds_within_10` | W09 | 2.OA.B.2 | 23 (2.OA.B.2) |

## G2.OA.1 Multiplication and Division A (W10-W12)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 11 | 11 | W13 |
| Priority | 11 | 11 | W13 |
| Normal | 11 | 11 | W12 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Solve one-step word problems using bar models | `G2_One_step_word_problems_bar_models` | W09 | 2.OA.A.1 | 1 (2.OA.A.1) |
| Solve two-step word problems identifying both operations | `G2_Two_step_word_problems` | W09 | 2.OA.A.1 | 2 (2.OA.A.1) |
| Multiplication - equal groups | `G2_Multiplication_equal_groups` | W10 | 2.OA.C.4, 3.OA.A.1 | 3 (2.OA.C.4) |
| Use arrays | `G2_Use_arrays` | W10 | 2.OA.C.4 | 4 (2.OA.C.4) |
| Multiples of 2 | `G2_Multiples_of_2` | W11 | 2.OA.C.3, 2.OA.C.4 | 5 (2.OA.C.3) |
| Multiples of 5 and 10 | `G2_Multiples_of_5_and_10` | W11 | 2.NBT.A.2, 2.OA.C.4 | 6 (2.NBT.A.2) |
| Multiply by 3 | `G2_Multiply_by_3` | W11 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 7 (2.OA.C.4) |
| The 3 times table | `G2_The_3_times_table` | W12 | 2.OA.C.4, 3.OA.C.7 | 8 (2.OA.C.4) |
| Multiply by 4 | `G2_Multiply_by_4` | W12 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 9 (2.OA.C.4) |
| The 4 times-table | `G2_The_4_times_table` | W13 | 2.OA.C.4, 3.OA.C.7 | 10 (2.OA.C.4) |
| Odd and even numbers | `G2_Odd_and_even_numbers` | W13 | 2.OA.C.3 | 11 (2.OA.C.3) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Solve one-step word problems using bar models | `G2_One_step_word_problems_bar_models` | W09 | 2.OA.A.1 | 1 (2.OA.A.1) |
| Solve two-step word problems identifying both operations | `G2_Two_step_word_problems` | W09 | 2.OA.A.1 | 2 (2.OA.A.1) |
| Multiplication - equal groups | `G2_Multiplication_equal_groups` | W10 | 2.OA.C.4, 3.OA.A.1 | 3 (2.OA.C.4) |
| Use arrays | `G2_Use_arrays` | W10 | 2.OA.C.4 | 4 (2.OA.C.4) |
| Multiples of 2 | `G2_Multiples_of_2` | W10 | 2.OA.C.3, 2.OA.C.4 | 5 (2.OA.C.3) |
| Multiples of 5 and 10 | `G2_Multiples_of_5_and_10` | W11 | 2.NBT.A.2, 2.OA.C.4 | 6 (2.NBT.A.2) |
| Multiply by 3 | `G2_Multiply_by_3` | W11 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 7 (2.OA.C.4) |
| The 3 times table | `G2_The_3_times_table` | W11 | 2.OA.C.4, 3.OA.C.7 | 8 (2.OA.C.4) |
| Multiply by 4 | `G2_Multiply_by_4` | W12 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 9 (2.OA.C.4) |
| The 4 times-table | `G2_The_4_times_table` | W12 | 2.OA.C.4, 3.OA.C.7 | 10 (2.OA.C.4) |
| Odd and even numbers | `G2_Odd_and_even_numbers` | W13 | 2.OA.C.3 | 11 (2.OA.C.3) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Solve one-step word problems using bar models | `G2_One_step_word_problems_bar_models` | W10 | 2.OA.A.1 | 1 (2.OA.A.1) |
| Solve two-step word problems identifying both operations | `G2_Two_step_word_problems` | W10 | 2.OA.A.1 | 2 (2.OA.A.1) |
| Multiplication - equal groups | `G2_Multiplication_equal_groups` | W10 | 2.OA.C.4, 3.OA.A.1 | 3 (2.OA.C.4) |
| Use arrays | `G2_Use_arrays` | W10 | 2.OA.C.4 | 4 (2.OA.C.4) |
| Multiples of 2 | `G2_Multiples_of_2` | W10 | 2.OA.C.3, 2.OA.C.4 | 5 (2.OA.C.3) |
| Multiples of 5 and 10 | `G2_Multiples_of_5_and_10` | W11 | 2.NBT.A.2, 2.OA.C.4 | 6 (2.NBT.A.2) |
| Multiply by 3 | `G2_Multiply_by_3` | W11 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 7 (2.OA.C.4) |
| The 3 times table | `G2_The_3_times_table` | W11 | 2.OA.C.4, 3.OA.C.7 | 8 (2.OA.C.4) |
| Multiply by 4 | `G2_Multiply_by_4` | W11 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | 9 (2.OA.C.4) |
| The 4 times-table | `G2_The_4_times_table` | W12 | 2.OA.C.4, 3.OA.C.7 | 10 (2.OA.C.4) |
| Odd and even numbers | `G2_Odd_and_even_numbers` | W12 | 2.OA.C.3 | 11 (2.OA.C.3) |

Calendar notes:

- priority: test week W13 (standard W12)
- intervention: test week W13 (standard W12)
- intervention: taught before the unit weeks (W10): Solve one-step word problems using bar models (W09); Solve two-step word problems identifying both operations (W09)
- priority: taught before the unit weeks (W10): Solve one-step word problems using bar models (W09); Solve two-step word problems identifying both operations (W09)

## G2.OA.2 Multiplication and Division B (W09-W12)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 1 | 2 | W12 |
| Priority | 2 | 4 | W13 |
| Normal | 2 | 4 | W12 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Multiples of 10 | `G2_Multiples_of_10` | W09 | 2.NBT.A.2, 3.NBT.A.3 | 1 (2.NBT.A.2), 2 (2.NBT.A.2) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Multiples of 10 | `G2_Multiples_of_10` | W09 | 2.NBT.A.2, 3.NBT.A.3 | 1 (2.NBT.A.2), 2 (2.NBT.A.2) |
| Reasoning about multiplication | `G2_Reasoning_about_multiplication` | W13 | 2.OA.C.4, 3.OA.B.5 | 3 (2.OA.C.4), 4 (2.OA.C.4) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Multiples of 10 | `G2_Multiples_of_10` | W09 | 2.NBT.A.2, 3.NBT.A.3 | 1 (2.NBT.A.2), 2 (2.NBT.A.2) |
| Reasoning about multiplication | `G2_Reasoning_about_multiplication` | W12 | 2.OA.C.4, 3.OA.B.5 | 3 (2.OA.C.4), 4 (2.OA.C.4) |

Calendar notes:

- priority: test week W13 (standard W12)

## G3.NBT.1 Place Value (W11-W14)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 5 | 10 | W14 |
| Priority | 6 | 12 | W14 |
| Normal | 6 | 12 | W14 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 1,000 | `G3_Represent_numbers_to_1000` | W11 | 2.NBT.A.1, 2.NBT.A.3 | 1 (2.NBT.A.1), 2 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G3_Partition_numbers_to_1000` | W11 | 2.NBT.A.1, 2.NBT.A.3 | 3 (2.NBT.A.3), 4 (2.NBT.A.3) |
| Round to the nearest 10 | `G3_Round_to_the_nearest_10` | W13 | 3.NBT.A.1 | 5 (3.NBT.A.1), 6 (3.NBT.A.1) |
| Round to the nearest 100 | `G3_Round_to_the_nearest_100` | W13 | 3.NBT.A.1 | 7 (3.NBT.A.1), 8 (3.NBT.A.1) |
| Round to the nearest 10, 100 or 1,000 | `G3_Round_to_nearest_10_100_or_1000` | W13 | 3.NBT.A.1, 4.NBT.A.3 | 9 (3.NBT.A.1), 10 (3.NBT.A.1) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 1,000 | `G3_Represent_numbers_to_1000` | W11 | 2.NBT.A.1, 2.NBT.A.3 | 1 (2.NBT.A.1), 2 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G3_Partition_numbers_to_1000` | W11 | 2.NBT.A.1, 2.NBT.A.3 | 3 (2.NBT.A.3), 4 (2.NBT.A.3) |
| Number line to 1,000 | `G3_Number_line_to_1000` | W11 | 2.MD.B.6, 2.NBT.A.1 | 5 (2.MD.B.6), 6 (2.MD.B.6) |
| Round to the nearest 10 | `G3_Round_to_the_nearest_10` | W13 | 3.NBT.A.1 | 7 (3.NBT.A.1), 8 (3.NBT.A.1) |
| Round to the nearest 100 | `G3_Round_to_the_nearest_100` | W13 | 3.NBT.A.1 | 9 (3.NBT.A.1), 10 (3.NBT.A.1) |
| Round to the nearest 10, 100 or 1,000 | `G3_Round_to_nearest_10_100_or_1000` | W14 | 3.NBT.A.1, 4.NBT.A.3 | 11 (3.NBT.A.1), 12 (3.NBT.A.1) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Represent numbers to 1,000 | `G3_Represent_numbers_to_1000` | W11 | 2.NBT.A.1, 2.NBT.A.3 | 1 (2.NBT.A.1), 2 (2.NBT.A.1) |
| Partition numbers to 1,000 | `G3_Partition_numbers_to_1000` | W12 | 2.NBT.A.1, 2.NBT.A.3 | 3 (2.NBT.A.3), 4 (2.NBT.A.3) |
| Number line to 1,000 | `G3_Number_line_to_1000` | W12 | 2.MD.B.6, 2.NBT.A.1 | 5 (2.MD.B.6), 6 (2.MD.B.6) |
| Round to the nearest 10 | `G3_Round_to_the_nearest_10` | W14 | 3.NBT.A.1 | 7 (3.NBT.A.1), 8 (3.NBT.A.1) |
| Round to the nearest 100 | `G3_Round_to_the_nearest_100` | W14 | 3.NBT.A.1 | 9 (3.NBT.A.1), 10 (3.NBT.A.1) |
| Round to the nearest 10, 100 or 1,000 | `G3_Round_to_nearest_10_100_or_1000` | W14 | 3.NBT.A.1, 4.NBT.A.3 | 11 (3.NBT.A.1), 12 (3.NBT.A.1) |

Calendar notes:

- intervention: on the calendar more than once: Represent numbers to 1,000 (W11, W12); Partition numbers to 1,000 (W11, W12); Round to the nearest 10 (W13, W14); Round to the nearest 100 (W13, W14)
- priority: on the calendar more than once: Represent numbers to 1,000 (W11, W12); Partition numbers to 1,000 (W11, W12); Number line to 1,000 (W11, W12); Round to the nearest 10 (W13, W14); Round to the nearest 100 (W13, W14)
- standard: on the calendar more than once: Represent numbers to 1,000 (W11, W12); Partition numbers to 1,000 (W12, W13); Number line to 1,000 (W12, W13)

## G4.NBT.1 Place Value (W01-W03)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 12 | 12 | W07 |
| Priority | 15 | 15 | W07 |
| Normal | 15 | 15 | W06 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 10,000 | `G4_Numbers_to_10000` | W01 | 4.NBT.A.2 | 1 (4.NBT.A.2) |
| Numbers to 100,000 | `G4_Numbers_to_100000` | W01 | 4.NBT.A.2 | 2 (4.NBT.A.2) |
| Numbers to 1,000,000 | `G4_Numbers_to_1000000` | W01 | 4.NBT.A.2 | 3 (4.NBT.A.2) |
| Powers of 10 | `G4_Powers_of_10` | W02 | 4.NBT.A.1, 5.NBT.A.2 | 4 (4.NBT.A.1) |
| 10 / 100 / 1,000 / 10,000 / 100,000 more or less | `G4_10_100_1000_10000_100000_more_or_less` | W02 | 4.NBT.A.1 | 5 (4.NBT.A.1) |
| Partition numbers to 1,000,000 | `G4_Partition_numbers_to_1000000` | W02 | 4.NBT.A.2 | 6 (4.NBT.A.2) |
| Number line to 1,000,000 | `G4_Number_line_to_1000000` | W02 | 4.NBT.A.2 | 7 (4.NBT.A.2) |
| Compare and order numbers to 1,000,000 | `G4_Compare_and_order_numbers_to_1000000` | W03 | 4.NBT.A.2 | 8 (4.NBT.A.2) |
| Round to the nearest 10, 100 or 1,000 | `G4_Round_to_nearest_10_100_or_1000` | W03 | 4.NBT.A.3 | 9 (4.NBT.A.3) |
| Round within 1,000,000 | `G4_Round_within_1000000` | W03 | 4.NBT.A.3 | 10 (4.NBT.A.3) |
| Place value: 10 times and one tenth of a digit's value | `G4_Place_value_10_times_and_one_tenth` | W06 | 4.NBT.A.1, 5.NBT.A.1 | 11 (4.NBT.A.1) |
| Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) | `G4_Multiply_divide_multiples_of_10_basic_facts` | W07 | 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6 | 12 (4.NBT.B.5 4.NBT.B.6) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 10,000 | `G4_Numbers_to_10000` | W01 | 4.NBT.A.2 | 1 (4.NBT.A.2) |
| Numbers to 100,000 | `G4_Numbers_to_100000` | W01 | 4.NBT.A.2 | 2 (4.NBT.A.2) |
| Numbers to 1,000,000 | `G4_Numbers_to_1000000` | W01 | 4.NBT.A.2 | 3 (4.NBT.A.2) |
| Read and write numbers to 1,000,000 | `G4_Read_and_write_numbers_to_1000000` | W01 | 4.NBT.A.2 | 4 (4.NBT.A.2) |
| Powers of 10 | `G4_Powers_of_10` | W02 | 4.NBT.A.1, 5.NBT.A.2 | 5 (4.NBT.A.1) |
| 10 / 100 / 1,000 / 10,000 / 100,000 more or less | `G4_10_100_1000_10000_100000_more_or_less` | W02 | 4.NBT.A.1 | 6 (4.NBT.A.1) |
| Partition numbers to 1,000,000 | `G4_Partition_numbers_to_1000000` | W02 | 4.NBT.A.2 | 7 (4.NBT.A.2) |
| Number line to 1,000,000 | `G4_Number_line_to_1000000` | W02 | 4.NBT.A.2 | 8 (4.NBT.A.2) |
| Compare and order numbers to 100,000 | `G4_Compare_and_order_numbers_to_100000` | W03 | 4.NBT.A.2 | 9 (4.NBT.A.2) |
| Compare and order numbers to 1,000,000 | `G4_Compare_and_order_numbers_to_1000000` | W03 | 4.NBT.A.2 | 10 (4.NBT.A.2) |
| Round to the nearest 10, 100 or 1,000 | `G4_Round_to_nearest_10_100_or_1000` | W03 | 4.NBT.A.3 | 11 (4.NBT.A.3) |
| Round within 100,000 | `G4_Round_within_100000` | W03 | 4.NBT.A.3 | 12 (4.NBT.A.3) |
| Round within 1,000,000 | `G4_Round_within_1000000` | W04 | 4.NBT.A.3 | 13 (4.NBT.A.3) |
| Place value: 10 times and one tenth of a digit's value | `G4_Place_value_10_times_and_one_tenth` | W06 | 4.NBT.A.1, 5.NBT.A.1 | 14 (4.NBT.A.1) |
| Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) | `G4_Multiply_divide_multiples_of_10_basic_facts` | W07 | 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6 | 15 (4.NBT.B.5 4.NBT.B.6) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 10,000 | `G4_Numbers_to_10000` | W01 | 4.NBT.A.2 | 1 (4.NBT.A.2) |
| Numbers to 100,000 | `G4_Numbers_to_100000` | W01 | 4.NBT.A.2 | 2 (4.NBT.A.2) |
| Numbers to 1,000,000 | `G4_Numbers_to_1000000` | W01 | 4.NBT.A.2 | 3 (4.NBT.A.2) |
| Read and write numbers to 1,000,000 | `G4_Read_and_write_numbers_to_1000000` | W01 | 4.NBT.A.2 | 4 (4.NBT.A.2) |
| Powers of 10 | `G4_Powers_of_10` | W01 | 4.NBT.A.1, 5.NBT.A.2 | 5 (4.NBT.A.1) |
| 10 / 100 / 1,000 / 10,000 / 100,000 more or less | `G4_10_100_1000_10000_100000_more_or_less` | W02 | 4.NBT.A.1 | 6 (4.NBT.A.1) |
| Partition numbers to 1,000,000 | `G4_Partition_numbers_to_1000000` | W02 | 4.NBT.A.2 | 7 (4.NBT.A.2) |
| Number line to 1,000,000 | `G4_Number_line_to_1000000` | W02 | 4.NBT.A.2 | 8 (4.NBT.A.2) |
| Compare and order numbers to 100,000 | `G4_Compare_and_order_numbers_to_100000` | W02 | 4.NBT.A.2 | 9 (4.NBT.A.2) |
| Compare and order numbers to 1,000,000 | `G4_Compare_and_order_numbers_to_1000000` | W03 | 4.NBT.A.2 | 10 (4.NBT.A.2) |
| Round to the nearest 10, 100 or 1,000 | `G4_Round_to_nearest_10_100_or_1000` | W03 | 4.NBT.A.3 | 11 (4.NBT.A.3) |
| Round within 100,000 | `G4_Round_within_100000` | W03 | 4.NBT.A.3 | 12 (4.NBT.A.3) |
| Round within 1,000,000 | `G4_Round_within_1000000` | W03 | 4.NBT.A.3 | 13 (4.NBT.A.3) |
| Place value: 10 times and one tenth of a digit's value | `G4_Place_value_10_times_and_one_tenth` | W05 | 4.NBT.A.1, 5.NBT.A.1 | 14 (4.NBT.A.1) |
| Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) | `G4_Multiply_divide_multiples_of_10_basic_facts` | W06 | 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6 | 15 (4.NBT.B.5 4.NBT.B.6) |

Calendar notes:

- priority: test week W07 (standard W06)
- intervention: test week W07 (standard W06)

## G5.NBT.1 Place Value (W01-W02)

| Track | Lessons | Items | Test week |
|---|---|---|---|
| Intervention | 7 | 14 | W03 |
| Priority | 7 | 14 | W02 |
| Normal | 7 | 14 | W02 |

### Intervention

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 1,000,000 | `G5_Numbers_to_1000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 1 (4.NBT.A.2), 2 (4.NBT.A.2) |
| Numbers to 10,000,000 | `G5_Numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 3 (4.NBT.A.2), 4 (5.NBT.A.1) |
| Read and write numbers to 10,000,000 | `G5_Read_and_write_numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 5 (4.NBT.A.2), 6 (4.NBT.A.2) |
| Powers of 10 | `G5_Powers_of_10` | W02 | 5.NBT.A.2 | 7 (5.NBT.A.2), 8 (5.NBT.A.2) |
| Number line to 10,000,000 | `G5_Number_line_to_10000000` | W02 | 5.NBT.A.1 | 9 (5.NBT.A.1), 10 (5.NBT.A.1) |
| Compare and order any integers | `G5_Compare_and_order_any_integers` | W02 | 5.NBT.A.1, 4.NBT.A.2 | 11 (4.NBT.A.2), 12 (4.NBT.A.2) |
| Round any integer | `G5_Round_any_integer` | W03 | 4.NBT.A.3, 5.NBT.A.1 | 13 (4.NBT.A.3), 14 (4.NBT.A.3) |

### Priority

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 1,000,000 | `G5_Numbers_to_1000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 1 (4.NBT.A.2), 2 (4.NBT.A.2) |
| Numbers to 10,000,000 | `G5_Numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 3 (4.NBT.A.2), 4 (5.NBT.A.1) |
| Read and write numbers to 10,000,000 | `G5_Read_and_write_numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 5 (4.NBT.A.2), 6 (4.NBT.A.2) |
| Powers of 10 | `G5_Powers_of_10` | W01 | 5.NBT.A.2 | 7 (5.NBT.A.2), 8 (5.NBT.A.2) |
| Number line to 10,000,000 | `G5_Number_line_to_10000000` | W02 | 5.NBT.A.1 | 9 (5.NBT.A.1), 10 (5.NBT.A.1) |
| Compare and order any integers | `G5_Compare_and_order_any_integers` | W02 | 5.NBT.A.1, 4.NBT.A.2 | 11 (4.NBT.A.2), 12 (4.NBT.A.2) |
| Round any integer | `G5_Round_any_integer` | W02 | 4.NBT.A.3, 5.NBT.A.1 | 13 (4.NBT.A.3), 14 (4.NBT.A.3) |

### Normal

| Lesson | Id | Week | Lesson codes | Items |
|---|---|---|---|---|
| Numbers to 1,000,000 | `G5_Numbers_to_1000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 1 (4.NBT.A.2), 2 (4.NBT.A.2) |
| Numbers to 10,000,000 | `G5_Numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 3 (4.NBT.A.2), 4 (5.NBT.A.1) |
| Read and write numbers to 10,000,000 | `G5_Read_and_write_numbers_to_10000000` | W01 | 5.NBT.A.1, 4.NBT.A.2 | 5 (4.NBT.A.2), 6 (4.NBT.A.2) |
| Powers of 10 | `G5_Powers_of_10` | W01 | 5.NBT.A.2 | 7 (5.NBT.A.2), 8 (5.NBT.A.2) |
| Number line to 10,000,000 | `G5_Number_line_to_10000000` | W02 | 5.NBT.A.1 | 9 (5.NBT.A.1), 10 (5.NBT.A.1) |
| Compare and order any integers | `G5_Compare_and_order_any_integers` | W02 | 5.NBT.A.1, 4.NBT.A.2 | 11 (4.NBT.A.2), 12 (4.NBT.A.2) |
| Round any integer | `G5_Round_any_integer` | W02 | 4.NBT.A.3, 5.NBT.A.1 | 13 (4.NBT.A.3), 14 (4.NBT.A.3) |

Calendar notes:

- intervention: test week W03 (standard W02)

---

# Pilot pre-tests and diagnostic (render_test.py, 27 Nov)

Built by `lessons/_kit/render_test.py` (Alignment rule, UNIT_TEST_DESIGN.md; Tim, 27 Nov). Per unit: each grade-level standard -> the on-grade lessons of the unit that teach it (lesson id, calendar week) -> the test items that assess it (pre / post / diag item number). Enrichment lessons (beyond the grade CCSS) are never teaching lessons here and never tested. Gaps both ways are listed under each table.

## K.CC.2 Place Value within 20 (W05-W07) - blueprint only, no test

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| K.CC.A.3 | yes | `K_Understand_20` (W19), `K_The_number_line_to_20` (W06), `K_Use_a_number_line_to_20` (W06), `K_Estimate_on_a_number_line_to_20` (W06) | - |
| K.CC.B.4 | yes | `K_1_more_and_1_less` (W05) | - |
| K.CC.B.5 | yes | `K_Count_within_20` (W05) | - |
| K.CC.C.7 | yes | `K_Compare_numbers_to_20` (W07), `K_Order_numbers_to_20` (W07) | - |
| K.NBT.A.1 | yes | `K_Understand_10` (W18), `K_Understand_11_12_and_13` (W18), `K_Understand_14_15_and_16` (W18), `K_Understand_17_18_and_19` (W19), `K_Understand_20` (W19) | diag 1, diag 2, diag 3 |

- Taught but not tested: K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.7
- Tested but not taught (no unit of the grade teaches it by the test week): none

## K.NBT.1 Place Value within 50 (W19-W20)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| K.CC.A.1 | yes | `K_Count_from_20_to_50` (W07), `K_20_30_40_and_50` (W07) | pre 3, post 1, post 2, diag 1, diag 2 |
| K.CC.A.2 | yes | `K_The_number_line_to_50` (W08), `K_Estimate_on_a_number_line_to_50` (W08) | pre 2, pre 6, post 5 |
| K.CC.B.4 | yes | `K_1_more_1_less` (W08), `K_1_more_and_1_less` (W05) | pre 7, post 3 |
| K.CC.B.5 | yes | - | pre 1 |
| K.NBT.A.1 | yes | `K_Count_by_making_groups_of_tens` (W19), `K_Groups_of_tens_and_ones` (W20), `K_Partition_into_tens_and_ones` (W20) | pre 4, pre 5, post 4, post 6, post 7, post 8, diag 3 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: 1 more and 1 less (1 less) (not in K CCSS); tens and ones for 20-50 (1.NBT.B.2 (Grade 1)); Estimate on a number line to 50 (no K standard)

## K.NBT.2 Place Value within 100 (W20-W20)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| K.CC.A.1 | yes | `K_Count_from_50_to_100` (W09), `K_Tens_to_100` (W09) | pre 1, pre 3, pre 4, post 1, post 2, diag 1, diag 2 |
| K.CC.A.2 | yes | `K_The_number_line_to_100` (W09) | pre 5, post 3, post 4, diag 3 |
| K.CC.B.4 | yes | `K_1_more_1_less` (W08), `K_1_more_and_1_less` (W05) | pre 7, post 6 |
| K.NBT.A.1 | yes | `K_Partition_into_tens_and_ones` (W20) | pre 2, pre 6, post 5, post 7, post 8 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: Compare numbers with the same number of tens; compare any two numbers (1.NBT.B.3 (Grade 1)); Partition 2-digit numbers above 20 into tens and ones (1.NBT.B.2 (Grade 1))

## G1.NBT.1 Place Value (W04-W08)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| 1.NBT.A.1 | yes | `G1_Write_numbers_to_100_in_words` (W06), `G1_Count_objects_to_100_by_making_10s` (W04), `G1_10s_on_the_number_line_to_100` (W06), `G1_10s_and_1s_on_the_number_line_to_100` (W07), `G1_Estimate_numbers_on_a_number_line` (W07), `G1_Count_in_3s` (W08), `G1_Count_in_2s_5s_and_10s` (W08), `G1_Count_on_to_120` (W09) | pre 7, pre 8, pre 9, post 4, post 5, post 6, post 8, diag 2 |
| 1.NBT.B.2 | yes | `G1_Numbers_to_20` (W04), `G1_Recognise_tens_and_ones` (W05), `G1_Use_a_place_value_chart` (W05), `G1_Partition_numbers_to_100` (W05), `G1_Flexibly_partition_numbers_to_100` (W06), `G1_Write_numbers_to_100_in_expanded_form` (W06), `G1_Count_objects_to_100_by_making_10s` (W04) | pre 4, pre 5, pre 6, post 1, post 2, post 3, post 9, diag 1 |
| 1.NBT.B.3 | yes | `G1_Compare_objects` (W07), `G1_Compare_numbers` (W07), `G1_Order_objects_and_numbers` (W08) | pre 10, post 7, post 10, diag 3 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: Write numbers to 100 in words (number names are not in 1.NBT (and add reading load))

## G2.NBT.1 Place Value (W01-W03)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| 2.MD.B.6 | yes | `G2_Number_line_to_100` (W13), `G2_Number_line_to_1000` (W13), `G2_Estimate_on_a_number_line_to_1000` (W13) | - |
| 2.NBT.A.1 | yes | `G2_Represent_numbers_to_100` (W01), `G2_Partition_numbers_to_100` (W01), `G2_Number_line_to_100` (W13), `G2_Hundreds` (W01), `G2_Represent_numbers_to_1000` (W01), `G2_Partition_numbers_to_1000` (W02), `G2_Hundreds_tens_and_ones` (W02), `G2_Number_line_to_1000` (W13), `G2_Estimate_on_a_number_line_to_1000` (W13) | pre 4, pre 5, pre 10, post 1, post 2, post 9, post 10, diag 1, diag 3 |
| 2.NBT.A.2 | yes | `G2_Count_in_50s` (W03) | pre 8, post 4 |
| 2.NBT.A.3 | yes | `G2_Represent_numbers_to_1000` (W01), `G2_Partition_numbers_to_1000` (W02), `G2_Flexible_partitioning_of_numbers_to_1000` (W02), `G2_Read_write_numbers_to_1000` (W02) | pre 7, post 3, post 7 |
| 2.NBT.A.4 | yes | `G2_Compare_numbers_to_1000` (W03), `G2_Order_numbers_to_1000` (W03) | pre 6, post 6, post 8, diag 2 |
| 2.NBT.B.8 | yes | `G2_Find_1_10_or_100_more_or_less` (W02) | pre 9, post 5 |

- Taught but not tested: 2.MD.B.6
- Tested but not taught (no unit of the grade teaches it by the test week): none

## G3.NBT.1 Place Value (W11-W14)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| 3.NBT.A.1 | yes | `G3_Round_to_the_nearest_10` (W14), `G3_Round_to_the_nearest_100` (W14), `G3_Round_to_nearest_10_100_or_1000` (W14) | pre 4, pre 5, pre 6, pre 7, pre 8, pre 9, pre 10, pre 11, post 1, post 2, post 3, post 4, post 5, post 6, post 7, post 8, post 9, post 10, post 11, post 12, diag 1, diag 2, diag 3 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: Thousands; represent, partition, compare and order numbers to 10,000; 1,000 more or less (4.NBT.A.2 (Grade 4)); Round to the nearest 1,000 (4.NBT.A.3 (Grade 4)); Roman numerals (not in CCSS); Negative numbers (6.NS.C.5-7 (Grade 6)); Represent, partition and number line to 1,000 (2.NBT (Grade 2): in the Ready part)

## G4.NBT.1 Place Value (W01-W03)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| 4.NBT.A.1 | yes | `G4_Powers_of_10` (W01), `G4_10_100_1000_10000_100000_more_or_less` (W02), `G4_Place_value_10_times_and_one_tenth` (W05), `G4_Multiply_divide_multiples_of_10_basic_facts` (W06) | pre 5, post 2, post 10, diag 1 |
| 4.NBT.A.2 | yes | `G4_Numbers_to_10000` (W01), `G4_Numbers_to_100000` (W01), `G4_Numbers_to_1000000` (W01), `G4_Read_and_write_numbers_to_1000000` (W01), `G4_Partition_numbers_to_1000000` (W02), `G4_Number_line_to_1000000` (W02), `G4_Compare_and_order_numbers_to_100000` (W02), `G4_Compare_and_order_numbers_to_1000000` (W03) | pre 4, pre 6, pre 7, pre 8, pre 10, pre 11, post 1, post 3, post 4, post 5, post 7, post 8, post 12, diag 3 |
| 4.NBT.A.3 | yes | `G4_Round_to_nearest_10_100_or_1000` (W03), `G4_Round_within_100000` (W03), `G4_Round_within_1000000` (W03) | pre 9, post 6, post 9, diag 2 |
| 4.NBT.B.5 | yes | `G4_Multiply_divide_multiples_of_10_basic_facts` (W06) | post 11 |
| 4.NBT.B.6 | yes | `G4_Multiply_divide_multiples_of_10_basic_facts` (W06) | post 11 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: Roman numerals to 1,000 (not in CCSS); Negative numbers (6.NS.C.5-7 (Grade 6))

## G5.NBT.1 Place Value (W01-W02)

| Standard | In school list | Teaching lessons (week) | Items |
|---|---|---|---|
| 5.NBT.A.1 | yes | `G5_Numbers_to_1000000` (W01), `G5_Numbers_to_10000000` (W01), `G5_Read_and_write_numbers_to_10000000` (W01), `G5_Number_line_to_10000000` (W02) | pre 5, pre 6, post 2, post 3, post 9, post 10, diag 1 |
| 5.NBT.A.2 | yes | `G5_Powers_of_10` (W01) | pre 7, pre 8, post 4, post 5, post 11, post 12, diag 2 |

- Taught but not tested: none
- Tested but not taught (no unit of the grade teaches it by the test week): none
- Not tested on purpose: Negative numbers; compare and order negative integers (6.NS.C.5-7 (Grade 6): enrichment); Decimal digit values and powers of 10 with exponents (G5 NBT Q1 decimals, Q2) (taught W06-W07, after this unit: tested with G5.NBT.3)


