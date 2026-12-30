import numpy as np, col as K
t,v,e,st=K.night(*K.S['ours']); j=K.jit(t,v,e,st); s=np.hypot(e,j[st]); c,V,r,_=K.lin(t,v,e,st,j=j); T=t-2457500; f=lambda T,P,a:a[0]*np.cos(2*np.pi*T/P)+a[1]*np.sin(2*np.pi*T/P); yr=2000+(t-2451544.5)/365.25; z=r+f(T,4230.,c[-2:]); y=np.arange(2001,2025.6,.1); D=(y-2000)*365.25+2451544.5-2457500
w=lambda n,R:open(n,'w').write('year,ms,err\n'+''.join(','.join('%g'%round(float(x),3) for x in q)+'\n' for q in R)); w('pts_n.csv',zip(yr,z,s)); open('pts_c.csv','w').write('year,ms\n'+''.join('%.1f,%.2f\n'%q for q in zip(y,f(D,4230.,c[-2:]))))
u=np.floor(yr+.3)+.01*st; w('pts_s.csv',[(yr[u==a].mean(),np.average(z[u==a],weights=1/s[u==a]**2),max((1/s[u==a]**2).sum()**-.5,(z[u==a].std()/np.sqrt((u==a).sum())))) for a in np.unique(u) if (u==a).sum()>2])
