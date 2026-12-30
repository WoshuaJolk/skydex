"""Forced flux at each reported position with the supplied Rubin PSF and variance.
Reads local FITS files, or retrieves them from Fink. Run after orbit.py for the figure.
"""
import csv,json
from pathlib import Path
from urllib.request import urlopen
from astropy.io import fits
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares

here=Path(__file__).resolve().parent
with (here/"parent.csv").open() as f:
    targets=list(csv.DictReader(f))[-3:]
kinds=["Science","Template","Difference"]
results=[]
panels={}
for i,row in enumerate(targets):
    for kind in kinds:
        file=Path(f"{kind}{i}.fits")
        if not file.exists():
            url="https://api.lsst.fink-portal.org/api/v1/cutouts?diaSourceId="+row["source_id"]+"&kind="+kind+"&output-format=FITS"
            with urlopen(url,timeout=90) as r:
                file.write_bytes(r.read())
        with fits.open(file) as hd:
            h=hd[0].header
            data=hd[0].data.astype(float)
            assert hd["UNCERT"].header['UTYPE']=='VarianceUncertainty' and h['BUNIT']=='nJy'
            var=hd["UNCERT"].data.astype(float)
            psf=hd["PSFIMAGE"].data.astype(float)
        assert max(abs(h['CRVAL1']-float(row['ra_deg'])),abs(h['CRVAL2']-float(row['dec_deg'])))<1e-7
        assert np.isfinite(data+var).all() and var.min()>0
        y,x=np.indices(data.shape)
        x=x-h["CRPIX1"]+1
        y=y-h["CRPIX2"]+1
        def model(dx=0,dy=0):
            return map_coordinates(psf,[y-dy+(psf.shape[0]-1)/2,x-dx+(psf.shape[1]-1)/2],order=3)
        def measure(dx=0,dy=0,mask=None):
            p=model(dx,dy)
            A=np.stack([p,np.ones_like(p)],axis=-1)
            w=1/var if mask is None else mask/var
            cov=np.linalg.inv(np.einsum('ija,ij,ijb->ab',A,w,A))
            a,b=cov@np.einsum('ija,ij->a',A,w*data)
            return a,b,np.sqrt(cov[0,0]),(data-a*p-b)/np.sqrt(var)
        amp,bg,err,res=measure()
        # Removing the brightest central pixel tests sensitivity to a single spike.
        ind=np.argmax(np.where(x*x+y*y<16,data,-np.inf))
        flux,_,se,_=measure(mask=np.arange(data.size).reshape(data.shape)!=ind)
        info=dict(utc=row["utc"][:10],kind=kind,flux_nJy=float(amp),sigma_nJy=float(err),
                  snr=float(amp/err),masked_snr=float(flux/se),
                  central_residual_rms=float(np.mean(res[x*x+y*y<=25]**2)**.5))
        if kind!="Template":
            fit=least_squares(lambda d:measure(*d)[3].ravel(),[0,0],bounds=(-2,2))
            info["shift_pixels"]=float(np.linalg.norm(fit.x))
        results.append(info)
        print(i,kind,round(amp,1),round(amp/err,2),round(flux/se,2),round(info['central_residual_rms'],2),round(info.get('shift_pixels',0),3))
        panels[i,kind]=(data-bg)/np.sqrt(var)
Path("image_results.json").write_text(json.dumps(results,indent=2)+"\n")

# Use the same scale for every image panel, in units of the supplied pixel error.
def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    from matplotlib.ticker import FixedLocator
    from matplotlib.lines import Line2D
    stats=json.loads(Path("orbit_results.json").read_text())
    trials=stats['tests']['uniform']['held_out']
    ink,teal,rust,gray="#122e40","#007c77","#bc4f18","#516675"
    plt.rcParams.update({"font.size":12,"text.color":ink,"axes.labelcolor":ink,"xtick.color":gray,
                         "ytick.color":ink,"font.family":"DejaVu Sans"})
    fig=plt.figure(figsize=(12,5.65),facecolor="white")
    fig.text(.034,.925,"July 2026 prediction errors",weight='bold',size=17)
    fig.text(.034,.865,"Fit 13 MPC positions plus one July night.",size=12)
    fig.text(.034,.815,"Each dot tests one of the other two nights.",size=12)
    ax=fig.add_axes([.132,.271,.322,.46])
    for k,r in enumerate(targets):
        vals=[v['miss'] for v in trials if v['anchors']==[r['utc'][:10]]]
        y=2-k
        ax.plot([0,.43],[y,y],color='#dce6e8',lw=1,zorder=0)
        ax.plot(vals,[y]*2,'o',color=teal,ms=9)
        for i,value in enumerate(vals):
            ax.text(value,y+.185,f"{value:.2f}″",ha="center",color=teal,weight='bold',size=11)
    ax.set(xlim=(-.012,.45),ylim=(-.32,2.58),yticks=[0,1,2],yticklabels=["Use Jul 14","Use Jul 13","Use Jul 9"])
    ax.xaxis.set_major_locator(FixedLocator([0,.1,.2,.3,.4]))
    ax.set_xlabel("Separation from prediction (arcsec)",labelpad=9,size=11)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.tick_params(length=0,pad=7)
    fig.text(.034,.069,"Closest match from 54 other alerts",size=11.5,color=gray)
    fig.text(.452,.069,"12.6″",ha="right",weight="bold",size=14,color=rust)
    fig.add_artist(Line2D([.496,.496],[.06,.946],lw=1,color="#cfdbdf",transform=fig.transFigure))
    fig.text(.532,.925,"Rubin images at each detection",weight='bold',size=17)
    x0=.647
    width=.098
    height=width*12/5.65
    for i,row in enumerate(targets):
        y0=.634-i*(height+.018)
        fig.text(.533,y0+height*.5,["Jul 9","Jul 13","Jul 14"][i],va='center',weight='bold',size=12)
        for k,kind in enumerate(kinds):
            xp=x0+k*(width+.013)
            if i==0:fig.text(xp+width/2,.861,kind,ha="center",size=11)
            ax=fig.add_axes([xp,y0,width,height])
            ax.imshow(panels[i,kind],vmin=-2.5,vmax=3.5,cmap='gray',interpolation="nearest",origin="lower")
            ax.set_axis_off()
            ax.add_patch(Circle((14.5,14.5),6.25,fill=False,edgecolor="#61e5cf",lw=1.05))
    fig.text(.532,.069,"Each cutout spans about 6″. Brighter pixels are positive.",size=10,color=gray)
    fig.savefig("figure.webp",dpi=125,pil_kwargs={"quality":87,"method":6})
    plt.close(fig)
if Path("orbit_results.json").exists():
    figure()
