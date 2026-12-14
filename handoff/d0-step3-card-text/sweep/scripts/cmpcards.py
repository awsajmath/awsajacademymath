import re, subprocess, sys
CARD = re.compile(r"<details class=\\?\"gsupport\\?\">.*?</details>", re.S)
files=[l.strip() for l in open('/tmp/conflicts.txt')]
diff=0; tot=0; badfiles=[]
for f in files:
    ours=subprocess.run(['git','show','ec6852b01:'+f],capture_output=True,text=True).stdout
    now=open(f).read()
    a=CARD.findall(ours); b=CARD.findall(now)
    tot+=len(a)
    if a!=b:
        d=sum(1 for x,y in zip(a,b) if x!=y)+abs(len(a)-len(b))
        diff+=d; badfiles.append((f,d,len(a),len(b)))
print('cards',tot,'differ',diff)
for x in badfiles[:30]: print(x)
