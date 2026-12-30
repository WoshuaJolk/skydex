import re,json,csv
s=open(__import__('glob').glob('p/*.tex')[0]).read(); a=s.index('appendix_table_planets}',s.index('begin{appendix}')); L=re.findall(r'\n(\d+) & (\d{15,19}) & ([\d.]+) & (.+?) ?\\\\',s[a:]); print('rows in the paper appendix',len(L))
D={i:h for n,i,g,h in L}; T=json.load(open('tic.json')); C={}
for r in csv.DictReader(open('ctoi.csv')): C.setdefault(r['TIC ID'],[]).append((r['CTOI'],r['Period (days)'],r['User']))
P={}
for r in T:
    i=r['g']['source_id']; P[i]=dict(paper=D.get(i,''),ctoi=C.get(r['tic'],[]))
json.dump(P,open('prior.json','w')); print(len(P),'listed in paper as known/reported',sum(bool(v['paper']) for v in P.values()),'ctoi',sum(bool(v['ctoi']) for v in P.values()),'neither',sum(not v['paper'] and not v['ctoi'] for v in P.values())); print([v['paper'] for v in P.values() if v['paper']][:30])
