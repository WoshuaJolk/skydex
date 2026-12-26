"""Reproduce the V405 Aur timing test. Requires Python 3, numpy, scipy,
astropy, pandas, matplotlib and Pillow. Inputs are public and unauthenticated.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from timing import download, tess_results, tess_model, cadence_test, PRODUCTS
from ground import ground_results
from diagnostics import annual, plot


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, default=Path("v405_aur_run/data"))
    ap.add_argument("--out", type=Path, default=Path("v405_aur_run/results"))
    ap.add_argument("--offline", action="store_true", help="Use cached files only")
    args = ap.parse_args()
    if args.offline and not all((args.data / f).is_file() for f in
                                 [p[0] for p in PRODUCTS.values()]+["ztf53180626.csv"]):
        raise FileNotFoundError("Missing cached input, run once without --offline")
    download(args.data)
    args.out.mkdir(parents=True,exist_ok=True)
    rows = tess_results(args.data)
    model, checks = tess_model(rows)
    rows.to_csv(args.out/"tess.csv",index=False)
    checks.to_csv(args.out/"checks.csv",index=False)
    cadence_test(args.data).to_csv(args.out/"cadence.csv",index=False)
    source, fits, paths, boot, params = ground_results(args.data, rows, model)
    seasons = annual(source)
    fits.to_csv(args.out/"models.csv",index=False)
    paths.to_csv(args.out/"paths.csv",index=False)
    seasons.to_csv(args.out/"seasons.csv",index=False)
    summary = dict(tess_seconds_per_day_powers=model.tolist(),
                   ztf_yearly_quadratic_and_best_linear_B=list(params),
                   bootstrap_columns=["rate_ms_yr","B_s_yr","lag_s","amplitude_mmag"],
                   percentiles=[2.5,16,50,84,97.5],
                   bootstrap=np.percentile(boot,[2.5,16,50,84,97.5],axis=0).tolist())
    (args.out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    plot(rows,source,model,seasons,args.out/"pulse.webp")


if __name__ == "__main__":
    main()
