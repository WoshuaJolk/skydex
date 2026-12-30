# speeds on one scale: usual CORALIE jumps taken out; line of the tied fit
import numpy as np, slope as SL
T=SL.table(); L,q,c,n,j=SL.fit(T,1,True); t,y,e,ins,_=T; cen=q[-1]; ze={'HARPS_pre':q[0],'HIRES_post':q[1],'COR98':cen+SL.Z[0],'COR07':cen+SL.Z[1],'COR14':cen+SL.Z[2]}
for nm,g in(('cor',[k for k in ze if k[:3]=='COR']),('oth',['HARPS_pre','HIRES_post'])):
    m=np.isin(ins,g); s=np.hypot(e,j[0] if nm=='cor' else j[1]); open('pts_%s.csv'%nm,'w').write('year,ms,err\n'+''.join('%.2f,%.1f,%.1f\n'%(a,b-ze[k],z) for a,b,k,z in zip(t[m],y[m],ins[m],s[m])))
open('line.csv','w').write('year,ms\n'+''.join('%.1f,%.1f\n'%(x,q[n]*(x-2012)/10) for x in(2001,2025)))
for k in ('COR98','COR07','COR14'):
    m=ins==k; w=1/(e[m]**2+j[0]**2); print(k,'mean year %.1f, speed after the usual jump %.1f +- %.1f, line %.1f'%((t[m]*w).sum()/w.sum(),((y[m]-ze[k])*w).sum()/w.sum(),w.sum()**-.5,q[n]/10*((t[m]*w).sum()/w.sum()-2012)))
