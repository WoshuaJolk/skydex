from lp import *
L=comets(); W,X=L['2026 W1'],L['2026 X2']; T39=2341972.5+ (0)  # placeholder
def osc(s,t):   # osculating heliocentric ecliptic elements from barycentric state
    y=s-sun(t); r=ROT.T@y[:3]; v=ROT.T@y[3:]; R=np.linalg.norm(r); h=np.cross(r,v); ev=np.cross(v,h)/GMS-r/R; e=np.linalg.norm(ev); q=h@h/GMS/(1+e)/AU; i=np.degrees(np.arccos(h[2]/np.linalg.norm(h))); om=np.degrees(np.arctan2(h[0],-h[1]))%360; n=np.array([-h[1],h[0],0]); w=np.degrees(np.arccos(np.clip(n@ev/np.linalg.norm(n)/e,-1,1))); w=w if ev[2]>=0 else 360-w; return e,q,w,om,i
if __name__=='__main__':
    for o in (W,X):
        for dz,lab in ((0,'nominal'),):
            b,R,ts=original(o); print(o['full'],'orig 1/a %.6f'%(b['ia']*AU),'q %.5f'%(b['q']/AU),'peri',cal(b['tp']),'R %.0f'%(R/AU),cal(ts)[:10])
    print('sigma of 1/a from e: W1 %.5f X2 %.5f'%(.0012431/.673,.00087/.674))
