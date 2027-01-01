# Copyright (c) 2027 Mars Projects LLC. MIT License.
"""Fits orbits around Jupiter to positions on the sky. Used by fit_orbits.py and leave_one_season_out.py.

Units: au, days (TDB), degrees, arcseconds. Axes: ICRF. All orbits are relative to the center of mass of the
Jupiter system.

Forces: the Jupiter system (planet and large moons together), Jupiter's flattening, the four Galilean moons
averaged along their orbits, the Sun and the seven other planets.
"""
import csv
import glob
import os

import numpy as np
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.stats import chi2 as chi_square

iers.conf.auto_download = False                  # the table of the Earth's rotation that comes with astropy is enough
iers.conf.auto_max_age = None

HERE = os.path.dirname(os.path.abspath(__file__))
EPHEMERIS_URL = "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp"

AU = 149597870.7                                 # km
LIGHT = 299792.458 * 86400 / AU                  # speed of light, au per day
ARCSEC = np.degrees(1) * 3600                    # arcseconds in one radian
GM_UNIT = 86400.0 ** 2 / AU ** 3                 # km^3/s^2 -> au^3/day^2

# Constant of gravity times mass, km^3/s^2, as in JPL's DE440. The keys are the body numbers in that file.
GM_JUPITER = 126712764.1 * GM_UNIT
GM = {10: 132712440041.279, 1: 22031.868551, 2: 324858.592, 3: 403503.235625, 4: 42828.375816,
      6: 37940584.8418, 7: 5794556.4, 8: 6836527.10058}

# Jupiter's flattening (J2 = 0.014696572 for a radius of 71,492 km), and the four Galilean moons as rings
# (constant of gravity times mass, distance in km). Both act along Jupiter's axis.
RINGS = [(5959.9155, 421800.0), (3202.7121, 671100.0), (9887.8328, 1070400.0), (7179.2834, 1882700.0)]
BULGE = (0.014696572 * 71492.0 ** 2 + 0.5 * sum(m * a * a for m, a in RINGS) / 126712764.1) / AU ** 2
POLE_RA, POLE_DEC = np.radians([268.057, 64.495])
POLE = np.array([np.cos(POLE_DEC) * np.cos(POLE_RA), np.cos(POLE_DEC) * np.sin(POLE_RA), np.sin(POLE_DEC)])

# East longitude and the two parallax constants from the Minor Planet Center's list of observatory codes.
SITES = {"W84": (289.19358, 0.865572, -0.499793),       # Cerro Tololo, Dark Energy Camera
         "T14": (204.53109, 0.941717, 0.337240),        # Canada-France-Hawaii Telescope, Maunakea
         "269": (289.30914, 0.875510, -0.482349)}       # Magellan Baade Telescope, Las Campanas

OBLIQUITY = np.radians(23.4392911)                      # of the ecliptic, J2000
STEP = np.array([4e-6] * 3 + [4e-8] * 3)                # small changes for the derivatives, au and au/day
LIMIT = np.array([0.01] * 3 + [5e-5] * 3)               # largest change in one round of the fit


# ------------------------------------------------------------------ planets

class Planets:
    """Places of the Sun and the planets from JPL's file de440s.bsp."""

    def __init__(self, path):
        if not os.path.isfile(path):
            raise SystemExit("Planet file not found: %s\nPlease download it from JPL (33 MB):\n%s" % (path, EPHEMERIS_URL))
        self.kernel = SPK.open(path)
        # The Sun and the other planets as seen from Jupiter: a smooth curve through one place per day, 2000 to 2030.
        days = np.arange(2451544.5, 2462867.5)
        jupiter = self.place(5, days)
        self.around_jupiter = CubicSpline(days, np.stack([self.place(b, days) - jupiter for b in GM], axis=1),
                                          extrapolate=False)

    def place(self, body, jd):
        """Place of a body relative to the center of mass of the solar system, au."""
        return self.kernel[0, body].compute(jd)[:3].T / AU

    def earth(self, jd):
        return self.place(3, jd) + self.kernel[3, 399].compute(jd)[:3].T / AU


# ------------------------------------------------------------------ positions

def read_positions(folder=HERE):
    """All positions in the ADES files (.psv) of a folder, by object and time: {"EMv81": [row, ...]}"""
    objects = {}
    for file in sorted(glob.glob(os.path.join(folder, "*.psv"))):
        with open(file, encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f if line[0] not in "#!"]
        names = lines[0].split("|")
        for line in lines[1:]:
            row = dict(zip(names, (cell.strip() for cell in line.split("|"))))
            objects.setdefault(row["trkSub"].rstrip("abcdefghijklmnopqrstuvwxyz"), []).append(row)
    if not objects:
        raise SystemExit("No position files (.psv) in " + folder)
    return {name: sorted(objects[name], key=lambda r: r["obsTime"]) for name in sorted(objects, key=lambda n: int(n[3:]))}


