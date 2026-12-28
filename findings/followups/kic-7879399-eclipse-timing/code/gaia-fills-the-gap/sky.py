"""KIC 7879399: does Gaia see a third star? 1. light-centre test 2. sky acceleration against the pull that the clock needs 3. speeds"""
import csv,numpy as np,pandas as pd,orbit;csv.field_size_limit(10**9);_a=orbit._arr
def passes(fn):
    o=[]
    for r in csv.DictReader(open(fn)):
        if r['blended'].strip().lower()=='true':continue
        y,s=_a(r['centroid_pos_al'])[1:10],_a(r['centroid_pos_error_al'])[1:10];t,psi=_a(r['obs_time_tcb'])[1:10],_a(r['scan_pos_angle'])[1:10];u=np.array([x.strip().lower().startswith('t') for x in r['used_by_agis_al'].strip('()').split(',')])[1:10];ok=np.isfinite(y)&np.isfinite(s)&(s>0)&u
        if ok.sum()<4:continue
        ok&=abs(y-np.median(y[ok]))<5*max(1.4826*np.median(abs(y[ok]-np.median(y[ok]))),.05);w=1/s[ok]**2;m=(w*y[ok]).sum()/w.sum();p=np.radians(psi[ok]);o.append((2010+(np.sum(w*t[ok])/w.sum()+float(r['obs_time_bary_corr']))/86400e9/365.25,m,max(w.sum()**-.5,y[ok].std(ddof=1)/ok.sum()**.5),np.arctan2(np.sin(p).mean(),np.cos(p).mean()),float(r['parallax_factor_al'])))
    a=np.array(sorted(o)).T;return dict(t=a[0]-2017.5,y=a[1],s=a[2],psi=a[3],f=a[4])
