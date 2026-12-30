"""light.py: after dot.py: light at the explosion's place in F210M, two star images at fixed places (explosion, older dot) on a flat ground, before and after. Shape: the explosion itself in F200W, a little broadened. Errors: the same fit at random places around (middle deviation, so that galaxies there don't count). Then planted explosions beside the dot."""
import numpy as np,dot as o; from scipy.ndimage import gaussian_filter,shift; from dot import SN
Z=np.load('dot.npz'); g=Z['g']; sn=Z['sn']; old=Z['old']; S=o.S; X,Y=np.meshgrid(g,g); E=o.E; OFF={e:Z['off_'+'_'.join(e)] for e in E}
D=Z['f200w_2026-01']-Z['f200w_2024-01']; R=np.hypot(X-sn[0],Y-sn[1]); D=D-np.median(D[(R>.3)&(R<.45)]); D[R>.3]=0; D=shift(D,(-sn[1]/S,-sn[0]/S),order=3)
def shape(b): q=gaussian_filter(D,(.036*np.sqrt((2.1/2)**2-1)/S) if b=='f210m' else 0.); return q/(q.sum()*S*S)
def at(b,p): return shift(shape(b),(p[1]/S,p[0]/S),order=3)
def fit(z,b,places,r=.28,c=None):
    c=np.mean(places,0) if c is None else c; k=np.isfinite(z)&(np.hypot(X-c[0],Y-c[1])<r); M=np.column_stack([at(b,p)[k] for p in places]+[np.ones(k.sum())]); q=np.linalg.lstsq(M,z[k],rcond=None)[0]; return q[:-1]
two=[sn,old]; rng=np.random.default_rng(8); res={}
for e in E:
    z=Z['_'.join(e)]; q=fit(z,e[0],two); N=[]
    for _ in range(900):
        x,y=SN[0]+rng.uniform(-9,9),SN[1]+rng.uniform(-4,9); c=o.cut(*e,x,y,dx=OFF[e][0],dy=OFF[e][1])
        c[~np.isfinite(z)]=np.nan                                       # the same part of the field as at the place itself
        if np.isfinite(c).sum()<.99*np.isfinite(z).sum(): continue
        N.append(fit(c,e[0],two))
    N=np.array(N); m=np.median(N,0); s=1.48*np.median(abs(N-m),0); res[e]=(q,s); print(e,'covered %.2f'%np.isfinite(z).mean(),'| explosion %.0f +- %.0f nJy | older dot %.0f +- %.0f | random places %d'%(q[0],s[0],q[1],s[1],len(N)),flush=True)
a,b=Z['f210m_2025-11'],Z['f210m_2026-12']; d=b-a; one=fit(d,'f210m',[sn],r=.2,c=sn); N=[]
for _ in range(1200):
    x,y=SN[0]+rng.uniform(-9,9),SN[1]+rng.uniform(0,9); c=o.cut('f210m','2026-12',x,y,dx=OFF[E[4]][0],dy=OFF[E[4]][1])-o.cut('f210m','2025-11',x,y,dx=OFF[E[3]][0],dy=OFF[E[3]][1]); c[~np.isfinite(d)]=np.nan
    k=np.isfinite(c); 
    if k.sum()<.98*np.isfinite(d).sum(): continue
    N.append(fit(c,'f210m',[sn],r=.2,c=sn)[0])
N=np.array(N); s=1.48*np.median(abs(N-np.median(N))); print('December minus November, both F210M, one star at the explosion: %.0f +- %.0f nJy (%d empty places)'%(one[0],s,len(N)),'; at the older dot: %.0f'%fit(d,'f210m',[old],r=.2,c=old)[0])
P=[fit(d+at('f210m',sn)*39-np.nan_to_num(at('f210m',sn)*one[0]),'f210m',[sn],r=.2,c=sn)[0]]; print('39 nJy planted there come back as %.0f'%P[0]); print('of the empty places at or above 39:',(N>=39).sum(),'; limit 95%%: %.0f nJy = %.2f AB'%(one[0]+1.645*s,31.4-2.5*np.log10(one[0]+1.645*s)))
f=lambda n:31.4-2.5*np.log10(n); print('older dot F200W %.0f, F210M %.0f nJy; page: 27.41 AB = %.0f nJy'%(res[E[0]][0][1],res[E[3]][0][1],10**((31.4-27.41)/2.5)))
