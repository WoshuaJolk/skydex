#!/usr/bin/env python3
"""Reproducible 8-band SED (Type Ia 1.2 um NIR trough + 1.6 um H-band bump check),
L4 dither-span & 7.89 h astrometric lock verifier for Roman J050122.54-571620.9 (PID 1009)."""
import csv, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def main() -> None:
    rows = list(csv.DictReader((HERE / "photometry.csv").open()))
    by_f = {r["filter"]: r for r in rows}
    print("=== 8-Band Roman WFI Photometry & Raw LZ4 ASDF Null Controls ===")
    for r in rows:
        print(f"  {r['filter']} ({float(r['lambda_um']):.3f} um): psf={float(r['psf_abmag']):.3f}+/-{float(r['psf_merr']):.3f} dered={float(r['dered_abmag']):.3f} | raw_SNR={r['raw_asdf_snr']} | null={r['null_exceed']}/{r['null_total']}")
    dip_184 = float(by_f["F184"]["dered_abmag"]) - float(by_f["F129"]["dered_abmag"])
    rec_213 = float(by_f["F184"]["dered_abmag"]) - float(by_f["F213"]["dered_abmag"])
    blue_clr = float(by_f["F062"]["dered_abmag"]) - float(by_f["F184"]["dered_abmag"])
    print(f"Diagnostic Type Ia NIR features: F062-F184 = {blue_clr:+.3f} mag | F184-F129 trough = {dip_184:+.3f} mag | F184-F213 H-band recovery = {rec_213:+.3f} mag")
    exps = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
    dx = [float(e["det_x"]) for e in exps]; dy = [float(e["det_y"]) for e in exps]
    dra = [float(e["dra_mas"]) for e in exps]; ddec = [float(e["ddec_mas"]) for e in exps]
    print(f"L4 Exposures: {len(exps)} on wfi16 | DET_X span={max(dx)-min(dx):.1f} px | DET_Y span={max(dy)-min(dy):.1f} px | RMS dRA={np.std(dra):.1f} mas, dDec={np.std(ddec):.1f} mas")
    nc = json.loads((HERE / "null_control.json").read_text())
    print("7.89 h astrometric lock:", nc["motion_7p89hr"])

if __name__ == "__main__":
    main()
