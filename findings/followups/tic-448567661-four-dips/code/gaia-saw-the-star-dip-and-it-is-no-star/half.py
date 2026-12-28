"""Do dips also come at 1/2 or 1/3 of 41.289 d? Light of the 3x3 pixels on the star, 6 h box, tried up to 4 h around each date; the four known dips as a check"""
import numpy as np,glob
S=[]
for f in sorted(glob.glob('tc/*.npz')):
    z=np.load(f);t=z['t']-56999.5;x=z['x'].astype(float);j,i=int(round(float(z['py']))),int(round(float(z['px'])));y=x[:,j-1:j+2,i-1:i+2].sum((1,2))-9*np.median(np.sort(x.reshape(len(x),-1),1)[:,:35],1);S.append((t,y))
A=2500.   # light of the star in e/s (pos2.py)
def depth(tc):
    b=[]
    for t,y in S:
        for o in np.arange(-4,4.1,.5):
            h=(t-tc)*24-o;i=abs(h)<2.8;w=(abs(h)>3.9)&(abs(h)<16)
            if i.sum()<9 or (h[w]<0).sum()<10 or (h[w]>0).sum()<10:continue
            c=np.polyfit(h[w],y[w],1);b.append(((np.polyval(c,h[i])-y[i]).mean()/A,o))
    return max(b) if b else None
T0,P=4101.6604,41.28916
print('known dips:',[(round(T0+m*P,1),'%.2f%%'%(100*depth(T0+m*P)[0])) for m in(-42,-25,0,1)])
for k in(2,3):
    print('1/%d:'%k,[(round(T0+m*P/k,1),'%.2f%%'%(100*depth(T0+m*P/k)[0])) for m in range(-70*k,3*k) if m%k and depth(T0+m*P/k)])
r=np.random.default_rng(1);q=[]
for t,y in S:
    for a in r.uniform(t[0]+.8,t[-1]-.8,40):
        if min(abs(a-c) for c in(2367.45,3069.54,4101.64,4142.92))>.8 and depth(a):q.append(100*depth(a)[0])
print('random dates: middle %.2f%%, 90%% below %.2f%%, 97%% below %.2f%% (%d)'%(np.median(q),*np.percentile(q,[90,97]),len(q)))
