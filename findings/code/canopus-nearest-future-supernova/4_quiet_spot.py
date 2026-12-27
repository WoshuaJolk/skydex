# where every explosion of the next 10 Myr happens relative to the Sun; compare the Sun's spot with other spots nearby
import simulate,path; from simulate import *; from galaxy import acceleration,start,SUN,R0,Z0,K
def distances_v(ra,dec,plx,pmra,pmdec,rv,tmax=40.,model='A',steps=None,both=False):
    x,v=start(ra,dec,plx,pmra,pmdec,rv); xs=np.array([[-R0,0,Z0]]); vs=SUN[None]*K; x=x+xs; v=v*K+vs; h=path.DT/1000; n=int(min(steps,103)); D=np.empty((n+1,len(x),3),np.float32); D[0]=(x-xs)*1000; a,b=acceleration(x,model),acceleration(xs,model)
    for i in range(n):
        v=v+a*h/2; vs=vs+b*h/2; x=x+v*h; xs=xs+vs*h; a,b=acceleration(x,model),acceleration(xs,model); v=v+a*h/2; vs=vs+b*h/2; D[i+1]=(x-xs)*1000
    return D
N=300; P=[]
def at_v(D,t):
    i=np.clip(np.round(t/path.DT).astype(int),0,len(D)-1); V=D[i,np.arange(D.shape[1])]; P.append(V); return np.linalg.norm(V,axis=1)
simulate.distances,simulate.at=distances_v,at_v; o,T,D=run(N=N); V=np.full((len(o),N,3),np.nan,np.float32); k=0
for i in range(len(o)):
    if o.d50.notna()[i]: V[i]=P[k]; k+=1
assert k==len(P); m=T<10; V[~m]=np.nan; n=lambda c,r:(np.linalg.norm(V-np.array(c),axis=2)<r).sum(0).mean()
print('average number of explosions in 10 Myr within r pc of the Sun:',{r:round(float(n((0,0,0),r)),3) for r in (50,75,100,125,150,200,300,400,500,1000)})
z=V[...,2][m&(np.linalg.norm(V[...,:2],axis=2)<500)]; print('height of explosions relative to Sun: median, 16-84%',np.percentile(z,[50,16,84]).round())
rng=np.random.default_rng(2); s=n((0,0,0),100); s150=n((0,0,0),150)
for R in (250,400,600):
    q=[]; q2=[]
    for _ in range(500):
        a,b=rng.uniform(0,2*np.pi),R*np.sqrt(rng.uniform()); c=(b*np.cos(a),b*np.sin(a),0); q.append(n(c,100)); q2.append(n(c,150))
    q,q2=np.array(q),np.array(q2); print(f'spots within {R} pc: average within 100 pc {q.mean():.2f} (Sun {s:.2f}), share of spots quieter than ours {(q<s).mean():.2f}; within 150 pc average {q2.mean():.2f} (Sun {s150:.2f}), quieter {(q2<s150).mean():.2f}',flush=True)
