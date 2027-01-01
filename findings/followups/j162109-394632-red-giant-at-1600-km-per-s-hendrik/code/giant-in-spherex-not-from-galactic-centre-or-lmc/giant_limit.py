"""How big was the star when it was thrown out, and could a black hole have done it without pulling it apart?
MIST tracks (v1.2, no rotation) give the star's past size. Two ways out:
 pair: a black hole splits a pair of equal stars that fitted inside their Roche lobes at every time before the ejection (Hills 1988)
 two black holes: a single star passes the smaller one outside its tidal radius; speed up to sqrt(2 G M2 / r_tidal)"""
import os,numpy as np
T=np.load(os.environ.get('DATA','data')+'/mist/tracks.npz'); K0=16.03; TEFF=(3450,4050)
def now_L(D): return 10**(-.4*(K0-5*np.log10(D*100)+2.85-4.74))   # K-band correction of an M3 giant, +-0.15 mag
VS=437.; RL=.379                                                    # km/s of a 1 Msun, 1 Rsun orbit; Roche lobe of equal stars
def v_pair(m,R,M): return np.sqrt(2)*VS*np.sqrt(m/(R/RL))*(M/(2*m))**(1/6)
def m2_need(m,R,v): return m*(v/(np.sqrt(2)*VS*np.sqrt(m/R)))**3
def states(D,t,tol=.10):
    """all stars that are now giants of the right luminosity and temperature: mass, size t Myr ago, largest size before that, phase then, size now"""
    L=np.log10(now_L(D)); out=[]
    for k in T.files:
        a=T[k]; f,m=k.split('_'); m=float(m); ok=(abs(a[:,2]-L)<tol)&(a[:,3]>np.log10(TEFF[0]))&(a[:,3]<np.log10(TEFF[1]))&(a[:,5]>=2)&(a[:,5]<6)&(a[:,0]<13e9)
        for i in np.where(ok)[0]:
            t0=a[i,0]-t*1e6
            if t0<1e6*10: out.append((f,m,np.nan,np.nan,-9,10**a[i,4],a[i,5])); continue
            R=10**np.interp(t0,a[:,0],a[:,4]); j=(a[:,0]<=t0)&(a[:,5]>=0); out.append((f,m,R,max(R,10**a[j,4].max()) if j.any() else R,a[np.searchsorted(a[:,0],t0)-1,5],10**a[i,4],a[i,5]))
    return out
print('Giant today: D, luminosity, size'); [print('  %d kpc  %6.0f Lsun  %4.0f Rsun'%(D,now_L(D),np.sqrt(now_L(D))*(5772/3782)**2)) for D in (200,420,565,660,830)]
print('Largest speed from splitting a pair, if it was ejected as the giant it is now:'); [print('  %s (black hole %.1e): %.0f km/s, needed %d'%(n,M,v_pair(1.5,np.sqrt(now_L(D))*2.33,M),v)) for n,M,D,v in (('Milky Way',4.3e6,190,1950),('M31',1.4e8,660,3140),('NGC 1068',1.5e7,450,3650))]
# speed needed near the black hole: speed on the way out plus 700 km/s (in quadrature) for the galaxy's own centre
S=[('Milky Way',4.3e6,190,100,1766),('Milky Way',4.3e6,420,214,2400),('LMC',6e5,410,250,1900)]+[('M31',1.4e8,D,t,v) for D,t,v in ((565,262,3432),(600,282,3275),(660,312,3057),(730,350,2858),(830,402,2651))]+[('M32',2.5e6,640,300,3150),('M33',1500,550,420,2780),('NGC 205',7e4,640,300,3050),('NGC 1068',1.5e7,450,4300,3590),('NGC 1052',1.5e8,450,5300,3751),('NGC 1153 (black hole 1e8 assumed)',1e8,500,7700,5338)]
if __name__=='__main__':
  for n,M,D,t,v in S:
    vn=np.hypot(v,700); s=states(D,t); A=[x for x in s if x[2]==x[2]]; ms=sorted({x[1] for x in A}); tot=sorted({x[1] for x in s})
    good=[x for x in A if v_pair(x[1],x[3],M)>=vn]; gm=sorted({x[1] for x in good}); size=np.array([x[2] for x in A]); big=np.array([x[3] for x in A])
    print('%-34s D %d, %d Myr, needs %d km/s | masses that are such giants %s-%s, alive then %s-%s | size then %s Rsun, already >20 Rsun %.0f%%'%(n,D,t,vn,tot[0] if tot else '-',tot[-1] if tot else '-',ms[0] if ms else '-',ms[-1] if ms else '-','%.1f-%.0f (median %.1f)'%(size.min(),size.max(),np.median(size)) if len(size) else '-',100*np.mean(size>20) if len(size) else 0))
    print('      size limit for a pair of 1, 2, 3 Msun stars: '+', '.join('%.1f'%(m*RL*2*(VS/vn)**2*(M/(2*m))**(1/3)) for m in(1,2,3))+' Rsun | pair works for masses '+('%.2f-%.2f (sizes then %.1f-%.1f)'%(gm[0],gm[-1],min(x[2] for x in good),max(x[2] for x in good)) if gm else 'NONE'))
  print('Single star thrown out as the giant it is now by a pair of black holes (M31, 660 kpc): smaller black hole at least %.0e Msun'%m2_need(2.5,np.sqrt(now_L(660))*2.33,3136))
  print('Supernova of a close companion: orbital speed of a 2.5 Msun star of 1.8 Rsun in the tightest equal pair %.0f km/s; of a 1.2 Msun star of 145 Rsun %.0f km/s'%(VS*np.sqrt(2.5/(2*1.8/RL)),VS*np.sqrt(1.2/(2*145/RL))))
  print('Long flights: farthest distance at which a star that lived longer than the flight is bright enough, by metal content (temperature 3450-4050 K; in brackets 3300-4200 K)')
  for t in (1000,2000,3000,4300,6000,7700):
    o='  flight %4d Myr:'%t
    for f in ('p0.00','m0.50','m1.00'):
      r=[]
      for lo,hi in ((3450,4050),(3300,4200)):
        best=0
        for k in T.files:
          if not k.startswith(f): continue
          a=T[k]; q=(a[:,3]>np.log10(lo))&(a[:,3]<np.log10(hi))&(a[:,5]>=2)&(a[:,5]<6)&(a[:,0]>t*1e6)&(a[:,0]<13e9)
          if q.any(): best=max(best,a[q,2].max())
        r.append(10**((best+.4*(K0+2.85-4.74))/2)/100)
      o+='  [Fe/H] %s: %.0f kpc (%.0f)'%(f.replace('p','+').replace('m','-'),*r)
    print(o)
