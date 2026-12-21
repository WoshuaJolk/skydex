#!/usr/bin/env python3
"""
Pre-registered Pillar 1 PySR Symbolic Regression on Norris+14 (N=700).
Runs BOTH:
  - Search 1A: Physical linear Upsilon_dyn space with exact log10-MSE loss
  - Search 1B: Log10-space log10(Upsilon_dyn) with L2 loss
Strictly uses parallelism='serial', input_stream='devnull', precision=64.
"""
import os
os.environ["PYTHON_JULIACALL_THREADS"] = "1"

import numpy as np
import pandas as pd
from pysr import PySRRegressor

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

df = pd.read_csv(os.path.join(DATA_DIR, "norris14.csv"))

# ------------------------------------------------------------------
# Search 1A: Physical linear Upsilon_dyn with exact log10-MSE loss
# ------------------------------------------------------------------
print("=== Starting PySR Search 1A: Physical Linear Upsilon_dyn (exact log10-MSE loss) ===")
X_lin = pd.DataFrame({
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

model_lin = PySRRegressor(
    niterations=120,
    populations=24,
    population_size=40,
    binary_operators=["+", "-", "*", "/", "^"],
    unary_operators=["sqrt", "square", "inv"],
    constraints={"^": (-1, 1), "/": (-1, 5)},
    nested_constraints={
        "sqrt": {"sqrt": 0},
        "square": {"square": 0},
        "inv": {"inv": 0},
        "^": {"^": 0},
    },
    elementwise_loss=julia_log10_loss,
    maxsize=18,
    parsimony=0.002,
    precision=64,
    parallelism="serial",
    input_stream="devnull",
    progress=False,
    random_state=42,
    deterministic=True,
    timeout_in_seconds=150,
    temp_equation_file=True,
    delete_tempfiles=True,
)
model_lin.fit(X_lin, y_logUps)
eqs_lin = model_lin.equations_.copy()
eqs_lin["RMSE_dex"] = np.sqrt(eqs_lin["loss"].clip(lower=0.0))
eqs_lin["repr"] = "linear_Ups"
eqs_lin.to_csv(os.path.join(DATA_DIR, "pareto_1a_linear.csv"), index=False)
print("\n--- Search 1A Pareto Front (Physical Linear Upsilon_dyn) ---")
for _, row in eqs_lin.iterrows():
    print(f"  C={int(row['complexity']):2d} | RMSE={row['RMSE_dex']:.4f} dex | score={row['score']:.4f} | Ups = {row['equation']}")

# ------------------------------------------------------------------
# Search 1B: Log-space log10(Upsilon_dyn) with L2 loss
# ------------------------------------------------------------------
print("\n=== Starting PySR Search 1B: Log10-Space log10(Upsilon_dyn) ===")
X_log = pd.DataFrame({
    "lsig": df["log_sig"].values - 2.0,    # log10(sigma / 100)
    "lsb": df["log_Ie"].values - 3.0,      # log10(Ie / 1000)
})

model_log = PySRRegressor(
    niterations=120,
    populations=24,
    population_size=40,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["exp", "log", "sqrt", "square"],
    nested_constraints={
        "exp": {"exp": 0, "log": 0},
        "log": {"log": 0, "exp": 1},
        "sqrt": {"sqrt": 0},
        "square": {"square": 0},
    },
    elementwise_loss="L2DistLoss()",
    maxsize=18,
    parsimony=0.002,
    precision=64,
    parallelism="serial",
    input_stream="devnull",
    progress=False,
    random_state=42,
    deterministic=True,
    timeout_in_seconds=150,
    temp_equation_file=True,
    delete_tempfiles=True,
)
model_log.fit(X_log, y_logUps)
eqs_log = model_log.equations_.copy()
eqs_log["RMSE_dex"] = np.sqrt(eqs_log["loss"].clip(lower=0.0))
eqs_log["repr"] = "log10_Ups"
eqs_log.to_csv(os.path.join(DATA_DIR, "pareto_1b_log.csv"), index=False)
print("\n--- Search 1B Pareto Front (Log10-Space) ---")
for _, row in eqs_log.iterrows():
    print(f"  C={int(row['complexity']):2d} | RMSE={row['RMSE_dex']:.4f} dex | score={row['score']:.4f} | logUps = {row['equation']}")
