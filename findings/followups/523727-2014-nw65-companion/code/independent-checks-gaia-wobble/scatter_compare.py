"""Do Gaia's readings disagree more inside a pass for bodies with known moons? From bodies.csv. Needs: pandas scipy.
scatter = squared differences of readings from their pass average, over squared listed errors, per degree of freedom.
bodies.csv: 100 numbered bodies beyond 5.5 au from gaiadr4.sso_observation; moons from Johnston's archive (Dec 2026)."""
from pathlib import Path
import pandas as pd
from scipy.stats import mannwhitneyu

b = pd.read_csv(Path(__file__).resolve().parent / "bodies.csv")
target = b[b.number == 523727].iloc[0]
print(f"2014 NW65: scatter {target.scatter:.2f}, rank {int((b.scatter > target.scatter).sum()) + 1} of {len(b)}")
rest = b[b.number != 523727]
for limit in (20.2, 20.5):                       # bodies with no G value are fainter than about 20.7
    q = rest[rest.g_mag.fillna(20.8) >= limit]
    yes, no = q[q.known_moon == "yes"].scatter, q[q.known_moon == "no"].scatter
    p = mannwhitneyu(yes, no, alternative="greater")[1]
    print(f"G >= {limit}: known moon n={len(yes)} median {yes.median():.2f}; none known n={len(no)} median {no.median():.2f}; p={p:.1g}")
