import json
from held import *
yr=lambda t:round(2014+(t+341.5)/365.25,4)
z=np.load('mc_Y.npz');i=np.unravel_index(np.argmax(z['l']),z['l'].shape);p=z['x'][i]
ec,_,_=sim(p,t0=-100.,t1=4470.);F,R,f=lights(p);D_,_=depths(ec,R,f);m=(ec[:,3]==1)&(ec[:,0]>1200);s=(ec[:,3]==0)&(ec[:,0]>1200)
json.dump(dict(model=[[yr(a),round(float(b),2)] for a,b in zip(ec[m,0],D_[m])],second=[[yr(a),round(float(b),2)] for a,b in zip(ec[s,0],D_[s])],tess=[[yr(a),b,c] for a,b,c in((3175.31,10.9,.6),(3197.51,11.5,.3),(3885.47,5.,.4),(3929.84,5.1,.3))],quiet=[[yr(a),0,.3] for a in(1333,2109.9,4173.9,4196.1,4240.4)],asas=[[yr(3108.77),10.6,1.7],[yr(3818.87),4.4,1.7]]),open('plot.json','w'))
par=lambda p:{a:float('%.7g'%q) for a,q in zip(N,p)}
json.dump(dict(note='orbit elements at BTJD 3197.5; masses and sizes in solar units (rA, rB against the main-sequence table); angles in radians; days',best_with_asassn=par(p),tess_gaia_only=[dict(chi2=round(c,1),par=par(q)) for c,q,_ in uniq(120)]),open('solutions.json','w'),indent=1)
print(par(p),light(p,[2886.767,3108.77,3818.87]))
