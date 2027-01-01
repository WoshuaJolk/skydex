import sys;sys.path.insert(0,'work')
import sx,time,numpy as np,pandas as pd
from mot2 import load
from astropy_healpix import HEALPix
from astropy.coordinates import SkyCoord
import pickle,os
hp=HEALPix(nside=32,order='nested',frame='icrs')
def nbrs(ra,de,r=75):
    p=int(hp.skycoord_to_healpix(SkyCoord(ra,de,unit='deg'))); d=load(p)
    d=d[(np.hypot((d.ra-ra)*np.cos(np.radians(de)),d.dec-de)*3600<r)&(d.flux>150)]
    # cluster detections over all epochs, keep those seen >=4 epochs
    out=[]; X=np.c_[(d.ra-ra)*np.cos(np.radians(de))*3600,(d.dec-de)*3600]; f=d.flux.values; used=np.zeros(len(d),bool)
    for i in np.argsort(-f):
        if used[i]: continue
        q=(np.hypot(*(X-X[i]).T)<2.5)&~used; used|=q
        if q.sum()>=5: out.append((*np.median(X[q],0),np.median(f[q]),q.sum()))
    o=np.array(out); return np.c_[ra+o[:,0]/3600/np.cos(np.radians(de)),de+o[:,1]/3600],o
def run(nm,ra,de,pmra,pmde,t0=2016.6):
    nb,o=nbrs(ra,de); 
    sep=np.hypot(o[:,0],o[:,1]); nb=nb[sep>3.5]
    t=time.time(); n,R=sx.spec(ra,de,pmra,pmde,t0,nb)
    print(nm,'exposures',n,'used',len(R),'neigh',len(nb),round(time.time()-t,1),'s')
    pickle.dump((nm,ra,de,R),open(f'work/sp_{nm}.pkl','wb')); return R
if __name__=='__main__':
    R=run('W0645',101.368,-3.047,0.016,-0.336)
    b=sx.binned(R,34)
    for r in b: print('%.2f %7.1f %6.1f %d'%tuple(r))