class Positions:
    """Positions of one object, with everything about them that does not depend on its orbit."""

    def __init__(self, rows, planets):
        self.rows, self.planets, self.n = rows, planets, len(rows)
        self.error = np.array([[float(r["rmsRA"]), float(r["rmsDec"])] for r in rows])            # arcsec
        time = Time([r["obsTime"].rstrip("Z") for r in rows], scale="utc")
        self.jd = time.tdb.jd
        ra, dec = np.radians([[float(r["ra"]), float(r["dec"])] for r in rows]).T
        self.sight = np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)
        self.east = np.stack([-np.sin(ra), np.cos(ra), 0 * ra], -1)
        self.north = np.stack([-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)], -1)
        self.observer = planets.earth(self.jd) + np.array([telescope(r["stn"], t) for r, t in zip(rows, time)])
        self.delay = np.zeros(self.n)                                          # travel time of the light from Jupiter
        for _ in range(4):
            jupiter = planets.place(5, self.jd - self.delay)
            self.delay = np.linalg.norm(jupiter - self.observer, axis=1) / LIGHT
        self.left = self.jd - self.delay                                       # when the light left Jupiter
        self.jupiter = planets.place(5, self.left)
        self.jupiter_speed = (planets.place(5, self.left + 0.05) - planets.place(5, self.left - 0.05)) / 0.1


def telescope(code, time):
    """Place of a telescope relative to the center of the Earth, au. Code 500 is the center itself."""
    if code == "500":
        return np.zeros(3)
    longitude, cos_part, sin_part = SITES[code]
    longitude = np.radians(longitude)
    ground = EarthLocation.from_geocentric(6378.137 * cos_part * np.cos(longitude),
                                           6378.137 * cos_part * np.sin(longitude), 6378.137 * sin_part, unit="km")
    return ground.get_gcrs_posvel(time)[0].xyz.to_value("AU")


# ------------------------------------------------------------------ motion

def fly(states, epoch, days, planets):
    """Carries objects around Jupiter. states: (orbits, 6), places and speeds at the epoch. Returns both at all days."""
    gm = np.array(list(GM.values()))[:, None, None] * GM_UNIT

    def change(t, y):
        y = y.reshape(6, -1)
        r, v = y[:3], y[3:]
        r2 = (r * r).sum(0)
        distance = np.sqrt(r2)
        height = POLE @ r / distance                                           # sine of the angle to Jupiter's equator
        pull = -GM_JUPITER / (r2 * distance) * r
        pull -= 1.5 * GM_JUPITER * BULGE / (r2 * r2 * distance) * (
            (1 - 5 * height ** 2) * r + 2 * height * distance * POLE[:, None])
        p = planets.around_jupiter(t)[:, :, None]                              # (bodies, 3, 1)
        d = p - r
        d2, p2 = (d * d).sum(1, keepdims=True), (p * p).sum(1, keepdims=True)
        pull += (gm * (d / (d2 * np.sqrt(d2)) - p / (p2 * np.sqrt(p2)))).sum(0)
        return np.concatenate([v, pull]).ravel()

    out = np.empty((len(states), len(days), 6))
    for side in (days >= epoch, days < epoch):
        if side.any():
            order = np.argsort(np.abs(days[side] - epoch))
            times = days[side][order]
            y = solve_ivp(change, (epoch, times[-1]), np.asarray(states).T.ravel(), method="DOP853",
                          t_eval=times, rtol=1e-9, atol=1e-12).y
            out[:, np.flatnonzero(side)[order]] = y.reshape(6, len(states), -1).transpose(1, 2, 0)
    return out[..., :3], out[..., 3:]


def compare(states, epoch, positions):
    """Where each orbit shows the object, minus where it was measured: (orbits, positions, 2), arcsec east and north."""
    place, speed = fly(states, epoch, positions.left, positions.planets)
    line = positions.jupiter + place - positions.observer
    late = positions.delay - np.linalg.norm(line, axis=-1) / LIGHT             # the object is nearer or farther than Jupiter
    line = line + (positions.jupiter_speed + speed) * late[..., None]
    along = (line * positions.sight).sum(-1)
    return np.stack([(line * positions.east).sum(-1), (line * positions.north).sum(-1)], -1) / along[..., None] * ARCSEC


