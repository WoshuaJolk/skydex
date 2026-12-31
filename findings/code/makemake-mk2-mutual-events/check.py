"""Every number on the page, from the tables in this folder. Needs numpy; takes under a minute.

    python3 check.py

Each row of nights.csv is one night, telescope, band and detector: Makemake's magnitude after removing the distance term, and the loss that the
orbit predicts. nights_as_tested.csv is the table of the frozen test, whose distances and phase angles were wrong for the 19 Gaia rows of 2019. The fit has an offset per telescope and band, a slope with phase angle, one wave of spin, and two numbers of interest. `front`
multiplies the predicted loss, so MK2 gives 1 and no MK2 gives 0. `behind` does the same for passages behind Makemake, where it must be 0.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SPIN_HOURS = 11.4132
DETECTOR = .015                       # mag, how far one Palomar detector may lie from the others
FLOOR = {"Gaia": .004}                # mag; the scatter of the other telescopes is measured from their own nights
START = {"Pan-STARRS": .014, "Palomar": .017, "CFHT": .008}
LEAST_NIGHTS, EVENT, DEEP = 8, .002, .01


def table(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


class Nights:
    def __init__(self, name):
        self.rows = rows = table(name)
        number = lambda key: np.array([float(r[key]) for r in rows])
        word = lambda key: np.array([r[key] for r in rows])
        self.survey, self.band, self.chip = word("telescope"), word("band"), word("detector")
        self.mag, self.noise, self.new = number("reduced_mag"), number("frame_error_mag"), number("added_after_plan") > 0
        self.front, self.behind = number("loss_in_front_mag"), number("loss_behind_mag")
        phase = number("phase_angle_rad") if "phase_angle_rad" in rows[0] else np.radians(number("phase_angle_deg"))
        turn = 2*np.pi*(number("mjd")-number("light_time_days")-57000)*24/SPIN_HOURS
        self.shape = np.column_stack([phase, np.cos(turn), np.sin(turn)])
        self.base = np.column_stack([self.shape, *[(self.survey == s)*(self.band == b) for s, b in sorted(set(zip(self.survey, self.band)))]]).astype(float)
        self.shared = DETECTOR**2*((self.chip[:, None] == self.chip[None]) & (self.chip != "")[:, None])
        self.every = np.ones(len(rows), bool)
        self.fresh, self.deep = self.new | (self.front < EVENT), self.front > DEEP
        self.date = [r["date_utc"][:10] for r in rows]

    def sigma(self, scatter):
        return np.hypot([FLOOR.get(s) or scatter[s] for s in self.survey], self.noise)

    def covariance(self, scatter):
        return np.diag(self.sigma(scatter)**2)+self.shared


def solve(n, mag, columns, scatter, keep=None):
    """Generalised least squares; nights of one Palomar detector share an unknown offset."""
    keep = n.every if keep is None else keep
    A = np.column_stack([*columns, n.base])[keep]
    W = np.linalg.inv(n.covariance(scatter)[np.ix_(keep, keep)])
    cov = np.linalg.pinv(A.T@W@A)
    return cov@(A.T@W@mag[keep]), cov, W


def measured_scatter(n, mag):
    """Night-to-night scatter of each telescope, from nights without any passage."""
    calm, scatter = (n.front < EVENT) & (n.behind < EVENT), dict(START)
    B, noise, survey, chip = n.base[calm], n.noise[calm], n.survey[calm], n.chip[calm]
    for _ in range(12):
        c, cov, W = solve(n, mag, [], scatter, calm)
        left, variance = mag[calm]-B@c, n.sigma(scatter)[calm]**2
        for s in START:
            on = survey == s
            if on.sum() < LEAST_NIGHTS:
                continue
            for d in set(chip[on])-{""}:
                k = on & (chip == d)
                own = 1/variance[k]
                left[k] -= (left[k]*own).sum()/(own.sum()+1/DETECTOR**2)
            free = max(on.sum()-(cov*(B[on].T@W[np.ix_(on, on)]@B[on])).sum()-len(set(chip[on]))+1, 1)
            trial = np.arange(.005, .1, .0002)
            fits = (left[on]**2/(trial[:, None]**2+noise[on]**2)).sum(1) <= free
            scatter[s] = trial[np.argmax(fits)] if fits.any() else trial[-1]
    return scatter


def ratio(c, cov, k=0):
    return c[k]/np.sqrt(cov[k, k])


def sparse(name, key, count):
    """Predicted losses of many trial orbits: value of `key`, loss of every night."""
    out = {}
    for r in table(name):
        loss = out.setdefault(float(r[key]), np.zeros(count))
        if r["night"]:
            loss[int(r["night"])] = float(r["loss_mag"])
    return out


def average(n, scatter, chosen):
    """Mean of what the chosen nights miss, with the errors of the baseline fit and of shared detectors included."""
    A, V = np.column_stack([n.front, n.behind, n.base]), n.covariance(scatter)
    _, cov, W = solve(n, n.mag, [n.front, n.behind], scatter)
    w = chosen/n.sigma(scatter)**2
    w = w/w.sum()
    line = w-(w@A[:, 2:])@(cov@A.T@W)[2:]
    return f"{1000*line@n.mag:+.1f} ± {1000*np.sqrt(line@V@line):.1f} mmag fainter on {chosen.sum()} nights"


def left_out(n, scatter, k):
    """How much fainter one night is than a fit to all others predicts."""
    A, V = np.column_stack([n.front, n.behind, n.base]), n.covariance(scatter)
    c, cov, W = solve(n, n.mag, [n.front, n.behind], scatter)
    P = W-W@A@cov@A.T@W
    return 1000*(P@n.mag)[k]/P[k, k], 1000/np.sqrt(P[k, k])


def joint(n, title):
    scatter = measured_scatter(n, n.mag)
    c, cov, _ = solve(n, n.mag, [n.front, n.behind], scatter)
    d, dcov, _ = solve(n, n.mag, [n.front, n.behind], scatter, n.fresh)
    print(f"{title}: {len(n.rows)} nightly means on {len(set(n.date))} dates, scatter {({k: round(float(v)*1000, 1) for k, v in scatter.items()})} mmag")
    print(f"  all: front {c[0]:.2f} ± {cov[0, 0]**.5:.2f} ({ratio(c, cov):.1f} sigma), behind {c[1]:.2f} ± {cov[1, 1]**.5:.2f} ({ratio(c, cov, 1):.1f} sigma)")
    print(f"  three new events alone: front {d[0]:.2f} ± {dcov[0, 0]**.5:.2f} ({ratio(d, dcov):.1f} sigma)")
    wrong = [ratio(*solve(n, n.mag, [loss], scatter, n.front < EVENT)[:2]) for loss in sparse("wrong_places.csv", "shift_days", len(n.rows)).values() if (loss[n.front < EVENT] > DEEP).any()]
    print(f"  {len(wrong)} wrong places of MK2: at most {max(wrong):.1f} sigma")
    return scatter, c, ratio(c, cov), ratio(d, dcov)


def simulate(n, scatter, high, high_new, tries=1000):
    """Made-up Gaussian data without MK2, held against the statistics of the frozen test."""
    rng, sigma = np.random.default_rng(1), n.sigma(scatter)
    quiet = solve(n, n.mag, [], scatter, (n.front < EVENT) & (n.behind < EVENT))[0]
    chips, count = sorted(set(n.chip)-{""}), [0, 0]
    for _ in range(tries):
        shift = dict(zip(chips, rng.normal(0, DETECTOR, len(chips))))
        made = n.base@quiet+rng.normal(0, sigma)+np.array([shift.get(x, 0.) for x in n.chip])
        its = measured_scatter(n, made)
        count[0] += ratio(*solve(n, made, [n.front, n.behind], its)[:2]) >= high
        count[1] += ratio(*solve(n, made, [n.front, n.behind], its, n.fresh)[:2]) >= high_new
    print(f"{tries} made-up data sets without MK2: the new events as high in {count[1]}, all in {count[0]}")


def main():
    tested = Nights("nights_as_tested.csv")
    simulate(tested, *(lambda r: (r[0], r[2], r[3]))(joint(tested, "AS TESTED")))
    n = Nights("nights.csv")
    scatter, c, _, _ = joint(n, "CORRECTED")
    fainter, sigma = n.mag-n.base@c[2:], n.sigma(scatter)
    for k in np.where((n.front > EVENT) | (n.behind > EVENT))[0]:
        side, loss = ("front", n.front[k]) if n.front[k] > EVENT else ("behind", n.behind[k])
        print(f"  {side:6s} {n.rows[k]['date_utc']} {n.survey[k]:10s} predicted loss {loss*1000:4.1f}, measured {fainter[k]*1000:+5.1f} ± {sigma[k]*1000:4.1f} mmag{'  new' if n.new[k] else ''}")
    print("  average of the events:", average(n, scatter, n.deep))
    print("  30 April 2013 against a fit to all other nights: {:+.0f} ± {:.0f} mmag".format(*left_out(n, scatter, n.date.index("2013-04-30"))))
    for k in np.where(n.deep)[0]:
        keep = np.arange(len(n.rows)) != k
        a, b = (ratio(*solve(n, n.mag, [n.front, n.behind], scatter, x)[:2]) for x in (keep, keep & n.fresh))
        print(f"  without {n.date[k]}: all {a:.2f} sigma" + (f", new alone {b:.2f}" if n.new[k] else ""))
    palomar = (n.survey == "Palomar")[:, None]*n.shape
    for title, own in (("spin", palomar[:, 1:]), ("phase slope", palomar[:, :1]), ("spin and phase slope", palomar)):
        columns = [n.front, n.behind, *own.T]
        its = measured_scatter_with(n, own)
        print(f"  Palomar with its own {title}: all {ratio(*solve(n, n.mag, columns, its)[:2]):.1f} sigma, new alone {ratio(*solve(n, n.mag, columns, its, n.fresh)[:2]):.1f}")

    older = np.array([float(r["days_from_crossing_older_orbit"]) for r in n.rows])
    print("the event nights under the older orbit, days from an event:", *older[n.deep].round(1))
    print("older orbit, nights within 2.4 h of an event:", int((abs(older) < .1).sum()), "| within 12 h:", average(n, scatter, abs(older) < .5))

    scan = []
    for period, loss in sparse("trial_periods.csv", "period_days", len(n.rows)).items():
        scan.append((period, ratio(*solve(n, n.mag, [loss], scatter)[:2]) if (loss > DEEP).any() else 0.))
    best = max(scan, key=lambda s: s[1])
    print(f"periods {scan[0][0]} to {scan[-1][0]} days: best {best[0]:.4f} at {best[1]:.1f} sigma; at most {max(s for p, s in scan if abs(p-best[0]) > .003):.1f} more than 0.003 days away")
    with (HERE/"periods.csv").open("w", newline="") as f:
        csv.writer(f).writerows([("period_days", "dip_over_error"), *((f"{p:.4f}", f"{s:.3f}") for p, s in scan)])
    write_chart(n, fainter, sigma)


def measured_scatter_with(n, own):
    """The scatter when the baseline has extra columns."""
    base = n.base
    n.base = np.column_stack([base, own])
    try:
        return measured_scatter(n, n.mag)
    finally:
        n.base = base


def write_chart(n, fainter, sigma):
    percent = 100*(10**(-.4*fainter)-1)
    with (HERE/"makemake_brightness.csv").open("w", newline="") as f:
        out = csv.writer(f)
        out.writerow(("night", "days_from_crossing", "other_nights", "crossing_nights", "error_percent", "older_orbit"))
        for key, older in (("days_from_crossing", False), ("days_from_crossing_older_orbit", True)):
            for k, r in enumerate(n.rows):
                if abs(float(r[key])) < 4.2 and (n.deep[k] or not older):
                    value, event = f"{percent[k]:.2f}", n.deep[k] and not older
                    out.writerow((n.date[k], r[key], "" if n.deep[k] else value, value if event else "", f"{sigma[k]*92.1:.2f}" if event else "", value if older else ""))


if __name__ == "__main__":
    main()
