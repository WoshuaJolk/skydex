"""Offline checks of reduced data, rendered claims and distribution integrity."""
import sys
sys.dont_write_bytecode=True
import hashlib,json,re,zipfile
from PIL import Image
from claims import *
count=0
def check(value,label):
    global count
    if not value:raise ValueError(label)
    count+=1

source=(root/'skydex_entry').is_dir()
code=root.name==ID and root.parent.name=='code'
asset=root.parents[1]/'assets'/ID if code else root
manifest=json.loads((root/'hashes.json').read_text())
email=re.compile(rb'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}')
private=re.compile(rb'(?i)(?:(?<![a-z])[a-z]:[\\/]|/(?:home|users|private|tmp)/|-----BEGIN [A-Z ]*PRIVATE KEY)')
stale=re.compile(rb'(?i)\b(?:TO' + rb'DO|TB' + rb'D|stag' + rb'ing|dra' + rb'ft)\b')
for name,digest in manifest.items():
    path=(asset if name.endswith('.webp') else root)/name
    data=path.read_bytes()
    check(hashlib.sha256(data).hexdigest()==digest,name)
    check(not email.search(data),name)
    if path.suffix in ('.webp','.png'):
        with Image.open(path) as im:
            im.load()
            check(im.width>=1000 and (path.suffix!='.webp' or len(data)<=150000),name)
    else:
        data.decode('utf-8')
        check(b'\r' not in data and not private.search(data) and not stale.search(data),name)
        flat=re.sub(rb'[^a-z0-9]',b'',data.lower())
        check(all(bytes.fromhex(h) not in flat for h in ('676d61696c','617374726f6d6f79')),name)
        check(not re.search(rb'(?i)\btic[ _-]*(?!309149950(?!\d))\d{6,}',data),name)
check({p.name for p in root.iterdir() if p.is_file()}=={n for n in manifest if not (code and n.endswith('.webp'))}|{'hashes.json'}|({'zenodo_309149950.zip'} if source else set()),'inventory')
for path in root.rglob('*'):
    if path.is_file() and path.suffix not in ('.zip','.png','.webp','.pyc'):
        raw=path.read_bytes()
        check(not raw.startswith(b'\xef\xbb\xbf'),f'UTF-8 BOM in {path}')
        check(b'\r' not in raw,path)
old=json.loads((root/'results.json').read_text())
for name,content in documents(old).items():
    check(content==(root/name).read_text(encoding='utf-8'),name)
md=(root/'summary.md').read_text(encoding='utf-8')
_,header,body=md.split('---\n',2)
meta=yaml.safe_load(header)
check(len(body.split())<=900 and len(meta['short_description'])<=120,'length')
check(meta['status']=='candidate' and meta['id']==ID,'classification')
check(all(f'assets/{ID}/{fig}.webp)' in body for fig in ('transit','checks','field')),'all three figures in body')
for doc in ('summary.md','notes.md','metadata.json','README.md'):
    txt=(root/doc).read_text(encoding='utf-8')
    check('NOT statistically validated' in txt and 'TESSCut' in txt,f'disclosures in {doc}')
if code or source:
    F=root.parents[1] if code else root/'skydex_entry/findings'
    check((F/(ID+'.md')).read_text(encoding='utf-8')==md,'entry')
if source:
    with zipfile.ZipFile(root/'zenodo_309149950.zip') as z:
        check(sorted(z.namelist())==sorted(p.name for p in (root/'zenodo').iterdir()),'archive inventory')
        for n in z.namelist():
            check(Path(n).name==n and z.read(n)==(root/'zenodo'/n).read_bytes() and (n=='hashes.json' or z.read(n)==(root/n).read_bytes()),n)
    for path in (F/'code'/ID).iterdir():
        if path.is_file() and path.name!='hashes.json':check(path.read_bytes()==(root/path.name).read_bytes(),path)
    for path in (F/'assets'/ID).iterdir():check(path.read_bytes()==(root/path.name).read_bytes(),path)
wide=E['apertures']['2.8']['drop_s95_anomaly']
check(round(wide['excluded_btjd'],3)==Q['CUT_unseen_events'][-1]['btjd']==3901.308,'S95 exclusion')
check((wide['ppm'],wide['err'],wide['ntr'])==(1219,107,15),'2.8 pixel aperture without S95 anomaly')
check('1,219 ± 107 ppm without the anomalous event' in (root/'notes.md').read_text(encoding='utf8'),'2.8 pixel notes')
A=load()
r,_=solve(A)
for sol,ref in [(r,old),(r['clean'],old['clean'])]:
    for key,tol in dict(p=1e-7,t0=1e-5,k=1e-4,b=.001,dur=.001,errors=.01,cov=.2,costs=.01,chi=.001,prob=.0001).items():
        check(np.allclose(sol[key],ref[key],atol=tol,rtol=0),key)
    check(len(sol['costs'])==5,'starts')
