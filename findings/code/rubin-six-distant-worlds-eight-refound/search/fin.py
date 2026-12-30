# gather the unlisted objects, one row each, refit with free line-of-sight speed
import pickle,numpy as np,pandas as pd,multiprocessing as mp; from farfit import FF,obspos; from chase import mk
KM=1/1731.456837
def fit(a):
    lab,A=a; A=A.sort_values('mjd').drop_duplicates('visit'); w=np.full(len(A),.08); F=FF(A.mjd.values,A.ra.values,A.dec.values,w,obspos(A.mjd.values)); sc=F.scan(np.geomspace(12,110,300),np.arange(-3,3.1,1.)*KM); ok=sc[sc.u<1]; m=ok.loc[ok.c.idxmin()]; g=ok[ok.c<ok.c.min()+6]; b=g.iloc[(np.log(g.u/.5)).abs().argmin()]; _,u,ex,ey,y=F.solve(b.z,b.vr); rh=np.linalg.norm(y[:3]); h=np.cross(y[:3],y[3:]); e=np.radians(23.43929); inc=np.degrees(np.arccos((h[2]*np.cos(e)-h[1]*np.sin(e))/np.linalg.norm(h))); mg=A.mag.median(); H=lambda z:mg-5*np.log10(z*(z+1))
    return dict(lab=lab,nn=A.night.nunique(),dots=len(A),arc=np.ptp(A.mjd),t=A.mjd.mean(),ra=A.ra.iloc[0],dec=A.dec.iloc[0],z=b.z,zlo=g.z.min(),zhi=g.z.max(),rh=rh,inc=inc,chi=m.c/max(1,2*len(A)-5),rms=np.sqrt(np.mean(ex**2+ey**2)),mag=mg,H=H(b.z),D=1329/np.sqrt(.12)*10**(-H(b.z)/5),Dmax=1329/np.sqrt(.12)*10**(-H(g.z.max())/5),nights=' '.join(f'{int(k)}:{v}' for k,v in A.groupby('night').size().items())),A
if __name__=='__main__':
    S=[]
    for fn,I in (('hunt.pkl',[70,80,68,23,25,29,9,33,53]),('hunt2_0.pkl',None),('hunt2_1.pkl',[0])):
        R=pickle.load(open(fn,'rb'))
        for i in ({x[0] for x in R} if I is None else I):
            r=[x for x in R if x[0]==i and x[1]==(0.,0.)][0]; c=[x[2] for x in R if x[0]==i and x[1]!=(0.,0.)]
            if I is None and not(r[2]>=20 and sum(v>=r[2] for v in c)==0): continue
            S.append((f'{fn[4:6]}{i}',r[3]))
    P=pickle.load(open('chase.pkl','rb'))[1]; o=pd.read_pickle('who.pkl'); S.append(('c86',P[o.key[86]]))
    S.sort(key=lambda s:-len(s[1])); keep=[];used=[]
    for l,A in S:
        v=set(np.round(A.mjd.astype(float).values,5)*1000+np.round(A.ra.values,4)); 
        if any(len(v&u)>=2 for u in used): continue
        used.append(v); keep.append((l,A))
    with mp.get_context('spawn').Pool(6) as p: R=p.map(fit,keep,chunksize=1)
    o=pd.DataFrame([r for r,_ in R]).sort_values(['nn','dots'],ascending=False).reset_index(drop=True); pickle.dump((o,{r['lab']:A for r,A in R}),open('fin.pkl','wb')); pd.set_option('display.width',250); print(len(S),'->',len(o)); print(o.round(2).to_string())
