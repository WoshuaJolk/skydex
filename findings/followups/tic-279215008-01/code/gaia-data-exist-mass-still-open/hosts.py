import pandas as pd,numpy as np
h=pd.read_csv('pop.csv');h=h[(h.set=='H')&(h.gain>100)];e=np.maximum(1.25*h.sd,h.rnd);z=(h.K-h.Ktrue)/e;print('known planet hosts',len(h),'scatter in final errors %.2f, beyond 3 errors %d'%((z**2).mean()**.5,(abs(z)>3).sum()));print('low side: beyond -2.5 errors',(z<-2.5).sum(),'high side beyond +2.5',(z>2.5).sum())
