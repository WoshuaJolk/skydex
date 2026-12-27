#!/usr/bin/env python3
"""Prints the tables of this entry from stars.csv and controls.csv, which must lie beside it. Needs numpy; draws figure.webp if matplotlib is present and --figure FILE is given."""
import csv,math,os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); L=lambda f:list(csv.DictReader(open(os.path.join(H,f)))); S={r['gaia_dr3']:r for r in L('stars.csv') if r['blended']!='1'}; K=L('controls.csv'); BINS=[(.1,.2),(.2,.3),(.3,.4),(.4,.5),(.5,.6),(.6,.8),(.8,1.2)]; SN=('any','largest','nearest'); rng=np.random.default_rng(6)
speed=lambda r:math.hypot(float(r['pmra']),float(r['pmdec']))/1000; lost=lambda r:[int(r['lost_'+k]) for k in SN]; T={}
def wilson(p,n,z=1.96): d=1+z*z/n; a=(p+z*z/2/n)/d; b=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return a-b,a+b
for name in('matched','frozen'):
    P=[(S[c['partner']],c) for c in K if c['set']==name and c['blended']!='1' and c['partner'] in S and speed(S[c['partner']])>=.1]; v=np.array([speed(a) for a,_ in P]); y=np.array([lost(a) for a,_ in P],float); c=np.array([lost(b) for _,b in P],float)
    cell=np.array([math.floor(float(a['ra'])/15)*100+math.floor((math.sin(math.radians(float(a['dec'])))+1)*6) for a,_ in P]); u,i=np.unique(cell,return_inverse=True); W=np.array([np.bincount(rng.integers(0,len(u),len(u)),minlength=len(u)) for _ in range(4000)])[:,i]
    print(f'\n{name} slow stars, {len(P)} pairs: loss above the slow stars in points (95 % interval) any / largest / nearest | slow stars lost, %'); T[name]=(v,y,c)
    for lo,hi in BINS+[(.5,99)]:
        k=(v>=lo)&(v<hi); d=(y-c)[k]; b=W[:,k]@d/W[:,k].sum(1)[:,None]; I=100*np.percentile(b,[2.5,97.5],axis=0); print(f'  {lo}-{hi} pairs {k.sum():3d}  '+' / '.join(f'{100*d[:,j].mean():+.0f} ({I[0,j]:.0f} to {I[1,j]:.0f})' for j in range(3))+' | '+' / '.join(f'{100*x:.0f}' for x in c[k].mean(0)))
