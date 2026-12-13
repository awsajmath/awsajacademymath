import re, subprocess
CARD = re.compile(r'<details class=\\?"gsupport\\?">.*?</details>', re.S)
fs=subprocess.run(['git','diff','--name-only','origin/main...HEAD','--','lessons/*/index.html'],capture_output=True,text=True).stdout.split()
bad=[]
for f in fs:
    a=subprocess.run(['git','show','origin/main:'+f],capture_output=True,text=True).stdout
    b=open(f).read()
    if CARD.sub('C',a)!=CARD.sub('C',b): bad.append(f)
print(len(fs),'files; changed outside cards:',bad)
