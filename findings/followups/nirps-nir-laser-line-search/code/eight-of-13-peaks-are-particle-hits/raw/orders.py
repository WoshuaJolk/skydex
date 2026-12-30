# trace the orders (they run along the rows) and read out each one; usage: orders.py slope.npy out.npz
import sys,numpy as np
from scipy.ndimage import uniform_filter1d
s=np.load(sys.argv[1],mmap_mode='r'); H=8; rows=np.arange(32,4064,32)
def bg(v): return v-np.array([np.percentile(v[max(0,i-60):i+61],8) for i in range(0,len(v),16)]).repeat(16)[:len(v)]
cuts=[bg(np.median(s[r-6:r+7],0)) for r in rows]
def score(c): # box of 17 bright columns with dark ones on both sides
    b=uniform_filter1d(c,15); return b-0.5*(np.roll(c,11)+np.roll(c,-11))
Q=[score(c) for c in cuts]; m=len(rows)//2
def peaks(q,c):
    out=[]; i=20
    while i<len(q)-20:
        j=i+int(np.argmax(q[i:i+25]))
        if q[j]==q[max(0,j-14):j+15].max() and q[j]>0.06*np.percentile(q,99) and q[j]>0.02: out.append(j); i=j+15
        else: i+=5
    return sorted(set(out))
start=peaks(Q[m],cuts[m]); print('ridges in the middle row:',len(start),start[:90])
T=[]
for c0 in start:
    t=np.full(len(rows),np.nan)
    for d in(1,-1):
        c=c0; g=0.0; k=m
        while 0<=k<len(rows):
            p=int(round(c+g)); 
            if p<20 or p>4075: break
            j=p-5+int(np.argmax(Q[k][p-5:p+6])); w=np.clip(cuts[k][j-10:j+11],0,None); 
            if w.sum()<=0: break
            half=0.5*np.median(w[5:16]); on=np.flatnonzero(w>half); 
            if not len(on): break
            cen=j-10+0.5*(on[0]+on[-1])
            t[k]=cen; 
            if k!=m: g=0.7*g+0.3*(cen-c)
            c=cen; k+=d
    ok=np.isfinite(t); 
    if ok.sum()<40: continue
    x=(rows-2048)/2048; p=np.polyfit(x[ok],t[ok],5)
    for _ in range(4): r=t-np.polyval(p,x); g=ok&(abs(r)<max(0.6,3*1.48*np.nanmedian(abs(r[ok])))); p=np.polyfit(x[g],t[g],5)
    T.append((p,1.48*np.nanmedian(abs((t-np.polyval(p,x))[g])),g.sum()))
print('traced',len(T),'scatter median %.2f'%np.median([t[1] for t in T]))
R=np.arange(4096); S=np.zeros((len(T),4096),'f4'); B=np.zeros_like(S); C=np.zeros_like(S)
for i,(p,_,_) in enumerate(T):
    c=np.polyval(p,(R-2048)/2048); C[i]=c; j=np.clip(np.rint(c).astype(int),20,4075); ix=j[:,None]+np.arange(-H,H+1)[None]; S[i]=np.asarray(s[R[:,None],ix]).sum(1); ib=j[:,None]+np.array([-15,-14,-13,13,14,15]); B[i]=np.median(np.asarray(s[R[:,None],ib]),1)*(2*H+1)
np.savez(sys.argv[2],S=S-B,B=B,C=C); d=np.diff(C[:,2048]); print('spacing',d.round(0)[:80]); print('light per order at the middle',np.median((S-B)[:,1948:2148],1).round(1))
