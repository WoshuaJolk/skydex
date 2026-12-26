"""HD 18195 launch conditions and REBOUND setup.

Seed from Shane Ross via Ricardo Pinho, doi:10.5281/zenodo.25211103,
scripts/21_hd18195_ross_cycler_A12.py, 'ross_exact', not the rounded variant.
All other masses, kicks and corrected launch parameters are numerical experiments.
"""

import math
from typing import NamedTuple
import rebound

MU, E = 0.175379, 0.08912617510407744
X, YD = -0.8716723892202598, 0.11057742936958961
EARTH = 1.96e-6  # m_Earth / (m_A + m_B), as in the original control


class Binary(NamedTuple):
    mu: float
    e: float
    x0: float
    yd0: float

    @property
    def d(self):
        return 1 - self.e

    @property
    def v(self):
        return math.sqrt((1 + self.e) / self.d)


REFERENCE = Binary(MU, E, X, YD)
ROUNDED = Binary(0.1754, 0.0892, -0.87186723, 0.11092576)
# G = m_A + m_B = a_AB = 1. The initial stellar separation and relative
# speed at osculating pericentre are D and V. The reference time unit is
# 101.363 d / (2*pi). The finite-mass orbit is periodic modulo rotation.


def simulation(m, x=X, yd=YD, tilt=0.0, dv=0.0, eps=1e-9, binary=REFERENCE):
    """Tilt the velocity relative to A around AB in degrees; dv is fractional."""
    A, B = 1 - binary.mu, binary.mu
    D, V = binary.d, binary.v
    s = rebound.Simulation()
    s.integrator = "ias15"
    s.integrator.epsilon = eps  # REBOUND 5
    s.add(m=A, x=-D * B, vy=-V * B)
    s.add(m=B, x=D * A, vy=V * A)
    # yd is dy/df in the pulsating rotating frame. At pericentre the
    # planet's inertial speed relative to the stellar COM is V*(x+yd).
    u = V * (x + yd + B) * (1 + dv)
    angle = math.radians(tilt)
    s.add(m=EARTH * m, x=D * x, vy=u * math.cos(angle) - V * B, vz=u * math.sin(angle))
    s.move_to_com()
    return s
