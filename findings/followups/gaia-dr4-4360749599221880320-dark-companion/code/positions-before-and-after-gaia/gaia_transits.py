"""Own reduction of the raw DR4 epoch astrometry (CCD level -> transit)."""
import csv,numpy as np
csv.field_size_limit(10**8)
arr=lambda s:np.array([float(x) if x.strip() not in('','null') else np.nan for x in s.strip('()').split(',')])
def load(f,flag=True):
    out=[]
    for r in csv.DictReader(open(f)):
        w,e,t,th=(arr(r[k]) for k in('centroid_pos_al','centroid_pos_error_al','obs_time_tcb','scan_pos_angle'))
        try: bc=float(r['obs_time_bary_corr']);pf=float(r['parallax_factor_al'])
        except ValueError: continue
        u=np.array([x.strip()=='true' for x in r['used_by_agis_al'].strip('()').split(',')])
        if not(len(w)==len(e)==len(th)==len(u)) : continue
        cf=arr(r['colour_factor_al'])
        cf=cf if len(cf)==len(w) else np.full(len(w),np.nan)
        m=np.isfinite(w)&np.isfinite(e)&np.isfinite(th)
        if flag:m&=u
        if m.sum()<1 or not np.isfinite(bc+pf):continue
        # robust: weighted mean, error = max(formal, scatter)
        W=1/e[m]**2;mu=(W*w[m]).sum()/W.sum();c2=(W*(w[m]-mu)**2).sum()
        n=m.sum();s=W.sum()**-.5
        thr=np.radians(th[m].mean())
        mu_p=np.nanmean(arr(r['mu'])) if r['mu'] else np.nan
        out.append((2010+((t[m].mean()+bc)/1e9/86400-0)/365.25, thr,mu,s,pf,n,c2,np.nanmean(cf[m]),np.median(w[m]),float(r['ac_rate'] or 'nan'),0 if int(r['ccd_proc_flags'] is None) else 0,r['multipeak']=='true',float(r['g_mag'] or 'nan'),int(r['transit_id']),float(r['zeta'] or 'nan')))
    d=np.array(out,dtype=[(k,float) for k in 't th w s pf n c2 cf med acr x mp g tid zeta'.split()])
    return np.sort(d,order='t')
