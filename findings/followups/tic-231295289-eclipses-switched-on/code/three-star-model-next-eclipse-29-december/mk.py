import json,pickle,glob
from held import *
yr=lambda t:round(2014+(t+341.5)/365.25,4)
R=sorted(sum([pickle.load(open(f,'rb')) for f in glob.glob('fit_*.pkl')],[]),key=lambda a:a[0]);fade=R[0][1];O=pickle.load(open('fin.pkl','rb'))
C=json.load(open('curve.json'))
def cv(p):
    ec,_,_=sim(p);F,Rr,f=lights(p);D_,_=depths(ec,Rr,f);k=(ec[:,3]==1)&(ec[:,0]>1300)&(ec[:,0]<4470);return ec[k,0],D_[k]
t,d=cv(fade);b=[o for o in O if o[1]=='B'][0][2];t2,d2=cv(b)
json.dump(dict(tess=[[yr(a),x,e] for a,x,e in zip(ET[EF==1],EDp[EF==1],[.1,.1,.2,.2])],off=[[yr(1395.5),.51],[yr(1423),.93],[yr(2129),.28]],asas=[[yr(4352.689),45.6,2.5],[yr(4369.693),49.3,6]],
 stay=[[yr(a),round(x,1)] for a,x in zip(t2,d2)][::2],fade=[[yr(a),round(x,1)] for a,x in zip(t,d)][::2]),open('plot.json','w'))
par=lambda p:{a:float('%.7g'%q) for a,q in zip(N,p)}
json.dump(dict(names=N,note='orbit elements at BTJD 3960; angles in radians',tess_only_fading=dict(chi2=R[0][0],par=par(fade)),tess_only_staying=[dict(chi2=a[0],par=par(a[1])) for a in R if 116<a[0]<120][:3],joint={f'{o[1]}_{"plus" if o[2][13]>0 else "minus"}':dict(chi2=o[0],par=par(o[2])) for o in O[::-1]}),open('solutions.json','w'),indent=1)
for n,p in(('fade',fade),('stay B',b)):
    a=fut(p,4386,4440);print(n,a)
print(yr(3755.5),yr(4403.8))
