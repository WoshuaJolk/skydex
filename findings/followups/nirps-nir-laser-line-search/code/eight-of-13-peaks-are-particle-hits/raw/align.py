"""align.py NUMBER...: the 66 strips of number 078, moved by one number per file (middle of the differences to the strips traced in this file); reads the light out along them"""
import sys,os,numpy as np
C0=np.load('look/orders.npz')['C']; H=8; R=np.arange(4096)
for n in sys.argv[1:]:
    d=f'raw/r{int(n)}/'; t=d+'orders-traced.npz'
    if not os.path.exists(t): os.rename(d+'orders.npz',t)
    T=np.load(t)['C']; o=[]
    for c in C0:
        q=T-c[None]; k=int(np.argmin(abs(q[:,2048]))); 
        if abs(q[k,2048])<1.5: o.append(np.median(q[k]))
    C=C0+np.median(o); s=np.load(d+'slope.npy',mmap_mode='r'); S=np.zeros((66,4096),'f4'); B=np.zeros_like(S)
    for i,c in enumerate(C):
        j=np.clip(np.rint(c).astype(int),20,4075); S[i]=np.asarray(s[R[:,None],j[:,None]+np.arange(-H,H+1)[None]]).sum(1); B[i]=np.median(np.asarray(s[R[:,None],j[:,None]+np.array([-15,-14,-13,13,14,15])]),1)*(2*H+1)
    np.savez(d+'orders.npz',S=S-B,B=B,C=C.astype('f4')); print(n,'strips matched',len(o),'moved by %.2f, spread %.2f'%(np.median(o),np.ptp(np.percentile(o,[5,95]))))
