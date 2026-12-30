"""Star 1525: is there another orbit in the positions? Period search on the raw passes, full fit, sizes; shuffled leftovers as control. Same for star 3427."""
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9)
S={'f':'152503091702757632','g':'3427396997566485504'}
def load(k):d=reduce_epochs(list(csv.DictReader(open(f'ea/{S[k]}.csv'))));return {x:np.array(d[x],float) for x in('t','psi','y','s','f')}
def base(d):a,b=np.sin(d['psi']),np.cos(d['psi']);return np.array([a,b,a*d['t'],b*d['t'],d['f']]).T
def orb(q,d,y,s):
    P,e,T=q;E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);a,b=np.sin(d['psi']),np.cos(d['psi']);A=np.c_[base(d),b*X,a*X,b*Y,a*Y]/s[:,None];p=np.linalg.lstsq(A,y/s,rcond=None)[0];return y/s-A@p,p
def size(p):A,B,F,G=p[5:9];u=(A*A+B*B+F*F+G*G)/2;v=A*G-B*F;a=np.sqrt(u+np.sqrt(max(u*u-v*v,0)));return a,np.degrees(np.arccos(np.clip(v/a**2,-1,1)))
G_=np.geomspace(12,4000,2500)/365.25
def per(a):d,y,s=a;v=np.array([np.sum(orb((x,0,0),d,y,s)[0]**2) for x in G_]);return v
def full(d,y,s,P0):
    b=None
    for e in(.1,.5):
        for f in np.arange(0,1,.2):
            r=least_squares(lambda q:orb((q[0],min(max(q[1],0),.93),q[2]),d,y,s)[0],(P0,e,f*P0),bounds=([P0*.7,0,-40],[P0*1.4,.93,40]),x_scale=(P0*.02,.05,P0*.05),max_nfev=40)
            if b is None or 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return b
if __name__=='__main__':
    for k in S:
        d=load(k);A=base(d)
        for it,s in(('catalogue errors',np.hypot(d['s'],.02)),):
            p=np.linalg.lstsq(A/s[:,None],d['y']/s,rcond=None)[0];r0=(d['y']-A@p)/s;v=per((d,d['y'],s));o=v.argsort();pk=[]
            for j in o:
                if all(abs(np.log(G_[j]/G_[i]))>.06 for i in pk):pk.append(j)
                if len(pk)==5:break
            print(k,it,'passes',len(s),'no orbit chi2 %.0f'%(r0@r0),'best round orbits',[(round(G_[j]*365.25,1),round(v[j])) for j in pk])
            for j in pk[:3]:c,q=full(d,d['y'],s,G_[j]);p2=orb(q,d,d['y'],s)[1];print('    full fit P %.1f d e %.2f size %.3f mas tilt %.0f chi2 %.0f'%(q[0]*365.25,q[1],*size(p2),c))
            rng=np.random.default_rng(2);C=[]
            for _ in range(24):z=r0[rng.permutation(len(s))]*s+A@p;C.append((d,z,s))
            with Pool(8) as pp:m=np.array([x.min() for x in pp.map(per,C)])
            print('    shuffled leftovers: best round orbit chi2 lowest %.0f, median %.0f'%(m.min(),np.median(m)))
        i=np.argsort(-abs(r0))[:6];print('    largest leftovers (sigma)',[(round(2017.5+d['t'][a],2),round(r0[a],1)) for a in i])
