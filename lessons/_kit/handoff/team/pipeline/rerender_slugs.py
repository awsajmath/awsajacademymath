import sys, os
os.chdir(os.environ['REPO'] + '/lessons/_kit'); sys.path.insert(0, '.')
import lessons, render_site
want = set(sys.argv[1:])
print(' '.join(L['id'] for L in lessons.LESSONS if render_site.slug(L) in want))
