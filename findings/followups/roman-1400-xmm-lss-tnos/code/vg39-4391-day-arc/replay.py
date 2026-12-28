"""Run the independent calculations without external access."""

from pathlib import Path
import subprocess, sys, os

base = Path(__file__).resolve().parent
for f in ["forecasts", "scoring", "refit", "accuracy", "all94"]:
    subprocess.run(
        [sys.executable, "-B", str(base / (f + ".py"))],
        check=True,
        env=dict(
            os.environ,
            OPENBLAS_NUM_THREADS="1",
            MKL_NUM_THREADS="1",
            OMP_NUM_THREADS="1",
        ),
    )
