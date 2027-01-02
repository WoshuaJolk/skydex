"""Orbit-blind pre-main-sequence flag: height above the inactive-dwarf sequence in de-reddened absolute magnitude vs colour."""
import numpy as np, analyse as A
def cmd(R):
    g=lambda k:np.array([A.fl(r[k]) for r in R]); p=g('parallax')-np.nan_to_num(g('tentative_parallax_bias'))
    return g('bp_rp')-g('ebpminrp'), g('phot_g_mean_mag')+5*np.log10(p/100)-g('ag')
def height(R,ctrl):
    """magnitudes brighter than the median inactive dwarf of the same colour"""
    c0,m0=cmd(ctrl); e=np.arange(.9,2.6,.1); x=[];y=[]
    for lo in e:
        k=(c0>=lo)&(c0<lo+.1)&np.isfinite(m0)
        if k.sum()>=50: x.append(lo+.05); y.append(np.median(m0[k]))
    c,m=cmd(R); h=np.interp(c,x,y)-m; h[(c<1.0)|(c>x[-1]+.05)|~np.isfinite(h)]=np.nan; return h
def young(R,ctrl):
    """YOUNG: Gaia YSO variability class, or 0.8-1.8 mag above the sequence with logg >= 3.9"""
    h=height(R,ctrl); lg=np.array([A.fl(r['logg']) for r in R]); return np.array(['YSO' in r['phot_variable_best_class'] for r in R])|((h>=.8)&(h<1.8)&(lg>=3.9))
