"""Amendment 2. Eligibility from exposure dates and depths alone. No NSC detection of the star enters it.
Each exposure that covers the star gets a chance p of detecting it, from its distance to the pointing and from depth95 minus the magnitude expected in that band. The chances were measured on slow stars
(calibrate_depth.py): about 0.8 from 0.5 to 6 mag above the depth limit, falling towards saturation. Eligible: expected detections (sum of p) at least 6; at least 3 nights and 365 days between exposures with p over 0.3;
expected motion error, with 30 mas for every detection and weights p, at most 10 mas/yr. Brown dwarfs: z = J+2.8 (L) or J+3.5 (T, Y), Y = J+1.9, other bands not counted, depth taken 0.5 mag shallower."""
import csv,json,math,numpy as np; from common import *
from scipy.spatial import cKDTree
NEXP=6; FLOOR=30.; PMIN=.3; RAD={'c4d':1.05,'k4m':.25,'ksb':.45}
PQ=([-1,0,.25,.75,1.25,6.,6.75,7.25,7.75,8.25,8.75,9.25,10],[0,.1,.4,.77,.82,.76,.59,.54,.46,.39,.14,.07,0])
class Elig:
    def __init__(s):
        E=list(csv.DictReader(open(C+'exposure.csv'))); s.v=lambda a,d:np.array([math.cos(d)*math.cos(a),math.cos(d)*math.sin(a),math.sin(d)])
        s.T=cKDTree(np.array([s.v(math.radians(float(e['ra'])),math.radians(float(e['dec']))) for e in E])); s.r=np.array([RAD[e['instrument']] for e in E]); s.t=np.array([float(e['mjd']) for e in E]); s.d=np.array([float(e['depth95'] or 'nan') for e in E]); s.b=np.array([e['filter'] for e in E]); s.x=np.array([e['exposure'] for e in E]); s.fit=json.load(open(C+'mag_fit.json'))
    def exp(s,st):
        """exposures that may detect the star, in date order, and the chance for each"""
        p=s.v(math.radians(st['ra']),math.radians(st['dec'])); I=np.array(s.T.query_ball_point(p,2*math.sin(math.radians(1.05/2))),int)
        if not len(I): return I,np.array([])
        a=np.degrees(2*np.arcsin(np.linalg.norm(s.T.data[I]-p,axis=1)/2)); k=a<=s.r[I]; I,a=I[k],a[k]
        if st.get('J') is not None: m={'z':st['J']+(2.8 if st['sp']<20 else 3.5),'Y':st['J']+1.9}; lo=.5
        else:
            c=st['bp_rp'] if np.isfinite(st['bp_rp']) else 2.; m={b:st['phot_g_mean_mag']+np.dot(f,[1,c,c*c,c**3]) for b,f in s.fit.items()}; lo=0.
        q=s.d[I]-lo-np.array([m.get(b,99.) for b in s.b[I]]); w=np.where(np.isfinite(q),np.interp(np.nan_to_num(q,nan=-9),*PQ),0)*np.where((a>.95)&(s.r[I]>1),.45,1.); k=w>.02; I,w=I[k],w[k]; o=np.argsort(s.t[I],kind='stable'); return I[o],w[o]
    def ok(s,st):
        I,w=s.exp(st); n=float(w.sum())
        if n<NEXP: return False,'under 6 expected detections',n
        t=s.t[I]; g=t[w>PMIN]
        if len(set(np.floor(g-.2)))<NNIGHT: return False,'under 3 nights',n
        if np.ptp(g)<SPANMIN: return False,'under 1 year',n
        tb=(w*t).sum()/n
        if FLOOR/math.sqrt((w*((t-tb)/YR)**2).sum())>SPMMAX: return False,'expected error over 10 mas/yr',n
        return True,'ok',n
