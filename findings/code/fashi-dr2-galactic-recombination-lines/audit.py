"""Catalog test of Galactic recombination lines in the FAST extragalactic list.

python audit.py --cache /path/to/cache
With no --write it compares all tables against the release. No raw spectra.
"""
from pathlib import Path
import argparse
import hashlib
import urllib.request
import json
import numpy as np
import pandas as pd
from scipy.constants import Rydberg, m_e, m_p, c, physical_constants
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord, LSRK
import astropy.units as u

HERE = Path(__file__).resolve().parent
INPUTS = {
    "dr1.csv": ("https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv",
                "e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6"),
    "dr2.csv": ("https://nadc.china-vo.org/res/file_upload/download?id=1538184",
                "9c612acac23776b99630f72330f818ca01b6e76517d0107a7872b056b703db4a"),
    "wise.csv": ("https://astro.phys.wvu.edu/wise/catalog/WISE_HII_V3.0.csv",
                 "a1c78ce39afa4e6b8f3e0ed7361d8487f0d235257a15abe5fcda6f0d267856eb"),
}
C = c / 1000  # km/s
ALPHA_MASS = physical_constants["alpha particle mass"][0]
C12_MASS = 12*physical_constants["atomic mass constant"][0] - 6*m_e
NU21 = 1420.405751  # MHz
S235 = "G173.599+02.803"
TOL = 15.  # km/s
RADIUS = 3.  # arcminutes
WMAX = 60.  # km/s

def source(cache, name):
    path = cache / name
    url, want = INPUTS[name]
    if not path.is_file():
        print("Downloading", name, flush=True)
        with urllib.request.urlopen(url, timeout=180) as handle:
            payload = handle.read(60_000_000)
        if hashlib.sha256(payload).hexdigest() != want:
            raise RuntimeError("Unexpected data or new version for " + name)
        cache.mkdir(exist_ok=True, parents=True)
        path.write_bytes(payload)
    elif hashlib.sha256(path.read_bytes()).hexdigest() != want:
        raise RuntimeError("Input version changed for " + name)
    return path

def ladder(dn=(1, 2), mass=m_p, high=1422.84):
    # Reduced nuclear mass Rydberg formula. Ignore hyperfine structure.
    scale = Rydberg * c / (1 + m_e/mass) / 1e6
    lines = {}
    for step in dn:
        for n in range(140, 440):
            nu = scale * (1/n**2 - 1/(n+step)**2)
            if 1305.5 <= nu <= high:
                suffix = 'abg'[step-1] if step<=3 else f'_dn{step}'
                lines[f"H{n}{suffix}"] = nu
    return np.array(list(lines)), np.array(list(lines.values()))

def lsr_delta(pos):
    # Independently mutable sky-longitude controls retain each observed pointing.
    n = len(pos)
    dummy = SkyCoord(ra=pos.ra, dec=pos.dec, distance=np.ones(n)*u.pc,
                     pm_ra_cosdec=np.zeros(n)*u.mas/u.yr, pm_dec=np.zeros(n)*u.mas/u.yr,
                     radial_velocity=np.zeros(n)*u.km/u.s)
    return dummy.transform_to(LSRK()).radial_velocity.to_value(u.km/u.s)

def read_wise(cache):
    w = pd.read_csv(source(cache,'wise.csv'), low_memory=False)
    w = w[w.VLSR.notna()].reset_index(drop=True)
    pos = SkyCoord(w["RA (J2000)"], w["Dec (J2000)"], unit="deg")
    v = w[['VLSR','VLSR2','VLSR3','VLSR4']].to_numpy(float)
    widths = w[['FWHM','FWHM2','FWHM3','FWHM4']].to_numpy(float)
    assert len(w)==2510 and np.isfinite(v).sum()==2728
    assert w.WISE_Name.is_unique and (w.Catalog=="K").all()
    return w,pos,v,widths

