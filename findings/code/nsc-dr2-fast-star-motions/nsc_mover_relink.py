#!/usr/bin/env python3
"""nsc_mover_relink.py - rebuild the proper motion of a fast star in NOIRLab Source Catalog DR2 from its single measurements. Python standard library only.

DR2 can file one moving star as several entries, each with a short time span. This script ignores the entries, collects the measurements that lie along the expected path, and fits one motion.

  python3 nsc_mover_relink.py <GAIA_DR3_SOURCE_ID>
  python3 nsc_mover_relink.py --ra DEG --dec DEG --pmra MAS_YR --pmdec MAS_YR [--epoch 2016.0] [--pm-error MAS_YR]
  python3 nsc_mover_relink.py --list stars.csv      columns ra,dec,pmra,pmdec and optionally name,epoch,pm_error

--pm-error widens the search with time, for an input motion that is only roughly known. The result is a fit along a path you supplied: it cannot show that an unknown object is a real mover.
A warning is printed when the fitted path misses your position by more than 0.12 arcsec. It catches only part of the wrong results, and needs an input position good to a few hundredths of an arcsecond.
Data: NOIRLab Astro Data Lab, anonymous access.
"""
import argparse,csv,io,math,sys,time,urllib.parse,urllib.request
URL='https://datalab.noirlab.edu/query/query?'; T2016=57388.5; YR=365.25; WINDOW=0.7; FLOOR=0.03; MISS=0.12
def query(sql):
    u=URL+urllib.parse.urlencode({'sql':sql,'ofmt':'csv','async':'False','drop':'False'})
    for k in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'X-DL-AuthToken':'anonymous.0.0.anon_access'}),timeout=180).read().decode()
            if b.startswith('Error'): raise RuntimeError(b[:200])
            return list(csv.DictReader(io.StringIO(b)))
        except Exception as e: err=e; time.sleep(5*2**k)
    raise SystemExit(f'Data Lab query failed: {err}')
def line(P):
    """weighted straight line through (t,x,y,e): returns x0,vx,y0,vy,error of v (all arcsec, yr)"""
    w=[1/(p[3]**2+FLOOR**2) for p in P]; W=sum(w); tb=sum(a*p[0] for a,p in zip(w,P))/W; q=sum(a*(p[0]-tb)**2 for a,p in zip(w,P))
    if q<=0: return None
    r=[]
    for j in(1,2): m=sum(a*p[j] for a,p in zip(w,P))/W; v=sum(a*(p[0]-tb)*p[j] for a,p in zip(w,P))/q; r+=[m-v*tb,v]
    return (*r,1/math.sqrt(q))
