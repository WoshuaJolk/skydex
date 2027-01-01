"""Fetches the public inputs (about 200 MB). Order: download, postgaia 1, postgaia 2, predict, measure, tie, tie_ps1, epochs, then fitall, holdout, ground_only, variants and the rest. Comparison stars: getcomp, then comps.
Set CUTDIR to choose where images go."""
import csv,os,time,requests
RA,DE=257.41594959,-7.25850239;CUT=os.environ.get('CUTDIR','cut');os.makedirs(CUT,exist_ok=True)
def save(n,u,**k):
    if os.path.exists(n):return
    r=requests.request('POST' if 'data' in k else 'GET',u,timeout=300,**k);r.raise_for_status();open(n,'wb').write(r.content);print(n,len(r.content),flush=True);time.sleep(1)
save('field.csv','https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"select source_id,ra,dec,ra_error,dec_error,pmra,pmdec,parallax,parallax_error,phot_g_mean_mag,bp_rp,ruwe from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{RA},{DE},0.14)) and phot_g_mean_mag<20.7"))
save('ps1_det.csv','https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv',params=dict(ra=RA,dec=DE,radius=0.06,pagesize=50000,columns='objID,obsTime,filterID,ra,dec,raErr,decErr,psfFlux,psfFluxErr,psfQfPerfect,airMass,imageID,infoFlag2,skyCellID'.split(',')))
for r in csv.DictReader(open('image_list.csv')):
    i=r['image']
    if r['survey']=='DECam':save(f'{CUT}/{i}.fits',f"https://astroarchive.noirlab.edu/api/retrieve/{r['archive_md5']}/",params=dict(hdus=f"0,{r['hdu']}"))
    else:save(f"{CUT}/vircam_{i[4:].replace(':','')}.fits",'https://dataportal.eso.org/dataPortal/soda/sync',params=dict(ID=i,CIRCLE=f'{RA} {DE} 0.075'))
