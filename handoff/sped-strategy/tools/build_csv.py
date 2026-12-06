import json,re,csv,collections
from fam import fam,LAB
d=json.load(open('all.json')); tp=json.load(open('toolsper.json'))
hits=collections.defaultdict(set)
for r in csv.DictReader(open('hits.csv')):
  if r['phase']!='after': continue
  km=next((x['key_model'].lower() for x in d if x['slug']==r['lesson']),'')
  want='bar' if re.search(r'\bbar model|comparison bars',km) else 'column' if 'column' in km else 'pv' if re.search(r'base 10|base-10|place value (chart|counters)',km) else None
  if want and r['steps_kind'] in('hops','eq','chips') and not r['label'].startswith('Warm'): hits[r['lesson']].add(f"Steps draw {r['steps_kind']} not the lesson's {want}")
MULTI={'g3-efficient-multiplication','g3-efficient-subtraction','g4-efficient-division','g4-efficient-strategies-for-adding-and-subtracting-decimals','g4-solve-problems-with-multiplication','g4-subtract-from-a-mixed-number-breaking-the-whole','g5-mental-calculations-and-estimation','g5-solve-problems-with-multiplication','g2-add-10s-across-a-100','g2-subtract-10s-across-a-100','g3-informal-written-methods-for-multiplication','g4-mental-strategies','g2-make-decisions','g5-percentage-of-an-amount-multi-step'}
REC={
'counting':'One-to-one touch-count with a 5- and 10-frame; subitise in 5s; the same 0 to 20 number track then number line every lesson',
'addsub_fact':'Count on from the larger number (K), then make 10 / doubles as the one derived-fact strategy (G1+); ten frames then the same number line; one subtraction schema: think addition (part-whole)',
'addsub_multi':'One written method: column with a place value chart beside it (CRA: base 10 > drawn chart > digits); one mental method: open number line jumping to the next 10 or 100. Other methods (constant difference, compensation) as enrichment',
'placevalue':'Base 10 (style A) > place value chart > digits, the same chart every grade; rounding only on a number line with halfway marked',
'multiplication':'Equal groups and arrays first; then anchor facts x2, x5, x10 and one derived-fact chain (x4 double x2, x8 double x4, x3 = x2 + x1, x6 = x5 + x1, x9 = x10 - x1, x7 = x5 + x2); multi-digit: area model then expanded column (partial products) then compact column',
'division':'Grouping (how many groups of n?) as the one model, linked to the array and the fact family (think multiplication); written: part-whole with place value counters, then short division with a step card in plain words',
'fraction':'Fraction bar (same length, stacked) as the one model PK-G5, then the same bar on a number line; compare: same denominator / same numerator first, common denominator last; one method per operation',
'decimal':'Hundred square and Ones | Tenths | Hundredths chart, the same chart as whole-number place value; column method with the points lined up',
'measure':'Real tool first; every scale read as a number line (find what one gap is worth); perimeter = trace and tick each side; area = count rows of squares then length x width; conversions with a 2-column ratio table',
'time':'One geared clock and one time line (jump to the next o\'clock, then on) for every duration task',
'money':'Count from the greatest value on a number track; change by counting up on a number line',
'data':'Read with the L-shaped trace (axis to bar to axis); always find the scale step first',
'geometry':'Real shapes first; one property checklist per shape family; one finger-step routine on grids (across, then up)',
'pattern':'Find the rule from two terms, test it on a third, then apply; a rule table as the one model',
'word':'One routine every grade (Read, Circle, Draw, Write, Solve) with schema names: Total (part-part-whole), Difference (compare), Change (first-then-now), Equal groups, Times as many; the bar model is the Draw step',
}
def strat(r):
  km=r['key_model']; one=re.sub(r'“.*','',r['one'])
  return (km[:140]+(' | '+one[:120] if one else '')).strip()
rows=[];stats=collections.Counter()
for r in d:
  s=r['slug']; f=fam(s); fl=[]
  for sl in r['slides']:
    if re.search(r'make 10|make a 10|to make 10',sl['tp'],re.I) and re.search(r'count on|start at \d+, count|fingers',sl['watch'],re.I): fl.append('make-10 taught, count-on response'); break
  txt=' '.join(sl['teacher'] for sl in r['slides'])
  if re.search(r'\b(altogether|in all|in total|total|left|fewer|more than|each) means (add|subtract|take|minus|plus|times|divide|multiply)',txt,re.I): fl.append('keyword rule in teacher words')
  if re.search(r'\blots of',txt+' '.join(h for sl in r['slides'] for h in sl['how']),re.I): fl.append('"lots of" (house word is "groups of")')
  nt=len(tp.get(s,{}))
  if nt>=6: fl.append(f'{nt} visual models in one lesson')
  if s in MULTI: fl.append('several strategies in one lesson')
  fl+=sorted(hits.get(s,[]))
  how=[h for sl in r['slides'] for h in sl['how']]
  hw=[re.sub(r'^\s*(\d+[.)]|[A-Z]:)\s*','',h) for h in how]
  n=len(hw) or 1
  o8=sum(1 for h in hw if len(h.split())>8); mul=sum(1 for h in hw if len([x for x in re.split(r'(?<=[.?!])\s+',h) if x])>1)
  if o8/n>0.15: fl.append(f'{round(100*o8/n)}% of Steps lines over 8 words')
  if mul/n>0.25: fl.append(f'{round(100*mul/n)}% of Steps lines with 2+ sentences')
  fam_change = f in('addsub_fact','addsub_multi','division','word') or (f=='multiplication' and re.search(r'times-table|multiply-by|multiply-and-divide-by|double|equal-groups|use-arrays|make-arrays|multiplication-sentences|multiply-a|informal|efficient|multiplication-symbol|multiplication-equal',s))
  ch='y' if fl or fam_change else 'n'
  for x in fl: stats[x.split(' (')[0] if not x[0].isdigit() else re.sub(r'^\d+% ','',re.sub(r'^\d+ ','N ',x))]+=1
  rows.append(dict(lesson_slug=s,grade=r['grade'],family=LAB[f],current_strategy=strat(r),recommended_strategy=REC[f],change_needed=ch,flags='; '.join(fl)))
with open('strategies.csv','w',newline='') as fh:
  w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(collections.Counter(r['change_needed'] for r in rows)); print(stats.most_common())
print(collections.Counter((r['family'],r['change_needed']) for r in rows))
