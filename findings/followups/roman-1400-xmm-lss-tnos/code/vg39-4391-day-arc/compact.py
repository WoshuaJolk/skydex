"""Read detector pixels, template PSFs and projection derivatives in final_chips row order."""

from pathlib import Path
import json, numpy as np

base = Path(__file__).resolve().parent


def seed():
    return {
        k: np.array(v) for k, v in json.loads((base / "seed.json").read_text()).items()
    }


def load_chips():
    def read(kind, size):
        return np.concatenate(
            [
                np.loadtxt(f, delimiter=",").reshape(-1, size, size)
                for f in sorted(base.glob(kind + "-*.csv"))
            ]
        )

    images = np.zeros((94, 49, 49), dtype=np.float32)
    images[:, 13:36, 13:36] = read("patch", 23)
    return dict(im=images, psf=read("psf", 27), J=read("projection", 2))
