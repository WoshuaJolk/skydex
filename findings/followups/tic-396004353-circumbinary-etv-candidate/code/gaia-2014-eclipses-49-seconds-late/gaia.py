"""Eclipse time from the Gaia DR4 brightness 2014-2020 (TCB changed to TDB): the TESS shape, stretched in depth for the G band, shifted in time"""
from etv import *
from scipy.optimize import least_squares
def rows(f='gph.csv',b='g'):
    o=[]
    for r in csv.DictReader(open(f)):
        try:t,y,e=float(r[b+'_obs_time']),float(r[b+'_flux']),float(r[b+'_flux_error'])
        except ValueError:continue
        J=t+2455197.5;o.append((J-1.550519768e-8*(J-2443144.5003725)-7.58e-10-2457000,y,e,int(r['g_n_obs'] or 0)))
    return np.array(o).T
if __name__=='__main__':
    L,s,o=run();x=np.linspace(-.05,.05,11);print('shape',np.round(s(x),3))
    for b in('g','bp','rp'):
        t,y,e,n=rows(b=b);m=np.median(y);y,e=y/m,e/m;p=phase(t)
        g=np.digitize(t,[500,900,1350]);SY=.003
        def mod(q,p):    # level, depth power, cos, cos2, width of the eclipse | shifts of the 4 time groups
            u=p-q[5+g]/P/86400;v=np.where(abs(u)<.12,u/q[4],u);z=s(v);c=np.cos(2*np.pi*u);return q[0]*z**q[1]*(1+q[2]*c+q[3]*np.cos(4*np.pi*u))
        def fit(same=False):
            ex=(lambda q:np.r_[q[:5],[q[5]]*4]) if same else (lambda q:q);r=lambda q:(y-mod(ex(q),p))/np.hypot(e,SY)
            return least_squares(r,np.r_[1,1,0,0,1,[0.]*(1 if same else 4)],x_scale=np.r_[.01,.1,.01,.01,.01,[5.]*(1 if same else 4)],loss='soft_l1')
        a,f=fit(True),fit();C=np.linalg.inv(f.jac.T@f.jac);X=max(1,2*f.cost/(len(t)-9))
        print(b,'points',len(t),'one shift: %.1f s, cost %.1f | 4 shifts: cost %.1f, chi2/n %.2f, depth power %.3f width %.3f'%(a.x[5],2*a.cost,2*f.cost,X,f.x[1],f.x[4]))
        for j in range(4):print('   group %d: days %.0f to %.0f, points in the eclipse %d: shift %.1f +- %.1f s'%(j,t[g==j].min(),t[g==j].max(),(abs(p[g==j])<.06).sum(),f.x[5+j],np.sqrt(C[5+j,5+j]*X)))
