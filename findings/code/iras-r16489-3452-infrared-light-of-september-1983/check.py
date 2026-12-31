"""Counts the exam's marks and the result of the opening again from the tables beside it.   python3 check.py   (plain Python 3, no extra modules)
The rule is written anew from the plan's words; it shares no line with the program that made the search."""
import csv,os
from math import sqrt
from datetime import datetime as D,timedelta as T
H=os.path.dirname(os.path.abspath(__file__))+'/'; P=list(csv.DictReader(open(H+'places.csv'))); X={}
for r in csv.DictReader(open(H+'crossings.csv')):
    t=D.fromisoformat(r['utc']) if not r['utc'].startswith('visit') else D(1983,1,1)+T(days=30*int(r['utc'][6:])+float(r['days_since_first']))
    X.setdefault(r['place'],[]).append(dict(t=t,x=abs(float(r['offset_arcmin'])),l=float(r['light_jy'])-float(r['todays_stars_jy']),n=float(r['noise_jy']),s=float(r['todays_stars_jy']),z=float(r['miss_along_arcsec']) if r['miss_along_arcsec'] and r['point_fitted']=='1' else None,h=float(r['summed_light_jy'] or 'nan')))
mid=lambda v:(sorted(v)[(len(v)-1)//2]+sorted(v)[len(v)//2])/2
def look(v,F):
    k=len(v); m=sum(c['l'] for c in v)/k; e=sqrt(sum(c['n']**2 for c in v))/k
    if k>2: e=max(e,sqrt(sum((c['l']-m)**2 for c in v)/(k-1)/k))
    s=[c for c in v if c['l']>=F/2 and c['l']>=(3.5 if F<.8 else 2.5)*c['n']]; z=[c['z'] for c in s if c['z'] is not None]
    long=bool(s) and max(c['t'] for c in s)-min(c['t'] for c in s)>=T(hours=1.5)
    return dict(k=k,m=m,e=e,s=len(s),z=z,star=max([c['s'] for c in s],default=0),holes=sum(not c['h']>=-F/2 for c in v),bright=long and 2*len(s)>=k and m>=.6*F and m>=3*e and (not z or abs(mid(z))<=30))
def visits(n,F):
    V=[]
    for c in sorted(X[n],key=lambda c:c['t']): V[-1].append(c) if V and c['t']-V[-1][-1]['t']<T(days=3) else V.append([c])
    return [dict(look(v,F),a=v[0]['t'],b=v[-1]['t'],inner=[c for c in v if c['x']<=1.7],raw=v) for v in V]
def word(V,F,when=None):
    B=[v for v in V if v['bright']]
    if when and B and not any(v['a']-T(days=3)<=when<=v['b']+T(days=3) for v in B): return 'another visit'
    if not B: return 'not seen twice'
    t=max(B,key=lambda v:v['m']); d=0
    for v in V:
        if v['k']<2 or v['s']>v['k']//4 or v['m']>.4*t['m'] or t['m']-v['m']<3*sqrt(t['e']**2+v['e']**2) or len(v['inner'])<2: continue
        q=look(v['inner'],F); d+=q['s']<=q['k']//4 and q['holes']<=q['k']//4 and q['m']+2*q['e']<=t['m']/2
    z=[q for v in B for q in v['z']]
    return 'no change' if not d else 'moved' if z and max(z)-min(z)>45 else "can't tell" if any(v['star']>.3*F for v in B) else 'changed'
ch=[]; br=set(); found={}; bad=[]
for p in P:
    n,F=p['place'],float(p['listed_jy']); w=D.fromisoformat(p['bright_visit_in_list']) if p['bright_visit_in_list'] else None
    for G in ([F,1.,1.5] if p['kind']=='false signal' else [F]):
        V=visits(n,G); a=word(V,G,w)
        if p['kind']=='opening': found.setdefault(a,[]).append(p['iras_name'] or 'the light')
        elif a=='changed' and n not in ch: ch.append(n)
        if p['kind']=='false signal': br|={(n,v['a'].strftime('%d %b')) for v in V if v['bright']}
        if G==F and a!=p['word'].split(' (')[0]: bad.append((n,a,p['word']))
print('exam: %d of 45 places called changed (1 allowed)'%len(ch),*ch); print('exam: %d bright visits at the 20 false signals (1 allowed)'%len(br),*sorted(br))
print('opening, %d places:'%sum(map(len,found.values())),{k:len(v) for k,v in found.items()}); print('changed:',', '.join(found['changed'])); print('words that differ from the table:',bad or 'none')
