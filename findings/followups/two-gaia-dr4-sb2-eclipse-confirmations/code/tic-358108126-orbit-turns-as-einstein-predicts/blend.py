"""Does Gaia's published orbit of TIC 358108126 come back when its blended visits are used for both stars? Published: K 68.6 69.0, e .440, w 210 (= 30 for the other star), goodness 19.7"""
from sb2 import *
t,v1,e1,v2,e2,ro,ts,vs,es=load('d');P=12.3299939;sw=ro==0;A,EA,B,EB=[np.where(sw,x,y) for x,y in((v2,v1),(e2,e1),(v1,v2),(e1,e2))]
F2=lambda c,n:(4.5*n)**.5*((c/n)**(1/3)+2/9/n-1)
for nm,a in(('split only',(t,A,EA,B,EB)),('plus blended',tuple(np.r_[x,y] for x,y in zip((t,A,EA,B,EB),(ts,vs,es,vs,es))))):
    T,a1,s1,b1,s2=a;r=min((least_squares(lambda p:np.r_[(model(p,T,P)[0]-a1)/s1,(model(p,T,P)[1]-b1)/s2],[67,67,.35,.2,7,1000+P*q],max_nfev=80) for q in np.arange(0,1,.2)),key=lambda r:r.cost);p=r.x;e=np.hypot(p[2],p[3]);m=1.0361e-7*(1-e*e)**1.5*(p[0]+p[1])**2*P;print(nm,len(T),'K %.1f %.1f e %.3f w %.0f goodness %.1f masses %.3f %.3f'%(p[0],p[1],e,np.degrees(np.arctan2(p[3],p[2])),F2(2*r.cost,2*len(T)-6),m*p[1],m*p[0]))
