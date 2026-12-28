"""Period of Gaia DR4 4514970437344875392 from the eclipses of 2015 (Gaia, WISE) and 2023 (ZTF, WISE)"""
import csv,numpy as np,pandas as pd
from astropy.io import ascii
from scipy.optimize import least_squares
R=np.array([(float(x['heliocentric_mjd']),float(x['fading_mag']),float(x['err_mag'])) for x in csv.DictReader(open('ztf_dr24_photometry.csv')) if x['band']=='r' and x['source_id']=='4514970437344875392'])
R=R[(R[:,0]>59900)&(R[:,0]<60200)]
d=pd.read_csv('gaia_visits.csv');t=ascii.read('wise.tbl',format='ipac');T=np.array(t['mjd'],float)
W=[]                                  # WISE: one value per day and band
for b in'12':
    m=np.ma.filled(np.ma.asarray(t[f'w{b}mpro'],float),np.nan);out=(abs(T-57304.7)>5)&(abs(T-60049)>5);o=np.nanmedian(m[out])
    for lo,hi in((57304,57306),(60046,60048),(60049,60052)):
        q=(T>lo)&(T<hi)&np.isfinite(m);W.append((b,T[q].mean(),np.median(m[q])-o,1.25*1.48*np.median(abs(m[q]-np.median(m[q])))/q.sum()**.5,q.sum()));print('W%s %.2f %.3f +- %.3f (%d exposures)'%W[-1])
trap=lambda x,a,b,c,e:np.interp(x,[a,b,c,e],[0,1,1,0])   # part of the full depth; a..e = four contacts
SW=.010                               # floor for one WISE visit, from the neighbour stars
def res(p,P,cols=True):
    a,b,c,e,Dr,D1,D2,DG,DB,DR=p;r=[(R[:,1]-Dr*trap(R[:,0],a,b,c,e))/np.hypot(R[:,2],.012)]
    for w,x,m,s,n in W:r.append([(m-(D1 if w=='1' else D2)*trap(x+(P if x<58000 else 0),a,b,c,e))/np.hypot(s,SW)])
    for k,D in(('G',DG),('BP',DB),('RP',DR)):
        q=d[(d.mjd>57250)&(d.mjd<57350)&d[k].notna()];r.append((q[k]-D*trap(q.mjd+P,a,b,c,e))/np.hypot(q['e'+k],.01))
    r.append([min(0,b-a-3)*5,min(0,c-b-1)*5,min(0,e-c-3)*5]);return np.concatenate([np.asarray(z,float) for z in r])
x0=[60033,60049,60071,60089,.39,.2,.21,.2,.5,.2];G=np.arange(2720,2800.1,.5)
C=np.array([least_squares(res,x0,args=(P,),x_scale=[1,1,1,1]+[.02]*6).cost*2 for P in G]);n=len(res(x0,2767));i=C.argmin();q=least_squares(res,x0,args=(G[i],),x_scale=[1,1,1,1]+[.02]*6).x
print('best period %.1f, chi2 %.1f for %d values'%(G[i],C.min(),n));print('contacts',q[:4].round(1),'middle %.1f'%((q[0]+q[3])/2),'depths r W1 W2 G BP RP',q[4:].round(3))
for nm,k in(('1 sigma',1),('95%',3.84),('99.7%',9)):z=G[C<C.min()+k];print(nm,z.min(),z.max())
for P in(2738,2742,2746,2750,2754,2758,2762,2766,2770,2774,2778):print(P,round(np.interp(P,G,C)-C.min(),1),end='; ')
print();b=least_squares(res,x0,args=(2760.,),x_scale=[1,1,1,1]+[.02]*6).x
np.save('fit.npy',np.r_[q,G[i]])
# can two plain stars give these colours?
f=lambda m:1-10**(-.4*m);L={'BP':.65,'r':.65,'RP':.80,'W1':3.35,'W2':4.6};lost=dict(r=f(q[4]),W1=f(q[5]),W2=f(q[6]),BP=f(q[8]),RP=f(q[9]));print('part of the light that was hidden',{k:round(v,3) for k,v in lost.items()})
B=lambda l,T:1/(np.exp(14388/l/T)-1);best=[]
for T1 in range(2400,6001,100):
    for T2 in range(2400,20001,200):
        y=np.array([lost[k]/(1-lost[k]) for k in L]);j=np.array([B(L[k],T2)/B(L[k],T1) for k in L]);w=1/(.08*y);s=(y*j*w*w).sum()/(j*j*w*w).sum();best.append((((y-s*j)**2*w*w).sum(),T1,T2,s,dict(zip(L,(s*j/(1+s*j)).round(3)))))
print('best two plain stars (8% errors):',min(best,key=lambda z:z[0]))
