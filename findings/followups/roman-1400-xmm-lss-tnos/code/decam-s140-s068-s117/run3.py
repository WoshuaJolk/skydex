import sys; from search import *
@nb.njit(parallel=True,fastmath=True,cache=True)
def scan3(P0,Q,D,buf,meta,s,ng,PX,mins,sx,sy,CL):
    n=len(P0); best=np.full(n,-9.,np.float32); arg=np.zeros(n,np.int64); L=len(meta)
    for i in nb.prange(n):
        for q in range(len(Q)):
            U=0.;W=0.;u=0.;w=0.
            for k in range(L):
                j=meta[k,0]; X=P0[i,2*j]+Q[q,0]*D[0,2*j]+Q[q,1]*D[1,2*j]+sx; Y=P0[i,2*j+1]+Q[q,0]*D[0,2*j+1]+Q[q,1]*D[1,2*j+1]+sy
                a=int(np.floor(X/PX+.5))-meta[k,1]; b=int(np.floor(Y/PX+.5))-meta[k,2]
                if a>=0 and b>=0 and a<meta[k,3] and b<meta[k,4]:
                    v=buf[meta[k,5]+b*meta[k,3]+a]
                    if v!=0.: u+=v*s[k]; w+=s[k]*s[k]
                if k==L-1 or ng[k+1]!=ng[k]:
                    if w>0: z=u/np.sqrt(w); U+=np.sqrt(w)*min(max(z,-CL),CL); W+=w
                    u=0.;w=0.
            if W>mins:
                z=U/np.sqrt(W)
                if z>best[i]: best[i]=z; arg[i]=q
    return best,arg
if __name__=='__main__':
    i,ncon,ninj,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rng=np.random.default_rng(seed); o=objs([i])[i]; F=pickle.load(open(f'fam_{i}.pkl','rb')); T,buf,meta,s,info=pickle.load(open(f'pack_{i}.pkl','rb')); K=Track(o,F,T); Q,ch=K.grid(); off=K.off(); P0=K.poly(Q)@K.K; from mins import info_min; mins=info_min(K,Q,ch,meta,s,buf,PX)
    N=[x[1] for x in info]; od=np.argsort(np.array(N),kind='stable'); meta=meta[od]; s=s[od]; info=[info[k] for k in od]; U=sorted(set(N)); ng=np.array([U.index(x[1]) for x in info])
    go=lambda b,x=0.,y=0.: scan3(P0,off,K.D,b,meta,s,ng,PX,mins,x,y,3.5)
    b,a=go(buf); res=[]
    for k in np.argsort(-b):
        if all(np.abs(P0[k]-P0[r]).max()>3 for r in res): res.append(k)
        if len(res)==4: break
    for k in res: print('score',round(float(b[k]),2),'d',round(1/Q[k,0],3),'vr',round(Q[k,1],6),'dchi2',round(ch[k],2),flush=True)
    np.savez(f'top3_{i}.npz',Q=Q[res],off=off[a[res]],score=b[res])
    def box(k,X,Y,h):
        j,lx,ly,nx,ny,st=meta[k]; x0,y0=int(X/PX-lx),int(Y/PX-ly); ya,xa=max(0,y0-h),max(0,x0-h); yy,xx=np.mgrid[ya:max(ya,min(ny,y0+h+1)),xa:max(xa,min(nx,x0+h+1))]; return xx,yy,X/PX-lx,Y/PX-ly,st+yy*nx+xx
    tr=P0[res[0]]+off[a[res[0]]]@K.D; mb=buf.copy()
    for k in range(len(meta)):
        xx,yy,X,Y,ix=box(k,tr[2*meta[k,0]],tr[2*meta[k,0]+1],10)
        if ix.size: mb[ix[np.hypot(xx-X,yy-Y)<2.5/PX]]=0
    print('masked, unshifted',round(float(go(mb)[0].max()),2),flush=True); C=[]
    for n in range(ncon): r,t=rng.uniform(15,45),rng.uniform(0,6.283); C.append(float(go(mb,r*np.cos(t),r*np.sin(t))[0].max()))
    if C: print('controls',len(C),'median',round(np.median(C),2),'max',round(max(C),2),flush=True)
    mag=float({r['id']:r for r in csv.DictReader(open('../f/objects.csv'))}[i]['mag_F087']); w=np.exp(-.5*ch); w/=w.sum()
    for dm in (.4,.7,1.):
        Z=[]
        for n in range(ninj):
            k=rng.choice(len(Q),p=w); q=rng.standard_normal(2); q*=min(1,2.5/np.hypot(*q)); P=P0[k]+q@K.D; b=mb.copy()
            for m in range(len(meta)):
                fw=info[m][2]; xx,yy,X,Y,ix=box(m,P[2*meta[m,0]],P[2*meta[m,0]+1],9)
                if ix.size: g=np.exp(-((xx-X)**2+(yy-Y)**2)/(4*(fw/2.355/PX)**2)); v=b[ix]; b[ix]=np.where(v!=0,np.clip(v+s[m]*10**(-.4*(mag+dm-25))*g,-3.5,3.5),0)
            Z.append(float(go(b)[0].max()))
        print(f'planted r={mag+dm:.2f}: {sum(z>max(C) for z in Z) if C else "-"}/{ninj} beat controls, scores',np.round(Z,1),flush=True)