def read_fast(cache, release):
    is_dr1 = release == 1
    df = pd.read_csv(source(cache,f"dr{release}.csv"), skiprows=[1] if is_dr1 else None)
    df = df.rename(columns={"ID_FASHI":"fashi_id", "Name":"name","cz":"v_opt",
                            "F_peak":"F_peak_bf","SNR":"snr","v_radio":"v_rad"})
    assert df.fashi_id.is_unique and len(df)==(41741 if is_dr1 else 156411)
    # Two independent velocity conventions in the survey tables.
    for nu in (NU21/(1+df.v_opt/C), NU21*(1-df.v_rad/C)):
        assert np.max(np.abs(nu-df.freq)) < 0.0001
    pos = SkyCoord(df.ra,df.dec,unit="deg")
    return df,pos

def geometry(x, hubs, radius):
    cat = cKDTree(x.cartesian.xyz.value.T)
    return nearby(cat,hubs,radius)

def nearby(tree, hubs, radius):
    yy = hubs.cartesian.xyz.value.T
    dist = tree.sparse_distance_matrix(cKDTree(yy),2*np.sin(np.deg2rad(radius/120)),
                                       output_type="coo_matrix")
    sep = np.rad2deg(2*np.arcsin(dist.data/2))*60
    o = np.lexsort((dist.col,dist.row))
    return dist.row[o],dist.col[o],sep[o]

def best(freq, delta, vel, nu):
    n = len(freq)
    vrad = C*(1-freq[:,None]/nu[None,:]) + delta[:,None]
    residual = vrad[:,:,None] - vel[:,None,:]
    residual[~np.isfinite(residual)] = np.inf
    line,component = np.unravel_index(
        np.argmin(abs(residual).reshape(n, len(nu)*4),axis=1), (len(nu),4))
    pick = np.arange(n)
    return line,component,vrad[pick,line],residual[pick,line,component]

def evaluate(d, pos, wise, release):
    w, hubs, vel, widths = wise
    i,j,sep = geometry(pos,hubs,8.)
    offsets = lsr_delta(pos[i])
    f = d.freq.to_numpy()[i]
    lines, nu = ladder(high=1419.5 if release==1 else 1422.84)
    l,k,v,r = best(f,offsets,vel[j],nu)
    a = d.iloc[i].reset_index(drop=True)
    cat = pd.DataFrame(dict(
        dr=release, fashi_id=a.fashi_id, name=a.name, ra_deg=a.ra, dec_deg=a.dec,
        wise=w.WISE_Name.to_numpy()[j], sep_arcmin=sep,
        component=k+1, reference=w.Author.to_numpy()[j], reference_lines=w.Lines.to_numpy()[j],
        ref_lsr=vel[j,k], ref_fwhm=widths[j,k],
        v_opt_hi=a.v_opt, freq_mhz=f, freq_err_mhz=a.freq_err,
        w50_hi=a.W_50, w50_err=a.W_50_err, peak_mjy=a.F_peak_bf, snr_table=a.snr,
        transition=lines[l], rest_mhz=nu[l], lsr_delta=offsets, v_lsr=v, dv=r,
        v_err_quoted=C*a.freq_err/nu[l], width_if_radio=a.W_50*NU21/nu[l],
        width_if_optical=a.W_50*(f/NU21)**2*NU21/nu[l],
        tabulated_distance_mpc=a.distance,
        tabulated_log_hi=a.log10Mass if release==1 else a.mass))
    cat['pass_pair'] = (sep<=RADIUS)&(abs(r)<=TOL)&(a.W_50<=WMAX)
    cat['inside_wise'] = sep*60 <= w.Radius.to_numpy()[j]
    # Tie rule: nearest accepted centre; smaller absolute dv only breaks exact ties.
    cat['selected'] = False
    selected = take(cat)
    cat.loc[selected.index,'selected'] = True
    ntrans = selected.groupby('wise').transition.nunique()
    cat['transitions_at_hub'] = cat.wise.map(ntrans).fillna(0).astype(int)
    return cat

