#!/usr/bin/env python3
"""Per-grade, per-track step counts in the pacing data (index.html __data PACING), for the Essential relabel check.

    python3 lessons/_kit/pacing_counts.py            # prints JSON {grade: {standard, priority, essential}}
The third track is read from 'essential' or the old key 'intervention' (either), so the counts before and after the
rename (HANDOFF_STREAMS 4.6) must be identical.
"""
import base64, gzip, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def counts(path=os.path.join(ROOT, 'index.html')):
    s = open(path, encoding='utf-8').read()
    d = json.loads(gzip.decompress(base64.b64decode(re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S).group(1).strip())))
    out = {}
    for g, G in sorted(d['PACING']['grades'].items()):
        c = {'standard': 0, 'priority': 0, 'essential': 0, 'support_pills': 0}
        for w in G['weeks']:
            t = w.get('t') or {}
            for tr in ('standard', 'priority', 'essential'):
                x = t.get(tr) or (t.get('intervention') if tr == 'essential' else None) or {}
                c[tr] += len(x.get('st', []))
                c['support_pills'] += len(x.get('pl', []))
        out[g] = c
    return out


if __name__ == '__main__':
    print(json.dumps(counts(), indent=1, sort_keys=True))
