"""Would a weak fast beat have been seen after 2021? A sine of the old period, a quarter (ZTF) or a third (ATLAS) as strong as before, is added to every later season of AW Lyn
with 40 random phases, and the season is fitted again. Writes plants.csv (about three minutes). Run: uv run --with numpy python plants.py"""
import csv,os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import measure as M; from beats import fit,wrong,seasons,yr
O=[]; rng=np.random.default_rng(7)
for sv,D,size,least in (('ZTF',M.ztf('aw_lyn'),.110,50),('ATLAS',M.atlas('aw_lyn'),100.,80)):
    t,y,e,g=D; se=seasons(t)
    for q in np.unique(se):
        j=se==q
        if j.sum()<least or yr(t[j].mean())<2021.6: continue
        a=(t[j],y[j],e[j],g[j]); R=fit(*a,.46487,.34486,w0=.0003,w1=.0003); w=wrong(*a,R); got=[]
        for _ in range(40):
            z=y[j]+size/2*np.sin(2*np.pi*(t[j]/.34486+rng.random())); got.append(fit(t[j],z,e[j],g[j],.46487,.34486,w0=.0003,w1=.0003)['fast'])
        O.append(dict(survey=sv,start=f"{R['t0']:.2f}",end=f"{R['t1']:.2f}",points=R['n'],planted_swing=size,seen_without_plant=f"{R['fast']:.3f}",wrong_99=f"{w[1]:.3f}",planted_found=f"{np.mean(np.array(got)>w[1]):.2f}",planted_median=f"{np.median(got):.3f}")); print(*O[-1].values(),flush=True)
with open(os.path.join(H,'plants.csv'),'w',newline='') as f: w=csv.DictWriter(f,O[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(O)
