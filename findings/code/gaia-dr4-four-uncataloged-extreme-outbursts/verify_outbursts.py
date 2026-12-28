"""Verify Gaia DR4 variability metrics and mid-IR excess for the four uncataloged
large-amplitude outbursts isolated from the 296.7M-star Gaia DR4 blind scan.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    cat = pd.read_csv(HERE / "catalog.csv")
    print("=== 4 Uncataloged Gaia DR4 Large-Amplitude Outbursts ===")
    for _, r in cat.iterrows():
        print(
            f"Gaia DR4 {int(r['gaia_dr4_source_id'])} (TIC {int(r['tic_id'])}): "
            f"G={r['min_G_mag']:.2f}..{r['max_G_mag']:.2f} (dG={r['delta_G_mag']:.2f} mag, "
            f"N={int(r['num_g_epochs'])}, Abbe={r['abbe_G']:.4f}, RUWE={r['ruwe']:.2f}, "
            f"W1-W2={r['allwise_W1_minus_W2']})"
        )
    sed = pd.read_csv(HERE / "sed_5600451403391956480.csv")
    opt = sed[(sed["lambda_um"] >= 0.5) & (sed["lambda_um"] <= 0.7)]["nuFnu"].max()
    mir = sed[sed["lambda_um"] >= 3.0]["nuFnu"].max()
    print(f"Lead target 5600451403391956480: {len(sed)} SED bands, mid-IR/optical nuFnu ratio = {mir/opt:.1f}x")


if __name__ == "__main__":
    main()
