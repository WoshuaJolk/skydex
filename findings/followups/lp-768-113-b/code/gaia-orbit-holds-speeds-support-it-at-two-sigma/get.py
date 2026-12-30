import requests
U='https://dc.g-vo.org/tap/sync'
r=requests.get(U,params=dict(LANG='ADQL',FORMAT='csv',MAXREC=50000,QUERY="SELECT object,bjd,a_rv,err_a_rv,rv,err_rv,ccf_bis,err_ccf_bis,dlw,halpha,ccf_fwhm,ccf_contrast FROM carmenes.rvs"),timeout=100).text; open('all_carm.csv','w').write(r); print(len(r.splitlines()))
r=requests.get(U,params=dict(LANG='ADQL',FORMAT='csv',MAXREC=1000,QUERY="SELECT * FROM carmenes.objects"),timeout=60).text; open('obj.csv','w').write(r); print(len(r.splitlines()))
