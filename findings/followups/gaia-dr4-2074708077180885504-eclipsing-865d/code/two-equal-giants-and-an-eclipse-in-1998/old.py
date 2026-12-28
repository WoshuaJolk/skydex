"""Was the star faint when 2MASS saw it in June 1998? Compare with neighbours of the same colour."""
import csv,numpy as np
from astropy.io import ascii
from astropy.coordinates import SkyCoord
import astropy.units as u
S='2074708077180885504'
g=[r for r in csv.DictReader(open('nbr.csv')) if r['bp'] and r['rp'] and r['pmra']];f=lambda k:np.array([float(r[k]) for r in g])
ra,de=f('ra'),f('dec');c=SkyCoord(ra*u.deg,de*u.deg);t=ascii.read('tm.tbl',format='ipac');w=ascii.read('wi.tbl',format='ipac')
it,dt,_=c.match_to_catalog_sky(SkyCoord(t['ra'],t['dec'],unit='deg'));iw,dw,_=c.match_to_catalog_sky(SkyCoord(w['ra'],w['dec'],unit='deg'))
F=lambda T,k,i:np.ma.filled(np.ma.asarray(T[k],float),np.nan)[i]
G,BP,RP=f('g'),f('bp'),f('rp');W1,W2=F(w,'w1mpro',iw),F(w,'w2mpro',iw);col=G-RP
ok=(dt.arcsec<.7)&(dw.arcsec<1)&np.array([str(x)=='AAA' for x in t['ph_qual'][it]])&np.array([str(x)=='000' for x in t['cc_flg'][it]])&np.array([str(x)[:2]=='00' for x in w['cc_flags'][iw]])&(F(w,'ext_flg',iw)==0)
me=np.array([r['source_id']==S for r in g]);i=np.where(me)[0][0];jd=F(t,'jdate',it)
print('target ok',ok[i],'J H K W1 W2',[round(float(x),3) for x in(F(t,'j_m',it)[i],F(t,'h_m',it)[i],F(t,'k_m',it)[i],W1[i],W2[i])],'2MASS date MJD %.4f'%(jd[i]-2400000.5))
X0=np.c_[BP-RP,G-RP,RP-W1,W1-W2]
for nm,sel in(('colour within 0.35',(abs(BP-RP-(BP-RP)[i])<.35)&(abs(RP-W1-(RP-W1)[i])<.35)&(abs(W1-W1[i])<1.2)),('narrower: 0.2',(abs(BP-RP-(BP-RP)[i])<.2)&(abs(RP-W1-(RP-W1)[i])<.2)&(abs(W1-W1[i])<1.2)),('wider: 0.6',(abs(BP-RP-(BP-RP)[i])<.6)&(abs(RP-W1-(RP-W1)[i])<.6)&(abs(W1-W1[i])<1.5))):
    s=ok&sel&~me;print(nm,'neighbours',s.sum())
    al=[]
    for b in('j_m','h_m','k_m'):
        y=F(t,b,it)-W1;A=np.c_[np.ones(len(G)),X0-X0[i]];q=s.copy()
        for _ in range(6):
            co=np.linalg.lstsq(A[q],y[q],rcond=None)[0];r=y-A@co;sd=1.48*np.median(abs(r[q]-np.median(r[q])));q=s&(abs(r)<4*sd)
        al.append(r);print('  %s: target %+.3f, neighbours scatter %.3f (robust); fainter than target %d of %d'%(b[0].upper(),r[i],sd,(r[s]>r[i]).sum(),s.sum()))
    al=np.mean(al,0);print('  mean of J, H, K: target %+.3f, neighbours scatter %.3f, 95%% within %.3f, as faint: %d of %d'%(al[i],al[q].std(),np.percentile(abs(al[s]-np.median(al[s])),95),(al[s]>=al[i]).sum(),s.sum()))
    if nm[0]=='c':np.savetxt('old_hist.txt',np.sort(al[s]),fmt='%.3f');n=s&(abs(jd-jd[i])<1);print('  only neighbours seen on the same night: %d, scatter %.3f, as faint %d'%(n.sum(),al[n].std(),(al[n]>=al[i]).sum()))
