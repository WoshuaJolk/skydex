"""The entry's TESS eclipse times: one mean per sector and eclipse; polynomials, Gaia orbits, free waves."""
import numpy as np,pandas as pd,os
from pathlib import Path
E=str(Path(__file__).resolve().parents[4]/'code/gaia-dr4-six-hierarchical-eclipsing-triples')+'/';IDS=['569333962747278336','5310112679343233792','5289872044643453312','5242718595136922368','5515988225810384384','5238115829002223744'];S=pd.read_csv(E+'triples_summary.csv',dtype=str).set_index('gaia_dr4_id')
def means(i):
    O=[]
    for k,p in((0,'prim'),(1,'sec')):
        f=E+f'etv_{p}_{i}.csv'
        if not os.path.exists(f):continue
        d=pd.read_csv(f);d['k']=k;O.append(d)
    d=pd.concat(O);P=float(S.loc[i].P_in_d)
    X=np.c_[(d.k==0)*1.,(d.k==1)*1.,d.cycle];X=X[:,X.any(0)];w=1/d.tc_err_s
    for _ in range(8):q=np.linalg.lstsq(X*w.values[:,None],d.tc_btjd*w,rcond=None)[0];r=(d.tc_btjd-X@q)*86400;w=1/d.tc_err_s
    d['r']=r;R=[]
    for (k,s),g in d.groupby(['k','sector']):
        w=g.tc_err_s**-2.;m=np.median(g.r);ok=abs(g.r-m)<5*np.maximum(g.tc_err_s,1.4826*np.median(abs(g.r-m)));g=g[ok];w=w[ok];mm=(g.r*w).sum()/w.sum();sc=max(1,np.sqrt((((g.r-mm)**2*w).sum())/max(1,len(g)-1)));R.append((k,s,(g.tc_btjd*w).sum()/w.sum(),mm,sc*w.sum()**-.5,len(g)))
    return pd.DataFrame(R,columns='k sector t r e n'.split()),q
def lsq(M,b,cols):
    X=np.c_[(b.k==0)*1.,(b.k==1)*1.,b.t-b.t.mean()];X=X[:,X.any(0)];X=np.c_[X,*cols] if cols else X;w=1/np.hypot(b.e,M).values;q=np.linalg.lstsq(X*w[:,None],b.r*w,rcond=None)[0];C=np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]));return (((b.r-X@q)*w)**2).sum(),q,np.sqrt(np.diag(C)),X
def shp(t,P,T,e,w):
    M=2*np.pi*(np.asarray(t)-T)/P;E_=M.copy()
    for _ in range(60):E_-=(E_-e*np.sin(E_)-M)/(1-e*np.cos(E_))
    nu=2*np.arctan2((1+e)**.5*np.sin(E_/2),(1-e)**.5*np.cos(E_/2));return (1-e*e)/(1+e*np.cos(nu))*np.sin(nu+w)
if __name__=='__main__':
    O=pd.read_csv('orb.csv',dtype={'source_id':str})
    for i in IDS:
        b,q=means(i);x=(b.t-b.t.mean())/1000;print('\n##',i,S.loc[i].tic_id,'P fit %.7f'%q[-1]);print(b.round(1).pivot(index='sector',columns='k',values=['t','r','e']).to_string() if len(b)<60 else '')
        for nm,c in(('line',[]),('quad',[x**2]),('cubic',[x**2,x**3])):
            z=lsq(5,b,c);print(nm,'chi2 %.1f / %d'%(z[0],len(b)-len(z[1])))
        for r in O[O.source_id==i].itertuples():
            c=shp(b.t,r.period,r.t_periastron+936.875,r.eccentricity,np.radians(r.arg_periastron));z=lsq(5,b,[c]);print(' Gaia',r.solution_type,'amp %.0f +- %.0f s chi2 %.1f'%(z[1][-1],z[2][-1],z[0]))
        best=[]
        for P in np.geomspace(150,12000,900):
            z=lsq(5,b,[np.sin(2*np.pi*b.t/P),np.cos(2*np.pi*b.t/P)]);best.append((z[0],P,np.hypot(*z[1][-2:])))
        best=np.array(best);j=best[:,0].argmin();ok=best[best[:,0]<best[j,0]*1.+9*max(1,best[j,0]/max(1,len(b)-5))];print(' free wave best P %.0f amp %.0f s chi2 %.1f; range within 3 sigma %.0f-%.0f'%(best[j,1],best[j,2],best[j,0],ok[:,1].min(),ok[:,1].max()))
