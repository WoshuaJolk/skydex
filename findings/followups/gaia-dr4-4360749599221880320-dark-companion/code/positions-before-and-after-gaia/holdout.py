"""Score of the frozen Gaia-only predictions at the new epochs, and the same score for control stars against their own Gaia straight paths."""
from fitall import *;from predict import draws
T=pd.read_csv('target_epochs.csv').set_index('grp');
def score(keys,lab):
    q=T.loc[keys];n=len(q);R=draws(joint(raw_gaia()),q.t.values,seed=8,n=6000);d=np.r_[q.x_abs,q.y_abs];sv=np.array(['p' if k[:3]=='ps1' else k[0] for k in keys]);C=np.diag(np.r_[q.ex,q.ey]**2)
    for s in set(sv):m=(sv==s)*(2.7 if s=='p' else 2.);C+=np.kron(np.eye(2),np.outer(m,m))
    iC=np.linalg.inv(C);o=[]
    for m in('straight','acceleration','sudden','orbit'):
        v=R[m].reshape(len(R[m]),-1)-d;c=np.einsum('ni,ij,nj->n',v,iC,v);md=np.median(R[m].reshape(len(R[m]),-1),0)-d;lp=np.log(np.mean(np.exp(-.5*(c-c.min()))))-.5*c.min();o.append((lab,2*n,m,round(md@iC@md,1),round(np.percentile(c,16),1),round(c.min(),1),round(lp,1)))
    return o
al=[k for k in T.index if k not in('ps1_2014','ps1_2015')];nw=[k for k in al if k[:3]!='ps1']
O=sum([score(k,l) for k,l in((nw,'VISTA+DECam'),(['vista10','dec13','dec14','dec15'],'VISTA+DECam before 2016'),([k for k in nw if k[:5]in('dec21','dec23','dec24','dec25')],'DECam after 2020'),([k for k in al if k[:3]=='ps1'],'my PS1 2010-13'),(al,'all'))],[])
O=pd.DataFrame(O,columns='data values model chi2_of_median_prediction chi2_best_16pct chi2_best_draw ln_predictive'.split());O.to_csv('holdout.csv',index=False);print(O.to_string(index=False))
E_=pd.read_csv('epochs.csv');E_=E_[E_.star!=4360749599221880320].join(T[['ex','ey','mx','my']],on='grp');E_['zx']=(E_.x-E_.mx)/E_.ex;E_['zy']=(E_.y-E_.my)/E_.ey
print('control tails, fraction beyond 3 sigma / 5 sigma per value');print(E_.groupby('grp')[['zx','zy']].agg([lambda v:(abs(v)>3).mean().round(3),lambda v:(abs(v)>5).mean().round(3)]).to_string())
v=E_[E_.grp=='vista10'];print('VISTA controls as far east/west as 38 mas:',(abs(v.x-v.mx)>38).sum(),'of',len(v));E_['c']=E_.zx**2+E_.zy**2;q=E_[E_.grp.isin(nw)].groupby('star').agg(k=('c','size'),c=('c','sum'));q=q[q.k>=8];print('controls with >=8 new epochs',len(q),'chi2 per value pct',np.percentile(q.c/q.k/2,[16,50,84,95,100]).round(2));t=T.loc[nw];print('target against straight, per value',((t.x/t.ex)**2+(t.y/t.ey)**2).sum()/2/len(t))
