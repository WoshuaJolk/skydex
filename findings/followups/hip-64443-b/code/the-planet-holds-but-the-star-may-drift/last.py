import csv,numpy as np, fit as T
# 1 shallow lines (metal-poor star): does the jump depend on line depth?
D={}
for fn in('std_all.csv','k2.csv'):
    for r in csv.reader(open(fn)): D.setdefault((r[0],r[7]),{})[r[1]]=[float(r[1]),float(r[3]),float(r[6]),float(r[2])]
X=[]
for (n,m),v in D.items():
    a=np.array(list(v.values())); i=a[:,0]<2454272; mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
    if '64443' in n or i.sum()<3 or (~i).sum()<3 or mad(a[i,1])>20 or mad(a[~i,1])>20: continue
    X.append((n,m,np.median(a[~i,1])-np.median(a[i,1]),np.median(a[~i,2]),i.sum()))
j=np.array([x[2] for x in X]); d=np.array([x[3] for x in X]); m=abs(j-50)<45; q,c=np.polyfit(d[m]-50,j[m],1,cov=True)
print('all templates: %d quiet stars, %d with a jump of 5-95; slope with line depth %.2f +- %.2f m/s per %%; at depth 44.6: %.1f'%(len(j),m.sum(),q[0],c[0,0]**.5,np.polyval(q,-5.4)))
s=(d>42)&(d<47); print('depth 42-47: %d stars, median %.1f, 16-84%% %.0f to %.0f, 96.4 or more: %d of %d'%(s.sum(),np.median(j[s]),*np.percentile(j[s],[16,84]),(j[s]>=96.4).sum(),s.sum()))
# 2 the published Gaia orbit against the 2016-20 speeds, at every wrong phase
P,tp,e,w=823.681,-107.6036,.4938,np.radians(178.7); k=T.era==1; K=62.55
for name,(v,er) in T.SP.items():
    s=np.hypot(er,T.JIT[name][1])[k]; vv=v[k]; W=1/s**2
    def c2(tp,w,K=K): r=vv-K*T.vshape(T.tv[k],P,e,tp,w); r=r-(r*W).sum()/W.sum(); return (r*r*W).sum()
    g=np.array([c2(tp+P*a,b) for a in np.arange(0,1,.01) for b in np.arange(0,2*np.pi,np.pi/18)]); print(name,'steady %.1f, Gaia orbit %.1f, turned %.1f; random phase and angle as good: %.1f%%'%(c2(tp,w,0),c2(tp,w),c2(tp,w+np.pi),100*(g<=c2(tp,w)).mean()))
# 3 the odd spectrum
for name in('header','ours'):
    f=T.F(sp=name); b=f.fit(n=6); r=f.parts(b.x)[1]; L=f.parts(b.x,True)[0]; q=b.x; v,er=T.SP[name]; res=v-T.kamp(q[6],np.arccos(q[5]),np.exp(q[0]),q[1])*T.vshape(T.tv,np.exp(q[0]),q[1],q[2],q[3])-L[T.era]; print(name,'residuals old',np.round(res[~k]),'rms %.1f'%res[~k].std(),'| new rms %.1f'%np.sqrt((res[k]**2).mean()))
