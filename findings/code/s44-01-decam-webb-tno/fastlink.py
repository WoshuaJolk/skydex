from link import *
from refine import proposals,OrbitFit,cols
import os
def prod(field,table='raw',mode='base',sign=1):
 v=pd.read_csv(os.environ.get('SOUTH_CHOICES','choices.csv'))
 a=v[(v.name=='DEFSuS_'+field)&(v.seq>0)&v.key.map(lambda k:(Path(os.environ.get('SOUTH_DONE','done'),k).exists() or Path('done',k).exists()))].sort_values('mjd').reset_index(drop=True)
 rawmode='base' if mode.startswith('flux') else mode
 d,t=load(a,table,rawmode,table=='plant')
 if mode.startswith('flux'):
    d=d[d.sharper<float(mode[4:])].reset_index(drop=True)
 root=Path(os.environ.get('SOUTH_LINKS','links'))/(field+'-'+table+'-'+mode+'-'+str(len(a)));root.mkdir(parents=True,exist_ok=True)
 print(root,len(d),d.groupby('ep').size().to_dict(),flush=True)
 d.to_parquet(root/'input.parquet',index=False);a.to_csv(root/'visits.csv',index=False)
 for k in [1,-1] if sign==0 else [sign]:
    p=root/('tri%d.parquet'%k)
    before=time.monotonic()
    if not p.exists():
        q=triplets(d,t,sign=k)
        q.to_parquet(p,index=False,compression='zstd')
    else:q=pd.read_parquet(p)
    print(k,'triples',len(q),'elapsed',round(time.monotonic()-before,1),flush=True)
    counts=q[['i','j','k']].apply(lambda z:d.ep.values[z]).value_counts()
    print(counts.head(4).to_string(),flush=True)
    # Compute the graph links, collecting four-epoch combinations separately.
    from quadlinks import form
    pc=form(d,q)
    print('proposals',len(pc),'elapsed',round(time.monotonic()-before,1),flush=True)
    np.save(root/('quad%d.npy'%k),pc)
    del q,pc
if __name__=='__main__':prod(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]))
