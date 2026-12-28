"""Analysis of my.pkl: slope of the line motion along the pair and along the turned pair, errors from 2,000 permutations of the visits; free (E,N) fit without the pair table; single stars get random pair geometries."""
import pickle,numpy as np,pandas as pd
T=''; R=pickle.load(open(T+'my.pkl','rb')); rng=np.random.default_rng(77)
P=pd.concat([pd.read_csv(T+f,dtype={'source_id':str}) for f in ('dl/partb.csv','dl/partb_ctl.csv')]).drop_duplicates('source_id').set_index('source_id'); C=pd.read_csv(T+'dl/partb_table.csv',dtype={'id':str}).set_index('id'); em=[r['id'] for r in R if r['kind']=='emis']
def rob(X,y):
    w=np.ones(len(y))
    for _ in range(6): c=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0]; q=y-X@c; s=1.48*np.median(abs(q))+1e-12; w=1/np.sqrt(1+(q/(3*s))**2)
    return c,q,w
L=[]
for r in R:
    p,a=r['p'],r['a']; k=np.isfinite(p)&(abs(p-np.median(p))<8*1.48*np.median(abs(p-np.median(p)))); p,a,s=p[k],a[k],r['s'][k]
    geo=r['id'] if r['id'] in P.index else rng.choice(em); x=P.loc[geo]; w=x.rho*np.cos(a-np.radians(x.pa)); v=x.rho*np.sin(a-np.radians(x.pa)); o=np.ones(len(p)); X=np.c_[o,w,v]; c,q,wt=rob(X,p); y=p*wt; z=np.array([np.linalg.lstsq(X*wt[:,None],(X@c*0+q[rng.permutation(len(q))])*wt,rcond=None)[0][1:] for _ in range(400)]); sb,sv=z.std(0)
    F=np.c_[o,np.sin(a),np.cos(a)]; f,q2,w2=rob(F,p); cov=np.linalg.inv((F*w2[:,None]).T@(F*w2[:,None]))*(1.48*np.median(abs(q2)))**2; ch=float(f[1:]@np.linalg.solve(cov[1:,1:],f[1:])); cs,_,_=rob(X,s)
    G=np.arange(7.,47.,.5); m=r['m']; bl=(G>=11.5)&(G<=12.6); rd=(G>=19.2)&(G<=21); base=np.interp(15.85,[G[bl].mean(),G[rd].mean()],[m[bl].mean(),m[rd].mean()]); A=(m[(G>=15.4)&(G<=16.4)].mean()-base)/r['C']
    L.append(dict(id=r['id'],kind=r['kind'],n=len(p),b=c[1],sb=sb,z=c[1]/sb,b2=c[2],z2=c[2]/sv,E=f[1],N=f[2],ch=ch,pa_line=np.degrees(np.arctan2(f[1],f[2]))%360,A=A,band=cs[1],q0=x.f/(1+x.f),rho=x.rho,pa=x.pa,bp_rp=x.bp_rp,ew=x.ew))
D=pd.DataFrame(L); D.to_csv(T+'ana.csv',index=False)
for k,g in D.groupby('kind'): print('%-7s n %3d | along: |z|>4 %3d (toward brighter %3d, fainter %3d), scatter of z %.2f | turned |z|>4 %3d, scatter %.2f | max |b| among |z|>4: %.4f'%(k,len(g),(abs(g.z)>4).sum(),(g.z<-4).sum(),(g.z>4).sum(),1.48*np.median(abs(g.z-g.z.median())),(abs(g.z2)>4).sum(),1.48*np.median(abs(g.z2)),abs(g.b[abs(g.z)>4]).max() if (abs(g.z)>4).any() else 0))
M=D[D.id.isin(C.index)].copy(); M['tb']=M.id.map(C.b); M['tz']=M.id.map(C.z); M['side']=M.id.map(C.side); M['mirror']=M.id.map(C.mirror); s=np.sign(M.b)==np.sign(M.tb)
print('claims',len(M),'same sign',s.sum(),'same & >3sig',(s&(abs(M.z)>3)).sum(),'same & >4sig',(s&(abs(M.z)>4)).sum(),'opposite >3',((~s)&(abs(M.z)>3)).sum(),'median ratio %.2f corr %.3f'%((M.b/M.tb).median(),np.corrcoef(M.b,M.tb)[0,1]))
E=D[(D.kind=='emis')&(D.ch>20)]; d=abs((E.pa_line-E.pa+90)%180-90); print('blind direction: %d emission pairs with chi2 over 20; axis median %.1f deg, within 20: %d; away from the fainter star %d'%(len(E),d.median(),(d<20).sum(),(abs((E.pa_line-E.pa+180)%360-180)>90).sum())); c=D[(D.kind=='ctl')]; print('controls with chi2 over 20',(c.ch>20).sum(),'singles',(D[D.kind=='single'].ch>20).sum(),'of',(D.kind=='single').sum())
pd.set_option('display.width',220); print(M[M.side=='fainter'][['id','n','b','sb','z','z2','tb','tz','pa_line','pa','ch','q0','A','band','mirror']].round(3).to_string()); print(D[D.kind=='truth'][['id','n','E','N','ch','pa_line','A']].round(3).to_string())
print(M[~s|(abs(M.z)<3)][['id','b','z','tb','tz','rho','q0']].round(3).to_string())
