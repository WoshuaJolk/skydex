"""Control: other APOGEE stars seen on the same nights as KOI-6017. Speed trend across the same dates, for stars with steady speeds."""
import subprocess,numpy as np,pandas as pd,io
def viz(src,cons,out):
    a=['curl','-sG','-m','100','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv','--data-urlencode','-source='+src,'--data-urlencode','-out='+out,'--data-urlencode','-out.max=99999']
    for c in cons:a+=['--data-urlencode',c]
    L=[l for l in subprocess.run(a,capture_output=True,text=True).stdout.split('\n') if l and l[0]!='#'];return pd.DataFrame([[x.strip() for x in l.split('\t')] for l in L[3:]],columns=[x.strip() for x in L[0].split('\t')])
t=viz('III/286/allvis',['-c=292.17446 +41.29064','-c.rm=100','JD=2456550..2456825','Ncomp=1'],'APOGEE,JD,VHelio,e_RV,SNR,Teff,logg')
t.to_csv('ctl_raw.csv',index=False);print(len(t),t.APOGEE.nunique());print(t.head())
