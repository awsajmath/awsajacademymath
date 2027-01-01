import json,re
R='/home/claude/awsajacademymath/'
s=open(R+'home/calendar.js').read(); i=s.index('window.AWSAJ_CAL = ')+19; CAL=json.JSONDecoder().raw_decode(s[i:])[0]
IX=json.load(open(R+'lessons/index.json'))['lessons']
if __name__=='__main__':
    print(CAL.keys()); print({g:len(v) for g,v in CAL['lk'].items()}); print(CAL['lk']['G1'][:4]); print(json.dumps(IX[300])[:900])
    print(json.dumps(CAL['grades']['G1|Essential'][0])[:900])
    print(sum(w['days'] for k,w in CAL['weekDates'].items() if k<='W35'),sum(w['days'] for w in CAL['weekDates'].values()))
