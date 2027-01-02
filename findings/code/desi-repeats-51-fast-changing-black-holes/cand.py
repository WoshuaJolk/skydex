import numpy as np;from meas import *
T=np.load('data/meas.npy').view(np.recarray)
S=np.load('data/obs.npy',mmap_mode='r')[np.load('data/sel.npz')['obs']]
def robust(T,L):
    c,r=cut(T,L); o='Ha' if L=='Hb' else 'Hb'; k=T['k']; b1=T[L+'_b1'];b2=T[L+'_b2'];e1=T[L+'_e1'];e2=T[L+'_e2']
    def rat(x1,x2,s1,s2): return np.where(x1>x2,x1/np.fmax(np.fmax(x2,s2),1e-9),x2/np.fmax(np.fmax(x1,s1),1e-9))*1.0,np.sign(x2-x1)
    ra,sa=rat(b1,b2,e1,e2); rb,sb=rat(b1,b2/k,e1,e2/k); R=np.where(sa==sb,np.fmin(ra,rb),1)
    sig=np.sign(T[L+'_d']); oth=~np.isfinite(T[o+'_d'])|(np.sign(T[o+'_d'])==sig)
    return c&np.isfinite(k)&(R>1.5)&(T[L+'_b1']>-3*e1)&(T[L+'_b2']>-3*e2)&oth&(T[L+'_dfw']>=2000),R
if __name__=='__main__':
    cb,rb=robust(T,'Hb');ca,ra=robust(T,'Ha'); c=ca|cb; R=np.fmax(np.where(cb,rb,0),np.where(ca,ra,0))
    for lo,hi in((0,30),(90,180),(180,365),(365,600)):
        g=(T['dt']>=lo)&(T['dt']<hi); nob=lambda q:len(np.unique(T['lab'][q]))
        print(lo,hi,'pairs',g.sum(),'scalable',(g&np.isfinite(T['k'])).sum(),'pass',(c&g).sum(),'objs',nob(c&g),'of',nob(g&np.isfinite(T['k'])),'R>2 objs',nob(c&g&(R>2)),'R>3',nob(c&g&(R>3)),'both lines',nob(ca&cb&g))
    ob=np.load('data/sel.npz')['obs']
    q=np.where(c&(T['dt']>=90))[0]; q=q[np.argsort(-R[q])]; seen=set(); 
    for n in q:
        t=T[n]
        if t.lab in seen: continue
        seen.add(t.lab)
        if len(seen)>45: continue
        print('%d %.5f %.5f z%.3f dt%d k%.2f R%.1f'%(t.lab,S['TARGET_RA'][t.i],S['TARGET_DEC'][t.i],t.z,t.dt,t.k,R[n]),'Hb' if cb[n] else '','Ha' if ca[n] else '',*[L+' %.0f+-%.0f: %.0f->%.0f'%(t[L+'_d'],t[L+'_de'],t[L+'_b1'],t[L+'_b2']) for L in LINES if np.isfinite(t[L+'_d'])],'cont %.1f->%.1f'%(t['Hb_c1'],t['Hb_c2']))
