"""Forecast of both eclipses 2027-2030 against the entry's steady clock, and the plot data"""
from joint import *
import datetime,json
from multiprocessing import Pool
R=pickle.load(open('scan1.pkl','rb'));B1=min(R,key=lambda r:r[1])[2];B2=min((r for r in R if r[0][0]<90),key=lambda r:r[1])[2]
def go(p):
    e,_=sim(p,t0=1590.,t1=5900.);o=[]
    for w,s,of in((1,e[:,3]==1,0),(2,e[:,3]==0,PH)):
        q=e[s];n=np.round((q[:,0]-T0)/P-of+(.02 if w==2 else 0));o.append((n,(q[:,0]-T0-(n+of)*P)*1440,q[:,1]*215.032))
    return o
if __name__=='__main__':
    x=fit(B1,None,20);y=fit(B2,None,20);g=np.random.default_rng(1);S=[]
    for z,n in((x,40),(y,20)):C=np.linalg.pinv(z[3].jac.T@z[3].jac);S+=[z[1]]+[z[1]+g.multivariate_normal(np.zeros(19),C)*SC for _ in range(n)]
    with Pool(8) as q:A=q.map(go,S)
    for w in(0,1):
        n=A[0][w][0]
        for i,k in enumerate(n):
            t_=T0+(k+(PH if w else 0))*P
            if 4400<t_<5880 and (t_<4760 or k%6==0):
                v=np.array([a[w][1][a[w][0]==k][0] for a in A]);print('main  ' if w==0 else 'second',(datetime.datetime(2014,12,8,12)+datetime.timedelta(days=t_)).strftime('%Y-%m-%d %H:%M'),'shift %+.1f +- %.1f min; range %.1f to %.1f'%(v[0],v.std(),v.min(),v.max()))
    yr=lambda t:round(2014+(t+341.5)/365.25,3);J=dict(m=[[yr(a),round(b,2)] for a,b in zip(tt[w1],D.late_min[w1])],s=[[yr(a),round(b,2)] for a,b in zip(tt[~w1],D.late_min[~w1])],)
    for w,nm in((0,'mm'),(1,'ms')):J[nm]=[[yr(T0+(k+(PH if w else 0))*P),round(float(v),2)] for k,v in list(zip(A[0][w][0],A[0][w][1]))[::3]]
    json.dump(J,open('plot.json','w'));print({k:len(v) for k,v in J.items()})
