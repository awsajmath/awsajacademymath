"""Talk first (Tim, 25 Dec: "Should every lesson have one 'Talk first' question?" Yes, every lesson). We Do 1 of every
lesson asks students to talk to a partner: the problem and its picture, two students' answers, "Who is right? Why?" and a
sentence to say. The wrong answer is a mistake students really make in that lesson. No slide is added.

tight.txt = lessons whose printed page is crowded (a smaller question there; 2 = also no line to write on, 3 = also without the problem's own answer lines).
Data: _kit/talk_first/<grade>.json  {slug: {"right": the right answer as a student says it, "wrong": the wrong one,
      "why": how the right one can be explained ("you add all 4 sides"), "oops": what the wrong one did ("adds only 2 sides"),
      "frame": true = the problem's own line stays on the slide (it is the question itself: "34 + 28 = [ ]", not only a space for the answer)}}
Names and which side is right come from the slug (names()), so they change from lesson to lesson and stay the same in every build.

    change(LESSONS)                  lessons.py calls it: p['talk'] on We Do 1
    python3 talk_first.py --sheets       writes the printed problem again too
    python3 talk_first.py [slug|grade ...]    writes it into the built pages: the slide, its notes, the Guide, guide3, sheet.html
    python3 talk_first.py --check    lists lessons with no Talk first question, or whose page has another one than the data
Safe to run again. Run ido_exit.py first (it may put another problem at We Do 1). The slide's own words and answer stay in the
page, so its Steps, tools, Class echo and Show answer work as before; the look is .talkf in player/player.css.
Afterwards, for the changed sheets: balance_rows.js <sheet>@wedo-0, fit_cells.js, reprint_text.py --remap, add_keys.py, publish.py --write.
"""
import glob, hashlib, html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
LES = os.path.dirname(B)
DATA = os.path.join(B, 'talk_first')
sys.path.insert(0, B)
GIRLS = ['Amna', 'Sara', 'Noor', 'Dana', 'Reem', 'Aisha', 'Lulwa', 'Fatima', 'Mariam', 'Hessa']
BOYS = ['Hamad', 'Ali', 'Omar', 'Saad', 'Rashid', 'Jassim', 'Majid', 'Khalid', 'Yousef', 'Talal', 'Nasser']
SAY = 'Talk to your partner about who is right and why.'


def data():
    out = {}
    for f in sorted(glob.glob(os.path.join(DATA, '*.json'))): out.update(json.load(open(f, encoding='utf-8')))
    return out


def names(slug, words=''):
    """(left name, right name, 0 or 1: which one is right); never a name that the problem itself uses"""
    h = int(hashlib.sha1(slug.encode()).hexdigest(), 16)
    pick = lambda a, k: [n for n in a if not re.search(rf'\b{n}\b', words)][k % len([n for n in a if not re.search(rf'\b{n}\b', words)])]
    two = [pick(GIRLS, h >> 8), pick(BOYS, h >> 24)]
    return (*(two if h >> 40 & 1 else two[::-1]), h & 1)


def esc(s):
    """a student's words: "<" and "&" safe, 3/4 as a stacked fraction"""
    s = H.escape(s, quote=False)
    return re.sub(r'(?<![\d/.,])(\d{1,3})/(\d{1,4})(?![\d/])', r'<span class="sfrac"><span class="fn">\1</span><span class="fd">\2</span></span>', s)


def both(slug, t, words=''):
    a, b, ok = names(slug, words); v = [t['wrong'], t['right']] if ok else [t['right'], t['wrong']]
    return [(a, v[0], ok == 0), (b, v[1], ok == 1)]


def slide_html(slug, t, words=''):
    size = lambda s: ' class="s2"' if len(s) > 44 else ' class="s1"' if len(s) > 26 else ''
    c = ''.join(f'<div class="tfc{" ok" if ok else ""}"><i>{n}</i><p{size(v)}>{esc(v)}</p></div>' for n, v, ok in both(slug, t, words))
    return ('<div class="talkf"><div class="tfq">Who is right? Why?<small>2 minutes with a partner</small></div>'
            f'<div class="tfr">{c}</div><div class="tfs"><b>Say:</b> I think <span class="tfl"></span> is right because <span class="tfl w"></span>.</div></div>')


