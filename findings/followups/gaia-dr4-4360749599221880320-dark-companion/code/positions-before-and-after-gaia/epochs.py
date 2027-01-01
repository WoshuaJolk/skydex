"""Epoch means for the target and every control star. Errors = robust scatter of the controls after identical averaging."""
from tie import *;from core import *
mad=lambda v:1.48*np.nanmedian(abs(v-np.nanmedian(v)))
A=pd.concat([pd.read_csv('tied_images.csv',dtype={'img':str}),pd.read_csv('tied_ps1.csv',dtype={'img':str})],ignore_index=True);A=A[~A.img.isin(['c4d_190514_082728_ooi_g_ls11'])]
def grp(r):
    if r.sv=='ps1':return 'ps1_%d'%np.floor(r.t+.4)
    if r.sv=='vircam':return 'vista10'
    y=r.t;return 'dec'+('13' if y<2014 else '14' if y<2015 else '15' if y<2016 else '19a' if y<2019.6 else '19b' if y<2020 else '21' if y<2022 else '23a' if y<2023.3 else '23b' if y<2024 else '24a' if y<2024.3 else '24b' if y<2025 else '25a' if y<2025.2 else '25b')
im=A.groupby('img').first().reset_index();im['grp']=[grp(r) for r in im.itertuples()];A=A.merge(im[['img','grp']],on='img')
D=joint(raw_gaia());_,b=lsq(D)                     # reference: Gaia-only straight path
def straight(t):pa,pd_=pf(t);t=t-2017.5;return b[0]+b[2]*t+b[4]*pa,b[1]+b[3]*t+b[4]*pd_
EDGE={};ta=A.star==TID;x0,y0=straight(A.t.values);A['x']=A.x-ta*x0;A['y']=A.y-ta*y0

for i,q in A.groupby('img'):                                                            # edge-matched scatter: controls as near to the detector edge as the target
    e=q[(q.star!=TID)];te=q.edge[q.star==TID]
    if len(te) and q.sv.iloc[0]!='ps1':EDGE[i]=e[e.edge<max(te.iloc[0]+.3,.5)]
c=A[~ta];w=c.groupby('img').agg(sx=('x',mad),sy=('y',mad),mx=('x','median'),my=('y','median'),nc=('x','size'));A=A.join(w,on='img')
if __name__=='__main__':
    T=A[A.star==TID].set_index('img');print('edge check: scatter of controls nearer the detector edge than max(target edge+.3, .5) arcmin, against all')
    for i,r in T[T.sv=='decam'].sort_values('t').iterrows():
        q=A[(A.img==i)&(A.star!=TID)];e=q[q.edge<max(r.edge+.3,.5)];print(i[4:17],r.band,'target edge %.2f'%r.edge,'dE %.1f dN %.1f'%(r.x-r.mx,r.y-r.my),'all %.1f %.1f (%d)'%(r.sx,r.sy,r.nc),'edge %.1f %.1f (%d) median %.1f %.1f'%(mad(e.x),mad(e.y),len(e),(e.x-r.mx).median(),(e.y-r.my).median()))
    drop=[i for i in T.index if T.edge[i]<.12];print('dropped, star within 7 arcsec of the edge:',drop);A=A[~A.img.isin(drop)];out=[]
    for (gr,st),q in A.groupby(['grp','star']):
        N=A[A.grp==gr].img.nunique()
        if len(q)<max(1,.6*N):continue
        r=[gr,st,len(q),(q.t/q.sx**2).sum()/(1/q.sx**2).sum()]
        for a in'xy':
            v=q[a]-q['m'+a];W=1/np.hypot(q['s'+a],3)**2;m=np.ones(len(q),bool)
            if len(q)>=4:m=(abs(v-np.median(v))<4*np.hypot(q['s'+a],3)).values
            r.append((v*W)[m].sum()/W[m].sum())
        out.append(r)
    S_=pd.DataFrame(out,columns='grp star n t x y'.split());S_.to_csv('epochs.csv',index=False);C=S_[S_.star!=TID];T=S_[S_.star==TID].set_index('grp')
    q=C.groupby('grp').agg(nc=('x','size'),ex=('x',mad),ey=('y',mad),mx=('x','median'),my=('y','median'));o=T[['t','n','x','y']].join(q).sort_values('t');o.x-=o.mx;o.y-=o.my
    o['ex0'],o['ey0']=o.ex,o.ey
    for g_ in o.index:                                                                # never smaller than the edge-matched single-image scatters allow
        I=[i for i in A.img[(A.grp==g_)&(A.star==TID)] if i in EDGE]
        if I and g_!='vista10':
            for a in'xy':k=np.array([max(mad(EDGE[i][a]),w['s'+a][i]) for i in I]);o.loc[g_,'e'+a]=max(o.loc[g_,'e'+a],(1/k**2).sum()**-.5)
    a,d=straight(o.t.values);o['x_abs'],o['y_abs']=o.x+a,o.y+d;o.to_csv('target_epochs.csv');P=pd.read_csv('prediction_frozen.csv');print(o[['t','n','x','ex','ex0','y','ey','ey0','nc']].round(2).to_string())
    for m in('sudden','orbit','acceleration'):print(m,P[P.model==m][['epoch','E16','E50','E84']].round(0).astype({'E50':int}).to_string(index=False,header=False).replace('\n',' ;'))
