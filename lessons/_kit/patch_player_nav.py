"""Add the top bar (☰ Contents, 🖨 Print: player/nav.js + nav.css) to lessons already rendered. Safe to run again.

    python3 patch_player_nav.py            # every lessons/<slug>/index.html

render_site.py puts the same two tags in every lesson it writes.
"""
import glob, os
SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CSS = '<link rel="stylesheet" href="../player/nav.css">'
JS = '<script src="../player/nav.js"></script>'
n = 0
for p in sorted(glob.glob(os.path.join(SITE, '*', 'index.html'))):
    t = open(p, encoding='utf-8').read()
    if '../player/player.js' not in t:
        continue
    u = t
    if CSS not in u:
        k = u.index('>', u.index('href="../player/player.css"')) + 1
        last = max((u.find('>', u.find(h)) + 1 for h in ('href="../player/tools.css"', 'href="../player/tools3d.css"', 'href="../player/toolscol.css"') if h in u), default=k)
        k = max(k, last); u = u[:k] + '\n' + CSS + u[k:]
    if JS not in u:
        k = u.index('</script>', u.index('src="../player/player.js"')) + len('</script>')
        u = u[:k] + '\n' + JS + u[k:]
    if u != t:
        open(p, 'w', encoding='utf-8').write(u); n += 1
print('nav added to', n, 'lessons')