def relink(M,pmra,pmdec,pm_error=0.,t0=0.):
    """M: list of (exposure, mjd, x, y, err), x east and y north in arcsec from the position at 2016.0. t0: date of the input position, in years from 2016.0.
    Returns None or a dict with the motion in mas/yr, the indices used, and miss: arcsec between the fitted and the expected position at that date."""
    t=[(m[1]-T2016)/YR for m in M]; a,b=pmra/1000,pmdec/1000
    def take(x0,vx,y0,vy,rad):
        best={}
        for i,m in enumerate(M):
            d=math.hypot(m[2]-x0-vx*t[i],m[3]-y0-vy*t[i])
            if d<=rad(t[i]) and (m[0] not in best or d<best[m[0]][0]): best[m[0]]=(d,i)
        return sorted(i for _,i in best.values())
    I=take(0,a,0,b,lambda s:WINDOW+pm_error/1000*abs(s)); f=None
    for _ in range(8):
        if len(I)<3: return None
        f=line([(t[i],M[i][2],M[i][3],M[i][4]) for i in I])
        if f is None: return None
        r=sorted(math.hypot(M[i][2]-f[0]-f[1]*t[i],M[i][3]-f[2]-f[3]*t[i]) for i in I); cut=min(WINDOW,max(.15,3*r[len(r)//2])); J=take(*f[:4],lambda s:cut)
        if J==I: break
        I=J
    if len(I)<3: return None
    f=line([(t[i],M[i][2],M[i][3],M[i][4]) for i in I]); 
    if f is None: return None
    c=sum(((M[i][2]-f[0]-f[1]*t[i])**2+(M[i][3]-f[2]-f[3]*t[i])**2)/(M[i][4]**2+FLOOR**2) for i in I)/max(1,2*len(I)-4)
    return dict(pmra=f[1]*1000,pmdec=f[3]*1000,err=f[4]*1000*math.sqrt(max(1,c)),n=len(I),miss=math.hypot(f[0]+(f[1]-a)*t0,f[2]+(f[3]-b)*t0),span=max(t[i] for i in I)-min(t[i] for i in I),used=I)
def run(name,ra,dec,pmra,pmdec,epoch,pm_error):
    cd=math.cos(math.radians(dec)); s=2016-epoch; ra+=pmra*s/3.6e6/cd; dec+=pmdec*s/3.6e6; pm=math.hypot(pmra,pmdec); r=max(6,4*(pm+pm_error)/1000+3)/3600
    R=query(f"SELECT o.id,o.ra AS ora,o.dec AS odec,o.ndet,o.pmra AS opmra,o.pmdec AS opmdec,m.exposure,m.mjd,m.ra,m.dec,m.raerr,m.decerr FROM nsc_dr2.object o JOIN nsc_dr2.meas m ON m.objectid=o.id WHERE q3c_radial_query(o.ra,o.dec,{ra:.8f},{dec:.8f},{r:.6f})")
    off=lambda a,d:(((float(a)-ra+180)%360-180)*cd*3600,(float(d)-dec)*3600); M=[(q['exposure'],float(q['mjd']),*off(q['ra'],q['dec']),math.hypot(float(q['raerr']),float(q['decerr']))/math.sqrt(2)) for q in R]
    print(f"\n{name}: expected motion ({pmra:.0f}, {pmdec:.0f}) mas/yr, {len(M)} measurements within {r*3600:.0f} arcsec")
    if not R: print('  no NSC DR2 data here'); return
    n=min(R,key=lambda q:math.hypot(*off(q['ora'],q['odec']))); print(f"  nearest catalogue entry {n['id']}: {n['ndet']} detections, motion ({n['opmra'] or '-'}, {n['opmdec'] or '-'})")
    f=relink(M,pmra,pmdec,pm_error,-s)
    if f is None: print('  fewer than 3 measurements along the path: no motion'); return
    ids=sorted({R[i]['id'] for i in f['used']}); print(f"  relinked: motion ({f['pmra']:.0f}, {f['pmdec']:.0f}) +- {f['err']:.0f} mas/yr per axis, {f['n']} detections over {f['span']:.1f} yr, from {len(ids)} entries: {', '.join(ids)}")
    if f['span']<1 or f['err']>max(pm/5,20): print('  WARNING: too short or too uncertain to be used')
    if f['miss']>MISS: print(f"  WARNING: the path misses the expected position by {f['miss']:.2f} arcsec at {epoch:g}; the motion may belong to another star")
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('gaia_id',nargs='?')
    for k in('ra','dec','pmra','pmdec'): p.add_argument('--'+k,type=float)
    p.add_argument('--epoch',type=float,default=2016.); p.add_argument('--pm-error',type=float,default=0.); p.add_argument('--list'); a=p.parse_args()
    if a.list:
        for i,r in enumerate(csv.DictReader(open(a.list))): run(r.get('name') or f'row {i+1}',*[float(r[k]) for k in('ra','dec','pmra','pmdec')],float(r.get('epoch') or 2016),float(r.get('pm_error') or 0))
    elif a.gaia_id:
        if not a.gaia_id.isdigit(): p.error('a Gaia DR3 source_id is a number')
        g=query(f'SELECT ra,dec,pmra,pmdec FROM gaia_dr3.gaia_source WHERE source_id={a.gaia_id}')
        if not g or not g[0]['pmra']: sys.exit('not in Gaia DR3, or no motion there')
        run('Gaia DR3 '+a.gaia_id,*[float(g[0][k]) for k in('ra','dec','pmra','pmdec')],2016.,a.pm_error)
    elif None not in(a.ra,a.dec,a.pmra,a.pmdec): run('star',a.ra,a.dec,a.pmra,a.pmdec,a.epoch,a.pm_error)
    else: p.error('give a Gaia id, a list, or --ra --dec --pmra --pmdec')
if __name__=='__main__': main()
