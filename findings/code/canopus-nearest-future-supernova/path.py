# distance between a star and the Sun, every 0.1 million years into the future, in a model of the Milky Way
import numpy as np; from galaxy import acceleration,start,SUN,R0,Z0,K
DT=.1
def distances(ra,dec,plx,pmra,pmdec,rv,tmax=40.,model='A',steps=None,both=False):
    x,v=start(ra,dec,plx,pmra,pmdec,rv); xs=np.array([[-R0,0,Z0]]); vs=SUN[None]*K; x=x+xs; v=v*K+vs; h=DT/1000; n=int(tmax/DT) if steps is None else steps; D=np.empty((n+1,len(x)),np.float32); D[0]=np.linalg.norm(x-xs,axis=1)*1000; sgn=1
    a,b=acceleration(x,model),acceleration(xs,model)
    for i in range(n):
        v=v+a*h/2; vs=vs+b*h/2; x=x+v*h; xs=xs+vs*h; a,b=acceleration(x,model),acceleration(xs,model); v=v+a*h/2; vs=vs+b*h/2; D[i+1]=np.linalg.norm(x-xs,axis=1)*1000
    return D
def at(D,t):
    i=np.clip(t/DT,0,len(D)-1.001); j=i.astype(int); f=i-j; k=np.arange(D.shape[1]); return D[j,k]*(1-f)+D[j+1,k]*f
