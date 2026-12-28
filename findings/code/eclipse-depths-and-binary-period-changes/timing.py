"""Solar displacement, time conversion and weighted seasonal fits used for ZTF."""
import numpy as np
import numba as nb

EL=dict(J=(5.20288700,-.00011607,.04838624,-.00013253,1.30439695,-.00183714,34.39644051,3034.74612775,14.72847983,.21252668,100.47390909,.20469106,1047.3486),S=(9.53667594,-.00125060,.05386179,-.00050991,2.48599187,.00193609,49.95424423,1222.49362201,92.59887831,-.41897216,113.66242448,-.28867794,3497.898),U=(19.18916464,-.00196176,.04725744,-.00004397,.77263783,-.00242939,313.23810451,428.48202785,170.95427630,.40805281,74.01692503,.04240589,22902.98),N=(30.06992276,.00026291,.00859048,.00005105,1.77004347,.00035372,-55.12002969,218.45945325,44.96476227,-.32241464,131.78422574,-.00508664,19412.24))
def sun(T): # T = JD-2450000
    c=(T-1545.)/36525.; S=np.zeros((3,)+np.shape(T))
    for a,da,e,de,i,di,L,dL,w,dw,O,dO,m in EL.values():
        a,e,i,L,w,O=a+da*c,e+de*c,np.radians(i+di*c),L+dL*c,w+dw*c,O+dO*c; M=np.radians((L-w)%360); E=M+e*np.sin(M)
        for _ in range(6): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
        x=a*(np.cos(E)-e); y=a*np.sqrt(1-e*e)*np.sin(E); o=np.radians(w-O); O=np.radians(O)
        S-=np.array([(np.cos(o)*np.cos(O)-np.sin(o)*np.sin(O)*np.cos(i))*x+(-np.sin(o)*np.cos(O)-np.cos(o)*np.sin(O)*np.cos(i))*y,(np.cos(o)*np.sin(O)+np.sin(o)*np.cos(O)*np.cos(i))*x+(-np.sin(o)*np.sin(O)+np.cos(o)*np.cos(O)*np.cos(i))*y,np.sin(o)*np.sin(i)*x+np.cos(o)*np.sin(i)*y])/m
    return S*499.004784

def bary(hmjd,ra,de): # the mirror's times already have the Earth-Sun step in them (checked against the archive); this adds the Sun-to-centre-of-mass step. days since JD 2450000
    T=hmjd-49999.5; w=np.array([np.cos(de)*np.cos(ra),np.cos(EPS)*np.cos(de)*np.sin(ra)+np.sin(EPS)*np.sin(de),-np.sin(EPS)*np.cos(de)*np.sin(ra)+np.cos(EPS)*np.sin(de)]); h=(sun(T)*w[:,None]).sum(0); return T+h/86400,h
EPS=np.radians(23.43928)

@nb.njit(parallel=True,cache=True)
def quad(T,y,e,lo,hi,span,nmin):
    N=len(T);O=np.full((N,3),np.nan)
    for i in nb.prange(N):
        G=np.zeros((3,3));H=np.zeros(3);c=0;a=1e9;z=-1e9;yy=0.0
        for s in range(T.shape[1]):
            if not e[i,s]>0: continue
            Y=2000+(T[i,s]-1544.5)/365.25
            if Y<lo or Y>hi: continue
            x=Y-.5*(lo+hi);w=1/(e[i,s]**2+.001**2);v=np.array([1.,x,x*x])
            for p in range(3):
                H[p]+=w*v[p]*y[i,s]
                for u in range(3): G[p,u]+=w*v[p]*v[u]
            yy+=w*y[i,s]**2;c+=1;a=min(a,x);z=max(z,x)
        if c<nmin or z-a<span: continue
        q=np.linalg.solve(G,H);O[i,0]=q[2];O[i,1]=np.sqrt(np.linalg.inv(G)[2,2]);O[i,2]=(yy-(q*H).sum())/max(c-3,1)
    return O
