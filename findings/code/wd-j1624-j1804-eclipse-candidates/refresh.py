"""Read-only checks against public catalogues. Run with catalog.csv and a new output directory."""
import math,sys,csv,json,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
cat=list(csv.DictReader(Path(sys.argv[1]).open()))
out=Path(sys.argv[2])
out.mkdir(exist_ok=True)
points=[(float(d['ra_deg']),float(d['dec_deg'])) for d in cat]
ids=','.join(d['gaia_dr4_source_id'] for d in cat)
urls={}
def tap(name,url,adql):
    urls[name+'.csv']=url+'?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=adql))
def cones(radius,frame='ICRS'):
    return ' OR '.join(f"1=CONTAINS(POINT('{frame}',ra,dec),CIRCLE('{frame}',{ra:.8f},{dec:.8f},{radius/3600:.8f}))" for ra,dec in points)
for name,base in [('simbad','https://simbad.cds.unistra.fr/simbad/sim-tap/sync'),('cfa','https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'),('idia','https://simbad.idia.ac.za/simbad/sim-tap/sync')]:
    tap(name,base,'SELECT TOP 500 oid,main_id,otype_txt,ra,dec,nbref,sp_type FROM basic WHERE '+cones(30))
tap('ned','https://ned.ipac.caltech.edu/tap/sync','SELECT TOP 500 prefname,prefphytype,ra,dec,z FROM NEDTAP.objdir WHERE '+cones(6,'J2000'))
tap('idia_latest','https://simbad.idia.ac.za/simbad/sim-tap/sync','SELECT MAX(update_date) AS last_update FROM basic')
labels=','.join("'Gaia DR3 "+s+"'" for s in ids.split(','))
tap('idia_refs','https://simbad.idia.ac.za/simbad/sim-tap/sync','SELECT b.main_id,r.bibcode FROM basic AS b JOIN ident AS i ON i.oidref=b.oid JOIN has_ref AS h ON h.oidref=b.oid JOIN ref AS r ON r.oidbib=h.oidbibref WHERE i.id IN ('+labels+')')
for name,base in [('gea','https://gea.esac.esa.int/tap-server/tap/sync')]:
    tap('gaia_classifier',base,'SELECT source_id,ls_frequency,hybrid_frequency,model_frequency FROM gaiadr4.vari_classifier_feature WHERE source_id IN ('+ids+')')
    for n in (3,4):
        tap(name+'gaia'+str(n),base,f'SELECT TOP 500 source_id,ra,dec,phot_g_mean_mag FROM gaiadr{n}.gaia_source WHERE '+cones(10))
        tap(name+'nss'+str(n),base,f'SELECT TOP 500 source_id,ra,dec,period FROM gaiadr{n}.nss_two_body_orbit WHERE '+cones(15))
    tap(name+'exo',base,'SELECT source_id FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id IN ('+ids+')')
for key in ['toi','ctoi']:
    urls[key+'.csv']='https://exofop.ipac.caltech.edu/tess/download_'+key+'.php?sort='+key+'&output=csv'
for i,d in enumerate(cat):
    ra,dec=points[i]
    tag=d['star'].split()[-1][:5]
    a=ra-17.5*float(d['pmra'])/3.6e6/math.cos(math.radians(dec))
    b=dec-17.5*float(d['pmdec'])/3.6e6
    urls[tag+'vsx.json']='https://vsx.aavso.org/index.php?'+urllib.parse.urlencode(dict(view='api.list',ra=f'{a:.7f}',dec=f'{b:.7f}',radius='0.002778',format='json'))
    urls[tag+'ztf.json']='https://api.alerce.online/ztf/v1/objects/?'+urllib.parse.urlencode(dict(ra=f'{ra:.7f}',dec=f'{dec:.7f}',radius='15.0',page_size='20'))
dra=lambda dec:30/3600/math.cos(math.radians(dec))
where=' OR '.join(f'(ra between {ra-dra(dec):.7f} and {ra+dra(dec):.7f} and dec between {dec-30/3600:.7f} and {dec+30/3600:.7f})' for ra,dec in points)
urls['nasa.csv']='https://exoplanetarchive.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(query='select pl_name, hostname, ra, dec, pl_orbper from pscomppars where '+where,format='csv'))
for key,names in [('ids',ids.split(',')),('wd',[d['catalogue_name'] for d in cat if d['catalogue_name']]+[d['simbad_idia_30as_2026_12_24'] for d in csv.DictReader(Path(sys.argv[1]).with_name('prior_checks.csv').open()) if d['gaia_dr4_id'] in ids.split(',') and d['simbad_idia_30as_2026_12_24'].startswith('GALEX ')]),('short',[d['star'].split()[-1] for d in cat]),('control',['WD 1145+017'])]:
    expr=' OR '.join('"'+x+'"' for x in names)
    urls[key+'oa.json']='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':expr,'per-page':10,'select':'title,publication_year,doi'})
    urls[key+'zen.json']='https://zenodo.org/api/records?'+urllib.parse.urlencode({'q':expr,'size':5})
def get(item):
    name,url=item
    try:
        p=out/name
        if p.is_file(): return name,'cached'
        with urllib.request.urlopen(url,timeout=90) as r:
            data=r.read(15000000)
        p.write_bytes(data)
        return name,str(len(data))+' '+repr(data[:58])
    except Exception as exc:
        return name,str(exc)
(out/'urls.json').write_text(json.dumps(urls,indent=1))
with ThreadPoolExecutor(4) as pool:
    for r in pool.map(get,urls.items()): print(*r,flush=True)
