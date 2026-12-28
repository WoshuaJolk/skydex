import subprocess,re,yaml,pandas as pd
R='../repo'
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
fu={l.split('/')[2] for l in g('ls-tree','-r','--name-only','origin/main','findings/followups/').split() if l.endswith('.md')}
o=[]
for p in g('grep','-l','dhillonv10','origin/main','--','findings/tic-*.md').split():
    p=p.split(':')[1];k=p[9:-3]
    if '/' in k:continue
    t=g('show','origin/main:'+p);d=yaml.safe_load(t.split('\n---')[0].strip('-\n'))
    if 'dhillonv10' not in str(d.get('discoverer')):continue
    i=re.search(r'Gaia DR[34] (\d{17,19})',t);P=re.search(r'\| Period \|\s*([\d.]+)',t);T=re.search(r'Mid-transit[^|]*\|\s*([\d.]+)',t);pt=[r['value'] for r in d.get('summary_rows',[]) if r['label']=='period']
    m=[str(r.get('value'))+' ; '+str(r.get('dim')) for r in d.get('summary_rows',[]) if r['label']=='mass']
    o.append(dict(name=k,fu=k in fu,id=i and i[1],P=P and float(P[1]) or pt,T0=T and T[1],mass=(m or [''])[0][:230],claim=str(d['claim'])[:110]))
x=pd.DataFrame(o);x.to_csv('dh.csv',index=False);pd.set_option('display.width',400,'display.max_colwidth',240);print(x.to_string())