def take(cat, radius=RADIUS, width=WMAX, tol=TOL, inside=False):
    ok = (cat.sep_arcmin<=radius)&(cat.w50_hi<=width)&(abs(cat.dv)<=tol)
    if inside:
        ok &= cat.inside_wise
    return (cat[ok].assign(absdv=abs(cat.dv)).sort_values(
        ['fashi_id','sep_arcmin','absdv','wise']).drop_duplicates('fashi_id').drop(columns='absdv'))

def counts(cat):
    nt = cat.groupby('wise').transition.nunique()
    return dict(rows=len(cat),regions=len(nt),multi_regions=int((nt>=2).sum()),
                multi_rows=int(cat.wise.isin(nt[nt>=2].index).sum()),
                max_distinct=int(nt.max()) if len(nt) else 0)

def score(i,j,dist,idx,ok,nlines):
    valid = np.flatnonzero(ok)
    if not len(valid):
        return (0,0,0)
    bysep = valid[np.argsort(dist[valid])]
    rows = bysep[np.unique(i[bysep],return_index=True)[1]]
    codes = np.unique(j[rows]*nlines+idx[rows])
    n = np.unique(codes//nlines,return_counts=True)[1]
    return (int(len(rows)),int((n>=2).sum()),int(n.max()))

def alternatives(cat,wise):
    # Screen for plausible blends. Reduced-mass approximation only, without
    # species-specific structure. Enumerate coincidences, no intensity model.
    a = cat[(cat.dr==2)&(cat.sep_arcmin<=RADIUS)&(cat.w50_hi<=WMAX)]
    w,hubs,vel,_=wise
    reference=vel[pd.Index(w.WISE_Name).get_indexer(a.wise)]
    assert np.array_equal(a.ref_lsr,reference[np.arange(len(a)),a.component.to_numpy()-1])
    rows=[]
    for species,mass,first in [('H',m_p,3),('He',ALPHA_MASS,1),('C',C12_MASS,1)]:
        for dn in range(first,11):
            tags,nu=ladder(dn=(dn,),mass=mass)
            for tag,rest in zip(tags,nu):
                model=C*(1-a.freq_mhz/rest)+a.lsr_delta
                for i,comp in zip(*np.where(abs(model.to_numpy()[:,None]-reference)<=TOL)):
                    k=a.index[i]
                    rows.append(dict(fashi_id=a.fashi_id[k],wise=a.wise[k],
                        assigned=a.transition[k],selected=bool(a.selected[k]),
                        species=species,dn=dn,line=species+tag[1:],rest_mhz=rest,
                        component=comp+1,v_lsr=model[k],ref_lsr=reference[i,comp],
                        dv=model[k]-reference[i,comp]))
    return pd.DataFrame(rows)

def controls(d,pos,wise):
    # Run the entire DR2 ladder, no fixed choice of transition or WISE target.
    w,hubs,vel,_ = wise
    tags,nu = ladder()
    nf = len(nu)
    freq = d.freq.to_numpy()
    width = d.W_50.to_numpy()
    tree = cKDTree(pos.cartesian.xyz.value.T)
    i,j,sep = nearby(tree,hubs,RADIUS)
    fixed = lsr_delta(pos[i])
    ctl = []
    def test(kind,trial,line,dv,swidth=width[i],ii=i,jj=j,dist=sep,nlines=nf):
        s = score(ii,jj,dist,line,(np.abs(dv)<=TOL)&(swidth<=WMAX),nlines)
        ctl.append((kind,trial,*s))
    lin,_,_,r = best(freq[i],fixed,vel[j],nu)
    test('measured',0,lin,r)
    li,_,_,dv = best(freq[i],np.zeros_like(fixed),vel[j],nu)
    test('omit_LSRK',0,li,dv)
    for label,rest in [('He',ladder(mass=ALPHA_MASS)[1]),('C',ladder(mass=C12_MASS)[1]),
                       ('H_gamma',ladder(dn=(3,))[1])]:
        li,_,_,dv = best(freq[i],fixed,vel[j],rest)
        test(label,0,li,dv,nlines=len(rest))
    # Shift all line frequencies together. Same candidate points and sky velocities.
    for shift in np.r_[-np.arange(1,101),np.arange(1,101)] * 0.10:
        li,_,_,dv = best(freq[i],fixed,vel[j],nu+shift)
        test('offset_MHz',round(shift,2),li,dv)
    # Shift each entire HII list along Galactic longitude, preserving sky latitude.
    gl = hubs.galactic
    for shift in np.r_[-np.arange(1,51),np.arange(1,51)] * 0.1:
        fake = SkyCoord(l=(gl.l.deg+shift)*u.deg,b=gl.b,frame='galactic').icrs
        a,b,rsep = nearby(tree,fake,RADIUS)
        li,_,_,dv = best(freq[a],lsr_delta(pos[a]),vel[b],nu)
        test('longitude_deg',round(shift,2),li,dv,width[a],a,b,rsep)
    for shift in np.r_[-np.arange(1,51),np.arange(1,51)] * 0.1:
        fake = SkyCoord(ra=(hubs.ra.deg+shift/np.cos(hubs.dec.rad))*u.deg,dec=hubs.dec)
        a,b,rsep = nearby(tree,fake,RADIUS)
        li,_,_,dv = best(freq[a],lsr_delta(pos[a]),vel[b],nu)
        test('projected_RA_deg',round(shift,2),li,dv,width[a],a,b,rsep)
    # Keep each measured sky pattern intact. Assign whole independent rows of
    # WISE velocities from the same 30-degree longitude bin, without replacement.
    rng = np.random.default_rng(271828)
    blocks = (gl.l.deg//30).astype(int)
    sets = [(np.where(blocks==k)[0],np.flatnonzero(blocks[j]==k)) for k in np.unique(blocks[j])]
    # Cycle all distinct hub velocities together per region, including repeated lines.
    for q in range(2000):
        m = j.copy()
        for base, loc in sets:
            m[loc] = rng.permutation(base)[np.searchsorted(base,j[loc])]
        li,_,_,dv = best(freq[i],fixed,vel[m],nu)
        test('WISE_velocity_shuffle',q+1,li,dv)
    # Frequency & width permutations within |b| bins. All positional matches stay
    # intact; each repeated row maps to the same replacement. Keeps line clustering
    # in the global spectrum but breaks it within individual fields.
    galb = np.abs(pos.galactic.b.deg)
    band = np.digitize(galb,[1.,3.,5.,10.,20.])
    groups = [(np.flatnonzero(band==k),np.flatnonzero(band[i]==k))
              for k in np.unique(band[i])]
    for q in range(5000):
        f = i.copy()
        for pool,loc in groups:
            uniq,inv = np.unique(i[loc],return_inverse=True)
            f[loc] = rng.choice(pool,len(uniq),replace=False)[inv]
        li,_,_,dv = best(freq[f],fixed,vel[j],nu)
        test('frequency_width_shuffle',q+1,li,dv,width[f])
    return pd.DataFrame(ctl,columns=['test','trial','rows','multi_regions','max_distinct'])

def summary(control):
    result={}
    for k,frame in control.groupby('test'):
        result[k] = dict(trials=len(frame))
        for field in ['rows','multi_regions','max_distinct']:
            x = frame[field]
            result[k][field] = {'min':int(x.min()), 'mean':round(float(x.mean()),5),
                                'max':int(x.max()), 'equal_or_more':int((x>=control[field][0]).sum())}
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=Path('fashi-rrl-inputs'))
    parser.add_argument('--write',action='store_true',help='Create derived tables beside this script')
    args=parser.parse_args()
    wise=read_wise(args.cache)
    tabs=[]; results={}
    for dr in (1,2):
        d,pos=read_fast(args.cache,dr)
        cat=evaluate(d,pos,wise,dr)
        tabs.append(cat)
        cut=cat[cat.sep_arcmin<=RADIUS]
        results[f'DR{dr}']={'total':len(d),'spatial_pairs':len(cut),
                            'spatial_rows':cut.fashi_id.nunique(), 'matched':counts(take(cat)),
                            'sensitivity':{}}
        for radius,width,tol in [(1.5,60,15),(6,60,15),(3,50,15),(3,60,10),
                                 (3,60,5),(3,60,3),(3,50,5),(1.5,50,5),(3,90,20)]:
            t=take(cat,radius,width,tol)
            results[f'DR{dr}']['sensitivity'][f'{radius} arcmin W{width} tol{tol}']=dict(
                counts(t),S235_rows=int((t.wise==S235).sum()))
        if dr==2:
            rrl=take(cat)
            centre=rrl[rrl.wise==S235].sort_values("transition")
            assert centre.transition.tolist()==["H167a","H168a","H169a","H170a"]
            assert np.all(np.abs(centre.ref_lsr+23.07)<1e-5)
            outside=cat[(cat.wise==S235)&cat.inside_wise&(cat.sep_arcmin>RADIUS)
                        &(cat.w50_hi<=WMAX)&(abs(cat.dv)<=TOL)]
            off=centre[['ra_deg','dec_deg']].to_numpy()
            sc=SkyCoord(off[:,0],off[:,1],unit='deg')
            pair=sc[:,None].separation(sc).arcsec[np.triu_indices(len(sc),1)]
            results['S235']=dict(
                ids=centre.fashi_id.tolist(),other_ids=outside.fashi_id.tolist(),
                max_residual=round(float(abs(centre.dv).max()),4),
                span=round(float(np.ptp(centre.v_lsr.to_numpy())),4),
                max_sep=round(float(centre.sep_arcmin.max()),4),
                pair_arcsec=[round(float(pair.min()),2),round(float(pair.max()),2)],
                sum_apparent_Msun=round(float((10**centre.tabulated_log_hi).sum())))
            trials=controls(d,pos,wise)
            results['controls']=summary(trials)
            assert trials.iloc[0]['rows']==len(rrl)
    table=pd.concat(tabs,ignore_index=True)
    use=table.selected
    blend = alternatives(table,wise)
    six=table[use & (table.wise==S235)]
    v0=np.average(six.v_lsr,weights=six.v_err_quoted**-2)
    fig12=SkyCoord(85.24,35.86,unit='deg')
    h167=six[six.transition=='H167a'].iloc[0]
    observed=SkyCoord(h167.ra_deg,h167.dec_deg,unit='deg')
    gbt=SkyCoord('05:41:02.76 +35:51:06.48',unit=(u.hourangle,u.deg))
    dist=sc.separation(gbt).arcsec
    results['S235']['combined']=dict(
        v_lsr=round(float(v0),4),
        formal_chi2_5df=round(float((((six.v_lsr-v0)/six.v_err_quoted)**2).sum()),4),
        fig12_sep_arcsec=round(float(observed.separation(fig12).arcsec),3),
        fig12_freq_offset_khz=round(float((h167.freq_mhz-1399.43458)*1000),3),
        gbt_alpha_separation_arcsec=[round(float(dist.min()),2),round(float(dist.max()),2)])
    txt=results.copy()
    manifest=json.dumps(txt,sort_keys=True,indent=2,allow_nan=False)+'\n'
    print(manifest)
    for filename,data in {'matches.csv':table[use].to_csv(index=False,float_format='%.6f'),
                          'trials.csv':trials.to_csv(index=False,float_format='%.2f'),
                          'alternatives.csv':blend.to_csv(index=False,float_format='%.6f'),
                          'all_pairs.csv':table.to_csv(index=False,float_format='%.6f'),
                          'summary.json':manifest}.items():
        file=HERE/filename
        if args.write: file.write_text(data,encoding='utf8')
        elif file.read_text(encoding='utf8')!=data:
            raise RuntimeError(f'Output changed: {filename}. Compare package versions and precision.')
        else: print(filename, 'reproduced')
if __name__=="__main__":
    main()
