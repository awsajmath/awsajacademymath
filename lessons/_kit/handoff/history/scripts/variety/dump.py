import sys, io, contextlib, re
sys.path.insert(0, '.')
with contextlib.redirect_stderr(io.StringIO()):
    import lessons
mods = {id(m.L): n[5:] for n, m in sys.modules.items() if n.startswith('defs.') and hasattr(m, 'L')}
g = sys.argv[1]
for L in lessons.LESSONS:
    if L['grade'] != g: continue
    print(f"### {mods.get(id(L),'lessons.py')} | {L['title']} | {L.get('ccss','')} | {L.get('warm_domains')}")
    for i, row in enumerate(L['warm']):
        for s in ('low', 'high'):
            q = re.sub(r'<svg.*?</svg>', '[pic]', row[s]['q'], flags=re.S)
            print(f"  {i}{s[0]} slide={row[s].get('slide')!r} a={row[s].get('a')!r} q={q[:150]!r}")
