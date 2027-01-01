"""Red, faint stars in M33 and M31: how often does Gaia DR4 give a false motion as large as J1621's?"""
import os
import numpy as np, pandas as pd
S=(-.5104,.1258,-.7697,.1352,.1057)
def chi(dx,ex,dy,ey,c): return np.sqrt((dx**2/ex**2-2*c*dx*dy/ex/ey+dy**2/ey**2)/(1-c**2))
print('star chi %.2f'%chi(*S))
for n,(r0,d0) in dict(m33=(23.462,30.660),m31=(10.685,41.269)).items():
    d=pd.read_csv(os.environ.get('DATA','data')+'/gaia/'+n+'.csv').dropna(subset=['pmra','pmdec','parallax']); d['bprp']=d.phot_bp_mean_mag-d.phot_rp_mean_mag
    N=len(d); d=d[(d.parallax.abs()<3*d.parallax_error)&(d.ruwe<1.2)&(d.ipd_frac_multi_peak<=2)]
    x=(d.ra-r0)*np.cos(np.radians(d0)); y=d.dec-d0
    pa,inc,R={'m33':(23,54,.45),'m31':(38,77.5,1.3)}[n]; p=np.radians(pa); u=x*np.sin(p)+y*np.cos(p); v=(x*np.cos(p)-y*np.sin(p))/np.cos(np.radians(inc)); d['rd']=np.hypot(u,v)
    for lab,k in (('disc',d.rd<(.35 if n=='m33' else 1.1)),('outside',d.rd>(.6 if n=='m33' else 2.5))):
        q=d[k]; cen=q[(q.pmra.abs()<1)&(q.pmdec.abs()<1)]; cx,cy=cen.pmra.median(),cen.pmdec.median()
        c=chi(q.pmra-cx,q.pmra_error,q.pmdec-cy,q.pmdec_error,q.pmra_pmdec_corr); m=np.hypot(q.pmra-cx,q.pmdec-cy); b=c<4
        z=pd.concat([((q.pmra-cx)/q.pmra_error)[b],((q.pmdec-cy)/q.pmdec_error)[b]])
        print(n,lab,'N',N,'->',len(q),'med G %.2f bprp %.2f'%(q.phot_g_mean_mag.median(),q.bprp.median()),'centre %.3f %.3f'%(cx,cy),'err %.2f'%q.pmra_error.median(),'MADscale %.2f'%(1.4826*(z-z.median()).abs().median()),'chi<4:',b.sum(),' 4-5.5:',((c>=4)&(c<5.5)).sum(),' chi>=6.8 & pm 0.6-1.5:',((c>=6.8)&(m<1.5)&(m>.6)).sum(),' pm>1.5:',(m>=1.5).sum())
        for lo,hi in ((2,2.4),(2.4,2.8),(2.8,3.3)):
            k2=b&(q.bprp>=lo)&(q.bprp<hi); print('    bprp %.1f-%.1f n=%d mean pm offset %.3f %.3f +- %.3f'%(lo,hi,k2.sum(),(q.pmra-cx)[k2].mean(),(q.pmdec-cy)[k2].mean(),q.pmra_error[k2].median()/max(1,k2.sum())**.5))
