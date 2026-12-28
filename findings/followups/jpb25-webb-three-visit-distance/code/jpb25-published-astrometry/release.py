"""Optional download from the CADC public DOI archive, plus source checks."""

import argparse, hashlib, os
from pathlib import Path
import numpy as np, pandas as pd
from geometry import BASE, sec, frame, ephemeris, norm

archive = "https://cadc-west-01.canfar.net/vault/files/AstroDataCitationDOI/CISTI.CANFAR/26.0008/data/"
expected = {
    "jwstpb_tracks.fits": "dccfa60cc840e66159f8d0e42981aaaea382923650e51ab71effb8a803a6460d",
    "jwstpb_pairs.fits": "77ad07d5e8b5764ebbdf0284568f7f56cd66caa4be45f8f064a409abe2de7540",
    "jwstpb_triplets.fits": "3fe2576e32c992595da838b043550eb35ed486bd83f3a3d6bb8f2116650f666a",
    "readme.md": "a9d94bd22065115831cc2e984bc1ae52f00d6a367f9ad3ee50e0ac0343c82e08",
}


def obtain(folder):
    import requests

    folder.mkdir(exist_ok=True, parents=True)
    for name, digest in expected.items():
        f = folder / name
        if not f.exists():
            for j in range(5):
                try:
                    response = requests.get(archive + name, timeout=50)
                    if (
                        response.ok
                        and hashlib.sha256(response.content).hexdigest() == digest
                    ):
                        f.write_bytes(response.content)
                        break
                except requests.RequestException:
                    pass
        if not f.exists() or hashlib.sha256(f.read_bytes()).hexdigest() != digest:
            raise ValueError(
                f"Missing or changed file {name}. Check CADC DOI 10.11570/26.0008."
            )
        print("Verified", name, digest)


def tables(folder):
    from astropy.io import fits

    tr = fits.getdata(folder / "jwstpb_tracks.fits")
    pa = fits.getdata(folder / "jwstpb_pairs.fits")
    tt = fits.getdata(folder / "jwstpb_triplets.fits")
    Q = []
    O = []
    for i, q in enumerate(tr):
        tag = q["id"]
        obj = q["orbit"]
        cov = q["uvcov"]
        row = dict(
            id=tag,
            orbit=obj,
            epoch=q["epoch"],
            tile=q["tile"],
            det=q["det"],
            tdb=q["tdb0"],
            u=q["uv"][0],
            v=q["uv"][1],
            du_day=q["rate"][0],
            dv_day=q["rate"][1],
            mag=q["mag"],
            magerr=q["sigmag"],
            snr=q["fluxTrack"] / q["sigfluxTrack"],
        )
        for j in range(4):
            for k in range(j, 4):
                row[f"cov{j}{k}"] = cov[j, k]
        xy = frame(209.4, -10.87)
        rr = np.r_[1, q["uv"] / sec] @ xy
        rr /= norm(rr)
        ra = np.degrees(np.arctan2(rr[1], rr[0])) % 360
        de = np.degrees(np.arcsin(rr[2]))
        J = frame(ra, de)[1:] @ xy[1:].T / np.linalg.norm(np.r_[1, q["uv"] / sec])
        rate = J @ q["rate"] / 24.0
        row.update(ra=ra, de=de, ve=rate[0], vn=rate[1])
        Q.append(row)
        if obj in ["JPB25", "JPB26"]:
            for j in range(6):
                vec = q["xvObs"][j]
                uv = q["uvPath"][j]
                pix = (
                    np.linalg.solve(q["stamp_duv_dxy"][j], uv - q["stamp_uv0"][j])
                    + q["stamp_xy0"][j]
                    + q["stamp_xyll"][j]
                )
                O.append(
                    dict(
                        id=tag,
                        orbit=obj,
                        k=j,
                        tdb=59974.0 + q["tObs"][j],
                        u=uv[0],
                        v=uv[1],
                        x=pix[0],
                        y=pix[1],
                        **dict(zip(["Xau", "Yau", "Zau", "VX", "VY", "VZ"], vec)),
                    )
                )
    pairs = []
    for a in pa:
        for k, name in enumerate(["lower", "middle", "upper"]):
            pairs.append(
                dict(
                    orbit=a["name"],
                    level=name,
                    dbary=a["dbary"][k],
                    inc=a["inc"][k],
                    emin=a["emin"][k],
                    amin=a["amin"][k],
                    abgChisq=a["abgChisq"],
                    ids=" ".join(a["ids"]).strip(),
                )
            )
    triples = [
        dict(
            orbit=row["name"],
            distance=row["dbary"],
            sigma=row["sigdbary"],
            ids=" ".join(row["ids"]).strip(),
        )
        for row in tt
    ]
    return {
        "published-tracks": pd.DataFrame(Q),
        "pair-models": pd.DataFrame(pairs),
        "triplet-models": pd.DataFrame(triples),
        "published-integrations": pd.DataFrame(O),
    }


def verify(folder):
    obtain(folder)
    for key, v in tables(folder).items():
        p = pd.read_csv(BASE / (key + ".csv"))
        pd.testing.assert_frame_equal(p, v, check_dtype=False, rtol=1e-10, atol=1e-12)
        print("Matched reduced data", key, len(p))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument(
        "cache", type=Path, help="Local directory for four public source files"
    )
    verify(p.parse_args().cache)
