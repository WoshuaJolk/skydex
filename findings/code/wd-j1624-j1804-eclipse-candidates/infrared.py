"""Recalculate the estimated excess over the white dwarf in J and Ks.
The four rows share images. Their errors are not independent.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.interpolate import RegularGridInterpolator

def run(root):
    grid=pd.read_csv(root/'model_colors.csv')
    data=pd.read_csv(root/'infrared_inputs.csv')
    rng=np.random.default_rng(4)
    samples=20000
    out=[]
    for r in data.itertuples():
        temperature=np.clip(rng.normal(r.kelvin,r.err_k,samples),6000,60000)
        gravity=np.clip(rng.normal(r.logg,r.err_logg,samples),7,9)
        rng.normal(r.pc,r.err_pc,samples)  # preserve the original draw order
        av=np.maximum(rng.normal(r.av,r.av/2,samples),0)
        row=[r.star,r.measurement]
        for band,m,err,k in [('J',r.J,r.J_err,.29),('Ks',r.Ks,r.Ks_err,.12)]:
            a=grid.pivot(index='Teff',columns='logg',values=band)
            g=grid.pivot(index='Teff',columns='logg',values='G3')
            model=lambda x:RegularGridInterpolator((x.index,x.columns),x.values,bounds_error=False,fill_value=None)(np.c_[temperature,gravity])
            expected=model(a)-model(g)+(r.g_normalization-.86*av)+k*av
            extra=10**(-.4*(m-expected))*(1+rng.normal(0,err/1.0857,samples))-1
            lo,mid,hi=np.percentile(extra,[16,50,84])
            row.extend([np.median(expected),100*mid,50*(hi-lo)])
        out.append(row)
    return pd.DataFrame(out,columns='star measurement expected_J J_extra_pct J_err_pct expected_Ks Ks_extra_pct Ks_err_pct'.split())

if __name__=='__main__':
    print(run(Path(__file__).parent).to_csv(index=False,float_format='%.5f'),end='')
