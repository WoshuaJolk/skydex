"""SDSS/SEGUE speeds of metal-poor dwarfs like 3200647944384063616 (list for match.py)"""
import requests,csv,io,time,re,sys
q="SELECT TOP 6000 s.specObjID,s.ra,s.dec,s.mjd,p.elodieRvFinal,p.elodieRvFinalErr,p.teffAdop,p.loggAdop,p.fehAdop,p.snr FROM SpecObjAll s JOIN sppParams p ON p.specObjID=s.specObjID WHERE p.teffAdop BETWEEN 4850 AND 5600 AND p.loggAdop>3.8 AND p.fehAdop BETWEEN -2.2 AND -0.7 AND p.elodieRvFinalErr BETWEEN 0.1 AND 3 AND p.snr>35"
r=requests.get('https://skyserver.sdss.org/dr16/SkyServerWS/SearchTools/SqlSearch',params=dict(cmd=q,format='csv'),timeout=80);t=r.text[r.text.index('specObjID'):] if 'specObjID' in r.text else r.text[:500];open('sdss_list.csv','w').write(t);print(r.status_code,len(t.splitlines()),t[:300])
