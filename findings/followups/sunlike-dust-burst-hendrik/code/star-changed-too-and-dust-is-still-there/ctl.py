"""Same NEOWISE steps on field stars of similar brightness (13.2-13.9 in W1), and on the star in 2010"""
import numpy as np,pandas as pd
f=lambda v:np.nan if v=='null' else float(v);R=[]
L=open('nbr.tbl').read().split('\n');H=[c.strip() for c in [l for l in L if l[:1]=='|'][0].strip('|').split('|')];print(H)
for l in L:
    if l and l[0] not in'\\|':
        p=l.split();R.append((*map(f,(p[13],p[14])),*map(f,(p[0],p[1],p[4],p[5],p[6],p[7],p[8],p[9],p[10]))))
d=pd.DataFrame(R,columns='a1 a2 ra dec mjd w1 e1 w2 e2 c1 c2'.split());d=d[(d.c1<3)&(d.c2<3)&d.e2.notna()]
cd=np.cos(np.radians(60.669));d['X']=(d.ra-92.5951)*cd*3600;d['Y']=(d.dec+60.66866)*3600
C=[]
q=d.copy()
while len(q)>400:
    x,y=q.X.iloc[0],q.Y.iloc[0];k=np.hypot(q.X-x,q.Y-y)<4;x,y=q.X[k].median(),q.Y[k].median();k=np.hypot(q.X-x,q.Y-y)<3;k.iloc[0]=True;s=q[k];q=q[~k]
    if len(s)>700:C.append((np.hypot(x,y),s))
print(len(C),'stars, W1 %.2f to %.2f'%(min(s.a1.median() for r,s in C),max(s.a1.median() for r,s in C)));o1=[];o2=[];yr=lambda m:2000+(m-51544.5)/365.25
for r,s in C:
    if r<3:continue
    h=(yr(s.mjd)*2).round();a,b=s.w1.groupby(h).median(),s.w2.groupby(h).median();o1.append(a-a.median());o2.append(b-b.median())
Q=np.array([(s.w1.median(),s.w1.median()-s.a1.median(),s.w2.median()-s.a2.median()) for r,s in C if r>3]);print('NEOWISE minus AllWISE, middle and spread of %d stars: W1 %.3f %.3f  W2 %.3f %.3f'%(len(Q),*[g(Q[:,j]) for j in(1,2) for g in(np.nanmedian,lambda v:1.48*np.nanmedian(abs(v-np.nanmedian(v))))]))
n1=[];n2=[]
for r,s in C:
    if r<3:continue
    h=(yr(s.mjd)*2).round();n1.append(s.groupby(h).w1.median()-s.a1.median());n2.append(s.groupby(h).w2.median()-s.a2.median())
n1,n2=pd.DataFrame(n1),pd.DataFrame(n2);ok=n1.count()>20;Z=pd.DataFrame(dict(z1=n1.median(),s1=1.48*(n1-n1.median()).abs().median(),z2=n2.median(),s2=1.48*(n2-n2.median()).abs().median(),n=n1.count()))[ok].rename(index=lambda v:v/2);print('NEOWISE minus AllWISE by half year');print(Z.round(3).to_string());Z.to_csv('zero.csv')
A1,A2=n1.values[:,ok.values],n2.values[:,ok.values];u=A1-A2;u=u-np.nanmedian(u,axis=1)[:,None];big=np.where(np.isfinite(u),abs(u),0);G=Z[Z.n>30];c1=np.polyfit(G.index-2019,G.z1,1);c2=np.polyfit(G.index-2019,G.z2,1);np.savetxt('zero.txt',[c1,c2]);print('straight line: W1 %.4f per year, %.4f in 2019; W2 %.4f, %.4f'%(*c1,*c2));big=big[:,Z.n.values>30];print('largest colour change per star',np.sort(np.max(big,axis=1)).round(3))
o1,o2=pd.DataFrame(o1),pd.DataFrame(o2);print('half year: median change of all stars and spread, W1, W2');print(pd.DataFrame(dict(m1=o1.median(),s1=1.48*(o1-o1.median()).abs().median(),m2=o2.median(),s2=1.48*(o2-o2.median()).abs().median(),n=o1.count())).rename(index=lambda v:v/2).round(3).to_string());
m=[]
for l in open('mep.tbl'):
    if l[0] in'\\|':continue
    p=l.split();m.append([f(v) for v in p[4:9]])
m=np.array(m);print('2010 epochs:',[(round(yr(np.median(m[k,0])),2),k.sum(),round(np.nanmedian(m[k,1]),3),round(np.nanmedian(m[k,3]),3)) for k in [(np.floor((yr(m[:,0]))*2)==u) for u in sorted(set(np.floor(yr(m[:,0])*2)))]])
