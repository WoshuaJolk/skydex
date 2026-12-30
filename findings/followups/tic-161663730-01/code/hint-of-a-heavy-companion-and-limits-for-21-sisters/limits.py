# mass limits for the 22 candidates (error: the largest of formal error, scatter and rms of the wrong orbits), and the check of the errors on the two control groups
import json,csv,numpy as np
from scipy.stats import norm
R=json.load(open('swing.json')); err=lambda x:max(x['form'],x['wrong'],x['wrong_all'])
def Kof(m,P,M): return 28.4329*m*(P/365.25)**(-1/3)*(M+m/1047.6)**(-2/3)/1e3
def mass(k,P,M):
    m=10.
    for _ in range(80): m=k*1e3/28.4329*(P/365.25)**(1/3)*(M+m/1047.6)**(2/3)
    return m
SC=.76 # the binaries come back at 0.76 of the listed swing (median): all swings and errors of the candidates are divided by this
O=[]
for x in R:
    if x['kind']!='cand': continue
    M=x['R'] if x['R']<1.05 else 1.15; e=err(x)/SC; k=x['k']/SC; lo=norm.cdf(-k/e); u=[k+e*norm.ppf(lo+(1-lo)*q) for q in(.95,.9987)]; s80=(Kof(80,x['P'],M)-k)/e; p80=(1-norm.cdf(s80))/(1-lo); O.append((x['id'],x['n'],x['P'],k,e,u[0],mass(u[0],x['P'],M),mass(u[1],x['P'],M),Kof(80,x['P'],M),s80,p80))
O.sort(key=lambda o:-o[9]); W=csv.writer(open('limits.csv','w'),lineterminator='\n'); W.writerow('candidate,visits,period_d,swing_kms,error_kms,limit95_kms,limit95_mjup,limit3sigma_mjup,swing_of_80mjup_kms,sigma_from_80mjup,chance_80mjup_or_more'.split(','))
for o in O: W.writerow([o[0],o[1],o[2],*[round(v,1) for v in o[3:10]],round(o[10],4)]); print('%-18s visits %d swing %+.0f+-%.1f | 95%% limit %.0f km/s = %.0f MJ, 3 sigma %.0f MJ | star of 80 MJ: %.1f km/s, %.1f sigma away, chance %.4f'%(o[0],o[1],o[3],o[4],*o[5:]))
print('below 80 Jupiter masses at 95%%: %d; at 3 sigma: %d'%(sum(o[6]<80 for o in O),sum(o[7]<80 for o in O)))
P=[x for x in R if x['kind']=='planet']; B=[x for x in R if x['kind']=='sb1']; z=np.array([x['k']/err(x) for x in P]); print('planets: %d, largest swing %.0f km/s, rms of swing/error %.2f'%(len(P),max(abs(x['k']) for x in P),np.sqrt((z**2).mean()))); r=np.array([x['k']/x['K'] for x in B]); print('binaries: %d, swing found over listed: median %.2f, range %.2f to %.2f; rms of difference/formal error %.1f'%(len(B),np.median(r),r.min(),r.max(),np.sqrt(np.mean([((x['k']-x['K'])/x['form'])**2 for x in B])))); f=lambda n,q:open(n,'w').write('x,y\n'+''.join('%s,%s\n'%v for v in q)); f('p_sb1.csv',[(round(x['K'],1),x['k']) for x in B]); f('p_pl.csv',[(0,x['k']) for x in P]); f('p_one.csv',[(0,0),(35,35)])
z=np.array([x['k']/err(x) for x in R if x['kind']=='cand']); print('candidates: rms of swing/error %.2f, above +2: %d, below -2: %d'%(np.sqrt((z**2).mean()),(z>2).sum(),(z<-2).sum()))
