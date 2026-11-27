#!/usr/bin/env python3
"""Build shared/data/*.js for the player redesign mockups from REAL lesson files.

Copies the slide HTML, the student sheet HTML (pages, with its CSS minus the embedded fonts), the sheet PDF (as page
images) and the Guide D wording of a few problems of two real lessons:
  G2 Hundreds (place value, hundreds) and G4 Equivalent fractions and decimals (tenths).
Best tools and the support-card tools per problem are the mockup's own picks (the real data is still being assigned).

The data is written as several small, line-broken files (each under ~50 KB, no line much over 200 characters) so
that every file can be read and reviewed: shared/data/tools.js (tools, slide CSS and the loader), then
<lesson>-1.js, <lesson>-2.js ... Long strings (slide and sheet HTML, CSS) are stored as lists of short pieces that
the loader joins back exactly. The <script> tags between <!-- data --> and <!-- /data --> in every page are
rewritten to match the files written.

Run from anywhere:  python3 lessons/_kit/handoff/fable/mockups/build_content.py
Needs pdftoppm (poppler) for the PDF page images.
"""
import html
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LESSONS = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SHARED = os.path.join(HERE, 'shared')

# tools the mockup implements (k), tools that exist in the real player but are only placeholders here (built),
# and planned tools (coming soon chips).
# place: where the tool works best. A+ opens it there; the teacher changes it with ⤢ / ⤡ (remembered per tool).
#   tab     = compact or upright tools, inside the side deck
#   band    = wide tools, a full-width band across the stage under the problem
#   split   = big workspaces, a side-by-side split of the stage
#   overlay = tools used ON the picture, a see-through layer over the problem
TOOLS = {
    'base10':      {'name': 'Base-ten mat', 'icon': '▦', 'status': 'mock', 'place': 'split'},
    'decgrid':     {'name': 'Decimal grid', 'icon': '▥', 'status': 'mock', 'place': 'tab'},
    'numberline':  {'name': 'Number line', 'icon': '📏', 'status': 'mock', 'place': 'band'},
    'ruler':       {'name': 'Ruler', 'icon': '📐', 'status': 'mock', 'place': 'overlay'},
    'bundles':     {'name': 'Bundles', 'icon': '🥢', 'status': 'built', 'place': 'tab'},
    'pvchart':     {'name': 'Place value chart', 'icon': '🔢', 'status': 'built', 'place': 'tab'},
    'fractionbar': {'name': 'Fraction bar', 'icon': '▤', 'status': 'built', 'place': 'band'},
    'tenframe':    {'name': 'Ten frame', 'icon': '⬚', 'status': 'built', 'place': 'tab'},
    'barmodel':    {'name': 'Bar model', 'icon': '▭', 'status': 'built', 'place': 'band'},
    'clock':       {'name': 'Clock', 'icon': '🕒', 'status': 'built', 'place': 'tab'},
    'money':       {'name': 'Money', 'icon': '🪙', 'status': 'built', 'place': 'split'},
    'shapes2d':    {'name': '2D shapes', 'icon': '⬠', 'status': 'built', 'place': 'tab'},
    'storymat':    {'name': 'Story mat', 'icon': '🧺', 'status': 'planned', 'place': 'split'},
    'fractionstrips': {'name': 'Fraction strips', 'icon': '▦', 'status': 'planned', 'place': 'band'},
    'deccounters': {'name': 'Decimal counters', 'icon': '⚪', 'status': 'planned', 'place': 'tab'},
    'hundredbags': {'name': 'Bags of 100', 'icon': '👜', 'status': 'planned', 'place': 'split'},
}

NL100 = {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'jumps': [[0, 100], [100, 200], [200, 300], [300, 400], [400, 500]]}

