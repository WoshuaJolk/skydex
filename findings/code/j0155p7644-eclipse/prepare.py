"""How gaia.csv and ztf.csv were made from the public files (needs numpy, pandas). usage: python prepare.py gaia_epochs.parquet snad_lightcurves.json
Gaia: DR4 epoch photometry of source 560319371852457728, columns renamed (t = time in 0.1 s since 2455197.5+2700 d TCB, g/bp/rp = magnitude x 10,000, eg/ebp/erp = coded errors, nobs, nbad, tpf, fb, fr = counts and flags).
ZTF: light curves of release DR24 as served by SNAD (ztf.snad.space), whose times are already corrected to the Sun (UTC)."""
import json,sys,numpy as np,pandas as pd
N=-2**31; d=pd.read_parquet(sys.argv[1]).drop_duplicates('t').sort_values('t'); jd=d.t/864000+2700.0+2455197.5
jd=jd-1.550519768e-8*(jd-2443144.5003725)-6.55e-5/86400                                     # TCB to TDB
ok=(d.g!=N)&(d.nobs>=3)&((d.tpf&0xF800)==0)&(d.nbad==0); out=[]
for b,c,e,f in(('G','g','eg',None),('BP','bp','ebp','fb'),('RP','rp','erp','fr')):
    k=ok&(d[c]!=N)&(d[e]>0)
    if f: k&=(d[f]&0x2028)==0
    out.append(pd.DataFrame(dict(bjd_tdb=jd[k].round(6),band=b,mag=(d[c][k]/1e4).round(4),err=(1.0857*np.exp(d[e][k]/20)*1e-4).round(4))))
pd.concat(out).to_csv('gaia_new.csv',index=False)
o=[(round(q['mjd']+2400000.5+69.184/86400,6),v['meta']['filter'][1],v['meta']['fieldid'],round(q['mag'],4),round(q['magerr'],4)) for v in json.load(open(sys.argv[2])).values() for q in v['lc']]
pd.DataFrame(o,columns='bjd_tdb band field mag err'.split()).sort_values('bjd_tdb').to_csv('ztf_new.csv',index=False)