# ------------------------------------------------------------------ fit

class Fit:
    """The orbit with the smallest misfit: least squares, every position weighted with its own error."""

    def __init__(self, positions, start, epoch, rounds=40):
        self.positions, self.epoch = positions, epoch
        state = np.array(start, float)
        miss, change = self._look(state[None])[0]
        for _ in range(rounds):
            length = np.linalg.norm(change, axis=0)
            u, s, vt = np.linalg.svd(change / length, full_matrices=False)
            # The full step and four more careful ones, tried at once. The best one counts.
            steps = [-(vt.T @ (s * (u.T @ miss) / (s * s + care))) / length for care in (0, 1e-9, 1e-8, 1e-7, 1e-5)]
            steps = [step / max(1, np.abs(step / LIMIT).max()) for step in steps]
            looks = self._look(state + np.array(steps))
            best = min(range(len(steps)), key=lambda k: looks[k][0] @ looks[k][0])
            gain = miss @ miss - looks[best][0] @ looks[best][0]
            if gain > 0:
                state = state + steps[best]
                miss, change = looks[best]
            if gain < 1e-6:
                break
        length = np.linalg.norm(change, axis=0)
        s, vt = np.linalg.svd(change / length, full_matrices=False)[1:]
        self.state = state
        self.covariance = (vt.T / s ** 2 @ vt) / np.outer(length, length)
        self.misfit = float(miss @ miss)                                       # sum of (distance / error)^2
        self.free = 2 * positions.n - 6                                        # measured numbers minus those of the orbit
        self.off = miss.reshape(-1, 2) * positions.error                       # arcsec, orbit minus measured
        self.rms = float(np.sqrt((self.off ** 2).mean()))

    def _look(self, states):
        """For each state: the misses in units of their errors, and how they change with the six numbers of the orbit."""
        miss = compare(np.concatenate([neighbors(s) for s in states]), self.epoch, self.positions) / self.positions.error
        return [(m[0], slope(m)) for m in miss.reshape(len(states), 13, -1)]

    def at(self, positions):
        """The orbit against other positions: distances east and north, and the covariance of the calculated places."""
        off = compare(neighbors(self.state), self.epoch, positions).reshape(13, -1)
        return off[0].reshape(-1, 2), slope(off) @ self.covariance @ slope(off).T

    def elements(self):
        """The usual numbers of the orbit (see elements) and their errors."""
        e = np.array([elements(s) for s in neighbors(self.state)])
        return e[0], np.sqrt(np.diag(slope(e) @ self.covariance @ slope(e).T))


def neighbors(state):
    """An orbit and twelve others close to it, for the derivatives."""
    return np.concatenate([[state], state + np.diag(STEP), state - np.diag(STEP)])


def slope(values):
    return ((values[1:7] - values[7:]) / (2 * STEP[:, None])).T


def elements(state):
    """Size (million km), e, tilt, node, argument of the point nearest to Jupiter, mean anomaly (deg, ecliptic J2000),
    period (days)."""
    c, s = np.cos(OBLIQUITY), np.sin(OBLIQUITY)
    r, v = np.reshape(state, (2, 3)) @ np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    distance = np.linalg.norm(r)
    a = 1 / (2 / distance - v @ v / GM_JUPITER)
    h = np.cross(r, v)
    node = np.array([-h[1], h[0], 0]) / np.hypot(h[0], h[1])
    near = np.cross(v, h) / GM_JUPITER - r / distance                          # points to the nearest point, length e
    e = np.linalg.norm(near)
    tilt = np.arccos(h[2] / np.linalg.norm(h))
    peri = np.arctan2(near @ np.cross(h, node) / np.linalg.norm(h), near @ node)
    x = np.arctan2(r @ v / np.sqrt(GM_JUPITER * a), 1 - distance / a)
    angles = np.degrees([tilt, np.arctan2(node[1], node[0]), peri, x - e * np.sin(x)]) % 360
    return np.array([a * AU / 1e6, e, *angles, 2 * np.pi * np.sqrt(a ** 3 / GM_JUPITER)])


def read_start(folder=HERE):
    """Starting points of the fits from start.csv: {"EMv81": (state, epoch)}"""
    with open(os.path.join(folder, "start.csv"), encoding="utf-8") as f:
        rows = [row for row in csv.reader(f) if row and row[0][0] != "#"][1:]
    return {row[0]: (np.array(row[2:8], float), float(row[1])) for row in rows}


def chance(off, covariance):
    """How often would distances this large or larger happen by chance?"""
    return float(chi_square.sf(off @ np.linalg.solve(covariance, off), len(off)))
