"""Target and 4 pseudo-targets through the same pipeline on every plate of a field -> csv"""
import sys,os; os.environ['OMP_NUM_THREADS']='1'
import psutil; psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
import look,phot,pandas as pd,numpy as np
k,sh,ns=sys.argv[1],int(sys.argv[3]),int(sys.argv[4]); out=f'tables/shard_{k}_{sh}.csv'; e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.set_index('p')
done=pd.read_csv(out) if os.path.exists(out) else pd.DataFrame(columns=['file'])
rows=done.to_dict('records'); have=set(done.file); import time; t0=time.time()
import zlib
for n in look.names(k):
    if n in have or zlib.crc32(n.encode())%ns!=sh: continue
    if time.time()-t0>float(sys.argv[2]): break
    p=n.split('_')[0]; y,s=phot.yrof(p,e); r=dict(file=n,plate=p,date=s[:16],yr=y)
    try:
        o=phot.run(k,look.load(k,n),y); r.update({a:o.get(a) for a in('B50','fwhm_as','reg_med_as','shift_as','n_blank','snr','snr_peak','blank_ge','blank_max','Beq','Bsd','n_like','dE','dN','like_sd_as','rank_off')}); r['status']='ok'
    except Exception as x: r['status']='fail '+repr(x)[:60]
    rows.append(r)
pd.DataFrame(rows).to_csv(out,index=False,float_format='%.3f'); print(k,len(rows))
