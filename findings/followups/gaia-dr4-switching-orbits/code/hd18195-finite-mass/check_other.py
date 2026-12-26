"""Run python check_other.py to continue the second HD 18195 model.

The input values and seed near m=0 are the alternate launch parameters in
Ricardo Pinho's HD 18195 control (doi:10.5281/zenodo.25211103). For each m,
correct x, yd and the time to the next symmetry crossing. Holding the
osculating stellar orbit fixed at launch means that the angular momentum
changes when x and yd are varied. Use the complex derivative of that
whole initial-value problem. Use fixed integrals only for the stability
test of the resulting launch.
"""

import csv
import numpy as np
from audit import flow, start, rhs, check, STEP, RTOL

B = 0.1754
E = 0.0892


def correct(m, Z, e=E, B=B, rtol=RTOL):
    z = np.array(Z, dtype=float)
    # Reflection symmetry requires zero binary radial speed and a
    # collinear third body with zero velocity along AB.
    selectors = [1, 3, 4]
    for _ in range(9):
        x, L, T = z
        y0, p, h = start(m, x, L, e, B)
        derivative = []
        for dx, dL in [(1j * STEP, 0), (0, 1j * STEP)]:
            yp, _, hp = start(m, x + dx, L + dL, e, B)
            final = flow(yp, p, hp, B, T, rtol)
            derivative.append(final.imag[selectors] / STEP)
        delta = final.real[selectors]
        if max(abs(delta)) < 1.0e-9:
            return z
        derivative.append(rhs(0.0, final.real, p, h, B)[selectors])
        step = np.linalg.solve(np.array(derivative).T, delta)
        if max(abs(step)) > 0.01:
            raise ArithmeticError("Oversized continuation step")
        z -= step
    raise ArithmeticError(f"Failed to converge at {m}, {z}, {delta}")


def rows(filename, ms, stop=lambda: False):
    starts = []
    with open(filename, "w") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(
            [
                "m",
                "x",
                "yd",
                "half_time",
                "k1",
                "k2",
                "rho",
                "closure",
                "det",
                "pair_misfit",
            ]
        )
        for m in ms:
            if stop():
                raise SystemExit("Stopped between mass steps")
            z = np.array([-0.87186723, 0.11092576, 2 * np.pi])
            if len(starts) >= 2:
                m0, z0 = starts[-2]
                m1, z1 = starts[-1]
                z = z1 + (z1 - z0) * (m - m1) / (m1 - m0)
            elif starts:
                z = starts[-1][1]
            z = correct(m, z)
            starts.append((m, z))
            s = check(m, *z, e=E, B=B)
            out.writerow([m, *z, *s])
            stream.flush()


MASSES = sorted(list(range(0, 81, 5)) + [72.6, 72.64, 72.65, 72.7])
if __name__ == "__main__":
    rows("reduced_other.csv", MASSES)
