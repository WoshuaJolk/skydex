"""ztf_aperture.py: third measurement of the ZTF cut-outs of winter 2023-24. The same 2-pixel circle (2 arcsec) for the star and 6 to 7 field stars, no star-shape fit. Prints and writes the share of the 2019 light -> ztf_dips_aperture.csv"""
import glob,os,sys,csv,math,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
T='./'; TAB=[]
ra,de=24.165252,60.799093
g=[l.split('\t') for l in open(T+'data/gaia90.tsv') if l.strip() and not l.startswith('#')]; h=g[0]; g=[x for x in g[1:] if x[0].strip()[:1].isdigit() or x[0].strip()[:1]=='-']
ps=list(csv.DictReader(open(T+'data/ps1mean60.csv')))
P=[]
for r in ps:
    try: P.append((float(r['raMean']),float(r['decMean']),{b:float(r[b+'MeanPSFMag'] or 'nan') for b in 'gri'},int(r['nDetections'])))
    except ValueError: pass
P=[p for p in P if p[3]>10]
def ap(im,x,y,r=2.0,sk=(5,9)):
    yy,xx=np.indices(im.shape); d=np.hypot(xx-x,yy-y); w=np.clip(r+.5-d,0,1); a=(d>sk[0])&(d<sk[1])&np.isfinite(im); s=np.median(im[a]); sd=1.4826*np.median(np.abs(im[a]-s)); return np.nansum(w*(im-s)), sd*math.sqrt(w.sum())
out=[]
for f in sorted(glob.glob(T+'data/ztf/*.fits')):
    n=os.path.basename(f).split('_'); d=n[1]; b=n[3][1]
    if not(d[:4] in('2019','2020') or '20231101'<=d[:8]<='20240301') or b not in 'gr': continue
    with fits.open(f) as H: im=np.array(H[0].data,float); w=WCS(H[0].header)
    x,y=w.all_world2pix(ra,de,0); 
    # field stars: PS1 17-19.5 mag, more than 12 arcsec from the bright neighbour (east 23") and inside the frame
    cs=[]
    for a,c,m,_ in P:
        px,py=w.all_world2pix(a,c,0); mag=m[b]
        if not(16.5<mag<19.3) or not(8<px<im.shape[1]-9 and 8<py<im.shape[0]-9): continue
        if math.hypot(px-x,py-y)<4: continue
        nb=[1 for a2,c2,m2,_ in P if 0<math.hypot((a2-a)*math.cos(math.radians(c)),c2-c)*3600<7 and m2[b]<mag+2.0]
        if nb: continue
        q,e=ap(im,px,py); cs.append((a,mag,q*10**(.4*(mag-20)),e))
    q,e=ap(im,x,y); em=[ap(im,x,y0)[0] for y0 in(y-7,y+7)]
    out.append((d,b,q,e,cs,em,im.shape))
# per-star reference: median over images of star flux / image zero point
import collections
for b in 'gr':
    I=[o for o in out if o[1]==b]; ids=sorted({c[0] for o in I for c in o[4]}); 
    zp={o[0]:np.median([c[2] for c in o[4]]) for o in I}
    R=collections.defaultdict(list)
    for o in I:
        for c in o[4]: R[c[0]].append(c[2]/zp[o[0]])
    ref={k:np.median(v) for k,v in R.items() if len(v)>.7*len(I) and np.std(v)/np.median(v)<.12}
    Z={}
    for o in I: v=np.array([c[2]/ref[c[0]] for c in o[4] if c[0] in ref]); Z[o[0]]=(np.median(v),np.std(v)/np.median(v),len(v))
    base=np.median([o[2]/Z[o[0]][0] for o in I if o[0][:4]=='2019']); print(b,len(I),'images; field stars',len(ref),'base from',sum(o[0][:4]=='2019' for o in I))
    for o in I:
        if o[0]>'2023': z=Z[o[0]][0]; TAB.append((f'{o[0][:4]}-{o[0][4:6]}-{o[0][6:8]}',round(float('.'+o[0][8:]),5),b,round(100*o[2]/z/base,1),round(100*o[3]/z/base,1),Z[o[0]][2],round(float(Z[o[0]][1]),3))); print('  ',o[0][:8],b,'%6.1f +- %4.1f %%'%(100*o[2]/z/base,100*o[3]/z/base),'field scatter %.3f n %d'%Z[o[0]][1:],'7px above/below: %s'%' '.join('%.0f'%(100*x/z/base) for x in o[5]))
    v=[100*o[2]/Z[o[0]][0]/base for o in I if o[0][:4] in('2019','2020')]; print('   2019-20 scatter',np.std(v),len(v))

w=csv.writer(open('ztf_dips_aperture.csv','w')); w.writerow(['date','fraction_of_day','band','percent_of_2019','err_percent','field_stars','field_star_scatter']); w.writerows(sorted(TAB))
