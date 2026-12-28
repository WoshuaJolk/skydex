"""The numbers on the page, from the tables in this folder (python check.py; needs numpy)"""
import csv, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); T=lambda n: list(csv.DictReader(open(os.path.join(H,n)))); f=lambda R,k: np.array([float(r[k]) for r in R]); B256,B64=.9662,.8738
S=T('swift_scores.csv'); F=T('fermi_scores.csv'); grb={r['burst'] for r in T('fermi_bursts.csv') if r['class']=='GRB'}
def show(R,key,pair,partner,name):
    p=next(r for r in R if r[key]==pair); u=[r for r in R if r[key] not in (pair,partner)]; r=f(u,'r256'); o=np.argsort(-r); ok=np.sqrt(f(u,'signal')*partner_signal)>=B256
    print(f"{name}: pair r256 {p['r256']} r64 {p['r64']}; other bursts {len(u)}; best {[(u[i][key],u[i]['r256'],u[i]['r64']) for i in o[:3]]}; highest r64 {f(u,'r64').max():.3f}; median {np.median(r):.2f}; at the bar {int(((r>=B256)&(f(u,'r64')>=B64)).sum())}; bright enough for {B256}: {ok.sum()}")
    return {u[i][key] for i in np.where(ok)[0]}
partner_signal=.9729; a=show(S,'grb','251214B',None,'GRB 251115A (Fermi) against Swift')
partner_signal=.9653; b=show([r for r in F if r['burst'] in grb],'burst','bn251115139','bn251214377','GRB 251214B (Swift) against Fermi')
V=[r for r in T('fermi_vs_fermi.csv') if r['burst'] in grb]; p=next(r for r in V if r['burst']=='bn251214377'); u=[r for r in V if r['burst'] not in ('bn251115139','bn251214377')]; w=sorted([r for r in u if float(r['r256'])>=float(p['r256'])],key=lambda r:-float(r['r256'])); print(f"GRB 251115A (Fermi) against Fermi: Fermi's own record of GRB 251214B r256 {p['r256']} r64 {p['r64']}; other bursts {len(u)}; matching better: {len(w)} {[(r['burst'],r['r256'],r['r64']) for r in w]}")
Q=T('same_burst.csv'); q=f(Q,'r256'); q6=f(Q,'r64'); lim=np.sqrt(f(Q,'signal_swift')*f(Q,'signal_fermi')); two=sum(r['grb'] in a and r['burst'] in b for r in Q); n=len(a)+len(b)-two
print(f'bright enough, each burst counted once: {len(a)}+{len(b)}-{two} = {n}; none matches: rate below {100*(1-.05**(1/n)):.2f}% (95%)')
k=lim>=B256; print(f'one burst seen by both spacecraft: {len(Q)}; bright enough {k.sum()}, of which at the bar {int(((q>=B256)&(q6>=B64))[k].sum())}, above 0.90 {int((q>.9001)[k].sum())}, median {np.median(q[k]):.3f}')
pl=np.sqrt(.9653*.9729); k=abs(lim-pl)<=.01; print(f'  noise like the pair (ceiling {pl:.3f} +- 0.01): {k.sum()}, median {np.median(q[k]):.3f}, middle two thirds {np.percentile(q[k],16):.3f} to {np.percentile(q[k],84):.3f}; above the pair (0.966 to 0.968): {(q[k]>.9675).sum()}')
E=T('entry_sample.csv'); h=f(E,'hardness_ratio'); m=int(((h<=1.2)&(h>=1/1.2)).sum()); print(f"unrelated pairs at the bar, any burst: {len(T('pairs_at_the_bar.csv'))} of 6,917,486; with the entry's sample cuts: {len(E)} of 251,350 = {100*len(E)/251350:.3f}% (entry: 20 of 39,621 = {100*20/39621:.3f}%); also hardness within 20%: {m} = {100*m/251350:.3f}% (entry: 9 = {100*9/39621:.3f}%); two pulses: {sum(r['fermi_two_pulses']=='1' for r in E)}")
