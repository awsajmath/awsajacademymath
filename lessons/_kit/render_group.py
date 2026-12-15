#!/usr/bin/env python3
"""Group view: one printable page per lesson for the adult leading ONE group (HANDOFF_STREAMS 4.4).

    cd lessons/_kit && python3 render_group.py            # every built lesson folder gets lessons/<slug>/group.html
    cd lessons/_kit && python3 render_group.py G5_Divide  # only lessons whose id starts with this

Light: reads lessons.py only and writes group.html next to the lesson's index.html. It never re-renders slides or
sheets. The same view works for a teacher or an instructional assistant: the group's level, the small step, the model,
the key questions, the exit ticket and a short script. Large on screen (Promethean board), one page when printed.

RETIRED (Tim, 12 Dec): the Short lesson in the player (lessons/player/short.js) replaces the Group view. Old links keep
working: every lessons/<slug>/group.html is now a tiny page that opens the lesson's Short lesson (index.html#short, the
address's ?pw= kept). Run this script to write them; the old page builder (page()) is kept below for reference only.
    cd lessons/_kit && python3 render_group.py            # every lesson folder with an index.html
"""
import html, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
LESSONS_DIR = os.path.dirname(KIT)
os.chdir(KIT)
sys.path.insert(0, KIT)
try:
    import lessons                       # only the retired page builder needs these
    from render_site import slug
except Exception:                        # pragma: no cover
    lessons = slug = None

GID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}


def text(h):
    t = re.sub(r'<(?![A-Za-z/!?])', '&lt;', h or '')    # a "<" sign ("Circle <, > or =.") is text, not a tag to strip
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(re.sub(r'\s+', ' ', t)).strip()
    return t.replace('—', ', ').replace(' ,', ',')


def sections(h):
    """'<h4>A</h4>..<h4>B</h4>..' -> {A: text}."""
    out = {}
    parts = re.split(r'<h4>(.*?)</h4>', h or '')
    for i in range(1, len(parts) - 1, 2):
        out[text(parts[i])] = parts[i + 1]
    return out


