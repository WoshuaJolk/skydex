# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""Do the objects shine on the unused nights as much as they should?

    python unused_light.py [de440s.bsp]

unused_nights.csv has the light found at the calculated place on nights that the orbit of the object doesn't use, and the
light expected from the brightness in the position files. This program adds them up and shows, for each object, the share of the
expected light. Less than 100% must come out, because of how the nights were chosen: a night gave positions only if the
object showed at least 3 times the noise in both halves of it. So the good nights became positions, the brightness comes
from them, and the rest looks fainter.

How much fainter? The program plays this choice 20,000 times for each object: every night, used or not, gets its light
from the average brightness over all nights, plus noise; the same rule chooses; then the same share is taken. Once with
a steady brightness, and once with a brightness that varies from night to night by 0.2 magnitudes, as it may when an
elongated rock turns. At the end: the same for all objects together, the single nights on which an object should have
shown and didn't, and how many such nights chance gives. Writes nothing. Takes half a minute to a minute.
"""
import csv
import math
import os
import sys

import numpy as np

from jupiter_orbit import HERE, Planets, Positions, read_positions

TRIES, LIMIT, PHASE = 20000, 3.0, 0.044          # skies; times the noise in each half; magnitudes per degree of phase


def brightness(rows, planets):
    """Magnitude of every position as seen from 1 au from the Sun and the Earth, in full light."""
    p = Positions(rows, planets)
    sun = p.jupiter - np.array([planets.place(10, t) for t in p.left])
    earth = p.jupiter - p.observer
    r, d = np.linalg.norm(sun, axis=1), np.linalg.norm(earth, axis=1)
    phase = np.degrees(np.arccos((sun * earth).sum(1) / r / d))
    return np.array([float(row["mag"]) for row in rows]) - 5 * np.log10(r * d) - PHASE * phase


def share(pairs):
    """Light found, as a part of the light expected; every night counts by its expected signal."""
    return sum(found * expected for found, expected in pairs) / sum(expected ** 2 for _, expected in pairs)


def chosen(expected, factor, wobble, random):
    """Plays the choice of nights. For many skies: the light of the unused nights, and the light expected there (squared)."""
    light = (expected * factor)[None] * 10 ** (-0.4 * wobble * random.standard_normal((TRIES, len(expected))))
    halves = light[:, :, None] / math.sqrt(2) + random.standard_normal((TRIES, len(expected), 2))
    used = (halves >= LIMIT).all(2)
    relative = halves / (expected * factor / math.sqrt(2))[None, :, None]
    with np.errstate(invalid="ignore"):
        bright = (relative * used[:, :, None]).sum((1, 2)) / (2 * used.sum(1))       # the brightness that one would publish
    should = (expected * factor)[None] * bright[:, None]
    should[~np.isfinite(should)] = 0                                                 # no night was good enough: no orbit, no object
    return (halves.sum(2) / math.sqrt(2) * should * ~used).sum(1), (should ** 2 * ~used).sum(1)


if __name__ == "__main__":
    planets = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
    unused = {}
    with open(os.path.join(HERE, "unused_nights.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if line[0] != "#"):
            unused.setdefault(r["object"], []).append((float(r["signal_found"]), float(r["signal_expected"]), r["night_utc"]))
    random = np.random.default_rng(1)
    every, missing, by_chance, all_skies = [], [], 0.0, [np.zeros(TRIES) for _ in range(4)]
    print("object  nights used, unused   found  expected  share | this choice alone gives     as low or lower in")
    print("                                                     | steady   varying 0.2 mag   steady   varying")
    for name, rows in read_positions().items():
        rows = [r for r in rows if r["band"] == "Sr"]                              # without the night in the g filter
        h = brightness(rows, planets)
        signal = np.array([10 ** float(r["logSNR"]) for r in rows])
        half = signal * 10 ** (0.4 * (h - h.mean()))                               # what this half gives at the mean brightness
        nights = {}
        for i, r in enumerate(rows):
            nights.setdefault(r["trkSub"], []).append(i)
        used = [(math.sqrt((signal[i] ** 2).sum()), math.sqrt((half[i] ** 2).sum())) for i in nights.values()]
        rest = [(found, expected) for found, expected, _ in unused[name]]
        part, factor = share(rest), share(used + rest)
        expected = np.array([e for _, e in used + rest])
        skies = [x for wobble in (0.0, 0.2) for x in chosen(expected, factor, wobble, random)]
        all_skies = [a + b for a, b in zip(all_skies, skies)]
        steady, varying = (light[full > 0] / full[full > 0] for light, full in (skies[:2], skies[2:]))
        size = math.sqrt(sum(e ** 2 for _, e in rest))
        print("%-6s  %6d %8d  %10.1f  %8.1f  %4.0f%% | %5.0f%%  %8.0f%%  %13.0f%%  %8.0f%%"
              % (name, len(used), len(rest), part * size, size, 100 * part, 100 * np.median(steady), 100 * np.median(varying),
                 100 * (steady <= part).mean(), 100 * (varying <= part).mean()))
        every += rest
        for found, e, night in unused[name]:
            if e >= LIMIT:
                by_chance += 0.5 * (1 + math.erf((1 - part * e) / math.sqrt(2)))
                if found < 1:
                    missing.append("%s on %s (%.1f of %.1f)" % (name, night, found, e))
    print("\nAll objects together: %.0f%% of the expected light. This choice alone gives %.0f%% with a steady brightness and %.0f%% with one that varies."
          % (100 * share(every), 100 * np.median(all_skies[0] / all_skies[1]), 100 * np.median(all_skies[2] / all_skies[3])))
    print("Less than 1 times the noise where 3 or more is expected: %d nights, %s." % (len(missing), ", ".join(missing)))
    print("With the brightness of the unused nights, chance gives about %.0f such nights." % by_chance)
