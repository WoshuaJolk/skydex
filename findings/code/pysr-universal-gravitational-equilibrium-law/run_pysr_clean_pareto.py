#!/usr/bin/env python3
"""
Clean, high-resolution PySR Pareto front search on Norris+14 (N=700)
in exact physical Upsilon_dyn space with log10-MSE loss (= exact MSE on log10 R_e),
pure algebraic + sqrt vocabulary (no arbitrary real powers) to reveal the cleanest
dimensionless / rational-exponent equilibrium laws.
"""
import os
os.environ["PYTHON_JULIACALL_THREADS"] = "1"

import numpy as np
import pandas as pd
from pysr import PySRRegressor

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

df = pd.read_csv(os.path.join(DATA_DIR, "norris14.csv"))
X = pd.DataFrame({
    "sig": df["sigma"].values / 100.0,     # sigma / (100 km/s)
    "sb": df["Ie"].values / 1000.0,        # Ie / (1000 Lsun/pc^2)
})
y_logUps = df["log_Ups"].values.astype(np.float64)

julia_log10_loss = """
function eval_loss(prediction, target)
    if !isfinite(prediction)
        return 1e6
    elseif prediction <= 1e-6
        d = 1e-6 - prediction
        return 100.0 + d * d
    else
        d = log10(prediction) - target
        return d * d
    end
end
"""

model = PySRRegressor(
    niterations=220,
    populations=30,
    population_size=50,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["sqrt", "square", "inv"],
    constraints={"/": (-1, 5)},
    nested_constraints={
        "sqrt": {"sqrt": 0},
        "square": {"square": 0},
        "inv": {"inv": 0},
    },
    elementwise_loss=julia_log10_loss,
    maxsize=18,
    parsimony=0.001,
    precision=64,
    parallelism="serial",
    input_stream="devnull",
    progress=False,
    random_state=137,
    deterministic=True,
    timeout_in_seconds=160,
    temp_equation_file=True,
    delete_tempfiles=True,
)
model.fit(X, y_logUps)
eqs = model.equations_.copy()
eqs["RMSE_dex"] = np.sqrt(eqs["loss"].clip(lower=0.0))
eqs.to_csv(os.path.join(OUT_DIR, "pareto.csv"), index=False)

print("\n=== CLEAN PHYSICAL PARETO FRONTIER (pareto.csv) ===")
for _, row in eqs.iterrows():
    print(f"  C={int(row['complexity']):2d} | RMSE={row['RMSE_dex']:.4f} dex | score={row['score']:.4f} | Ups = {row['equation']}")
