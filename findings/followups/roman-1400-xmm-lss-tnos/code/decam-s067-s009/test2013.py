from finB import *; o=objB(i); p,P=pickle.load(open('final_S067.pkl','rb')); K=oldmaps(o,sorted(glob.glob(f'old2/{i}_*.npz')),np.load('des_src2.npy')); T=np.array([m['mjd'] for m in K]); f0=o.proj(o.sky(p,utc2tdb(T),obs_ctio(T))[0]); s=np.array([m['s'] for m in K]); g=np.arange(-60,60.1,2.5)
def v_(dx,dy):
    v=np.zeros(len(K))
    for k,m in enumerate(K):
        a,b=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][b,a] if 0<=a<w and 0<=b<h else 0
    return v
V=v_(0,0); C=[(x,y) for x in g for y in g if 8<np.hypot(x,y)<=60]; Z=np.array([sc(v_(*c),K) if (v_(*c)!=0).any() else 0 for c in C]); near=max((sc(v_(x,y),K),x,y) for x in np.arange(-1.08,1.1,.27) for y in np.arange(-1.08,1.1,.27))
print('images',len(K),'usable at the place',(V!=0).sum(),'expected at r=24.7 %.1f'%(np.sqrt((s[V!=0]**2).sum())*10**(.12)),'score %.2f'%sc(V,K),'shifted max %.2f, %d of %d as high'%(Z.max(),(Z>=sc(V,K)).sum(),len(Z)),'best within 1" ',np.round(near,2)); print(' '.join(f"{m['night']}{m['band']}:{x:.1f}" for m,x in zip(K,V)))
pickle.dump((C,Z,V,[(m['mjd'],m['band'],m['night'],m['s']) for m in K]),open('t2013.pkl','wb'))
