#!/usr/bin/env python3
"""Does every answer key ask the same question as its student page? Lists words missing on the key and boxes with other answers.

  python3 lessons/_kit/check_key_match.py        run from the repository root (about 20 seconds)

"missing on key" is a real fault (the key asks another question). "boxes" and "fill" compare the hidden answers of the
student page with the key: look at the key, most are only a hidden value ("7" and "7 r 4") or a decimal point drawn as a dot.
"""
import sys,glob,re,html,os
sys.path.insert(0,'lessons/_kit')
import fix_test_keys as TK
def words(c,line=False):
  c=re.sub(r'<svg.*?</svg>|<span class="(ccss qc|num)">[^<]*</span>','',c,flags=re.S)
  c=re.sub(r'Answer:.*','',c,flags=re.S)
  return re.findall(r'\d[\d,.]*\d|\d|[A-Za-z]{2,}',html.unescape(re.sub(r'<[^>]+>','' if line else ' ',c)))
from collections import Counter
n=b=0
for k in sorted(glob.glob('lessons/tests/*/*-key.html')):
  if '/zz-' in k or 'strand-' in k: continue
  s=k.replace('-key.html','.html')
  if not os.path.exists(s):continue
  a=open(s).read();z=open(k).read()
  A={TK.number(a[i:j]):a[i:j] for i,j in TK.cells(a)};Z={TK.number(z[i:j]):z[i:j] for i,j in TK.cells(z)}
  for q in A:
    if q not in Z: continue
    n+=1;m=[]
    miss=Counter(words(A[q]))-Counter(words(Z[q]))
    if miss: m.append('missing on key '+str(list(miss)[:5]))
    x=re.findall(r'data-an="([^"]*)"',A[q]);y=re.findall(r'data-an="([^"]*)"',Z[q])
    if y and x and x!=y: m.append(f'boxes {x[:4]} {y[:4]}')
    if x and not y:
      t=re.sub(r'\s','',html.unescape(re.sub(r'<[^>]+>','',Z[q])))
      if any(re.sub(r'\s','',html.unescape(w)) not in t for w in x): m.append(f'fill {x[:4]}')
    if m:b+=1;print(k[14:-5],q,*m,sep=' | ')
print(n,b)
