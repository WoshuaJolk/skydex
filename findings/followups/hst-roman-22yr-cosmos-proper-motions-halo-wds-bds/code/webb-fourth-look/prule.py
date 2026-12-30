"""prule.py MODE: verdict per star from out/place-MODE.json.
on its way: in at least one filter a Webb source within 0.06 arcsec of the expected place, and in no filter one within 0.10 of the old place.
old star still there: in at least one filter a source within 0.10 of the old place. stands at Roman's place: the old place is empty, but the source lies more than 1.09 times as far along the motion as a real star would. neither: the rest. no picture: no Webb picture or no Hubble source within 0.35."""
import json,sys
import numpy as np
from collections import Counter
NEW,OLD,STAND=.06,.10,1.09
def verdict(s):
    w=s['w']
    if s['hub'] is None or not w: return 'no picture'
    if any(x['old'] is not None and x['old']<OLD for x in w): return 'old star still there'
    g=along(s)
    if g and g[0]>STAND: return "stands at Roman's place"
    return 'on its way' if any(x['new'] is not None and x['new']<NEW for x in w) else 'neither'
def along(s):
    "how far along the listed motion is the source? 1 = where a real star stands in Webb's year, tR-tA over tW-tA (about 1.14) = where Roman saw it"
    g=[]; 
    for x in s['w']:
        if x['new'] is not None and x['new']<.15: dt=x['t']-s['tA']; L=np.array([s['pmra'],s['pmde']]); g.append((float(np.dot(x['at'],L)/(L@L)/dt),(s['tR']-s['tA'])/dt))
    return tuple(np.mean(g,0)) if g else None
def tell(n,S):
    V=[verdict(s) for s in S]; c=Counter(V); k=len(S)-c['no picture']; print(f"{n}: {len(S)} stars, {k} with pictures:",{v:(c[v],round(100*c[v]/max(k,1),1)) for v in('on its way','old star still there',"stands at Roman's place",'neither')})
    return V
if __name__=='__main__':
    m=sys.argv[1]; S=json.load(open(f'out/place-{m}.json')); V=tell(m,S)
    if m.startswith('still') or m.startswith(('close','twin')):
        for a,b in((.25,.45),(.45,.65),(.65,1),(1,2.5)): tell(f'  jump {a} to {b}',[s for s in S if a<=np.hypot(s['pmra'],s['pmde'])*22.49/1000<b])
    if m in('practice','exam','rough','rough2'):
        for a,b in((17,21),(21,23),(23,27)): tell(f'  F814W {a} to {b}',[s for s in S if a<=s['i']<b])
        G=np.array([along(s) for s in S if along(s)]); print('  along the motion: middle %.3f, scatter %.3f; Roman place would be %.3f'%(np.median(G[:,0]),1.4826*np.median(abs(G[:,0]-np.median(G[:,0]))),np.median(G[:,1])))
    if m.startswith('empty'):
        for a,b in((.25,.35),(.35,.45),(.45,.7),(.7,3)): tell(f'  jump {a} to {b}',[s for s in S if a<=np.hypot(s['pmra'],s['pmde'])*22.49/1000<b])
    if m=='jordan':
        S=[s for s in S if np.hypot(s['pmra'],s['pmde'])*22.49/1000>=.25]; tell('all with a jump of 0.25 or more',S)
        for p in('new_to_skydex','prior_pmcao_bulk_only','prior_pmcao_candidate','prior_pmcao_unverified','prior_pmcao_known_object','prior_other_skydex'): tell(p,[s for s in S if s['prov']==p])
        for c in('HALO_WD','COLD_BD','HALO_SUBDWARF','DISK_STAR'): tell('new, '+c,[s for s in S if s['prov']=='new_to_skydex' and s['cls']==c])
        tell('new, not in Gaia',[s for s in S if s['prov']=='new_to_skydex' and s['gaia']!='True']); import csv
        with open('jordan.csv','w',newline='') as h:
            c=csv.writer(h); c.writerow('hst_number_rom_id ra_2004 dec_2004 class provenance in_gaia jump_arcsec f814w verdict pictures new_arcsec old_arcsec along webb_mag'.split())
            for s in S:
                w=s['w']; g=along(s); m=lambda k:min((x[k] for x in w if x[k] is not None),default=''); c.writerow([s['name'],round(s['ra'],6),round(s['de'],6),s['cls'],s['prov'],s['gaia'],round(float(np.hypot(s['pmra'],s['pmde']))*22.49/1000,3),s['i'],verdict(s),len(w),m('new'),m('old'),round(g[0],3) if g else '',' '.join(f"{x['f']}:{x['mag']:.2f}" for x in w if x['mag'] is not None)])
