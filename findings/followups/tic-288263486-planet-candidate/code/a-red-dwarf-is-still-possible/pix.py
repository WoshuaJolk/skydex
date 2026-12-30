# where is the missing light, and how much of it: dip image per sector against the expected light of the star
from lc2 import *
import sys
T={'a':13.9,'b':13.9}
for a in S:
    n,P,T0,D=S[a]; exp=10**(-.4*(T[a]-20.44))
    for f in sorted(glob.glob(f'tc/{a}/*.fits')):
        s=int(f.split('-s')[1][:4]); h=fits.open(f); d=h[1].data; c=d['FLUX'].astype(float); t=d['TIME'].astype(float)+2457000; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(c).all((1,2))&(np.nansum(c,(1,2))>0); t,c=t[ok],c[ok]
        if len(t)<200: print(n,s,'no data'); continue
        im=np.median(c,0); y,x=np.mgrid[:13,:13]; q=np.hypot(x-6,y-6); sky=(q>4)&(im<np.percentile(im,20)); bg=np.median(c[:,sky],1); L=c-bg[:,None,None]; A=q<=2.; ph=((t-T0+P/2)%P-P/2)*24; k=np.round((t-T0)/P); M=[]
        for j in np.unique(k):
            m=k==j; i=m&(abs(ph)<D/2*.75); o=m&(abs(ph)>D/2*1.25)&(abs(ph)<D*1.6)
            if i.sum()<3 or o.sum()<4: continue
            l,r=o&(ph<0),o&(ph>0)
            if l.sum()<2 or r.sum()<2: continue
            M.append((L[l].mean(0)+L[r].mean(0))/2-L[i].mean(0))
        M=np.array(M); W=np.array([1/np.var(z[q>3]) for z in M]); dimg=(M*W[:,None,None]).sum(0)/W.sum(); g=(q<=3); cl=np.clip(dimg,0,None)*g; w=h[2].header; mis=dimg[q<=2.5].sum(); e=np.std([(z[q<=2.5]).sum() for z in M])/len(M)**.5
        print('%s s%d dips %d | star expected %.0f e/s, aperture holds %.0f | missing light %.1f+-%.1f e/s = %.2f+-%.2f%% of the star | centre of missing light x %.2f y %.2f'%(n,s,len(M),exp,np.median(L[:,A].sum(1)),mis,e,100*mis/exp,100*e/exp,(cl*x).sum()/cl.sum()-6,(cl*y).sum()/cl.sum()-6)); print('   image (centre 5x5):',np.round(np.median(L,0)[4:9,4:9]).astype(int).tolist()) if s in(6,7,111,110) else None
