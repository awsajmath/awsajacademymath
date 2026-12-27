"""Show me on a test question whose lesson problem goal_match.py changed: the question keeps the help it had.
A question of a problem that only changed places reads it at its new place. A question of a problem that is gone gets the old
problem, its Guide note and its written steps as its own help. Written to assess_help/own-goal-match.json.

    python3 goal_match_help.py REV        REV = the version before goal_match.py ran (for example origin/main)
Run once, after goal_match.py; then build_assess_help.py and check_assess_help.py."""
import functools, glob, json, os, re, subprocess, sys

B = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(B); ROOT = os.path.dirname(LES); sys.path.insert(0, B)
import build_assess_help as BH, check_assess_help as CH, students_say as SS, extra_new as XN

REV = sys.argv[1]; OUT = os.path.join(B, 'assess_help', 'own-goal-match.json')
was = functools.lru_cache(None)(lambda p: subprocess.run(['git', 'show', f'{REV}:{p}'], cwd=ROOT, capture_output=True, text=True).stdout)


@functools.lru_cache(None)
def lesson(slug):
    t = was(f'lessons/{slug}/index.html'); w = was(f'lessons/steps-write/{slug}.json')
    return SS.field(t, 'guideProblems')[2], [m.group(0) for m in XN.SEC.finditer(t)], json.loads(w) if w else {}


def slide(html, slug, answer):
    """an exit question as a slide of its own"""
    if html.startswith('<section'): return html
    t = was(f'lessons/{slug}/index.html'); title = json.loads('"' + re.search(r'"title":\s*"((?:[^"\\]|\\.)*)"', t)[1] + '"')
    ex = next(s for s in lesson(slug)[1] if 'data-sec="Exit"' in s[:80]); css = ''.join(re.findall(r'<style>.*?</style>', ex[:ex.index('<div class="bar')]))
    x = re.sub(r'^<div\b[^>]*>\s*(<b class="badge[^>]*>.*?</b>)?', '', html, flags=re.S); x = x[:x.rindex('</div>')].replace('class="evis"', 'class="pvis"')
    more = '' if 'class="answer"' in x else f'<div class="answer" hidden="">Answer: {answer}</div>'
    return f'<section data-sec="You Do">{css}<div class="bar"><span>You Do</span><small>{title}</small></div><b class="badge pb">1</b>{x}{more}</section>'


def main():
    if os.path.exists(OUT): os.remove(OUT)
    T = BH.table(); G = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(B, 'goal_match', '*.json'))}
    CH.lesson = lesson; out, moved = {}, 0
    for _, _, o, _, fp, _ in BH.questions():
        e = T.get(fp)
        if not e or 'ask' in e or fp in out or e.get('l') not in G: continue
        d, q, slug = G[e['l']], e['q'], e['l']; new = d.get('new', {}); sw = {x: y for a, b in d.get('swap', []) for x, y in ((a, b), (b, a))}
        if q in sw and sw[q] not in new and re.match("youdo|exit", sw[q]): out[fp] = {'l': slug, 'q': sw[q]}; moved += 1; continue
        if q not in new and q not in sw: continue
        shown = CH.problem(slug, q); gp, _, w = lesson(slug)
        if not shown or q not in gp: print('no old problem', fp, slug, q); continue
        out[fp] = {'ask': slide(shown, slug, o['answer']), 'card': gp[q]['html'], 'l': slug, 'q': q}
        if w.get(q): out[fp]['write'] = {k: v for k, v in w[q].items() if k != 'n'}
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); open(OUT, 'a').write('\n')
    print(len(out), 'test questions keep their help,', moved, 'of them at the new place;', os.path.getsize(OUT) // 1024, 'KB')


if __name__ == '__main__': main()
