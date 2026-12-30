# depth of the dip in Gaia's G, blue (BP) and red (RP) light, all visits inside the predicted dips
import csv,numpy as np
E={'5726424232983666560':('TIC 125287507',1.75721,2459642.870,2.5,.0065),'2951971159017818880':('TIC 288263486',1.99065,2460150.311,2.8,.019)}
def load(i,b):
    t,y,e=[],[],[]
    for r in csv.DictReader(open(f'{i}_EPOCH_PHOTOMETRY.csv')):
        try: a,f,s=float(r[b+'_obs_time']),float(r[b+'_flux']),float(r[b+'_flux_error'])
        except ValueError: continue
        if f>0 and np.isfinite(f): t.append(a+2455197.5); y.append(f); e.append(s)
    t,y,e=map(np.array,(t,y,e)); m=np.median(y); y=y/m-1; e=e/m; k=abs(y)<8*1.4826*np.median(abs(y)); return t[k],y[k],e[k]
if __name__=='__main__':
    for i,(n,P,T0,D,dp) in E.items():
        print(n)
        for b in('g','bp','rp'):
            t,y,e=load(i,b); x=((t-T0+P/2)%P-P/2)*24; m=abs(x)<D/2*.85; o=abs(x)>D/2*1.3; s=1.4826*np.median(abs(y[o]-np.median(y[o]))); d=-(y[m].mean()-np.median(y[o])); print('  %-2s visits %d in dip %d, scatter %.2f%%, depth %.2f+-%.2f%%'%(b,len(t),m.sum(),100*s,100*d,100*s/np.sqrt(max(m.sum(),1))),'each (hours, %):',[(round(a,2),round(-100*c,2)) for a,c in sorted(zip(x[abs(x)<D/2*1.3],y[abs(x)<D/2*1.3]))] if b=='g' else '')
