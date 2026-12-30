import urllib.request,urllib.parse,csv,io,numpy as np
def viz():
    u="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2bA/636/A74/rvbank&Name=HD66653&-out.max=100&-out.all"
    L=[l.rstrip('\n') for l in urllib.request.urlopen(u,timeout=60).read().decode().split('\n') if l and l[0]!='#']
    h=[x.strip() for x in L[0].split('\t')]; return [dict(zip(h,[x.strip() for x in l.split('\t')])) for l in L[3:] if 'HD66653' in l]
R=viz(); c=['BJD','DRVmlcnzp','e_DRVmlcnzp','RVdrsnzp','FWHMDRS','BIS','Contrast','dLW','CRX','Halpha','NaD1','ExpTime','SNRDRS']
w=csv.writer(open('harps.csv','w'),lineterminator='\n'); w.writerow(c); [w.writerow([r[k] for k in c]) for r in R]
a=np.array([[float(r[k] or 'nan') for k in c] for r in R]); print(len(a))
pre=a[:,0]<2457177; 
from scipy.stats import spearmanr
for nm,m in(('pre-2015',pre),):
    for k in range(4,11): x=a[m]; print(nm,c[k],'pearson %.2f'%np.corrcoef(x[:,1],x[:,k])[0,1],'spearman p %.1e'%spearmanr(x[:,1],x[:,k])[1])
