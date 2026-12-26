"""One written Arabic line of the key word box -> what is shown, and what the voice says (numbers and signs in words, no grammar endings).

Write the line in simple Arabic with the numbers and signs as they stand on the slide, ___ for a blank, and {shown|said} where the two differ.

    python3 lessons/_kit/hearit/arabic_lines.py "the English line" "the Arabic line"      puts it in lines_ar.json (or changes it)
Then lines.py --voice ... makes the sound. Have someone who has not seen the English translate it back, and compare every number.
"""
import json, re, sys
from pathlib import Path

import arabic_numbers as A

OPS={'+':'زائد','−':'ناقص','×':'ضرب','÷':'تقسيم','=':'يساوي','>':'أكبر من','<':'أصغر من'}
FN={2:'نصف',3:'ثلث',4:'ربع',5:'خمس',6:'سدس',7:'سبع',8:'ثمن',9:'تسع',10:'عشر'}
NUM=r'(?:\d+ \d+/\d+|\d+/\d+|\d+(?:,\d{3})*(?:\.\d+)?%?|___)'
RUN=re.compile(rf'(?<![\d/])(?:{NUM}°?)(?: [+−×÷=<>] (?:{NUM}°?)(?![mfMF\d]))+(?!/)')

def ob(s):   # the number words after a preposition, a sign or "equals"
    s=re.sub(r'(عشر|ثلاث|أربع|خمس|ست|سبع|ثمان|تسع)ون\b',r'\1ين',s)
    return s.replace('اثنان','اثنين').replace('اثنا عشر','اثني عشر').replace('مئتان','مئتين').replace('ألفان','ألفين').replace('اثنتان','اثنتين').replace('اثنتا عشرة','اثنتي عشرة')

def n1(t,o=False):
    d=t.endswith('°'); t=t.rstrip('°')
    if t=='___': r='فراغ'
    elif '/' in t:
        w=None
        if ' ' in t: w,t=t.split(' ')
        a,b=map(int,t.split('/'))
        r=(A.frac(a,b,False,True) if b in A.FR else A.num(a)+' على '+A.num(b))
        if b==2 and a>2 : r=A.num(a)+' أنصاف'
        if b==2 and a==2: r='نصفان'
        if w: r=A.num(int(w))+' و'+r
    elif t.endswith('%'): r=A.num(int(t[:-1]))+' بالمئة'
    elif '.' in t: r=A.dec(t)
    else: r=A.num(int(t.replace(',','')))
    if o: r=ob(r)
    if d: r+=' درجة'
    return r

def run(m):
    p=m[0].split(' '); out=[]; i=0; after=False
    # rejoin mixed numbers
    q=[]
    for x in p:
        if q and re.fullmatch(r'\d+/\d+',x) and re.fullmatch(r'\d+',q[-1]): q[-1]+=' '+x
        else: q.append(x)
    for x in q:
        if x in OPS: out.append(OPS[x]); after=True
        else: out.append(n1(x,after))
    return '{\u2066'+m[0]+'\u2069|'+' '.join(out)+'}'
SP=re.compile(r'(\{[^}]*\})')

def sentence(t):
    parts=SP.split(t); o=[]
    for p in parts:
        if p.startswith('{'):
            a,b=p[1:-1].split('|',1)
            if re.search(r'[+−×÷=<>≈%°²³/A-Za-z(\[]',a) and not re.search('[\u0600-\u06ff]',a): a='\u2066'+a+'\u2069'
            o.append('{'+a+'|'+b+'}'); continue
        p=RUN.sub(run,p); 
        for q in SP.split(p):
            if q.startswith('{'): o.append(q); continue
            q=re.sub(r'(?<![\d/])(\d+) (\d+/\d+)',lambda m:'{\u2066'+m[0]+'\u2069|'+n1(m[0])+'}',q)
            q=SP.split(q)
            for z in q:
                if z.startswith('{'): o.append(z); continue
                z=re.sub(r'(?<![\d.])(\d+)°',lambda m:'{\u2066'+m[0]+'\u2069|'+n1(m[0])+'}',z)
                z=re.sub(r'(?<!\d)(\d+)/(\d+)',lambda m:'{'+m[0]+'|'+n1(m[0])+'}',z)
                o.append(z)
    t=''.join(o)
    # what is left of the signs, the blanks
    q=[]
    for p in SP.split(t):
        if not p.startswith('{'):
            p=re.sub(r' ([+−×÷=<>]) ',lambda m:'{ '+m[1]+' | '+OPS[m[1]]+' }',p)
            p=p.replace('___','{___|فراغ}')
        q.append(p)
    ar,say=A.conv(''.join(q))
    ar=ar.replace('OPEN CLOSE','{ }')
    ar=re.sub('\u2066+','\u2066',ar); ar=re.sub('\u2069+','\u2069',ar)
    # number words after a preposition or "equals"
    W=r'(?:صفر|واحد|اثن\w+|ثلاث\w*|أربع\w*|خمس\w*|ست\w*|سبع\w*|ثمان\w*|تسع\w*|عشر\w*|أحد|مئ\w+|ألف\w*|آلاف)'
    say=re.sub(rf'(?<!\w)(من|إلى|على|في|بين|مع|لكل|يساوي|تساوي|العدد|عن|أضيف|أطرح|نضيف|نطرح|نقفز|نقسم|نكتب|بعد|قبل|نصف|ضعف|ثلث|ربع|لأضيف|لنضيف|لنطرح|لنحسب|لنقرب|مثل|أضعاف|يكمل|نعد|يعني|تعني|إلا|نحسب|نقرب) ({W}(?: و?{W})*)',lambda m:m[1]+' '+(m[2] if m[1]=='العدد' else ob(m[2])),say)
    say=re.sub(r'بـ (?=\w)','ب',say); say=re.sub(r'لـ (?=\w)','ل',say)
    say=re.sub(r'\bب(اثنان|عشرون)',lambda m:'ب'+ob(m[1]),say)
    say=re.sub(rf'(?<!\w)(?:ل)({W}(?: و?{W})*)',lambda m:'ل'+ob(m[1]),say)
    say=re.sub(r'(المساحة|النسبة|الكتلة|المسافة) يساوي',r'\1 تساوي',say)
    say=re.sub(rf'(?<!\w)(ضرب|تقسيم|زائد|ناقص) ({W}(?: و?{W})*)',lambda m:m[1]+' '+ob(m[2]),say)
    say=re.sub(rf'(?<!\w)ب({W}(?: و?{W})*)',lambda m:'ب'+ob(m[1]),say)
    say=say.replace(' / ','، أو ').replace('·','،').replace('/','، ').replace('"','').replace('...','،')
    say=re.sub(r' و (?=\w)',' و',say).replace('فاصلة عشرية','فاصلة عشرية')
    say=re.sub(r'\s*:\s*',': ',say); say=re.sub(r' +',' ',say).replace(' ،','،').replace('،،','،')
    ar=re.sub(r' و (?=___)',' و ',ar)
    return A.clean(ar),A.quiet(say).strip()


def main(en, line):
    f = Path(__file__).with_name("lines_ar.json"); bank = json.loads(f.read_text(encoding="utf-8")); ar, say = sentence(line)
    if re.search(r"[A-Za-z0-9=+×÷−<>%°_{}\[\]|²³]", say): sys.exit("the voice cannot say this, use {shown|said}: " + say)
    bank[en] = {"ar": ar, "say": say}; f.write_text(json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(ar, say, sep="\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
