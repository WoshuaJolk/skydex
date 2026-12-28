"""Numbers from the fit: mode blind|full"""
import sys;sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['full']);from fit3 import *;import multiprocessing as mp
C=np.load(f'chain_{mode}.npy').reshape(-1,19);G=np.random.default_rng(5);D=C[G.choice(len(C),160,False)]
yr=lambda t:2017.4994+t/365.25
def ecl(p,lo,hi):
    t=np.arange(lo,hi,.5);o=traj(p,t);f=o[:,0]*o[:,3]+o[:,1]*o[:,4];k=np.flatnonzero((f[:-1]<0)&(f[1:]>=0));k=np.where(abs(f[k])<f[k+1],k,k+1);tc,b=line(o[k],t[k]);return tc,b,o[k,2]<0
def one(q):
    p,R1,R2,lv,lg=unpack(q);S=R1+R2;tc,b,pr=ecl(p,-2800,3600);on=abs(b)<S
    a,bb=tc[pr&on],tc[~pr&on]
    s10=tc[~pr][np.argmin(abs(tc[~pr]-(1581.7+B0)))]-B0
    tl,bl,pl=ecl(p,3600,72000);x=np.flatnonzero(abs(bl)<S);tb,bb2,pb=ecl(p,-45000,-300);y=np.flatnonzero(abs(bb2)<S)
    y=y[tb[y]<-1500]
    im=np.degrees(np.arccos(np.cos(p[5]*D2)*np.cos(p[11]*D2)+np.sin(p[5]*D2)*np.sin(p[11]*D2)*np.cos((p[6]-p[12])*D2)))
    d=b[pr];w=tc[pr];j=lambda Y:np.interp(Y,yr(w),d)
    return [yr(a[0]),yr(a[-1]),yr(bb[0]) if len(bb) else np.nan,yr(bb[-1]) if len(bb) else np.nan,s10,b[~pr][np.argmin(abs(tc[~pr]-(1581.7+B0)))],yr(tl[x[0]]) if len(x) else 9999,yr(tb[y[-1]]) if len(y) else -9999,im,*[j(Y) for Y in(2016.5,2017.2,2017.77,2018.21,2019.21,2021.2)]]
D2=np.pi/180;L_='first primary eclipse|last primary|first secondary|last secondary|S10 secondary BTJD|its b (R_sun)|next eclipse season|earlier season ended|mutual tilt|b 2016.5|b 2017.2|b 2017.77|b 2018.21|b 2019.21|b 2021.2'.split('|')
if __name__=='__main__':
    with mp.Pool(5) as po:Z=np.array(po.map(one,D))
    print(mode)
    for k,n in enumerate(L_):print('%-24s'%n,'median %.3f  68%% %.3f %.3f  95%% %.3f %.3f'%tuple(np.nanpercentile(Z[:,k],[50,16,84,2.5,97.5])))
    for k in range(15):print('%-4s Gaia %.4f +- %.4f  fit %.4f +- %.4f'%(NAMES[k],MU[k],SD[k],MU[k]+SD[k]*np.median(C[:,k]),SD[k]*C[:,k].std()))
    M=np.array([model(q) for q in D]);d['mod'],d['me']=np.median(M,0),M.std(0);j=d[((d['mod']>.02)|(d['me']>.02))]
    J=j.groupby(j.bjd.round(1)).agg(yr=('yr','mean'),h=('bjd',lambda v:0),r=('r','median'),mod=('mod','median'),me=('me','median'),q=('quality','max'),cam=('camera','first'),n=('r','size')).drop(columns='h');print(J.round(3).to_string());J.to_csv(f'pred_{mode}.csv')
    k=d[(d.quality==0)&(d['mod']<.005)&(d['me']<.02)];print('no-eclipse readings near phase, good images: n %d, median %.3f, largest %s'%(len(k),k.r.median(),np.sort(k.r)[-5:].round(3)))
