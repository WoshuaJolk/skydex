"""How often do a few nights give a wrong depth? Same search as windows.py on single seasons inside the TESS years, where the depth is known."""
from windows import *
W=pd.read_csv('windows.csv',dtype={'n':str}).set_index(['n','eclipse'])
def cal(a):
    n,ec=a
    if a not in W.index or not np.isfinite(W.loc[a].tess) or W.loc[a].nights_tess<8 or W.loc[a].tess<.2:return []
    r,m,s=prep(n);h=m if ec=='main' else s;p2=0. if ec=='main' else r.phase_of_second_eclipse;po=r.phase_of_second_eclipse if ec=='main' else 0.;po=po if np.isfinite(po) else .5
    d=load(n);v=F.loc[n];P,t0,w=r.period_d,r.mid_eclipse_btjd,v.w;t=d.t.values;y=yr(t);lim=min(.25,.12*P);x=(((t-t0)/P-p2+.5)%1-.5)*P;z=(((t-t0)/P-po+.5)%1-.5)*P;O=[]
    SH=np.arange(-lim,lim+1e-6,w*.4);DR=np.array([-1,-.5,0,.5,1])*lim*.6;a0=(1-d.f.values)
    for lo in np.arange(np.floor(h[0,0]*2)/2-.25,h[-1,0]+.3,.5):
        k=(y>lo)&(y<lo+1)&(abs(z)>min(2.5*w+lim*.5,.2*P));tt=t[k]
        if k.sum()<40:continue
        u=(tt-tt.mean())/max(np.ptp(tt),1);b=solve(x[k],np.ones(k.sum()),d.f.values[k],d.s.values[k],tt,w,SH,DR,u)
        if b is None:continue
        g=K(x[k]-b[1]-b[2]*u,w)>.6;true=np.interp(yr(tt[g]).mean(),h[:,0],h[:,1])
        if true>5:O.append((n,ec,P,yr(tt[g]).mean(),len(np.unique(np.round((tt-t0)/P-p2)[g])),true,b[3]*100/W.loc[a].tess))
    return O
if __name__=='__main__':
    with Pool(10) as p:R=pd.DataFrame(sum(p.map(cal,[(n,e) for n in F.index for e in('main','second')],chunksize=2),[]),columns='n eclipse P year nights true got'.split())
    R['q']=R.got/R.true;R.to_csv('calib.csv',index=False)
    R['bin']=pd.cut(R.nights,[0,1,2,3,4,6,9,99]);print(R.groupby('bin',observed=True).q.agg(N='size',median='median',lo=lambda v:v.quantile(.16),hi=lambda v:v.quantile(.84),below_half=lambda v:(v<.5).mean(),below_fifth=lambda v:(v<.2).mean(),above_1p5=lambda v:(v>1.5).mean()).round(3))
    print('slow pairs, P>8 d');L=R[R.P>6];print(L.groupby('bin',observed=True).q.agg(N='size',median='median',lo=lambda v:v.quantile(.16),hi=lambda v:v.quantile(.84),below_half=lambda v:(v<.5).mean(),below_fifth=lambda v:(v<.2).mean(),above_1p5=lambda v:(v>1.5).mean()).round(3))
    A=pd.read_csv('windows.csv',dtype={'n':str});A=A[A.nights_tess>=4];T74=A[~A.n.str.startswith('P')];b=T74.groupby('n').gain.agg(['sum','max','min'])
    print('74 list: tested',len(b),'| gain>9 in total',(b['sum']>9).sum(),'| >25',(b['sum']>25).sum(),'| below 0',b[b['sum']<0].round(1).to_dict('index'),'| 0-9',b[(b['sum']<=9)&(b['sum']>=0)].round(1).to_dict('index'))
    q=A[A.n.str.startswith('P')].groupby('n').gain.sum();print('21 list: tested',len(q),'>9',(q>9).sum(),'>25',(q>25).sum(),'below 0',q[q<0].round(1).to_dict())
