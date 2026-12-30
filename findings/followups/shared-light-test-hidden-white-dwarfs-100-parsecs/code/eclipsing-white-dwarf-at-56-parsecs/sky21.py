# sky orbits of all 21 stars from Gaia's single visits; period, phase and shape from the velocities, tilt and node free
import re,csv,json,os,sys,numpy as np,red
from concurrent.futures import ProcessPoolExecutor
from screen import orbit,comp,NS
L=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M); CAT={r['gaia_dr4']:r for r in csv.DictReader(open('src/position_orbits.csv'))}; GS={r['source_id']:r for r in csv.DictReader(open('gs.csv'))}
H=lambda v:[round(float(x),3) for x in np.percentile(v,[2.5,16,50,84,97.5])]
def XY(b,P,Tp,e):
    M=2*np.pi*(b-Tp)/P; E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def lay(d): s,c=np.sin(d['psi']),np.cos(d['psi']); return s,c,np.c_[s,c,d['f'],s*d['t'],c*d['t']],2455197.5+(d['t']+7.5)*365.25-2457000
def wls(Y,y,w): A=Y*w[:,None]; C=np.linalg.inv(A.T@A); p=C@(A.T@(y*w)); return p,C,(y-Y@p)*w
def fit(d,P,Tp,e):
    s,c,X,b=lay(d); x,z=XY(b,P,Tp,e); Y=np.c_[X,c*x,s*x,c*z,s*z]; n=.05   # A,B,F,G
    for _ in range(40):
        w=1/np.hypot(d['s'],n); p,C,r=wls(Y,d['y'],w); g=abs(r)<4.5; w=w*g; p,C,r=wls(Y,d['y'],w); n=max(1e-3,n*np.sqrt((r[g]**2).sum()/max(g.sum()-9,1)))
    p0,_,r0=wls(X,d['y'],w); return p,C,n,int(g.sum()),(r0**2).sum()-(r**2).sum()
def post(q,C,a1,ea,om,rng,tied,n=250000):
    I=np.linalg.inv(C); keep=[]
    ci=rng.uniform(-1,1,n); W=rng.uniform(0,2*np.pi,n); a=a1*(1+ea*rng.normal(size=n))/np.sqrt(np.clip(1-ci**2,1e-3,1)) if tied else rng.uniform(.3,2.2,n)*a1
    co,so,cW,sW=np.cos(om),np.sin(om),np.cos(W),np.sin(W); m=np.c_[co*cW-so*sW*ci,co*sW+so*cW*ci,-so*cW-co*sW*ci,-so*sW+co*cW*ci]*a[:,None]; l=-.5*np.einsum('ij,jk,ik->i',m-q,I,m-q); p=np.exp(l-l.max()); k=rng.choice(n,3000,p=p/p.sum()); i=np.degrees(np.arccos(ci[k])); return a[k],i,-2*l.max(),1/((p/p.sum())**2).sum()
def run(s):
    rng=np.random.default_rng(int(s)%2**31); f=f'ep/EPOCH_ASTROMETRY.{s}'
    if not os.path.exists(f): return dict(s=s,err='no visits')
    o=orbit(s); n=NS[s]; e=o['e']; om=np.radians(float(n['arg_periastron'] or 0)); Tp=936.875+float(n['t_periastron']); d,_=red.load(f); p,C,ns,N,gain=fit(d,o['P'],Tp,e); q,Q=p[5:],C[5:,5:]; plx=p[2]; a1=o['K']*o['P']*86400*np.sqrt(1-e*e)/2/np.pi/1.495979e8*plx; eK=float(n['semi_amplitude_primary_error'])/o['K']
    af,i_f,c1,_=post(q,Q,a1,0,om,rng,False); a,i,c2,ne=post(q,Q,a1,eK,om,rng,True); it=np.minimum(i,180-i); m2=[comp(o['M']*(1+.03*rng.normal()),o['P'],o['K']*(1+eK*rng.normal()),e,np.sin(np.radians(x))) for x in it[:1500]]
    wr=[fit(d,o['P']*(1+x),Tp+rng.uniform(0,o['P']),e)[4] for x in rng.uniform(-.05,.05,40) if abs(x)>.003]; r=dict(s=s,N=N,noise=ns,gain=gain,wrong=max(wr),plx=plx,a1=a1,size=H(af*np.sin(np.radians(i_f))/a1),tilt=H(it),mass=H(m2),chi=c2,ne=ne,imin=float(np.degrees(np.arccos(o['R']/o['a']))))
    if s in CAT: c=float(CAT[s]['inclination_deg']); r['cat']=min(c,180-c); r['ecat']=float(CAT[s]['inclination_error'])
    return r
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(run,L))
    json.dump(R,open('sky21.json','w'))
    for r in R:
        if 'err' in r: print(r); continue
        print(r['s'],'P %.3f'%orbit(r['s'])['P'],'N %d noise %.3f gain %.0f (wrong periods max %.0f) | light orbit size / velocity size'%(r['N'],r['noise'],r['gain'],r['wrong']),r['size'][1:4],'| tilt',r['tilt'],'catalogue %s'%('%.1f+-%.1f'%(r['cat'],r['ecat']) if 'cat' in r else 'NONE'),'eclipse needs >%.1f'%r['imin'],'| mass',r['mass'],'chi2 %.1f'%r['chi'])
