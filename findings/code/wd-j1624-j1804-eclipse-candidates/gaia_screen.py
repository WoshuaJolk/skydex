"""Recompute the Gaia first pass and shifted-colour controls from numerical AIP TABLEDATA."""
from pathlib import Path
import csv,io,re,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd

GROUPS=['lc_g18','lc_short']+['rest_'+s for s in 'abcdef']
COLS='source_id transit_id g_obs_time g_n_obs g_flux g_flux_error bp_flux bp_flux_error rp_flux rp_flux_error'.split()

def convert(job):
    path,cache=job
    out=cache/(path.parent.name+'_'+path.stem+'.parquet')
    if out.exists(): return out
    raw=path.read_bytes()
    head,data=raw.split(b'<TABLEDATA>',1)
    assert b'</VOTABLE>' in data[-500:] and b'OVERFLOW' not in data[-500:]
    fields=re.findall(r'<FIELD name="([^"]+)"',head.decode())
    body=data.split(b'</TABLEDATA>')[0].strip()
    assert body.startswith(b'<TR><TD>') and body.endswith(b'</TD></TR>')
    buf=body[8:-10].replace(b'</TD></TR><TR><TD>',b'\n').replace(b'</TD><TD>',b',')
    assert b'<' not in buf and b'>' not in buf
    d=pd.read_csv(io.BytesIO(buf),names=fields,usecols=COLS,
                  dtype={k:'float32' for k in COLS if 'flux' in k},float_precision='round_trip')
    assert len(d)==body.count(b'<TR>')
    d.to_parquet(out,index=False)
    return out

def fold(paths):
    v=pd.concat([pd.read_parquet(p) for p in paths],ignore_index=True)
    v=v.drop_duplicates(['source_id','transit_id'])
    nall=v.source_id.unique()
    v=v[np.isfinite(v.g_flux)&(v.g_flux>0)&np.isfinite(v.g_obs_time)&(v.g_n_obs>=5)].copy()
    for band in ['g','bp','rp']:
        m=v.groupby('source_id')[band+'_flux'].transform('median')
        v[band]=v[band+'_flux']/m
        v[band+'e']=v[band+'_flux_error']/m.abs()
    bins=np.floor(v.g_obs_time*4).astype(int)
    quiet=1.4826*(v.g-1).abs().groupby(v.source_id).transform('median')<.03
    q=(v.g[quiet]<.95).groupby(bins[quiet]).agg(['sum','size'])
    bad=q[(q['sum']>=4)&(q['sum']/q['size']>max(.06,5*q['sum'].sum()/q['size'].sum()))]
    v=v.loc[~bins.isin(bad.index),['source_id','transit_id','g_obs_time','g','ge','bp','bpe','rp','rpe']]
    v=v[v.groupby('source_id').g.transform('size')>=8].sort_values(['source_id','g_obs_time'])
    mad=lambda band:1.4826*(v[band]-1).abs().groupby(v.source_id).transform('median')
    s=np.fmax(np.maximum(mad('g'),.006),v.groupby('source_id')['ge'].transform('median'))
    dip=(1-v.g>.04)&((1-v.g)/np.hypot(s,v['ge'])>5)
    v['dip']=dip
    ids=v.source_id.unique()
    v=v[v.source_id.isin(v.source_id[dip])].copy()
    for b in ['bp','rp']:
        v[b+'u']=np.hypot(v[b+'e'],np.maximum(mad(b),.01))
    return nall,ids,v,len(bad)