def cov(A,w):return np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))
if __name__=='__main__':
    for nm,i in(('pair','2105626305482465280'),('neighbour','2105626309783226880')):
        g=passes(f'ea/{i}.csv');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);B=orbit.base
        lo,hi=0,2   # extra noise so that the straight path plus slow curve fits
        for _ in range(40):
            j=(lo+hi)/2;w=1/np.hypot(g['s'],j);c=orbit.lsq(B(g,3),g['y'],w)[1];lo,hi=(j,hi) if c>len(t)-9 else (lo,j)
        print(nm,len(t),'passes, extra noise %.3f mas'%j)
        for k in(1,2,3):
            A=B(g,k);q,c=orbit.lsq(A,g['y'],w);e=np.sqrt(np.diag(cov(A,w)));print('  order',k,'chi2 %.1f'%c,'plx %.3f'%q[2],'accel (mas/yr2)',(2*q[5:7]).round(3),'+-',(2*e[5:7]).round(3),'jerk',(6*q[7:9]).round(3),(6*e[7:9]).round(3))
        if nm=='pair':
            A=B(g,2);q=np.linalg.lstsq(A*w[:,None],g['y']*w,rcond=None)[0];R=np.random.default_rng(1);n=len(t);b=[]
            for _ in range(3000):k=R.integers(0,n,n);b.append(2*np.linalg.lstsq((A*w[:,None])[k],(g['y']*w)[k],rcond=None)[0][5:7])
            b=np.array(b);l=np.hypot(b[:,0],b[:,1]);print('  sky acceleration size: median %.3f, 99.7%% below %.3f mas/yr2'%(np.median(l),np.quantile(l,.997)));LIM=np.quantile(l,.997)
            p=pd.read_csv(f'ep/{i}.csv');tp=2000+(p.mjd.values-56999.5+5455)/365.25;fl=p.g_flux.values.astype(float);j_=np.array([abs(tp-2017.5-x).argmin() for x in t]);ok=(abs(tp[j_]-2017.5-t)<.0001)&(fl[j_]>0);u=np.nanmedian(fl)/fl[j_]-1;A=np.c_[B(g,3),S*u,C*u][ok];q,c=orbit.lsq(A,g['y'][ok],w[ok]);c0=orbit.lsq(A[:,:9],g['y'][ok],w[ok])[1];e=np.sqrt(np.diag(cov(A,w[ok])));print('  light-centre test: %d passes, chi2 %.1f -> %.1f; shift E,N %s +- %s mas; flux range %.2f-%.2f'%(ok.sum(),c0,c,q[9:].round(3),e[9:].round(3),(1/(1+u[ok])).min(),(1/(1+u[ok])).max()));SH=np.hypot(*q[9:])+3*e[9:].mean();print('  3 sigma: light share x distance below %.2f mas'%SH)
    o=pd.read_csv('oc.csv');o['err']=o.err.fillna(.35)
    ex=pd.read_csv('lead.csv');T=pd.DataFrame(dict(src='TESS',year=2000+(ex.btjd+5455)/365.25,oc=ex.mid_res,err=.35));o=pd.concat([o[o.src!='TESS'],T]).sort_values('year');o.to_csv('oc_all.csv',index=False)
    print(o.round(2).to_string(index=False))
    AU=499.004784/60
    # smooth curves through the clock: natural spline knots -> acceleration averaged over the Gaia time span as astrometry sees it
    from scipy.interpolate import make_lsq_spline
    y,v,e=o.year.values,o.oc.values,o.err.values;rng=np.random.default_rng(2);res=[]
    for kn in([2014.5,2017,2019.5],[2013.5,2016,2018.5],[2015,2018,2021],[2014,2016,2018,2020.5]):
        a=[]
        for _ in range(300):
            sp=make_lsq_spline(y,v+rng.normal(size=len(y))*e*(_>0),np.r_[[y[0]]*4,kn,[y[-1]]*4],w=1/e);tt=g_t=passes('ea/2105626305482465280.csv')['t']+2017.5 if _==0 else tt;z=sp(tt)/AU;a.append(2*np.polyfit(tt-2017.5,z,2)[0])
            if _==0:c=(((sp(y)-v)/e)**2).sum()
        res.append((np.mean(a),np.std(a)));print('knots',kn,'chi2 %.0f of %d; line-of-sight acceleration over the Gaia passes %.3f +- %.3f au/yr2 = %.2f mas/yr2 at 510 pc'%(c,len(y),*res[-1],res[-1][0]*1.959))
    k=(y>2015.5)&(y<2020.2);q,C=np.polyfit(y[k]-2017.5,v[k]/AU,2,w=1/(e[k]/AU),cov='unscaled');print('Gaia+TESS times 2015.5-2020 only: %.3f +- %.3f au/yr2'%(2*q[0],2*C[0,0]**.5))
    a0=min(r[0]-0*r[1] for r in res);th=np.degrees(np.arctan(LIM/1.959/a0));print('third star must lie within %.1f deg of our line of sight: chance %.2f%%'%(th,100*(1-np.cos(np.radians(th)))));print('distance of a third star of m suns: at most %.0f au x sqrt(m) = %.0f mas x sqrt(m)'%(np.sqrt(39.48/a0),1.959*np.sqrt(39.48/a0)))
    b=pd.read_csv('gaia.csv').set_index('source_id');a,c=b.loc[2105626305482465280],b.loc[2105626309783226880];dx=(c.ra-a.ra)*np.cos(np.radians(a.dec))*3.6e3;dy=(c.dec-a.dec)*3.6e3;d=1000/1.958;print('neighbour: %.2f arcsec = %.0f au; relative motion %.2f mas/yr = %.2f km/s; bound limit %.2f km/s for 3 suns'%(np.hypot(dx,dy),np.hypot(dx,dy)*d,np.hypot(c.pmra-a.pmra,c.pmdec-a.pmdec),np.hypot(c.pmra-a.pmra,c.pmdec-a.pmdec)*4.74/1.958,42.1*np.sqrt(3/(np.hypot(dx,dy)*d))))
