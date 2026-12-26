"""side.py: on WHICH side is the companion? Uses the directed cross spectrum CS = <conj(FT I^2) FT I>: a second star of ratio r at +s multiplies it by about 1 + r exp(-2 pi i u.s), and by only r^2 for -s.
B = coefficient of -sin(2 pi u.s) in Im(CS_target/CS_comparison): +r if the companion is at +s, -r if at -s. Checked on pairs with known direction. Noise: same thing at 32 other angles."""
from fast import *; import os
CAL={'HR8761':'0008','HR9028':'0016','HR9053':'0020','HR296':'0049','HR1119':'0078','HR1354':'0090','HR1477':'0135','HR1499':'0188'}
def oddbasis(m,cut,o=5): x,y=FX[m]/cut,FY[m]/cut; return np.column_stack([x**i*y**j for i in range(o+1) for j in range(o+1-i) if (i+j)%2==1])
def B_(T,Cc,m,cut,xy,o=5):
    y=T[m]/Cc[m]; y=y/np.median(y.real); L=np.column_stack([oddbasis(m,cut,o)]+[]); rad=R[m]; bn=np.digitize(rad,np.linspace(rad.min(),rad.max(),12)); d=y.imag-L@np.linalg.lstsq(L,y.imag,rcond=None)[0]; sd=np.array([1.48*np.median(abs(d[bn==j]))+1e-9 if (bn==j).any() else 1 for j in range(14)])[bn]; out=[]
    k=np.where(abs(d)<6*sd,1/sd,0); W=L*k[:,None]; Q=np.linalg.qr(W)[0]; z=y.imag*k; z=z-Q@(Q.T@z)
    for s in xy: v=-np.sin(2*np.pi*(FX[m]*s[0]+FY[m]*s[1]))*k; v=v-Q@(Q.T@v); out.append((v@z)/(v@v))
    return np.array(out)
def load_cs(names): return sum(np.load(D+a+'.npz')['CS'].mean(0) for a in names)/len(names)
def go(name,t,cal,c,s,lo,hi,truth=None):
    lam=832e-9 if c=='r' else 562e-9; cut=fc(px=.0104 if c=='r' else .0097,lam=lam); m=(R>lo*cut)&(R<hi*cut)&(FX>=0); a0=np.arctan2(s[1],s[0]); l=np.hypot(*s); xy=[s]+[(l*np.cos(a),l*np.sin(a)) for a in a0+np.pi*np.arange(2,34)/36]; b=B_(load_cs(t),load_cs(cal),m,cut,xy); pa=lambda q:np.degrees(np.arctan2(-q[1],(-q[0] if c=='r' else q[0])))%360
    print('%-22s %s against %s: B %+.4f, other angles %+.4f+-%.4f -> companion at %s, header angle %.0f%s'%(name,c,','.join(x[9:14] for x in cal),b[0],b[1:].mean(),b[1:].std(),'(%+.1f,%+.1f)'%(s if b[0]>0 else (-s[0],-s[1])),pa(s if b[0]>0 else (-s[0],-s[1])),'' if truth is None else ' (true %.0f)'%truth),flush=True)
