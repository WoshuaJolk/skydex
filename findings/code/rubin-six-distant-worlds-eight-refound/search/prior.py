import pandas as pd,pickle,re,json,requests,io
o,P=pickle.load(open('fin.pkl','rb')); R=pd.read_pickle('rec.pkl'); kn=dict(zip(R.obj,R.known))
a=pd.read_csv('anc/rubin_alert_associations.csv',comment='#',dtype={'diaSourceId':str}); t2=pd.read_csv('anc/table2_alerts.csv',comment='#'); t1=pd.read_csv('anc/table1_archival.csv',comment='#'); dc=[c for c in t2.columns if 'desig' in c.lower()][0]; A=dict(zip(a.diaSourceId,a.designation)); S2=set(t2[dc]); S1=set(t1[[c for c in t1.columns if 'desig' in c.lower()][0]])
j=json.load(open('anc/t13100.json')); links=[]
for p in j['post_stream']['posts']: links+=re.findall(r'href="([^"]+\.csv)"',p['cooked'])
print('forum tables',links); F={}
for l in links:
    l=l if l.startswith('http') else 'https://community.lsst.org'+l
    try:
        x=requests.get(l,timeout=40).text; 
        for m in re.finditer(r'(20\d\d [A-Z]{2}\d+)',x): F.setdefault(m[1],0)
        for ln in x.splitlines():
            m=re.search(r'(20\d\d [A-Z]{2}\d+)',ln)
            for d in re.findall(r'\b1[67]\d{16}\b',ln): F[d]=m[1] if m else '?'
    except Exception as e: print('no',l,e)
posts=' '.join(re.sub('<[^>]+>',' ',p['cooked']) for p in j['post_stream']['posts'])
rows=[]
for _,r in o.iterrows():
    ids=[str(int(x)) for x in P[r.lab].measurement_id]; k=kn.get(r.lab,''); rows.append((r.lab,k,r.nn,len(ids),sum(i in A for i in ids),'/'.join(sorted({A[i] for i in ids if i in A})),k in S2,k in S1,sum(i in F for i in ids),'/'.join(sorted({F[i] for i in ids if i in F})),k in F or (k!='' and k in posts)))
v=pd.DataFrame(rows,columns='obj known nights dots in_paper paper_name paper_table paper_archive in_forum forum_name on_forum'.split()); v.to_pickle('prior.pkl'); print(v.to_string(index=False))
