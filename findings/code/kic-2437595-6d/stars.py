"""stars.py : size of KIC 2437595 and of the cluster member 2.5 arcsec away from Gaia brightness, colour and distance. Reddening of the cluster (0.20 in BP-RP, 0.37 in G) is taken for both. Colour to temperature: Sun-like dwarfs, 5,500 K at 0.905, 185 K per 0.1 mag."""
import numpy as np; rng=np.random.default_rng(1)
def size(G,col,d,n=200000):
    d=np.broadcast_to(d,n); c=col-.20+rng.normal(0,.03,n); T=5500-1850*(c-.905)+rng.normal(0,80,n); M=G-5*np.log10(d/10)-.37+rng.normal(0,.06,n); BC=.02+(T-5500)*2.2e-4; L=10**(-.4*(M+BC-4.74)); return L**.5*(5772/T)**2,T
def show(n,r): q=np.percentile(r,[16,50,84]); print('%-46s %.2f (+%.2f -%.2f)'%(n,q[1],q[2]-q[1],q[1]-q[0])); return q
clu=rng.normal(4150,150,200000); show('check: KIC 2436913 in the cluster (was 1.16)',size(18.07,1.105,clu)[0])
p=rng.normal(.212+.04,.054,400000); p=p[p>.08]; d=1000/p; w=d**2*np.exp(-d/1500.)*d**2*0+d**0; d=rng.choice(d,200000)
R,T=size(17.7976,1.0795,d); show('distance of KIC 2437595 (kpc)',d/1000); show('KIC 2437595, radius (Sun = 1)',R); show('its temperature',T); show('KIC 2437595 if it were at the cluster distance',size(17.7976,1.0795,clu)[0])
Rn,Tn=size(19.0963,1.2889,clu); show('star at 2.5 arcsec, radius (cluster member)',Rn); show('its temperature',Tn)
sh=10**(-.4*(19.0963-17.7976)); print('light of the near star / light of KIC 2437595 = %.3f'%sh)
