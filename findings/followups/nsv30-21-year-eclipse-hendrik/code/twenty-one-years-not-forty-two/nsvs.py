"""How bright should NSV 30 be in the NSVS catalogue (April 1999 to March 2000) without an eclipse? Calibrated with other red variables of the same catalogue"""
import pandas as pd,numpy as np,os
d=pd.read_csv('nsvs_all.csv').set_index('NSVS');R=[]
for l in open('cal.txt'):
    n=l.split()[0];f=f'cal/{n}.tbl'
    if not os.path.exists(f):continue
    v=[]
    for r in open(f):
        if r[0] in'\\|':continue
        w=r.split()
        try:v.append([float(x) for x in (w[4],w[5],w[6],w[7])])
        except ValueError:pass
    if v:
        v=sorted(v)[0];k=d.loc[n];k=k.iloc[0] if isinstance(k,pd.DataFrame) else k;R.append((v[0],v[1]-v[2],k.Rmag,k.Amp))
R=pd.DataFrame(R,columns='G col R amp'.split()).dropna();R['d']=R.R-R.G;R=R[(R.d.abs()<2)&(R.col>1.5)];print('calibration stars',len(R));p=np.polyfit(R.col,R.d,1);res=R.d-np.polyval(p,R.col)
for _ in range(3):k=abs(res)<3*1.48*np.median(abs(res));p=np.polyfit(R.col[k],R.d[k],1);res=R.d-np.polyval(p,R.col)
sd=1.48*np.median(abs(res));print('NSVS minus Gaia G = %.2f %+.2f*(BP-RP), scatter %.2f'%(p[1],p[0],sd))
e=pd.read_csv('e_gaia.csv');y=2000+(e.mjd-51544.5)/365.25;n=e[y<2018.45];G=n.g_mag.median();c=(n.bp_mag-n.rp_mag).median();x=G+np.polyval(p,c);print('NSV 30 normal: G %.2f, BP-RP %.2f -> NSVS %.2f +- %.2f; catalogue 11.71 = %.2f fainter = %.1f sigma'%(G,c,x,sd,11.71-x,(11.71-x)/sd),'| stars as faint for their Gaia brightness: %d of %d'%((res>=11.71-x).sum(),len(res)))
q=e[(y>2018.85)];print('in eclipse G %.2f (%.2f to %.2f), BP-RP %.2f'%(q.g_mag.median(),q.g_mag.min(),q.g_mag.max(),(q.bp_mag-q.rp_mag).median()))
yn=y[y<2018.45];A=[np.ptp(n.g_mag[(yn>a)&(yn<a+1)]) for a in np.arange(2014.6,2017.5,.1)];print('largest change in G in any one year outside the eclipse: %.2f'%max(A),'| NSVS amplitude 2.17')
