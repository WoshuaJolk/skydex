from pull import *
m=M_(o0);x=m.fit('',A=-3.44,B=1).x;yy=D.oc-x[0]-x[1]*(D.t-2900)/1000
f_=lambda T:-3.44*z1(T,o0)+nuM(T,o0)*Bunit
D.assign(delay=yy.round(2),predicted=f_(D.t.values).round(2),err=D.err.round(2),phase=(((D.t-o0['T'])/o0['P'])%1).round(4)).round(3).to_csv('points_tyc.csv',index=False);print(open('points_tyc.csv').read())
T=o0['T']+o0['P']*np.linspace(0,1,86);pd.DataFrame(dict(phase=np.linspace(0,1,86).round(4),delay=f_(T).round(2))).to_csv('curve_tyc.csv',index=False)
from astropy.time import Time
for n in range(20,30):
    q=o0['T']+n*o0['P']
    if q>4400:print('closest pass',Time(q+2457000,format='jd').iso[:10])
s=np.linspace(-20,40,121);v=f_(o0['T']+s);print('range %.1f min; from day %.0f to day %.0f around closest pass'%(np.ptp(f_(T)),s[v.argmin()],s[v.argmax()]))
