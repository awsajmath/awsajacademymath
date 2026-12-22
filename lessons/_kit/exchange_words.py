"""K to G3 guide lines say "exchange", not "swap", when a value is exchanged (10 ones for 1 ten, 100 dh for QR 1).

It changes the teacher lines in lessons/<slug>/index.html. It leaves:
  - the Concrete and Visual lists of the Concrete/visual cards (card_text_k3.py owns them, and matches them by their old text),
  - "swap" that means change places (partners, digits, factors, clock hands, the order of the parts),
  - the vocabulary line that explains the word ("exchange = swap 10 ones for 1 ten") and gestures that act it out.
Safe to run again; run it after a re-render.

    python3 lessons/_kit/exchange_words.py [slug ...]          write the changes
    python3 lessons/_kit/exchange_words.py --check [slug ...]  list what it would change (exit 1 if any)
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CARD = re.compile(r'<h5>(?:Concrete \(hands-on\)|Visual)</h5>(?:<ol>.*?</ol>|<p>.*?</p>)', re.S)
UNIT = (r'(?:rods?|cubes?|tens?|ones?|hundreds?|thousands?|tenths?|hundredths?|flats?|blocks?|counters?|notes?|coins?|weights?|'
        r'dirhams?|(?:QR|dh)\b[ \d,]*|\d[\d,]* (?:dh|g|m|cm|mL|kg)\b)')
QTY = r'(?:(?:all|each|every|the|a|an|one|some|real|full|play|same|ten|two|both|of|\d[\d,]*|QR|dh|yellow|red) )*'
# what follows the word when a value is exchanged
AFTER = [re.compile(p) for p in (
    r'^ %s%s\b(?!(?:,| and| or) (?:ones|tens|hundreds|thousands)\b)(?! digits?| places?| columns?| on a real)' % (QTY, UNIT),
    r'^ (?:it|them|that|all \d+|\d[\d,]*) for (?:an? |the |\d|two |QR|ten|smaller)',
    r'^ for (?:an? |1 |10 |one )(?:\w+ )?%s\b' % UNIT,
    r"^ [^.:;,?!“”]{1,45} for %s%s\b" % (QTY, UNIT),                                # Swap the full frame for 1 rod
    r'^ to (?:tens|hundreds|counters)\b',
)]
WORD = re.compile(r'\b([Aa] )?([Ss])wap(s|ped|ping)?\b')
NOUN = re.compile(r'(?:after the|say the|Do Dalal.s|do Dalal.s|QR 4, no|No|Keep it as a|[Aa]ct out the|[Aa]ct out both|do the|do each|do both|Do the|each|a real|\d) $')
PLACES = re.compile(r'^ (?:1 red for 1 yellow|5 red and 5|2 triangles|for the next|for each|for edges)|^ (?:(?:the|2|two|both) )*(?:numbers|words?|order|digits|sides?|hands?|factors?|parts?|groups?|places?|jobs|colou?rs|letters|axes|columns)\b'
                    r'|^ (?:the counter groups|cube and)|^”|^ (?:the )?(?:tens|ones|hundreds)(?: digits?)?(?:,| and| or)|^ for the ')
SEG = re.compile(r'[^<>\n]+')


def seg(m):
    x = m.group(0)
    if 'wap' not in x or x.startswith(('swap ', '= swap ')): return x   # the vocabulary line

    def one(w):
        a, z = x[:w.start()], x[w.end():]
        near = a[-45:]
        if '“exchange”' in near[-14:] or re.search(r'\bexchange \($|= $|\bPartner|\bpartner', near) and not re.search(r'takes 1 ten and $', a): return w.group(0)
        if PLACES.search(z): return w.group(0)
        noun = w.group(3) in (None, 's') and NOUN.search(a + ('' if not w.group(1) else 'a ')) and not re.match(r' (?:the|it|them|\d)', z)
        end = re.search(r'\d (?:tens|ones|cubes|rods|hundreds)(?:, so|:|\?) $|rods to 500, $', a) and re.match(r'^(?: again)?(?:[.:;,"”]| \.\.\.|$)', z)
        them = re.search(r'the same(?: as 10 ones)?[.:]? .{0,14}$|the same amount as 1 ten, so we can $', near) and re.match(r'^ them\b', z) or re.match(r'^ them for\?', z)
        if not (noun or end or them or any(p.search(z) for p in AFTER)): return w.group(0)
        e = 'E' if w.group(2) == 'S' else 'e'
        tail = {None: 'exchange', 's': 'exchanges', 'ped': 'exchanged', 'ping': 'exchanging'}[w.group(3)][1:]
        return (w.group(1)[0] + 'n ' if w.group(1) else '') + e + tail
    return WORD.sub(one, x)


def fix(t):
    out, i = [], 0
    for m in CARD.finditer(t):
        out += [SEG.sub(seg, t[i:m.start()]), m.group(0)]; i = m.end()
    return ''.join(out + [SEG.sub(seg, t[i:])])


def main(args):
    check = '--check' in args; slugs = [a for a in args if not a.startswith('--')]
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', 'index.html'))):
        s = os.path.basename(os.path.dirname(p))
        if not re.match(r'(?:k|g[1-3])-', s) or slugs and s not in slugs: continue
        t = open(p, encoding='utf-8').read()
        if not WORD.search(t): continue
        u = fix(t)
        if u == t: continue
        c = len(WORD.findall(CARD.sub('', t))) - len(WORD.findall(CARD.sub('', u))); n += c
        print(s, c)
        if not check: open(p, 'w', encoding='utf-8').write(u)
    print(n, 'lines would change' if check else 'lines changed')
    return n if check else 0


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
