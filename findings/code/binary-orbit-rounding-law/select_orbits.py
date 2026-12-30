"""From the Gaia DR4 tables to the orbits used here.

Usage: python3 select_orbits.py NssTwoBodyOrbit.parquet NssMasses.parquet Stars.parquet OUT_DIR
Stars.parquet holds, for the stars with orbits, these GaiaSourceWithRv columns:
source_id, parallax, parallax_error, phot_g_mean_mag, teff, logg, ag. Bulk files: https://cdn.gea.esac.esa.int/Gaia/gdr4/"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from tide_law import separation, step_with_error

VELOCITY = ["SB1", "AstroSpectroSB1", "SB2", "EclipsingSpectroSB1", "AstroSpectroSB2"]
RADII = [0.5, 0.8, 1, 1.2, 1.5, 1.9, 2.5, 3.2, 4, 5, 6.5, 8.5, 10.5, 13, 17, 23, 31, 42, 60, 85, 130]
MASSES = [0.4, 1.1, 1.5, 2.2, 4]


def luminosity(g_mag, parallax, extinction, teff):
    """Gaia G magnitude to solar luminosities, bolometric correction of Andrae et al. (2018)."""
    t = teff - 5772
    hot = 6.0e-2 + 6.731e-5 * t - 6.647e-8 * t**2 + 2.859e-11 * t**3 - 7.197e-15 * t**4
    cool = 1.749 + 1.977e-3 * t + 3.737e-7 * t**2 - 8.966e-11 * t**3 - 4.183e-14 * t**4
    return 10 ** (-0.4 * (g_mag + 5 * np.log10(parallax / 100) - extinction + np.where(teff > 4000, hot, cool) - 4.74))


def clump(radius, mass):
    """Red clump and giants above 1.5 solar masses: many were much larger before, so their present size says little."""
    return ((radius > 8.5) & (mass > 1.5)) | radius.between(8.5, 17)


orbits, masses, stars, out = sys.argv[1:5]
S = pd.read_parquet(orbits, columns=["source_id", "solution_type", "period", "eccentricity", "eccentricity_error", "semi_amplitude_primary", "semi_amplitude_primary_error", "rv_n_good_obs_primary"])
S = S[S.solution_type.isin(VELOCITY) & (S.semi_amplitude_primary > 10 * S.semi_amplitude_primary_error) & (S.eccentricity_error < 0.06) & (S.rv_n_good_obs_primary >= 15)]
S = S.merge(pd.read_parquet(masses, columns=["source_id", "m1", "m2"]).drop_duplicates("source_id"), how="left").merge(pd.read_parquet(stars, columns=["source_id", "parallax", "parallax_error", "phot_g_mean_mag", "teff", "logg", "ag"]).drop_duplicates("source_id"))
L = luminosity(S.phot_g_mean_mag, S.parallax, S.ag, S.teff)
S["radius"] = np.sqrt(L) * (5772 / S.teff) ** 2
S["mass"] = S.m1.fillna(pd.Series(np.where(S.logg > 3.5, (L**0.25).clip(0.5, 4), 1.3), index=S.index))
S["separation"] = separation(S.period, S.mass + S.m2.fillna(0.5 * S.mass))
S = S[S.separation > 2.5 * S.radius]
near = S.parallax > 10 * S.parallax_error
train = S[near & S.m1.notna()]
test = S[((S.parallax > 4 * S.parallax_error) & ~near | near & S.m1.isna()) & S.radius.between(0.5, 130)]
print(len(train), "training orbits,", len(test), "left out,", (~clump(test.radius, test.mass)).sum(), "of them used for the test")
rows = []
for a, b in zip(RADII[:-1], RADII[1:]):
    for c, d in zip(MASSES[:-1], MASSES[1:]):
        q = train[(train.radius > a) & (train.radius < b) & (train.mass > c) & (train.mass < d)]
        q = q[(q.separation > 4) & (q.separation < 60 * q.radius.median() + 400)] if len(q) else q
        if len(q) >= 400:
            q = q.sample(min(len(q), 4000), random_state=1)
            rows.append((q.radius.median(), q.mass.median(), q.teff.median(), len(q), *step_with_error(q.separation.to_numpy(), q.eccentricity.to_numpy(), np.geomspace(12, 900, 44), draws=12)))
B = pd.DataFrame(rows, columns=["radius", "mass", "teff", "stars", "step", "step_error", "ecc_inside", "ecc_outside"])
B["used"] = ~clump(B.radius, B.mass)
B.round(4).to_csv(Path(out) / "training_steps.csv", index=False)
print(len(B), "groups,", B.used.sum(), "used")
