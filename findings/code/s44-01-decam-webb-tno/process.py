from find_sources import *
import traceback,hashlib
from pathlib import Path
def shrink(a):
 for k in a.select_dtypes(include='float64').columns:
    if k not in ('ra','dec'):a[k]=a[k].astype('f4')
 return a
def run(r,tests=True,foldername="epochs",calibrate=True,stamp="done"):
 folder=Path(foldername)/r.key;folder.mkdir(exist_ok=True,parents=True)
 start=time.monotonic()
 f=openimg(r.ref);g=openimg(r.key)
 n_ext=len(g)-1
 print('begin',r.key,r.ref,n_ext,time.asctime(),flush=True)
 if tests:
    ai,ar=[pd.read_csv('seeds/'+k+'.csv') for k in [r.key,r.ref]]
 stats=[];raws=[];synt=[];injs=[];issues=[]
 for n in range(1,n_ext+1):
    try:
        rec=diff(f,g,n,calibrate=calibrate)
        a=addshape(rec)
        s=rec[-1];s['n']=len(a)
        if len(a):
            a['hdu']=n;s['good']=sum(a.good&(a.fsn>5))
            raws.append(a)
        stats.append(s)
        del rec
        if tests:
            rec=diff(f,g,n,fake=ai,ref_fake=ar,calibrate=calibrate)
            b=addshape(rec)
            z=recovery(ai,rec[3],b);z['hdu']=n
            injs.append(z)
            if len(b):
                b=b[b.good&(b.fsn>0)].copy()
                b['hdu']=n
                synt.append(b)
            del rec
        if n%8==0:print('complete',n,'time',round(time.monotonic()-start,2),'err',s['err'],'good',s.get('good'),flush=True)
    except Exception as exc:
        print('chip problem',n,repr(exc)[:300],flush=True)
        issues.append([n,traceback.format_exc()])
        if len(issues)>5:raise
 f.close();g.close()
 assert len(stats)>=n_ext-5
 z=pd.DataFrame(stats)
 z.to_csv(folder/'chip.csv',index=False)
 pd.DataFrame(issues,columns=['hdu','exception']).to_csv(folder/'omitted.csv',index=False)
 for nm,v in [('raw',raws),('plant',synt),('restore',injs)]:
    if v:
        t=shrink(pd.concat(v,ignore_index=True))
        t.to_parquet(folder/(nm+'.parquet'),compression='zstd',index=False)
 print('done',r.key,'time',round(time.monotonic()-start,2),len(z),'good',z.good.sum(),'err',z.err.median(),'depth',z.depth.median(),flush=True)
 Path(stamp).mkdir(exist_ok=True,parents=True)
 (Path(stamp)/r.key).write_text(r.md5sum)
