"""Two stars or one? Halpha core of five nights: one line, one moving line, or two lines that move against each other on Gaia's 12.615-day clock."""
import sys,numpy as np
from scipy.optimize import least_squares
Q=np.load('lines.npz'); X=Q['X']; N=['8 Oct 2024','19 Oct 2025','27 Oct 2025','6 Nov 2011','13 Nov 2011']; PH=np.array([.106,.904,.546,.945,.515]); k=abs(X)<1200; x=X[k]; Y={n:Q[n][0][k] for n in N}
# error per 15 km/s step: scatter against a smooth curve, neighbours correlated (pixels are 35 / 28 km/s) -> scaled
from scipy.signal import savgol_filter
E={n:np.std(Y[n]-savgol_filter(Y[n],15,3))*1.05 for n in N}; COR={n:(33/15 if 'Nov' not in n else 28/15) for n in N}
G=lambda x,s:np.exp(-.5*(x/s)**2)
def fit(kind,nights,p0,dphi=None,K=None):
    n=len(nights); ph=np.array([PH[N.index(m)] for m in nights])
    def mod(p,i):
        a1,a2,s1,s2,aw,sw=p[:6]; 
        if kind=='still': vA=vB=p[6]
        elif kind=='one': vA=vB=p[6]+p[7]*np.cos(2*np.pi*(ph[i]+p[8]))
        elif kind=='two': c=np.cos(2*np.pi*(ph[i]+p[10])); vA=p[6]+p[7]*c; vB=p[8]-p[9]*c
        elif kind=='free': vA=p[6+2*i];vB=p[7+2*i]
        return a1*G(x-vA,s1)+a2*G(x-vB,s2)+aw/2*(G(x-vA,sw)+G(x-vB,sw))
    def res(p,full=False):
        o=[]
        for i,m in enumerate(nights):
            t=1-mod(p,i);A=np.c_[t,t*x/1200,t*(x/1200)**2];c=np.linalg.lstsq(A,Y[m],rcond=None)[0];o.append((A@c-Y[m])/E[m]/np.sqrt(COR[m]))
        return o if full else np.concatenate(o)
    best=None
    for q in p0:
        r=least_squares(res,q[0],bounds=q[1],x_scale=np.maximum(abs(np.array(q[0])),.02)); best=r if best is None or r.cost<best.cost else best
    J=best.jac;cv=np.linalg.pinv(J.T@J); return best.x,np.sqrt(np.diag(cv)),2*best.cost,[float((q**2).sum()) for q in res(best.x,True)],len(best.fun)
sh=[.08,.08,85,85,.07,400]; lo=[0,0,30,30,0,180]; hi=[.4,.4,200,200,.3,1500]
def run(nights,tag):
    print('==',tag,'effective points',round(sum(len(x)/COR[n] for n in nights)))
    r1=fit('still',nights,[(sh+[-80],(lo+[-300],hi+[300]))]); print('one line, no motion: chi2 %.0f'%r1[2],np.round(r1[3]))
    r2=fit('one',nights,[(sh+[-80,K,0.01],(lo+[-300,-200,-.12],hi+[300,200,.12])) for K in(-30,30)]); print('one line, moving: chi2 %.0f, K %.1f'%(r2[2],r2[0][7]),np.round(r2[3]))
    r3=fit('two',nights,[(sh+[a,30,b,30,d],(lo+[-300,0,-300,0,-.12],hi+[300,200,300,200,.12])) for a,b in((-110,-20),(-90,0),(-60,-60),(-130,20)) for d in(-.03,.03)]); p,e=r3[0],r3[1]; print('two lines, opposite: chi2 %.0f'%r3[2],np.round(r3[3]),'| K_A %.1f±%.1f K_B %.1f±%.1f sum %.1f; mean speeds A %.1f±%.1f B %.1f±%.1f; clock shift %.3f±%.3f'%(p[7],e[7],p[9],e[9],p[7]+p[9],p[6],e[6],p[8],e[8],p[10],e[10])); print('   depths %.3f %.3f widths %.0f %.0f wide %.3f %.0f'%tuple(p[:6])); return r3
if __name__=='__main__':
    r=run(N[:3],'VLT, three nights')
    for m in N[:3]:
        f=fit('free',[m],[(sh+[a,b],(lo+[-300,-300],hi+[300,300])) for a,b in((-130,40),(-90,-70),(-150,-40))]); print('  ',m,'two free lines: %.0f±%.0f and %.0f±%.0f, chi2 %.0f'%(f[0][6],f[1][6],f[0][7],f[1][7],f[2]),'depths',np.round(f[0][:2],3),'widths',np.round(f[0][2:4]))
    run(N[3:],'SOAR, two nights')
    np.save('two.npy',r[0])
