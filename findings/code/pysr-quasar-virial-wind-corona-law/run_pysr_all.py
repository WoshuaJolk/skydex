import os, time, warnings
os.environ['PYTHON_JULIACALL_THREADS'] = '1'
warnings.filterwarnings('ignore')

import numpy as np
import pandas as pd
from pysr import PySRRegressor

C_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'clean')
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pysr_runs')
os.makedirs(OUT_DIR, exist_ok=True)

tr = pd.read_csv(f'{C_DIR}/train_xmm.csv', low_memory=False)
r22_xmm = pd.read_csv(f'{C_DIR}/r22_xmm.csv', low_memory=False)

def run_one(tag, df, feature_cols, timeout_s=110, maxsize=18, niterations=80):
    sub = df.dropna(subset=['y_ratio'] + feature_cols).copy().reset_index(drop=True)
    X = sub[feature_cols].values.astype(np.float64)
    y = sub['y_ratio'].values.astype(np.float64)
    print(f'\n================ PYSR RUN: {tag} (N={len(sub)}, features={feature_cols}) ================', flush=True)
    t0 = time.time()
    model = PySRRegressor(
        niterations=niterations,
        populations=20,
        population_size=40,
        maxsize=maxsize,
        binary_operators=['+', '-', '*', '/'],
        unary_operators=['exp', 'log', 'tanh', 'square', 'sqrt'],
        nested_constraints={
            'exp': {'exp': 0, 'tanh': 0, 'log': 1, 'square': 1, 'sqrt': 0},
            'log': {'log': 0, 'tanh': 0, 'exp': 1, 'square': 1, 'sqrt': 0},
            'tanh': {'tanh': 0, 'exp': 0, 'log': 0, 'square': 1, 'sqrt': 0},
            'square': {'square': 0, 'sqrt': 0},
            'sqrt': {'sqrt': 0, 'square': 0},
        },
        constraints={'/': (-1, 5)},
        parsimony=0.0005,
        loss='loss(prediction, target) = (prediction - target)^2',
        parallelism='serial',
        input_stream='devnull',
        progress=False,
        precision=64,
        random_state=42,
        deterministic=True,
        timeout_in_seconds=timeout_s,
        temp_equation_file=False,
        delete_tempfiles=True,
        verbosity=0,
    )
    model.fit(X, y, variable_names=feature_cols)
    eqs = model.equations_.copy()
    eqs['rmse'] = np.sqrt(eqs['loss'])
    eqs.to_csv(f'{OUT_DIR}/pareto_{tag}.csv', index=False)
    print(f'Finished {tag} in {time.time()-t0:.1f}s. Top Pareto equations:', flush=True)
    for _, row in eqs.iterrows():
        print(f"  C={int(row['complexity']):2d} | RMSE={row['rmse']:.5f} | score={row['score']:.4f} | {row['equation']}", flush=True)
    return eqs

# Run 1: Full-z (x_L, alpha_lam, W1_W2)
run_one('exp1_fullz', tr, ['x_L', 'alpha_lam'], timeout_s=90, maxsize=16, niterations=80)
run_one('exp1b_wise', tr, ['x_L', 'alpha_lam', 'W1_W2'], timeout_s=90, maxsize=16, niterations=80)

# Run 2A & 2B: Mg II + UV Fe II engine (Distance-Free & Unified)
run_one('exp2a_mgii_dfree', tr, ['v_Mg', 'k_Mg', 'w_Mg', 'w_FeUV', 'alpha_lam', 'f_BC'], timeout_s=100, maxsize=18, niterations=80)
run_one('exp2b_mgii_full', tr, ['x_L', 'v_Mg', 'k_Mg', 'w_Mg', 'w_FeUV', 'alpha_lam', 'f_BC'], timeout_s=120, maxsize=18, niterations=90)

# Run 3A & 3B: High-z C IV + C III] Wind Engine (Distance-Free & Unified)
run_one('exp3a_civ_dfree', tr, ['w_CIV', 'beta_wind', 'v_CIV', 'w_CIII', 'alpha_lam'], timeout_s=100, maxsize=18, niterations=80)
run_one('exp3b_civ_full', tr, ['x_L', 'w_CIV', 'beta_wind', 'v_CIV', 'w_CIII', 'alpha_lam'], timeout_s=120, maxsize=18, niterations=90)

# Run 4: Rivera+2022 High-Quality ICA + He II benchmark
run_one('exp3c_rivera_dfree', r22_xmm, ['w_CIV', 'beta_wind', 'w_HeII'], timeout_s=90, maxsize=16, niterations=80)
run_one('exp3c_rivera_full', r22_xmm, ['x_L', 'w_CIV', 'beta_wind', 'w_HeII'], timeout_s=100, maxsize=18, niterations=90)

print('\nALL 8 PYSR PARETO SEARCHES COMPLETE!')
