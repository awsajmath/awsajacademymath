import sys; sys.path.insert(0,'/tmp/w'); from lib import *
s=S('pk-verbal-counting-beyond-20')
for q,n,h,box in [('ido-0',27,276,0),('wedo-1',21,276,0),('wedo-2',18,184,0),('youdo-0',22,276,500),('youdo-2',24,276,500),('youdo-3',25,276,500)]:
    crop=[-6,-6,714,h+8]
    lab=lambda k,last=None:[["t",36+70*(i%10),78+92*(i//10),str(i+1),"k",22] for i in range(k)]
    at=[36+70*((n-1)%10),78+92*((n-1)//10)]
    st=[{"k":"own","crop":crop}]
    if q=='ido-0': st.append({"k":"own","crop":crop,"marks":lab(20)})
    st.append({"k":"own","crop":crop,"marks":lab(n-1)+[["t",*at,"?","k",22]]})
    fin=lab(n-1)+[["t",*at,str(n),"b",28]]
    if box: fin.append(["path",rr(box-1,192,88,80),"b"])
    st.append({"k":"own","crop":crop,"marks":fin}); s.write(q,st)
s.save()
s=S('pk-build-numbers-beyond-10-14-20')
def br(x,y,h): return f'M{x} {y}h7V{y+h}h-7'
for q,n in [('ido-0',14),('ido-1',18),('wedo-2',17),('wedo-4',20)]:
    b=n-10; top=285-28*b; crop=[-6,-14,640,318]
    hide=["fill",462,-4,46,292,"w"]; ten=[["path",br(356,8,274),"k"],["t",394,145,"10","k",36]]
    blue=[["path",br(506,top+3,28*b-6),"k"]]
    lab=[["t",450,271-28*i,str(11+i),"k",20] for i in range(b)]
    mid=285-14*b
    P=lambda m:{"k":"own","crop":crop,"marks":m,"h":500}
    s.write(q,[P([["path",rr(49,74,132,142),"y"],["fill",312,-4,200,292,"w"]]),P([hide]+ten),P(ten+blue+lab+[["t",546,mid,"?","k",32]]),P(ten+blue+lab+[["t",546,mid,str(b),"b",46]])])
for q,n in [('youdo-0',15),('youdo-1',17),('youdo-2',14)]:
    b=n-10; crop=[-6,-14,712,318]; P=lambda m:{"k":"own","crop":crop,"marks":m,"h":580}
    ten=[["path",br(126,8,274),"k"],["t",162,145,"10","k",32]]
    lab=lambda last,c,z:[["t",260,271-28*i,str(11+i),"k",20] for i in range(b-1)]+[["t",264,271-28*(b-1),last,c,z]]
    s.write(q,[P([["ring",84,0,40,290],["t",158,145,"10","k",32]]),P(ten+lab("?","o",26)),P(ten+lab(str(n),"b",28)+[["path",rr(477,89,102,112),"b"]])])
s.save()
