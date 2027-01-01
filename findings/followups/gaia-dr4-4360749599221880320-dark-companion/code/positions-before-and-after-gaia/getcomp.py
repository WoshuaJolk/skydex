"""Gaia epoch astrometry of comparison stars within 6 arcmin, like magnitude and colour: three bulk requests"""
import requests,time,os,io,zipfile;from tie import *
C=controls();q=g.loc[C];q=q.assign(sep=np.hypot((q.ra-RA0)*cd,q.dec-DE0)*60).sort_values('sep');ids=list(q.index[:60]);print(len(C),'controls; using',len(ids),'within',q.sep.iloc[len(ids)-1].round(2),'arcmin');T=[]
for i in range(0,60,20):
    t=time.time();r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID=','.join(f'Gaia DR4 {k}' for k in ids[i:i+20]),RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_GAIA',FORMAT='csv'),timeout=170);print(r.status_code,len(r.content),r.headers.get('Content-Type'),r.headers.get('Content-Disposition'),round(time.time()-t))
    if r.status_code in(429,503):break
    if r.content[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(r.content));print(z.namelist()[:3],len(z.namelist()));T+=[z.read(n).decode() for n in z.namelist() if n.endswith('.csv') and '/' not in n.replace('\\','/').strip('/')[:0]+'']
    else:T.append(r.text)
    time.sleep(1)
h=T[0].split('\n')[0];open('comp_epochs_raw.csv','w').write(h+'\n'+''.join(x.split('\n',1)[1] if x.split('\n',1)[1].endswith('\n') else x.split('\n',1)[1]+'\n' for x in T));print(len(T),'tables')
