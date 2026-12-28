"""Targets, similar stars and companion patterns from the APOGEE DR17 catalogue at VizieR (III/286)"""
import requests,pandas as pd,sys
from concurrent.futures import ThreadPoolExecutor
OUT='APOGEE,Tel,Field,File,Nvis,SNR,HRV,s_HRV,Teff,logg,[M/H],Vsini,Chi2,GaiaEDR3'
def q(a):
    s,n,w=a
    for _ in range(3):
        try:
            t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'III/286/catalog','-out':OUT,'-out.max':str(n),**w},timeout=100).text
            r=[[c.strip() for c in l.split('\t')] for l in t.splitlines() if l.startswith('2M')];d=pd.DataFrame(r,columns=OUT.split(','));d.insert(0,'set',s);return d
        except Exception as e:print(s,repr(e)[:80],flush=True)
    return pd.DataFrame()
L=[('giant',1,{'-c':'167.737028 -5.242546','-c.rs':'4'}),('hip',1,{'-c':'37.1507 +29.7367','-c.rs':'60','APOGEE':'2M02283617+2944122'}),
 ('cgiant',110,{'Teff':'4640..4730','logg':'2.95..3.2','[M/H]':'0.18..0.42','SNR':'180..500','s_HRV':'<0.3','Nvis':'3..8','Tel':'apo25m'}),
 ('chip',110,{'Teff':'6550..6860','logg':'3.6..4.2','[M/H]':'-0.4..0.05','SNR':'250..2000','Vsini':'8..20','Nvis':'>1'})]
for t in(5600,5200,4800,4400,4000,3700,3450):L.append((f'T{t}',3,{'Teff':f'{t-60}..{t+60}','logg':'4.4..5.2','[M/H]':'-0.15..0.25','SNR':'150..700','Vsini':'<6','s_HRV':'<0.3','Nvis':'>1'}))
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p:d=pd.concat(p.map(q,L));d.to_csv('list.csv',index=False);print(d.groupby('set').agg(n=('APOGEE','size'),f=('File','first')).to_string());print(d[d.set.isin(['giant','hip'])].to_string())
