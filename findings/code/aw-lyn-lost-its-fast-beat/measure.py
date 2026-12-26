"""Size of the slow and the fast beat of four RR Lyrae stars, season by season, from the light curves in this folder. Writes seasons.csv (under a minute).
Run: uv run --with numpy python measure.py"""
import csv,os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from beats import fit,wrong,seasons,yr,solve
def rd(n): return list(csv.DictReader(open(os.path.join(H,n))))
F=lambda r,k: np.array([float(x[k]) for x in r])
OUT=[]
def add(star,survey,unit,R,w,lab=''):
    OUT.append(dict(star=star,survey=survey,part=lab,start=f"{R['t0']:.2f}",end=f"{R['t1']:.2f}",points=R['n'],slow_period_d=f"{R['P0']:.5f}",slow_swing=f"{R['slow']:.3f}",slow_err=f"{R['eslow']:.3f}",fast_period_d=f"{R['P1']:.5f}",fast_swing=f"{R['fast']:.3f}",fast_err=f"{R['efast']:.3f}",wrong_median=f"{w[0]:.3f}",wrong_99=f"{w[1]:.3f}",fast_over_slow=f"{R['fast']/R['slow']:.3f}",ratio_err=f"{np.hypot(R['efast']/R['slow'],R['fast']*R['eslow']/R['slow']**2):.3f}",left_over=f"{R['sd']:.3f}",unit=unit)); print(*OUT[-1].values(),flush=True)
def ztf(name):   # green and red joined: each curve on its own median, red times 1.45 (ratio of the two bands' swings)
    r=rd(name+'_ztf.csv'); t,m,e=F(r,'hmjd'),F(r,'mag'),F(r,'err'); b=np.array([x['band'] for x in r]); c=np.array([int(x['curve']) for x in r]); k=np.array([(c==i).sum()>=20 for i in range(c.max()+1)])[c]
    t,m,e,b,c=t[k],m[k],e[k],b[k],c[k]
    for i in np.unique(c): m[c==i]-=np.median(m[c==i])
    s=np.where(b=='r',1.45,1.); k=(abs(m*s)<1.4)&(e<.12); return t[k],(m*s)[k],np.hypot(e,.012)[k]*s[k],c[k]
def atlas(name):   # flux differences, orange and cyan joined; cyan divided by the ratio of the spreads
    r=rd(name+'_atlas.csv'); t,y,e=F(r,'hmjd'),F(r,'diff_uJy'),F(r,'err_uJy'); b=np.array([x['band'] for x in r]); k=e<2.5*np.median(e); t,y,e,b=t[k],y[k],e[k],b[k]; s=np.where(b=='c',y[b=='c'].std()/y[b=='o'].std(),1.); return t,y/s,np.hypot(e/s,8),(b=='c').astype(int)
def by_season(star,survey,unit,D,P,least=50):
    t,y,e,g=D; se=seasons(t)
    for q in np.unique(se):
        j=se==q
        if j.sum()<least: continue
        P0,P1=P(yr(t[j].mean())); R=fit(t[j],y[j],e[j],g[j],P0,P1); add(star,survey,unit,R,wrong(t[j],y[j],e[j],g[j],R))
def chunks(star,survey,unit,name,col,P,n):
    r=rd(name); t,m,e=F(r,col),F(r,'mag'),F(r,'err'); o=np.argsort(t); t,m,e=t[o],m[o]-np.median(m),e[o]; k=abs(m)<1.3
    for j in np.array_split(np.flatnonzero(k),n):
        P0,P1=P(yr(t[j].mean())); R=fit(t[j],m[j],np.hypot(e[j],.015),np.zeros(len(j),int),P0,P1,K=(3,1,False) if len(j)<90 else (4,1,True)); add(star,survey,unit,R,wrong(t[j],m[j],np.hypot(e[j],.015),np.zeros(len(j),int),R))
