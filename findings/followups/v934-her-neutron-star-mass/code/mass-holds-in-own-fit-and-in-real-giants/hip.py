"""Hipparcos against the orbit: mean motion 1991-2016 and motion of 1991 (HGCA, Brandt 2021), not used in the fit"""
from v934 import *
d=ld(I);r=speeds();d['ja']=.05;q=np.load('q.npy');noise(q,d,r)
R=open('hgca.txt').read().split('\n');h=R[0].split('\t');x=dict(zip(h,[z.strip() for z in R[3].split('\t')]));g=lambda k:float(x[k])
def off(q,T):    # RA, Dec of the star on its orbit (mas) at year T
    e=dict(t=np.array(T)-2017.5);o=[]
    for ps in(np.pi/2,0.):e['psi']=np.full(len(T),ps);o.append(sky(q,e)*q[6]*q[7])
    return np.array(o)
def pred(q,d,r):
    p=parts(q,d,r)[2];a,b,H=[],[],[]
    for i,(eg,eh) in enumerate(((g('EpochRAgaia'),g('EpochRAhip')),(g('EpochDEgaia'),g('EpochDEhip')))):
        # Hipparcos: straight line through 1990.0-1993.2; Gaia position: straight line through 2014.6-2017.4 (EDR3)
        t=np.linspace(1990.0,1993.2,40);o=off(q,t)[i];H1=np.polyfit(t-eh,o,1);t2=np.linspace(2014.6,2017.4,40);G1=np.polyfit(t2-eg,off(q,t2)[i],1);a.append(p[2+i]+(G1[1]-H1[1])/(eg-eh));b.append(p[2+i]+H1[0]);H.append(p[2+i]+G1[0])
    return np.array(a),np.array(b),np.array(H),p[2:4]
if __name__=='__main__':
    hg,hp,ga,cm=pred(q,d,r);print('centre of mass motion',np.round(cm,2));from ctl import boot,fit
    S=[]
    for s in range(30):
        e=dict(d);rr=dict(r);a=parts(q,d,r);u=np.random.default_rng(s);sa=np.hypot(d['s'],d['ja']);sv=np.hypot(r['s'],r['j'][r['g']]);e['y']=d['y']-a[0]*sa+u.normal(0,1,len(sa))*sa;rr['v']=r['v']-a[1]*sv+u.normal(0,1,len(sv))*sv;c,y=fit(q,e,rr,20);S.append(np.concatenate(pred(y,e,rr)[:3]))
    S=np.std(S,0)
    for n,v,k,i in(('mean 1991-2016',hg,('pmRAhg','pmDEhg','e_pmRAhg','e_pmDEhg'),0),('Hipparcos 1991',hp,('pmRAhip','pmDEhip','e_pmRAhip','e_pmDEhip'),2),('Gaia EDR3 2016',ga,('pmRA','pmDE','e_pmRA','e_pmDE'),4)):print('%-16s orbit %.2f+-%.2f %.2f+-%.2f | seen %.2f+-%.2f %.2f+-%.2f | difference %+.2f %+.2f'%(n,v[0],S[i],v[1],S[i+1],g(k[0]),g(k[2]),g(k[1]),g(k[3]),g(k[0])-v[0],g(k[1])-v[1]))
