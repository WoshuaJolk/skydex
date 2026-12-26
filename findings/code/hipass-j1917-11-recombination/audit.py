"""Test the H167α interpretation of HIPASS J1917+11 against unstacked data."""
import argparse
from scipy.ndimage import map_coordinates
import hashlib
import json
import warnings
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import SkyCoord, LSRK, search_around_sky
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.constants import c, m_e, m_p, Rydberg, physical_constants as pc

from archive import downloads, first_table, pointings

HERE = Path(__file__).resolve().parent
C, HI = c/1000, 1420.40575177
NAME, NEBULA = "J1917+11", "G046.495-00.241"
N = np.array([166, 167, 168])
COUNTS = dict(hip=4315, hipn=1002, sigg=319, glostar=244, hzn=77, alfazoa=403,
              ezoa=170, noir=262)


def frequency(n, k=1, mass=m_p):
    return c * Rydberg / (1 + m_e/mass) / 1e6 * (1/n**2 - 1/(n+k)**2)


def lsr(p):
    z = np.zeros(p.shape)
    bary = SkyCoord(ra=p.ra, dec=p.dec, distance=(z+1)*u.pc,
                    pm_ra_cosdec=z*u.mas/u.yr, pm_dec=z*u.mas/u.yr,
                    radial_velocity=z*u.km/u.s)
    return bary.transform_to(LSRK()).radial_velocity.to_value(u.km/u.s)


def coord(t):
    return SkyCoord(t.RAJ2000.tolist(), t.DEJ2000.tolist(), unit=("hourangle", "deg"))


def save(rows, out, name):
    pd.DataFrame(rows).to_csv(out / (name + ".csv"), index=False, float_format="%.6f")


def check_catalogs(cache, out):
    tabs = {key: first_table(cache, key) for key in COUNTS}
    if {k: len(t) for k, t in tabs.items()} != COUNTS:
        raise RuntimeError("Check table sizes and catalogue revisions")
    wise = pd.read_csv(cache / "wise.csv", low_memory=False)
    wise = wise.loc[wise.VLSR.notna()].reset_index(drop=True)
    vels = wise[["VLSR", "VLSR2", "VLSR3", "VLSR4"]].to_numpy()
    assert len(wise) == 2510 and np.isfinite(vels).sum() == 2728
    wpos = SkyCoord(wise["RA (J2000)"], wise["Dec (J2000)"], unit="deg")
    hip = pd.concat([tabs["hip"], tabs["hipn"]], ignore_index=True)
    pos = coord(hip)
    i, j, sep, _ = search_around_sky(pos, wpos, 8*u.arcmin)
    sig = np.array([[n, k, frequency(n, k)] for k in (1, 2) for n in range(160, 220)
                    if 1362.5 <= frequency(n, k) <= 1426.5])
    f = HI / (1 + hip.RV50max.to_numpy()[i]/C)
    v = C * (1 - f[:, None] / sig[None, :, 2]) + lsr(pos[i])[:, None]
    resid = np.abs(v[:, :, None] - vels[j, None, :])
    near = np.nanargmin(resid.reshape(len(i), -1), axis=1)
    line, comp = np.unravel_index(near, resid.shape[1:])
    a = np.arange(len(i))
    pairs = pd.DataFrame(dict(hipass=hip.HIPASS.values[i], wise=wise.WISE_Name.values[j],
                              sep_arcmin=sep.arcmin, W50=hip.W50max.values[i],
                              closest_n=sig[line, 0].astype(int),
                              delta_n=sig[line, 1].astype(int),
                              vlsr=v[a, line], wise_vlsr=vels[j, comp],
                              abs_diff=resid[a, line, comp]))
    pairs["passes"] = (pairs.W50 <= 60) & (pairs.abs_diff <= 15)
    save(pairs, out, "pairs")
    assert pairs.loc[pairs.passes, "hipass"].tolist() == [NAME]
    row = hip.loc[hip.HIPASS == NAME].iloc[0]
    p = pos[row.name]
    wi = wise.loc[wise.WISE_Name == NEBULA].iloc[0]
    sigg = tabs["sigg"].loc[lambda t: t.Name == NEBULA].iloc[0]
    glo = tabs["glostar"].loc[lambda t: t.Name == "G046.495-0.252"].iloc[0]
    assert abs(glo.Vlsr - wi.VLSR) < .001
    table = str(tabs["noir"].loc[lambda t: t.HIPASS == NAME, "Tno"].iloc[0])
    assert table == "3"
    def vrrl(vopt):
        return C * (1 - (HI/(1+vopt/C))/frequency(167)) + lsr(p)
    extra = {key: p.separation(coord(tabs[key])).arcmin.min()
             for key in ("hzn", "ezoa", "alfazoa")}
    info = dict(rows=COUNTS, wise_regions=len(wise), wise_components=np.isfinite(vels).sum(),
                narrow_HIPASS_entries=int((hip.W50max <= 60).sum()),
                HIPASS_entries_with_WISE_velocity_pair=len(set(i)),
                pairs_within_8_arcmin=len(i), pairs_narrow=int((pairs.W50 <= 60).sum()),
                selected_pairs=int(pairs.passes.sum()), ra_deg=p.ra.deg, dec_deg=p.dec.deg,
                separation_arcmin=p.separation(wpos[wi.name]).arcmin, radius_arcsec=wi.Radius,
                wise_ra_deg=wpos[wi.name].ra.deg, wise_dec_deg=wpos[wi.name].dec.deg,
                w50=row.W50max, peak_mJy=row.Speak*1000, flux_Jy_kms=row.Sint,
                Q=row.Q, narrowband=row.nb, NOIRCAT_table=table,
                closest_other_HI_catalog_arcmin=extra, lsr_correction=lsr(p),
                opt_HI={k: row[k] for k in ("RV50max", "RVmom", "RVsp")},
                H167_lsr={k: vrrl(row[k]) for k in ("RV50max", "RVmom", "RVsp")},
                HI_50_MHz=HI/(1+row.RV50max/C),
                GLOSTAR=dict(velocity=glo.Vlsr, error=glo.e_Vlsr,
                             fwhm=glo.deltaV, fwhm_error=glo.e_deltaV),
                SIGGMA=dict(velocity=sigg.VLSR, error=sigg.e_VLSR,
                            fwhm=sigg.FWHM, fwhm_error=sigg.e_FWHM))
    return info, p


