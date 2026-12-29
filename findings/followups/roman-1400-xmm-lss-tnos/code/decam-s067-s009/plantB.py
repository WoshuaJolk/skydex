"""Many planted objects, searched only near their own path (a full search can only score higher). Threshold = best control of the full search."""
from runB import *; i,th,n=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); mags=[float(m) for m in sys.argv[4].split(',')]; nb.set_num_threads(3); from mins import info_min
o,F,M,T,buf,meta,s,ng=prep(i); G=Grid(o,F,T); mins=info_min(G.K,G.Q,G.ch,meta,s,buf,PX); w=np.exp(-.5*G.ch); w/=w.sum(); rng=np.random.default_rng(11); fw=np.array([m['fwhm'] for m in M]); res={r:[] for r in mags}; cov=[]
for t in range(n):
    k=rng.choice(len(G.Q),p=w); p=G.path(G.Q[k])[0]+rng.standard_normal(2).clip(-2,2)@G.K.D; near=np.where((abs(G.Q[:,0]/G.Q[k,0]-1)<3e-4)&(abs(G.Q[:,1]-G.Q[k,1])<4e-5))[0]; P0=G.path(G.Q[near]); B=[]
    for m in range(len(meta)):
        j,lx,ly,nx,ny,st=meta[m]; X,Y=p[2*j]/PX-lx,p[2*j+1]/PX-ly; x0,y0=int(X),int(Y); ya,xa=max(0,y0-9),max(0,x0-9); yy,xx=np.mgrid[ya:max(ya,min(ny,y0+10)),xa:max(xa,min(nx,x0+10))]; ix=st+yy*nx+xx
        if ix.size: B.append((m,ix,np.hypot(xx-X,yy-Y),buf[ix].copy()))
    I=sum(s[m]**2 for m,ix,d,v in B if (d<.8).any() and v[d<.8].any()); cov.append(I>mins)
    for r in mags:
        for m,ix,d,v in B: buf[ix]=np.where(v!=0,np.clip(v+s[m]*10**(-.4*(r-25))*np.exp(-d**2/(4*(fw[m]/2.355/PX)**2)),-3.5,3.5),0)
        res[r].append(float(scan3(P0,G.off,G.K.D,buf,meta,s,ng,PX,mins,0.,0.,3.5)[0].max()) if len(P0) else -9)
        for m,ix,d,v in B: buf[ix]=v
c=np.array(cov); print(i,'planted',n,'on paths with enough images',c.sum())
for r in mags: z=np.array(res[r]); print('  r',r,'recovered',(z>th).sum(),'of all',n,'; of those with enough images',(z[c]>th).sum(),'/',c.sum(),'median score there %.2f'%np.median(z[c]))
