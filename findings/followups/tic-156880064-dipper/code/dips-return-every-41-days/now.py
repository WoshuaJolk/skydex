"""Did the dips go on in 2026? Nights on which ZTF worked here (alerts of 8 always-variable stars within 25 arcmin) against alerts of our star"""
import csv,numpy as np
D={}
for o,m,f,g,p in list(csv.reader(open('alerts.csv')))[1:]:D.setdefault(o,[]).append(dict(mjd=float(m),fid=int(f),magpsf=float(g),isdiffpos=p))
W=[o for o in D if o not in('ZTF20abewxfo','ZTF24absfvnu')]
V=set();
for f in W:
    d=D[f];V|={(int(x['mjd']),x['fid']) for x in d};print(f,len(d))
S={}
for o in('ZTF20abewxfo','ZTF24absfvnu'):
    for x in D[o]:S[(int(x['mjd']),x['fid'])]=round(x['magpsf'],2)
P,T0=41.23,60011.8
for a,b,nm in((59945,60310,2023),(60310,60676,2024),(60676,61041,2025),(61041,61420,2026)):
    w=[k for k in V if a<=k[0]<b and k[1]==2];i=[k for k in w if abs(((k[0]-T0)/P+.5)%1-.5)*P<6];s={k for k in S if a<=k[0]<b and k[1]==2};print(nm,'r nights worked',len(w),'inside the predicted dips',len(i),'with alert of our star',len([k for k in i if k in s]),'| all alerts',len(s))
print('2026 r nights inside predicted dips',sorted(k[0] for k in V if k[0]>61041 and k[1]==2 and abs(((k[0]-T0)/P+.5)%1-.5)*P<6))
print('from 14 Oct 2025 to the end of 2025: r nights worked',sorted(k[0] for k in V if 60962<=k[0]<61041 and k[1]==2),'inside',sorted(k[0] for k in V if 60962<=k[0]<61041 and k[1]==2 and abs(((k[0]-T0)/P+.5)%1-.5)*P<6))
neg=[x for f in W for x in D[f] if x['mjd']>61041 and x['fid']==2 and x['isdiffpos'] in('-1','f','0')];m=np.array([x['magpsf'] for x in neg]);print('2026 alerts in r with less light than normal, of the 8 stars: %d; fainter than 18.5: %d; faintest %.1f'%(len(m),(m>18.5).sum(),m.max()))
s=np.array([v for k,v in S.items() if k[1]==2]);print('r alerts of our star: magnitudes %.1f to %.1f'%(s.min(),s.max()))
