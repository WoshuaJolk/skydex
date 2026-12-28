"""How often is an ASAS-SN visit this low when no eclipse is due?"""
from held import *
v=pd.read_csv('visits.csv');v=v[v.n>=2];p=uniq(76)[0][1];P=(3929.842-3175.3143)/34;ph=((v.t-3197.511+P/2)%P-P/2);off=(abs(ph)>.6);
for a in(-.04,-.05,-.06,-.09,-.10):print(a,'%d of %d'%((v.r[off]<a).sum(),off.sum()))
k=v.r<-.08;print(v[k].round(3).to_string())
