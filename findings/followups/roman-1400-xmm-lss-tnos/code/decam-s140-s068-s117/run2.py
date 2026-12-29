"""Controls with the found track masked, then planted objects judged against those controls."""
import sys; from search import *
i,ncon,ninj,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rng=np.random.default_rng(seed); o=objs([i])[i]; F=pickle.load(open(f'fam_{i}.pkl','rb')); T,buf,meta,s,info=pickle.load(open(f'pack_{i}.pkl','rb')); K=Track(o,F,T); Q,ch=K.grid(); off=K.off(); P0=K.poly(Q)@K.K; mins=.35*(s**2).sum()
p=pickle.load(open(f'orbit_{i}.pkl','rb'))[0]; tr=o.proj(o.sky(p,utc2tdb(T),obs_ctio(T))[0]).ravel(); buf=buf.copy()
def box(k,X,Y,h):
    j,lx,ly,nx,ny,st=meta[k]; x0,y0=int(X/PX-lx),int(Y/PX-ly); ya,xa=max(0,y0-h),max(0,x0-h); yy,xx=np.mgrid[ya:max(ya,min(ny,y0+h+1)),xa:max(xa,min(nx,x0+h+1))]; return xx,yy,X/PX-lx,Y/PX-ly,st+yy*nx+xx
for k in range(len(meta)):
    xx,yy,X,Y,ix=box(k,tr[2*meta[k,0]],tr[2*meta[k,0]+1],10); buf[ix[np.hypot(xx-X,yy-Y)<2.5/PX]]=0
go=lambda b,x=0.,y=0.:float(scan(P0,ch,off,K.D,b,meta,s,PX,mins,x,y)[0].max())
print('unshifted, track masked',round(go(buf),2),flush=True); C=[]
for n in range(ncon):
    r,t=rng.uniform(15,45),rng.uniform(0,6.283); C.append(go(buf,r*np.cos(t),r*np.sin(t))); print('control',round(C[-1],2),flush=True)
mag=float({r['id']:r for r in csv.DictReader(open('../f/objects.csv'))}[i]['mag_F087']); w=np.exp(-.5*ch); w/=w.sum()
for dm in (.4,.8):
    for n in range(ninj):
        k=rng.choice(len(Q),p=w); q=rng.standard_normal(2); q*=min(1,2.5/np.hypot(*q)); P=P0[k]+q@K.D; b=buf.copy(); u=v=0.
        for m in range(len(meta)):
            fw=info[m][2]; xx,yy,X,Y,ix=box(m,P[2*meta[m,0]],P[2*meta[m,0]+1],9)
            if ix.size==0: continue
            g=np.exp(-((xx-X)**2+(yy-Y)**2)/(4*(fw/2.355/PX)**2)); a=b[ix]; b[ix]=np.where(a!=0,np.clip(a+s[m]*10**(-.4*(mag+dm-25))*g,-3.5,3.5),0)
        print(f'planted r={mag+dm:.2f} score {go(b):.2f}',flush=True)
