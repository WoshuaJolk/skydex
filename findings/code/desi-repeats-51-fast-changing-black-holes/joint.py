"""Same broad profile in both epochs (stable ratio); then montage."""
import numpy as np;from cand import *
def jfit(t,L,sc=None):
    f1,v1=spec(t.i);f2,v2=spec(t.j);k=sc or (t.k if np.isfinite(t.k) else 1.);z=t.z
    f2=f2*k;v2=v2/k/k;l0,(a,b),mk=LINES[L];w=W/(1+z);m=(w>a)&(w<b)&(v1>0)&(v2>0);x=w[m];ss=oiii(f1,v1,z)[2];tt=(x-l0)/100;best=None
    for fw in FW[1:]:
        for s in SH[1:4]:
            A=np.c_[gau(x,l0*(1+s/C),l0*fw/2.3548/C),np.ones(len(x)),tt,tt*tt,np.array([gau(x,c,c*ss/C) for c,_ in mk]).T]
            r1=lsq(A,f1[m],v1[m]);r2=lsq(A,f2[m],v2[m])
            if r1 and r2 and(best is None or r1[2]+r2[2]<best[0]):
                i1=max(1,np.sqrt(r1[2]/len(x)));i2=max(1,np.sqrt(r2[2]/len(x)))
                best=(r1[2]+r2[2],r1[0][0],np.sqrt(r1[1][0,0])*i1,r2[0][0],np.sqrt(r2[1][0,0])*i2,fw,r1[0][1],r2[0][1])
    return best[1:]
def ratio(b1,e1,b2,e2):
    hi,eh,lo,el=(b1,e1,b2,e2) if b1>b2 else(b2,e2,b1,e1); return hi/max(lo,el,1e-9),hi/max(lo+2*el,1e-9)
if __name__=='__main__':
    cb,rb=robust(T,'Hb');ca,ra=robust(T,'Ha'); rows=[]
    for n in np.where(ca|cb)[0]:
        t=T[n]; best=(0,)
        for L,c in(('Hb',cb),('Ha',ca)):
            if not c[n]: continue
            q=jfit(t,L); u=jfit(t,L,1.0); r,rl=ratio(*q[:4]); ru,rul=ratio(*u[:4]); R=min(r,ru); Rl=min(rl,rul)
            if (q[2]>q[0])!=(u[2]>u[0]) or (q[2]>q[0])!=(t[L+'_d']>0): R=Rl=0
            if R>best[0]: best=(R,Rl,L,q)
        if best[0]>1.5: rows.append((n,int(t.lab),float(t.dt),best))
    import pickle; pickle.dump(rows,open('data/rows.pkl','wb'))
    for lo,hi in((0,30),(90,600)):
        g=[r for r in rows if lo<=r[2]<hi]; 
        for thr in(1.5,2,2.5,3): print(lo,hi,'thr',thr,'objs',len({r[1] for r in g if r[3][0]>thr}),'2sig-low',len({r[1] for r in g if r[3][1]>thr}))
    L0={}
    for r in sorted((r for r in rows if r[2]>=90),key=lambda r:-r[3][1]): L0.setdefault(r[1],r)
    for l,r in list(L0.items())[:60]:
        t=T[r[0]];q=r[3][3]; print('%d %.5f %.5f z%.3f MJD %.0f>%.0f k%.2f'%(l,S['TARGET_RA'][t.i],S['TARGET_DEC'][t.i],t.z,S['MEAN_MJD'][t.i],S['MEAN_MJD'][t.j],t.k),r[3][2],'R%.1f low%.1f  %.0f+-%.0f > %.0f+-%.0f fw%d'%(r[3][0],r[3][1],*q[:5]),'c %.1f>%.1f'%q[5:])