LESSON_SPECS = [
    {
        'dir': 'g2-hundreds', 'key': 'g2',
        'problems': [
            # (slide index, sheet data-q keys, label, best tools, support tools [concrete, visual])
            (1, ['warm-0', 'warm-1', 'warm-2', 'warm-3'], 'Warm-up',
             [{'k': 'shapes2d', 'cfg': 'pentagon'}, {'k': 'money', 'cfg': '25, 10, 5, 1 dh'}, {'k': 'clock', 'cfg': 'half past 7'}],
             [{'k': 'money', 'cfg': 'real coins'}, {'k': 'barmodel', 'cfg': '26 = ? + 9'}]),
            (3, ['pre-0', 'pre-1', 'pre-2'], 'Check',
             [{'k': 'bundles', 'cfg': '4 tens'}, {'k': 'numberline', 'from': 0, 'to': 200, 'step': 10, 'jumps': [[90, 100]]}, {'k': 'base10', 'h': 0, 't': 4, 'o': 0}],
             [{'k': 'base10', 'h': 0, 't': 4, 'o': 0, 'mode': 'bundles'}, {'k': 'numberline', 'from': 0, 'to': 200, 'step': 10, 'jumps': [[90, 100]]}]),
            (6, ['ido-0'], 'I Do 1',
             [{'k': 'base10', 'h': 5, 't': 0, 'o': 0}, dict(NL100), {'k': 'hundredbags', 'cfg': '5 bags of 100'}],
             [{'k': 'base10', 'h': 5, 't': 0, 'o': 0, 'mode': 'bundles'}, dict(NL100)]),
            (7, ['ido-1'], 'I Do 2',
             [{'k': 'base10', 'h': 2, 't': 0, 'o': 0, 'hint': 'Break each hundred into 10 tens'}, {'k': 'bundles', 'cfg': '20 tens'}, {'k': 'pvchart', 'cfg': '200'}],
             [{'k': 'base10', 'h': 2, 't': 0, 'o': 0, 'mode': 'bundles'}, {'k': 'pvchart', 'cfg': '200'}]),
            (8, ['wedo-0'], 'We Do 1',
             [{'k': 'base10', 'h': 0, 't': 10, 'o': 0, 'hint': 'Make 1 hundred from 10 tens'}, {'k': 'bundles', 'cfg': '10 tens and 9 tens'}],
             [{'k': 'base10', 'h': 0, 't': 10, 'o': 0, 'mode': 'bundles'}, {'k': 'bundles', 'cfg': '9 tens'}]),
            (9, ['wedo-1'], 'We Do 2',
             [{'k': 'numberline', 'from': 0, 'to': 700, 'step': 100, 'jumps': [[100, 200], [200, 300], [300, 400], [400, 500], [500, 600]]}, {'k': 'base10', 'h': 1, 't': 0, 'o': 0}],
             [{'k': 'base10', 'h': 1, 't': 0, 'o': 0}, {'k': 'numberline', 'from': 0, 'to': 700, 'step': 100, 'jumps': [[100, 200], [200, 300]]}]),
            (10, ['wedo-2'], 'We Do 3',
             [{'k': 'base10', 'h': 4, 't': 0, 'o': 0}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'jumps': [[0, 100], [100, 200], [200, 300], [300, 400]]}, {'k': 'storymat', 'cfg': '4 boxes of 100 pencils'}],
             [{'k': 'base10', 'h': 4, 't': 0, 'o': 0, 'mode': 'bundles'}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'jumps': [[0, 100], [100, 200], [200, 300], [300, 400]]}]),
            (11, ['wedo-3'], 'We Do 4',
             [{'k': 'base10', 'h': 5, 't': 0, 'o': 0, 'hint': 'Add 2 more hundreds'}, {'k': 'barmodel', 'cfg': '500 + 200'}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'jumps': [[500, 600], [600, 700]]}],
             [{'k': 'base10', 'h': 5, 't': 0, 'o': 0, 'mode': 'bundles'}, {'k': 'barmodel', 'cfg': '500 + 200'}]),
            (12, ['youdo-0', 'youdo-3', 'youdo-7'], 'You Do',
             [{'k': 'base10', 'h': 4, 't': 0, 'o': 0, 'hint': 'How many more to make 700?'}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'jumps': [[400, 500], [500, 600], [600, 700]]}],
             [{'k': 'base10', 'h': 1, 't': 0, 'o': 0, 'mode': 'bundles'}, {'k': 'barmodel', 'cfg': '700 = 400 + ?'}]),
            (14, ['exit-0'], 'Exit',
             [{'k': 'base10', 'h': 6, 't': 0, 'o': 0}, {'k': 'pvchart', 'cfg': '600'}],
             [{'k': 'base10', 'h': 1, 't': 0, 'o': 0, 'mode': 'bundles'}, {'k': 'pvchart', 'cfg': '600'}]),
        ],
    },
    {
        'dir': 'g4-equivalent-fractions-and-decimals-tenths', 'key': 'g4',
        'problems': [
            (6, ['ido-0'], 'I Do 1',
             [{'k': 'decgrid', 'value': 0.7, 'unit': 'tenths'}, {'k': 'numberline', 'from': 0, 'to': 1, 'step': 0.1, 'dec': 1, 'marks': [0.7]}, {'k': 'fractionbar', 'cfg': '7 tenths'}],
             [{'k': 'fractionstrips', 'cfg': 'strip folded in 10'}, {'k': 'numberline', 'from': 0, 'to': 1, 'step': 0.1, 'dec': 1, 'marks': [0.7]}]),
            (8, ['wedo-0'], 'We Do 1',
             [{'k': 'decgrid', 'value': 0.3, 'unit': 'tenths'}, {'k': 'tenframe', 'cfg': '3 of 10'}, {'k': 'deccounters', 'cfg': '3 tenths'}],
             [{'k': 'tenframe', 'cfg': '3 counters'}, {'k': 'decgrid', 'value': 0.3, 'unit': 'tenths'}]),
            (9, ['wedo-1'], 'We Do 2',
             [{'k': 'decgrid', 'value': 0, 'unit': 'tenths', 'target': 0.6}, {'k': 'numberline', 'from': 0, 'to': 1, 'step': 0.1, 'dec': 1, 'marks': [0.6]}],
             [{'k': 'fractionstrips', 'cfg': 'strip in 10'}, {'k': 'decgrid', 'value': 0, 'unit': 'tenths', 'target': 0.6}]),
        ],
    },
]


