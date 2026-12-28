"""Makes gaia_passes.csv and gaia_speeds.csv from the Gaia DR4 archive (needs astropy; the server can take some minutes).
One weighted mean place per pass from the CCDs used by Gaia's own solution. odd_pass marks the one pass more than 5 sigma from a smooth path (2018.88).
Speeds: valid transits, without the two at -14.1 and -13.1 km/s, 43 to 50 km/s below others taken 2 to 4 hours earlier."""
import csv,os,sys,urllib.parse,urllib.request,numpy as np
from astropy.table import Table
H=os.path.dirname(os.path.abspath(__file__));out=sys.argv[1] if len(sys.argv)>1 else H;local=sys.argv[2] if len(sys.argv)>2 else None;T0=2739.375
def get(kind):
    f=f'{local or out}/{kind}.vot'
    if not os.path.exists(f):urllib.request.urlretrieve('https://gea.esac.esa.int/data-server/data?'+urllib.parse.urlencode(dict(RELEASE='Gaia DR4',RETRIEVAL_TYPE=kind,ID='Gaia DR4 5601383548728752128',DATA_STRUCTURE='DATAMODEL_GAIA',FORMAT='votable')),f)
    return Table.read(f,format='votable')
o=[];n=lambda r,k:np.ma.filled(np.ma.asarray(r[k],dtype=float),np.nan).ravel()
for r in get('EPOCH_ASTROMETRY'):
    t,w,e,th=[n(r,k) for k in('obs_time_tcb','centroid_pos_al','centroid_pos_error_al','scan_pos_angle')];m=np.ma.filled(np.ma.asarray(r['used_by_agis_al']),False).astype(bool).ravel()&np.isfinite(t*w*e*th)&(e>0)
    if m.any():
        v=1/e[m]**2;a=np.radians(th[m]);a=np.arctan2(np.sin(a).mean(),np.cos(a).mean());o.append((((t[m].mean()+float(r['obs_time_bary_corr']))/86400e9-T0)/365.25,(v*w[m]).sum()/v.sum(),v.sum()**-.5,np.sin(a),np.cos(a),float(r['parallax_factor_al'])))
o=np.array(sorted(o));y,w,e,s,c,pf=o.T;X=np.column_stack([pf]+[y**k*q for k in range(5) for q in(s,c)]);k=np.ones(len(y),bool)
while True:
    z=abs(w-X@np.linalg.lstsq(X[k]/e[k,None],w[k]/e[k],rcond=None)[0])/e;b=k&(z>5)&(z==z[k].max())
    if not b.any():break
    k&=~b
with open(f'{out}/gaia_passes.csv','w',newline='') as f:
    q=csv.writer(f);q.writerow('time_yr,position_mas,error_mas,sin_scan_angle,cos_scan_angle,parallax_factor,odd_pass'.split(','))
    for r,g in zip(o,k):q.writerow(['%.9f'%r[0],'%.6f'%r[1],'%.6f'%r[2],'%.9f'%r[3],'%.9f'%r[4],'%.7f'%r[5],int(not g)])
R=get('EPOCH_PARAMETERS_RVS_SINGLE')
with open(f'{out}/gaia_speeds.csv','w',newline='') as f:
    q=csv.writer(f);q.writerow(['time_yr','speed_km_s','error_km_s'])
    for r in R:
        if r['rv_validity_flag'] and float(r['radial_velocity'])>-10:q.writerow(['%.9f'%((float(r['obs_time_rv'])-T0)/365.25),'%.4f'%float(r['radial_velocity']),'%.4f'%float(r['radial_velocity_error'])])
