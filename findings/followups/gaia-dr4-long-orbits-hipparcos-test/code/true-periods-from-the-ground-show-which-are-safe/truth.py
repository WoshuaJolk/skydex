# Gaia periods against periods from ground-based spectra (SB9) and from visual orbits (ORB6)
import csv,math,re,numpy as np
f=lambda x:float(re.sub(r'[^0-9.+\-eE]','',x)) if x and re.sub(r'[^0-9.]','',x) else np.nan
def tsv(p): L=[l.rstrip('\n').split('\t') for l in open(p)]; return [dict(zip(L[0],[y.strip() for y in l])) for l in L[3:]]
O={r['gaia_dr4_id']:r for r in csv.DictReader(open('orbits.csv'))}; J={r['gaia_dr4_id']:r for r in csv.DictReader(open('joint_fit_hipparcos.csv'))}; X={}
for k in range(3):
    for r in csv.DictReader(open(f'pos{k}.csv')): X[r['source_id']]=r
N={}
for k in range(3):
    for r in csv.DictReader(open(f'nss{k}.csv')): N.setdefault(r['source_id'],[]).append(r)
M={r['Seq']:r for r in tsv('sb9m.tsv')}; S={}
for r in tsv('sb9o.tsv'):
    if r['Seq'] in M and f(r['Per'])>0: S.setdefault(r['Seq'],[]).append(r)
T=[]
for q,L in S.items():
    b=max(L,key=lambda r:(f(r['Grade']) if r['Grade'] else -1,int(r['N'] or 0) if r['N'].isdigit() else 0)); T.append((f(M[q]['_RAJ2000']),f(M[q]['_DEJ2000']),f(b['Per']),f(b['e_Per']),f(b['Grade']) if b['Grade'] else np.nan,f(b['e']),'SB9 '+q,b['Ref'],f(b['K1'])))
U={'d':1,'y':365.25,'c':36525,'m':1/1440,'h':1/24}
for l in open('orb6.txt'):
    if re.match(r'\d{6}\.\d\d[+-]\d{6}',l):
        a=l[:18]; ra=15*(int(a[:2])+int(a[2:4])/60+float(a[4:9])/3600); de=(int(a[10:12])+int(a[12:14])/60+float(a[14:18])/3600)*(-1 if a[9]=='-' else 1); m=re.match(r'\s*([\d.]+)\s*([dychm])\s+([\d.]*)',l[80:105]); g=l[233:234]
        if m and m[1]!='.': T.append((ra,de,float(m[1])*U[m[2]],float(m[3])*U[m[2]] if m[3] not in('','.') else np.nan,float(g) if g.isdigit() else np.nan,np.nan,'ORB6 '+l[19:29].strip(),l[237:246],np.nan))
A=np.array([t[:2] for t in T]); R=[]
for i,o in O.items():
    x=X[i]; r,d=float(x['ra']),float(x['dec']); pr,pd=f(x['pmra']),f(x['pmdec'])
    if np.isfinite(pr): r-=17.5*pr/3.6e6/math.cos(math.radians(d)); d-=17.5*pd/3.6e6
    s=np.hypot((A[:,0]-r)*math.cos(math.radians(d)),A[:,1]-d)*3600
    for j in np.where(s<6)[0]: R.append((i,o,T[j],s[j]))
if __name__=='__main__':
    print('SB9 + ORB6 orbits',len(T),'| matches',len(R),'stars',len({r[0] for r in R})); L=[]
    for i,o,t,s in R:
        p=float(o['listed_period_d']); j=J.get(i,{}); L.append((p,t[2],t[2]/p,o['conflict_3sigma'],j.get('rejected_within_25pct',''),j.get('sample',''),t[6],t[4],t[3],i,float(o['chi2_after_allowance'])))
    for nm,k in(('SB9',lambda a:a[6][0]=='S'),('ORB6',lambda a:a[6][0]=='O')):
        for lo,hi in((100,1300),(1300,1500),(1500,2200),(2200,9999)):
            q=[a for a in L if k(a) and lo<=a[0]<hi]; r=np.array([a[2] for a in q]); 
            if len(q): print(nm,'Gaia period %d-%d d: %d matches | agree within 10%%: %d | true period longer (>1.1x) %d | shorter: %d (inner orbits below a third: %d)'%(lo,hi,len(q),(abs(r-1)<.1).sum(),(r>1.1).sum(),(r<.9).sum(),(r<1/3).sum()))
    print('long sample:'); 
    for a in sorted([a for a in L if 1500<=a[0]<2200],key=lambda a:a[2]): print('%-14s Gaia %.0f true %.0f ratio %.2f | conflict %s rejected25 %s | grade %s err %s'%(a[6],a[0],a[1],a[2],a[3],a[4],a[7],a[8]),a[9])
