from so import *
from multiprocessing import Pool
def one(i):
    f,z=Star(i).search(R[i]);o=[]
    for a,t in enumerate(T):
        b=z[a].argmax();o.append((S.apogee_id[i],S.set[i],t,z[a].max(),SH[b]*KMS,f[a,b],z[a][abs(SH)<=2].max(),f[a,48],1/(z[a]/f[a])[abs(SH)>6].mean()))
    return o
if __name__=='__main__':
    print(len(S),OK.sum())
    with Pool(8) as p:d=pd.DataFrame(sum(p.map(one,range(len(S))),[]),columns='id set type z v f z0 f0 err'.split())
    d.to_csv('peaks.csv',index=False)
    g=d.loc[d.groupby('id').z.idxmax()].sort_values('z');print(g.round(3).to_string());print(d[d.set=='target'].round(4).to_string());print(d[d.set=='control'].groupby('type')[['z','f','err','f0']].agg(['median','max']).round(4))
