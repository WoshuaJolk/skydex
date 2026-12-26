"""Long IAS15 integrations and signed passages around each component.

A finite-mass binary precesses. Anchoring repeats to a crossing in the
rotating frame avoids spurious phase drift against a fixed tube of time.
Every accepted step is checked. A loop is counted only if the signed
passage order and the spacing of successive groups agree with the seed.
"""

import math
from orbit import simulation, X, YD, MU

TARGET = "ABBBBAA"
PERIOD = 4 * math.pi
N = 1000


def repeat(m, launch, x, yd, tilt, dv, eps, stop, n=N):
    s = simulation(m, x, yd, tilt, dv, eps)
    a, b, c = s.particles
    step = s.steps
    e0 = s.energy()
    l0 = s.angular_momentum()
    # Normalized complex projection on the initial binary plane.
    # The instantaneous line AB sits on the real axis, A=0, B=1.
    lx, ly, t0 = x + MU, 0.0, 0.0
    letters, completed = 0, 0
    t1 = 0.0
    reason = "ok"
    limit = "none"
    max_r2 = 0.0
    min_a2 = min_b2 = 10.0
    max_dt = 0.0
    err = 0.0
    close = 0.0
    end_time = (n + 0.25) * PERIOD
    while completed < n:
        step(1)
        t = s.t
        u, v = b.x - a.x, b.y - a.y
        g, h = c.x - a.x, c.y - a.y
        d2 = u * u + v * v
        px, py = (u * g + v * h) / d2, (u * h - v * g) / d2
        r2 = c.x * c.x + c.y * c.y + c.z * c.z
        da2 = g * g + h * h + (c.z - a.z) ** 2
        db2 = (g - u) ** 2 + (h - v) ** 2 + (c.z - b.z) ** 2
        if da2 < min_a2:
            min_a2 = da2
        if db2 < min_b2:
            min_b2 = db2
        if r2 > max_r2:
            max_r2 = r2
        # 0.01 a is an annotation. A very close approach or a distant
        # excursion stops the run, without an assertion about ultimate escape.
        if not close and (da2 < 0.0001 or db2 < 0.0001):
            close = t / PERIOD
        if r2 > 25 or da2 < 1.0e-6 or db2 < 1.0e-6:
            limit = "outside_5a" if r2 > 25 else "inside_0.001a"
            if reason == "ok":
                reason = "guard"
            break
        if reason == "ok":
            # Require projected steps below 90 degrees around either star.
            if px * lx + py * ly < 0 or (px - 1) * (lx - 1) + py * ly < 0:
                reason = "undersampled"
            # Upward rays from x=0 and 1. Letters are positive (upper case)
            # and negative (lower case) signed crossings. We also flag steps
            # that would skip the whole segment between the two stars.
            cross_a = (lx > 0) != (px > 0)
            cross_b = (lx > 1) != (px > 1)
            if cross_a and cross_b:
                reason = "undersampled"
            elif cross_a or cross_b:
                offset = 0 if cross_a else 1
                frac = (lx - offset) / (lx - px)
                if ly + frac * (py - ly) > 0:
                    char = "Aa" if cross_a else "Bb"
                    char = char[0 if lx > offset else 1]
                    index = letters % 7
                    if char != TARGET[index]:
                        reason = f"expected_{TARGET[index]}_saw_{char}"
                    elif not index:
                        # Count whole repeats from one first A to the next.
                        tc = t0 + frac * (t - t0)
                        if letters:
                            delta = abs((tc - t1) / PERIOD - 1)
                            if delta > 0.1:
                                reason = "timing"
                            else:
                                max_dt = max(max_dt, delta)
                                completed += 1
                                if completed % 20 == 0:
                                    if stop():
                                        raise SystemExit("Stopped between repeats")
                                    err = max(err, abs(s.energy() / e0 - 1.0))
                        t1 = tc
                    letters += 1
            if t - t1 > 1.15 * PERIOD and reason == "ok":
                reason = "timeout"
        # Keep following after a lost pattern to distinguish losing the
        # counts from actually leaving a chosen region.
        elif t >= end_time:
            break
        if reason != "ok" and s.steps_done % 10000 == 0:
            if stop():
                raise SystemExit("Stopped between repeats")
        lx, ly, t0 = px, py, t
    l1 = s.angular_momentum()
    dl = math.dist(l0, l1) / math.sqrt(sum(v * v for v in l0))
    return dict(
        m=m,
        launch=launch,
        tilt_deg=tilt,
        dv_fraction=dv,
        epsilon=eps,
        planned=n,
        repeats=completed,
        reason=reason,
        guard=limit,
        elapsed_cycles=t / PERIOD,
        first_lt_0p01a=close,
        min_A=math.sqrt(min_a2),
        min_B=math.sqrt(min_b2),
        max_radius=math.sqrt(max_r2),
        max_period_error=max_dt,
        relative_dE=max(err, abs(s.energy() / e0 - 1.0)),
        relative_dL=dl,
        steps=s.steps_done,
    )


def trials(family, stop):
    scenarios = []
    for m in (0, 1, 10, 20, 30, 40, 60, 70, 75, 79, 80, 85, 100):
        scenarios.append((m, "seed", 0.0, 0.0))
        if m:
            scenarios.append((m, "corrected", 0.0, 0.0))
    for m in (1, 40, 75, 85):
        for tilt in (0.5, 1.0, 1.5, 2.0):
            scenarios.append((m, "corrected", tilt, 0.0))
        for dv in (-0.001, -0.0001, 0.0001, 0.001):
            scenarios.append((m, "corrected", 0.0, dv))
    for eps in (1.0e-9, 1.0e-11):
        for m, launch, tilt, dv in scenarios:
            if eps < 1.0e-10 and not (
                (m in (1, 30, 40, 75, 85, 100) and not tilt and not dv)
                or (m in (1, 40, 75) and (tilt == 1 or dv == -0.001))
            ):
                continue
            if stop():
                raise SystemExit("Stopped between runs")
            x, yd = X, YD
            if launch == "corrected":
                x, yd = float(family[m]["x"]), float(family[m]["yd"])
            yield repeat(m, launch, x, yd, tilt, dv, eps, stop)
