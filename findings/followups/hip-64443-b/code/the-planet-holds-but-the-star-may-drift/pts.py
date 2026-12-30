import numpy as np, fit as T
f=T.F(jump=(46,13),trend=True); b=f.fit(n=8); q=b.x; L=f.parts(q,True)[0]; r=T.hv-T.kamp(q[6],np.arccos(q[5]),np.exp(q[0]),q[1])*T.vshape(T.tv,np.exp(q[0]),q[1],q[2],q[3])-L[1]; y=2017.5+T.tv/365.25
for n,k,a in(('old',T.era==0,46.),('new',T.era==1,0.)):
    open('pts_%s.csv'%n,'w').write('year,ms,err\n'+''.join('%.2f,%.1f,%.1f\n'%z for z in zip(y[k],(r+a)[k],f.s[k])))
open('line_d.csv','w').write('year,ms\n'+''.join('%.1f,%.1f\n'%(x,L[2]*(x-2017.5)) for x in(2003.5,2021)))
open('line_0.csv','w').write('year,ms\n2003.5,0\n2021,0\n'); print(L)
