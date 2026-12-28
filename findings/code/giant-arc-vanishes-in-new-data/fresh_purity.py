"""Purity of the fresh DESI clouds from their iron lines (as own_gas.iron), and of the ones that a list holds.
usage: python fresh_purity.py main, then show"""
from fresh import *
import finder
def main():
    S=All(fresh=False); d=S.d; kn=d["known"]
    r=d["real"]; i=r[:,0].astype(int); z=(4400+.8*r[:,1])/own_gas.MG-1
    zq=d["zq"]; ok=S.good[i]&~S.box[i]&(z>.76)&(z<.975)&(z<S.zmax[i])&(z>S.zmin[i])&(2600*(1+z)/(1+zq[i])>1570)
    tid=d["tid"]; import healpy as hp
    pix=hp.ang2pix(64,d["ra"],d["dec"],nest=True,lonlat=True)
    rng=np.random.default_rng(4); k=np.flatnonzero(ok); k=k[np.isin(pix[i[k]],rng.permutation(np.unique(pix))[:1300])]
    out=[]
    for p in np.unique(pix[i[k]]):
        m=k[pix[i[k]]==p]
        for sub in ("spectra","spectra_zm"):
            f=WORK/sub/f"{p}.npz"
            if not f.exists(): continue
            D=np.load(f); at={a:b for b,a in enumerate(D["tid"])}
            h=[a for a in m if tid[i[a]] in at]
            if not h: continue
            F,V=D["flux"],D["ivar"]
            for a in h:
                j=at[tid[i[a]]]; f1,v1=F[j].astype(float),V[j].astype(float); co=finder.continuum(f1,v1); W,E=finder.line_strength(f1,v1,co)
                x=int(round((2600.17*(1+z[a])-4400)/.8))
                out.append((kn[a],r[a,3]/(1+z[a]),r[a,3]/r[a,4],r[a,5]/r[a,6],W[1,x]/(1+z[a]),E[1,x]/(1+z[a]),d["sdss"][i[a]]))
    np.save(WORK/"fresh_purity.npy",np.array(out,float))
def show():
    o=np.load(WORK/"fresh_purity.npy"); o=o[o[:,5]<3]; rng=np.random.default_rng(1)
    def f(q): u=1/(q[:,5]**2+.09); return (q[:,4]*u).sum()/(q[:,1]*u).sum()
    K=o[o[:,0]==1]
    wb=np.array([0,.6,.9,1.3,1.8,9])
    ref=np.array([f(K[(K[:,1]>a)&(K[:,1]<=b)]) for a,b in zip(wb,wb[1:])]); print("listed: n",len(K),"iron/magnesium by strength",ref.round(3))
    for n,m in (("fresh",o[:,0]==0),("fresh 4-5",(o[:,0]==0)&(o[:,2]<5)),("fresh 5-6",(o[:,0]==0)&(o[:,2]>=5)&(o[:,2]<6)),("fresh 6-8",(o[:,0]==0)&(o[:,2]>=6)&(o[:,2]<8)),("fresh 8+",(o[:,0]==0)&(o[:,2]>=8)),("fresh, no SDSS",(o[:,0]==0)&(o[:,6]<0)),("fresh, SDSS",(o[:,0]==0)&(o[:,6]>=0))):
        q=o[m]; u=1/(q[:,5]**2+.09); rr=ref[np.clip(np.searchsorted(wb,q[:,1])-1,0,4)]
        g=lambda s:(q[s,4]*u[s]).sum()/(q[s,1]*rr[s]*u[s]).sum()
        a=np.arange(len(q)); print(n,len(q),"purity %.2f +- %.2f"%(g(a),np.std([g(rng.integers(0,len(q),len(q))) for _ in range(200)])),"plain ratio to all listed %.2f"%(f(q)/f(K)))
globals()[sys.argv[1]]()
