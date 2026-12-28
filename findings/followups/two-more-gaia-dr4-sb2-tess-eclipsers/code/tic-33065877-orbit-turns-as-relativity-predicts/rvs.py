"""Both stars: Gaia split velocities, order flag, broken visits, drift, single-velocity visits as used by Gaia"""
from sb2 import *
lin=lambda p,t:p[0]*(t-1000)/1000
lin.n=1
for d in sys.argv[1:]:
    t,v1,e1,v2,e2,ro,ts,vs,es=load(d);print(d,len(t),'split',len(ts),'single, not reordered',int((ro==0).sum()));q=fit(d);rep('all',q);r,sw,(T,A,EA,B,EB),P=q;a,b=model(r.x,T,P);z=np.hypot((A-a)/EA,(B-b)/EB)
    rep('steady drift',fit(d,ext=lin));j=np.argmax(z);k=np.arange(len(t))!=j;print('  worst',T[j].round(1),A[j].round(1),B[j].round(1),'expected',a[j].round(1),b[j].round(1));rep('without worst',fit(d,sel=k));rep('without worst, drift',fit(d,sel=k,ext=lin))
    r=fit(d,sel=k)[0];a,b=model(r.x,T,P)
    for i in range(len(T)):print('   %.1f phase %.3f  %.1f %.1f (%.1f %.1f) left %+.1f %+.1f flag %d'%(T[i],((T[i]-IN[d][1])/P)%1,A[i],B[i],EA[i],EB[i],A[i]-a[i],B[i]-b[i],ro[i]))
    a,b=model(r.x,ts,P);print('  blended: time, listed, true speeds',[(round(x),round(y,1),round(u,1),round(w,1)) for x,y,u,w in zip(ts,vs,a,b)])
