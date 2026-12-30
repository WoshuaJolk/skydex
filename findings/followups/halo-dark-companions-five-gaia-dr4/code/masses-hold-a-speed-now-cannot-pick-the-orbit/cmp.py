"""Gaia mean speed minus SDSS speed for faint metal-poor dwarfs"""
import csv,glob,numpy as np
R=list(csv.DictReader(open('sdss_list.csv')));D={}
for f in glob.glob('mm/*.csv'):
    for x in csv.DictReader(open(f)):
        if x['radial_velocity'] and x['source_id']!='3200647944384063616' and (not x['ruwe'] or float(x['ruwe'])<1.2):
            s=R[int(x['n'])];g=x['source_id'];D.setdefault(g,[]).append((float(x['radial_velocity']),float(x['radial_velocity_error']),float(x['rv_expected_sig_to_noise']),float(s['elodieRvFinal']),float(s['elodieRvFinalErr']),float(x['phot_g_mean_mag'])))
A=np.array([v[0] for v in D.values()]);print('stars',len(A))
dv=A[:,0]-A[:,3]
for lo,hi in((0,2),(2,2.8),(2.8,4.5),(4.5,8),(8,99)):
    m=(A[:,2]>=lo)&(A[:,2]<hi);x=dv[m]
    if m.sum()<5:print(lo,hi,m.sum());continue
    med=np.median(x);z=(x-med)/np.hypot(A[m,1],2.);print('S/N %.1f-%.1f: %d stars, median G %.1f, median Gaia error %.1f | Gaia - SDSS median %.1f, 68%% half-width %.1f, in errors %.2f | more than 30 off: %d, 37.2 or more above: %d, 37.2 or more either way: %d'%(lo,hi,m.sum(),np.median(A[m,5]),np.median(A[m,1]),med,(np.percentile(x,84)-np.percentile(x,16))/2,(np.percentile(z,84)-np.percentile(z,16))/2,(abs(x)>30).sum(),(x>=37.2).sum(),(abs(x)>=37.2).sum()))
m=(A[:,2]>=2.8)&(A[:,2]<4.5);print('like the star, all:',np.sort(dv[m]).round(0).tolist())
m&=(A[:,1]>4.5)&(A[:,1]<9);x=dv[m];print('Gaia error 4.5-9 too: %d stars, |diff|>=37.2: %d, >=20: %d, half-width %.1f'%(m.sum(),(abs(x)>=37.2).sum(),(abs(x)>=20).sum(),(np.percentile(x,84)-np.percentile(x,16))/2))
m=(A[:,2]>=2.8)&(A[:,2]<4.5);x=dv[m];med=np.median(x);obs=17.47+19.77
for lab,pr in(('orbit, SDSS near its low point',15.1),('orbit, opposite sign',-15.1),('no swing',0.)):
    ex=obs-pr-med;print('%-32s: Gaia - SDSS expected %+.1f, measured %+.1f; unexplained %.1f km/s (typical offset %.1f removed); similar stars at least that far off: %d of %d, on the same side %d'%(lab,pr,obs,ex,med,(abs(x-med)>=ex).sum(),len(x),(x-med>=ex).sum()))
