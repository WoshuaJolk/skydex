"""The PySR search on the training groups. Usage: python3 pysr_search_tides.py   (needs PySR; about two minutes)"""

from pathlib import Path

import numpy as np
import pandas as pd
from pysr import PySRRegressor

T = pd.read_csv(Path(__file__).resolve().parent / "training_steps.csv").query("used").rename(columns={"radius": "R", "mass": "M"})
T["t"] = T.teff / 5772
w = 1 / (T.step_error**2 + 0.04**2)
for names, unary, seed in ((["R", "M"], [], 1), (["R", "M", "t"], [], 2), (["R", "M", "t"], ["sqrt", "log"], 3)):
    m = PySRRegressor(niterations=300, timeout_in_seconds=35, populations=16, maxsize=15, binary_operators=["+", "-", "*", "/", "^"], constraints={"^": (-1, 1)}, unary_operators=unary, progress=False, verbosity=0, random_state=seed, precision=64, elementwise_loss="loss(p,t,w)=p>0 ? w*(log(p)-log(t))^2 : 1e6*one(p)")
    m.fit(T[names].values, T.step.values, weights=(w / w.mean()).values, variable_names=names)
    e = m.equations_
    e["rms_dex"] = np.sqrt(e.loss) / np.log(10)
    print(names, unary)
    print(e[["complexity", "rms_dex", "equation"]].to_string())
