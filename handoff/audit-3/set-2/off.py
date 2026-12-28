import sys; sys.path.insert(0,'/tmp/work'); from lib import *
G=sys.argv[1]; on=set(CAL['lk'][G]); allon=set(x for v in CAL['lk'].values() for x in v)
pre=G.lower()+'-'
slug=lambda l:l['path'].rstrip('/').split('/')[-1]
off=[l for l in IX if slug(l).startswith(pre) and 'mixed-review' not in slug(l) and slug(l) not in on]
print(G,'off its calendar',len(off))
for l in off: print(' ',l['ccss'],'|',l['title'],'|',slug(l),'|',l['wrm'].replace('WRM ',''),'| on '+','.join(g for g,v in CAL['lk'].items() if slug(l) in v) if slug(l) in allon else '')
other=[k for k in on if not k.startswith(pre)]
print('from other grades on it:',len(other),other[:40])
b={slug(l):l for l in IX}
std={}
for l in IX:
    for c in re.findall(r'[\dK]\.[A-Z]+\.[A-Z]\.\d+',str(l['ccss'])):
        std.setdefault(c,[]).append(slug(l))
g=G[1:] if G!='K' else 'K'
print('other grades’ lessons with a',g,'standard, not on this calendar:')
for l in IX:
    if slug(l).startswith(pre) or slug(l) in on: continue
    if re.search(r'(?<![\d.])'+g+r'\.[A-Z]',str(l['ccss'])): print(' ',l['ccss'],'|',l['title'],'|',slug(l))
