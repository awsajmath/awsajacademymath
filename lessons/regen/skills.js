/* Elementary Math: which skill a problem type practices (30 Dec 2026: "Easier and Harder stay in the lesson").
 * Used when the player's data is built (lessons/player/build_regen_matches.py), not by the player.
 *
 *   Skills.of(type)        -> [group, part]: 'frac', 'cmp' (compare and order fractions) ...
 *   Skills.near(a, b)      -> 3 the same group and part, 2 the same group, 1 a group that really comes before or after it
 *                             (counting before adding, equal groups before fractions of an amount), 0 another topic
 */
(function (root) {
  'use strict';
  // the first rule that fits wins: [pattern, group, part]
  var RULES = [
    // measures
    [/^(rj_ruler|cmp_length|cmp_height|ms_(cubelen|inch|ltab|string|plot|both|size))$/, 'length', ''],
    [/^(rj_scale|hv_|bal_|ms_(weights|bal|dial))/, 'mass', ''], [/^(rj_jug|cmp_capacity|ms_(pitcher|full|cups))$/, 'capacity', ''], [/^(rj_thermo|ms_therm)$/, 'temp', ''],
    [/^(clock_|time_|tt_)|^measure_time24$|^ms_(ampm|tclock|tdur|tcmp|day|t24)$/, 'time', ''], [/^ms_(tfact|part)$/, 'units', 'time'],
    [/^money_|^measure_money$|^ms_(coin|same|cash|mord|mround|mdec|mbig|msame|change|notes)$|^multdiv_adjprice$/, 'money', ''],
    [/^measure_(convert|join|split|compare)$|^ms_(claim|sum|rate|ord|story|circle|best|abc|scale|jumps)$|^multdiv_convert$|^fractions_measorder$/, 'units', ''],
    [/^(ms_(rect|shape|poly|count|split)|measure_perimeter|geo_perim|g6_triangle)$/, 'area', ''], [/^(ms_(cubes|box|solid)|geo_cubes)$/, 'volume', ''],
    // shapes
    [/^geo_(angle|equal|anglename|measure|estimate|drawangle|turndeg)$/, 'angle', ''], [/^geo_(face|turn|side|move|gridmove|ord|coord)$|^pk_turn$/, 'position', ''], [/^geo_pat$|^pk_pattern$/, 'pattern', ''],
    [/^geo_(solid|facename|solidcount|solidyn|solidpick)/, 'shape', '3d'], [/^geo_/, 'shape', '2d'],
    [/^(chart_|data_|stats_|g6_mean)/, 'data', ''],
    // percents and ratios
    [/^(rp_pct|g6_percent)/, 'percent', ''], [/^(rp_|g6_ratio)/, 'ratio', ''],
    // decimals
    [/^fractions_dec_(compare|order)$/, 'dec', 'cmp'], [/^fractions_dec_round$|^fractions_bounds$/, 'dec', 'round'], [/^fractions_dec_(addsub|complement|sequence|rule)$/, 'dec', 'add'],
    [/^fractions_dec_(muldiv|shift|missing|div_dec)$|^fractions_exprows$/, 'dec', 'mul'], [/^(check_decimal|checkall_decimal|g6_decimal)$/, 'dec', 'calc'], [/^fractions_dec_|^fractions_frames$/, 'dec', 'place'],
    // fractions
    [/^fractions_(compare|order)$/, 'frac', 'cmp'], [/^(check|checkall)_compare$/, 'dec', 'cmp'], [/^fractions_(equiv|simplify|family)$|^yn_equiv$/, 'frac', 'equiv'],
    [/^fractions_(improper_to_mixed|mixed_to_improper|inwholes|wholeparts)$/, 'frac', 'mixed'], [/^fractions_(times_|div_|twoways|scale|as_division)|^g6_fracdiv$/, 'frac', 'mul'],
    [/^fractions_(addsub|three|missing|decompose|partwhole|make_whole|morewhole)$/, 'frac', 'add'], [/^fractions_(of_amount|whole)$|^(check|checkall)_fracof$/, 'frac', 'amount'],
    [/^fractions_(numline|line_fill|numline_two|intervals)$/, 'frac', 'line'], [/^fractions_(parts|equal_shape|shaded|shapepick|shade|circled|grid)$/, 'frac', 'part'],
    [/^(check|checkall)_fraction$|^fractions_(claim|story|story2|tfrows)$/, 'frac', 'calc'], [/^fractions_|_fracdec$/, 'frac', 'words'],
    // multiply and divide
    [/^times10$|^qk_times10$|^pv_(times|multtens)$|^cb_powers$|^multdiv_(tens|cmp10|steps10|count10|placediv|units|related|tenstory)$|^g6_exponent$/, 'mul', 'tens'],
    [/^yn_(multiple|prime)$|^multdiv_(factors|primefactors|divcheck|multiples|oddeven|circleall|usefactors|divfactors)$|^g6_gcf$/, 'mul', 'factors'],
    [/^multdiv_(groups|array|share|repadd|tenframes|fairpic|pkshare|pkgroup|pkdraw)$|^wp_equalgroups$/, 'mul', 'groups'],
    [/^multdiv_(column|area|divide|remainder|remstory|remq|estimate)$|^g6_longdiv$/, 'mul', 'written'], [/^multdiv_mental$/, 'add', 'big'],
    [/^multdiv_|_multdiv$|^wp_timesmany$|^g6_(expression)$/, 'mul', 'facts'],
    // add and subtract
    [/^addsub_(moreless|lessmore)$|moreless$|^ml_|^qk_(steps|change)$|^fl_table$|^fl_stairs$/, 'num', 'more'],
    [/^addsub_(column|digits|kcolumn|exch|xone|estimate|tiny|adjust|add2|add2x|sub2|sub2x|three|cols|machine)$/, 'add', 'big'], [/^addsub_|_addsub$|^wp_|^pw_all$|_as(diff|bond)$|^g6_equation$|^cb_calc$/, 'add', 'facts'],
    [/^pk_(parts|split|double|plates)$/, 'add', 'facts'],
    // number
    [/round|midpoint|^est_(half|closer)$/, 'num', 'round'], [/^numberline$|_numberline$|^nl_|^est_|^qk_jumps$|^fl_arrows$|^pk_side$/, 'num', 'line'],
    [/^compare$|^order$|_compare$|^cmp_most$|^pv_(orderpic|cmpexpr)$|^pk_(fitwords|setpick|words|towers|drawcmp|match|lunch)$/, 'num', 'cmp'],
    [/^(tensones|partition|digitvalue)$|^pv_|_(tensones|partition|place|pvwords|units)$|^match_(parts|expanded|ways|blocks)$|^qk_(digit|units2|tens|teen)$|^fl_(chart|digit|parts|bundles|hidden|addc|rods|blocks|open)$|^pk_(groups|drawpv)$/, 'num', 'place'],
    [/^sequence$|^qk_(count|track|between)$|^fl_|^num_next$|_(next|count)$|^rd_between$|^pk_counton$/, 'num', 'seq'], [/^/, 'num', 'count']
  ];
  var C = {};
  function of(t) { if (!C[t]) for (var i = 0; i < RULES.length; i++) if (RULES[i][0].test(t)) { C[t] = [RULES[i][1], RULES[i][2]]; break; } return C[t]; }
  // topics that come right before or after each other
  var NEXT = { add: ['num'], mul: ['add', 'num:seq'], frac: ['mul:groups', 'dec', 'mul:facts'], dec: ['frac', 'num:place', 'num:round', 'num:cmp', 'mul:tens'], percent: ['frac', 'dec', 'ratio'], ratio: ['mul:facts', 'frac', 'percent', 'mul:groups'],
    length: ['units', 'num:count', 'num:cmp'], mass: ['units', 'capacity', 'num:cmp'], capacity: ['units', 'mass', 'num:cmp'], temp: ['num:line', 'mass', 'capacity'], units: ['length', 'mass', 'capacity', 'mul:tens', 'time'], time: ['units:time', 'units'], money: ['add', 'num:seq', 'num:count'],
    area: ['mul:groups', 'mul:facts', 'length', 'volume', 'add'], volume: ['area', 'mul:facts', 'num:count'], angle: ['shape', 'position', 'add'], shape: ['angle', 'num:count'], position: ['angle', 'num:count'], pattern: ['shape', 'num:seq'],
    data: ['num:count', 'num:cmp', 'add', 'num:seq'], num: ['add'] };
  // the parts of one group that belong next to each other (rounding a decimal is not next to multiplying one)
  var PARTS = { num: 'round-line round-place place-cmp place-count place-more seq-count seq-more seq-line count-cmp count-more', add: 'facts-big', mul: 'facts-groups facts-tens facts-factors facts-written tens-written', shape: '2d-3d',
    dec: 'round-place round-cmp place-cmp add-calc mul-calc add-place mul-place add-mul', frac: 'cmp-equiv cmp-part cmp-line equiv-part equiv-mixed mixed-line mixed-add part-line part-amount amount-mul mul-add mul-calc add-calc words-part words-equiv words-calc words-cmp equiv-calc cmp-calc add-equiv' };
  function near(a, b) {
    var x = of(a), y = of(b); if (x[0] === y[0]) return x[1] === y[1] ? 3 : !PARTS[x[0]] || PARTS[x[0]].split(' ').some(function (s) { return s === x[1] + '-' + y[1] || s === y[1] + '-' + x[1]; }) ? 2 : 1;
    var has = function (p, q) { return (NEXT[p[0]] || []).some(function (s) { return s === q[0] || s === q[0] + ':' + q[1]; }); };
    return has(x, y) || has(y, x) ? 1 : 0;
  }
  var Skills = { of: of, near: near };
  if (typeof module !== 'undefined' && module.exports) module.exports = Skills; else root.Skills = Skills;
})(typeof window !== 'undefined' ? window : this);
