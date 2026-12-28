import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from uv import *
import os
T0=2147472313583736704
G['res']=r;G['use']=use
print('image depth control: giants near the colour with survey counts',G[use].survey.value_counts().to_dict())
for n,q_ in(('MIS',G.survey=='MIS'),('AIS',G.survey=='AIS'),('flag 0',G.flag==0),('flag 8',G.flag==8),('NUV fainter than 18.3',G.nuv>18.3)):
    z=G[use&q_.values];print(n,len(z),'median residual %.3f, scatter %.2f'%(z.res.median(),1.4826*(z.res-z.res.median()).abs().median()),end='; ')
z=G[use&(abs(x-T['col'])<.03)&(abs(G.logg-2.14)<.25)&(G.mh>.05)&(G.mh<.45)];w=(z.nuv-rn*z.ebv-z.gm+rg*z.ebv);print('\nclosest twins',len(z),'NUV-G median %.2f, 5%% %.2f, 2 brightest'%(w.median(),np.percentile(w,5)),w.nsmallest(4).round(2).tolist(),'target %.2f'%T['c'])
for nm,A_ in(('colour only',np.c_[np.ones(len(G)),x-T['col']]),('metals ignored in target (0.0)',None)):
    if A_ is None:print(nm,'%.2f'%(T['c']-(p[0]-.25*p[2])));continue
    k=use.copy()
    for _ in range(6):
        c=np.linalg.lstsq(A_[k],y[k],rcond=None)[0];q=y-A_@c;s_=1.4826*np.median(abs(q[k]));k=use&(abs(q)<4*s_)
    print(nm,'target minus expected %.2f, scatter %.2f, share of giants as bright %.3f'%(T['c']-c[0],s_,(q[use]<=T['c']-c[0]).mean()))
t=pd.read_csv('tm.csv');v=G.merge(t,on='source_id');v=v[v.ks_m<14];tt=t[t.source_id==T0].iloc[0]
for nm,cc,tc,rk in(('G-K',v.gm-v.ks_m-2.2*v.ebv,11.901-tt.ks_m-2.2*E,0),('J-K',v.j_m-v.ks_m-.5*v.ebv,tt.j_m-tt.ks_m-.5*E,0)):
    yy=v.nuv-rn*v.ebv-(v.gm-rg*v.ebv);k=np.ones(len(v),bool);A2=np.c_[np.ones(len(v)),cc-tc,v.mh-.25]
    for _ in range(6):
        c=np.linalg.lstsq(A2[k],yy[k],rcond=None)[0];q=(yy-A2@c).values;s_=1.4826*np.median(abs(q[k]));k=abs(q)<4*s_
    print('colour',nm,'%.2f: target minus expected %.2f, scatter %.2f, share as bright %.3f'%(tc,T['c']-c[0],s_,(q<=T['c']-c[0]).mean()))
R=pd.read_csv('rv.csv');nss=set()
for f in('two_body_orbit','acceleration_astro','non_linear_spectro'):
    if os.path.exists(f'n_{f}.csv'):nss|=set(pd.read_csv(f'n_{f}.csv').source_id)
z=G[use].merge(R[['source_id','rvp','rva','vbroad','nss']],on='source_id');z['bin4']=z.source_id.isin(nss)
b=z[z.res<-.4];o=z[z.res>=-.4]
for n,h in(('UV-bright giants (0.4 mag or more)',b),('the others',o)):print(n,len(h),'in the Gaia DR4 binary tables',int(h.bin4.sum()),'| speed changes (p<0.001)',int((h.rvp<.001).sum()),'| median line broadening %.1f'%h.vbroad.median())
print(b[['source_id','gm','res','enuv','bin4','rva','vbroad','ebv','mh']].round(2).to_string());print(R[R.source_id==T0].to_string())

# weight of normal hidden stars that would give the extra light
import json
Mg=np.linspace(.8,1.15,701);mm=lambda n:B(Mg,np.full(len(Mg),.25))@pd_-2.5*np.log10(n)
for ex in(.33,.51,.73):
    extra=tot-2.5*np.log10(1-10**(-.4*ex));print('extra light if the giant is %.2f mag fainter: share %.2f, absolute NUV %.2f = one normal star of %.2f or two of %.2f Suns (total %.2f)'%(ex,1-10**(-.4*ex),extra,*[Mg[abs(mm(n)-extra).argmin()] for n in(1,2)],2*Mg[abs(mm(2)-extra).argmin()]))
json.dump(dict(giants=[[round(float(a_+T['col']),3),round(float(b_),2)] for a_,b_ in zip((x-T['col'])[use],(y-p[2]*(G.mh-T['mh']))[use])],target=[[round(T['col'],3),round(T['c'],2)]],line=[[round(T['col']+c_,3),round(float(p[0]+p[1]*c_),2)] for c_ in(-.07,.07)]),open('plot.json','w'))
