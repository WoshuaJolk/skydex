import json,re,sys,numpy as np
from datetime import datetime
ST={'T05','T08','W68','M22','R17','I41'}
best={}
for l in open('../score_v2.txt').read().splitlines()[1:]:
    m=re.match(r'\s*([\d.]+)\s+DET\s+(\d+)\s+(.+?)\s+P=\s*([\d.]+).*spin=(\S+)\s+R=(\S+)\s+(\S+)\s+known=(\w+)',l)
    if m and m.group(2) not in best:
        sc,num,name,P,spin,R,vet,known=m.groups()
        best[num]=dict(score=float(sc),name=name.strip(),P=float(P),spin=None if spin=='None' else float(spin),
                       grp='known' if known=='YES' else ('impostor' if vet=='impostor' else 'unexplained'))
def load(num):
    o=json.load(open(f'raw_{num}.json'))[0]['OBS80'].splitlines(); rows=[]
    for l in o:
        if len(l)<80: continue
        st=l[77:80]; m=l[65:70].strip(); b=l[70]
        if st not in ST or not m or b not in 'ocrg' or l[14] in 'sSvVrR': continue
        try: y=int(l[15:19]); mo=int(l[20:22]); day=float(l[23:32]); mag=float(m)
        except ValueError: continue
        if y<2014: continue
        jd=(datetime(y,mo,1)-datetime(2000,1,1,12)).total_seconds()/86400+2451545.0+day-1
        rows.append((jd,mag,b,st))
    e=open(f'eph_{num}.txt').read().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
    E=[]
    for ln in e:
        p=[x.strip() for x in ln.split(',')]
        d=datetime.strptime(p[0],'%Y-%b-%d %H:%M'); jd=(d-datetime(2000,1,1,12)).total_seconds()/86400+2451545.0
        E.append((jd,float(p[3]),float(p[5]),float(p[7])))
    E=np.array(E); jd=np.array([r[0] for r in rows])
    return jd,np.array([r[1] for r in rows]),np.array([r[2] for r in rows]),np.array([r[3] for r in rows]),\
        np.interp(jd,E[:,0],E[:,1]),np.interp(jd,E[:,0],E[:,2]),np.interp(jd,E[:,0],E[:,3])
def residuals(num):
    jd,m,band,st,rr,dl,al=load(num)
    red=m-5*np.log10(rr*dl); te=jd+69.18/86400-dl*499.00478/86400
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
        res[k]=np.where(w,r,np.nan)
    ok=np.isfinite(res); return te[ok],res[ok]
def Escan(t,r,fs):
    r=r-r.mean(); tot=np.sum(r**2); out=np.empty(len(fs))
    for i,f in enumerate(fs):
        w=2*np.pi*f*t; X=np.column_stack([np.ones_like(t),np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)])
        b,*_=np.linalg.lstsq(X,r,rcond=None); out[i]=1-np.sum((r-X@b)**2)/tot
    return out
def window(t,r,Pc,base):
    f0,f1=24/(Pc*1.015),24/(Pc*0.985); fs=np.arange(f0,f1,0.2/base); e=Escan(t,r,fs); i=int(np.argmax(e)); return e[i],24/fs[i]
num=sys.argv[1]; B=best[num]; PT=B['P']; t,r=residuals(num); base=t.max()-t.min()
Eobs,Pbest=window(t,r,PT,base)
bad=[PT*k for k in (0.5,1,2)]+([B['spin']*k for k in (0.5,1,2)] if B['spin'] else [])
rng=np.random.default_rng(0); null=[]
while len(null)<300:
    c=PT*np.exp(rng.uniform(np.log(0.5),np.log(2)))
    if any(abs(c/x-1)<0.045 for x in bad): continue
    null.append(window(t,r,c,base)[0])
null=np.array(null); p=(1+np.sum(null>=Eobs))/301
spinnear=bool(B['spin']) and any(abs(B['spin']*k/PT-1)<0.03 for k in (0.5,1,2))
out=dict(num=num,name=B['name'],grp=B['grp'],score=B['score'],P_T=PT,spin=B['spin'],N=len(t),years=round(base/365.25,1),
         Emax=round(float(Eobs),5),null_max=round(float(null.max()),5),null_med=round(float(np.median(null)),5),p=round(float(p),4),
         P_ground=round(float(Pbest),5),offset_pct=round(100*(Pbest/PT-1),3),PASS=bool(p<=0.01),SPIN_NEAR=spinnear)
print(json.dumps(out)); open(f'res_{num}.json','w').write(json.dumps(out))
