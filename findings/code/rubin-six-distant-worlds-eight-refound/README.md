# Six unlisted distant worlds and eight found again

All positions are Rubin's own published alert values. Nothing was re-measured.

## Files

- `catalog.csv`: the 14 objects. Distances and widths of the unlisted six come with a low and a high value. Orbits are about the Solar System's centre of mass (mean ecliptic J2000); the epoch is MJD in TAI.
- `sightings.csv`: 144 sightings from 2026, with Rubin's `diaSourceId`.
- `sightings-2025.csv`: the 2025 sightings of the eight, from the Minor Planet Center.
- `tests.csv`: left-out nights and shifted fakes for the eight.
- `refit.py`: redoes the orbits of the eight and checks the table orbits of the six.
- `search/`: the search scripts as used (working scripts, lightly commented).

## The search

1. Unmatched Rubin alerts from November 2025 to 28 December 2026 were read from the ALeRCE broker's open database.
2. Near the point opposite the Sun, the Earth's motion makes everything slide backwards, by about 148 arcseconds per hour divided by the distance in au. Pairs of dots 12 minutes or more apart in one night were kept if they slide the way an object beyond 25 au must (`one.py`, `trk.py`).
3. Each track was compared with the Minor Planet Center's checker, one date per request.
4. Unmatched tracks were followed to other nights up to 32 days away (`hunt.py`, `hunt2.py`).
5. Every object left was tested against known distant objects with one orbit through both sets of sightings (`join.py`).

## Checks

- **The search finds known objects.** In a first test on 24 nights it found 15 distant objects without being told where they were. All 15 were already listed, 12 by the Minor Planet Center and three on Skydex.
- **Luck.** The hunt on other nights was repeated at 1,324 false places. None gave an object on three nights. Every unlisted object here has at least three.
- **Reversed sky.** With the Earth's motion turned around, 2 tracks with three or more dots passed the strict distance test, against 38 the right way round.
- **The eight.** 579 pairings of unmatched and known objects were tried. 15 fit to 0.65 arcseconds or better; the best of the rest missed by 2.6. Leaving out each 2026 night in turn, the orbit predicted it to 0.23 arcseconds or better. Of 240 copies shifted by 0.05 to 0.6 degrees, one could be fitted (for 2025 NU546, which also agrees in distance, tilt and brightness).
- **The six.** No orbit fits any of them together with a known distant object (225 tried, up to 5 degrees away for poorly tracked ones).
- **Pictures.** DW1 to DW4 show a dot that is absent from Rubin's older picture of the same spot. DW5 has faint stars behind it and is weaker.

## Seven matches that are not counted

Seven of the 15 matches had already been at least partly published, so they are left out: 2025 MN398, NH193, NL552 and NX546 (Gioele Cerati, arXiv:2611.38833), 2025 NC194 and NM547 (Ezequiel Alfaro, community.lsst.org/t/13100), and 2025 NX193 (older sightings by Cerati). None of the 144 sightings listed here is in their tables.

## Known gaps

- DW1 to DW5 have only four or five sightings each. That is below what the Minor Planet Center and Rubin ask for before linking a distant object. COS1 has 80 on eight nights.
- For DW2 to DW5 the distance is loose, and backwards orbits also fit. The table shows ordinary forward ones.
- Widths assume that 12 per cent of sunlight is reflected.
- The Minor Planet Center's file of isolated sightings was not checked. Rubin's own database may already link some of these.
- NASA's earlier orbits in `catalog.csv` are JPL's values on 29 December 2026.
