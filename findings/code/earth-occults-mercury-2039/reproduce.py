"""Download hash-pinned public data; run the survey, checks and figure."""

import hashlib
from pathlib import Path
import os
import subprocess
import sys
import urllib.request

HERE = Path(__file__).resolve().parent
DR4 = "07fab84586d1d2c6b9be62edb4ef9f1e206a445c9887c0ca66d182588950e56f"
DR3 = "0ce7cf7a68a2ef6a34051b25f8c8771979b3e343ec82e3243d21b345f677ec76"
INPUTS = {
    "sample.csv": ("https://seticommons.org/files/" + DR4 + "/sample.csv", DR4),
    "sample_compact.csv": (
        "https://seticommons.org/files/" + DR3 + "/sample_compact.csv",
        DR3,
    ),
    "de440s.bsp": (
        "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp",
        "c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2",
    ),
}


def main():
    inputs = HERE / "data"
    inputs.mkdir(exist_ok=True)
    for filename, (url, digest) in INPUTS.items():
        src = inputs / filename
        if not src.exists():
            with urllib.request.urlopen(url, timeout=120) as response:
                content = response.read()
            if hashlib.sha256(content).hexdigest() != digest:
                raise ValueError("Input download mismatch for " + filename)
            src.write_bytes(content)
        if hashlib.sha256(src.read_bytes()).hexdigest() != digest:
            raise ValueError("Unexpected local input " + filename)
    for var in (
        "OPENBLAS_NUM_THREADS",
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
    ):
        os.environ[var] = "1"
    for script in ("double.py", "focus.py", "verify.py", "figure.py"):
        subprocess.run([sys.executable, str(HERE / script)], check=True)


if __name__ == "__main__":
    main()
