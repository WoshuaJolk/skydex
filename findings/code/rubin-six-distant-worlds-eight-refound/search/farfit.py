import numpy as np,pandas as pd,pickle,sys
from kep import obs,GM
ASEC=206264.806
class FF:
    """fast fit for distant objects: heliocentric state, constant solar acceleration + light time; params fixed z (geocentric dist au) and radial velocity"""
    def __init__(s,t,ra,dec,w,O,sg=1):
        s.t0=t.mean(); s.t=t-s.t0; a,d=np.radians(ra),np.radians(dec); s.U=np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]; s.O=O; c=s.U.mean(0); s.L=c/np.linalg.norm(c); s.A=np.cross([0,0,1],s.L); s.A/=np.linalg.norm(s.A); s.D=np.cross(s.L,s.A); s.w=w
        s.x=(s.U@s.A)/(s.U@s.L); s.y=(s.U@s.D)/(s.U@s.L)
        k=np.argsort(np.abs(s.t))[:3]; s.O0=np.array([np.interp(0,s.t,O[:,j]) for j in range(3)])
    def model(s,p,z,vr):
        X0=s.O0+z*(s.L+p[0]*s.A+p[1]*s.D); V=z*(p[2]*s.A+p[3]*s.D)+vr*s.L; r=np.linalg.norm(X0); tt=(s.t-z*0.0057755)+z*0.0057755  # constant light time absorbed
        Q=X0+V*tt[:,None]-.5*GM*X0/r**3*(tt**2)[:,None]-s.O; q=Q@s.L; lt=(np.linalg.norm(Q,axis=1)-z)*0.0057755; Q=Q-V*lt[:,None]; q=Q@s.L; return (Q@s.A)/q,(Q@s.D)/q,X0,V
    def solve(s,z,vr=0.):
        p=np.array([np.average(s.x),np.average(s.y),0,0.]); W=1/s.w
        for _ in range(4):
            mx,my,_,_=s.model(p,z,vr); B=np.c_[np.ones_like(s.t),s.t]*W[:,None]; dx=np.linalg.lstsq(B,(s.x-mx)*W,rcond=None)[0]; dy=np.linalg.lstsq(B,(s.y-my)*W,rcond=None)[0]; p=p+np.array([dx[0],dy[0],dx[1],dy[1]])
        mx,my,X0,V=s.model(p,z,vr); ex=(s.x-mx)*ASEC; ey=(s.y-my)*ASEC; u=V@V/(2*GM/np.linalg.norm(X0)); return np.sum((ex/s.w)**2+(ey/s.w)**2),u,ex,ey,np.r_[X0,V]
    def scan(s,zs,vrs=(0.,)):
        o=[]
        for z in zs:
            for vr in vrs: c,u,ex,ey,y=s.solve(z,vr); o.append((c,z,vr,u))
        return pd.DataFrame(o,columns='c z vr u'.split())
def obspos(t):
    o=np.empty((len(t),3)); n=np.floor(t-.5)
    for q in np.unique(n): m=n==q; g=np.linspace(t[m].min()-.01,t[m].max()+.01,25); P=obs(g); o[m]=np.c_[[np.interp(t[m],g,P[:,k]) for k in range(3)]].T
    return o