def read_spectrum(path):
    data, h = fits.getdata(path, header=True)
    assert data.size == 1022 and h["CTYPE1"] == "FELO-HEL" and h["BUNIT"] == "JY/BEAM"
    s = 1000 * data.ravel().astype(float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FITSFixedWarning)
        v = WCS(h).spectral.all_pix2world(np.arange(len(s)), 0)[0] / 1000
    # The FITS rest frequency is slightly rounded. Use it to undo the header mapping.
    f = h["RESTFREQ"] / 1e6 / (1 + v/C)
    np.testing.assert_allclose(np.diff(f), -0.0625, atol=2e-7, rtol=0)
    p = SkyCoord(h["CRVAL2"], h["CRVAL3"], unit="deg")
    vel = C*(1 - f[None, :]/frequency(N[:, None])) + lsr(p)
    digest = hashlib.sha256(s.astype("<f8").tobytes()).hexdigest()
    return s, v, f, vel, digest


def fit(s, vel, center, width, span=120):
    keep = np.abs(vel-center) <= span
    x = (vel[keep]-center)
    y = s[keep]
    profile = np.exp(-4*np.log(2)*(x/width)**2)
    # Amplitude is unrestricted, including negative fits in comparison positions.
    X = np.c_[profile, np.ones_like(x), x/span]
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    baseline = X[:, 1:] @ b[1:]
    rms = np.std(y - X @ b, ddof=3)
    formal = rms * np.sqrt(np.linalg.inv(X.T @ X)[0, 0])
    j = np.argmin(abs(x))
    assert 0 < j < len(y)-1
    return dict(amplitude=b[0], ols_error=formal, rms=rms,
                three_channel_mean=np.mean((y-baseline)[j-1:j+2]),
                closest_is_local_peak=bool(y[j] > max(y[j-1], y[j+1]))), keep, baseline


def ringing_checks(s, v, center, width):
    # Test edge oscillations by allowing alternate channel offsets and slopes,
    # then by applying the same 3-channel Hann kernel to data and model.
    x = v - center
    g = np.exp(-4*np.log(2)*(x/width)**2)
    X = np.c_[g, np.ones_like(x), x/120]
    keep = abs(x) <= 120
    flip = (-1.)**np.arange(len(x))
    model = np.c_[X, flip, flip*x/120]
    amplitude = np.linalg.lstsq(model[keep], s[keep], rcond=None)[0][0]
    def hann(a):
        return np.convolve(a, [.25, .5, .25], mode="same")
    smooth = np.apply_along_axis(hann, 0, X)
    h = np.linalg.lstsq(smooth[keep], hann(s)[keep], rcond=None)[0][0]
    return dict(alternating_baseline=amplitude, hann_data_and_model=h)


