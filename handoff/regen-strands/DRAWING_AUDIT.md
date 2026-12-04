# Drawing audit: Regenerate strands

Made by `node lessons/regen/drawing_audit.js PORT` (Tim, 4 Dec: "make sure you audit the drawings").

Every strand type: 20 problems (codes v1 to v20, spread over the type's grades, settings and Easier, Same and Harder), drawn with the key on, on demo-size cards (325 x 690 px) by `demo_strands.html`'s own renderer, at 1x and 2x.

**Result: 0 problems found** in 69 types (2760 cards checked).

**The picture matches the numbers:** the solvers in `strands/*_test.js` read every picture (they count shaded and equal parts, bar and circle part sizes, array rows and columns, number-line marks and hops, column digits, counters and blocks) and work the answer out from it. `node lessons/regen/strands_test.js 20`: 21965 problems, 391286 checks passed, 0 failed (1.0 s).

Checks on every card: **cut** (a part runs past the card edge), **clip** (the drawing runs outside its own SVG area), **text** (two labels in a picture overlap), **over** (two parts of the card overlap), **box** (a digit outside its answer box, or two boxes overlap), **fill** (the picture uses under 55% of its area both ways), **small** (a label in the picture is drawn under 11 px tall on the card).

## Problems

None.

## Contact sheets

One sheet per type, 20 cards each, key on: `audit/<type>.png`.

| Type | Strand | Problems | Sheet |
|---|---|---|---|
| addsub_objects | addsub | 0 | [addsub_objects.jpg](audit/addsub_objects.jpg) |
| addsub_bond | addsub | 0 | [addsub_bond.jpg](audit/addsub_bond.jpg) |
| addsub_numberline | addsub | 0 | [addsub_numberline.jpg](audit/addsub_numberline.jpg) |
| addsub_tens | addsub | 0 | [addsub_tens.jpg](audit/addsub_tens.jpg) |
| addsub_column | addsub | 0 | [addsub_column.jpg](audit/addsub_column.jpg) |
| addsub_missing | addsub | 0 | [addsub_missing.jpg](audit/addsub_missing.jpg) |
| addsub_compare | addsub | 0 | [addsub_compare.jpg](audit/addsub_compare.jpg) |
| addsub_three | addsub | 0 | [addsub_three.jpg](audit/addsub_three.jpg) |
| addsub_double | addsub | 0 | [addsub_double.jpg](audit/addsub_double.jpg) |
| addsub_moreless | addsub | 0 | [addsub_moreless.jpg](audit/addsub_moreless.jpg) |
| addsub_lessmore | addsub | 0 | [addsub_lessmore.jpg](audit/addsub_lessmore.jpg) |
| addsub_factfamily | addsub | 0 | [addsub_factfamily.jpg](audit/addsub_factfamily.jpg) |
| addsub_estimate | addsub | 0 | [addsub_estimate.jpg](audit/addsub_estimate.jpg) |
| addsub_change | addsub | 0 | [addsub_change.jpg](audit/addsub_change.jpg) |
| addsub_balance | addsub | 0 | [addsub_balance.jpg](audit/addsub_balance.jpg) |
| fractions_parts | fractions | 0 | [fractions_parts.jpg](audit/fractions_parts.jpg) |
| fractions_shaded | fractions | 0 | [fractions_shaded.jpg](audit/fractions_shaded.jpg) |
| fractions_of_amount | fractions | 0 | [fractions_of_amount.jpg](audit/fractions_of_amount.jpg) |
| fractions_whole | fractions | 0 | [fractions_whole.jpg](audit/fractions_whole.jpg) |
| fractions_numline | fractions | 0 | [fractions_numline.jpg](audit/fractions_numline.jpg) |
| fractions_equiv | fractions | 0 | [fractions_equiv.jpg](audit/fractions_equiv.jpg) |
| fractions_simplify | fractions | 0 | [fractions_simplify.jpg](audit/fractions_simplify.jpg) |
| fractions_compare | fractions | 0 | [fractions_compare.jpg](audit/fractions_compare.jpg) |
| fractions_order | fractions | 0 | [fractions_order.jpg](audit/fractions_order.jpg) |
| fractions_improper_to_mixed | fractions | 0 | [fractions_improper_to_mixed.jpg](audit/fractions_improper_to_mixed.jpg) |
| fractions_mixed_to_improper | fractions | 0 | [fractions_mixed_to_improper.jpg](audit/fractions_mixed_to_improper.jpg) |
| fractions_addsub | fractions | 0 | [fractions_addsub.jpg](audit/fractions_addsub.jpg) |
| fractions_times_whole | fractions | 0 | [fractions_times_whole.jpg](audit/fractions_times_whole.jpg) |
| fractions_times_fraction | fractions | 0 | [fractions_times_fraction.jpg](audit/fractions_times_fraction.jpg) |
| fractions_div_whole | fractions | 0 | [fractions_div_whole.jpg](audit/fractions_div_whole.jpg) |
| fractions_div_unit | fractions | 0 | [fractions_div_unit.jpg](audit/fractions_div_unit.jpg) |
| fractions_dec_shaded | fractions | 0 | [fractions_dec_shaded.jpg](audit/fractions_dec_shaded.jpg) |
| fractions_dec_convert | fractions | 0 | [fractions_dec_convert.jpg](audit/fractions_dec_convert.jpg) |
| fractions_dec_numline | fractions | 0 | [fractions_dec_numline.jpg](audit/fractions_dec_numline.jpg) |
| fractions_dec_compare | fractions | 0 | [fractions_dec_compare.jpg](audit/fractions_dec_compare.jpg) |
| fractions_dec_order | fractions | 0 | [fractions_dec_order.jpg](audit/fractions_dec_order.jpg) |
| fractions_dec_round | fractions | 0 | [fractions_dec_round.jpg](audit/fractions_dec_round.jpg) |
| fractions_dec_addsub | fractions | 0 | [fractions_dec_addsub.jpg](audit/fractions_dec_addsub.jpg) |
| fractions_dec_complement | fractions | 0 | [fractions_dec_complement.jpg](audit/fractions_dec_complement.jpg) |
| fractions_dec_muldiv | fractions | 0 | [fractions_dec_muldiv.jpg](audit/fractions_dec_muldiv.jpg) |
| fractions_dec_shift | fractions | 0 | [fractions_dec_shift.jpg](audit/fractions_dec_shift.jpg) |
| fractions_dec_pv | fractions | 0 | [fractions_dec_pv.jpg](audit/fractions_dec_pv.jpg) |
| fractions_dec_partition | fractions | 0 | [fractions_dec_partition.jpg](audit/fractions_dec_partition.jpg) |
| fractions_dec_digit | fractions | 0 | [fractions_dec_digit.jpg](audit/fractions_dec_digit.jpg) |
| fractions_dec_units | fractions | 0 | [fractions_dec_units.jpg](audit/fractions_dec_units.jpg) |
| fractions_dec_missing | fractions | 0 | [fractions_dec_missing.jpg](audit/fractions_dec_missing.jpg) |
| fractions_dec_sequence | fractions | 0 | [fractions_dec_sequence.jpg](audit/fractions_dec_sequence.jpg) |
| fractions_decompose | fractions | 0 | [fractions_decompose.jpg](audit/fractions_decompose.jpg) |
| fractions_make_whole | fractions | 0 | [fractions_make_whole.jpg](audit/fractions_make_whole.jpg) |
| fractions_dec_partwhole | fractions | 0 | [fractions_dec_partwhole.jpg](audit/fractions_dec_partwhole.jpg) |
| fractions_as_division | fractions | 0 | [fractions_as_division.jpg](audit/fractions_as_division.jpg) |
| fractions_dec_div_dec | fractions | 0 | [fractions_dec_div_dec.jpg](audit/fractions_dec_div_dec.jpg) |
| multdiv_groups | multdiv | 0 | [multdiv_groups.jpg](audit/multdiv_groups.jpg) |
| multdiv_array | multdiv | 0 | [multdiv_array.jpg](audit/multdiv_array.jpg) |
| multdiv_share | multdiv | 0 | [multdiv_share.jpg](audit/multdiv_share.jpg) |
| multdiv_double | multdiv | 0 | [multdiv_double.jpg](audit/multdiv_double.jpg) |
| multdiv_fact | multdiv | 0 | [multdiv_fact.jpg](audit/multdiv_fact.jpg) |
| multdiv_missing | multdiv | 0 | [multdiv_missing.jpg](audit/multdiv_missing.jpg) |
| multdiv_compare | multdiv | 0 | [multdiv_compare.jpg](audit/multdiv_compare.jpg) |
| multdiv_tens | multdiv | 0 | [multdiv_tens.jpg](audit/multdiv_tens.jpg) |
| multdiv_column | multdiv | 0 | [multdiv_column.jpg](audit/multdiv_column.jpg) |
| multdiv_area | multdiv | 0 | [multdiv_area.jpg](audit/multdiv_area.jpg) |
| multdiv_divide | multdiv | 0 | [multdiv_divide.jpg](audit/multdiv_divide.jpg) |
| multdiv_remainder | multdiv | 0 | [multdiv_remainder.jpg](audit/multdiv_remainder.jpg) |
| multdiv_factors | multdiv | 0 | [multdiv_factors.jpg](audit/multdiv_factors.jpg) |
| multdiv_orderops | multdiv | 0 | [multdiv_orderops.jpg](audit/multdiv_orderops.jpg) |
| multdiv_machine | multdiv | 0 | [multdiv_machine.jpg](audit/multdiv_machine.jpg) |
| multdiv_three | multdiv | 0 | [multdiv_three.jpg](audit/multdiv_three.jpg) |
| multdiv_primefactors | multdiv | 0 | [multdiv_primefactors.jpg](audit/multdiv_primefactors.jpg) |
