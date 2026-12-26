"""refit.py : redshift of the six targets of the table with the asteroid exposure left out. Run: uv run --with numpy python refit.py  (seconds, no downloads)
Galaxy test: our own mean spectrum of 45 luminous galaxies (galaxy_template.csv) times a free factor plus a cubic, against spectra.csv, at every redshift from 0.02 to 1.
"gain" = how much chi-square drops when the galaxy is added to the cubic; "runner-up" = best gain at any redshift more than 0.012 away.
Quasar test for 7607-56902-0448: light at C IV, C III] and Mg II against the light beside them, at DESI's redshift and at 400 wrong ones.
Emission-line test for 5122-55841-0834: signal-to-noise of seven galaxy lines at every redshift from 0 to 1.2; score = their sum (each between -2 and 8) over the square root of their number."""
import csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); num=lambda x: float(x) if x not in ('','nan') else np.nan
def table(f):
    r=list(csv.reader(open(os.path.join(H,f)))); a=np.array([[num(x) for x in q] for q in r[1:]]); return {n:a[:,i] for i,n in enumerate(r[0])}
S,T=table('spectra.csv'),table('galaxy_template.csv'); W=S['wavelength']; L=np.log10(W); P=np.stack([np.linspace(-1,1,len(W))**i for i in range(4)],1); ZG=np.arange(.02,1.,.0005)
def fit(y,v):
    out=[]
    for z in ZG:
        t=np.interp(W/(1+z),T['rest_wavelength'],T['flux'],left=np.nan,right=np.nan); m=(v>0)&np.isfinite(t)&np.isfinite(y)
        if m.sum()<900: out.append(np.nan); continue
        B=P[m]; Bw=B*v[m][:,None]; H_=np.linalg.inv(B.T@Bw); a=y[m]-B@(H_@(Bw.T@y[m])); b=t[m]-B@(H_@(Bw.T@t[m])); f=(a*b*v[m]).sum()/(b*b*v[m]).sum(); out.append(max(f,0)*(a*b*v[m]).sum())
    o=np.array(out); i=np.nanargmax(o); return ZG[i],o[i],np.nanmax(o[abs(ZG-ZG[i])>.012])
if __name__=='__main__':
    for n,name,pub,other in (('3647','3647-56219-0802','quasar 5.707','0.741 (six SDSS spectra)'),('8757','8757-58428-0293','F8 star','0.662 (SDSS)'),('4468','4468-55894-0165','K0 star','0.553 (DESI)'),('4211','4211-55446-0437','quasar 6.365','none')):
        z,g,r=fit(S['without_'+n],S['weight_'+n]); print(f'{name}: published {pub}; without the asteroid galaxy z {z:.4f}, gain {g:.0f}, runner-up {r:.0f}; other spectra {other}')
    y,v=S['without_7607'],S['weight_7607']
    def lines(z):
        s=e=0
        for l,h in ((1549,45),(1909,45),(2798,45)):
            c=l*(1+z); a=(abs(W-c)<h)&(v>0)&np.isfinite(y); b=(abs(W-c)>h+15)&(abs(W-c)<h+120)&(v>0)&np.isfinite(y)
            if a.sum()<20 or b.sum()<40: return np.nan
            s+=np.average(y[a],weights=v[a])-np.average(y[b],weights=v[b]); e+=1/v[a].sum()+1/v[b].sum()
        return s/e**.5
    rest=np.array([lines(z) for z in np.linspace(1.56,2.2,400) if abs(z-1.624)>.05]); rest=rest[np.isfinite(rest)]
    print(f'7607-56902-0448: published F8 star; three quasar lines at DESI redshift 1.624: {lines(1.624):.1f} sigma; at {len(rest)} other redshifts at most {rest.max():.1f}')
    y,v=S['without_5122'],S['weight_5122']; v=np.where(np.isfinite(y),v,0); y=np.where(v>0,y,0.); w=np.lib.stride_tricks.sliding_window_view(np.pad(np.where(v>0,y,np.median(y[v>0])),37,'edge'),75); r=np.where(v>0,y-np.median(w,1),0)
    x=np.arange(-6,7); k=np.exp(-x**2/2/1.6**2); k/=k.sum(); n,d=np.convolve(r*v,k,'same'),np.convolve(v,k**2,'same'); sn=n/np.sqrt(np.where(d>0,d,np.inf)); LINES={'[O II] 3728':3728.5,'H beta':4862.7,'[O III] 4960':4960.3,'[O III] 5008':5008.2,'H alpha':6564.6,'[N II] 6585':6585.3,'[S II] 6725':6725.}
    def at(l,z): i=np.round((np.log10(l*(1+z))-L[0])/(L[-1]-L[0])*(len(L)-1)).astype(int); ok=(i>=0)&(i<len(W)); i=np.clip(i,0,len(W)-1); ok&=v[i]>0; return np.where(ok,sn[i],np.nan)
    z=np.arange(0,1.2,.0001); q=np.array([at(l,z) for l in LINES.values()]); c=np.isfinite(q).sum(0); t=np.where(c>2,np.nansum(np.clip(q,-2,8),0)/np.sqrt(np.maximum(c,1)),-9); b=z[t.argmax()]
    print(f'5122-55841-0834: published galaxy 0.937; emission lines at z {b:.4f}, score {t.max():.1f}; best at any other redshift {t[abs(z-b)>.004].max():.1f}. Signal-to-noise there:',', '.join(n+(' %.1f'%q if np.isfinite(q) else ' behind a sky line') for n,q in ((n,float(at(l,np.array([b]))[0])) for n,l in LINES.items())),f"; [O II] at the published redshift {float(at(3728.5,np.array([.93693]))[0]):.1f}")
