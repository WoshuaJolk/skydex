# when is the Gaia period right? by number of points in transit, depth, brightness and period
from match import *
C=[o for o in O if o[-1]]; ok=np.array([o[2]<2e-3 for o in C]); n=np.array([o[11] for o in C]); d=np.array([o[10] for o in C]); m=np.array([o[9] for o in C]); P=np.array([o[1] for o in C]); T=np.array([o[8] for o in C])
print('confirmed planets',len(C),'| right within 0.2%%: %d, within 1%%: %d, within 0.02%%: %d'%(ok.sum(),sum(o[2]<1e-2 for o in C),sum(o[2]<2e-4 for o in C)))
def tab(nm,x,E):
    for a,b in zip(E[:-1],E[1:]): k=(x>=a)&(x<b); print('  %s %g to %g: %d of %d right (%.0f%%)'%(nm,a,b,ok[k].sum(),k.sum(),100*ok[k].mean() if k.any() else 0))
tab('points in transit',n,[0,7,10,13,17,25,1000]); tab('depth mmag',d,[0,8,12,18,25,1000]); tab('G',m,[0,11,12,13,14,20]); tab('Gaia period',P,[0,1,2,4,8,16,1000])
# chance agreement: Gaia periods shuffled among the same stars
rng=np.random.default_rng(1); L=[]
for _ in range(300): q=rng.permutation(P); L.append(np.mean(abs(q/T-1)<2e-3))
print('shuffled periods agree in %.2f%%'%(100*np.mean(L)))
K_=[o for o in O if not o[-1]]; U=len(G)-len(O); n2=np.array([int(g['num_in_transit']) for g in G if g['source_id'] not in {o[0] for o in O}]); r=lambda a,b:ok[(n>=a)&(n<b)].mean(); E=[0,7,10,13,17,25,1000]; print('Gaia stars without a known signal:',U,'| expected right, by points in transit: %.0f'%sum(((n2>=a)&(n2<b)).sum()*r(a,b) for a,b in zip(E[:-1],E[1:])))
