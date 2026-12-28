"""Mirror test of the double dip, colour of the dust for a reddened star, search for other dips"""
import pandas as pd,numpy as np
rng=np.random.default_rng(4)
z=pd.read_csv('ztf_dr24_photometry.csv');N={b:z[z.band==b].groupby(z.heliocentric_mjd.round()).agg(t=('heliocentric_mjd','mean'),m=('fading_mag','median')) for b in'gr'};r,g=N['r'],N['g'];e=r[(r.t>59770)&(r.t<59930)];t,m=e.t.values,e.m.values
o=[]
for c in np.arange(59825,59852,.5):
    u=2*c-t;v=np.interp(u,t,m,left=np.nan,right=np.nan);k=np.isfinite(v)&(m>.15);o.append((np.sqrt(np.mean((v[k]-m[k])**2)),c,k.sum()))
print('mirror test: best centre %.1f, rms difference %.2f mag (n %d); error of a point ~0.02'%(min(o)[1],min(o)[0],min(o)[2]))
j=g.join(r,lsuffix='g',rsuffix='r',how='inner');E=j[(j.tg>59790)&(j.tg<59930)]
def tls(x,y):
    a,b,c=(x*x).sum(),(x*y).sum(),(y*y).sum();return (c-a+np.hypot(c-a,2*b))/(2*b)
for nm,k in(('all',E.mr>.1),('first dip',(E.mr>.1)&(E.tr<59838)),('second dip',(E.mr>.1)&(E.tr>59838)),('shallow, r below 0.4',(E.mr>.1)&(E.mr<.4)),('deep, r over 0.6',E.mr>.6)):
    x,y=E.mr[k].values,E.mg[k].values;B=[tls(x[i],y[i]) for i in rng.integers(0,len(x),(300,len(x)))];print('g/r %-22s %.2f +- %.2f (n %d)'%(nm,tls(x,y),np.std(B),len(x)))
def ccm(l,Rv):
    x=1000/l;y=x-1.82;k=x>=1.1;a=np.where(k,np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y),.574*x**1.61);b=np.where(k,np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y),-.527*x**1.61);return a+b/Rv
L=np.arange(330.,1090.);FI={b:np.loadtxt(f'z_{b}.txt') for b in'gr'}
for T,AV in((4000,1.),(6300,4.)):
    S=L**-5/(np.exp(1.43878e7/L/T)-1)*L*10**(-.4*AV*ccm(L,3.1));A=lambda b,k,a:-2.5*np.log10((S*np.interp(L,FI[b][:,0]/10,FI[b][:,1],0,0)*10**(-.4*a*k)).sum()/(S*np.interp(L,FI[b][:,0]/10,FI[b][:,1],0,0)).sum())
    print('star %d K behind A_V %.0f: expected g/r'%(T,AV),{n:round(float(A('g',f(L),.6)/A('r',f(L),.6)),2) for n,f in(('grey',lambda l:l*0+1),('soot',lambda l:650/l),('R5.5',lambda l:ccm(l,5.5)),('R3.1',lambda l:ccm(l,3.1)),('R2.1',lambda l:ccm(l,2.1)))})
a=r[(r.t<59700)|(r.t>59960)];print('r nights outside the event %d, scatter %.3f, over 0.15 mag: %d'%(len(a),1.48*np.median(abs(a.m-a.m.median())),(a.m>.15).sum()));b=r[(r.t>59960)&(r.t<60200)];c=r[r.t>60300];d=r[r.t<59500];print('r level: before 2021.9 %.3f, 2023 %.3f, after Jan 2024 %.3f'%(d.m.median(),b.m.median(),c.m.median()),'years',[(y,round(r.m[(r.t>58119+365.25*(y-2018))&(r.t<58119+365.25*(y-2017))].median(),3)) for y in range(2018,2026)])
gv=pd.read_csv('gaia_visits.csv');G=-2.5*np.log10(gv.g_flux);k=(1.0857*gv.g_flux_error/gv.g_flux)<.012;G=G-G[k].median();yr=2000+(gv.mjd-51544.5)/365.25;print('Gaia G by year',[(y,round(G[k&(yr>=y)&(yr<y+1)].median(),3),int((k&(yr>=y)&(yr<y+1)).sum())) for y in range(2014,2020)])
# coverage: which periods would have shown a second event?
tt=np.sort(np.r_[r.t.values,g.t.values,gv.mjd[k].values]);ok=[]
for P in np.arange(200,3000,2):
    f=False
    for n in range(-15,16):
        if n==0:continue
        q=(tt>59815+n*P)&(tt<59872+n*P)
        if q.sum()>=2:f=True;break
    ok.append(f)
ok=np.array(ok);print('periods excluded (another event would be seen on 2 nights or more): %.0f%% of 200-1000 d, %.0f%% of 1000-2000 d, %.0f%% of 2000-3000 d; shortest allowed'%(100*ok[:400].mean(),100*ok[400:900].mean(),100*ok[900:].mean()),np.arange(200,3000,2)[~ok][:12])
print('r in steps of 60 days (median fade, nights), 2021 to 2024:',[(round(2000+(x.t.mean()-51544.5)/365.25,2),round(float(x.m.median()),3),len(x)) for _,x in r[(r.t>59150)&(r.t<60500)].groupby((r.t/60).round()) if len(x)>3])
