"""How well does the 2020 list of 247 asteroid drifts hold up at the end of 2026? Drifts in 1e-4 au per million years.
drifts.csv: values of Greenberg et al. 2020, the JPL list of 31 December 2026, and our optical-only orbit fits
(all 91 asteroids missing from the JPL list, and 40 random listed ones as a test of the fits)."""
import csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=list(csv.DictReader(open(os.path.join(H,'drifts.csv'))));f=float
for r in R:
    q='_with_radar' if r['drift_2020_with_radar'] else '';r['sn20']=abs(f(r['drift_2020'+q]))/f(r['err_2020'+q]);r['in']=r['listed_jpl']=='1'
    if r['drift_refit']:
        o,n,e=f(r['drift_2020']),f(r['drift_refit']),f(r['err_refit']);s=1 if o>0 else -1
        r['s']=n*s/e;r['ratio']=n/o;r['gap']=abs(o-n)/e;r['x']=abs(o)/e;r['opt']=f(r['p_2020'])<=.05
A=[r for r in R if not r['in']];B=[r for r in R if r['in'] and r['drift_refit']];m=np.median
print(len(R),'drifts in 2020;',len(R)-len(A),'on the JPL list now,',len(A),'not, of which ESA has',sum(r['listed_esa_checked_if_not_jpl']=='1' for r in A))
for a,b in((0,2),(2,3),(3,4),(4,1e9),(0,3),(3,1e9)):
    s=[r for r in R if a<=r['sn20']<b];print(f'  2020 drift/error {a} to {b}: {sum(r["in"] for r in s)} of {len(s)} listed ({100*np.mean([r["in"] for r in s]):.0f} percent); median p {m([f(r["p_2020"]) for r in s]):.0e}')
d=[(f(r['drift_refit'])-f(r['drift_jpl']))/f(r['err_refit']) for r in B]
print('test on listed ones:',len(B),'refits; within 2 errors of JPL',sum(abs(x)<2 for x in d) ,'; largest',round(max(map(abs,d)),1),'; median ratio to 2020 %.2f'%m([r['ratio'] for r in B]),'; over 3 errors, same sign',sum(r['s']>3 for r in B))
for lab,s in(('missing, all',A),('missing, optical claim at p<=0.05',[r for r in A if r['opt']])):
    print(f"{lab}: {len(s)}; over 3 errors with the 2020 sign {sum(r['s']>3 for r in s)}; 2 to 3 {sum(2<r['s']<=3 for r in s)}; under 2 or other sign {sum(r['s']<=2 for r in s)}; median ratio {m([r['ratio'] for r in s]):.2f}; 2020 value off by over 3 of today's errors {sum(r['gap']>3 for r in s)}; drift/error expected if the 2020 value held {m([r['x'] for r in s]):.1f}, seen {m([r['s'] for r in s]):.1f}")
c=lambda s:', '.join(f"{k} {sum(r['outcome']==k for r in s)}" for k in('seen','between','not seen','cannot tell'))
print('outcome of the 91 (not seen = the 2020 value would now stand over 3 errors and does not show):',c(A))
later=[r for r in A if int(r['refit_last_year'])-int(r['last_year_2020'])>=4];none=[r for r in A if int(r['refit_last_year'])<=int(r['last_year_2020'])]
print(f"  {len(later)} with positions 4 or more years after the 2020 study: {c(later)}; median ratio {m([r['ratio'] for r in later]):.2f}")
print(f"  {len(none)} with no later positions: {', '.join(r['number'] or r['name'] for r in none)}")
W=[r for r in R if r['paper_warns_high_efficiency']=='1'];print('efficiency warning in the 2020 paper:',len(W),'; on the JPL list',sum(r['in'] for r in W),';',c(W))
Q=[r for r in A if r['sn20']>=3];print('missing with 2020 drift/error of 3 or more:',', '.join(f"{r['number']} ({r['outcome']})" for r in Q))
O=[r for r in R if f(r['p_2020'])<=.05];i=np.array([r['in'] for r in O]);auc=lambda x:np.mean([(a>b)+.5*(a==b) for a in x[i] for b in x[~i]])
print('chance that a listed one outranks a missing one: by drift/error %.3f, by p-value %.3f'%(auc(np.array([abs(f(r['drift_2020']))/f(r['err_2020']) for r in O])),auc(np.array([-np.log10(f(r['p_2020'])) for r in O]))))
# if every drift in the list were real: true strengths from three laws matched to the 2020 median, list cut, second look with
# (a) the median error gain of the missing ones, (b) each object's own gain
g=np.random.default_rng(3);sn=np.array([abs(f(r['drift_2020']))/f(r['err_2020']) for r in O]);N=300000
ka=[f(r['err_refit'])/f(r['err_2020']) for r in A if r['opt']];kb=[f(r['err_jpl'])/f(r['err_2020']) for r in R if r['in'] and r['err_jpl']]
for law,draw in(('exponential',lambda s:g.exponential(s,N)),('half-normal',lambda s:abs(g.normal(0,s,N))),('uniform',lambda s:g.uniform(0,2*s,N))):
    best=(9,)
    for sc in np.arange(.2,6,.1):
        t=draw(sc);z=t+g.standard_normal(N);q=abs(z)>np.quantile(sn,.05);d=abs(m(abs(z[q]))-m(sn))
        if d<best[0]: best=(d,t[q],z[q])
    _,t,z=best
    for lab,ks in(('gain of the missing',[m(ka)]),('own gain',np.minimum(1,ka+kb))):
        k=g.choice(ks,len(t));n=t+(z-t)*k*k+g.standard_normal(len(t))*k*np.sqrt(1-k*k);l=n/k*np.sign(z)<3;st=abs(z)>=3
        print(f'if all were real ({law}, {lab}): {100*l.mean():.0f} percent under 3 errors now, median ratio {m((n/z)[l]):.2f}; of 84 strong ones {84*l[st].mean():.1f}')
print(f'seen: {100*(1-i.mean()):.0f} percent of optical claims not listed; {len(Q)} strong ones missing')
with open(os.path.join(H,'chart.csv'),'w',newline='') as h:
    w=csv.writer(h);w.writerow(['drift_2020','missing_from_jpl','listed_at_jpl'])
    for r in R:
        if r['drift_refit'] and abs(f(r['drift_2020']))<=100 and abs(f(r['drift_refit']))<=100: w.writerow([r['drift_2020'],r['drift_refit'] if not r['in'] else '',r['drift_refit'] if r['in'] else ''])
