"""The 369-day wave: the same in every camera and in both eclipses?"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('third.py').read().split("PP=1/")[0])
cam=d.camera.values[k];w=2*np.pi*(m-51544)/369.
def one(q,n):
    A=np.array([D1*(1-sec),D1*sec,D1*np.cos(w),D1*np.sin(w)]).T[q]/s[q,None];u=A.any(0);C=np.linalg.pinv(A.T@A);c=C@(A.T@(R[q]/s[q]));e=np.sqrt(np.diag(C));print('%-9s n %3d  cos %.1f +- %.1f  sin %.1f +- %.1f min'%(n,q.sum(),c[2],e[2],c[3],e[3]))
one(np.ones(len(m),bool),'all');one(sec==0,'main');one(sec==1,'second')
for c in np.unique(cam):
    if (cam==c).sum()>40:one(cam==c,c)
h=len(m)//2;one(np.arange(len(m))<h,'early');one(np.arange(len(m))>=h,'late')
