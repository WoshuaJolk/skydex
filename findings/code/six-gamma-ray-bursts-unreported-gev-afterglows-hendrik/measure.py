"""High-energy photons after six gamma-ray bursts. Needs only Python."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
ph = list(csv.DictReader(open(os.path.join(here, "photons.csv"))))
for b in csv.DictReader(open(os.path.join(here, "bursts.csv"))):
    p = [(float(q["minutes_after_burst"]), float(q["energy_GeV"])) for q in ph if q["burst"] == b["burst"]]
    t, e = max(p, key=lambda q: q[1])
    print(f"{b['burst']} at {b['ra_deg']} {b['dec_deg']} +- {b['error_radius_95_deg']} deg: {len(p)} photons from {min(p)[0]:.1f} to {max(p)[0]:.0f} min, {sum(q[1] > 1 for q in p)} above 1 GeV, highest {e:.1f} GeV at {t:.0f} min, test statistic {b['ts_own']} (own) and {b['ts_gtlike']} (Fermi software)")
