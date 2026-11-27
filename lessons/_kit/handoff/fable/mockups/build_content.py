#!/usr/bin/env python3
"""Build shared/content.js for the player redesign mockups from REAL lesson files.

Copies the slide HTML, the student sheet HTML (pages, with its CSS minus the embedded fonts), the sheet PDF (as page
images) and the Guide D wording of a few problems of two real lessons:
  G2 Hundreds (place value, hundreds) and G4 Equivalent fractions and decimals (tenths).
Best tools and the support-card tools per problem are the mockup's own picks (the real data is still being assigned).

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
# and planned tools (coming soon chips)
TOOLS = {
    'base10':      {'name': 'Base-ten mat', 'icon': '▦', 'status': 'mock'},
    'decgrid':     {'name': 'Decimal grid', 'icon': '▥', 'status': 'mock'},
    'numberline':  {'name': 'Number line', 'icon': '📏', 'status': 'mock'},
    'bundles':     {'name': 'Bundles', 'icon': '🥢', 'status': 'built'},
    'pvchart':     {'name': 'Place value chart', 'icon': '🔢', 'status': 'built'},
    'fractionbar': {'name': 'Fraction bar', 'icon': '▤', 'status': 'built'},
    'tenframe':    {'name': 'Ten frame', 'icon': '⬚', 'status': 'built'},
    'barmodel':    {'name': 'Bar model', 'icon': '▭', 'status': 'built'},
    'clock':       {'name': 'Clock', 'icon': '🕒', 'status': 'built'},
    'money':       {'name': 'Money', 'icon': '🪙', 'status': 'built'},
    'shapes2d':    {'name': '2D shapes', 'icon': '⬠', 'status': 'built'},
    'storymat':    {'name': 'Story mat', 'icon': '🧺', 'status': 'planned'},
    'fractionstrips': {'name': 'Fraction strips', 'icon': '▦', 'status': 'planned'},
    'deccounters': {'name': 'Decimal counters', 'icon': '⚪', 'status': 'planned'},
    'hundredbags': {'name': 'Bags of 100', 'icon': '👜', 'status': 'planned'},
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
        probs.append({
            'label': label, 'part': part, 'q': qkeys,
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


def main():
    data = {'tools': TOOLS, 'slideCss': slide_css(), 'lessons': [build_lesson(s) for s in LESSON_SPECS]}
    with open(os.path.join(SHARED, 'content.js'), 'w', encoding='utf-8') as f:
        f.write('/* generated by build_content.py from real lesson files: do not edit by hand */\n')
        f.write('window.MOCK_DATA = ' + json.dumps(data, ensure_ascii=False) + ';\n')
    print('wrote', os.path.join(SHARED, 'content.js'), os.path.getsize(os.path.join(SHARED, 'content.js')))


if __name__ == '__main__':
    main()