A=[r for r in S.values() if speed(r)>=.1]; Q=[r for r in A if r['predicted_any'] and speed(r)>=.3]; print(f"\nstars above 0.1: {len(A)} | prediction right (any, above 0.3): {sum((float(r['predicted_any'])>=.5)==(r['lost_any']=='1') for r in Q)} of {len(Q)}")
Z=[r for r in A if r['lost_any']=='1']; print(f"lost (any) {len(Z)}: relinked right, path 20 % off {sum(r['relinked_right_20pc_off']=='1' for r in Z)}, wrong but usable-looking {sum(r['relinked_wrong']=='1' for r in Z)} | empty sky gives a motion {sum(r['relinked_empty_sky']=='1' for r in A)} of {len(A)}")
N=[r for r in A if speed(r)>=.5]; print(f"nearest entry wrong above 0.5: {sum(r['lost_nearest']=='1' for r in N)} of {len(N)}"); print('outcomes, all above 0.1:',{k:sum(r['outcome']==k for r in A) for k in sorted({r['outcome'] for r in A})})
M=[[sum((float(r['predicted_any'])>=.5)==a and (r['lost_any']=='1')==b for r in Q) for b in(True,False)] for a in(True,False)]; n=len(Q); w=wilson((M[0][0]+M[1][1])/n,n); O=[r for r in A if speed(r)>=.3 and not r['predicted_any']]
print(f"the prediction in detail: said lost, was lost {M[0][0]}; said lost, was fine {M[0][1]}; said fine, was fine {M[1][1]}; said fine, was lost {M[1][0]} | right {100*(M[0][0]+M[1][1])/n:.0f} % (95 % interval {100*w[0]:.0f}-{100*w[1]:.0f}) | always guessing 'fine' {100*(M[0][1]+M[1][1])/n:.0f} % | under 6 detections, so no prediction: {len(O)} stars, {sum(r['lost_any']=='1' for r in O)} of them lost")
print('\nfast stars themselves: arcsec/yr, stars, no entry right, nearest entry wrong')
for lo,hi in BINS+[(1.2,99)]: X=[r for r in A if lo<=speed(r)<hi]; print(f'  {lo}-{hi}: {len(X)} stars, {100*np.mean([r["lost_any"]=="1" for r in X]):.0f} %, {100*np.mean([r["lost_nearest"]=="1" for r in X]):.0f} %')
print(f'relinking, path 20 % off: no usable motion for {len(Z)-sum(r["relinked_right_20pc_off"]=="1" for r in Z)-sum(r["relinked_wrong"]=="1" for r in Z)} of {len(Z)} lost stars\n')
for lo,hi in((.02,.05),(.05,.1)): X=[r for r in S.values() if lo<=speed(r)<hi]; print(f'slow stars {lo}-{hi}: lost {sum(r["lost_any"]=="1" for r in X)} of {len(X)}')
V=L('corrections.csv'); H2=lambda r:r['nearest_pmra']!='' and r['nearest_pmdec']!=''; big=lambda r:H2(r) and math.hypot(float(r['nearest_pmra']),float(r['nearest_pmdec']))>1e4; ok=[r for r in V if H2(r) and not big(r)]; off=sorted(math.hypot(float(r['nearest_pmra'])-float(r['gaia_pmra']),float(r['nearest_pmdec'])-float(r['gaia_pmdec'])) for r in ok); two=[r for r in V if int(r['entries'])>=2]; J=[r for r in V if r['joined_agrees_with_gaia']=='1']
print(f"\ncorrections.csv: nearest entry wrong for {len(V)} stars: no motion {sum(not H2(r) for r in V)}, above 10 arcsec/yr {sum(big(r) for r in V)}, believable {len(ok)} (median difference from Gaia {off[len(off)//2]:.0f} mas/yr) | {len(two)} stars in two or more entries, {sum(int(r['entries']) for r in two)} in all | joined motion usable for {sum(r['joined_pmra']!='' for r in V)}, agrees with Gaia for {len(J)}, median error {sorted(float(r['joined_error']) for r in J)[len(J)//2]:.0f} mas/yr")
def example(a):
    # One star of the sample (Gaia DR3 6250213984568447872): all its sightings, coloured by the catalogue entry they were filed under.
    R=L('example_star.csv'); s=S['6250213984568447872']; X=np.array([2014.0,2020.0]); a.plot(X,-float(s['pmra'])/1000*(X-2016),'--',color='0.55',lw=2.5,label='true path (Gaia)')
    for k,col in zip(sorted({r['entry'] for r in R}),('#1f5fa8','#d9730d','#3f9b57','#8e44ad','#c0392b')):
        Q=[r for r in R if r['entry']==k]; a.plot([float(r['year']) for r in Q],[float(r['west_arcsec']) for r in Q],'o',color=col,ms=15,mec='white',mew=1.5,label=f'entry {k}: {len(Q)} sightings')
    a.set_xlim(*X); a.set_xticks(range(2014,2021)); a.set_xlabel('year'); a.set_ylabel('distance moved west (arcsec)'); a.legend(loc='upper left',frameon=False,fontsize=20); a.grid(alpha=.25); a.set_title('One star, filed as five objects',weight='bold',pad=14)
if '--figure' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':21,'axes.linewidth':1.6}); f,(left,a)=plt.subplots(1,2,figsize=(23,9.2)); example(left); a.set_title('How often it happens',weight='bold',pad=14); v,y,c=T['matched']
    for j,k,col,n,m in((2,'predicted_nearest','#c0392b','entry nearest to the star','o'),(0,'predicted_any','#1f5fa8','every entry of the star','s')):
        x=[];q=[];e=[];p=[];px=[]
        for lo,hi in BINS:
            z=(v>=lo)&(v<hi); r=y[z,j].mean(); w=wilson(r,z.sum()); x.append(np.median(v[z])); q.append(100*r); e.append((100*(r-w[0]),100*(w[1]-r))); p.append(100*np.mean([float(r[k]) for r in A if r[k] and lo<=speed(r)<hi]))
        a.plot(x,p,'--',color=col,lw=1.8,alpha=.6,label='_'); a.errorbar(x,q,yerr=np.array(e).T,fmt=m+'-',color=col,lw=3.2,ms=12,capsize=6,label=n)
    x=[];q=[];e=[]
    for lo,hi in((.02,.05),(.05,.1)): X=[r for r in S.values() if lo<=speed(r)<hi]; r=np.mean([r['lost_any']=='1' for r in X]); w=wilson(r,len(X)); x.append(np.median([speed(r) for r in X])); q.append(100*r); e.append((100*(r-w[0]),100*(w[1]-r)))
    a.errorbar(x,q,yerr=np.array(e).T,fmt='D',color='0.35',ms=11,capsize=6,lw=2.5); m=100*c[:,0].mean(); a.plot([.025,1.2],[m,m],color='0.35',lw=3.2,label='slow stars, same colour'); a.plot([],[],'k--',lw=1.8,alpha=.6,label='predicted from visit dates')
    a.set_xscale('log'); a.set_xticks([.03,.1,.2,.3,.5,1]); a.set_xticklabels(['0.03','0.1','0.2','0.3','0.5','1']); a.minorticks_off(); a.set_xlim(.025,1.25); a.set_ylim(0,100); a.set_xlabel('speed of the star (arcsec per year)'); a.set_ylabel('catalogue motion wrong or missing (%)'); a.legend(loc='upper left',frameon=False,fontsize=20); a.grid(alpha=.25); plt.tight_layout(); plt.savefig(sys.argv[sys.argv.index('--figure')+1],dpi=100)
