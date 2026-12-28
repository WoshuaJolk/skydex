"""Are the ultraviolet-bright controls giants without pulsations / with fast rotation (active giants)?"""
import io,contextlib,numpy as np
from scipy.stats import fisher_exact,mannwhitneyu
with contextlib.redirect_stdout(io.StringIO()): exec(open('seis.py').read())
Z={k:np.concatenate([np.array(R[k]),np.array(A[k])[new]]) for k in R}
cols=[c,lambda q:q['T']/1000-4.875,m,lambda q:q['ebv']-.03]
X=lambda q:np.array([np.ones_like(q['c'])]+[f(q) for f in cols]).T
p,r,s,_=robust(X(Z),Z['N']-Z['G']);print('all controls',len(r),'scatter',round(s,3),'target',((S['N']-S['G']-X(S)@p)[0]).round(3))
T={t['source_id']:t for t in csv.DictReader(open('dr4.csv'))}
P=np.array([pos[i] for i in Z['id']]);dd,_=tr.query(u(P[:,0],P[:,1]));osc=dd<np.radians(3/3600)
vb=np.array([float(T[i]['vbroad']) if i in T and T[i]['vbroad'] else np.nan for i in Z['id']])
var=np.array([T[i]['phot_variable_best_class'] if i in T else '' for i in Z['id']])
b=r<-.25;n=np.abs(r)<.12
print('pulsations measured: UV-bright %d/%d, normal %d/%d, p=%.1g'%(osc[b].sum(),b.sum(),osc[n].sum(),n.sum(),fisher_exact([[osc[b].sum(),(~osc[b]).sum()],[osc[n].sum(),(~osc[n]).sum()]])[1]))
print('line broadening km/s, median (16-84): UV-bright',np.nanpercentile(vb[b],[50,16,84]).round(1),'normal',np.nanpercentile(vb[n],[50,16,84]).round(1),'p=%.1g'%mannwhitneyu(vb[b&np.isfinite(vb)],vb[n&np.isfinite(vb)])[1],'target 10.1')
print('UV-bright with pulsations: vbroad',vb[b&osc])
import collections;print('variable class bright',collections.Counter(var[b]).most_common(4),'normal',collections.Counter(var[n]).most_common(4))
k=osc;v=(S['N']-S['G']-X(S)@p)[0]
print('as bright as target: pulsating',np.sum(r[osc]<=v),'/',osc.sum(),' not measured',np.sum(r[~osc]<=v),'/',(~osc).sum())
slow=vb<np.nanpercentile(vb[n],90);print('slow rotators (vbroad < %.1f) as bright: %d/%d'%(np.nanpercentile(vb[n],90),np.sum(r[slow]<=v),slow.sum()))
# twins for the spectrum check
k=osc&(np.abs(Z['c']-c0)<.045)&(Z['G']<9.6);o=np.argsort(np.abs(Z['mh'][k]-.1));I=Z['id'][k];mh=Z['mh'][k]
pick=[];
for lo in(-.5,-.4,-.3,-.2,-.1,0.,.05):pick+=list(I[(mh>=lo)&(mh<lo+(.1 if lo<0 else .05 if lo<.05 else .3))][:6])
open('twins.txt','w').write('\n'.join(pick));print(len(pick))
