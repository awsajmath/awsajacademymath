#!/usr/bin/env python3
"""The site's name (Tim, 24 Dec): "Elementary Math" wherever a person reads it; never "Awsaj Academy" or "Awsaj Math".

  python3 lessons/_kit/brand_name.py            changes the pages, the player and the builders
  python3 lessons/_kit/brand_name.py --check    lists what still has the old name

Left alone on purpose: web addresses, the repository's name, Drive folder names, file names, code names (AwsajSteps ...) and
the keys of saved settings (awsaj-...), because links and saved groups would break. Sheets: sheet_lines.py."""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP = re.compile(r'^(handoff/|old/|preview/|tracker/|lessons/_kit/handoff/|lessons/_kit/(brand_name|sheet_lines)\.py$|lessons/player/(nfprint|nfpages-c|numfluency|mastery)\.js$|lessons/tests/[^/]+/(?!index)|lessons/HANDOFF)')
EXT = ('.html', '.js', '.css', '.json', '.py')
B = r'(?<![\w./#@-])'          # not inside a web address, a file name or a code name
RULES = [(re.compile(B + a), b) for a, b in [
    (r'Awsaj Academy Math(?! Math)\b', 'Elementary Math'), (r'Awsaj (?:Academy|Math)\b(?!\.)', 'Elementary Math'),
    (r'Awsaj (?:Academy|Math)(?=\.)', 'Elementary Math'),
    (r'AWSAJ (?:ACADEMY|MATH)\b', 'ELEMENTARY MATH'),
    (r'Awsaj custom guide\b', 'Our custom guide'), (r'Awsaj supplement', 'Our supplement'),
    (r'Awsaj Common Core lesson', 'Our Common Core lesson'),
    (r'\ban Awsaj lesson\b', 'one of our lessons'), (r'\bAn Awsaj lesson\b', 'One of our lessons'),
    (r'the Awsaj domain assessment', 'the domain assessment'), (r'Awsaj domain assessment', 'domain assessment'), (r'the official Awsaj power-standards list', 'our official power-standards list'),
    (r'official Awsaj list', 'our official list'), (r'the Awsaj customs', 'our custom lessons'), (r'the Awsaj KG team', 'our Kindergarten team'),
    (r'the Awsaj site\b', 'the site'), (r'Awsaj lesson(s?)\b(?! player)', r'our lesson\1'), (r'AWSAJ DOMAIN EXAMS', 'DOMAIN EXAMS'),
    (r'AWSAJ DRIVE', 'SCHOOL DRIVE'), (r'AWSAJ FROM SCRATCH', 'OURS FROM SCRATCH'), (r'AWSAJ ONLY', 'OURS ONLY'),
    (r'Awsaj resources', 'School resources'), (r'Awsaj(?=</title>)', 'Elementary Math'),
]]
LEFT = re.compile(B + r'(?:Awsaj|AWSAJ)(?=[\s<"\'`&·,:|)]|\.\s|$)')


def files():
    out = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT, text=True).split('\0')
    return [f for f in out if f.endswith(EXT) and not SKIP.match(f)]


def main():
    check = '--check' in sys.argv
    n, left = 0, []
    for f in files():
        p = ROOT / f
        t = p.read_text(encoding='utf-8')
        if 'wsaj' not in t and 'AWSAJ' not in t: continue
        s = t
        for a, b in RULES:
            s = a.sub(lambda m: re.sub(r'\\1', lambda _: m.group(1), b), s)
        if s != t:
            n += 1
            if check: print('old name:', f)
            else: p.write_text(s, encoding='utf-8')
        left += [(f, re.sub(r'\s+', ' ', s[max(0, m.start() - 50):m.end() + 50])) for m in LEFT.finditer(s)]
    for x in left[:int(next((a[7:] for a in sys.argv if a.startswith('--left=')), 0))]: print(*x, sep=' :: ')
    print(f'{n} files {"to change" if check else "changed"}, {len(left)} other places with "Awsaj" on its own')
    return 1 if check and n else 0


if __name__ == '__main__': sys.exit(main())
