"""Works out the numbers on the page from the tables in this folder.   uv run --with numpy,pandas,scipy python check_numbers.py   (about 20 seconds)"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares
year=lambda mjd: 2010+(mjd-55197)/365.25
mad=lambda x: 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))

def light_curve(band):
    """star and comparison stars after removing the common shift of each image (found from the steadiest comparison stars); brightness relative to the median, fainter = positive"""
    t=pd.read_csv(f'nir_{band}.csv')
    if band!='J': t=t[t.seeing<1.25].reset_index(drop=True)
    P=t.drop(columns=['image','mjd','seeing']); al=[c for c in P if c!='star']; C=al; z=pd.Series(0.,P.index)
    for _ in range(12): X=P.sub(z,axis=0); X=X-X.median(); s=1.4826*X[C].abs().median(); C=[c for c in C if s[c]<2.5*s.median()]; z=z+X[C].median(axis=1)
    X=P.sub(z,axis=0); m=pd.read_csv('comparison_stars.csv'); m=m[m.band==band].set_index('name').mag_2mass
    return year(t.mjd),X-X.median(),al,C,(m[C]-X.median()[C]).median()+X.star.median(),s[C].median()

if __name__=='__main__':
    print('1. NEAR INFRARED (VVV, VVVX)')
    for b in ('J','H','Ks'):
        y,X,al,C,zp,s=light_curve(b); k=np.floor(y).astype(int); G=X.groupby(k).median(); n=X.groupby(k).size(); print(f'{b}: {len(X)} images, {len(al)} comparison stars, scatter of a steady one {s:.3f} mag'); print('   star by year:',', '.join(f'{a} {G.star[a]+zp:.2f} ({n[a]})' for a in G.index))
        late=X[y>2018.4].median(); 
        for lab,q in (('rise 2010 to 2015',G.loc[2010]-G.loc[2015]),('fade 2015 to 2018-19',late-G.loc[2015])): print(f'   {lab}: {q.star:.2f} mag; comparison stars spread by {mad(q[C]):.3f}; {(abs(q[al])>=abs(q.star)).sum()} of {len(al)} change as much')
        if b=='Ks': r=X[(k>=2012)&(k<=2015)]; r=r-r.groupby(k[r.index]).transform('median'); print(f'   scatter within a year, 2012 to 2015: star {mad(r.star):.3f}, comparison stars {np.median([mad(r[c]) for c in al]):.3f} mag')
    print('\n2. VISIBLE LIGHT')
    g=pd.read_csv('gaia_visits.csv'); g['y']=year(g.mjd)
    for o,q in g.groupby('object',sort=False): a,b=q.G[q.y<2017.45],q.G[q.y>2018.4]; print(f'Gaia G {o}: {a.median():.2f} ({len(a)} visits, {q.y.min():.1f} to {q.y[q.y<2017.45].max():.1f}), {b.median():.2f} ({len(b)} visits, {q.y[q.y>2018.4].min():.1f} to {q.y.max():.1f}): {b.median()-a.median():+.2f} mag')
    print(f'   a companion 2.5 mag fainter that vanished would change G by {2.5*np.log10(1+10**(-.4*2.47)):.2f} mag')
    z=pd.read_csv('ztf_r.csv'); z['y']=np.floor(year(z.mjd)).astype(int)
    for o,q in z.groupby('object',sort=False): m=q.groupby('y').mag.agg(['median','std','size']); print(f'ZTF r {o}:',', '.join(f'{a} {r["median"]:.2f}±{1.25*r["std"]/r["size"]**.5:.2f}' for a,r in m.iterrows()))
    p=pd.read_csv('panstarrs_i.csv'); c=[x for x in p if x[0]=='c']; d=p.star-(p[c]-p[c].median()).median(axis=1); e=p[c].sub((p[c]-p[c].median()).median(axis=1),axis=0); print('Pan-STARRS i:',', '.join(f'{a:.2f} {b:.2f}' for a,b in zip(year(p.mjd),d)),f'; change of {len(c)} comparison stars from first two to last image',(e.iloc[3]-e.iloc[:2].mean()).round(2).tolist())
    print('\n3. NEOWISE, change against 2014 to 2017.4 (positive = fainter), three separate measurements')
    w=pd.read_csv('neowise.csv'); print('  ','; '.join(f'{n} {b}: {q.mag[(q.year>2018.4)&(q.year<2020)].mean():+.2f} (2018-19), {q.mag[q.year>2020].mean():+.2f} (2020-24)' for (n,b),q in w.groupby(['measurement','band'])))
    print('\n4. SPHEREx: light missing at the bottom of the band, against a straight line through 2.68-2.88 and 3.32-3.62 micron')
    S=pd.read_csv('spherex.csv')
    for r,q in S.groupby('reduction'):
        q=q[(q.micron>2.6)&(q.micron<3.7)]; l,f=q.micron.values,q.jansky.values; c=((l>2.68)&(l<2.88))|((l>3.32)&(l<3.62)); k=np.polyfit(l[c],np.log(f[c]),1); x=f/np.exp(np.polyval(k,l)); m=(l>3.04)&(l<3.14); wide=(l>2.9)&(l<3.3)
        print(f'   {r}: '+(f'{1-np.median(x[m]):.2f} at 3.04-3.14 micron ({m.sum()} points)' if m.any() else 'no point at 3.04-3.14 micron')+f'; deepest point {1-x[wide].min():.2f} at {l[wide][x[wide].argmin()]:.2f}')
    q=S[S.reduction=='A']; print('   passes:',[(round(year(a),2),round(year(b),2)) for a,b in q.groupby(np.digitize(q.mjd,[61000,61200])).mjd.agg(['min','max']).values])
    print('\n5. SHAPE OF THE BAND: misfit (chi2 with 4% errors, so only the order counts), best first'); B=pd.read_csv('band_shapes.csv'); g=B.micron.values
    conv=lambda y,lam,w: np.array([np.average(y,weights=np.exp(-.5*((g-a)/(b/2.355))**2)) for a,b in zip(lam,w)])
    for r in 'ABC':
        q=S[(S.reduction==r)&(S.micron>2.6)&(S.micron<3.86)]; lam,wid,y=q.micron.values,q.width.values,q.jansky.values; ep=np.digitize(q.mjd,[61000,61200]); e=.04*np.maximum(y,.35*np.median(y)); out={}
        for n in B.columns[1:]:   # smooth continuum (parabola in log flux, own level per pass) x band + constant light of neighbours
            t=B[n].values/conv(B[n].values,np.arange(2.9,3.46,.05),np.full(12,.088)).max()
            model=lambda p: np.exp(p[0]+p[1]*(lam-3.2)+p[2]*(lam-3.2)**2+np.r_[0,p[5:]][ep])*conv(np.exp(-p[3]*t),lam,wid)+p[4]
            fit=least_squares(lambda p: np.r_[(y-model(p))/e,p[2]/3,p[4]/(.2*np.median(y))],[np.log(np.median(y)),.5,0,1,.02,0,0],loss='soft_l1',bounds=([-5,-5,-10,0,0,-1,-1],[5,5,10,8,.5*np.median(y),1,1])); out[n]=(((y-model(fit.x))/e)**2).sum()
        o=sorted(out,key=out.get); print(f'   {r} ({len(y)} points):',', '.join(f'{n} {out[n]:.0f}' for n in o))
