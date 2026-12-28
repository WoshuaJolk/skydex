"""Same test on other bright short-period eclipsing pairs, and the target with brightness values shuffled between passes"""
import os,glob
from fov import *
def run(g,ex=.1,starts=None):
    t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;v=g['fov'];w=1/np.hypot(g['s'],ex)
    def f(p,ret=0):
        d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);A=np.c_[B(g,2),(v>0)*d*d/1e3,(v<0)*d*d/1e3];q=orbit.lsq(A,g['y']-d*u,w)[0];r=g['y']-d*u-A@q;return (r,q) if ret else r*w
    c0=orbit.lsq(B(g,3),g['y'],w)[1];p=orbit.lsq(np.c_[B(g,2),S*u,C*u],g['y'],w)[0][7:]
    st=[(p[0],p[1],0,0)]+[(30*np.sin(a),30*np.cos(a),0,0) for a in np.arange(0,6.28,1.05)]
    b=min((least_squares(f,s,x_scale=[10]*4,max_nfev=40) for s in st),key=lambda z:z.cost);k=max(1,2*b.cost/(len(t)-13))
    try:cov=np.linalg.inv(b.jac.T@b.jac)*k;e=np.sqrt((cov[0,0]+cov[1,1])/2)
    except np.linalg.LinAlgError:e=np.nan
    return c0,2*b.cost,b.x,e
if __name__=='__main__':
    g=addfov(target(),'EA.dat');c0,c1,p,e=run(g);print('V2173 Cyg n %d chi2 %.0f -> %.0f, %.1f +- %.1f mas'%(len(g['t']),c0,c1,np.hypot(*p[:2]),e))
    R=np.random.default_rng(0);sh=[]
    for _ in range(100):h=dict(g);h['F']=R.permutation(g['F']);sh.append(run(h)[1])
    print('brightness shuffled x100: lowest chi2 %.0f, median %.0f'%(min(sh),np.median(sh)))
    c=pd.read_csv('ctl.csv',dtype={'source_id':str}).set_index('source_id');o=[]
    for f in sorted(glob.glob('ca/*.csv')):
        s=os.path.basename(f)[:-4]
        try:
            h=passes(f);p=pd.read_csv(f'ep/{s}.csv');F=p.g_flux.values.astype(float);h=addfov(match(h,p.mjd.values-56999.5,F/np.nanmedian(F)),f)
            if len(h['t'])<30:continue
            a=run(h)
        except Exception as x:print(s,repr(x)[:80]);continue
        q=c.loc[s];o.append((s,q.g,1/q.frequency,q.ruwe,q.a,q.ph,len(h['t']),np.std(h['F']),a[0],a[1],np.hypot(*a[2][:2]),a[3],np.degrees(np.arctan2(*a[2][:2]))%180))
    d=pd.DataFrame(o,columns='id G P ruwe ipd ipd_ph n sdF chi0 chi1 shift err PA'.split());d['ratio']=d.chi0/d.chi1;d['sig']=d['shift']/d.err;d.round(3).to_csv('ctl_res.csv',index=False);print(d.sort_values('ratio').round(2).to_string())
