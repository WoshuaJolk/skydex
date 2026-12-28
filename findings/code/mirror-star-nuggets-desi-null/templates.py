"""Render the Cloudy models on a 2 A grid (vacuum), 3 line widths. Each line's energy sits at its true wavelength; emission in cells without a listed line stays spread over the cell.
Writes data/templates.npz: lam, T (n,3,npix) scaled to median 1 in 6000-7000 A, info json."""
import numpy as np,glob,os,re,json,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from models import load,props,W
LAM=np.arange(3640.,9850.,2.0); WID=(3.,8.,20.)
R=1.09677583e7; ser=lambda lo,ns:[1e10/(R*(1/lo**2-1/n**2)) for n in ns]
HB=ser(2,range(3,31)); HP=ser(3,range(5,31)); HE=[3889.75,3965.85,4027.3,4121.9,4144.9,4389.2,4472.7,4714.5,4923.3,5017.1,5049.1,5877.25,6680.0,7067.1,7283.4]
HE2=[1e10/(1.0972227e7*4*(1/4**2-1/n**2)) for n in range(6,16)]+[1e10/(1.0972227e7*4*(1/5**2-1/n**2)) for n in range(8,19)]+[4687.0]   # He II series, vacuum
OT=[4268.4,6579.9,6584.7,7233.3,7238.4,4648.7,4651.5,4659.6,5803.0,5813.6,4090.0,4117.3,3830.4,3833.4,3839.4,5168.7,5174.1,5185.0,8809.2,9220.8,9246.8,9265.0,5689.8,8185.5,8197.1,6302.0,6365.5,7774.2,8448.6,3934.8,3969.6,8500.4,8544.4,8664.5,5891.6,5897.6,6549.9,6585.3,6718.3,6732.7,3727.1,3729.9,4960.3,5008.2]
LL=np.array(sorted(HB+HP+HE+HE2+OT)); PRI={**{l:3 for l in HB[:8]},**{l:2 for l in HP}}
def render(f):
    lam,tot,line=load(f); s=(lam>3300)&(lam<11000); lam,tot,line=lam[s],tot[s],line[s]; cont=np.clip(tot-line,0,None)/lam; E=line/lam; dl=np.gradient(lam)
    ed=np.concatenate([[lam[0]-dl[0]/2],(lam[1:]+lam[:-1])/2,[lam[-1]+dl[-1]/2]])
    base=np.interp(LAM,lam,cont); spread=np.zeros_like(LAM); pk={}
    for i in np.where(line>0.003*cont*lam)[0]:
        inn=LL[(LL>=ed[i])&(LL<ed[i+1])]
        if len(inn):
            w=np.array([10. if x in HB[:8] else 3. if x in HP or x in HB else 1. for x in inn]); w/=w.sum()   # hydrogen dominates a shared cell
            for x,v in zip(inn,w): pk[x]=pk.get(x,0)+E[i]*dl[i]*v
        else: spread[(LAM>=ed[i])&(LAM<ed[i+1])]+=E[i]
    out=[]
    for w in WID:
        g=(base+spread).copy(); sg=w/2.3548
        for x,v in pk.items():
            q=abs(LAM-x)<6*sg+4; g[q]+=v/(sg*np.sqrt(2*np.pi))*np.exp(-.5*((LAM[q]-x)/sg)**2)
        out.append(g)
    out=np.array(out); return out/np.median(out[:,(LAM>6000)&(LAM<7000)],1)[:,None]
if __name__=='__main__':
    P=json.load(open(W+'/data/models_all.json')); P=[p for p in P if p['MG']<18]; T=np.array([render(W+'/data/con/'+p['file']) for p in P],dtype=np.float32)
    np.savez_compressed(W+'/data/templates.npz',lam=LAM,T=T,info=json.dumps(P),wid=np.array(WID)); print(T.shape,np.isfinite(T).all())
    # check: recover the H-alpha strength from the rendered spectrum
    for j in (0,5,10,40,80,120):
        t=T[j,1]; q=abs(LAM-6564.6)<30; k=np.interp(LAM[q],[6485,6622],[np.median(t[(LAM>6460)&(LAM<6510)]),np.median(t[(LAM>6595)&(LAM<6650)])]); print(round(P[j]['MG'],2),round(P[j]['EW_Ha'],1),round(float(np.sum(t[q]/k-1)*2),1))