def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def parse_guide(g):
    """Guide D html of one problem -> fields."""
    out = {}
    main, _, sup = g.partition('<details class="gsupport">')
    for h, body in re.findall(r'<h4>(.*?)</h4>(.*?)(?=<h4>|$)', main, re.S):
        key = {'Introduce': 'intro', 'Teaching point': 'point', 'How to do it': 'steps', 'Teacher words': 'say',
               'Students say': 'students', 'ELL access': 'ell', 'Tier 2 access': 'tier2', 'Watch for': 'watch'}.get(h.strip())
        if not key:
            continue
        if key == 'steps':
            items = re.findall(r'<li>(.*?)</li>', body, re.S)
            if not items:  # "1. Count all parts: 10. 2. Count shaded: 7. ..." -> split on the running numbers only
                t, items, n, pos = ' ' + strip_tags(body), [], 1, 0
                cuts = []
                while True:
                    j = t.find(' %d. ' % n, pos)
                    if j < 0:
                        break
                    cuts.append(j)
                    pos, n = j + 1, n + 1
                for a, b in zip(cuts, cuts[1:] + [len(t)]):
                    items.append(re.sub(r'^\s*\d+\.\s+', '', t[a:b]).strip())
            out[key] = [strip_tags(x) for x in items]
        else:
            out[key] = strip_tags(body)
    if sup:
        conc = re.search(r'<h5>Concrete[^<]*</h5>(.*?)(?=<h5>|$)', sup, re.S)
        vis = re.search(r'<h5>Visual</h5>(.*?)(?=<h5>|$)', sup, re.S)
        out['concrete'] = [strip_tags(x) for x in re.findall(r'<li>(.*?)</li>', conc.group(1), re.S)] if conc else []
        out['visual'] = [strip_tags(x) for x in re.findall(r'<li>(.*?)</li>', vis.group(1), re.S)] if vis else []
    if 'steps' not in out:  # warm-up guides use per-box "gq" blocks
        out['steps'] = [strip_tags(x) for x in re.findall(r'<div class="gqh">(.*?)</div>', g)]
    return out


