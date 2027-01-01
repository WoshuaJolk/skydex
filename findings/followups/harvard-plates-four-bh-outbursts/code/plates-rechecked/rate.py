"""Effective exposure of each system: the time in which an outburst with its known peak and decay would be on
enough sufficiently deep plates. Depth is DASCH's own limit at the field, shifted by OFF (measured with our photometry)."""
import pandas as pd,numpy as np,sys,os
# key: ra,dec,peak B,decline mag/day
S=dict(V616Mon=(95.68561,-0.34564),V404Cyg=(306.01594,33.86721),V1033Sco=(253.50059,-39.84583),GUMus=(171.61082,-68.67580),V518Per=(65.42838,32.90747),MMVel=(153.40143,-45.07531),KVUMa=(169.54498,48.03675),J1727=(261.93054,-16.20536),J1820=(275.09141,7.18536),QZVul=(300.70634,25.23629),J0637=(99.09829,-42.86781))
if __name__=='__main__' and sys.argv[1]=='fetch':
    import time; from daschlab.apiclient import ApiClient; c=ApiClient()
    for k,(r,d) in S.items():
        f=f'tables/exps_{k}.csv'
        if os.path.exists(f): continue
        x=c.invoke('/dasch/dr7/queryexps',dict(ra_deg=r,dec_deg=d))
        if isinstance(x,list): open(f,'w').write('\n'.join(x)); print(k,len(x)-1,flush=True)
        else: print(k,str(x)[:200])
        time.sleep(1.5)
