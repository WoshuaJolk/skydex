"""Errors of the two orbits: the best model with fresh noise, fitted again 300 times. Also: how good is one orbit alone on such data?"""
import two
from masses import *
q=None
def one(a):
    q,s_=a;g=np.random.default_rng(s_);c,p,r=sol(q,.02);y0=two.y;two.y=y0-r+g.normal(0,1,N)*np.hypot(s,.02)
    try:c2,x=fitn(np.ravel(q),.02);p2=sol(x,.02)[1]
    finally:two.y=y0
    return out(x,p2)+[c2]
if __name__=='__main__':
    c,q=bestq()
    with Pool(9) as pp:Z=np.array(pp.map(one,[(q,s) for s in range(300)],chunksize=5))
    np.save('z.npy',Z);n=['P out','e out','size out','tilt out','P in','e in','size in','tilt in','parallax','chi2'];x=out(q,sol(q,.02)[1])+[c]
    for i,k in enumerate(n):print('%-9s best %.3f planted middle %.3f 68%% %.3f to %.3f spread %.3f'%(k,x[i],*np.percentile(Z[:,i],[50,16,84]),Z[:,i].std()))
    print('correlation of the two sizes %.2f'%np.corrcoef(Z[:,2],Z[:,6])[0,1])
