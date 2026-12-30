# what tells right from wrong periods: type of solution and Gaia's own period error; then the same rule applied to the 855 orbits of the entry; and the entry's verdicts against the truth
from truth import *; import json
C=json.load(open('big.json')); L=[c for c in C if 1500<=c['gaia']<2200]; ok=lambda c:abs(c['true']/c['gaia']-1)<.25; S=lambda c:c['type'].startswith('AstroSpectro'); rel=lambda c:c['err']/c['gaia']
def w(nm,q): n=len(q); k=sum(map(ok,q)); print('  %-34s %3d stars, right %3d (%.0f%%), true period longer %d'%(nm,n,k,100*k/max(n,1),sum(c['true']/c['gaia']>1.25 for c in q)))
print('Gaia period 1500-2200 d, right = within 25%'); w('all',L); w('positions and speeds together',[c for c in L if S(c)]); w('positions only',[c for c in L if not S(c)])
E=((0,.01),(.01,.03),(.03,.06),(.06,.1),(.1,.2),(.2,9))
for a,b in E: w('positions only, error %g-%g%%'%(100*a,100*b),[c for c in L if not S(c) and a<=rel(c)<b])
z=np.array([(c['true']-c['gaia'])/c['err'] for c in L]); p=np.array([not S(c) for c in L]); print('difference in units of the Gaia error, positions only: median size %.1f, share above 3: %.0f%%; with speeds: %.1f, %.0f%%'%(np.median(abs(z[p])),100*np.mean(abs(z[p])>3),np.median(abs(z[~p])),100*np.mean(abs(z[~p])>3)))
# the entry's 855
P=[]; 
for i,j in J.items():
    if j['sample']!='long': continue
    n=[r for r in N.get(i,[]) if abs(f(r['period'])/f(j['listed_period_d'])-1)<.002]; 
    if n: P.append((i,n[0]['solution_type'],f(n[0]['period_error'])/f(n[0]['period']),j['rejected_within_25pct']=='1'))
import collections; print('entry sample',len(P),collections.Counter(q[1] for q in P)); r=np.array([q[2] for q in P]); v=np.array([q[3] for q in P]); exp=0
for a,b in E:
    k=(r>=a)&(r<b); g=[c for c in L if not S(c) and a<=rel(c)<b]; pw=1-np.mean([ok(c) for c in g]) if g else np.nan; exp+=k.sum()*(pw if pw==pw else 0); print('  period error %g-%g%%: %3d of the 855, entry rejects %.0f%% | ground truth says wrong %.0f%% (%d stars)'%(100*a,100*b,k.sum(),100*v[k].mean() if k.any() else 0,100*pw,len(g)))
print('expected wrong in the entry sample from the ground-based shares: %.0f of %d (%.0f%%)'%(exp,len(P),100*exp/len(P)))
# verdicts against truth
T_=[(c,J[c['id']]['rejected_within_25pct']=='1',O[c['id']]['conflict_3sigma']=='1') for c in C if c['id'] in J and J[c['id']]['sample']=='long']; print('stars of the entry with a ground period',len(T_)); 
for nm,x in(('new fit',1),('catalog values',2)): print('  %s: right periods %d, rejected %d | wrong periods %d, rejected %d'%(nm,sum(ok(t[0]) for t in T_),sum(ok(t[0]) and t[x] for t in T_),sum(not ok(t[0]) for t in T_),sum(not ok(t[0]) and t[x] for t in T_)))
print('  right but rejected:',[(t[0]['src'],round(t[0]['gaia']),round(t[0]['true'])) for t in T_ if ok(t[0]) and t[1]]); print('  wrong but kept:',[(t[0]['src'],round(t[0]['gaia']),round(t[0]['true'])) for t in T_ if not ok(t[0]) and not t[1]])
q=sorted(c['true']/c['gaia'] for c in L if c['true']/c['gaia']>1.25); print('too short by a factor: median %.1f, range %.1f to %.1f, n %d'%(np.median(q),q[0],q[-1],len(q)))
C3=[(c,J[c['id']]['rejected_within_25pct']=='1') for c in C if c['id'] in J and J[c['id']]['sample']!='long']; print('short control of the entry with ground period',len(C3),'right',sum(ok(a) for a,b in C3),'rejected',sum(b for a,b in C3))
rng=np.random.default_rng(1); B=[]; G=[[ok(c) for c in L if not S(c) and a<=rel(c)<b] for a,b in E]; H=[((r>=a)&(r<b)).sum() for a,b in E]
for _ in range(20000): B.append(sum(h*(1-rng.beta(sum(g)+.5,len(g)-sum(g)+.5)) for g,h in zip(G,H)))
print('expected wrong, 95%% range: %.0f%% to %.0f%%'%tuple(100*np.percentile(B,[2.5,97.5])/len(P)))
k=r<.03; print('period error below 3%%: %d of the 855, entry rejects %d (%.0f%%); ground truth %d of %d right, so at most %.0f%% wrong (95%%)'%(k.sum(),v[k].sum(),100*v[k].mean(),sum(G[0])+sum(G[1]),len(G[0])+len(G[1]),100*(1-.05**(1/(len(G[0])+len(G[1]))))))
W=csv.writer(open('compared.csv','w'),lineterminator='\n'); W.writerow('gaia_dr4,solution,gaia_period_d,gaia_error_d,ground_period_d,ground_error_d,source,ratio,G'.split(',')); [W.writerow([c['id'],c['type'],round(c['gaia'],2),round(c['err'],2),round(c['true'],2),None if c['terr']!=c['terr'] else c['terr'],c['src'],round(c['true']/c['gaia'],3),round(c['G'],2)]) for c in sorted(C,key=lambda c:c['gaia'])]
o=lambda n,q:(lambda x:(x.writerow(('gaia','true')),x.writerows(q)))(csv.writer(open(n,'w'),lineterminator='\n')); pt=lambda q:[(round(c['gaia']),round(c['true'])) for c in q]
o('p_sp.csv',pt([c for c in L if S(c)])); o('p_good.csv',pt([c for c in L if not S(c) and rel(c)<.03])); o('p_poor.csv',pt([c for c in L if not S(c) and rel(c)>=.03])); o('p_one.csv',[(1500,1500),(2200,2200)])
