import sys, json, os
sys.argv=['gen.py','/tmp/claude-0/s/055685233693/scratchpad/ap/lessons/paper/samples']
exec(open('/tmp/claude-0/s/055685233693/scratchpad/regen/handoff/regenerate-mockups/src/gen.py').read())
its=[item(i+1,n) for i,n in enumerate([43,126,261,507,94,693])]
for it in its[3:]: it.pop('svg')
paper('practice-v7.json', 'Find 1, 10 or 100 more or less', 'Grade 2 · Practice page v7', 'review', 'Practice', '#2E7D32', its)
