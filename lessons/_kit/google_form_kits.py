"""Google Form kits for the curriculum hub (Tim, 24 Dec: the raw pieces too, so a Form can be rebuilt with the site down).
For each assessment paper: OUT/<folder>/<paper>/form-kit.pdf (questions, choices, answers, pictures) and pictures.zip (01.png ... by
question number), and OUT/list.csv. The kits are for Google Drive, never for the site.
Usage: python3 lessons/_kit/google_form_kits.py PORT OUT [folder ...]   (a server for the repo on that port)"""
import csv, json, os, subprocess, sys, zipfile

K = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(K, '..', '..')


def main(port, out, *only):
    os.makedirs(out, exist_ok=True); n = 4
    bad = [p.wait() for p in [subprocess.Popen(['node', os.path.join(K, 'google_form_kits.js'), port, out, str(i), str(n), *only]) for i in range(n)]]
    if any(bad): return 1
    rows = []
    for i in range(n):
        f = os.path.join(out, f'.list-{i}.json'); rows += json.load(open(f, encoding='utf-8')); os.remove(f)
    rows.sort(key=lambda r: r['paper'])
    for r in rows:
        if r['files']:
            with zipfile.ZipFile(os.path.join(out, r['dir'], 'pictures.zip'), 'w') as z:
                for name, src in sorted(r['files'].items()): z.write(ROOT + src, name)
    with open(os.path.join(out, 'list.csv'), 'w', newline='', encoding='utf-8-sig') as h:
        w = csv.writer(h); w.writerow(['paper', 'title', 'questions on paper', 'questions on the Form (parts counted)', 'pictures', 'on paper only'])
        w.writerows([r['paper'], r['title'], r['questions'], r['boxes'], len(r['files']), ' '.join(map(str, r['only']))] for r in rows)
    print(len(rows), 'kits,', sum(len(r['files']) for r in rows), 'pictures')
    return 0


if __name__ == '__main__': sys.exit(main(*sys.argv[1:]))
