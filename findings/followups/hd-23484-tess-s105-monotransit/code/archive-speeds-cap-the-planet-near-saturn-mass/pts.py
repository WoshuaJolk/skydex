import numpy as np
a=np.loadtxt('limit.csv',delimiter=','); P,ok,K,E,M=a.T; ok=ok>0; U=np.maximum(K,0)+3*E
f=open('pts_m.csv','w'); f.write('days,mj\n'); g=open('pts_w.csv','w'); g.write('days,mj\n')
for lo in list(range(68,300,4))+list(range(300,600,12)):
    hi=lo+(4 if lo<300 else 12); m=ok&(P>=lo)&(P<hi)
    if m.sum()>5: f.write('%.0f,%.3f\n'%((lo+hi)/2,np.median(M[m]))); g.write('%.0f,%.3f\n'%((lo+hi)/2,M[m].max()))
f.close(); g.close(); open('line_e.csv','w').write('days,mj\n'+''.join('%d,%.3f\n'%(p,25/(28.4329*(p/365.25)**(-1/3)*.87**(-2/3))) for p in(68,100,150,200,250,300,400,500,600)))
m=ok&(P>=145)&(P<175); print('145-175 d: share of periods with 3 sigma limit below 15 m/s %.0f%%, below 20 %.0f%%; 2 sigma limit median %.2f MJ worst %.2f'%(100*(U[m]<15).mean(),100*(U[m]<20).mean(),np.median((np.maximum(K,0)+2*E)[m]*M[m]/U[m]),((np.maximum(K,0)+2*E)[m]*M[m]/U[m]).max()))
c=np.loadtxt('cor.csv',delimiter=',',skiprows=1); print('CORALIE level by period',[ '%.1f +- %.1f'%(c[c[:,1]==k,2].mean(),c[c[:,1]==k,2].std()/np.sqrt((c[:,1]==k).sum())) for k in(0,1,2)])
