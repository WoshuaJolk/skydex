"""nights.py <folder with the two HATPI files 61024636_subtracted_20230225.npz and _20240225.npz, made from the public light curves at hatpi.org> : separately written check of the HATPI dip of TIC 61024636 on 10 June 2023. For every night in both HATPI files the light of each camera is compared with the same camera's nights within 15 days, all cameras are averaged in 10-minute steps, and the deepest and the brightest stretch of 4 hours (at least 3 h covered) is noted. How special is the night of the dip? Writes nights.csv."""
import csv, sys
import numpy as np
B = sys.argv[1] + '/61024636_subtracted_%s.npz'; ALL = []
for light in ('TFA1','EPD1','TFA0','EPD2'):
    T,Y,C=[],[],[]
    for d in ('20230225','20240225'):
        z=np.load(B%d); y=z[light].astype(float)*1e3; ok=np.isfinite(y)&np.isin(z['FLAG'+light[-1]],(0,32,64)); T.append(z['TIME'][ok]); Y.append(y[ok]); C.append(z['GROUP'][ok].astype(int)+(0 if d<'2024' else 1000))
    T,Y,C=map(np.concatenate,(T,Y,C)); T=T+(2400000.5 if T[0]<1e5 else 0); N=np.floor(T-.17).astype(int); med={}
    for c in np.unique(C):
        for n in np.unique(N[C==c]): i=(C==c)&(N==n); med[c,n]=(np.median(Y[i]),i.sum())
    R=np.full(len(Y),np.nan)
    for (c,n),(m,k) in med.items():
        o=[v[0] for (c2,n2),v in med.items() if c2==c and 0<abs(n2-n)<=15 and v[1]>=8]
        if len(o)>=4: i=(C==c)&(N==n); R[i]=Y[i]-np.median(o)
    g=np.isfinite(R); T_,R_,N_=T[g],R[g],N[g]; L=[]
    for n in np.unique(N_):
        i=N_==n; b=np.floor(T_[i]*144).astype(int); u=np.unique(b)
        v=np.array([np.median(R_[i][b==x]) for x in u if (b==x).sum()>=2]); w=np.array([x for x in u if (b==x).sum()>=2])/144
        if len(v)<18: continue
        q=[np.mean(v[(w>=a)&(w<a+4/24)]) for a in w if ((w>=a)&(w<a+4/24)).sum()>=18]
        if q: L.append((n,max(q),min(q),v.mean(),len(v)))
    ALL += [(light, int(l[0]), round(l[1], 1), round(l[2], 1), int(l[4])) for l in L]
    L=np.array(L); o=np.argsort(-L[:,1]); s=1.4826*np.median(np.abs(L[:,1]-np.median(L[:,1]))); print(light,len(L),'nights; deepest 4 h stretch: typical %.1f, scatter %.1f mmag | five deepest nights:'%(np.median(L[:,1]),s),[(int(L[k,0]),round(L[k,1],1)) for k in o[:5]],'| five brightest:',[(int(L[k,0]),round(L[k,2],1)) for k in np.argsort(L[:,2])[:5]])
print('night of the dip = 2460105')
csv.writer(open('nights.csv', 'w', newline='')).writerows([('light', 'night_jd', 'faintest_4_hours_mmag', 'brightest_4_hours_mmag', 'ten_minute_steps')] + ALL)