def tight():
    """lessons whose printed page is crowded (talk_first/tight.txt): a smaller question there"""
    f = os.path.join(DATA, 'tight.txt'); return dict((l.split() + ['1'])[:2] for l in open(f, encoding='utf-8') if l.strip()) if os.path.exists(f) else {}


def paper_html(slug, t, words='', half=False, write=True):
    """the same on the printed sheet (WeasyPrint: a table, no flex). half: a problem that has half the page's width"""
    small = tight().get(slug); write = write and small != '2'; two = both(slug, t, words); lines = half and max(len(v) for _, v, _ in two) > 15
    td = lambda n, v, col: (f'<td style="width:{100 if lines else 50}%;border:.6mm solid {col};border-radius:3mm;padding:{".2mm 1mm" if small else ".8mm 1.5mm"};text-align:center;vertical-align:middle;'
                            f'font:400 {"12.5" if len(v) < 26 and not small else "11"}pt/1.25 Andika,sans-serif"><b>{n}:</b> {esc(v)}</td>')
    cells = [td(n, v, c) for (n, v, _), c in zip(two, ('#1F5FA8', '#C85A00'))]
    rows = ''.join(f'<tr>{x}</tr>' for x in cells) if lines else f'<tr>{"".join(cells)}</tr>'
    say = ('<p style="margin:1mm 0 0;font:400 12pt/1.3 Andika,sans-serif">Circle who is right.</p>' if not write else
           '<p style="margin:1mm 0 0;font:400 12pt/1.45 Andika,sans-serif">I think ____________ is right because</p>'
           '<p style="margin:0;border-bottom:.3mm solid #555;height:7mm"></p>')          # <p>: balance_rows.js measures these lines
    if small:                                                        # a crowded page: one line to write on
        say = ('<p style="margin:0;font:400 11pt/1.5 Andika,sans-serif">Circle who is right.' + (' Why?</p><p style="margin:0;border-bottom:.3mm solid #555;height:6mm"></p>' if write else '</p>'))
        return (f'<div class="tfp" style="margin:0 1.5mm .3mm"><div style="font:700 11.5pt/1.2 Andika,sans-serif">Talk first. Who is right? Why?</div>'
                f'<table style="width:100%;border-collapse:separate;border-spacing:1mm;margin:0 -1mm;table-layout:fixed">{rows}</table>{say}</div>')
    return (f'<div class="tfp" style="margin:1mm 1.5mm .3mm"><div style="font:700 13pt/1.3 Andika,sans-serif">Talk first. Who is right? Why?</div>'
            f'<table style="width:100%;border-collapse:separate;border-spacing:1.5mm;margin:0 -1.5mm;table-layout:fixed">{rows}</table>{say}</div>')


def change(lessons):
    """We Do 1 of each lesson gets its question (p['talk'], drawn by render_html.py and render_sheet2.py)"""
    D = data(); slugs = slug_ids()
    for L in lessons:
        s = slugs.get(L.get('id')); t = D.get(s)
        if t and L.get('wedo') and 'talk' not in L['wedo'][0]: L['wedo'][0] = dict(L['wedo'][0], talk=dict(t, slug=s))


def slug_ids():
    f = os.path.join(DATA, 'ids.txt')
    return dict(l.split()[::-1] for l in open(f, encoding='utf-8')) if os.path.exists(f) else {}


# ---------- the pages ----------
def parts(x):
    """(start tag, [direct children], end) of one <div>"""
    a = x.index('>') + 1; z = x.rindex('</div>'); d = 0; out = []; at = a
    for m in re.finditer(r'<(/?)([a-zA-Z]+)\b[^>]*?(/?)>', x[a:z]):
        if m[2] in ('br', 'img', 'hr', 'wbr') or m[3] == '/':
            if not d: out.append(x[a + m.start():a + m.end()])
        elif m[1]:
            d -= 1
            if not d: out.append(x[at:a + m.end()])
        else:
            if not d: at = a + m.start()
            d += 1
    return x[:a], out, x[z:]


