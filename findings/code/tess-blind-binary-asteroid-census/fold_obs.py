import json,sys,numpy as np
d=json.load(open(sys.argv[1])); P=float(sys.argv[2])/24; T0e=float(sys.argv[3]); off2=float(sys.argv[4]); hw=float(sys.argv[5]) if len(sys.argv)>5 else 0.04
rows=d['rows']; g=np.array(d['geo'])
jd=np.array([r[0] for r in rows]); m=np.array([r[1] for r in rows]); band=np.array([r[2] for r in rows]); st=np.array([r[3] for r in rows])
rr,dl,al=g[:,0],g[:,2],g[:,4]
red=m-5*np.log10(rr*dl)
te=jd+69.18/86400-dl*499.00478/86400        # UTC->TDB, minus light time
# apparitions
o=np.argsort(jd); app=np.zeros(len(jd),int); a=0
for i in range(1,len(o)):
    if jd[o[i]]-jd[o[i-1]]>60: a+=1
    app[o[i]]=a
res=np.full(len(jd),np.nan)
for key in set(zip(st,band,app)):
    k=(st==key[0])&(band==key[1])&(app==key[2])
    if k.sum()<8: continue
    A=np.vstack([np.ones(k.sum()),al[k]]).T; w=np.ones(k.sum(),bool)
    for _ in range(3):
        c,*_=np.linalg.lstsq(A[w],red[k][w],rcond=None); r=red[k]-A@c; s=1.4826*np.median(np.abs(r[w])); w=np.abs(r)<3.5*s
    rk=np.where(w,r,np.nan); res[k]=rk
ok=np.isfinite(res); te,res,appk,yr=te[ok],res[ok],app[ok],2000+(te[ok]-2451545)/365.25
ph=((te-T0e)/P)%1
def stat(ph,res):
    d1=np.abs(((ph+.5)%1)-.5)<hw; d2=np.abs(((ph-off2+.5)%1)-.5)<hw; out=~(np.abs(((ph+.5)%1)-.5)<2*hw)&~(np.abs(((ph-off2+.5)%1)-.5)<2*hw)
    return res[d1].mean()-np.median(res[out]), res[d2].mean()-np.median(res[out]), d1.sum(), d2.sum()
s1,s2,n1,n2=stat(ph,res)
rng=np.random.default_rng(0); null=[]
for _ in range(2000):
    sh=rng.random(); a,b,_,_=stat((ph+sh)%1,res); null.append(a+b)
null=np.array(null); p=(np.sum(null>=s1+s2)+1)/(len(null)+1)
print(f'N={len(res)} sd={1.4826*np.median(np.abs(res)):.3f}  deeper-dip excess {s1:+.3f} mag (n={n1})  other-dip {s2:+.3f} (n={n2})  sum {s1+s2:+.3f}  random-phase p={p:.4f}  null 99%={np.percentile(null,99):.3f}')
for lo,hi in ((2014,2020),(2020,2025.5),(2025.5,2027)):
    k=(yr>=lo)&(yr<hi)
    if k.sum()>50:
        a,b,na,nb=stat(ph[k],res[k]); print(f'  {lo}-{hi}: N={k.sum()} deeper {a:+.3f} (n={na}) other {b:+.3f} (n={nb})')
np.savez(sys.argv[1].replace('.json','_fold.npz'),ph=ph,res=res,yr=yr,te=te)
