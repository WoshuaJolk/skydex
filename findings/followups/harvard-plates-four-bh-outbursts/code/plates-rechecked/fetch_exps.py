import json,time,sys
from daschlab.apiclient import ApiClient
F={'QZVul':(300.70658,25.23647),'J0637':(99.09829,-42.86781),'GUMus':(171.61083,-68.67564),'MMVel':(153.40142,-45.07542)}
c=ApiClient()
for k,(r,d) in F.items():
    x=c.invoke('/dasch/dr7/queryexps',dict(ra_deg=r,dec_deg=d))
    open(f'tables/exps_{k}.csv','w').write('\n'.join(x)); print(k,len(x)-1); time.sleep(1.2)
    for cat in ('apass','atlas'):
        try:
            y=c.invoke('/dasch/dr7/querycat',dict(ra_deg=r,dec_deg=d,radius_arcsec=900,refcat=cat)); open(f'tables/cat_{k}_{cat}.csv','w').write('\n'.join(y)); print(cat,len(y)-1)
        except Exception as e: print(cat,repr(e)[:200])
        time.sleep(1.2)
print(x[0]);
