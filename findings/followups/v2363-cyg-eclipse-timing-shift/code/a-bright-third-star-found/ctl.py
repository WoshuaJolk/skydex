"""Same light-centre test on other eclipsing pairs of 0.30-0.45 d and similar brightness"""
import csv,os,glob,numpy as np,pandas as pd,data as D,orbit
c=pd.read_csv('ctl.csv',dtype={'source_id':str}).drop_duplicates('source_id').set_index('source_id');o=[]
for f in ['EPOCH_ASTROMETRY.dat']+sorted(glob.glob('ca/*.csv')):
    s=os.path.basename(f)[:-4] if 'ca/' in f else '2133175393951494272'
    try:
        D.R=list(csv.DictReader(open(f)));g=D.passes();p=pd.read_csv(f'ep/{s}.csv')
    except Exception as e:continue
    tg=(g['t']+7.5)*365.25+2455197.5-2457000;tp=p.mjd.values-56999.5;fl=p.g_flux.values.astype(float);j=np.array([abs(tp-x).argmin() for x in tg]);ok=(abs(tp[j]-tg)<.02)&(fl[j]>0)
    if ok.sum()<25:continue
    F=fl[j][ok]/np.nanmedian(fl);g={k:v[ok] for k,v in g.items()};u=1/F-1;S,C=np.sin(g['psi']),np.cos(g['psi']);t=g['t'];w=1/np.hypot(g['s'],.06);A0=orbit.base(g,3);A1=np.c_[A0,S*u,C*u]
    c0=orbit.lsq(A0,g['y'],w)[1];q,c1=orbit.lsq(A1,g['y'],w);v=np.linalg.inv((A1*w[:,None]).T@(A1*w[:,None]));k=max(1,c1/(len(t)-11));R=np.random.default_rng(0);sh=[]
    for _ in range(200):
        z=R.permutation(u);sh.append(orbit.lsq(np.c_[A0,S*z,C*z],g['y'],w)[1])
    o.append((s,float(c.phot_g_mean_mag.get(s,11.85)),float(c.ruwe.get(s,5.46)),len(t),np.ptp(F),c0,c1,min(sh),np.hypot(*q[9:]),np.sqrt((v[9,9]+v[10,10])/2*k)))
d=pd.DataFrame(o,columns='id G ruwe n range chi_no chi_third chi_shuffled shift err'.split());d['ratio']=d.chi_no/d.chi_third;d['sig']=d['shift']/d.err;d.round(3).to_csv('ctl_res.csv',index=False);print(d.sort_values('ratio').round(2).to_string())
