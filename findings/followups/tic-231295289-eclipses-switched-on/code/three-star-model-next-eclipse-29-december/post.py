import sys,json,multiprocessing as mp
from held import *
X=np.concatenate([np.load(f'mc_B_{s}.npz')['x'][200::4].reshape(-1,19) for s in 'pm']);g=np.random.default_rng(3);X=X[g.choice(len(X),200,replace=False)]
def one(p):
    ec,V,sn=sim(p,t1=9600,h=.15);F,R,f=lights(p);D_,W=depths(ec,R,f);q=ec[:,3]==1;t=ec[:,0];o={}
    for T in(4386.72,4403.79,4420.91,4438.01):
        i=np.argmin(abs(t-T)+99*(~q));o[f'main{T}']=(t[i],D_[i],W[i])
    for T in(4409.86,4426.88):i=np.argmin(abs(t-T)+99*q);o[f'sec{T}']=(t[i],D_[i],W[i])
    on=lambda k,th:(t[k&(D_>th)].min() if (k&(D_>th)).any() else np.nan,t[k&(D_>th)].max() if (k&(D_>th)).any() else np.nan)
    o['on']=(*on(q&(t<4300),1),*on(~q&(t<4300),1));o['off']=(t[(t>4300)&(D_<1)&q].min() if ((t>4300)&(D_<1)&q).any() else np.nan,)
    b=np.pi*0;s=state(p);d=lambda a,b_:np.array(s[a:a+3])-np.array(s[b_:b_+3]);r1,v1=d(3,0),d(12,9);m=p[:3];m12=m[0]+m[1];c=(m[0]*np.array(s[0:3])+m[1]*np.array(s[3:6]))/m12;u=(m[0]*np.array(s[9:12])+m[1]*np.array(s[12:15]))/m12
    a=elem(r1,v1,m12);w=elem(np.array(s[6:9])-c,np.array(s[15:18])-u,sum(m));o['par']=(*m,R[0],R[1],*(100*f),a['P'],a['e'],w['P'],w['e'],np.degrees(np.arccos(a['H']@w['H'])),abs(90-np.degrees(a['i'])));
    pl=q&(t>0);o['curve']=[(t[i],D_[i]) for i in np.where(pl)[0]];return o
if __name__=='__main__':
    with mp.Pool(10) as P_:O=P_.map(one,X)
    for k in O[0]:
        if k=='curve':continue
        A=np.array([o[k] for o in O],float);print(k,[tuple(np.round(np.nanpercentile(A[:,j],[2.5,16,50,84,97.5]),4)) for j in range(A.shape[1])],'nan',np.isnan(A).sum(0))
    tg=np.arange(3000,9400,50.);C=np.array([[np.interp(x,[a for a,_ in o['curve']],[b for _,b in o['curve']]) for x in tg] for o in O]);json.dump([[float(x)]+[float(z) for z in np.percentile(C[:,j],[16,50,84])] for j,x in enumerate(tg)],open('curve.json','w'))
    for j in range(0,len(tg),6):print(int(tg[j]),np.percentile(C[:,j],[16,50,84]).round(1),end=' ')