def cell_talk(c, slug, t, words, write, alone=False):
    """a printed problem with the question in place of its answer lines (they stay when t['frame'])"""
    c = re.sub(r'<div class="tfp".*?</table>(?:<(p|div)\b[^>]*>[^<]*</\1>)+</div>', '', c, flags=re.S)
    c = re.sub(r'<div class="tfw"[^>]*></div>', '', c); a, kids, z = parts(c); half = not alone and ' full' not in re.search(r'class="([^"]*)"', a)[1]
    if not t.get('frame') or tight().get(slug) == '3':
        keep = [k for k in kids if re.match(r'<div class="(?:qh|vis|cband|cgrid|pw|mleft)\b', k)]
        if keep and (tight().get(slug) == '3' or any('class="vis"' in k or 'class="big' in k for k in keep)): kids = keep; a = a.replace('chbot ', '')
    kids = [k for k in kids if not k.startswith('<div class="gapfill"')]
    if ' mstep' in a:                                                 # words at the left, squared paper at the right: the question takes the paper's place
        kids = [k for k in kids if not k.startswith('<div class="mgrid"')]
        return a + ''.join(kids) + f'<div class="tfw" style="flex:1 1 55%;align-self:center">{paper_html(slug, t, words, True, write)}</div>' + z
    return a + ''.join(kids) + paper_html(slug, t, words, half, write) + z


def section(sec, slug, t):
    """the We Do 1 slide with its question (render_html.py draws every later build with this too)"""
    clean = re.sub(r'<div class="talkf">.*?</div></div>(?=<div class="answer|</section>)', '', sec, flags=re.S).replace(' class="tfone"', '', 1)
    words = re.sub(r'<[^>]+>', ' ', clean); q = slide_html(slug, t, words)
    new = re.sub(r'(<div class="answer(?:(?!<div class="answer).)*)?</section>$', lambda m: q + m[0], clean, count=1, flags=re.S)
    if not t.get('frame'): new = new.replace('data-sec="We Do"', 'data-sec="We Do" class="tfone"', 1)
    return new


def words_of(slug):
    """the words of the built We Do 1 slide (the names of the two students depend on them)"""
    import extra_new as XN
    s = open(os.path.join(LES, slug, 'index.html'), encoding='utf-8').read(); sec = next(m[0] for m in XN.SEC.finditer(s) if XN.bar(m[0]) == 'We Do')
    return re.sub(r'<[^>]+>', ' ', re.sub(r'<div class="talkf">.*?</span>\.</div></div>', '', sec, flags=re.S))


def right_name(slug, t, words): return next(n for n, _, ok in both(slug, t, words) if ok)


