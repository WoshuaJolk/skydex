"""Mean motion of the star between old epochs that each period predicts, against UCAC5 (1998.34 to 2015.0) and SPM4 (1972.65 to 2005.4)"""
from fit1 import *
def sky(x,d,tt):     # RA, Dec offset (mas) of the light centre at years tt (from 2017.5), parallax left out
    r=res(x,d,'dark',PR,full=True);p=r[2];e=dict(d);n=len(tt);plx=p[4]+d['zp'];o=[]
    for ps in(np.pi/2,0.):e['t']=tt;e['psi']=np.full(n,ps);o.append(model(x[:7],e,x[7])[0]*plx)
    return np.array([p[0]+p[2]*tt+o[0],p[1]+p[3]*tt+o[1]]),p
def mean(x,d):
    q,p=sky(x,d,np.array([1998.343,2015.0,1972.65,2005.4])-2017.5);u=(q[:,1]-q[:,0])/(2015-1998.343);s=(q[:,3]-q[:,2])/(2005.4-1972.65);return np.r_[u,s,p[2],p[3]]
if __name__=='__main__':
    d=getd();x=np.load('best.npy');d['plx']=1.283
    print('measured  UCAC5 8.4 -17.7 (+-1.0) | SPM4 7.5 -20.3 (+-1.2,1.3)')
    with Pool(9) as p:
        Ps=(7,8,9,10,11,12,13.35,15,18,22,30,45);c=[]
        for P,z in zip(Ps,p.map(one,[(d,[x]+starts(5,P),'dark',None,P) for P in Ps],chunksize=1)):
            m=mean(z[1],d);cu=((m[0]-8.4)**2+(m[1]+17.7)**2)/1.;cs=((m[2]-7.51)/1.23)**2+((m[3]+20.32)/1.31)**2;print('P %5.1f chi2 %.1f companion %.2f | UCAC interval %.2f %.2f cost %.1f | SPM interval %.2f %.2f cost %.1f | own motion %.2f %.2f'%(P,z[0],z[1][6],*m[:2],cu,*m[2:4],cs,*m[4:]))
