"""run_link.py list.csv targets|ALL : per pointing-season, tracklets (static veto from all years) + links, real and mirrored"""
import sys,os,pickle,time; sys.path.insert(0,'src'); import numpy as np,pandas as pd; OUT='data/cfht/lnk/'
def job(a):
    import trk,link2; E,ps=a; e=E[E.target_name==ps]; f=f'{OUT}{ps}.pkl'
    if os.path.exists(f): return ps,'have'
    ra,de=e.s_ra.median(),e.s_dec.median(); o=E[(np.hypot(((E.s_ra-ra+180)%360-180)*np.cos(np.radians(de)),E.s_dec-de)<1.3)]
    have=[os.path.exists(f'{trk.CAT}{i}.q') for i in o.observationID]; o=o[have]
    if not all(os.path.exists(f'{trk.CAT}{i}.q') for i in e.observationID) and not os.path.exists('data/cfht/FINAL'): return ps,'incomplete'
    D=trk.load(o); k=(abs(((D.ra-ra+180)%360-180)*np.cos(np.radians(de)))<.62)&(abs(D.dec-de)<.62); D=D[k].reset_index(drop=True); sea=e.night.min()-70,e.night.max()+70; res={}
    for sg in (1,-1):
        R,M=trk.tracklets(D,sg)
        if len(R): s=((R.night>=sea[0])&(R.night<=sea[1])).values; M=[M[i] for i in np.where(s)[0]]; R=R[s].reset_index(drop=True)
        L=link2.link(R,M,D,sg) if len(R) else []; 
        for l in L: l['det']=D.loc[l['ids']]
        res[sg]=(R,[D.loc[m] for m in M] if sg==1 else None,L)
    inj=[]; 
    pickle.dump(res,open(f,'wb')); r=res[1][0]; n=lambda sg,c:sum(1 for l in res[sg][2] if l['syn']==(-1,-1) and l['minsnr']>c)
    return ps,f"trk {0 if not len(r) else (r.syn==-1).sum()} mirr {0 if not len(res[-1][0]) else (res[-1][0].syn==-1).sum()} | syn links {len({l['syn'][0] for l in res[1][2] if l['syn'][0]==l['syn'][1]>=0})} | links real/mirror snr>4: {n(1,4)}/{n(-1,4)}  >6: {n(1,6)}/{n(-1,6)}  >8: {n(1,8)}/{n(-1,8)}"
if __name__=='__main__':
    import multiprocessing as mp; os.makedirs(OUT,exist_ok=True); E=pd.read_csv(sys.argv[1]); T=E.target_name.drop_duplicates().tolist() if sys.argv[2]=='ALL' else sys.argv[2].split(','); np_=int(sys.argv[3]) if len(sys.argv)>3 else 3; t=time.time()
    with mp.get_context('spawn').Pool(np_) as p:
        for r in p.imap_unordered(job,[(E,x) for x in T]): print(round(time.time()-t),*r,flush=True)
