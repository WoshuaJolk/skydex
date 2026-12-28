import pandas as pd,numpy as np
from orbfit import at
r=pd.read_pickle('res.pkl');c=r[r.set=='control'].copy()
for nm,x in(('gain>100',c[c.gain>100]),('gain<=100',c[c.gain<=100])):
    b=np.maximum(x.plus,x.minus);D=b-x.zero;sg=np.where(x.plus>x.minus,1,-1);e=np.maximum(1.25*x.sd,0);z=(x.mu*sg-x.Kp)/e;print(nm,len(x),'D>0:',(D>0).sum(),'D>6:',(D>6).sum(),'D<-6',(D<-6).sum(),'sum D %.0f'%D.sum(),'other sign disfavoured by >6:',((b-np.minimum(x.plus,x.minus))>6).sum(),'|z|<2:',(abs(z)<2).sum(),'|z|<1:',(abs(z)<1).sum(),'ratio w.mean %.2f median %.2f'%(np.average(x.mu*sg/x.Kp,weights=(x.Kp/e)**2),np.median(x.mu*sg/x.Kp)))
    print(pd.DataFrame(dict(id=x.id,G=x.G,Kp=x.Kp,K=x.mu*sg,e=e,z=z,D=D)).sort_values('z').round(1).to_string())