def analyze_field(cache, out, catalog):
    center = catalog["SIGGMA"]["velocity"]
    width = np.hypot(catalog["SIGGMA"]["fwhm"], 18.)
    samples, maps, sensitivity, shifts, peaks = [], [], [], [], []
    digests = set()
    for dx, dy, label in pointings():
        s, vo, f, velocities, dig = read_spectrum(cache / (label + ".fits"))
        digests.add(dig)
        rec = dict(east_arcmin=dx, north_arcmin=dy, radius_arcmin=np.hypot(dx,dy),
                   spectrum_digest=dig)
        for n, v in zip(N, velocities):
            vals, keep, base = fit(s, v, center, width)
            for key, value in vals.items():
                rec[f"H{n}_{key}"] = value
            if dx or dy:
                continue
            ch = np.argmin(abs(v-center))
            peaks.append(dict(n=int(n), rest_MHz=frequency(n), channel_zero_based=ch,
                              bary_MHz=f[ch], HI_optical=vo[ch], H_lsr=v[ch],
                              raw_mJy=s[ch], **vals,
                              **ringing_checks(s, v, center, width)))
            for j, channel in enumerate(np.where(keep)[0]):
                samples.append(dict(n=n, channel_zero_based=channel, H_lsr=v[channel],
                                    HI_optical=vo[channel], bary_MHz=f[channel],
                                    minus_baseline_mJy=s[channel]-base[j],
                                    nearest=channel == ch))
            for span in (80, 120, 160, 200, 240):
                for w in (22.5, width, 38.3):
                    for v0 in (center, catalog["GLOSTAR"]["velocity"],
                               catalog["H167_lsr"]["RV50max"]):
                        alt, _, _ = fit(s, v, v0, w, span)
                        sensitivity.append(dict(n=n, span=span, fwhm=w, v0=v0, **alt))
        maps.append(rec)
        for shift in (-160, -140, -120, -100, -80, -60, 0, 60, 80, 100, 120, 140, 160):
            # Keep the three transitions together, including the shared baseline structure.
            aa = [fit(s, v, center+shift, width)[0]["amplitude"] for v in velocities]
            shifts.append(dict(east_arcmin=dx, north_arcmin=dy, shift_kms=shift,
                               H166=aa[0], H167=aa[1], H168=aa[2],
                               weaker_companion=min(aa[0], aa[2])))
    assert len(digests) == len(maps) == 37
    df = pd.DataFrame(maps)
    control = df.loc[df.radius_arcmin >= 16]
    scores = lambda d: d[["H166_amplitude", "H168_amplitude"]].min(axis=1)
    sc = scores(df)[0]
    shift_df = pd.DataFrame(shifts)
    wrong = shift_df[shift_df.shift_kms != 0]
    center_wrong = wrong.loc[(wrong.east_arcmin == 0) & (wrong.north_arcmin == 0)]
    assert len(center_wrong) == 12 and len(wrong) == 444
    save(df, out, "sky")
    save(samples, out, "spectra")
    save(sensitivity, out, "sensitivity")
    save(shifts, out, "shifts")
    info = dict(center_kms=center, template_fwhm=width, peaks=peaks,
                on_target_companion_min=sc, sky_trials=len(control),
                sky_max_companion_min=scores(control).max(),
                sky_count_at_least_target=(scores(control) >= sc).sum(),
                shift_trials=len(wrong),
                shift_max_companion_min=wrong.weaker_companion.max(),
                shift_count_at_least_target=(wrong.weaker_companion >= sc).sum(),
                shift_max_at_center=center_wrong.weaker_companion.max())
    alt = pd.DataFrame(sensitivity)
    for n in N:
        k = f"H{n}_amplitude"
        m = df.loc[df[k].idxmax()]
        aa = alt[alt.n == n].amplitude
        info[f"H{n}"] = dict(max_east=m.east_arcmin, max_north=m.north_arcmin,
                            max_amplitude=m[k], background_median=control[k].median(),
                            sensitivity_min=aa.min(), sensitivity_max=aa.max())
    amps = df[[f"H{n}_amplitude" for n in N]].to_numpy()
    # Descriptive profile consistency check. The three broad beams sample a grid
    # of requests, not exact locator measurements of the nebular centroid.
    east = (catalog["wise_ra_deg"]-catalog["ra_deg"])*60*np.cos(np.deg2rad(catalog["dec_deg"]))
    north = (catalog["wise_dec_deg"]-catalog["dec_deg"])*60
    rad2 = (df.east_arcmin-east)**2 + (df.north_arcmin-north)**2
    beam = np.exp(-4*np.log(2)*rad2/(15.5**2))
    design = np.c_[beam, np.ones(len(df))]
    stripe = np.c_[beam, pd.get_dummies(df.east_arcmin, dtype=float).to_numpy()]
    info["fixed_beam"] = dict(amplitudes=np.linalg.lstsq(design, amps, rcond=None)[0][0].tolist(),
                              per_ra_offsets=np.linalg.lstsq(stripe, amps, rcond=None)[0][0].tolist())
    for label, diff in [("H167_minus_neighbors", amps[:,1]-(amps[:,0]+amps[:,2])/2),
                        ("H167_minus_H168", amps[:,1]-amps[:,2])]:
        info[label] = dict(target=diff[0], offset_sd=diff[df.radius_arcmin >= 16].std(ddof=1))
    return info


