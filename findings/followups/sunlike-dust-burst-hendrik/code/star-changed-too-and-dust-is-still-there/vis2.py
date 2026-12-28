"""Visible light of the star against 10 comparison stars in the same ASAS-SN cameras, and with Gaia; against the dust"""
import numpy as np,pandas as pd,glob,json
Y=lambda m:2000+(m-51544.5)/365.25
def rd(f):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].copy();d['mjd']=d.bjd-2400000.5;d=d.dropna(subset=['flux']);d=d[d.flux_err<2.5*d.groupby('band').flux_err.transform('median')];d['h']=np.floor(Y(d.mjd)*2)/2+.25
    d['k']=d.band+d.camera;m=d.groupby('k').flux.transform('median');d['r']=d.flux/m;d=d[abs(d.r-1)<.5]
    return d.groupby(['k','h']).r.agg(['median','size','std'])
S=rd('as.csv');C=[rd(f) for f in glob.glob('n5*.csv')];print(len(C),'comparison stars')
def comb(x,others):
    """camera by camera divided by the median of the comparison stars, then averaged"""
    o=pd.concat([c['median'].where(c['size']>12) for c in others],axis=1).median(axis=1);r=(x['median'].where(x['size']>12)/o).dropna();n=x['size'][r.index];r=r.reset_index();r['n']=n.values;r['b']=r.k.str[0]
    # common level per camera: solve light(b,h)+offset(camera)
    out={}
    for b,q in r.groupby('b'):
        q=q.copy();q['off']=0.
        for _ in range(50):
            l=q.assign(v=(q[0] if 0 in q else q['median'])-q.off).groupby('h').apply(lambda z:np.average(z.v,weights=z.n));q['off']=((q[0] if 0 in q else q['median'])-q.h.map(l)).groupby(q.k).transform('mean')
        out[b]=l
    return out
s=comb(S,C);cc=[comb(C[i],C[:i]+C[i+1:]) for i in range(len(C))]
P={}
for b in'Vg':
    z=pd.DataFrame([c[b] for c in cc]);z=z.div(z.median(axis=1),axis=0);a=s[b]/s[b].median();sp=1.48*(z-1).abs().median();P[b]=[(h,float(a[h]),float(sp[h])) for h in a.index];print(b);print(pd.DataFrame(dict(star=a,spread=sp,low=z.min(),high=z.max())).round(4).T.to_string());print('  range: star %.3f, comparison stars'%(a.max()-a.min()),np.sort((z.max(axis=1)-z.min(axis=1)).values).round(3))
json.dump(P,open('asas.json','w'))
