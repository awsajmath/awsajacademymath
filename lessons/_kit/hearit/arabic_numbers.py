"""Arabic word problems: one short line -> the words that show and the words for the voice (problems.py).

Numbers are digits with the gender of the counted noun: 5m / 5f, a capital (5M, 5F) after a verb or a preposition
(24M = "arba'a wa-'ishrin"). $5.75 = riyals and dirhams ($$ after a preposition), 3/4, 0.8, 4:10, 20%, 3 x 30,
and {shown|spoken} for anything else. The lines have no vowel marks: the voice adds its own, tested as clear as with them.
    conv("في كل كيس 5f تمرات.") -> ("في كل كيس 5 تمرات.", "في كل كيس خمس تمرات.")
"""
import re
ON={'m':['','واحد','اثنان','ثلاثة','أربعة','خمسة','ستة','سبعة','ثمانية','تسعة','عشرة'],
    'f':['','واحدة','اثنتان','ثلاث','أربع','خمس','ست','سبع','ثماني','تسع','عشر']}
TN=['','','عشرون','ثلاثون','أربعون','خمسون','ستون','سبعون','ثمانون','تسعون']
HU=['','مئة','مئتان','ثلاثمئة','أربعمئة','خمسمئة','ستمئة','سبعمئة','ثمانمئة','تسعمئة']
def sub100(n,g,ob,tail):
    if n<=10:
        w=ON[g][n]
        if n==2 and ob: w=w[:-2]+'ين'
        if n==8 and g=='f' and not tail: w='ثمان'
        return w
    if n<20:
        if n==11: return 'أحد عشر' if g=='m' else 'إحدى عشرة'
        if n==12:
            return ('اثني عشر' if ob else 'اثنا عشر') if g=='m' else ('اثنتي عشرة' if ob else 'اثنتا عشرة')
        return ON[g][n-10]+(' عشر' if g=='m' else ' عشرة')
    t=TN[n//10]; t=t[:-2]+'ين' if ob else t
    u=n%10
    if not u: return t
    w={'m':'واحد','f':'إحدى'}[g] if u==1 else sub100(u,g,ob,False)
    return w+' و'+t
def num(n,g='m',ob=False,noun=False):
    """noun: a counted word follows"""
    if n==0: return 'صفر'
    P=[]
    if n>=1000:
        k=n//1000; r=n%1000
        if k==1: P.append('ألف')
        elif k==2: P.append(('ألفي' if ob else 'ألفا') if noun and not r else ('ألفين' if ob else 'ألفان'))
        elif k<=10: P.append(sub100(k,'m',ob,True)+' آلاف')
        else: P.append(num(k,'m',ob,True)+(' ألفًا' if 11<=k%100<=99 and r else ' ألف'))
        n=r
    if n>=100:
        h=n//100; r=n%100
        if h==2: P.append(('مئتي' if ob else 'مئتا') if noun and not r else ('مئتين' if ob else 'مئتان'))
        else: P.append(HU[h])
        n=r
    if n: P.append(sub100(n,g,ob,noun))
    return ' و'.join(P)
FR={2:('نصف','أنصاف'),3:('ثلث','أثلاث'),4:('ربع','أرباع'),5:('خمس','أخماس'),6:('سدس','أسداس'),7:('سبع','أسباع'),8:('ثمن','أثمان'),9:('تسع','أتساع'),10:('عشر','أعشار')}
def frac(a,b,noun,nom):
    s,p=FR[b]
    if a==1: return s
    if a==2: return s+(('ا' if noun else 'ان') if nom else ('ي' if noun else 'ين'))      # construct before a noun: ثلثي
    return ON['m'][a]+' '+p
def dec(s,ob=True):
    a,b=s.split('.'); z=re.match('0*',b)[0]; r=b.lstrip('0')
    return num(int(a))+' فاصل '+'صفر '*len(z)+num(int(r)) if r else num(int(a))
def riyal(s,ob):
    a,b=s.split('.'); a=int(a); b=int((b+'0')[:2])
    def c(n,one,two,pl,sg):
        if n==1: return one+' واحد' if not ob else {'ريال':'ريالًا واحدًا','درهم':'درهمًا واحدًا'}[one]
        if n==2: return two
        return num(n,'m',ob,True)+' '+(pl if 3<=n%100<=10 else sg if n%100>10 else one)
    P=[]
    if a: P.append(c(a,'ريال','ريالين' if ob else 'ريالان','ريالات','ريالًا'))
    if b: P.append(c(b,'درهم','درهمين' if ob else 'درهمان','دراهم','درهمًا'))
    return ' و'.join(P)
HR=['','الواحدة','الثانية','الثالثة','الرابعة','الخامسة','السادسة','السابعة','الثامنة','التاسعة','العاشرة','الحادية عشرة','الثانية عشرة']
def clock(h,m):
    if m==0: return HR[h]
    if m==15: return HR[h]+' والربع'
    if m==30: return HR[h]+' والنصف'
    return HR[h]+' و'+num(m,'f',False,True)+(' دقائق' if 3<=m<=10 else ' دقيقة')
LET=dict(A='إيه',B='بي',C='سي',X='إكس',a='إيه',b='بي',c='سي',d='دي',f='إف',h='إتش',l='إل',n='إن',s='إس',v='في',w='دبليو')
MAS='الخراف المبالغ الأعداد الأثمان الأشهر الأشياء'.split()
def conv(t):
    ar=[];say=[];i=0
    T=re.compile(r'\{([^|}]*)\|([^}]*)\}|(\$\$?)(\d+\.\d+)|(\d{1,2}):(\d\d)|(\d+) ([+×−]) (\d+)|(\d+)/(\d+)|(\d+\.\d+)|(\d+)%|(−?)(\d[\d,]*\d|\d)([mfMF]?)')
    for m in T.finditer(t):
        ar.append(t[i:m.start()]); say.append(t[i:m.start()]); i=m.end(); q=m.groups(); w=t[i:i+2]; noun=bool(re.match(r' [\u0621-\u064a]',w))
        nx=t[i:].lstrip().split(' ')[0]
        if nx in('من','و','في','أو','إلى','أقل','أكثر') : noun=False
        if q[0] is not None: a,s=q[0],q[1]
        elif q[2]: a=q[3]+' ريال'; s=riyal(q[3],q[2]=='$$')
        elif q[4]: a=f'{q[4]}:{q[5]}'; s=clock(int(q[4]),int(q[5]))
        elif q[6]: a='\u2066'+m[0]+'\u2069'; s=num(int(q[6]))+{'+':' زائد ','×':' ضرب ','−':' ناقص '}[q[7]]+num(int(q[8]))
        elif q[9]: a=m[0]; s=frac(int(q[9]),int(q[10]),noun,bool(re.search(r'(^|[.؟] |[^ً]..? و)$',t[:m.start()])) and not re.search(r'ًا و$',t[:m.start()]))
        elif q[11]: a=q[11]; s=dec(q[11])
        elif q[12]: a=m[0]; s=num(int(q[12]))+' بالمئة'
        else:
            g=q[15] or 'm'; pv=t[:m.start()]; ob=g.isupper() or (not q[15] and bool(re.search(r'(من|إلى|بين|عن|على|أقرب|بين \S+ و|من \S+ إلى|من [\d,]+ وأقل من) ?$',pv))); n=int(q[14].replace(',','')); a=('\u200e−' if q[13] else '')+q[14]
            s=('سالب ' if q[13] else '')+num(n,g.lower(),ob,noun and bool(q[15]))
        ar.append(a); say.append(s)
    ar.append(t[i:]); say.append(t[i:]); ar=''.join(ar); say=''.join(say)
    say=re.sub(r'\s?([A-Za-z])(?![A-Za-z])',lambda m:' '+LET[m[1]],say)
    say=re.sub(r'(\S+) الـ (\S+)',lambda m:m[1]+' ال'+(m[2] if m[1] in MAS else re.sub('ة(?=[.؟]?$)','',m[2])),say)
    say=re.sub(r'([بل])ـ (?=[\u0621-\u064a])',r'\1',say)
    return re.sub(' +',' ',ar).strip(),re.sub(' +',' ',say).strip()


def quiet(t):
    """what the voice says: no endings at all (Tim, 26 Dec 2026: "keep the tanween off"), so ملصقًا is said ملصق, the way people talk. The voice adds no ending by itself when no mark is written"""
    t=t.replace('شيئًا','شيء').replace('ثوانٍ','ثواني')
    t=re.sub('\u064b\u0627|\u0627\u064b','',t)
    return re.sub('[\u064b-\u0650\u0652\u0670]','',t)


def clean(t):
    """what shows: the same spelling, only without the little marks for the endings (ملصقا)"""
    return re.sub('[\u064b-\u064d]','',t)