def cube_check(cache, pos):
    # Header CDELT3 has units km/s (legacy VEL), confirmed by the survey description.
    from astropy.io.fits.verify import VerifyWarning
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", VerifyWarning)
        data, h = fits.getdata(cache / "lbv.fits", header=True)
    assert data.shape == (51, 151, 3249) and h["SPECSYS"] == "LSRK"
    g = pos.galactic
    x, y = WCS(h).celestial.world_to_pixel(g)
    j, i = int(np.rint(y)), int(np.rint(x))
    v = h["CRVAL3"] + (1 + np.arange(len(data)) - h["CRPIX3"])*h["CDELT3"]
    spec = data[:, j, i]
    k = np.nanargmax(spec)
    interp = map_coordinates(data[k], [[float(y)], [float(x)]], order=1)[0]
    return dict(bilinear_mK_at_peak=interp, x_zero_based=i, y_zero_based=j, channel_zero_based=k,
                peak_mK=spec[k], peak_kms=v[k], peak_mJy_at_0_7K_per_Jy=spec[k]/0.7)


def alternatives():
    # Hydrogenic reduced masses for high-n singly charged cores, approximate.
    masses = dict(H=m_p, He=pc["alpha particle mass"][0],
                  C=12*pc["atomic mass constant"][0]-6*m_e)
    out = []
    for t in N:
        for name, mass in masses.items():
            for k in range(1, 11):
                n = np.arange(140, 420)
                dv = C * (1 - frequency(t)/frequency(n, k, mass))
                for j in np.where(abs(dv) < 30)[0]:
                    out.append(dict(target=t, species=name, n=n[j], delta_n=k, offset=dv[j]))
    return out


def audit(cache, out, stack=True):
    out.mkdir(parents=True, exist_ok=True)
    catalog, pos = check_catalogs(cache, out)
    report = dict(catalog=catalog, field=analyze_field(cache, out, catalog),
                  alternative_lines=alternatives())
    if stack:
        report["Alves_stack"] = cube_check(cache, pos)
    result = json.dumps(report, default=lambda x: x.item(), indent=2, allow_nan=False)
    (out / "summary.json").write_text(result + "\n")
    print(result)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=Path("hipass-cache"))
    p.add_argument("--out", type=Path)
    p.add_argument("--offline", action="store_true")
    p.add_argument("--skip-stack", action="store_true", help="Omit the 200 MB Parkes stack")
    args = p.parse_args()
    downloads(args.cache, args.offline, not args.skip_stack)
    if args.out:
        audit(args.cache, args.out, not args.skip_stack)
    else:
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            audit(args.cache, folder, not args.skip_stack)
            for f in folder.glob("*.csv"):
                a, b = pd.read_csv(f), pd.read_csv(HERE / f.name)
                pd.testing.assert_frame_equal(a, b, atol=1e-4, rtol=1e-6)
            print("All derived CSV tables agree.")
