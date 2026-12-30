# compare each track with the official checker: one date per request, position and drift must both agree
import sys,time,numpy as np,pandas as pd,concurrent.futures as cf; from mpcb import batch,parse
def ident(f,rad=5):
    f=f.reset_index(drop=True); B=[]
    for _,g in f.groupby(f.night):
        for k in range(0,len(g),12): B.append(g.iloc[k:k+12])
    def go(s):
        for _ in range(3):
            try:
                o=parse(batch(s,rad=rad))
                if all(i in o for i in s.index): return o
            except Exception: pass
            time.sleep(2)
        return {}
    R={}
    with cf.ThreadPoolExecutor(3) as ex:
        for o in ex.map(go,B): R.update(o)
    M=[];S=[]
    for i,r in f.iterrows():
        o=R.get(i)
        if o is None: M.append('NOT CHECKED'); S.append(np.nan); continue
        # checker gives motion in arcsec per hour
        m=sorted([(np.hypot(a[1],a[2]),a[0],a[3],a[4]) for a in o if np.hypot(a[3]-r.vx,a[4]-r.vy)<1.2+3*r.sn]); M.append('; '.join(f"{a[1]} {a[0]:.1f}'" for a in m[:2])); S.append(m[0][0] if m else np.nan)
    f['mpc']=M; f['sep']=S; return f
if __name__=='__main__':
    G=pd.read_pickle('trk1.pkl'); f=G[(G.zb>26)&(G.rms<.3)]; f=ident(f); f.to_pickle('idt.pkl'); pd.set_option('display.width',220); print(len(f)); print(f[['night','nd','ra','dec','vx','vy','sn','span','rms','zmin','zb','zmax','mag','H','el','mpc']].sort_values(['ra','night']).round(2).to_string(index=False))