def tool_spec(t):
    """A Guide D tool (data-tools) -> the mockup's tool spec, or None."""
    k = t.get('k')
    if k == 'shapes2d':
        return {'k': 'shapes2d', 'cfg': t.get('shape', '')}
    if k == 'coins':
        return {'k': 'money', 'cfg': ', '.join(str(c) for c in t.get('coins', [])) + ' dh'}
    if k == 'clock':
        return {'k': 'clock', 'cfg': t.get('time', '')}
    if k == 'bundles':
        return {'k': 'bundles', 'cfg': '%s tens' % t.get('tens', 0)}
    if k == 'numberline':
        return {'k': 'numberline', 'from': t['from'], 'to': t['to'], 'step': t['step'], 'jumps': [j[:2] for j in t.get('jumps', [])]}
    if k == 'pvchart':
        return {'k': 'pvchart', 'cfg': str(t.get('digits', ''))}
    if k in ('base10', 'blocks'):
        return {'k': 'base10', 'h': t.get('hundreds', 0), 't': t.get('tens', 0), 'o': t.get('ones', 0)}
    return {'k': k, 'cfg': ''} if k in TOOLS else None


def gtools(block):
    """The tool lists of one Guide D block: (best, support)."""
    lists = [json.loads(html.unescape(x)) for x in re.findall(r'data-tools="([^"]*)"', block)]
    conv = [[x for x in (tool_spec(t) for t in L) if x] for L in lists]
    return (conv[0] if conv else []), (conv[-1] if len(conv) > 1 else [])


def cell_guides(g):
    """A slide's guide with one block per box (warm-up, Check, You Do): the guide, best and support tools of each."""
    out = []
    for block in re.findall(r'<div class="gq">(.*?)(?=<div class="gq">|$)', g, re.S):
        best, sup = gtools(block)
        out.append({'guide': parse_guide(block), 'best': best, 'support': sup})
    return out


def scope_css(css):
    """The sheet's CSS: drop the embedded fonts (the page loads Andika and Lexend) and the screen page style,
    and point 'body' rules at the wrapper div."""
    css = re.sub(r'@font-face\s*\{[^}]*\}', '', css)
    css = re.sub(r'(^|[\s,}>])body(?=[\s.{>:,])', r'\1.sheetbody', css)
    return css


