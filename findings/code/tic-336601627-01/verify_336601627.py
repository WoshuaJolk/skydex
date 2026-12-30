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
        data.decode('utf-8-sig')
        if name!='verify_336601627.py':
            check(not private.search(data) and not stale.search(data),name)
check({p.name for p in root.iterdir() if p.is_file()}=={n for n in manifest if not (code and n.endswith('.webp'))}|{'hashes.json'}|({'zenodo_336601627.zip'} if source else set()),'inventory')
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
    with zipfile.ZipFile(root/'zenodo_336601627.zip') as z:
        check(sorted(z.namelist())==sorted(p.name for p in (root/'zenodo').iterdir()),'archive inventory')
        for n in z.namelist():
            check(Path(n).name==n and z.read(n)==(root/'zenodo'/n).read_bytes() and (n=='hashes.json' or z.read(n)==(root/n).read_bytes()),n)
    for path in (F/'code'/ID).iterdir():
        if path.is_file() and path.name!='hashes.json':check(path.read_bytes()==(root/path.name).read_bytes(),path)
    for path in (F/'assets'/ID).iterdir():check(path.read_bytes()==(root/path.name).read_bytes(),path)
A=load()
r,_=solve(A)
tols=dict(p=1e-8,t0=1e-8,k=1e-4,k_clean=1e-4,b=1e-3,dur=1e-3,errors=1e-3,cov=1e-3,points=0.05,events=1e-4,chi=1e-3,prob=1e-3,chi_clean=1e-3,prob_clean=1e-3)
for k,tol in tols.items():
    check(np.allclose(r[k],old[k],rtol=0,atol=tol),k)
check(f"{r['k']*R*109.076:.2f}" in body and f"{r['k_clean']*R*109.076:.2f}" in body,'rendered planet radii')
check(r['checks']==old['checks'] and r['secondary']==old['secondary'] and r['s109_clean']==old['s109_clean'] and r['s109_outlier']==old['s109_outlier'],'diagnostics')
for k,v in {**Q['hunt'],'109':Q['CUT_unseen'],'odd':Q['odd'],'even':Q['even']}.items():
    check(r['checks'][k]==v,k)
check(set(A)==set(int(i['sector']) for i in E['sectors']),'coverage')
t,y,w,_,_=A[109]
dist=abs((t-T+P/2)%P-P/2)
inside=dist<d/2
outside=(dist>.75*d)&(dist<2.5*d)
check(round(y[inside].mean()-y[outside].mean())==Q['CUT_unseen']['ppm'],'independent repeat')
check(round(1/np.sqrt(w[inside].sum()))==Q['CUT_unseen']['err'],'box error')
a=np.array(E['centers'])
w=a[:,3:]**-2
mu=(w*a[:,1:3]).sum(0)/w.sum(0)
scatter=np.sum(w*(a[:,1:3]-mu)**2)
check(np.allclose(mu,E['location']['dip_EN'],atol=.12),'position')
check(np.allclose(np.sqrt(max(1,scatter/(2*len(a)-2))/w.sum(0)),E['location']['err'],atol=.12),'position scatter')
check(field().shape[0]>1 and np.min(np.linalg.norm(field()[1:,:2],axis=1))>28,'cone')
check(D3['source_id']==G['source_id'],'Gaia crossmatch')
for run in E['tric']['runs']:
    check(np.isclose(sum(run['scen'].values()),1),'probability normalization')
    check(np.isclose(1-sum(v for k,v in run['scen'].items() if k.split('|')[1] in ('TP','PTP','DTP')),run['FPP']),'FPP')
for key in ('FPP','NFPP'):
    check(np.isclose(np.mean([x[key] for x in E['tric']['runs']]),E['tric'][key]),key)
check(.015<E['tric']['FPP']<.5 and E['tric']['NFPP']<.001,'likely planet')
cycles,times,sigma=np.array(old['events']).T
check(np.all(np.diff(cycles)==1) and 2461406.5<=times[0]<2461406.5+r['p'] and 2461771.5-r['p']<=times[-1]<2461771.5,'2027')
check(np.max(abs(times-2457000-r['t0']-cycles*r['p']))<.00001,'forecast')
check(np.allclose(sigma,np.sqrt(np.polyval([r['cov'][1][1],2*r['cov'][0][1],r['cov'][0][0]],cycles*.00144)),atol=.001),'timing errors')
print('PASS',count,'checks |',len(body.split()),'words |',len(meta['short_description']),'characters')

