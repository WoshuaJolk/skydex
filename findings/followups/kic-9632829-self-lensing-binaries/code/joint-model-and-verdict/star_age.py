#!/usr/bin/env python3
"""Mass, radius and age of the visible star of KIC 9632829, with the isochrone tool and MIST v1.2 grid used by Kawahara et al. (2026).

Needs: pip install git+https://github.com/kemasuda/jaxstar@9ca0e3bc438b8b196591706e35d85312b93b5bd4
Usage: python3 star_age.py [DATA_DIR]      Writes star_age.json. The first fit repeats the authors' own star (SLB6) as a check.
"""
import json, math, os, sys, urllib.request
import jax, numpy as np, numpyro
jax.config.update('jax_enable_x64', True); numpyro.set_host_device_count(2)
from jaxstar.mistfit import MistFit, MistModel
from numpyro.diagnostics import split_gelman_rubin

D = sys.argv[1] if len(sys.argv) > 1 else 'audit_data'; grid = f'{D}/mistgrid_iso.npz'; os.makedirs(D, exist_ok=True)
if not os.path.exists(grid):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/HajimeKawahara/GaiaTessSLB/1224c754d7c0bce26ee1662542f37b44755a3329/isochrone/tic382044802/inputs/mistgrid_iso.npz', grid)
model = MistModel.from_isochrones(path=grid)
OPTIONS = dict(linear_age=True, flat_age_marginal=False, logamin=7., logamax=math.log10(13.8e9), fmin=-1., fmax=.5, eepmin=202., eepmax=600., massmin=.5, massmax=2.5, dist_scale=1.35)   # as in the authors' notebook
STARS = {
    'SLB6 (check)': dict(teff=(6523., 100.), feh=(-.053, .1), kmag=(8.947, .023), parallax=(4.318121, .00559)),
    # Gaia DR4 GSP-Phot temperature, metallicity and K extinction (0.036) with wide errors; 2MASS Ks 12.860 +- 0.029; bias-corrected DR4 parallax, 0.011 formal and 0.02 zero-point error
    'KIC 9632829': dict(teff=(5297., 120.), feh=(.19, .2), kmag=(12.860 - .036, .029), parallax=(.7285, .023)),
}
out = {}
for i, (name, obs) in enumerate(STARS.items()):
    r = MistFit(model=model, observations=obs).run_nuts(jax.random.PRNGKey(i + 1), num_chains=4, num_warmup=2000, num_samples=3000, target_accept_prob=.95, model_kwargs=OPTIONS, output_keys=('kmag_abs',), progress_bar=False)
    s = r.get_samples(group_by_chain=True)
    out[name] = dict(inputs=obs, rhat_max=max(float(split_gelman_rubin(np.asarray(s[k]))) for k in ('age', 'radius', 'star_mass', 'feh_init', 'teff')), **{k: [round(float(v), 4) for v in np.percentile(np.asarray(s[k]), [16, 50, 84])] for k in ('star_mass', 'radius', 'teff', 'age', 'logg', 'feh')})
json.dump(out, open('star_age.json', 'w'), indent=1); print(json.dumps(out, indent=1))
