"""Slides: every blank a student fills is an answer box.
1. a sum that ends in "=" with nothing after it gets its box ("96 ÷ 3 =" had none), filled from the slide's own answer
2. a blank at the start of a line was left as "___" beside boxes: it is a box too
3. "because" ends in a line to write on, not in a small box or in nothing
Safe to run again. --check lists what is left and changes nothing."""
import glob, html, re, sys
from fractions import Fraction
CHECK = '--check' in sys.argv
SBOX = '<span class="sbox" style="display:inline-block;width:1.5em;height:1em;border:3px solid #111;border-radius:4px;vertical-align:middle;margin:0 .12em;background:#fff"></span>'
LINE = '<span class="wline" style="display:inline-block;width:7em;height:1em;border-bottom:3px solid #111;vertical-align:baseline;margin:0 .12em"></span>'
WIDE = {'g4-numbers-to-1000000': 'False', 'g5-numbers-to-1000000': 'False', 'g5-read-and-write-numbers-to-10000000': 'False</span><br>',
        'g5-form-equations': r'^<span class="sbox"[^>]*></span> = \d+$', 'g2-compare-units-inches-feet-yards-and-centimetres': 'yard'}
STACK = ('g1-non-unit-fractions', 'g1-recognise-three-quarters')
tx = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip()


def jbox(an, st):
    if '.' in an:
        ds = [c for c in an if c.isdigit()]; at = len(an.split('.')[0].replace(',', '')); s = ''
        for i, c in enumerate(ds):
            if i: s += f'<span class="jp{" ans" if i == at else ""}"></span>'
            s += f'<span class="jd"><span class="kd ans">{c}</span></span>'
    else:
        s = ''.join(f'<span class="js" data-c="{c}"></span>' if not c.isdigit() else f'<span class="jd"><span class="kd ans">{c}</span></span>' for c in an)
    return f'<span class="jbox" data-an="{an}" style="{st}">{s}</span>'


def value(q):
    """the sum's value, or None: numbers, + − × ÷, parentheses, "a/b of n", "p% of n" """
    q = q.replace(',', '').replace('−', '-').replace('×', '*').replace('÷', '/').replace(' . ', '.')
    q = re.sub(r'(\d+)% of (\d+)', r'\1*\2/100', q); q = re.sub(r'(\d+)/(\d+) of (\d+)', r'(\1*\3/\2)', q)
    if not re.fullmatch(r'[\d\s.+*/()-]+', q): return None
    try: return eval(re.sub(r'\d+(?:\.\d+)?', lambda m: f'Fraction("{m[0]}")', q), {'Fraction': Fraction})
    except Exception: return None


def frames(x):
    return list(re.finditer(r'(<div class="(?:frame|wtxt|etxt)[^"]*"[^>]*>)(.*?)(</div>)', x, re.S))


def fix(t, slug, log):
    style = re.search(r'class="jbox"[^>]*style="(--js:[^"]*)"', t); style = style[1] if style else '--js:clamp(70px, 1.5em, 140px)'

    def section(m):
        x = m[0]; a = re.search(r'<div class="answer[^>]*>(.*?)</div>', x, re.S)
        ans = re.sub(r'^Answers?:\s*', '', tx(re.sub(r'<span class="sfrac"><span class="fn">(\d+)</span><span class="fd">(\d+)</span></span>', r'\1/\2 ', a[1]))) if a else ''
        ans = re.sub(r'(\d) \. (\d)', r'\1.\2', ans)
        cells = ans.split(' | ')

        def frame(f):
            b = f[2]; b0 = b; cls = f[1]
            # 1. a sum with no box anywhere after its "="
            if not re.search(r'jbox|sbox|_{2,}|<svg|class="w', b) and 'spick' not in b and 'sch"' not in b:
                parts = re.split(r'(<br\s*/?>)', b)
                sums = [i for i, p in enumerate(parts) if re.search(r'=\s*$', tx(p))]
                if sums and sums[-1] == len(parts) - 1:
                    for i in sums:
                        q = tx(re.sub(r'<span class="sfrac"><span class="fn">(\d+)</span><span class="fd">(\d+)</span></span>', r'\1/\2 ', parts[i]))[:-1].strip()
                        q = re.sub(r'\s*\.\s*(?=\d)', '.', q); v = value(q); bx = None
                        nums = re.findall(r'\d[\d,]*(?:\.\d+)?', ans)
                        rem = re.search(r'(\d+) r (\d+)', ans)
                        if v is not None:
                            hit = [n for n in nums if Fraction(n.replace(',', '')) == v]
                            if hit: bx = jbox(hit[0], style)
                            elif v.denominator > 1 and rem and int(rem[1]) == v.numerator // v.denominator: bx = jbox(rem[1], style) + ' r ' + jbox(rem[2], style)
                            elif '/' in q: bx = None
                        else:
                            u = re.fullmatch(r'(\d[\d,.]*) ?([a-z]+)', ans)
                            if u and re.search(r'\b' + u[2] + r'\b', q): bx = jbox(u[1], style) + ' ' + u[2]
                        if bx: parts[i] = re.sub(r'\s*$', ' ', parts[i]) + bx
                        else: log.append(('no box', slug, q, ans[:60]))
                    b = ''.join(parts)
            # 2. a blank left as a line ("___ □" for one fraction: numerator and denominator boxes with a bar)
            if slug in STACK and re.fullmatch(r'___ <span class="sbox"[^>]*></span>', b.strip()):
                b = f'<span class="sfrac"><span class="fn">{SBOX}</span><span class="fd">{SBOX}</span></span>'
            b = re.sub(r'(?<![_\w])_{3,4}(?!_)', SBOX, b)
            # a box for words or for an expression ("False: 403,210", "2n + 5 = 19", "centimeter") is wide
            if slug in WIDE: b = re.sub(r'(class="sbox" style="display:inline-block;width:)1\.5em', r'\g<1>4em', b) if re.search(WIDE[slug], b) else b
            # 3. a place to write the reason
            b = re.sub(r'([Bb]ecause\s*)(?:<span class="sbox"[^>]*></span>)', lambda m: m[1].rstrip() + ' ' + LINE, b)
            b = re.sub(r'([Bb]ecause)\s*(?:\.\.\.|…)?\s*(?=$|<br)', lambda m: m[1] + ' ' + LINE, b)
            if b != b0: log.append(('fixed', slug, tx(b0)[:60], tx(re.sub(r'<span class="(?:sbox|jbox|wline)"[^>]*>', ' [] ', b))[:60]))
            return cls + b + f[3]
        return re.sub(r'(<div class="(?:frame|wtxt|etxt)[^"]*"[^>]*>)(.*?)(</div>)', frame, x, flags=re.S)
    return re.sub(r'<section data-sec="(?!Learn|Title|Where)[^"]*".*?</section>', section, t, flags=re.S)


if __name__ == '__main__':
    log = []; n = 0
    for p in sorted(glob.glob('lessons/*/index.html')):
        t = open(p, newline='').read(); u = fix(t, p.split('/')[1], log)
        if u != t:
            n += 1
            if not CHECK: open(p, 'w', newline='').write(u)
    fx = [x for x in log if x[0] == 'fixed']
    print(f'{n} lessons, {len(fx)} lines {"to fix" if CHECK else "fixed"}; {len(log) - len(fx)} sums left with no box')
    if '-v' in sys.argv:
        for x in log: print(*x, sep=' | ')
