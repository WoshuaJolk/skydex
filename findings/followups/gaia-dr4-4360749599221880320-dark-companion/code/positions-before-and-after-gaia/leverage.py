"""Leverage of single Gaia visits: how much the orbit improves on straight motion when each visit is left out"""
from core import *
if __name__=='__main__':
    T=raw_gaia();D0=joint(T);_,P,e,tp=best_orbit(D0)
    c0=[lsq(D0)[0]]+[best_kink(D0)[0],best_orbit(D0)[0]];v=np.round(T['t'],2);print('leverage: gain of orbit over straight without each visit');u=sorted(set(v));L=[]
    for t in u:D=joint(T[v!=t]);L.append((t,(v==t).sum(),lsq(D)[0],lsq(D,xorb(D,P,e,tp))[0]))
    L=pd.DataFrame(L,columns='visit n straight orbit'.split());L['gain']=L.straight-L.orbit;print('all',c0[0]-c0[2],'min',L.sort_values('gain').head(3).round(1).to_string());L.to_csv('visit_leverage.csv',index=False,float_format='%.2f')