def build_lesson(spec):
    d = os.path.join(LESSONS, spec['dir'])
    idx = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
    L = json.loads(re.search(r'window.LESSON = (\{.*?\});\s*</script>', idx, re.S).group(1))
    secs = re.findall(r'<section data-sec="([^"]*)">(.*?)</section>', idx, re.S)

    sheet = open(os.path.join(d, 'sheet.html'), encoding='utf-8').read()
    styles = re.findall(r'<style>(.*?)</style>', sheet, re.S)
    css = scope_css(styles[0])  # styles[1] is the screen page look; the mockup lays pages out itself
    bodycls = re.search(r'<body class="([^"]*)"', sheet).group(1)
    body = re.search(r'<body[^>]*>(.*?)<script', sheet, re.S).group(1)

    # PDF pages -> jpg
    pdfdir = os.path.join(SHARED, 'pdf')
    os.makedirs(pdfdir, exist_ok=True)
    prefix = os.path.join(pdfdir, spec['key'])
    subprocess.run(['pdftoppm', '-jpeg', '-jpegopt', 'quality=82', '-r', '144',
                    os.path.join(d, 'sheet.pdf'), prefix], check=True)
    pages = sorted(f for f in os.listdir(pdfdir) if f.startswith(spec['key'] + '-'))

    probs = []
    for si, qkeys, label, best, support in spec['problems']:
        part, shtml = secs[si]
        ans = re.search(r'<div class="answer" hidden>(.*?)</div>', shtml, re.S)
        g = parse_guide(L['guideSlides'][si])
        notes = L['notes'][si]
        # a slide with several problems (warm-up boxes, Check, You Do list): each box is a cell the camera can focus,
        # matched in order to the sheet's data-q keys
        badges = [strip_tags(b) for b in re.findall(r'class="(?:wcell|acell|ccell|ecell)"[^>]*>\s*<b class="badge">(.*?)</b>', shtml)]
        if 'class="ylist"' in shtml:
            ylist = shtml.split('class="ylist"', 1)[1].split('</ol>', 1)[0]
            badges = [strip_tags(b) for b in re.findall(r'<li><b class="badge">(.*?)</b>', ylist)]
        cells = [{'label': '%s %s' % (label, b), 'q': qkeys[i] if i < len(qkeys) else None} for i, b in enumerate(badges)] if len(badges) > 1 else []
        # each box has its own teacher wording and tools in Guide D: the Guide follows the focused box
        for c, cg in zip(cells, cell_guides(L['guideSlides'][si])):
            c['guide'] = cg['guide']
            c['best'] = cg['best'] or best
            c['support'] = (cg['support'] + [x for x in support if x['k'] not in [y['k'] for y in cg['support']]])[:2]
        probs.append({
            'label': label, 'part': part, 'q': qkeys, 'slideNo': si + 1, 'cells': cells,
            'slide': shtml, 'answer': ans.group(1) if ans else '',
            'intro': L['guideIntros'][si] or g.get('intro', ''),
            'guide': g, 'notes': notes,
            'best': best, 'support': support,
        })
    return {
        'id': L['id'], 'key': spec['key'], 'title': L['title'], 'grade': L['gradeName'],
        'ican': re.sub(r'^I can:?\s*', '', strip_tags(re.search(r'<div class="ican">(.*?)</div>', idx).group(1))),
        'keyWords': L.get('keyWords', []),
        'sheetCss': css, 'sheetBodyClass': bodycls, 'sheetHtml': body,
        'pdfPages': ['shared/pdf/' + p for p in pages],
        'problems': probs,
    }


def slide_css():
    css = open(os.path.join(LESSONS, 'player', 'player.css'), encoding='utf-8').read().splitlines()
    start = next(i for i, l in enumerate(css) if 'slide content ----------' in l)
    end = next(i for i, l in enumerate(css) if 'toolbar ----------' in l)
    return '\n'.join(css[start:end])


BUDGET = 48 * 1024   # bytes per data file
PIECE = 160          # target length of one piece of a long string
DATA = os.path.join(SHARED, 'data')
PAGES = ['a.html', 'a2.html', 'b.html', 'c.html']
HEAD = '/* generated by build_content.py from real lesson files: do not edit by hand */\n'


