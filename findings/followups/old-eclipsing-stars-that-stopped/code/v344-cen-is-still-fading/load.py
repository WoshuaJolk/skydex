import numpy as np,pandas as pd
def data():
    t=pd.read_csv('v344_cen_tess.csv');T={f'TESS {s}':(x.bjd.values,-2.5*np.log10(1+x.flux.values),np.full(len(x),.004)) for s,x in t.groupby('sector')}
    a=pd.read_csv('v344_cen_asas3.csv');T['ASAS-3 V']=(a.hjd.values,a.off.values,np.full(len(a),.04))
    n=pd.read_csv('asassn.csv');n=n[(n.quality==0)&(n.detected==1)]
    for b in'Vg':x=n[n.band==b];T['ASAS-SN '+b]=(x.bjd.values,x.mag.values-x.mag.median(),np.maximum(x.mag_err.values if 'mag_err' in x else .02,.01))
    g=pd.read_csv('v344_cen_gaia.csv')
    for b in('g','bp','rp'):T['Gaia '+b]=(g.bjd.values,(g[b]-g[b].median()).values,np.full(len(g),.01))
    p=pd.read_csv('v344_cen_plates.csv');T['plates']=(p.hjd.values,p.off.values,p.err.values);return T
