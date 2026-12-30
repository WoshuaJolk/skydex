"""Control stars (ctl.csv single stars, be.csv other Be stars): the same tests as for HD 259440. Arguments: list file; 'noise' adds 30 uas of noise per passage.
Then the orbit of HD 259440 planted in the single stars for companions of 1.4 and 3 suns (Be star 16 suns, tilt from the measured K, random node)."""
from hd import *
import sys
from multiprocessing import Pool
PG2=1/np.linspace(1/2500,1/40,450);S=SOL['SALT+C12'];S2=SOL['SALT+M18'];q=.4216-ZP;MM=np.array([.5,1,1.4,2,2.5,3,4,5])
NZ=len(sys.argv)>2
def one(i):
    try:d=ld(i)
    except Exception:return None
    if d is None:return None
    if NZ:d['y']=d['y']+np.random.default_rng(int(i)%2**30).normal(0,.03,len(d['y']))     # as noisy as HD 259440
    r=[]
    for P,e,T,w,K,sK in(S,S2):O=cols(d,P,e,T);b0,b=like(d,O,combos(np.radians(w)));r+=[b0-b[0],b[2]*1e3,b[1]*1e3]
    g=np.array([b0-like(d,cols(d,P,0.,J))[1][0] for P in PG2]);r+=[g.max(),PG2[g.argmax()],max(b0-like(d,cols(d,P,0.,J))[1][0] for P in(311,317.3))]
    u=np.random.default_rng(int(i)%2**31)
    for (P,e,T,w,K,sK) in(S,S2):
        O=cols(d,P,e,T);V=combos(np.radians(w));sz=np.array([size(m,16,P)*q for m in MM])
        for m in(1.4,3.):
            a=size(m,16,P);si=min(1,K/(a/(P/365.25)/np.sqrt(1-e*e)*KM));ci=u.choice([-1,1])*np.sqrt(1-si*si);o=u.uniform(0,2*np.pi);c,s,C,Z=np.cos(np.radians(w)),np.sin(np.radians(w)),np.cos(o),np.sin(o);y=d['y']+O@np.array([c*Z+s*C*ci,-s*Z+c*C*ci,c*C-s*Z*ci,-s*C-c*Z*ci])*a*q
            b0,b=like(d,O,V,y);p=prof(d,O,V,sz,y);Kp=np.array([x/q*np.sqrt(1-CI**2)/(P/365.25)/np.sqrt(1-e*e)*KM for x in sz]);pk=(p+((Kp-K)/sK)**2).min(1);r+=[b0-b[0],b[2]*1e3,p.min(1)[5]-b[0],pk[5]-pk.min(),MM[pk.argmin()]]
    return [i,len(d['y'])]+r
H=['id','n']+[a+b for b in('C','M') for a in('gain','size','noise')]+['blind','blindP','at317']+[f'{a}{m}{b}' for b in('C','M') for m in('14','30') for a in('pg','ps','p3','pk3','pm')]
if __name__=='__main__':
    f=sys.argv[1];I_=[r['id'] for r in csv.DictReader(open(f))]
    with Pool(9) as p:R=[r for r in p.map(one,I_,chunksize=1) if r]
    csv.writer(open(f.replace('.csv','_noise.csv' if NZ else '_res.csv'),'w')).writerows([H]+R);print(f,len(I_),'stars',len(R),'usable')
