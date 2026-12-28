# brightest star in the night sky from 5 million years ago to 5 million years from now
from evolve import *; from galaxy import acceleration,start,SUN,R0,Z0,K; import sys
FIX={'alf Lyr':dict(V=-13.9,eV=.9),'alf Cen':dict(m=-.27,P=750.81,eP=.4,A=-3639.95,D=700.40,V=-22.39,eV=.1),'alf CMa':dict(V=-7.7,eV=.3),'alf Ori':dict(P=5.0,eP=.8),
 'rho Ori':dict(P=8.31,eP=.08,A=3.864,eA=.1,D=.393,eD=.1),   # Gaia DR4 orbit solution
 'HIP 25240':dict(V=55.,eV=2.),   # triple star: older speeds agree, Gaia's 80.7 comes from an unlikely orbit
 'HIP 85661':dict(P=11.74,eP=.05),'gam Sct':dict(P=10.15,eP=.1,A=9.48,eA=.5,D=-9.48,eD=.5)}
# log temperature of stars that change within millions of years
EV={'eps CMa':4.34,'bet CMa':4.39,'the Col':4.06,'ksi Per':4.545,'gam Ori':4.34,'alf Ori':3.556,'HIP 30691':3.67,'zet CMa':4.27,'nu. Pup':4.075,'alf Car':3.869,'HIP 35020':4.05,'rho Ori':3.65,'alf Col':4.11,'bet UMi':3.605,'k Car':3.70,'alf Eri':4.18,'zet Vol':3.67,'alf Tau':3.591,'gam Dra':3.597,'HIP 87777':3.64,'gam Mic':3.70,'ups Lib':3.62,'omi Her':4.02,'HIP 26044':3.65,'bet01 Cyg':3.63,'alf Aur':3.72,'alf Boo':3.632,'HIP 87926':3.65,'del Mon':4.0,'HIP 23714':4.05,'HIP 86912':3.66,'HIP 99398':3.65}
BAD={'HIP 83105'}   # catalogue speed of -588 km/s is not real
DT=.002
def path(p,n,sgn,model='A'):
    x,v=start(p['ra0'],p['de0'],p['P'],p['A'],p['D'],p['V']); x0=x.copy(); xs=np.array([[-R0,0,Z0]]); x=x+xs; vs=SUN[None]*K; v=v*K+vs; S=10; h=sgn*DT*S/1000; out=np.empty((n+1,len(x)),np.float32); out[0]=np.linalg.norm(x-xs,axis=1); a,b=acceleration(x,model),acceleration(xs,model); f=(np.arange(1,S+1)/S)[:,None,None]
    for i in range(n//S):
        r0,w0=x-xs,(v-vs)*h; dA=(a-b)*h*h/2; q=r0[None]+w0[None]*f+dA[None]*f**2; out[1+i*S:1+(i+1)*S]=np.sqrt((q**2).sum(2))
        v=v+a*h/2; vs=vs+b*h/2; x=x+v*h; xs=xs+vs*h; a,b=acceleration(x,model),acceleration(xs,model); v=v+a*h/2; vs=vs+b*h/2
    return out*1000
def run(N=200,seed=3,model='A',fix=FIX,drop=(),evo=True,central=False,tmax=5.,lim=.9):
    rng=np.random.default_rng(seed); a=pd.read_csv('all.csv'); a=a[(a.pk<lim)&(a.t.abs()<9)&~a.name.isin(BAD|set(drop))].reset_index(drop=True); a=pd.concat([a]).reset_index(drop=True); n=int(tmax/DT); T=np.concatenate([-np.arange(n,0,-1)*DT,np.arange(n+1)*DT]); ev=np.linspace(-tmax,tmax,101)
    best=np.full((2*n+1,N),99,np.float32); who=np.full((2*n+1,N),-1,np.int16); rec=[]
    for i,r in a.iterrows():
        p={k:r[k] for k in('m','ra0','de0','P','eP','A','eA','D','eD','V','eV')}; p.update(fix.get(r['name'],{})); z=0 if central else 1
        q=dict(ra0=np.full(N,p['ra0']),de0=np.full(N,p['de0']),P=np.maximum(p['P']+z*rng.normal(0,p['eP'],N),.3),A=p['A']+z*rng.normal(0,p['eA'],N),D=p['D']+z*rng.normal(0,p['eD'],N),V=p['V']+z*rng.normal(0,p['eV'],N))
        F,B=path(q,n,1,model),path(q,n,-1,model); d=np.concatenate([B[:0:-1],F]); m=p['m']+5*np.log10(d/(1000/q['P']))
        if evo and r['name'] in EV:
            y,ms=draw(EV[r['name']],.015,p['m']-5*np.log10(100/p['P']),.12,N,rng,ev)
            if y is not None: m=m+np.stack([np.interp(T,ev,np.median(y,0) if central else y[j]) for j in range(N)],1)
        g=m<best; best[g]=m[g]; who[g]=i; med=np.median(m,1); k=np.argmin(med); rec.append((r['name'],p['m'],1000/p['P'],med[k],T[k],np.median(d,1)[k],*np.percentile(m.min(0),[16,84]),*np.percentile(T[m.argmin(0)],[16,84])))
    return T,best,who,a,pd.DataFrame(rec,columns='name now_mag now_pc peak t_peak pc_peak p16 p84 t16 t84'.split())
def reign(T,who,a,step=1):
    names=a.name.values; W=np.array([np.bincount(w[w>=0],minlength=len(a)) for w in who])/who.shape[1]; k=W.argmax(1); o=[]; s=0
    for i in range(1,len(k)+1):
        if i==len(k) or k[i]!=k[s]: o.append((names[k[s]],T[s],T[i-1],W[s:i,k[s]].max(),W[s:i,k[s]].mean())); s=i
    return pd.DataFrame(o,columns='star start end max_chance mean_chance'.split()),W
if __name__=='__main__':
    pd.set_option('display.width',200); pd.set_option('display.max_rows',300)
    T,b,w,a,rec=run(N=1,central=True); r,W=reign(T,w,a); r['mag']=[b[(T>=x)&(T<=y),0].min() for x,y in zip(r.start,r.end)]; print('central values only'); print(r.drop(columns=['max_chance','mean_chance']).round(3).to_string(index=False))
