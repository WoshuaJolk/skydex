"""fast.py: quick version of pos_fit.fit (normal equations, outliers clipped, weights by ring). Same model: PS_t/PS_c = poly(u,v) x [1+r^2+2r cos(2 pi u.s)]."""
import sys; from bin import *
class Fit:
    def __init__(s,cut,lo=.25,hi=.85,order=6):
        s.cut=cut; s.m=(R>lo*cut)&(R<hi*cut)&(FX>=0); s.u,s.v=FX[s.m],FY[s.m]; B=basis(s.m,cut,order); s.B=np.linalg.qr(B)[0]*np.sqrt(len(B)); s.bn=np.digitize(R[s.m],np.linspace(lo*cut,hi*cut,15))
    def q(s,T,C): a=(T/C)[s.m]; return a/np.median(a)
    def lin(s,A,y,k): W=A*k[:,None]; return np.linalg.solve(W.T@W,W.T@(y*k))
    def ring(s,d): sd=np.array([1.48*np.median(abs(d[s.bn==j]))+1e-9 if (s.bn==j).any() else 1 for j in range(17)])[s.bn]; k=np.where(abs(d)<6*sd,1/sd,0); return k/np.median(k[k>0])
    def run(s,y,x0,y0,r0=.03,loc=3.,it=3,small=False):
        k=np.ones(len(y)); p=np.array([x0,y0,r0],float)
        for a in range(it):
            for _ in range(12):
                c=np.cos(2*np.pi*(s.u*p[0]+s.v*p[1])); sn=np.sin(2*np.pi*(s.u*p[0]+s.v*p[1])); g=1+p[2]**2+2*p[2]*c; A=s.B*g[:,None]; co=s.lin(A,y,k); L=s.B@co; d=y-L*g
                J=np.column_stack([L*(-2*p[2]*sn*2*np.pi*s.u),L*(-2*p[2]*sn*2*np.pi*s.v),L*(2*p[2]+2*c)]); M=np.column_stack([A,J]); W=M*k[:,None]; G=W.T@W; G[np.diag_indices(len(G))]*=1+1e-9; st=np.linalg.solve(G,W.T@(d*k))[-3:]
                f=min(1,.7/max(np.hypot(st[0],st[1]),1e-9)); st[:2]*=f; p=p+st; p[0]=np.clip(p[0],x0-loc,x0+loc); p[1]=np.clip(p[1],y0-loc,y0+loc); p[2]=np.clip(p[2],1e-4,1.5)
                if np.hypot(st[0],st[1])<2e-3 and abs(st[2])<1e-5: break
            k=s.ring(d)
        s.k=k; s.rms=1.48*np.median(abs(d)); s.err=np.sqrt(np.diag(np.linalg.inv(G))[-3:]*np.average(d[k>0]**2*k[k>0]**2)); return p
    def amap(s,y,g,k=None):       # linear map of r on the grid g x g
        k=np.ones(len(y)) if k is None else k; L=s.B@s.lin(s.B,y,k); d=y-L; k=s.ring(d); L=s.B@s.lin(s.B,y,k); Q=np.linalg.qr(s.B*k[:,None])[0]; e=(y-L)*k; ex=np.exp(2j*np.pi*s.u[:,None]*g[None]); ey=np.exp(2j*np.pi*s.v[:,None]*g[None]); w=L*k
        num=((ey*(e*w)[:,None]).T@ex).real; den=.5*(w@w)+.5*((ey**2*(w*w)[:,None]).T@ex**2).real; pr=0
        for j in range(Q.shape[1]): pr=pr+((ey*(Q[:,j]*w)[:,None]).T@ex).real**2
        return num/np.maximum(den-pr,1e-3*den)/2      # rows y, columns x