def pieces(s):
    """Cut a long string into short pieces (preferably after a newline or a '>') that join back to exactly s."""
    out, i = [], 0
    while i < len(s):
        if len(s) - i <= PIECE * 1.25:
            out.append(s[i:])
            break
        j = -1
        for ch in ('\n', '>', ' ', ';', ','):
            j = s.rfind(ch, i + PIECE // 2, i + PIECE)
            if j >= 0:
                break
        j = j + 1 if j >= 0 else i + PIECE
        out.append(s[i:j])
        i = j
    return out


def lined(v):
    """Replace every long string inside v by {"$join": [pieces]}."""
    if isinstance(v, str):
        return {'$join': pieces(v)} if len(v) > PIECE * 1.25 else v
    if isinstance(v, list):
        return [lined(x) for x in v]
    if isinstance(v, dict):
        return {k: lined(x) for k, x in v.items()}
    return v


def js(v):
    return json.dumps(v, ensure_ascii=False, indent=1)


LOADER = """/* Loader: the lesson files call MOCK_ADD(lessonKey, field, value).
   field null = the lesson's base record; 'problems' = append one problem; any other field = append a piece of a string. */
(function () {
  var D = window.MOCK_DATA;
  function join(v) {
    if (Array.isArray(v)) return v.map(join);
    if (v && typeof v === 'object') {
      if (Array.isArray(v.$join)) return v.$join.join('');
      var o = {};
      Object.keys(v).forEach(function (k) { o[k] = join(v[k]); });
      return o;
    }
    return v;
  }
  D.tools = join(D.tools);
  D.slideCss = join(D.slideCss);
  window.MOCK_ADD = function (key, field, value) {
    var L = D.lessons.filter(function (x) { return x.key === key; })[0];
    if (field === null) { L = join(value); L.problems = []; L.sheetCss = ''; L.sheetHtml = ''; D.lessons.push(L); return; }
    if (field === 'problems') L.problems.push(join(value));
    else L[field] += join(value);
  };
})();
"""


def write_data(data):
    os.makedirs(DATA, exist_ok=True)
    for f in os.listdir(DATA):
        if f.endswith('.js'):
            os.remove(os.path.join(DATA, f))
    files = []
    tools = {'tools': lined(data['tools']), 'slideCss': lined(data['slideCss']), 'lessons': []}
    with open(os.path.join(DATA, 'tools.js'), 'w', encoding='utf-8') as f:
        f.write(HEAD + 'window.MOCK_DATA = ' + js(tools) + ';\n' + LOADER)
    files.append('tools.js')
    for L in data['lessons']:
        key = js(L['key'])
        base = {k: v for k, v in L.items() if k not in ('problems', 'sheetCss', 'sheetHtml')}
        calls = ['MOCK_ADD(%s, null, %s);\n' % (key, js(lined(base)))]
        calls += ['MOCK_ADD(%s, "problems", %s);\n' % (key, js(lined(p))) for p in L['problems']]
        for field in ('sheetCss', 'sheetHtml'):
            ps = pieces(L[field])
            while ps:  # a long string runs over several calls: each appends a slice of its pieces
                take, size = [], 0
                while ps and size < BUDGET // 3:
                    size += len(ps[0].encode('utf-8')) + 4
                    take.append(ps.pop(0))
                calls.append('MOCK_ADD(%s, %s, {"$join": %s});\n' % (key, js(field), js(take)))
        chunk, num = '', 1
        for c in calls + [None]:
            if chunk and (c is None or len((chunk + c).encode('utf-8')) > BUDGET):
                name = '%s-%d.js' % (L['key'], num)
                with open(os.path.join(DATA, name), 'w', encoding='utf-8') as f:
                    f.write(HEAD + chunk)
                files.append(name)
                chunk, num = '', num + 1
            if c is not None:
                chunk += c
    return files


def update_pages(files):
    tags = '\n'.join('<script src="shared/data/%s"></script>' % f for f in files)
    for page in PAGES:
        p = os.path.join(HERE, page)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if '<!-- data -->' not in s:
            raise SystemExit('%s has no <!-- data --> ... <!-- /data --> block' % page)
        s2 = re.sub(r'<!-- data -->.*?<!-- /data -->', lambda m: '<!-- data -->\n' + tags + '\n<!-- /data -->', s, flags=re.S)
        if s2 != s:
            with open(p, 'w', encoding='utf-8') as f:
                f.write(s2)


def main():
    data = {'tools': TOOLS, 'slideCss': slide_css(), 'lessons': [build_lesson(s) for s in LESSON_SPECS]}
    files = write_data(data)
    update_pages(files)
    old = os.path.join(SHARED, 'content.js')  # the old one-file build
    if os.path.exists(old):
        os.remove(old)
    for f in files:
        p = os.path.join(DATA, f)
        with open(p, encoding='utf-8') as fh:
            longest = max(len(line) for line in fh)
        print('wrote shared/data/%s  %d bytes, longest line %d' % (f, os.path.getsize(p), longest))


if __name__ == '__main__':
    main()
