import sys
P={'P':61,'O':41,'S':None,'B':60}; S={'D026':24,'D044':37,'S126':31}; L=[]
def add(o,st,n,myr,integ,dt,tag='',w=21): [L.append((myr if integ!='ias15' else 1e3,f'{o}_{st}{tag}.{lo:02d} {o}_{st} {lo} {min(lo+w,n)} {myr} 5000 {integ} {dt}')) for lo in range(0,n,w)]
for st,n in P.items(): add('D044',st,n or S['D044'],10,'ias15',.4)
for o in('S126','D026'):
    for st in 'SB': add(o,st,P[st] or S[o],10,'mercurius',.4)
    for st in 'PO': add(o,st,P[st],100,'mercurius',.4)
for st in 'PO': add('D044',st,P[st],100,'mercurius',.1,'100')
open('stage1.txt','w',newline='\n').write('\n'.join(l for _,l in L)+'\n')
open('ctl_i.txt','w',newline='\n').write('\n'.join(f'ctl_i.{lo:02d} CTL {lo} {lo+20} 10 5000 ias15 .4' for lo in range(0,80,20))+'\n')
