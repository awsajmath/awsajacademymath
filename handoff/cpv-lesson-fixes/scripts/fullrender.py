"""fullrender.py ID... : render_site + render_group for each id, keep every output, re-apply main's wording pass to the html."""
import collections, os, re, subprocess, sys
ROOT='/home/user/awsajacademymath'; KIT=ROOT+'/lessons/_kit'; ids=sys.argv[1:]
done=[]
for k in range(0,len(ids),40):
    r=subprocess.run(['python3','render_site.py',*ids[k:k+40]],cwd=KIT,capture_output=True,text=True)
    done+=re.findall(r'^lessons/([^/]+)/ \d+ slides',r.stdout,re.M)
    bad=[l for l in (r.stdout+r.stderr).split('\n') if re.search(r'Traceback|Error',l) and 'g1_the_5_and_10' not in l]
    if bad: print('RENDER PROBLEMS:',bad[:5])
for i in ids: subprocess.run(['python3','render_group.py',i],cwd=KIT,capture_output=True)
os.chdir(ROOT); sys.path.insert(0,KIT+'/tests'); import wording_pass as WP
def git(*a):
    import time
    for _ in range(30):
        r = subprocess.run(['git', *a],capture_output=True,text=True)
        if 'index.lock' not in r.stderr: return r.stdout
        time.sleep(1)
    return r.stdout
cnt=collections.Counter(); wh=collections.defaultdict(collections.Counter); nw=0
files=[p for p in (git('diff','--name-only','--',*[f'lessons/{s}' for s in done])+git('ls-files','--others','--exclude-standard','--',*[f'lessons/{s}' for s in done])).split('\n') if p.endswith('.html') and os.path.exists(p)]
for p in files:
    t=open(p,encoding='utf-8',newline='').read(); WP.CUR[0],WP.CUR[1]=WP.area(p),p; n=WP.html(t,cnt,wh,None)
    if n!=t: open(p,'w',encoding='utf-8',newline='').write(n); nw+=1
git('checkout','--','lessons/index.json')
if os.path.exists('lessons/index.json.lock'): os.remove('lessons/index.json.lock')
print('rendered',len(done),'of',len(ids),'| wording pass files',nw)