def clip(t, n):
    if len(t) <= n: return t
    cut = t[:n].rsplit('. ', 1)[0]
    return (cut if len(cut) > n // 2 else t[:n].rsplit(' ', 1)[0]) + ('.' if not cut.endswith('.') else '')


def svg(s, cls):
    if not s: return ''
    s = re.sub(r'<i class="gspace"[^>]*></i>', '', s)            # the sheet's writing-space spacers
    s = re.sub(r'^(\s*<svg)\s+style="min-height:[^"]*"', r'\1', s)  # and its min-height on the picture
    s = re.sub(r'\s(width|height)="[^"]*"', '', s, count=2)   # scale with CSS
    return f'<div class="{cls}">{s}</div>'


def item(x, n):
    a = x.get('a')
    a = text(a) if isinstance(a, str) else ', '.join(text(str(v)) for v in a) if isinstance(a, (list, tuple)) else ''
    return (f'<li><span class="n">{n}</span><div><p>{html.escape(text(x.get("prompt")))}</p>{svg(x.get("svg"), "pic")}'
            f'{f"<p class=a>Answer: <b>{html.escape(a)}</b></p>" if a else ""}</div></li>')


PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Group view · {title}</title>
<style>
@font-face{{font-family:Lexend;src:url(../player/fonts/lexend-400.woff) format("woff");font-weight:400}}
@font-face{{font-family:Lexend;src:url(../player/fonts/lexend-700.woff) format("woff");font-weight:700}}
@font-face{{font-family:Andika;src:url(../player/fonts/andika-400.woff) format("woff");font-weight:400}}
:root{{--ink:#1A1614;--ink2:#5A524A;--line:#D9D0C2;--bg:#FBF7EF;--paper:#fff;--hi:#FFF4DC}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:20px/1.4 Lexend,system-ui,sans-serif}}
main{{max-width:1500px;margin:0 auto;padding:18px 24px 30px}}
header{{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 18px;border-bottom:3px solid var(--ink);padding-bottom:8px;margin-bottom:12px}}
h1{{font-size:34px;margin:0}} .lv{{font-size:22px;font-weight:700;background:var(--ink);color:#FBF7EF;border-radius:10px;padding:2px 12px}}
.meta{{color:var(--ink2);font-size:17px;width:100%}} .ican{{font-size:22px;font-weight:700;width:100%;margin:2px 0 0}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
section{{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:10px 14px}}
h2{{font-size:22px;margin:0 0 6px}} p{{margin:4px 0}}
.model{{display:flex;gap:14px;align-items:flex-start}} .model .pic{{flex:0 0 34%}} .pic>svg{{display:block;width:100%;height:240px}}
.rule{{font-weight:700;background:var(--hi);border-radius:8px;padding:4px 8px}} .voc b{{font-weight:700}}
ol.q{{list-style:none;margin:0;padding:0;display:grid;gap:8px}} ol.q li{{display:flex;gap:10px}} ol.q .n{{font-weight:700;min-width:30px;width:30px;height:30px;border-radius:50%;background:#1f4e8c;color:#fff;display:grid;place-items:center;font-size:16px;flex:none;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
ol.q .pic{{max-width:420px}} ol.q .pic>svg{{height:150px}} .a{{color:#2E5D34}}
.script p{{margin:3px 0}} .script b{{display:inline-block;min-width:110px}} .time{{color:var(--ink2);font-size:17px}}
.bar{{display:flex;gap:10px;margin:0 0 10px}} .bar a,.bar button{{font:inherit;font-size:17px;min-height:48px;padding:0 16px;border-radius:12px;border:1px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;cursor:pointer}}
@media (max-width:900px){{.grid{{grid-template-columns:1fr}}}}
.prw{{position:relative;display:inline-flex}} .prm{{position:absolute;top:calc(100% + 6px);left:0;z-index:5;display:flex;flex-direction:column;gap:6px;padding:8px;min-width:300px;background:var(--paper);border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.15)}} .prm[hidden]{{display:none}}
.bar .prm a,.bar .prm button{{flex-direction:column;align-items:flex-start;justify-content:center;padding:8px 14px;text-align:left}} .prm small{{font-size:14px;color:var(--ink2)}}
.more{{margin:0 0 10px;font-size:16px;color:var(--ink2)}} .more a{{color:inherit;font-weight:600}}
.len{{display:inline-flex;border:2px solid var(--ink);border-radius:12px;overflow:hidden}} .len button{{border:0!important;border-radius:0!important;min-width:84px}} .len button[aria-pressed="true"]{{background:var(--ink)!important;color:#FBF7EF!important}}
body:not(.long) .l{{display:none}} body.long .s{{display:none}}
@media print{{
 @page{{size:A4 portrait;margin:9mm}}
 body{{background:#fff;font-size:10.5pt;line-height:1.3}} main{{padding:0;max-width:none}} .bar{{display:none}} .more{{font-size:9pt;margin:0 0 4px}} .more a{{text-decoration:none}}
 h1{{font-size:17pt}} .lv{{font-size:12pt}} .meta{{font-size:9pt}} .ican{{font-size:11.5pt}} h2{{font-size:12pt;margin-bottom:3px}}
 header{{margin-bottom:6px;padding-bottom:4px}} .grid{{gap:6px}} section{{padding:5px 8px;border-radius:8px;break-inside:avoid}}
 .grid{{grid-template-columns:1fr 1fr}} .pic>svg{{height:110px}} ol.q .pic{{float:right;margin:0 0 2px 6px;width:36%}} ol.q .pic>svg{{height:66px}} ol.q li>div{{flex:1;overflow:hidden}} ol.q{{gap:3px}} .model{{flex-direction:column;gap:4px}} .model .pic{{flex:none;width:60%}} ol.q .n{{min-width:6mm;width:6mm;height:6mm;font-size:10pt}}
 .time{{font-size:9pt}} .script b{{min-width:0}}
}}
</style>
</head>
<body>
<!-- Group view: generated by lessons/_kit/render_group.py from lessons.py. Do not hand-edit. -->
<main>
<div class="bar"><a href="index.html#slides">Open the lesson</a><span class="len" role="group" aria-label="Length"><button type="button" data-len="short" aria-pressed="true" title="One page: the first We Do questions and exit ticket, for a 12-minute rotation">Short</button><button type="button" data-len="long" aria-pressed="false" title="The whole group lesson: every We Do, You Do and exit ticket problem, with answers">Long</button></span><span class="prw"><button type="button" id="gPrint" aria-haspopup="true" aria-expanded="false">Print</button><span class="prm" id="gPrintMenu" hidden><button type="button" id="gPrintThis"><b>This group page</b><small>Short or Long, as shown</small></button><a href="index.html#print" target="_blank" rel="noreferrer"><b>Choose what to print</b><small>The sheet, supports, cards and teacher wording, from the lesson</small></a></span></span></div>
<p class="more">For more support visuals, tools and the slides, open the full lesson: <a href="index.html#slides">{title}</a>.</p>
<header><h1>{title}</h1><span class="lv">Level {level}</span><span class="meta">{wrm} · {ccss} · Group view: for the adult leading one group (teacher or instructional assistant)</span>
<p class="ican">{ican}</p></header>
<div class="grid">
<section class="script"><h2>Short script</h2>{script}
<p class="time">12-minute rotation: model 3 min · together 4 min · try 3 min · exit ticket 2 min. Whole class or longer groups: same order, more time.</p></section>
<section><h2>The model</h2><div class="model">{model_pic}<div><p class="rule">{rule}</p>{stem}{vocab}</div></div></section>
<section class="s"><h2>Key questions (do together)</h2><ol class="q">{questions}</ol></section>
<section class="s"><h2>Exit ticket</h2><ol class="q">{exit}</ol>{watch}</section>
<section class="l"><h2>We Do (do together)</h2><ol class="q">{wedo_all}</ol></section>
<section class="l"><h2>You Do (start at ★, go as far as you can)</h2><ol class="q">{youdo_all}</ol></section>
<section class="l"><h2>Exit ticket</h2><ol class="q">{exit_all}</ol>{watch}</section>
</div>
</main>
<script src="../player/fullscreen-link.js"></script>
<script>/* the full-screen link (Tim, 5 Dec): the new tab keeps Short or Long */ if (window.AwsajFullLink) AwsajFullLink.keepKeys(['awsajGroup:len']);</script>
<script>/* Short | Long (Tim, 29 Nov): Short = one page for a rotation; Long = the whole group lesson. Remembered on this device. */
(function(){{var k='awsajGroup:len';function set(v){{document.body.classList.toggle('long',v==='long');document.querySelectorAll('[data-len]').forEach(function(b){{b.setAttribute('aria-pressed',String(b.dataset.len===v));}});try{{localStorage.setItem(k,v);}}catch(e){{}}}}
var v='short';try{{v=localStorage.getItem(k)||'short';}}catch(e){{}}set(v);document.querySelectorAll('[data-len]').forEach(function(b){{b.onclick=function(){{set(b.dataset.len);}};}});}})();</script>
<script>/* Print: this group page, or the lesson's print list (sheet, supports, cards, teacher wording) */
(function(){{var b=document.getElementById('gPrint'),m=document.getElementById('gPrintMenu');function show(on){{m.hidden=!on;b.setAttribute('aria-expanded',String(on));}}
b.addEventListener('click',function(e){{e.stopPropagation();show(m.hidden);}});document.getElementById('gPrintThis').addEventListener('click',function(){{show(false);setTimeout(function(){{window.print();}},50);}});
document.addEventListener('click',function(e){{if(!e.target.closest('.prw'))show(false);}});document.addEventListener('keydown',function(e){{if(e.key==='Escape')show(false);}});}})();</script>
</body>
</html>
'''


def page(L):
    lg = sections(L.get('learn_guide'))
    g = L.get('guide') or {}

    def line(label, key, src, n=200):
        t = clip(text(src.get(key, '')), n)
        return f'<p><b>{label}</b> {html.escape(t)}</p>' if t else ''
    script = (line('Say:', 'Introduce', lg, 160) + line('Teach:', 'Teaching point', lg, 260) + line('They say:', 'Students say', lg, 140)
              + line('If stuck:', 'Tier 2-3 access', lg, 170) + line('Language:', 'ELL access', lg, 150))
    watch_t = clip(text(lg.get('Watch for', '')), 200)
    intro = L.get('intro') or {}
    vocab = intro.get('vocab') or []
    rule = text(intro.get('rule'))
    stem = text(intro.get('stem'))
    wm = re.search(r'Year (\d)|Reception', L.get('wrm') or '')
    return PAGE.format(
        title=html.escape(L['title']), level=GID.get(L['grade'], L['grade']), ican=html.escape(text(L.get('ican'))),
        wrm=html.escape(L.get('wrm') or ''), ccss=html.escape(L.get('ccss') or ''), script=script or '<p>Follow the lesson slides.</p>',
        model_pic=svg(intro.get('svg'), 'pic'), rule=html.escape(rule),
        stem=f'<p>Sentence stem: <b>{html.escape(stem)}</b></p>' if stem else '',
        vocab=('<p class="voc">' + '; '.join(f'<b>{html.escape(text(w))}</b>: {html.escape(text(d))}' for w, d in vocab[:3]) + '</p>') if vocab else '',
        questions=''.join(item(x, i + 1) for i, x in enumerate((L.get('wedo') or [])[:3])),
        exit=''.join(item(x, i + 1) for i, x in enumerate((L.get('exit') or [])[:2])),
        wedo_all=''.join(item(x, i + 1) for i, x in enumerate(L.get('wedo') or [])) or '<li>No We Do problems in this lesson.</li>',
        youdo_all=''.join(item(x, i + 1) for i, x in enumerate(L.get('youdo') or [])) or '<li>No You Do problems in this lesson.</li>',
        exit_all=''.join(item(x, i + 1) for i, x in enumerate(L.get('exit') or [])),
        watch=f'<p><b>Watch for:</b> {html.escape(watch_t)}</p>' if watch_t else '')


REDIRECT = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title} · Short lesson</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="0; url=index.html#short">
<script>location.replace('index.html' + location.search + '#short');</script>
<style>body{{font:20px Lexend,'Segoe UI',sans-serif;padding:40px;color:#1a1614}}a{{color:#1F4E8C;font-weight:700}}</style>
</head><body><p>The Group view is now the <b>Short lesson</b>. Opening it: <a href="index.html#short">{title}, Short lesson</a></p></body></html>
"""


def main():
    import glob, json
    n = 0
    for ix in sorted(glob.glob(os.path.join(LESSONS_DIR, '*', 'index.html'))):
        d = os.path.dirname(ix)
        t = open(ix, encoding='utf-8').read()
        if 'window.LESSON = ' not in t: continue
        m = re.search(r'window\.LESSON = \{"id": "[^"]*", "grade": "[^"]*", "gradeName": "[^"]*", "title": ("(?:[^"\\]|\\.)*")', t)
        title = json.loads(m.group(1)) if m else os.path.basename(d)
        with open(os.path.join(d, 'group.html'), 'w', encoding='utf-8') as f:
            f.write(REDIRECT.format(title=html.escape(title)))
        n += 1
    print(f'{n} group.html pages now open the Short lesson')


if __name__ == '__main__':
    main()