check(np.isclose(r['k_clean'],old['k_clean'],atol=1e-4,rtol=0),'second radius')
for key in ('checks','secondary','qlp'):check(r[key]==old[key],key)
for key,tol in [('points',.1),('events',.001),('rv',1e-6)]:
    check(np.allclose(r[key],old[key],atol=tol,rtol=0),key)
for name,content in documents(r).items():
    if name in ('results.json','forecast.csv'):continue
    if name=='summary.md':content=documents(dict(r,points=old['points']))[name]
    check(content==(root/name).read_text(encoding='utf8'),name+' rendered values')
for doc in ('summary.md','notes.md','metadata.json','README.md'):
    txt=(root/doc).read_text(encoding='utf8')
    for value in ('Strong Planet Candidate — NOT statistically validated','FPP = 0.0397','NFPP = 0.0254','FPP < 0.015','NFPP < 0.001','QLP','TESSCut','5 capable Gaia neighbors within 30″','High-resolution transit imaging','42 quiet Gaia DR4 RV epochs','0.50 ± 0.41 km/s','DR4 RUWE = 0.99','3901.308','4,579 ± 476','1,317 ± 80','1,210 ± 81','14.9σ','3.2σ','(-1.4″, +0.5″) = 1.7σ','3.34 ±','3.31 ±','Marc Faschian'):
        check(value in txt,doc+' '+value)
for s in E['hunt']:check(r['checks'][str(s)]==Q['hunt'][str(s)],s)
for s in E['unseen']:
    check(r['checks'][str(s)]==Q['CUT'][str(s)] and r['qlp'][str(s)]==Q['QLP'][str(s)],s)
for key,val in dict(odd=Q['odd'],even=Q['even'],pixels=Q['CUT_unseen'],qlp=Q['QLP_unseen'],clean=E['apertures']['2.0']['drop_best'],event={k:v for k,v in Q['CUT_unseen_events'][-1].items() if k!='btjd'}).items():
    check(r['checks'][key]==val,key)
H=np.hstack([A[s] for s in E['hunt']])
j=abs((H[0]-T)%P-P/2)<d/2
check(round(np.average(H[1,j],weights=H[2,j]))==r['secondary']['half_ppm'],'exact secondary')
check(len(neighbors())==5 and len(A)==18 and len(r['qlp'])==9,'coverage')
check(all(pd.read_csv(root/'rv.csv').rv_validity_flag),'valid epochs')
if source:
    check(not list((root/'skydex_entry').rglob('*.npy')),'forbidden file')
    for folder in (F/'code'/ID,root/'zenodo'):
        m=json.loads((folder/'hashes.json').read_text())
        check(all(manifest[n]==h for n,h in m.items()),'copy manifest')
        check(all((folder/n).read_bytes()==(root/n).read_bytes() for n in m if not (folder!=root/'zenodo' and n.endswith('.webp'))),'copy bytes')
check(D3['source_id']==G['source_id'],'Gaia crossmatch')
for run in E['tric']['runs']:
    check(np.isclose(sum(w for k,w in run['scen'].items() if k.startswith('neighbor')),run['NFPP']),'NFPP')
    check(np.isclose(sum(run['scen'].values()),1),'probability normalization')
    check(np.isclose(1-sum(v for k,v in run['scen'].items() if k.split('|')[1] in ('TP','PTP','DTP')),run['FPP']),'FPP')
for key in ('FPP','NFPP'):
    check(np.isclose(np.mean([x[key] for x in E['tric']['runs']]),E['tric'][key]),key)
check(.015<E['tric']['FPP']<.5 and E['tric']['NFPP']>.001,'candidate')
cycles,times,sigma=np.array(old['events']).T
check(np.all(np.diff(cycles)==1) and 2461406.5<=times[0]<2461406.5+r['p'] and 2461771.5-r['p']<=times[-1]<2461771.5,'2027')
check(np.max(abs(times-2457000-r['t0']-cycles*r['p']))<.00001,'forecast')
check(np.allclose(sigma,np.sqrt(np.polyval([r['cov'][1][1],2*r['cov'][0][1],r['cov'][0][0]],cycles*.00144)),atol=.001),'timing errors')
print('PASS',count,'checks |',len(body.split()),'words |',len(meta['short_description']),'characters')

