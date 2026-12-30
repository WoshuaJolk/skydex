"""The orbit of V934 Her planted in the real Gaia passes of single M giants like it. Do we get the right mass back? (Real surface motion and real Gaia errors of bright stars included.)
Then variants for V934 Her itself."""
from v934 import *
from multiprocessing import Pool
import copy
q0=np.load('q.npy')
def base(d):       # own 5 numbers of a star
    w=1/np.hypot(d['s'],d['ja']);S,C=np.sin(d['psi']),np.cos(d['psi']);A=np.array([S,C,S*d['t'],C*d['t'],d['f']]).T;p=np.linalg.lstsq(A*w[:,None],d['y']*w,rcond=None)[0];return p,d['y']-A@p
def one(i):
    try:d=ld(i)
    except Exception:return None
    if d is None or len(d['y'])<40:return None
    for _ in range(6):
        p,r_=base(d);k=abs(r_)<5*np.hypot(d['s'],1.48*np.median(abs(r_)));
        for j in np.r_[0,np.geomspace(.003,3,160)]:
            d['ja']=j
            if (base(d)[1]**2/(d['s']**2+j*j)).sum()<=len(d['y'])-5:break
        for n in('t','psi','y','s','f'):d[n]=d[n][k]
    p,rs=base(d);own=d['ja'];e=copy.deepcopy(d);e['y']=rs+sky(q0,e)*q0[6]*q0[7]+e['f']*(q0[7]-ZP)
    r=speeds();dd=ld(I);dd['ja']=.05;noise(q0,dd,r);a=parts(q0,dd,r);g=np.random.default_rng(int(i)%2**31);v=r['v'].copy();s=np.hypot(r['s'],r['j'][r['g']]);res=a[1]*s
    for k in range(4):m=np.where(r['g']==k)[0];v[m]=r['v'][m]-res[m]+g.permutation(res[m])
    r['v']=v;c,q=fit(q0,e,r)
    for _ in range(2):noise(q,e,r);c,q=fit(q,e,r)
    P=np.exp(q[0]);return i,len(e['y']),p[4],own,e['ja'],P,q[6]*q[7],q[7],np.degrees(np.arccos(abs(q[5]))),m2(q[6],P,1.6)
def var(a):
    n,kf,zp,mode=a;d=ld(I);r=speeds();d['ja']=.05
    if mode=='norvs':
        for k in('t','v','g','s'):r[k]=r[k][r['g']!=3] if k!='g' else r['g']
        r['g']=r['g'][r['g']!=3]
    if mode in('first','second'):
        m=d['t']<0 if mode=='first' else d['t']>=0
        for k in('t','psi','y','s','f'):d[k]=d[k][m]
    if mode=='nocfa':
        m=r['g']!=0
        for k in('t','v','g','s'):r[k]=r[k][m]
    q=q0;
    for _ in range(3):noise(q,d,r);c,q=fit(q,d,r,60,kf,zp)
    P=np.exp(q[0]);return n,c,d['ja'],P,q[1],np.degrees(np.arccos(abs(q[5]))),q[6]*q[7],q[7],m2(q[6],P,1.6)
def boot(s):       # planted copies of V934 Her with plain noise
    d=ld(I);r=speeds();d['ja']=.05;noise(q0,d,r);a=parts(q0,d,r);g=np.random.default_rng(s);sa=np.hypot(d['s'],d['ja']);sv=np.hypot(r['s'],r['j'][r['g']]);d['y']=d['y']-a[0]*sa+g.normal(0,1,len(sa))*sa;r['v']=r['v']-a[1]*sv+g.normal(0,1,len(sv))*sv;c,q=fit(q0,d,r);return q[6]*q[7],q[7],np.exp(q[0]),m2(q[6],np.exp(q[0]),1.6),q[1],np.degrees(np.arccos(abs(q[5])))
if __name__=='__main__':
    with Pool(9) as p:
        V=[('as published by Gaia',1.,ZP,'')]+[('parallax shift %.3f'%z,1.,z,'') for z in(0.,.03,.08)]+[('speed swing x %.2f'%k,k,ZP,'') for k in(.8,.9,1.1,1.2)]+[('without Gaia speeds',1.,ZP,'norvs'),('without CfA speeds',1.,ZP,'nocfa'),('first half of the passes',1.,ZP,'first'),('second half',1.,ZP,'second')]
        for v in p.map(var,V,chunksize=1):print('%-26s chi2 %.1f noise %.3f P %.2f y e %.3f tilt %.1f orbit %.3f mas parallax %.3f | neutron star %.3f'%v)
        B=np.array(p.map(boot,range(90),chunksize=3));print('plain noise: orbit %.3f +- %.3f mas, parallax %.3f +- %.3f, mass %.3f +- %.3f'%tuple(x for i in(0,1,3) for x in(B[:,i].mean(),B[:,i].std())))
        R=[r['id'] for r in csv.DictReader(open('ctl.csv'))];O=[o for o in p.map(one,R,chunksize=1) if o];print('planted: P %.2f orbit %.3f parallax %.3f tilt %.2f mass %.3f'%(np.exp(q0[0]),q0[6]*q0[7],q0[7],np.degrees(np.arccos(abs(q0[5]))),m2(q0[6],np.exp(q0[0]),1.6)))
        for o in O:print('  %s passes %d own parallax %.2f own noise %.3f mas, after planting %.3f | P %.2f orbit %.3f parallax %.3f tilt %.1f mass %.3f'%o)
        A=np.array([o[1:] for o in O],float);
        for n,j in(('orbit',5),('parallax',6),('tilt',7),('mass',8)):print('   %-9s mean %.3f, median %.3f, scatter %.3f, 16-84%% %.3f to %.3f'%(n,A[:,j].mean(),np.median(A[:,j]),A[:,j].std(ddof=1),*np.percentile(A[:,j],[16,84])))