def trial(data,dest,overlap=False):
    v=data.sort_values(['source_id','g_obs_time']).reset_index(drop=True)
    stars,first,n=np.unique(v.source_id,return_index=True,return_counts=True)
    if overlap:
        v=data.sort_values(["batch","source_id","g_obs_time"]).reset_index(drop=True)
        lengths=v.groupby(["batch","source_id"],sort=False).size().to_numpy()
        starts=np.cumsum(lengths)-lengths
    ix=np.flatnonzero(v.dip)
    ids=np.searchsorted(stars,v.source_id.to_numpy()[ix])
    if overlap:
        groups=np.searchsorted(starts,ix,side="right")-1
        pairs=pd.MultiIndex.from_frame(v.iloc[ix][['source_id','transit_id']])
        label,unique=pd.factorize(pairs)
        source=np.searchsorted(stars,unique.get_level_values(0))
    depth=1-v.g.to_numpy()[ix]
    bands=[(1-v[b].to_numpy(),v[b+'u'].to_numpy()) for b in ['bp','rp']]
    rng=np.random.default_rng(20261224)
    records=[]
    if overlap:
        follow=pd.read_csv(Path(__file__).with_name('blind_manifest.csv'))
        targets=np.unique(follow.id)
        linked=[]
    for it in range(1000):
        if it and overlap:
            # One random fraction per star, including all overlapping versions.
            # The usable visit counts differ when the time masks differ.
            offset=1+(rng.random(len(stars))[ids]*(lengths[groups]-1)).astype(int)
            j=starts[groups]+(ix-starts[groups]+offset)%lengths[groups]
        elif it:
            shift=rng.integers(1,n)
            j=first[ids]+(ix-first[ids]+shift[ids])%n[ids]
        else: j=ix
        yes=np.zeros(len(j),bool)
        no=yes.copy()
        for d,u in bands:
            y,e=d[j],u[j]
            yes |= np.isfinite(y)&(y>.5*depth)&(y/e>2.5)
            no |= np.isfinite(y)&(y<.35*depth)&(abs(y-depth)/e>3)
        accepted=yes & ~no
        if overlap:
            count=np.bincount(source[np.unique(label[accepted])],minlength=len(stars))
        else:
            count=np.bincount(ids[accepted],minlength=len(stars))
        if overlap and it<100:
            # Additional paired control, including targets with no eligible G dips.
            selected=targets[np.isin(targets,stars[count>0])]
            linked.append((it,' '.join(map(str,selected))))
        records.append((it,int((count>0).sum()),int((count>=7).sum()),int(count.sum())))
        if it==0 and overlap:
            pd.DataFrame(dict(source_id=stars,accepted=count)).to_csv(dest/'gaia_union.csv',index=False)
        if it==0 and not overlap:
            s=pd.DataFrame(dict(source_id=stars,dips=np.bincount(ids),confirmed=count))
            s['deepest']=1-v.groupby('source_id').g.min().to_numpy()
            s.to_csv(dest/'first_pass.csv',index=False)
            v.iloc[ix][['source_id','transit_id','g_obs_time','g','ge','bp','rp']].assign(accepted=accepted).to_csv(dest/'dips.csv',index=False)
    o=pd.DataFrame(records,columns=['round','any_accepted','at_least_seven','accepted_visits'])
    o.to_csv(dest/('gaia_null.csv' if overlap else 'gaia_uniform.csv'),index=False)
    if overlap:
        pd.DataFrame(linked,columns=['round','gaia_selected_ids']).to_csv(dest/'gaia_followup.csv',index=False)
    print('Original',o.iloc[0].to_dict(),'\nShifted',o.iloc[1:].describe(),flush=True)

def main(root,dest):
    cache=dest/'parquet'
    cache.mkdir(parents=True,exist_ok=True)
    parts=[]
    allparts=[]
    unique=set()
    allids=set()
    with ProcessPoolExecutor(3) as executor:
        for group in GROUPS:
            paths=sorted((root/('dl_'+group)).glob('c*.vot'))
            if not paths: raise ValueError(group)
            tables=list(executor.map(convert,[(p,cache) for p in paths]))
            raw,ids,part,bad=fold(tables)
            print(group,len(tables),len(raw),len(ids),len(part),bad,flush=True)
            parts.append(part[~part.source_id.isin(unique)])
            allparts.append(part.assign(batch=group))
            # Archived preliminary runs comprised the second bright chunk,
            # first five bright chunks, and the first two shortlist chunks.
            pilots={'lc_g18':[tables[1:2],tables[:5]],'lc_short':[tables[:2]]}
            for pilot in pilots.get(group,[]):
                subset=fold(pilot)[2]
                allparts.append(subset.assign(batch=group+str(len(pilot))))
            allids.update(raw)
            unique.update(ids)
    print('Unique delivered, scored:',len(allids),len(unique),flush=True)
    (dest/'gaia_counts.csv').write_text('delivered,scored\n%d,%d\n'%(len(allids),len(unique)))
    trial(pd.concat(parts,ignore_index=True),dest)
    trial(pd.concat(allparts,ignore_index=True),dest,overlap=True)

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
