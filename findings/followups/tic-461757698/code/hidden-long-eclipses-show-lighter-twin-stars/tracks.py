"""Radius, luminosity and temperature of single stars against age (Hurley et al. 2000 tracks through COSMIC). Writes tracks.csv."""
import csv, os
import numpy as np
from cosmic.evolve import Evolve
from cosmic.sample.initialbinarytable import InitialBinaryTable
from cosmic.utils import get_default_BSE_settings

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "tracks.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["z", "mass", "age_gyr", "radius", "luminosity", "teff"])
    for z in (.008, .014, .020):
        for m in np.arange(1.0, 2.21, .04):
            life = 10.5 * m ** -2.8 * 1000
            one = InitialBinaryTable.InitialBinaries(m1=[m], m2=[.2], porb=[1e8], ecc=[0.], tphysf=[life * 1.05], kstar1=[1], kstar2=[0], metallicity=[z])
            _, bcm, _, _ = Evolve.evolve(initialbinarytable=one, BSEDict=get_default_BSE_settings(), SSEDict={"stellar_engine": "sse"}, dtp=life / 60)
            for _, r in bcm[bcm.kstar_1 <= 1].iterrows():
                w.writerow([z, round(m, 2), f"{r.tphys/1000:.5f}", f"{r.rad_1:.5f}", f"{r.lum_1:.5f}", f"{r.teff_1:.1f}"])
