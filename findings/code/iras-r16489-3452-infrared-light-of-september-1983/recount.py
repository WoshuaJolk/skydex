"""Counts the headline numbers of the entry again, from the raw signal of the 13 scans and the tables beside it.   python3 recount.py   (plain Python 3, no extra modules)
Written by a second AI agent that had no part in the search; it shares no line with check.py or with the search."""
import csv,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/'; ok=[]
def say(name,value,low,high,form='%.2f'):
    ok.append(low<=value<=high); print('%-74s '%name+form%value,'' if ok[-1] else '  <-- differs from the entry')
mean=lambda v:sum(v)/len(v)
def middle(v): v=sorted(v); return (v[(len(v)-1)//2]+v[len(v)//2])/2
def line(p):
    mx,my=mean([a for a,_ in p]),mean([b for _,b in p]); s=sum((a-mx)*(b-my) for a,b in p)/sum((a-mx)**2 for a,_ in p); return lambda x:my+s*(x-mx)
# 1. The raw signal. A point's shape in steps of 0.1 arcminutes, from -1.3 to 1.3, for a light of 1 jansky in the catalog's scale.
SHAPE=[-.01,-.01,0,0,.01,.02,.03,.06,.11,.19,.38,.60,.72,.75,.74,.71,.65,.50,.28,.10,.04,.02,.02,.01,.01,.01,.01]
R=list(csv.reader(open(H+'raw-scans.csv'))); when=R[0][1:]; S=[{round(float(r[0])*10):float(r[k+1]) for r in R[3:] if r[k+1]} for k in range(len(when))]
def light(s,c):
    "light at the spot c (tenths of an arcminute): straight background from 3 to 10 arcminutes on both sides, bumps left out once, then the best height of the shape"
    p=[(i/10,s[i]) for i in s if 30<=abs(i-c)<=100]
    if min(sum(a<c/10 for a,_ in p),sum(a>c/10 for a,_ in p))<20: return None
    f=line(p); r=[b-f(a) for a,b in p]; m=middle(r); w=1.48*middle([abs(x-m) for x in r]); f=line([q for q,x in zip(p,r) if abs(x-m)<3*w])
    if any(c+i not in s for i in range(-13,14)): return None
    return sum(g*(s[c+i]-f((c+i)/10)) for i,g in zip(range(-13,14),SHAPE))/sum(g*g for g in SHAPE)
D={}
for t,s in zip(when,S):
    v=[x for x in (light(s,c) for c in range(-250,251,10) if abs(c)>30) if x is not None]; m=middle(v); D.setdefault(t[:10],[]).append((light(s,0),1.48*middle([abs(x-m) for x in v])))
print('1. Own fit to the raw signal, held at the listed place (light and noise of each scan, janskys)')
for d,q in D.items():
    a=[x for x,_ in q]; e=max(math.sqrt(sum(x*x for _,x in q))/len(q),math.sqrt(sum((x-mean(a))**2 for x in a)/(len(a)-1)/len(a))); print('  ',d,'  '.join('%.2f ± %.2f'%x for x in q),'  mean %.2f ± %.2f'%(mean(a),e))
q=D['1983-09-25']; say('25 September, mean of four scans',mean([a for a,_ in q]),2.1,2.35); say('   its error',max(math.sqrt(sum(e*e for _,e in q))/4,math.sqrt(sum((a-mean([b for b,_ in q]))**2 for a,_ in q)/12)),0,.13)
q=[x for d in D if d<'1983-09' for x in D[d]]; say('March, mean of nine scans',mean([a for a,_ in q]),-.2,.1); say('   its error',math.sqrt(sum(e*e for _,e in q))/9,0,.06); say('   highest of the nine',max(a for a,_ in q),-.2,.2)
# 2. The day means of the search
print('2. Day means from crossings.csv'); C=[r for r in csv.DictReader(open(H+'crossings.csv')) if r['place']=='o15']; want={'1983-03-04':(2,.16),'1983-03-08':(3,.19),'1983-03-15':(4,.20),'1983-09-25':(4,2.14)}
for d,(n,w) in want.items():
    a=[float(r['light_jy'])-float(r['todays_stars_jy']) for r in C if r['utc'][:10]==d]; assert len(a)==n; say('   %s, %d scans'%(d,n),mean(a),w-.012,w+.012,'%.3f')
z=[float(r['miss_along_arcsec']) for r in C if r['utc'][:10]=='1983-09-25']; say('   spread of the four places along the scan, arcseconds',max(z)-min(z),0,3)
# 3. Color: table VI.C.6 of IRAS's handbook, light at 12 over light at 25 micrometers of a glowing black body
print('3. Color'); T=[(400,1.272),(500,1.692),(600,2.036),(800,2.545),(1000,2.891),(2000,3.666),(3000,3.944),(4000,4.086),(5000,4.172)]
def kelvin(r):
    for (t,a),(u,b) in zip(T,T[1:]):
        if a<=r<=b: return 1/(1/t+(r-a)/(b-a)*(1/u-1/t))
a,b=2.115,.8154; e=math.hypot(1/21.2,1/9.7); say('   25 over 12 micrometers',b/a,.38,.39); say('   temperature, kelvin',kelvin(a/b),800,840,'%.0f'); say('   low end (90 in 100)',kelvin(a/b/(1+1.645*e)),600,680,'%.0f'); say('   high end',kelvin(a/b/(1-1.645*e)),1150,1300,'%.0f')
# 4. Today, false lights, nameless rounds
print('4. The rest'); say('   2.14 janskys against 1.3 millijanskys (AllWISE)',2.14/.0013,1600,1700,'%.0f'); say('   against 1.43 millijanskys (older WISE list)',2.14/.00143,1450,1550,'%.0f')
say('   0 of 45: false share still possible (95 in 100 sure)',1-.05**(1/45),.06,.07,'%.3f'); say('   times 23 places',23*(1-.05**(1/45)),1.4,1.6); say('   0 of 20 false signals, times 14 places from the reject list',14*(1-.05**(1/20)),1.8,2.1)
for k,col,false_ones in ((1,'verdict',1),(2,'word',0)):
    K={r['nameless']:r['kind'] for r in csv.DictReader(open(H+'nameless-round-%d.csv'%k))}; A={r['place']:r[col] for r in csv.DictReader(open(H+'nameless-round-%d-answer.csv'%k))}; n=sum(v.startswith('false') for v in K.values())
    say('   nameless round %d: of %d false signals called "changed"'%(k,n),sum(A[p]=='changed' for p in K if K[p].startswith('false')),false_ones,false_ones,'%d'); say('      the light called "changed"',sum(A[p]=='changed' for p in K if K[p]=='light'),1,1,'%d')
print('%d of %d agree with the entry'%(sum(ok),len(ok)))
