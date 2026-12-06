import re,json
F=[
('word',r'word-problem|problem-solving|solve-problems|solve-.*problems|two-step|multi-step|-problems$|problems-|correspondence|how-many-ways|make-decisions|reasoning-tasks|investigation|bar-models$|addition-problems|missing-number-problems'),
('time',r'o-clock|tell-(the-)?time|clock|minutes|hours|days|months|am-and-pm|timetable|duration|seconds|day-and-night|talk-about-time|sequence-time|units-of-time|years'),
('money',r'money|coin|notes|pounds-and-pence|pound|pence|dollars|find-change'),
('data',r'tally|pictogram|bar-chart|pie-chart|interpret-charts|graph|-tables$|two-way|line-plot|the-mean|data|block-diagram|carroll|venn'),
('decimal',r'decimal|percent|tenths|hundredths|thousandths|complements-to-1$|place-value-within-1$'),
('fraction',r'fraction|(^|-)half|halves|quarter(?!-past)|third|numerator|denominator|equal-and-unequal|unit-fraction|mixed-number|improper|find-three-quarters'),
('multiplication',r'times-table|times-as-many|multipl|factor|multiples|prime|square-number|cube-number|double|array|equal-groups|scaling|powers-of-10|10-times|exponent'),
('division',r'divi|shar|grouping|remainder|halving|groups-of-tens'),
('addsub_multi',r'(1|2|3|4)-digit|digit-number|column|across-a-10|across-a-100|exchange|estimate-answers|mental|efficient|inverse|checking|check-answers|complements-to-100|related-calculations|integers|more-than-four-digits|up-to-four|consolidation|add-up-to|add-and-subtract-(1s|10s|100s)|subtract-from-whole|jumps-of-tens|three-1-digit|reason-from-known'),
('addsub_fact',r'bond|(^|-)add|subtract|take-away|fact-famil|related-facts|more|less|difference|part|whole|count-on|counting-back|count-backwards|make-10|next-10|combine-2-groups|find-a-part|sum|find-a-balance|did-i'),
('measure',r'length|height|mass|weigh|capacity|volume|temperature|measure|ruler|metre|kilomet|millimet|kilogram|gram|litre|millilit|perimeter|area|inch|feet|yards|ounce|cups|convert-units|metric|imperial|customary|use-scales|cubic|compare-size|degrees|recipes'),
('geometry',r'shape|2-?d|3-?d|angle|polygon|triangle|quadrilateral|symmetr|position|movement|turns|coordinate|translat|reflect|rotate|nets|parallel|perpendicular|horizontal|maps|quadrant|construction|instructions-to-build|figures|count-squares|draw-|tessell'),
('pattern',r'pattern|sequence|rule|ratio|proportion|expression|formula|equation|order-of-operations|negative|odd|even|function-machine|substitution|pairs-of-values|ordered-pairs|relationship|make-connections|sort|emergent|spot'),
('placevalue',r'place-value|tens-and-ones|hundreds|thousand|partition|number-line|compare|order|round|roman|numbers-to|count-in|counting-in|count-objects-to-100|in-50s|expanded|in-words|unitising|tens-to-100|20-30-40|groups-of-tens|count-beyond-1$|count-through-zero|missing-numbers'),
('counting',r'.'),
]
def fam(slug):
    s=slug.split('-',1)[1]
    for f,rx in F:
        if re.search(rx,s): return f
LAB={'counting':'Counting and early number','addsub_fact':'Add/subtract facts (within 10 and 20)','addsub_multi':'Add/subtract within 100 and multi-digit','placevalue':'Place value, compare, round','multiplication':'Multiplication','division':'Division','fraction':'Fractions','decimal':'Decimals and percentages','measure':'Measurement (incl. perimeter, area)','time':'Time','money':'Money','data':'Data','geometry':'Geometry and position','pattern':'Patterns, algebra, ratio','word':'Word problems'}
if __name__=='__main__':
    import collections
    d=json.load(open('all.json'));c=collections.Counter();ex=collections.defaultdict(list)
    for r in d: f=fam(r['slug']); c[f]+=1; ex[f].append(r['slug'])
    print(c)
    for f in ex: print('##',f,' '.join(ex[f]))
OV={'g3-convert-between-analogue-and-digital-times':'time','g2-partition-a-rectangle-into-rows-and-columns-of-squares':'measure','g1-tables':'data','g4-points-lines-line-segments-and-rays':'geometry','g5-circles':'geometry','g5-scale-drawing':'measure','k-full-and-empty':'measure','k-heavier-and-lighter':'measure','k-count-objects-from-a-larger-group':'counting','g5-compare-and-order-any-integers':'placevalue','k-add-and-subtract-within-5-written-vertically-column-form':'addsub_fact','g1-use-a-place-value-chart':'placevalue','pk-explore-mapping':'geometry','g2-equivalent-fractions-as-bar-models':'fraction','g1-quarter-past-and-quarter-to':'time'}

OV.update({'g2-partition-the-whole':'fraction','g2-understand-the-whole':'fraction','g3-understand-the-whole':'fraction','g3-partition-shapes-into-equal-areas':'fraction','g1-find-the-whole':'fraction','g4-find-the-whole':'fraction',
'g1-flexibly-partition-numbers-to-100':'placevalue','g1-partition-numbers-to-100':'placevalue','g2-partition-numbers-to-100':'placevalue','g2-partition-numbers-to-1000':'placevalue','g3-partition-numbers-to-1000':'placevalue','g3-partition-numbers-to-10000':'placevalue','g4-partition-numbers-to-1000000':'placevalue','g2-flexible-partitioning-of-numbers-to-1000':'placevalue','g3-flexible-partitioning-of-numbers-to-10000':'placevalue',
'g2-add-and-subtract-capacity-and-volume':'measure','g2-add-and-subtract-mass':'measure','g2-add-lengths':'measure','g2-subtract-lengths':'measure','g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit':'measure','g3-distributive-and-additive-area':'measure','pk-find-a-balance':'measure',
'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle':'geometry','pk-find-2-d-shapes-within-3-d-shapes-summer':'geometry','g3-round-to-the-nearest-whole-number':'decimal','g4-round-to-the-nearest-whole-number':'decimal','g4-find-the-difference':'pattern','g3-comparison-sum-and-difference':'data','pk-identify-more-complex-patterns':'pattern',
'g1-10-more-10-less':'placevalue','g2-find-1-10-or-100-more-or-less':'placevalue','g3-find-1-10-100-1000-more-or-less':'placevalue','g4-10-100-1000-10000-100000-more-or-less':'placevalue','g1-count-on-to-120':'counting','g2-apply-number-bonds-within-10':'addsub_multi','g1-related-facts':'addsub_multi'})
_f=fam
def fam(slug): return OV.get(slug) or _f(slug)
