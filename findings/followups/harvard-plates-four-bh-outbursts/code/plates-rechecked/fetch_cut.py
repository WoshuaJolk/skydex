"""Download DASCH cutouts, one request at a time, into one zip per field (resumable)."""
import sys,time,json,zipfile,base64,os
import pandas as pd,numpy as np,requests
ROOT=os.environ.get('PLATE_DIR','cutouts')+'/'; os.makedirs(ROOT,exist_ok=True)
POS={'QZVul':(300.70634,25.23629),'J0637':(99.09829,-42.86781),'GUMus':(171.61082,-68.67580),'MMVel':(153.40143,-45.07531)}
from ev import EV
def rows(k,lim):
    e=pd.read_csv(f'tables/exps_{k}.csv'); e=e[e.wcssource=='imwcs'].copy(); L=np.fmax(e.limMagApass,e.limMagAtlas).fillna(0)
    a,b=EV[k]; w=(e.expdate>=a)&(e.expdate<=b); e['pr']=np.where(w&(L>11),0,1); e['L']=L
    deep=e[(L>lim)&~(w&(L>11))]
    if len(deep)>160: deep=deep.sample(160,random_state=1)   # random, so no date is favoured
    return pd.concat([e[w&(L>11)].sort_values('L',ascending=False),deep])
def go(k,lim,tmax):
    S=requests.Session(); z=zipfile.ZipFile(ROOT+k+'.zip','a'); have=set(z.namelist()); t0=time.time(); n=0; bad=0
    for r in rows(k,lim).itertuples():
        nm=f'{r.series}{int(r.platenum):05d}_{int(r.solnum)}.fits.gz'
        if nm in have: continue
        if time.time()-t0>tmax: break
        t=time.time(); ok=False
        for q in range(3):
            try:
                x=S.post('https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout',json=dict(plate_id=nm[:-10],solution_number=int(r.solnum),center_ra_deg=POS[k][0],center_dec_deg=POS[k][1]),headers={'User-Agent':'daschlab','Accept':'application/json'},timeout=60)
                if x.status_code in(429,503): time.sleep(60*(2**q)); continue
                j=x.json()
                if isinstance(j,str): z.writestr(nm,base64.b64decode(j)); have.add(nm); ok=True
                else: print(nm,str(j)[:150],flush=True)
                break
            except Exception as ex: time.sleep(5)
        n+=ok; bad+=(not ok); time.sleep(max(0,1.0-(time.time()-t)))
    z.close(); print(k,'got',n,'bad',bad,'have',len(have),'sec',round(time.time()-t0),'MB',os.path.getsize(ROOT+k+'.zip')>>20,flush=True)
if __name__=='__main__':
    for a in sys.argv[2:]:
        k,l=a.split(':'); go(k,float(l),float(sys.argv[1]))
