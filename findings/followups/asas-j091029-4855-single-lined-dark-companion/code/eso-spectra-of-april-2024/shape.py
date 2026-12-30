"""a star that fills part of its room, turning once per orbit; how much wider do its lines look than those of a round star of the same volume? Surface by the Roche potential, light darkened toward the edge (0.6) and by gravity (0.32)."""
import numpy as np
def star(q,fill,phase,tilt=90,n=60):   # q = star / partner; distances in units of the orbit; star at 0, partner at x=1
    mu=1/(1+q); pot=lambda x,y,z: q/(1+q)/np.sqrt(x*x+y*y+z*z)+mu/np.sqrt((x-1)**2+y*y+z*z)+.5*((x-mu)**2+y*y)
    x=np.linspace(.05,.95,20001); l1=x[np.argmin(pot(x,0*x,0*x))]
    th=np.arccos(np.linspace(-1,1,2*n+1)[:-1]+1/(2*n)); ph=np.linspace(0,2*np.pi,2*n,endpoint=False); T,F=np.meshgrid(th,ph,indexing='ij'); d=np.stack([np.sin(T)*np.cos(F),np.sin(T)*np.sin(F),np.cos(T)])
    def radius(p0):
        a=np.full(T.shape,1e-3); b=np.full(T.shape,l1)
        for _ in range(45): m=(a+b)/2; up=pot(*(d*m))>p0; a=np.where(up,m,a); b=np.where(up,b,m)
        return a
    pL=pot(l1,0,0); full=radius(pL*(1+1e-9)); vol=lambda r:(np.mean(r**3))**(1/3); lo,hi=pL,pL*4; want=fill*vol(full)
    for _ in range(40):
        m=(lo+hi)/2; r=radius(m)
        if vol(r)>want: lo=m
        else: hi=m
    P=d*r; e=1e-5; G=np.array([(pot(*(P+e*np.eye(3)[i][:,None,None]))-pot(*(P-e*np.eye(3)[i][:,None,None])))/2/e for i in range(3)]); g=np.linalg.norm(G,axis=0); N=-G/g; area=r**2/np.sum(N*d,0)
    a=2*np.pi*phase; s=np.sin(np.radians(tilt)); o=np.array([np.cos(a)*s,-np.sin(a)*s,np.cos(np.radians(tilt))]); mu_=np.tensordot(o,N,1); see=mu_>0
    v=-(P[0]*o[1]-P[1]*o[0])/s; I=np.where(see,area*mu_*(1-.6+.6*mu_)*(g/np.median(g))**.32,0); return v.ravel(),I.ravel(),vol(r)
if __name__=='__main__':
    for fill in (.9,.95,1.):
        for ph,tilt in ((.848,90),(.858,90),(.848,70),(.858,70)):
            v,I,R=star(.36,fill,ph,tilt); k=np.arange(-160,161)*1.; V=v/R*83; h=np.histogram(V,bins=np.arange(-160.5,161.5),weights=I)[0]; c=(h*k).sum()/h.sum(); inst=299792.458/8750/2.3548
            soft=lambda y: np.convolve(y,np.exp(-.5*(np.arange(-60,61)/inst)**2),'same'); H=soft(h/h.sum()); best=[]
            for u in np.arange(70,100,.1):
                z=np.clip(1-((k-c)/u)**2,0,None); t=soft((.8*np.sqrt(z)+.3*np.pi*z)/ (.8*np.sqrt(z)+.3*np.pi*z).sum()); a=(H*t).sum()/(t*t).sum(); best.append(((H-a*t)**2).sum())
            u=np.arange(70,100,.1)[int(np.argmin(best))]; print('fills %.2f'%fill,'phase %.3f'%ph,'tilt %d'%tilt,'round star of the same volume 83, looks like %.1f'%u,'(%.1f percent wider)'%((u/83-1)*100))
