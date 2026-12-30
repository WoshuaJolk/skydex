# parameters after the speeds, and what new speeds should show
from odds import *
R=[r for r in csv.DictReader(open('carm.csv')) if r['in_a_rv']=='true']; g=lambda k:np.array([float(r[k]) for r in R]); t,v,s=g('bjd'),g('a_rv_ms'),g('err_a_rv_ms')
JD=lambda y:2457388.5+(y-2016)*365.25; Y=np.arange(2016.5,2030.01,.25)
for red in(0,.95):
    a=test(t,v,s,red=red)[2]; w=np.exp(a-a.max()); w/=w.sum(); f=lambda x,p=(.025,.16,.5,.84,.975):np.round(np.interp(p,np.cumsum(w[np.argsort(x)]),np.sort(x)),2).tolist()
    m=np.exp(Q[:,1]); print('correlated' if red else 'independent','P d',f(np.exp(Q[:,0])*365.25),'mass MJ',f(m),'e',f(Q[:,2]),'i',f(np.degrees(np.arccos(Q[:,3]))),'K',f(curves(t)[1]),'weight on the node of the entry %.4f'%w[NODE].sum())
    c=curves(np.r_[t[10:23],JD(Y)])[0]; ref=c[:,:13].mean(1); F=[f(c[:,13+i]-ref,(.16,.5,.84)) for i in range(len(Y))]; print({float(y):q for y,q in zip(Y,F) if y>=2026.9})
    if not red: w_=csv.writer(open('p_fore.csv','w'),lineterminator='\n'); w_.writerow(('year','rv')); w_.writerows([(float(y),q[1]) for y,q in zip(Y,F)])
w_=csv.writer(open('p_obs.csv','w'),lineterminator='\n'); w_.writerow(('year','rv')); r=v[10:23].mean(); [w_.writerow((round(2016+(x-2457388.5)/365.25,3),round(y-r,1))) for x,y in zip(t,v)]
