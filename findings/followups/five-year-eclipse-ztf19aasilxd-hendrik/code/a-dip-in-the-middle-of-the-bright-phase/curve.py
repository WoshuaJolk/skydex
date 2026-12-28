"""Light of the star alone, night by night (neighbour B removed), 1 = normal"""
import json,numpy as np,pandas as pd
O=json.load(open('two.json'))+json.load(open('two_all.json'));R=[];seen=set()
for b,fb in(('zr',.0547),('zg',.02),('zi',.057)):
    o=[x for x in O if x['b']==b and x['fw']<4.5];o=[x for x in o if not ((k:=(b,round(x['mjd'],4))) in seen or seen.add(k))]
    ids=[k for k in {k for x in o for k in x['ref']} if sum(k in x['ref'] for x in o)>.6*len(o)];med={k:np.median([x['ref'][k] for x in o if k in x['ref']]) for k in ids}
    for x in o:v=[x['ref'][k]/med[k] for k in ids if k in x['ref']];x['s']=np.median(v)
    q=lambda x:x['mjd']<58480 or x['mjd']>60460
    N=np.median([x['one']/x['s'] for x in o if q(x)]);cs={}
    C={}
    for x in o:
        for k,(u,v) in x['ctl'].items():C.setdefault(k,[]).append((x['mjd'],(u+v)/x['s']/N))
    c=[k for k in C if len(C[k])>.6*len(o)];cm={k:np.median([a[1] for a in C[k]]) for k in c}
    for x in o:
        d=[(sum(x['ctl'][k])/x['s']/N-cm[k]) for k in c if k in x['ctl'] and cm[k]<1.1];e=1.48*np.median(np.abs(d));R.append((b,x['mjd'],x['one']/x['s']/N/(1)-fb,e,x['fw']))
R=pd.DataFrame(R,columns='band mjd light err seeing'.split());
for b in R.band.unique():
    k=(R.band==b);n=R[k&((R.mjd<58480)|(R.mjd>60460))].light.median();R.loc[k,'light']/=n;R.loc[k,'err']/=n
R=R.sort_values('mjd');R['date']=pd.to_datetime(R.mjd+2400000.5,unit='D',origin='julian').dt.strftime('%Y-%m-%d');R.round(3).to_csv('curve.csv',index=False)
r=R[R.band=='zr'];print(len(R),R.groupby('band').size().to_dict(),'typical error',r.err.median().round(3))
print('nights in the bright middle and around it');print(R[R.mjd.between(59430,59515)].round(3).to_string(index=False))
print('rise');print(R[R.mjd.between(60195,60450)].round(3).to_string(index=False))
r=r.assign(k=(r.mjd//30*30));print(r.groupby('k').light.agg(['median','size','std']).round(3).to_string())
for n,a,b in(('dark 2020-Aug 2021',58900,59459),('dark Oct 2021-Sep 2023',59500,60210)):
    q=r[r.mjd.between(a,b)];w=1/(q.err**2+.03**2);print(n,len(q),'mean %.3f +- %.3f, scatter %.3f, chi2 of constant %.0f'%((q.light*w).sum()/w.sum(),w.sum()**-.5,q.light.std(),(w*(q.light-(q.light*w).sum()/w.sum())**2).sum()));print('   ',q.sort_values('light').tail(5)[['date','light','err']].values.tolist())
