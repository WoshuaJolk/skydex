"""Single-coordinate repeat search across additional TESS sectors."""
from photometry import *
import archive,field
from urllib.parse import urlencode
import io,zipfile

def get_record(row):
    raw=archive.get(row['url'],62000000)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        member=next(v for v in z.namelist() if v.endswith('.fits'))
        check(z.getinfo(member).file_size<62000000,'Large archive member')
        data=z.read(member)
    with fits.open(io.BytesIO(data)) as h:
        a=h[1].data
        check(int(h[0].header['SECTOR'])==row['sector'],'Sector')
        check(int(h[0].header['CAMERA'])==row['camera'] and int(h[0].header['CCD'])==row['ccd'],'Camera')
        flux=a['FLUX'].astype('<f4')
        fhash=hashlib.sha256(flux.tobytes()).hexdigest()
        if row.get('flux_sha256'):check(fhash==row['flux_sha256'],'Flux hash')
        t=a['TIME'].astype(float)-a['TIMECORR'].astype(float)
        flags=a['QUALITY'].astype(int)
        xy=WCS(h[2].header).all_world2pix([[row['ra'],row['dec']]],0)[0]
    return flux,t,flags,xy,fhash

def stats(row,artificial=None):
    f,t,q,xy,sha=get_record(row)
    if artificial is None:
        artificial=load('rates.csv').rate.iloc[:5].to_numpy()
    x,y=np.rint(xy).astype(int)
    z=f[:,y-3:y+4,x-3:x+4].astype(float)
    check(z.shape[1:]==(7,7),'Incomplete 7 by 7')
    cadence=int(np.rint(np.nanmedian(np.diff(t))*86400.))
    check(cadence in (200,600,1800),'Unexpected cadence')
    bad=(q!=0)|~np.isfinite(z).all((1,2))|(np.nanmin(z,axis=(1,2))<=-500.)
    idx=np.arange(10,len(t)-4)
    indices=idx[:,None]+np.arange(-10,5)
    ok=~bad[indices].any(1)&(np.abs((t[idx+4]-t[idx-10])*86400.-14.*cadence)<1.5)
    idx=idx[ok]
    if not len(idx):raise ValueError('No valid cadences')
    _,_,_,_,w=field.kernel()
    F=(z*w).sum((1,2))
    def variance(a):return ((np.maximum(a,0.)/158.4+.54)*(200./cadence)*w**2).sum((-2,-1))
    V=variance(z)
    positive,negative,*_=field.qstart(F,V,idx)
    phase=(t-Time(row['trigger_utc'],scale='utc').tdb.jd+2457000.)*86400.
    start=int(np.argmin(abs(phase)))
    event=idx==start
    if abs(phase[start])>cadence/2.:event[:]=False
    guard=(idx>=start-15)&(idx<=start+180)&(abs(phase[start])<=cadence/2.)
    trial=idx[~guard]
    score=positive[~guard]
    if len(score)==0:raise ValueError('Empty control set')
    top=np.argmax(score)
    sel=trial[score>=5]
    profile=0
    if len(sel):
        for pos in range(0,len(sel),250):
            a=sel[pos:pos+250]
            zs=z[a[:,None]+np.arange(-10,5)]
            shape=field.shape(zs,1)
            profile+=int(shape['profile'].sum())
    # A smooth fixed flux, no additional Poisson draw. These are nominal
    # sensitivity checks for 200 s data, not a flare recovery efficiency.
    add=0;success=0
    if cadence==200:
        dy,dx=np.mgrid[-3:4,-3:4]
        psf=gaussian(dx+x-xy[0],dy+y-xy[1])
        signal=artificial[:,None,None]*psf[None,:,:]
        sample=trial[::max(1,len(trial)//100)]
        stamps=z[sample[:,None]+np.arange(-10,5)].copy()
        stamps[:,10:]+=signal
        ia=(stamps*w).sum((-2,-1));iv=variance(stamps)
        highs=field.qstart(ia.T,iv.T,np.array([10]))[0][0]
        success=int(np.sum(highs>=5.));add=len(highs)
    return dict(**row,flux_sha256=sha,frames=len(f),cadence=cadence,x=xy[0],y=xy[1],
                pre=t[0],post=t[-1],event_score=float(positive[event][0]) if event.any() else np.nan,
                valid=len(trial),guard=int(guard.sum()),high=float(score[top]),low=float(negative[~guard].max()),
                high_time=t[trial[top]],n5=len(sel),profile=profile,added=add,recovered=success)

def failed_repeats():
    '''Check why the two slower-sector maxima do not resemble the candidate.'''
    d=load('recurrence.csv')
    p=load('failed-repeats.csv')
    for n,stamps in p.groupby('sector'):
        row=d[d.sector==n].iloc[0]
        z=stamps.iloc[:,2:].to_numpy(dtype='f4').reshape(15,7,7).astype(float)
        w=field.kernel()[-1]
        f=(z*w).sum((1,2))
        v=((np.maximum(z,0.)/158.4+.54)*(200./row.cadence)*w**2).sum((-2,-1))
        q=field.qstart(f,v,np.array([10]))[0][0]
        shape=field.shape(z[None,:,:,:],1)
        same(q,row.high,.0001,'Slow cadence maximum')
        check(not shape['profile'][0],'Unexpected profile pass')
        print(f"Sector {n} maximum Q {q:.3f}, minimum trigger correlation {shape['corr'][0]:.3f}, all-zero pixels {(z==0.).all(0).sum()}/49")

def verify():
    saved=load('recurrence.csv')
    for row in saved.to_dict('records'):
        result=stats(row)
        for key in ['event_score','valid','guard','high','low','n5','profile','added','recovered']:
            same(result[key],row[key],.0001,'Repeat '+key)
        print('Repeated sector',row['sector'])
if __name__=='__main__':verify()