def tess(star,P):
    r=rd('aw_lyn_tess.csv'); S=np.array([int(x['sector']) for x in r]); T,Y,B=F(r,'bjd_minus_2457000'),F(r,'flux_e_per_s'),F(r,'sky_e_per_s_per_pixel')
    for s in np.unique(S):
        k=S==s; t,y,b=T[k],Y[k],B[k]; ok=abs(b-np.median(b))<6*1.48*np.median(abs(b-np.median(b)))+15; t,y,b=t[ok],y[ok],b[ok]; N=[b-b.mean()]   # slow drifts: sky level and a parabola per unbroken stretch
        for q in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)>.7)+1):
            x=(t[q]-t[q].mean())/max(np.ptp(t[q])/2,.1)
            for p in range(3): c=np.zeros(len(t)); c[q]=x**p; N.append(c)
        N=np.array(N).T; P0,P1=P(2015.94+(t.mean()+2457000-2457367)/365.25)
        def mod(f1,f0=1/P0,K0=6): return np.c_[N,np.array([h(2*np.pi*f*t) for f in [f1]+[k*f0 for k in range(1,K0+1)]+[2*f1,f0+f1,f1-f0] for h in (np.cos,np.sin)]).T]
        g=np.ones(len(t),bool)
        for _ in range(4): A=mod(1/P1); q=np.linalg.lstsq(A[g],y[g],rcond=None)[0]; r_=y-A@q; g=abs(r_)<5*1.48*np.median(abs(r_[g]))
        nN=N.shape[1]; sw=lambda q,i:2*float(np.hypot(q[nN+i],q[nN+i+1])); A=mod(1/P1); C=np.linalg.inv(A[g].T@A[g])*r_[g].var()*len(A[g])/(len(A[g])-A.shape[1]); er=lambda i:2*float(np.sqrt((C[nN+i,nN+i]+C[nN+i+1,nN+i+1])/2))
        f0=1/P0; bad=[1/P1,2/P1,1/P1+f0,1/P1-f0]+[k*f0 for k in range(1,7)]; W=[f for f in np.arange(1.3,6,.013) if min(abs(f-x) for x in bad)>.12]; w=[sw(np.linalg.lstsq(mod(f)[g],y[g],rcond=None)[0],0) for f in W]
        tm=t[g]+2457000-2400000.5; add(star,'TESS','electrons per second',dict(t0=yr(tm.min()),t1=yr(tm.max()),n=int(g.sum()),P0=P0,P1=P1,slow=sw(q,2),eslow=er(2),fast=sw(q,0),efast=er(0),sd=float(r_[g].std())),(float(np.median(w)),float(np.percentile(w,99))),f'sector {s}')
if __name__=='__main__':
    aw=lambda y:(.46444,.34486) if y<2021.55 else (.46487,.34486)
    chunks('AW Lyn','Catalina','mag',"aw_lyn_catalina.csv",'mjd',aw,3); chunks('AW Lyn','Gaia','mag',"aw_lyn_gaia.csv",'bmjd_tdb',aw,2); by_season('AW Lyn','ATLAS','microjansky',atlas('aw_lyn'),aw,80); by_season('AW Lyn','ZTF','mag (green and red joined, green scale)',ztf('aw_lyn'),aw); tess('AW Lyn',aw)
    p=lambda y:(.48233,.35856) if y<2020.3 else (.48282,.35856)
    chunks('Gaia DR4 4072585576067484288','Gaia','mag','gaia4072_gaia.csv','bmjd_tdb',p,1); by_season('Gaia DR4 4072585576067484288','ZTF','mag (green and red joined, green scale)',ztf('gaia4072'),p)
    p=lambda y:(.47780,.34675) if y<2022 else (.47840,.34675)
    chunks('CSS J211253.2+071036','Gaia','mag','css_j2112_gaia.csv','bmjd_tdb',p,1); by_season('CSS J211253.2+071036','ZTF','mag (green and red joined, green scale)',ztf('css_j2112'),p)
    p=lambda y:(.58943,.43855); by_season('Gaia DR4 3086232798760817024','ATLAS','microjansky',atlas('gaia3086'),p,60); by_season('Gaia DR4 3086232798760817024','ZTF','mag (green and red joined, green scale)',ztf('gaia3086'),p)
    with open(os.path.join(H,'seasons.csv'),'w',newline='') as f: w=csv.DictWriter(f,OUT[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(OUT)