def apply(slug, t, pdf=True):
    """write one lesson's question into its built files; the changed sheet, '' (page only) or None (nothing to do)"""
    import extra_new as XN, students_say as SS
    page = os.path.join(LES, slug, 'index.html'); s = open(page, encoding='utf-8').read(); s0 = s
    ss = list(XN.SEC.finditer(s)); i = next(k for k, m in enumerate(ss) if XN.bar(m[0]) == 'We Do'); sec = ss[i][0]
    new = section(sec, slug, t); words = re.sub(r'<div class="talkf">.*?</span>\.</div></div>', '', sec, flags=re.S); words = re.sub(r'<[^>]+>', ' ', words)
    if new == sec and 'Talk first. Listen for' in s and '--sheets' not in sys.argv: return None
    s = s[:ss[i].start()] + new + s[ss[i].end():]
    two = both(slug, t, words); good = next(n for n, _, ok in two if ok); bad = next(n for n, _, ok in two if not ok)
    listen = f'Talk first. Listen for: “{good} is right because {t["why"]}.”'
    gp, gs, notes = (SS.field(s, n)[2] for n in ('guideProblems', 'guideSlides', 'notes'))
    qid = next(k for k, v in gp.items() if re.match(r'We Do 1(?!\d)', v['label'])); g = gp[qid]['html']
    k0, sec0 = SS.key(g), SS.sections(g)
    g2 = re.sub(r'(<h4>Introduce</h4><p>).*?(</p>)', lambda m: m[1] + H.escape(listen, quote=False) + m[2], g, count=1, flags=re.S)
    if gs[i]: gs[i] = gs[i].replace(g, g2, 1) if g in gs[i] else re.sub(r'(<h4>Introduce</h4><p>).*?(</p>)', lambda m: m[1] + H.escape(listen, quote=False) + m[2], gs[i], count=1, flags=re.S)
    gp[qid]['html'] = g2
    notes[i] = f'TALK FIRST (2 minutes): “{SAY}” {listen[12:]}\n' + re.sub(r'^TALK FIRST.*?\n', '', notes[i])
    for n, v in (('guideProblems', gp), ('guideSlides', gs), ('notes', notes)): s = XN.put(s, n, v)
    open(page, 'w', encoding='utf-8').write(s)
    f3 = os.path.join(LES, 'guide3', slug + '.json')
    if os.path.exists(f3):
        e = next((e for e in json.load(open(f3, encoding='utf-8'))['slides'] if e['n'] == i + 1), None)
        if e:
            r = re.sub(rf'^(?:{"|".join(GIRLS + BOYS)}): ', '', e['look_for']['right'])
            XN.set_guide3(f3, {i + 1: {'say': SAY, 'ask': e['ask'], 'right': f'{good}: {r}', 'mistake': f'{bad}: {t["oops"]}'}})
    k1 = SS.key(g2)
    for folder, name in (('students_say', 'scripts'), ('tier23', 'lines')):       # kept by the Guide's words, which changed
        f = os.path.join(B, folder, slug + '.json')
        if k1 != k0 and os.path.exists(f): XN.edit_json(f, lambda j: j[name].update({k1: j[name][k0]}) if k0 in j[name] else None)
    f = os.path.join(LES, slug, 'sheet.html')
    if not os.path.exists(f): return ''
    x = open(f, encoding='utf-8').read(); at = XN.cell_at(x, qid)
    if not at: return ''
    y = cell_talk(x[at[0]:at[1]], slug, t, words, not re.match(r'pk-|k-', slug),
                  x[:at[0]].endswith('<div class="row ">') and x[at[1]:].startswith('</div></div>'))
    if y == x[at[0]:at[1]]: return ''
    open(f, 'w', encoding='utf-8').write(x[:at[0]] + y + x[at[1]:])
    return f


def check():
    D = data(); n = 0
    for f in sorted(glob.glob(os.path.join(LES, '*', 'index.html'))):
        s = open(f, encoding='utf-8').read(); slug = os.path.basename(os.path.dirname(f))
        if 'window.LESSON' not in s: continue
        t = D.get(slug); m = re.search(r'<div class="talkf">.*?</span>\.</div></div>', s, re.S)
        if not t or not m: n += 1; print(slug, 'has no Talk first question' if not t else 'is not written yet'); continue
        if not all(f'>{esc(t[k])}</p>' in m[0] for k in ('right', 'wrong')): n += 1; print(slug, 'has another question than talk_first/')
    print(n, 'lesson(s) without their Talk first question'); return n


if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    only = [a for a in sys.argv[1:] if not a.startswith('-')]; pages, done = [], 0
    for slug, t in data().items():
        if only and slug not in only and slug.split('-')[0] not in only: continue
        try: r = apply(slug, t)
        except Exception as e: print('NOT DONE', slug, type(e).__name__, e, flush=True); continue
        if r is not None: done += 1
        if r: pages.append(r)
    print(done, 'lessons written,', len(pages), 'sheets changed')
    if pages: open('/tmp/talk_first_pages.txt', 'a').write('\n'.join(pages) + '\n')
