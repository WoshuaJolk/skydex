"""Try to break the F-star light: giants of the same plate (same sky, same nebula), other templates, flat stray light instead of F light, windows left out"""
import os,requests,sys
from concurrent.futures import ThreadPoolExecutor
import blue as B
from blue import *
rows=[[x.strip() for x in l.rstrip('\n').split('\t')] for l in open('platel.tsv') if l.split('\t')[0].strip().isdigit()];rows=[r for r in rows if r[0]!='44514156']
def get(o):
    p=f'lam/{o}.fits.gz'
    for _ in range(3):
        if os.path.exists(p) and open(p,'rb').read(2)==b'\x1f\x8b':return 1
        try:open(p,'wb').write(requests.get(f'https://www.lamost.org/dr7/v2.0/spectrum/fits/{o}',timeout=40).content)
        except Exception:pass
    return 0
with ThreadPoolExecutor(6) as t:rows=[r for r,k in zip(rows,t.map(get,[r[0] for r in rows])) if k]
f2=share(1.22);al=np.arange(len(Y));rng=np.random.default_rng(1)
def allw(y,e,idx,shape=None,ws=None,free=True):   # one share over all windows, in units of the light of two 1.22 stars; trends, shift, blur and level free per window; returns value, chi2 with and without
    Mx=[];yy=[];ws=ws or list(W.values());D=(FM if shape is None else shape);N0=np.zeros(0)
    c1=[];H=[];R=[];
    for w in ws:
        k=(L>w[0])&(L<w[1])&OK;Z=Y[idx];Q=np.c_[np.ones(len(idx)),P[idx]];co=np.linalg.lstsq(Q,Z,rcond=None)[0];m=co[0];sc=(Z-Q@co).std(0);s=1/np.hypot(e[k],sc[k])
        A=np.array([m,*co[1:],np.gradient(m),np.gradient(np.gradient(m)),np.linspace(-1,1,len(m))*m]).T[k]*s[:,None];b=(f2*(D-m))[k]*s;v=y[k]*s;q=np.linalg.qr(A)[0];H.append(b-q@(q.T@b));R.append(v-q@(q.T@v))
    h=np.concatenate(H);r=np.concatenate(R);a=(h@r)/(h@h);return a,r@r,r@r-(h@r)**2/(h@h),len(r)
B.scale();TE=B.TE
print('target, one share for all windows (1 = two stars of 1.22): %.2f, chi2 without %.1f with %.1f, pixels %d'%allw(T,TE,al))
def ctl2(a):
    j,f=a;g=np.random.default_rng(j+int(1000*f));x=np.sqrt(np.maximum(TE**2-N[j]**2,0));y=Y[j]*(1-f*f2)+f*f2*FM+g.normal(0,1,len(L))*x;return allw(y,np.hypot(x,N[j]),np.r_[:j,j+1:len(Y)])
sd=lambda v:(np.percentile(v,84)-np.percentile(v,16))/2
with Pool(8) as p:c0=np.array(p.map(ctl2,[(j,0.) for j in al]));c1=np.array(p.map(ctl2,[(j,1.) for j in al]))
print('80 plain giants %.2f +- %.2f, highest %s | with two F stars planted %.2f +- %.2f'%(np.median(c0[:,0]),sd(c0[:,0]),np.round(np.sort(c0[:,0])[-4:],2),np.median(c1[:,0]),sd(c1[:,0])))
flat=np.ones(len(L));z=allw(T,TE,al,flat);print('flat light instead of F stars: %.2f, chi2 %.1f'%(z[0],z[2]))
print('half of the giants as template',np.round([allw(T,TE,rng.permutation(len(Y))[:40])[0] for _ in range(8)],2));print('each F dwarf alone',np.round([allw(T,TE,al,f[0])[0] for f in Fs],2))
for n in W:print('  without',n,'%.2f'%allw(T,TE,al,None,[w for k,w in W.items() if k!=n])[0],'| only',n,'%.2f'%allw(T,TE,al,None,[W[n]])[0])
o=[]
for r in rows:
    y,e=read(r[0],float(r[6]));
    for w in W.values():
        k=(L>=w[0])&(L<w[1]);f=1.
        for _ in range(6):f*=np.sqrt(fit(y,e*f,al,w)[1]*1.05)
        e=np.where(k,e*min(f,1.5),e)
    a=allw(y,e,al);h=fits.open(f'lam/{r[0]}.fits.gz')[0].data;j=abs(h[2]-5008.2).argmin();o3=max(h[0][j-4:j+5])/np.median(h[0][j-60:j+60]);o.append([a[0],float(r[4]),o3,int(r[0])//1000==44514]);print('  plate giant',r[0],r[1:5],'share %.2f [O III] peak %.2f'%(a[0],o3))
o=np.array(o);print('giants of the plate %d: median %.2f scatter %.2f, at or above 1.0: %d'%(len(o),np.median(o[:,0]),sd(o[:,0]),(o[:,0]>=1).sum()));m=o[:,2]>1.3;print('of these with nebula light: %d, median %.2f, scatter %.2f'%(m.sum(),np.median(o[m,0]) if m.any() else 0,sd(o[m,0]) if m.any() else 0))
