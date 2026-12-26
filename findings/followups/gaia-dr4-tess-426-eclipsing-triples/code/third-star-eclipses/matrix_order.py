from gq import q
import pandas as pd,numpy as np
q("select top 6000 source_id,period,period_error,t_periastron,t_periastron_error,eccentricity,eccentricity_error,inclination,arg_periastron_error,significance,correlations from gaiadr4.nss_two_body_orbit where solution_type='Orbital' and bit_index=8191 and significance>30 and period>100 and period<900",'order.csv',wait=55)
d=pd.read_csv('order.csv');nl=d.correlations.str.count(',')+1;print(nl.value_counts().to_dict());d=d[nl==66].reset_index(drop=True);M=[]
for c in d.correlations:
    v=np.fromstring(c.strip('()'),sep=',') if len(c)<5 else np.array(c.strip('()').split(','),float);K=np.eye(12);k=0
    for j in range(1,12):
        K[:j,j]=K[j,:j]=v[k:k+j];k+=j
    M.append(K)
M=np.array(M);np.set_printoptions(precision=2,suppress=True,linewidth=170);print(len(d),'bad eig',(np.linalg.eigvalsh(M)[:,0]<-1e-3).sum())
ci=abs(np.cos(np.radians(d.inclination)));off=np.round(d.t_periastron/d.period)
for n,g in(('e<.05',d.eccentricity<.05),('e>.5',d.eccentricity>.5),('face-on',(ci>.95)&(d.eccentricity>.2)),('edge-on',(ci<.15)&(d.eccentricity>.2))):print(n,g.sum(),'\n',np.median(abs(M[g]),0)[5:,5:])
print('t_periastron range / P',np.percentile(d.t_periastron/d.period,[1,16,50,84,99]))
