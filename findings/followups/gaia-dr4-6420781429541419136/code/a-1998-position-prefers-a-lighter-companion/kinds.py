"""Which companions fit (with the 1998 position)? Planted orbits. Speeds expected in 2027 and 2028."""
import walk as W_
from walk import *
def plant(a):
    P,seed,uc=a;x=TR[P];r=res(x,d,'dark',PR,full=True);g=np.random.default_rng(seed);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv
    old=W_.UC;t=ures(x,d,r)*np.array(old[2:])+old[:2];n=g.normal(0,1,2)*old[2:];W_.UC=(*(t+n),*old[2:])
    try:z=min((lsq(e,[y],uc,nf=30) for y in(x,TR[9.],TR[13.35],TR[18.])),key=lambda v:v[0])
    finally:W_.UC=old
    return z[1][6]
if __name__=='__main__':
    d,x=data(1);TR={P:lsq(d,[x]+starts(4,P),1,P=P)[1] for P in(9.,9.9,13.35,18.)}
    with Pool(9) as p:
        base_=lsq(d,[TR[9.],TR[9.9]],1);print('two odd speeds dropped, 1998 position used. dark: chi2 %.1f P %.1f companion %.2f'%(base_[0],np.exp(base_[1][0]),base_[1][6]))
        for lab,k,w in(('one normal star','single',0),('two equal normal stars','pair',0),('three equal normal stars','three',0),('normal star + white dwarf 0.6','wdms',.6),('normal star + white dwarf 0.8','wdms',.8),('normal star + white dwarf 1.0','wdms',1.),('normal star + white dwarf 1.2','wdms',1.2)):
            z=min(p.map(L,[((d,[np.r_[y[:6],m,1.25]],1,k,w),{}) for y in(TR[9.],TR[13.35],TR[18.]) for m in(.7,1.,1.3,1.6,1.9,2.2)],chunksize=1),key=lambda v:v[0]);y=z[1];print('   %-30s chi2 %+.1f P %.1f companion %.2f star %.2f'%(lab,z[0]-base_[0],np.exp(y[0]),y[6],y[7]),flush=True)
        for P in(9.9,13.35):
            for uc in(0,1):B=np.array(p.map(plant,[(P,s,uc) for s in range(72)],chunksize=2));print('   planted P %.1f companion %.2f, 1998 position %s: found %.2f, 68%% %.2f to %.2f'%(P,TR[P][6],bool(uc),np.median(B),*np.percentile(B,[16,84])),flush=True)
    for n in('00','11'):
        A=np.load(f'A_{n}.npy')[::7]
        for Y in(2027.3,2027.7,2028.3,2029.3):
            e=dict(d);e['tv']=np.array([Y-2017.5]);v=[]
            for a in A[:1500]:r=res(a[:8],d,'dark',PR,full=True);v.append(model(a[:7],e,a[7])[1][0]+r[3])
            v=np.array(v);hv=A[:1500,6]>1.9;print('  orbits %s speed in %.1f: %s | companion above 1.9: %.0f, below: %.0f'%({'00':'Gaia only','11':'with 1998, 2 dropped'}[n],Y,pc(v,'%.0f'),np.median(v[hv]),np.median(v[~hv])))
