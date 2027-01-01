#!/usr/bin/env python3
"""Does before_publish.py stop a broken version, with the right words? Faults are put in a copy of the site (links to the real files in
a temporary folder; the real files are never changed): a broken script, a missing file, a cut page, 5 wrong homework answers, a wrong
printed key, another number on a student sheet, a wrong sum in Steps, a wrong Mastery answer, the marks of an unfinished git join, a list that can not be
read, a cut packed file, a packed file that is not made again and a PDF with two boxes on top of each other. Then a script that reads fine and breaks when it runs, in the browser.

  python3 lessons/_kit/before_publish_test.py            the faults, then the site as it is (about 6 minutes; needs Playwright)
  python3 lessons/_kit/before_publish_test.py --faults   only the faults
  ... --no-player   without the browser"""
import json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    T = os.path.join(tempfile.mkdtemp(prefix='awsaj-publish-'), 'site'); os.makedirs(T)
    env = dict(os.environ, GIT_DIR=os.path.join(ROOT, '.git'), GIT_WORK_TREE=T, GIT_OPTIONAL_LOCKS='0'); env.pop('GITHUB_ACTIONS', None)
    for f in os.listdir(ROOT):
        if f not in ('.git', 'node_modules', '_site'): subprocess.run(['cp', '-rs', os.path.join(ROOT, f), T])      # (a file that goes away meanwhile is no fault)
    def edit(f, change):
        p = os.path.join(T, f); s = open(p, encoding='utf-8').read(); n = change(s)
        if n == s: sys.exit(f'the test could not put its fault in {f}: the file is another one now, mend the test')
        os.remove(p); open(p, 'w', encoding='utf-8').write(n)
    want = []                                                       # words that one message must hold
    edit('lessons/player/partbar.js', lambda s: s.replace("'use strict';", "'use strict'; const = 5;", 1)); want.append(['lessons/player/partbar.js', 'broken', 'line '])
    os.remove(os.path.join(T, 'lessons/player/nav.css')); want.append(['need the file lessons/player/nav.css', 'not there'])
    edit('lessons/g2-right-angles/index.html', lambda s: s[:len(s) // 2]); want.append(['lessons/g2-right-angles/index.html', 'cut off'])
    # 5 homework answers: a sum, half of, a fraction, a missing number, a picture to circle
    done = 0; kinds = [r'^\d+ \+ \d+ =$', r'^Half of \d+ =$', r'^\d/\d \+ \d/\d =$', r'^\d+ \+ \? = \d+$', r'^Circle the longer pencil']
    for d in sorted(os.listdir(os.path.join(T, 'lessons/papers'))):
        f = f'lessons/papers/{d}/homework-core.json'
        if done == 5 or not os.path.exists(os.path.join(T, f)): continue
        D = json.load(open(os.path.join(T, f), encoding='utf-8'))
        for i in [i for s in D['sections'] for i in s['items']]:
            if not re.match(kinds[done], i['prompt'].replace('\u00a0', ' ')): continue
            if isinstance(i['answer'], int): i['answer'] = 1 - i['answer']; i['paper_answer'] = ['1st', '2nd'][i['answer']]; right = 'It should be'
            else: right = f"It should be {i['answer']}"; i['answer'] = i['paper_answer'] = re.sub(r'\d+', lambda m: str(int(m[0]) + 1), i['answer'], count=1)
            want.append([f'Homework for {d}, question {i["n"]},', right, f, 'Mend the key', 'The site still shows the last good version'])
            edit(f, lambda s: json.dumps(D, ensure_ascii=False, separators=(',', ':'))); done += 1; break
    edit('lessons/g3-divide-by-100/sheet.html', lambda s: re.sub(r'(id="aw-key">.*?"youdo-0":")(\d+)', lambda m: m[1] + str(int(m[2]) + 11), s, count=1, flags=re.S)); want.append(['Lesson g3-divide-by-100', 'the printed answer key', 'lessons/g3-divide-by-100/sheet.html'])
    def sums(s):
        W = json.loads(s)
        for e in W.values():
            for n, x in enumerate(e['steps']):
                m = re.search(r'(\d+ \+ \d+ = )(\d+)', x)
                if m: e['steps'][n] = x[:m.start(2)] + str(int(m[2]) + 7) + x[m.end(2):]; return json.dumps(W, ensure_ascii=False)
        return s
    edit('lessons/steps-write/g1-add-by-making-10.json', sums); want.append(['Lesson g1-add-by-making-10', 'Steps', 'is not true', 'lessons/steps-write/g1-add-by-making-10.json'])
    edit('lessons/g3-divide-by-100/mastery.js', lambda s: s.replace('"atext":"79"', '"atext":"97"').replace('"atext": "79"', '"atext": "97"')); want.append(['Mastery Practice', 'It should be 79', 'lessons/g3-divide-by-100/mastery.js'])
    edit('lessons/g3-divide-by-100/sheet.html', lambda s: s.replace('>500 ÷ 100 =<', '>700 ÷ 100 =<', 1)); want.append(['Lesson g3-divide-by-100', 'the student sheet', 'the paper says 700, the slide says 500'])
    edit('lessons/g3-lines-of-symmetry/index.html', lambda s: s.replace('</section>', '</section>\n<<<<<<< HEAD\n=======\n>>>>>>> main\n', 1)); want.append(['conflict marks', 'LEFT IN', 'lessons/g3-lines-of-symmetry/index.html'])
    edit('home/sequence.json', lambda s: s[:len(s) // 2]); want.append(['home/sequence.json', 'can not be read'])
    z = os.path.join(T, 'lessons/bundles/g3-divide-by-100.z'); b = open(z, 'rb').read(); os.remove(z); open(z, 'wb').write(b[:len(b) // 2]); want.append(['lessons/bundles/g3-divide-by-100.z', 'can not be opened'])
    want.append(['lessons/bundles', 'OUT OF DATE', 'publish.py --write'])
    # a PDF whose boxes lie on each other: the known page of k-count-in-2s, under a name that is not on the list
    q = os.path.join(T, 'lessons/g3-divide-by-100/sheet.pdf'); os.remove(q); shutil.copy(os.path.join(ROOT, 'lessons/_kit/pdf_boxes_example.pdf'), q); want.append(['lessons/g3-divide-by-100/sheet.pdf, page 1', 'printed on top of each other'])
    r = subprocess.run([sys.executable, os.path.join(T, 'lessons/_kit/before_publish.py'), '--no-player'], cwd=T, env=env, capture_output=True, text=True)
    L = [x for x in r.stdout.split('\n') if x.startswith('STOPPED.')]; bad = 0
    if '-v' in sys.argv: print(r.stdout, r.stderr[-2000:])
    if '--no-player' not in sys.argv:
        for f in ('partbar.js', 'nav.css'):                          # these two back: the page must open as far as the next fault
            q = os.path.join(T, 'lessons/player', f)
            if os.path.lexists(q): os.remove(q)
            os.symlink(os.path.join(ROOT, 'lessons/player', f), q)
        edit('lessons/player/homework.js', lambda s: s + '\n;window.awsajNoSuchThing.go();\n'); want.append(['The lesson "', 'a script stopped with the error', 'lessons/player/homework.js, line'])
        q = subprocess.run([sys.executable, os.path.join(T, 'lessons/_kit/before_publish.py'), '--only', 'player'], cwd=T, env=env, capture_output=True, text=True)
        L += [x for x in q.stdout.split('\n') if x.startswith('STOPPED.')]; bad += q.returncode == 0
    for w in want:
        hit = next((x for x in L if all(p in x for p in w)), None); bad += not hit
        print(('found    ' if hit else 'MISSED   ') + (hit[:330] if hit else ' | '.join(w)))
    print(f'{len(want) - bad} of {len(want)} faults found, exit {r.returncode}'); bad += r.returncode == 0
    shutil.rmtree(os.path.dirname(T))
    if '--faults' not in sys.argv:
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'lessons/_kit/before_publish.py'), '--no-player'], cwd=ROOT, capture_output=True, text=True)
        print('\n'.join(r.stdout.strip().split('\n')[-6:])); print('the site as it is: ' + ('passes' if not r.returncode else 'STOPPED')); bad += r.returncode != 0
    return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
