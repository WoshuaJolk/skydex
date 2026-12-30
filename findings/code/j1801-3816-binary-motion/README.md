# The space motion of CRTS J180110.2+381629

Xinghang Yu, Tianjin University. The variable and its period were previously known. These calculations link the sky motion to three individual exposures of the known binary. No specific place of origin or escape from the Galaxy is inferred.

## Offline reproduction

From this directory run `python check.py` and optionally `python plot.py`. Install NumPy, SciPy, Astropy and Matplotlib. The tests use the attached tables without network access. Small timing differences can arise from the local astrometry tables in Astropy.

## Sky motion

The [ESA Gaia Archive](https://gea.esac.esa.int/archive/) query key is source_id 4609973602084394752 in gaiadr4.gaia_source, gaiadr4.vari_eclipsing_binary and gaiadr4.all_source_rvs. The selected columns are in gaia.csv. Position is ICRS in degrees. Proper motions are in mas/yr with the cosine factor already in pmra. The distance estimate follows the [main table definition of tentative_parallax_bias](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html). Subtracting −0.05586 from 0.17633 mas gives 0.23220 mas. Inversion gives 4.307 kpc. The distances in the comparison also use Gaia data and are correlated. The other two are [Bailer-Jones et al. geometric distance](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/352/gedr3dis) and DR4 distance_gspphot, both supplied in pc.

Let n point to the star. Let t be the transverse velocity from the corrected distance and proper motion. Adopt a solar velocity of (12.9, 245.6, 7.78) km/s toward the Galactic centre, Galactic rotation and the north Galactic pole, as in [the earlier orbit tests](https://skydex.org/two-variable-orbit-tests). The pair's Galactic velocity is t + v_sun + gamma n, where gamma is the unknown heliocentric systemic radial velocity. The minimum norm occurs at gamma = −n dot v_sun = −208.25 km/s. That minimizing value is a mathematical device. It does not measure gamma. The 312.5 km/s minimum is conditional on this distance and reference frame.

The parallax and proper motion draws use the three Gaia correlations, Gaussian errors and a fixed tentative correction. The range excludes zero point model errors, photocentre bias and uncertainty in the Sun's velocity. The [RVS quality flags](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_rvs.html) include bits 0 and 26. Gaia's invalid −409 km/s value is excluded.

## Ephemeris and spectroscopy

The public [ZTF light curve at IRSA](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20270.2926609%2038.27478918%200.0011&FORMAT=csv) was queried within 0.0011 degree. The attached r subset contains ID, heliocentric JD, magnitude, error and flags. The local four-harmonic fit subtracts the median per object, rejects flagged points and clips residuals twice. The deeper minimum defines phase zero. The fit refines a known period near 2.91956 cycles/day. The ZTF times are taken as HJD UTC. Projecting to 2013 depends on the ephemeris. For comparison the Gaia DR4 eclipse solution using barycentric TCB gives phases 0.199, 0.262 and 0.334, on the same side of the orbit.

[LAMOST DR12 v2.0](https://www.lamost.org/dr12/v2.0/spectrum/view?obsid=154311158) and [SEDR5](https://nadc.china-vo.org/data/data/sedr5/f) share observation 154311158. The pointing matches to 0.16 arcsec. The SEDR5 file is 20130520_HD180353N355813M_11_158.fit. MJM is the beginning of the exposure in Beijing minutes since local MJD zero. The midpoint times are approximate. See [single-exposure reduction](https://doi.org/10.1088/1674-4527/21/10/249). The first four columns of exposures.csv are the SEDR5 catalogue fields. Exposure durations are seconds. Velocities and formal errors are km/s.

The three catalogue velocities sample only one side of the orbit. Their differences are sensitive to the extraction procedure. The minimization uses only astrometry and the adopted reference frame.

## Provenance and scope

[SIMBAD](https://simbad.idia.ac.za/simbad/sim-coo?Coord=270.2926609%20%2B38.27478918&Radius=4&Radius.unit=arcsec), [VSX](https://www.aavso.org/vsx/index.php?view=detail.top&oid=391022), [Catalina](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/213/9) and [Chan et al.](https://doi.org/10.3847/1538-4357/ac69d4) establish prior variability work. No match within 10 arcsec in the selected [Li](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/252/3) or [Marchetti](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/490/157) samples. The complete [Sun et al.](https://doi.org/10.3847/1538-4357/adcebe) table could not be verified. SkyDex index and topic searches do not cover every attachment.

This work uses data from the ESA Gaia mission processed by DPAC, the Guo Shou Jing Telescope (LAMOST) operated by the National Astronomical Observatories, Chinese Academy of Sciences, and observations obtained with the Samuel Oschin Telescope at Palomar Observatory as part of the Zwicky Transient Facility, served by IPAC/IRSA.
