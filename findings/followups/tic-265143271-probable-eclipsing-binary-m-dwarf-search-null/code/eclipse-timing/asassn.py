"""The light travel time effect of TIC 265143271 in ASAS-SN photometry alone. Downloads the light curve from Sky Patrol V3.
The shape of the effect, the pair's period and its eclipse dates come from fit.py. usage: python asassn.py"""
import csv,io,urllib.request,numpy as np
URL="https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%206359847628999190144/lc?format=csv"
W=(781.6186,.4165,229.7037,177.5066,13.2422); P,T1,T2=1.57864191,3110.19413,3110.98361      # wide orbit, then the pair (BTJD)
def tau(t,P,e,w,tp,amp):
    M=2*np.pi*(t-936.87477-tp)/P; E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    w=np.radians(w); return -amp*(np.sin(w)*(np.cos(E)-e)+np.cos(w)*np.sqrt(1-e*e)*np.sin(E))
D=[d for d in csv.DictReader(io.StringIO("\n".join(l for l in urllib.request.urlopen(URL,timeout=90).read().decode().splitlines() if l[0]!="#"))) if d["detected"]=="1" and d["mag"] and d["quality"]=="0"]
t=np.array([float(d["bjd"]) for d in D])-2457000; m=np.array([float(d["mag"]) for d in D]); g=np.array([d["camera"]+d["curve"] for d in D]); f=np.zeros(len(t)); ok=np.ones(len(t),bool)
for c in np.unique(g):                                                  # each camera against its own median within 25 d
    k=np.where(g==c)[0]
    if len(k)<60: ok[k]=False; continue
    for i in k: f[i]=10**(-.4*(m[i]-np.median(m[k[abs(t[k]-t[i])<25]])))
s=1.4826*np.median(abs(f[ok]-1)); ok&=abs(f-1)<5*s; t,f=t[ok],f[ok]; print(f"{len(t)} points between BTJD {t.min():.0f} and {t.max():.0f}, scatter {s*100:.2f}%")
dip=lambda y:np.clip((.065-abs(y))/.045,0,1)
def fit(k):
    c=t-k*tau(t,*W)/1440; A=np.column_stack([np.ones(len(t)),-dip((c-T1+P/2)%P-P/2),-dip((c-T2+P/2)%P-P/2)]); b,*_=np.linalg.lstsq(A,f,rcond=None); r=f-A@b; return (r**2).sum(),b,np.sqrt(np.diag(np.linalg.inv(A.T@A)))
v=fit(1)[0]/len(f); _,b,e=fit(1); e=e*np.sqrt(v); print(f"eclipses at the TESS dates: {b[1]*100:.2f} +- {e[1]*100:.2f}% and {b[2]*100:.2f} +- {e[2]*100:.2f}% deep")
x=np.arange(-3,5.01,.05); y=np.array([fit(k)[0]/v for k in x]); z=x[y<y.min()+1]; print(f"size of the effect, 1 = TESS and Gaia: {x[y.argmin()]:.2f}, 1 sigma {z.min():.2f} to {z.max():.2f}; chi2 without the effect is higher by {(fit(0)[0]-fit(1)[0])/v:.1f}")
