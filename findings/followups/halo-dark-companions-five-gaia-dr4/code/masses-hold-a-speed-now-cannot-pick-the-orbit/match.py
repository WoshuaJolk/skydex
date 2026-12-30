"""match.py start n form out: match a slice of sdss_list.csv with Gaia DR4 by position"""
import requests,csv,time,sys
a,n,form,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
R=list(enumerate(csv.DictReader(open('sdss_list.csv'))));R=[x for x in R if float(x[1]['snr'])>45][a:a+n]
v='<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE><FIELD name="n" datatype="int"/><FIELD name="ra" datatype="double" unit="deg" ucd="pos.eq.ra;meta.main"/><FIELD name="dec" datatype="double" unit="deg" ucd="pos.eq.dec;meta.main"/><DATA><TABLEDATA>'+''.join(f"<TR><TD>{i}</TD><TD>{r['ra']}</TD><TD>{r['dec']}</TD></TR>" for i,r in R)+'</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>'
C={'a':'DISTANCE(POINT(u.ra,u.dec),POINT(g.ra,g.dec))<0.0006','b':'1=CONTAINS(POINT(u.ra,u.dec),CIRCLE(g.ra,g.dec,0.0006))'}[form]
Q=f"SELECT u.n,g.source_id,g.phot_g_mean_mag,g.bp_rp,g.radial_velocity,g.radial_velocity_error,g.rv_nb_transits,g.rv_expected_sig_to_noise,g.ruwe FROM tap_upload.u AS u JOIN gaiadr4.gaia_source AS g ON {C}"
t0=time.time();r=requests.post('https://gea.esac.esa.int/tap-server/tap/async',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=Q,UPLOAD='u,param:t'),files={'t':('t.xml',v,'application/x-votable+xml')},timeout=40,allow_redirects=False);u=r.headers['Location'];p=''
while time.time()-t0<55:
    p=requests.get(u+'/phase',timeout=20).text.strip()
    if p in('COMPLETED','ERROR','ABORTED'):break
    time.sleep(1)
if p=='COMPLETED':open(out,'w').write(requests.get(u+'/results/result',timeout=60).text)
print(form,a,len(R),p,round(time.time()-t0),'s')
