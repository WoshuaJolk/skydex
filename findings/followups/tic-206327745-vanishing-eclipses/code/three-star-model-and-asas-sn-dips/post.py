"""Seasons of eclipses, masses, tilt, and blind predictions, from the samples"""
import sys,json,multiprocessing as mp
from held import *
from datetime import datetime,timedelta
yr=lambda t:2014+(t+341.5)/365.25
TT=[2509.667,2864.711,2886.767,3108.770,3818.870,3885.420,4018.6,4174.0]
def one(p):
    ec,V,sn=sim(p,t0=-9000.,t1=46000.,h=.4);F,R,f=lights(p);D_,W=depths(ec,R,f);o={}
    for fr,nm in((1,'main'),(0,'second')):
        k=(ec[:,3]==fr)&(D_>(1 if fr else .3));t=ec[k,0];s=[]
        if len(t):
            cut=np.where(np.diff(t)>400)[0];a=np.r_[0,cut+1];b=np.r_[cut,len(t)-1];s=[(yr(t[i]),yr(t[j]),float(D_[k][i:j+1].max())) for i,j in zip(a,b)]
        o[nm]=s
    m=p[:3];st=state(p);A=lambda i,s=st:np.array(s[i:i+3]);m12=m[0]+m[1]
    def el(s):
        a=elem(A(3,s)-A(0,s),A(12,s)-A(9,s),m12);c=(m[0]*A(0,s)+m[1]*A(3,s))/m12;u=(m[0]*A(9,s)+m[1]*A(12,s))/m12;w=elem(A(6,s)-c,A(15,s)-u,sum(m));return a,w
    a,w=el(st);im=np.degrees(np.arccos(a['H']@w['H']));o['par']=[*m,R[0],R[1],*(100*f),a['e'],w['P'],w['e'],im];o['held']=list(light(p,TT));k=(ec[:,3]==1)&(D_>.3)&(ec[:,0]>1500)&(ec[:,0]<4400);o['now']=[(t,d,x) for t,d,x in zip(ec[k,0],D_[k],W[k])];return o
if __name__=='__main__':
    q=lambda x:tuple(float(a) for a in np.round(np.percentile(x,[2.5,16,50,84,97.5]),3))
    for mode in(sys.argv[1] if len(sys.argv)>1 else 'NY'):
        z=np.load(f'mc_{mode}.npz')['x'];X=z[len(z)//3:].reshape(-1,19);g=np.random.default_rng(2);X=X[g.choice(len(X),300,replace=False)]
        with mp.Pool(6) as P_:O=P_.map(one,X,chunksize=5)
        print('=====',mode,z.shape);pr=np.array([o['par'] for o in O]);H=np.array([o['held'] for o in O])
        for j,n in enumerate(['mA','mB','mC','RA','RB','light A %','light B %','light C %','e pair','P wide','e wide','mutual tilt']):print('  %-12s'%n,q(pr[:,j]))
        print('  light loss at ASAS-SN visits');[print('   ',t,q(H[:,j]),'share above 2%%: %.2f'%(H[:,j]>2).mean()) for j,t in enumerate(TT)]
        for nm in('main','second'):
            cur=[[s for s in o[nm] if s[0]<2024.5 and s[1]>2023] for o in O];nx=[[s for s in o[nm] if s[0]>2027] for o in O];pv=[[s for s in o[nm] if s[1]<2020] for o in O]
            c=np.array([s[0] for s in cur if s]);print(' ',nm,'this season: start',q(c[:,0]),'end',q(c[:,1]),'peak',q(c[:,2]))
            n=np.array([s[0] for s in nx if s]);print('    next: in %d of %d'%(len(n),len(O)),'start',q(n[:,0]) if len(n) else '','end',q(n[:,1]) if len(n) else '');b=np.array([s[-1] for s in pv if s]);print('    previous since 1990: in %d'%len(b),'start',q(b[:,0]) if len(b) else '','end',q(b[:,1]) if len(b) else '')
        json.dump([o['now'] for o in O[:60]],open(f'now_{mode}.json','w'));json.dump([[o['main'],o['second']] for o in O],open(f'seasons_{mode}.json','w'))
