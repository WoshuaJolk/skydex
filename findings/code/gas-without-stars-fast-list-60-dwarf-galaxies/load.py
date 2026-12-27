# One picture a field for the blind reader, from the Legacy Surveys' own numbers (FITS cutouts in g, r, z). Whoever runs it must not be the reader.
#   PY load.py LIST.csv OUTFOLDER      LIST: id,ra,dec and, for planted fields, mass (suns of stars), distance (Mpc), east, north (arcsec from the middle)
# Three panels of the same sky, north up, east left, 210 arcsec wide: color; g and r added and smoothed to 3 arcsec; the same smoothed to 10 arcsec. Circle: 90 arcsec.
# One request a field, 3 s apart, stops at 403 or 429. Writes load_log.csv: which layer, how many colors, limit of brightness (3 errors, boxes of 10 arcsec, g) measured in the picture itself.
import sys,io,os,csv,time,subprocess,warnings,math,numpy as np
from astropy.io import fits; from scipy.ndimage import gaussian_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
warnings.filterwarnings('ignore'); H='https://www.legacysurvey.org/viewer/'; PIX=.6; N=350
def get(u):
    for k in range(3):
        p=subprocess.run(['curl','-s','-L','-m','60','-A','field-pictures/1.0',u,'-w','~~%{http_code}'],capture_output=True).stdout; b,c=p.rsplit(b'~~',1); c=c.decode(); time.sleep(3)
        if c in('403','429'): raise SystemExit('refused with '+c+': stop, nobody goes on today')
        if c=='200': return b
        if c=='500' and k: return b''                     # the server's answer for a place outside the survey (seen with G004: the plain picture is black there); asked twice
        time.sleep(2 if c=='500' else 20)
    return b''
def dwarf(mass,dist,east,north,re_pc=500.,gr=.3,rz=.1):    # round exponential disk, one sun of light in V for one sun of stars -> nanomaggies per NATIVE pixel (0.262 arcsec) in g, r, z; rows run south to north
    V=4.81-2.5*math.log10(mass)+5*math.log10(dist*1e5); g=V+.59*gr+.01; h=re_pc/(dist*1e6)*206265/1.678; y,x=np.mgrid[:N,:N]; q=np.hypot(x-(N-1)/2+east/PIX,y-(N-1)/2-north/PIX)*PIX; s=np.exp(-q/h)/(2*math.pi*h*h)*.262**2
    return [10**(-.4*(m-22.5))*s for m in(g,g-gr,g-gr-rz)],g,h*1.678
def color(a):                                             # the viewer's own recipe for g, r, z
    m,Q=.03,20; P=[(a[2],2.2),(a[1],3.4),(a[0],6.0)]; I=sum(np.maximum(0,p*s+m) for p,s in P)/3; f=np.arcsinh(Q*I)/math.sqrt(Q); I=I+(I==0)*1e-6; return np.clip(np.dstack([(p*s+m)*f/I for p,s in P]),0,1)
def limit(g):                                             # 3 errors, boxes of 10 arcsec, in magnitudes per square arcsecond: scatter of the box medians (stars and small galaxies hardly count)
    n=17; b=g[:N//n*n,:N//n*n].reshape(N//n,n,N//n,n).transpose(0,2,1,3).reshape(-1,n*n); v=np.array([np.median(x) for x in b if (x!=0).all()]); return 22.5-2.5*math.log10(3*1.4826*np.median(abs(v-np.median(v)))/.262**2) if len(v)>20 else float('nan')
def main(src,out):
    os.makedirs(out,exist_ok=True); p=os.path.join(os.path.dirname(os.path.abspath(src)),'load_log.csv'); new=not os.path.exists(p); log=open(p,'a'); new and log.write('id,layer,colors,limit\n')
    for r in csv.DictReader(open(src)):
        o=os.path.join(out,r['id']+'.jpg')
        if os.path.exists(o): continue
        done=False
        for lay in('ls-dr11','ls-dr10','ls-dr9'):
            b=get(H+f"fits-cutout?ra={r['ra']}&dec={r['dec']}&layer={lay}&pixscale={PIX}&size={N}&bands=grz")
            if b[:6]!=b'SIMPLE': continue
            a=np.nan_to_num(np.array(fits.open(io.BytesIO(b))[0].data,dtype='f8'))
            if a.shape!=(3,N,N) or (a[1]!=0).mean()<.6: continue
            good=[k for k in range(3) if (a[k]!=0).mean()>.6]; lim=limit(a[0]) if 0 in good else float('nan')
            if r.get('mass'):
                D,_,_=dwarf(float(r['mass']),float(r['distance']),float(r['east']),float(r['north'])); a=np.array([x+d*(x!=0) for x,d in zip(a,D)])
            s=np.zeros((N,N))
            for k in good:
                if k<2: m=np.median(a[k][a[k]!=0]); d=1.4826*np.median(abs(a[k][a[k]!=0]-m)); s+=(a[k]-m)/d
            f,ax=plt.subplots(1,3,figsize=(24,8.3)); ax[0].imshow(color(a),origin='lower')
            t=np.clip(s,None,np.median(s)+12*1.4826*np.median(abs(s-np.median(s))))      # bright stars are cut before the wide smoothing
            for x,q,w in((ax[1],s,2.1),(ax[2],t,7.1)): v=gaussian_filter(q,w); m=np.median(v); d=1.4826*np.median(abs(v-m)); x.imshow(v,origin='lower',cmap='gray_r',vmin=m-2*d,vmax=m+8*d)
            for x in ax: x.add_patch(plt.Circle(((N-1)/2,(N-1)/2),150,fill=False,color='orange',lw=1)); x.set_axis_off()
            f.suptitle(r['id'],fontsize=14); f.subplots_adjust(0,0,1,.96,.01,0); f.savefig(o,dpi=75); plt.close(f); log.write('%s,%s,%s,%.2f\n'%(r['id'],lay,''.join('grz'[k] for k in good),lim)); log.flush(); done=True; break
        if not done: log.write(r['id']+',no picture,,\n'); log.flush()
        if '--raw' in sys.argv and done: np.save(o[:-4]+'.npy',a)
if __name__=='__main__': main(*sys.argv[1:3])
