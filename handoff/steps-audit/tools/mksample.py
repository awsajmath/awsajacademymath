import os, collections
R = os.path.join(os.getcwd(), 'lessons') + '/'
S = os.path.dirname(os.path.abspath(__file__)) + '/'
a = sorted(s for s in os.listdir(R) if s.split('-')[0] in ('pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5') and os.path.exists(R + s + '/index.html'))
by = collections.defaultdict(list)
for s in a: by[s.split('-')[0]].append(s)
extra = {'g3-represent-numbers-to-1000', 'g1-count-in-2s-5s-and-10s', 'g2-hundreds-tens-and-ones', 'g1-hours-in-a-day', 'g2-add-10s-across-a-100', 'k-1-less'}
samp = set(extra)
for g, l in by.items(): samp.update(l[::6])
print(len(a), {g: len(l) for g, l in by.items()}, len(samp))
open(S + 'sample.txt', 'w').write('\n'.join(sorted(samp)))
open(S + 'sample.re', 'w').write('^(' + '|'.join(sorted(samp)) + ')$')
