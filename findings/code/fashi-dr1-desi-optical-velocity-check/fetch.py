"""Fetch public catalogues. Cache the SDSS and DESI queries in small batches."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen, Request
import pandas as pd
import time

def sdss(spec=False):
    ids=pd.read_csv("photo.csv",skiprows=[1]).OBJID_SDSS.drop_duplicates().tolist()
    folder=Path('sdsspec' if spec else 'sdss')
    folder.mkdir(exist_ok=True)
    frames=[]
    for j in range(0,len(ids),85):
        file=folder/f'{j}.csv'
        if not file.exists():
            sql=("select bestObjID,specObjID,ra,dec,z,zWarning,class from SpecObj where bestObjID in (" if spec else
                 "select objid,ra,dec,type,modelMag_r as r from PhotoObjAll where objid in (")
            q=sql+','.join(map(str,ids[j:j+85]))+")"
            url="https://skyserver.sdss.org/dr20/SkyServerWS/SearchTools/SqlSearch?"+urlencode(dict(format="csv",cmd=q))
            for n in range(4):
                try:
                    res=urlopen(url,timeout=55).read()
                    if not res.startswith(b'#Table1'):raise ValueError(res[:160])
                    file.write_bytes(res)
                    break
                except Exception as e:
                    print(j,e,flush=True)
                    if n==3: raise
                    time.sleep(2+n)
        frames.append(pd.read_csv(file,skiprows=1))
    out=pd.concat(frames)
    assert out.specObjID.is_unique if spec else (len(ids)==len(out) and out.objid.is_unique)
    print(len(ids),len(out))
    out.to_csv(str(folder)+'.csv',index=False)

def query(rows):
    """Collect DESI DR1 zpix entries within 190 arcsec of each radio position."""
    values=','.join(f"({j},{r:.4f},{d:.4f})" for j,r,d in rows)
    sql=f"""select i.id,d.targetid,d.mean_fiber_ra,d.mean_fiber_dec,d.z,d.zerr,d.zwarn,d.deltachi2,d.spectype,d.survey,d.program,d.healpix
from (values {values}) i(id,r,b) join desi_dr1.zpix d on
q3c_join(cast(i.r as double precision),cast(i.b as double precision),d.mean_fiber_ra,d.mean_fiber_dec,0.052777778)"""
    url='https://datalab.noirlab.edu/query/query?'+urlencode({'sql':sql.replace('\n',' '),'ofmt':'csv','async':'False','out':'None','drop':'False'})
    # Public Data Lab anonymous access identifier. No login required.
    req=Request(url,headers={'X-DL-AuthToken':'anonymous.0.0.anon_access'})
    b=urlopen(req,timeout=125).read()
    if not b.startswith(b'id,targetid,'): raise ValueError(b[:180])
    return b

def desi():
    p=pd.read_csv('photo.csv',skiprows=[1])
    r=pd.read_csv('hi.csv',skiprows=[1],low_memory=False)
    x=p[['ID_FASHI']].merge(r[['ID_FASHI','ra','dec']],on='ID_FASHI',validate='1:1')
    rows=list(x[["ra","dec"]].itertuples(index=True,name=None))
    folder=Path('cones')
    folder.mkdir(exist_ok=True)
    def block(i):
        f=folder/f'{i}.csv'
        for attempt in range(4):
            if f.exists():break
            try:
                data=query(rows[i:i+155])
                f.write_bytes(data)
            except Exception as e:
                print('batch',i,repr(e),flush=True)
                if attempt==3:raise
                time.sleep(3*(1+attempt))
        return pd.read_csv(f)
    with ThreadPoolExecutor(2) as pool:
        frames=list(pool.map(block,range(0,len(rows),155)))
    out=pd.concat(frames)
    out['ID_FASHI']=out.id.map(x.ID_FASHI)
    print(len(out),out.ID_FASHI.nunique(),flush=True)
    out.to_csv('cones.csv',index=False)

if __name__=='__main__':
    import shutil
    sources={
    "hi.csv": "https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv",
    "photo.csv": "https://zcp521.github.io/img/Table6-The_identified_optical_counterparts_from_the_SDSS_photometric_catalog.csv",
    "dr2_full.csv": "https://nadc.china-vo.org/res/file_upload/download?id=1538184",
    "alf.csv": "https://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv"
}
    for name,url in sources.items():
        if Path(name).exists():continue
        print("Getting",name,flush=True)
        path=Path(name+".part")
        with urlopen(url,timeout=300) as f, path.open("wb") as sink:
            shutil.copyfileobj(f,sink)
        path.rename(name)
    sdss()
    sdss(spec=True)
    desi()
