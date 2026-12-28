"""Independent checks of the position and the IPN map."""
from photometry import *
import photometry
def gaia():
    z=pd.read_csv(base/'gaia.csv',dtype={'source_id':str})
    d=Time(trigger).jyear-2016.
    z['ra']+=z.pmra.fillna(0.)*d/3.6e6/np.cos(np.deg2rad(z.dec))
    z['dec']+=z.pmdec.fillna(0.)*d/3.6e6
    z['x'],z['y']=wcs.all_world2pix(z.ra,z.dec,0)
    b=z.bp_rp.fillna(1.).clip(-.2,3.5)
    z['tm']=z.phot_g_mean_mag-.00522555*b**3+.0891337*b**2-.633923*b+.0324473
    z['prediction']=10**((20.44-z.tm)/2.5)
    return z
def tie(j=0):
    field=gaia()
    zz=np.loadtxt(base/f'stars{j}.csv',delimiter=',')
    cand=field[(field.tm.between(9.,14.9))&(field.ruwe.fillna(1)<2.)&(field.phot_variable_flag!='VARIABLE')&((field.x-tx)**2+(field.y-ty)**2>9.)]
    rows=[]
    for a in cand.itertuples(index=False):
        x,y=a.x,a.y;ix,iy=int(np.rint(x)),int(np.rint(y))
        if y+1>=513:continue
        loc=field[(abs(field.x-x)<6.)&(abs(field.y-y)<6.)&(field.source_id!=a.source_id)&np.isfinite(field.prediction)]
        conf=(loc.prediction*np.exp(-((loc.x-x)**2+(loc.y-y)**2)/1.7)).sum()/a.prediction
        if conf>.25:continue
        i=iy-ty+48;j0=ix-tx+48
        img=zz[i-2:i+3,j0-2:j0+3]
        if img.shape!=(5,5) or np.min(img)<0 or np.max(img)>62000:continue
        gy,gx=np.mgrid[-2:3,-2:3]
        op=photometry.PRF(g,x,y)
        blend=np.zeros_like(img)
        for b in loc.itertuples(index=False):blend+=op(gx+ix-b.x,gy+iy-b.y)*b.prediction
        for kind,template in [('isolated',None),('neighbors',blend)]:
            f=photometry.fitprf(img,op,np.sqrt(.54+np.maximum(img,0.)/158.4),template,x-ix,y-iy)
            rows.append(dict(k=j,kind=kind,id=a.source_id,x=x,y=y,dx=f['fx']+ix-x,dy=f['fy']+iy-y,tm=a.tm,zp=a.tm+2.5*np.log10(f['flux']) if f['flux']>0 else np.nan,rms=f['frac_rms'],conf=conf))
    r=pd.DataFrame(rows)
    r['ok']=(r.conf<.12)&(r.rms<.10)&r.zp.between(19.90,20.90)&(abs(r.dx)<.25)&(abs(r.dy)<.25)
    for kind in r.kind.unique():
        for i in range(3):
            s=r[(r.kind==kind)&r.ok][['dx','dy','zp']]
            if len(s)<4:break
            delta=abs(r[['dx','dy','zp']]-s.median())
            inside=(delta<=np.maximum(mad(s.to_numpy(),axis=0)*3.5,[.08,.08,.15])).all(axis=1)
            r.loc[(r.kind==kind)&~inside,'ok']=False
    return r
def angles():
    anchors=pd.concat([tie(j) for j in [0,1,-1]],ignore_index=True)
    record=load('stars.csv')
    same(anchors[['dx','dy','zp']],record[['dx','dy','zp']],.00005,'Star calibration')
    same(anchors.ok,record.ok,0,'Star selections')
    print(anchors[anchors.ok].groupby(['k','kind']).agg({'dx':['size','mean','std'],'dy':['mean','std'],'zp':['median','std']}).round(4).to_string())
    selected=anchors[(anchors.k==0)&anchors.ok&(anchors.kind=='neighbors')]
    return selected
