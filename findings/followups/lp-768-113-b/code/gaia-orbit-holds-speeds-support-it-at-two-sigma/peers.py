# the same orbits tested on other CARMENES stars: how often does a star without this planet agree with it as well?
import csv,collections,numpy as np
from odds import *
from concurrent.futures import ProcessPoolExecutor
O={r['carmenes_id'].strip():r for r in csv.DictReader(open('obj.csv'))}; D=collections.defaultdict(list)
for r in csv.DictReader(open('all_carm.csv')):
    try: x=[float(r[k]) for k in('bjd','a_rv','err_a_rv','halpha')]
    except ValueError: continue
    if x[2]<8 and np.isfinite(x).all(): D[r['object'].strip()].append(x)
R=[r for r in csv.DictReader(open('carm.csv')) if r['in_a_rv']=='true']; g=lambda k:np.array([float(r[k]) for r in R]); t0,v0,s0=g('bjd'),g('a_rv_ms'),g('err_a_rv_ms'); C0=curves(t0)[0]
def pick(d,mode):
    # one night of the other star for each night of LP 768-113: the nearest unused one within 45 days
    t=d[:,0]; used=set(); out=[]
    for i,x in enumerate(t0):
        for j in np.argsort(abs(t-x)):
            if abs(t[j]-x)>45: break
            if j not in used: used.add(j); out.append((i,j)); break
    return np.array(out)
def job(n):
    d=np.array(sorted(D[n])); 
    if len(d)<15: return None
    k=abs(d[:,1]-np.median(d[:,1]))<8*max(1.4826*np.median(abs(d[:,1]-np.median(d[:,1]))),1); d=d[k]; p=pick(d,0)
    if len(p)<17: return None
    q=np.argsort(d[p[:,1],0]); t,v,s=d[p[q,1],0],d[p[q,1],1],d[p[q,1],2]; r=[]
    for sg in(1,-1): # the speeds and their mirror image: both are fair for a star without this planet
        a=test(t,sg*v,s); b=test(t,sg*v,s,red=.95); r.append((a[0],a[1],b[0],b[1]))
    y=(t-2457388.5)/365.25+2016; m=(y>2016)&(y<2017.3); h=(y>2017.3)&(y<2018.2); dm=v[m].mean()-v[h].mean() if m.sum()>3 and h.sum()>3 else np.nan
    if n not in O: return None  # no star data in the table
    o=O[n]; return n,o['name'],len(t),v.std(ddof=1),float(o['teff'] or 'nan'),float(o['p_rot'] or 'nan'),np.median(d[:,3]),dm,o['remarks'],r
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: Z=[z for z in ex.map(job,sorted(D)) if z]
    w=csv.writer(open('peers.csv','w'),lineterminator='\n'); w.writerow('star,name,n,scatter,teff,prot,halpha,season_change,remarks,odds,node,odds_corr,node_corr,odds_mirror,node_mirror,odds_corr_mirror,node_corr_mirror'.split(',')); 
    for z in Z: w.writerow([*z[:3],*[round(x,3) for x in z[3:8]],z[8],*[round(x,3) for r in z[9] for x in r]])
    me=[z for z in Z if z[0]=='J01339-176'][0]; print('LP 768-113 through the same code',me[2],me[3],me[9][0]); Z=[z for z in Z if z[0]!='J01339-176' and not z[8].strip()]
    for nm,f in (('all peers',lambda z:True),('scatter 5-14 m/s',lambda z:5<z[3]<14),('scatter 5-14, Teff 3150-3600',lambda z:5<z[3]<14 and 3150<z[4]<3600),('H-alpha as active or more (>1.2)',lambda z:z[6]>1.2 and z[3]<40)):
        S=[z for z in Z if f(z)]; a=np.array([r for z in S for r in z[9]]); dm=abs(np.array([z[7] for z in S])); o=me[9][0]
        print('%-34s stars %d | ln odds >= %.1f: %d of %d, median %.1f | node >= %.1f: %d | correlated: ln odds >= %.1f: %d; node >= %.1f: %d | season change >= 9.2 m/s: %d of %d'%(nm,len(S),o[0],(a[:,0]>=o[0]).sum(),len(a),np.median(a[:,0]),o[1],(a[:,1]>=o[1]).sum(),o[2],(a[:,2]>=o[2]).sum(),o[3],(a[:,3]>=o[3]).sum(),(dm>=9.2).sum(),np.isfinite(dm).sum()))
