"""For each star and camera: how many times too large does each version of the archive's correction take the star's motion? And do the speeds follow the corrections?
measure.py FOLDER TABLE   TABLE columns: name,file,ra,dec,pma,pmd (REAL motion from Gaia, thousandths of an arcsecond a year)"""
import sys,csv,json,numpy as np,collections
from scipy.optimize import least_squares
from sky import earth,berv
def cols(f):
    d=json.load(open(f)); return {p['variableName']:next((p[k] for k in p if k.endswith('Values')),None) for p in d.get('parameters',[])}
def fl(x):
    try: return float(x)
    except (TypeError,ValueError): return np.nan
def rows(f,speeds=True):
    """rows of the same exposure in both versions: camera -> t_new,t_old,B_new,B_old,v_new,v_old (km/s, m/s)"""
    C=cols(f); G=collections.defaultdict(dict)
    if not C.get('rjd'): return {}
    for i in range(len(C['rjd'])):
        if C['rv_extraction_method'][i]!='CCF' or C['pub_bibcode'][i]: continue
        G[C['instrument_name'][i],C['spectrum_id'][i]][bool(C['is_latest_drs'][i])]=(fl(C['rjd'][i]),fl(C['cal_berv'][i]),fl(C['rv'][i]) if speeds else np.nan)
    O=collections.defaultdict(list)
    for (I,s),x in G.items():
        if len(x)==2:
            a,b=x[True],x[False]
            if np.isfinite([a[0],a[1],b[0],b[1]]).all() and abs(a[1])<40 and abs(b[1])<40: O[I].append((a[0],b[0],a[1],b[1],a[2],b[2]))
    return {k:np.array(sorted(v)).T for k,v in O.items()}
mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
def factor(B,V,y,ra,de,pa,pd):
    """fits F: the motion used is F times the real one; returns F, its error, what is left (m/s)"""
    f=lambda p:1000*(B-berv(V,y,ra,de,p[0]*1000*pa,p[0]*1000*pd))-p[1]
    q=min((least_squares(f,[s,0],x_scale=[.1,10]) for s in(.001,.5,1.)),key=lambda q:q.cost); J=np.linalg.inv(q.jac.T@q.jac)[0,0]; return 1000*q.x[0],1000*(J*2*q.cost/max(len(B)-2,1))**.5,q.fun.std()
def one(R,ra,de,pa,pd,inst='CORALIE'):
    V,y=earth(R[0],ra,de,inst); W,z=earth(R[1],ra,de,inst); pa,pd=pa/1000,pd/1000
    r1=berv(V,y,ra,de,pa,pd); r0=berv(W,z,ra,de,pa,pd); want=1000*(berv(V,y,ra,de,1000*pa,1000*pd)-r1); n=1000*(R[2]-r1); a=1000*(R[3]-r0)
    o=dict(n=len(R[0]),predicted=want.std(),new_off=n.std(),old_off=a.std(),new_mid=np.median(n),old_mid=np.median(a),largest=abs(n-np.median(n)).max(),largest_abs=abs(n).max(),versions=(1000*(R[2]-R[3]-r1+r0)).std())
    o['F_new'],o['F_new_err'],o['left_new']=factor(R[2],V,y,ra,de,pa,pd); o['F_old'],o['F_old_err'],o['left_old']=factor(R[3],W,z,ra,de,pa,pd)
    dv=R[4]-R[5]; k=np.isfinite(dv)
    if k.sum()>=8 and o['versions']>5:
        d=dv[k]-np.median(dv[k]); k2=abs(d)<=np.median(d)+6*max(mad(d),10); x=(1000*(R[2]-R[3]))[k][k2]; d=dv[k][k2]; o.update(slope=np.polyfit(x,d,1)[0],corr=np.corrcoef(x,d)[0,1],dv=mad(d),dv_after=mad(d-x))
    return o
if __name__=='__main__':
    for r in csv.DictReader(open(sys.argv[2])):
        ra,de,pa,pd=(float(r[k]) for k in('ra','dec','pma','pmd'))
        for I,R in sorted(rows(sys.argv[1]+'/'+r['file']).items()):
            if R.shape[1]<8: continue
            o=one(R,ra,de,pa,pd); print('%-9s %-9s %3d (%6.1f,%6.1f)'%(r['name'],I,o['n'],pa,pd),' '.join('%s %.2f'%(k,v) if k in('slope','corr') else '%s %.1f'%(k,v) for k,v in o.items() if k!='n'),flush=True)