def measure(anchor):
    f,q,t,x,y,c=stamps()
    shift=anchor[['dx','dy']].mean().to_numpy()
    candidates=[];primary=None
    for r in [3,4,2]:
        for quadratic in [False,True]:
            op=photometry.Joint(g,x,y,r=r,quadratic=quadratic)
            for scheme in [0,1]:
                d,v=photometry.images(f[c-10:c+5],scheme)
                for channels in [(0,1),(0,),(1,)]:
                    z=op.measure(d,v,channels)
                    center=np.array([tx+z['ux'],ty+z['uy']])
                    ra1,de1=wcs.all_pix2world([center-shift],0)[0]
                    row=dict(radius=r,quadratic=quadratic,scheme=scheme,channels=str(channels),x=center[0],y=center[1],ra=ra1,dec=de1,**z)
                    if primary is None:primary=row
                    candidates.append(row)
    p=pd.DataFrame(candidates)
    p['diff']=SkyCoord(primary['ra'],primary['dec'],unit='deg').separation(SkyCoord(p.ra,p.dec,unit='deg')).arcsec
    print('Fit',p.iloc[:3][['radius','channels','ra','dec','ux','uy','ex','ey','first','tail','chi','ndof']].round(6).to_string(index=False))
    print('Max alternate model shift',p[p.channels=='(0, 1)']['diff'].max())
    same(p[['ra','dec']],load('position.csv')[['ra','dec']],.000002,'Alternate positions')
    z=gaia()
    z['r']=SkyCoord(primary['ra'],primary['dec'],unit='deg').separation(SkyCoord(z.ra,z.dec,unit='deg')).arcsec
    z=z.sort_values('r').iloc[:40].copy();v0=[]
    op=photometry.Joint(g,x,y,r=3);d,v=photometry.images(f[c-10:c+5])
    for r in z.itertuples(index=False):
        m=np.array([r.x-tx,r.y-ty])+shift
        _,chi,amp,err=op.measure(d,v,near=m,mode='fixed')
        v0.append(chi-primary['chi'])
    z['dchi']=v0
    same(z[['r','dchi']],load('neighbors.csv')[['r','dchi']],.1,'Gaia positions')
    print(z[['source_id','ra','dec','r','phot_g_mean_mag','bp_rp','dchi']].head(4).round(4).to_string(index=False))
    return primary

def nested(ra,dec,n):
    # Standard HEALPix equatorial NESTED indexing at the measured direction.
    z=np.sin(np.deg2rad(dec))
    check(abs(z)<=2/3,'Polar branch not required at this position')
    jp=int(n*(.5+ra/90.-.75*z))
    jm=int(n*(.5+ra/90.+.75*z))
    a=jp//n;b=jm//n
    face=a|4 if a==b else (a if a<b else b+8)
    def spread(x):
        return sum(((x>>j)&1)<<(2*j) for j in range(int(np.log2(n))))
    return int(face*n*n+spread(jm%n)+2*spread(n-1-jp%n))
def moc():
    center=load('position.csv').iloc[0]
    m=pd.concat([load(f'map-{i}.csv') for i in [1,2,3]],ignore_index=True)
    uniq=m.uniq.to_numpy(dtype=np.int64);density=m.density.to_numpy()
    orders=(np.floor(np.log2(uniq)/2.)-1).astype(int)
    nside=1<<orders
    raw=uniq-4*nside*nside
    area=4.*np.pi/(12.*nside**2)
    mass=area*density
    match=np.zeros(len(raw),bool)
    for k in np.unique(orders):
        sel=orders==k
        here=nested(center.ra,center.dec,1<<int(k))
        match[sel]=raw[sel]==here
    assert match.sum()==1
    den=density[match][0]
    rank=mass[density>=den].sum()
    sort=np.argsort(-density)
    area90=area[sort][:np.searchsorted(np.cumsum(mass[sort]),.9)+1].sum()*(180./np.pi)**2
    print('MOC rank',rank,'probability normalization',mass.sum(),'area90',area90,'relative',den/density.max(),'UNIQ',uniq[match][0])
    expected=load('moc.csv').iloc[0]
    same([rank,area90,uniq[match][0]],[expected['rank'],expected.area90,expected.uniq],.000003,'IPN map')

def run():
    a=angles()
    z=measure(a)
    moc()
    b=load('field.csv')
    d=SkyCoord(z['ra'],z['dec'],unit='deg').separation(SkyCoord(b.ra,b.dec,unit='deg')).arcsec
    same(d,b.distance,.0001,'Crossmatch distances')
    for name,r in b.groupby('survey'):
        print(f'{name} nearest {r.distance.min():.2f} arcsec')
    return z
if __name__=='__main__':run()
