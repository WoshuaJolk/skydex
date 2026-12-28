"""Plot points: ATO J252.7030 (Gaia per season) and TYC 3669-1329-1 (TESS blocks on the fixed prediction)"""
import ato
from ato import *
yr=lambda x:2000+(np.asarray(x)+5455)/365.25
z=z1(t,o);A=lambda d:H((t-d/1440-2900)/P,N_);A6=-6.6;c=np.linalg.lstsq(A(A6*z)/e[:,None],f/e,rcond=None)[0];s2=(((f-A(A6*z)@c)/e)**2).sum()/(len(t)-2*N_-3);D=np.arange(-20,20.1,.25);R=[]
for q in np.array_split(np.argsort(t),7):
    x=np.array([(((f[q]-(A(A6*z+d)@c)[q])/e[q])**2).sum()/s2 for d in D]);i=x.argmin();R.append((round(float(yr(t[q].mean())),2),round(float((A6*z[q]).mean()+D[i]),2),round(float(np.ptp(D[x<x.min()+1])/2+.12),2),len(q)))
d=pd.DataFrame(R,columns='year delay err passes'.split());d.to_csv('points_ato.csv',index=False);print(d.to_string());T=np.arange(-250,2000,25.);pd.DataFrame(dict(year=yr(T).round(2),delay=(A6*z1(T,o)).round(2))).to_csv('curve_ato.csv',index=False)
