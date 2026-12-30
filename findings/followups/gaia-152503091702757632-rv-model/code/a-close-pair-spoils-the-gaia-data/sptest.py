"""Published speed orbit against all Gaia spectra at once: size of the swing K at the published period, shape and time. One smooth rest spectrum, untouched pixels. Also constant speed, planted swings, and each visit's speed."""
import sys,csv,numpy as np,spec,glob,re
from multiprocessing import Pool
from orbit import kepler
import swing2 as W
from swing2 import *
ID={'f':'152503091702757632','g':'3427396997566485504'};W.KN.update({'f':30.,'g':12.})
O={r['source_id']:r for r in csv.DictReader(open('orb.csv'))}
def loads(n):
    R={r['transit_id']:r for r in csv.DictReader(open(f'rv_{ID[n]}.csv'))};o=[]
    for f in glob.glob(f'sp_{n}/*.csv'):
        i=re.search(r'-(\d+)\.csv',f)[1];r=R.get(i)
        if r is None:continue
        a=np.array([(float(x['wavelength']),float(x['flux'] or 'nan'),float(x['flux_error'] or 'nan')) for x in csv.DictReader(open(f))]);o.append((float(r['obs_time_rv']),float(r['radial_velocity']),float(r['radial_velocity_error']),r['rv_validity_flag']=='True',a))
    o.sort(key=lambda x:x[0]);return [np.array([x[j] for x in o]) for j in range(4)]+[o[0][4][:,0],np.array([x[4][:,1] for x in o]),np.array([x[4][:,2] for x in o])]
def h_of(n,t):
    o={x:float(O[ID[n]][x]) for x in('period','eccentricity','t_periastron','arg_periastron')};y=(2010+t/365.25-2017.5)*365.25;e=o['eccentricity'];w=np.radians(o['arg_periastron']);E=kepler(2*np.pi*((y-o['t_periastron'])/o['period']%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+w)+e*np.cos(w)
if __name__=='__main__':
    for n in sys.argv[1:] or('f','g'):
        K1=float(O[ID[n]]['semi_amplitude_primary']);Ks={'f':np.arange(-160,161,16.),'g':np.arange(-56,57,8.)}[n];t,v,ev,ok,lam,F,E=loads(n);x,F,E=prep(lam,F,E);h=h_of(n,t);sn=np.median(F/E,1);k=sn>.5;print('=====',n,'visits',len(t),'S/N per pixel median %.1f'%np.median(sn))
        for lab,k in(('valid visits',ok),('all visits',np.ones(len(t),bool))):
            if lab=='valid visits':
                c=np.average(v[k],weights=1/ev[k]**2);A=np.c_[np.ones(k.sum()),h[k]]/ev[k][:,None];p=np.linalg.lstsq(A,v[k]/ev[k],rcond=None)[0];r=v[k]/ev[k]-A@p;print('   Gaia speeds, valid %d: constant chi2 %.0f, published shape with free K %.0f (K %.0f)'%(k.sum(),np.sum(((v[k]-c)/ev[k])**2),r@r,p[1]))
            S=setup(x,F[k],E[k],n,240.);hh=h[k];C=conts(S,0*hh);c0=scan(S,hh,Ks,None,C);C1=conts(S,K1*hh);c1=np.array([cost(S,K1*hh,cont=C1),cost(S,0*hh,cont=C1)]);a,e=par(Ks,c0);m,co,Bs=cost(S,0*hh,out=True,cont=C);npx=np.sum(E[k]<100)-len(co)
            print('  ',lab,k.sum(),'K best %.0f (Gaia %.0f); chi2 published K minus constant speed %+.1f (levels tuned to the published orbit %+.1f); chi2/pixel %.2f'%(a,K1,np.interp(K1,Ks,c0)-np.interp(0,Ks,c0),c1[0]-c1[1],m/npx),'curve',(c0-c0.min()).round().tolist(),flush=True)
            if lab=='valid visits':
                J=[('pl',S,hh,Ks,C,(K,s,cost(S,K1*hh if K else 0*hh,out=True,cont=C)[1] if 0 else co,np.sqrt(m/npx),0.)) for K in(0.,K1) for s in range(24)]
                with Pool(8) as pp:Z=np.array(pp.map(job,J,chunksize=3))
                print('   planted K 0: found %.0f scatter %.0f; planted %.0f: found %.0f scatter %.0f'%(Z[:24].mean(),Z[:24].std(),K1,Z[24:].mean(),Z[24:].std()),flush=True)
