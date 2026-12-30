"""The same Gaia-against-TESS timing for other eclipsing binaries (clock stars) and for TIC 396004353: period and shape from TESS, then the shift of the Gaia brightness in 4 time groups"""
from etv import *
from gaia import rows
from scipy.optimize import least_squares
import glob,etv
PER={'AADor':.261539736,'EC10246':.118507994,'NYVir':.101015974,'NSVS1425':.110374099,'HS0705':.09564665,'TARGET':.131531246}
def go(n,b='g',pr=True):
    P0=PER[n];L=[]
    for f in sorted(glob.glob('lc/*396004353*_lc.fits' if n=='TARGET' else f'ctl/{n}_*.fits')):
        s_,t,y=load(f);t,y=norm(t,y,P0);L.append((s_,t,y))
    L.sort(key=lambda x:x[1][0]);t,y=L[-1][1:];T0=t[np.argmin([y[abs(((t-x)/P0+.5)%1-.5)<.01].mean() for x in t[0]+np.arange(0,1,.005)*P0])*0]+0
    g=np.arange(0,1,.004)*P0;T0=t[0]+g[np.argmin([y[abs(((t-t[0]-x)/P0+.5)%1-.5)<.01].mean() for x in g])]
    PP=P0
    for it in range(5):      # shifts per sector, then a straight line in cycles
        ph=lambda t:((t-T0)/PP+.25)%1-.25;etv.P=PP
        if it<2:s=templ(ph(L[-1][1]),L[-1][2])
        else:s=templ(np.concatenate([ph(q[1]) for q in L]),np.concatenate([q[2] for q in L]))
        S=np.array([shift(ph(q[1]),q[2],s,-.09,.09) for q in L]);S=S*PP/PP;E=np.array([np.round((q[1].mean()-T0)/PP) for q in L])
        if len(L)>1:c=np.polyfit(E,S[:,0]/86400,1);T0+=c[1];PP+=c[0]
    ph=lambda t:((t-T0)/PP+.25)%1-.25;etv.P=PP;S=np.array([shift(ph(q[1]),q[2],s,-.09,.09) for q in L])
    t,y,e,_=rows('gph.csv' if n=='TARGET' else f'ctl/{n}_g.csv',b);m=np.median(y);y,e=y/m,e/m;p=ph(t);G=np.digitize(t,[500,900,1350]);h=np.array([(G==j).any() for j in range(4)])
    def mod(q):u=p-q[5+G]/PP/86400;v=np.where(abs(u)<.12,u/q[4],u);z=np.clip(s(v),.01,9);c=np.cos(2*np.pi*u);return q[0]*z**q[1]*(1+q[2]*c+q[3]*np.cos(4*np.pi*u))
    def fit(same):
        ex=(lambda q:np.r_[q[:5],[q[5]]*4]) if same else (lambda q:q);return min((least_squares(lambda q:(y-mod(ex(q)))/np.hypot(e,.003),np.r_[1,1,0,0,1,[d]*(1 if same else 4)],x_scale=np.r_[.01,.1,.01,.01,.01,[5.]*(1 if same else 4)],loss='soft_l1') for d in(0,60,-60)),key=lambda f:f.cost)
    a,f=fit(True),fit(False);C=np.linalg.pinv(f.jac.T@f.jac);X=max(1,2*f.cost/(len(t)-9));w=(abs(p)<.06)
    print('%-9s P %.9f sectors %s\n    TESS shifts %s s\n    Gaia %s: %d points, chi2/n %.2f, one shift %.1f s (cost %.1f, with 4 shifts %.1f), width %.3f'%(n,PP,[q[0] for q in L],' '.join('%.1f+-%.1f'%tuple(x) for x in S),b,len(t),X,a.x[5],2*a.cost,2*f.cost,f.x[4]))
    print('    by time: '+'; '.join('%.0f-%.0f: %.1f +- %.1f (%d)'%(t[G==j].min(),t[G==j].max(),f.x[5+j],np.sqrt(C[5+j,5+j]*X),w[G==j].sum()) for j in range(4) if h[j]))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:p.map(go,PER,chunksize=1)
