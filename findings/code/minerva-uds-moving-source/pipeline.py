from upgrade import *
import time,shutil,json,hashlib
done=Path('done');done.mkdir(exist_ok=True)
def outputs(tag):
    a=Path('runs')/tag
    return sorted(a.glob('*.csv'))+sorted(a.glob('*.parquet'))+sorted(a.glob('*.hdr'))
def mark(tag):
    assert len(outputs(tag))>=5
    Path('done',tag).write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n' for f in outputs(tag)))
def evaluate(tag):
    root=Path('runs')/tag
    z,g,w,qa,y,d=run(tag)
    start=time.monotonic();rows=[]
    for flag,x in d.groupby('rev'):
        print('refine',tag,flag,len(x),flush=True)
        u=fine(z,g,w,qa,y,x)
        u['passed']=(u.combined>=8.5)&(u.hits>=8)&(u.ntried>=9)&(u.f3>=2.)
        u['tag']=tag
        print('passed',sum(u.distinct&u.passed),round(time.monotonic()-start,2),flush=True)
        compact(u);rows.append(u)
    if rows:
        q=pd.concat(rows,ignore_index=True)
        q.to_csv(root/'fine.csv',index=False)
    else:pd.DataFrame(columns=['tag','passed']).to_csv(root/'fine.csv',index=False)
    mark(tag)
def run_many(tags):
    for tag in tags:
        if (done/tag).exists():continue
        d=groups(tag,True)
        if not d.have.all():continue
        print('start',tag,flush=True);evaluate(tag)
        print('complete',tag,flush=True)
if __name__=='__main__':run_many(sys.argv[1:])
