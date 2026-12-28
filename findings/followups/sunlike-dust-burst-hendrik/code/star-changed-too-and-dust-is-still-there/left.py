"""How much warm dust light is left in 2025-26? SPHEREx against the light each star had in 2MASS (1998-2002) and WISE (2010): the star and two neighbours, same steps"""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
d=pd.read_csv('spec_all.csv');h,c,k=6.626e-34,2.998e8,1.381e-23;BB=lambda l,T:l**-3./np.expm1(h*c/(np.asarray(l)*1e-6*k*T))
C=np.loadtxt('cat2.txt');W={0:(13.550,13.578),7:(11.455,11.522),9:(13.957,14.049)};L=np.array([1.235,1.662,2.159,3.353,4.603]);Z=np.array([1594,1024,666.7,309.54,171.79])*1e3
def cm(v):
    v=np.asarray(v);v=v[np.isfinite(v)]
    for _ in range(5):q=np.median(v);v=v[abs(v-q)<3.5*1.48*np.median(abs(v-q))+1e-9]
    return v.mean(),v.std(ddof=1)/len(v)**.5,len(v)
E=[(1.1,1.35),(1.5,1.8),(2.05,2.3),(2.4,2.8),(2.8,3.1),(3.1,3.6),(3.6,4.0),(4.0,4.3),(4.3,4.6),(4.6,4.8),(4.8,5.05)];O={}
for i in(0,7,9):
    F=Z*10**(-.4*np.r_[C[i,2:5],W[i]]);star=lambda l:np.exp(np.interp(np.log(l),np.log(L),np.log(F*L**2)))/l**2
    if i==0:
        far=F[4]*4.603**2
    R=[]
    for a,b in E:
        q=d[(d.what=='s%d'%i)&(d.lam>a)&(d.lam<=b)]
        if len(q)<5:continue
        m,e,n=cm(q.f/star(q.lam));z=d[(d.what.str[0]=='e')&(d.lam>a)&(d.lam<=b)].groupby('what').f.apply(lambda v:cm(v)[0]);l=q.lam.median();s0=float(star(l));R.append((l,n,s0,m*s0,e*s0,(m-1)*s0,float(z.std()),m,np.hypot(e,z.std()/s0)))
    r=pd.DataFrame(R,columns='lam n expected seen err extra empty_sd ratio er'.split());O[i]=r;print('s%d'%i);print(r.round(3).to_string(index=False))
r=O[0];q=r[r.lam>2.3];sc=np.average(r[r.lam<2.3].ratio,weights=r[r.lam<2.3].er**-2.);print('level of star against 2MASS below 2.3 micron %.3f'%sc)
e=np.hypot(q.er*q.expected,.02*q.expected);x=q.extra;f=least_squares(lambda p:(p[0]*BB(q.lam,p[1]*100)/BB(4.6,p[1]*100)-x)/e,[.1,6],bounds=([0,1.5],[2,30]));print('warm dust: %.3f mJy at 4.6, T %.0f K, chi2 %.1f (no dust %.1f) for %d bands'%(f.x[0],f.x[1]*100,2*f.cost,((x/e)**2).sum(),len(q)))
g=np.random.default_rng(1);P=np.array([least_squares(lambda p:(p[0]*BB(q.lam,p[1]*100)/BB(4.6,p[1]*100)-x-g.normal(0,1,len(e))*0-n)/e,[.1,6],bounds=([0,1.5],[2,30])).x for n in(g.normal(0,e) for _ in range(300))]);print('spread',np.percentile(P,[16,84],axis=0).round(3).tolist());print('light at 3.35 micron %.3f'%(f.x[0]*BB(3.353,f.x[1]*100)/BB(4.6,f.x[1]*100)))
# first and second half of the exposures
for nm,z in(('first half',d.mjd<d.mjd.median()),('second half',d.mjd>=d.mjd.median())):
    F=Z*10**(-.4*np.r_[C[0,2:5],W[0]]);u=d[z&(d.what=='s0')&(d.lam>4.0)];st=np.exp(np.interp(np.log(u.lam),np.log(L),np.log(F*L**2)))/u.lam**2;m=cm(u.f-st);print(nm,'mean date %.1f extra at 4-5 micron %.3f +- %.3f mJy (%d)'%(2000+(u.mjd.mean()-51544.5)/365.25,*m))
json.dump({str(i):O[i].round(4).values.tolist() for i in O},open('left.json','w'))
