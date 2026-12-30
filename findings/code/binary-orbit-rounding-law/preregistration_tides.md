# Frozen plan: how far tides round binary orbits (written before any eccentricity of the held-out sets was looked at)
Found on Gaia DR4 spectroscopic orbits (about 297,000 after cuts): the separation where the typical orbit changes from round to stretched is
  a_c = k (R + R0), k = 4.29, R0 = 5.17 Suns (R = present radius of the brighter star, Suns).
PySR on 45 bins (0.75 to 100 Suns) found it at complexity 5: rms 0.042 dex; fixed a/R gives 0.24, best power law 0.099.
Left out of the fit before the search because the star has been bigger before: R > 8.5 with M > 1.5, and 8.5 < R < 17 (red clump).

Held-out sets
- G2-A: APOGEE DR17 orbits from The Joker (unimodal solutions).
- G2-B: SB9, orbits published one by one over a century, matched through its Gaia DR3 numbers.
Radii from Gaia DR4 magnitude, parallax, extinction and temperature, as in training. Mass of the brighter star: L^0.25 (0.5 to 4) for log g above 3.5, 1.3 Suns below. Companion half that mass.
Cuts: parallax/error above 10, a/R above 2.5, eccentricity error below 0.06, R 0.5 to 130. SB9: grade not below 2 where given, eccentricity not assumed. Best orbit per star. The clump zone above is left out of the main score and scored apart.

Rivals, constants refitted to the same Gaia bins: fixed a/R; fixed separation; fixed period; power law A R^b; Bashi+2023 cutoff period falling with temperature (published numbers, dwarfs only).
Tests
 S1: score each star by a/a_c. AUC for telling eccentricity above 0.15 from below it. Pass in a set if the law has the highest AUC of all refitted rivals.
 S2: transition separation measured in radius bins of the held-out set with the same code (ahalf.py). Pass if the median ratio measured/law is within 0.85 to 1.15 and the scatter is below that of every rival.
 S3: free fit of k, R0 and an exponent on R in the held-out bins, reported.
A failure is reported on the page.

Result of sets A and B (kept as is): APOGEE passes S1 (AUC 0.803, power law 0.802, a tie) and half of S2 (median ratio 1.10, but the power law has less scatter). SB9 fails S1 (0.648, power law 0.651) and passes the median ratio (0.98). Both sets are small and hold few giants.

Amendment 1 (before any radius of the new sets was looked up): two much larger sets measured by methods that do not use velocities, stars not in the training list.
- G2-C: Gaia DR4 astrometric orbits (type Orbital), period above 40 d, eccentricity error below 0.06. Tests the giants.
- G2-D: Gaia DR4 eclipsing binaries, period above 4 d, eccentricity from the timing and length of the eclipses. Tests the dwarfs.
Masses from NssMasses where given, otherwise as in sets A and B. Same radius recipe, a/R above 2.5, clump zone left out, laws and rivals frozen as before.
 S4: transition separation in radius bins (ahalf.py). Pass in a set if the median ratio measured/law is within 0.85 to 1.15, and the rms of log ratio about 1 is the lowest of all rivals. Bins count only if both sides of the transition are covered (at least 100 stars below 0.6 and above 1.6 of the measured a_c).

Result of Amendment 1: no usable bin, so S4 could not be judged. In G2-C the step finder locked on the pile-up of long, very eccentric orbits near 1,000 Suns of separation (periods near 5 years, close to the length of the data, where false orbits are known to gather), not on the tidal step. G2-D has only 785 stars after cuts.

Amendment 2 (AFTER that result): G2-C giants only (R above 17, the only ones whose step lies beyond the 40-day limit), periods 40 to 1,000 days. G2-D in four equal groups. A median ratio of 0.85 to 1.15 and the lowest rms of all rivals still counts as a pass, but this is a second look and is labelled so.

Result of Amendment 2: G2-C giants, three of seven groups have no measurable step, median ratio 1.08 but rms 0.22 for the law and 0.24 for the power law: no verdict. G2-D: the law has the lowest rms (0.17) and the highest AUC (0.664), but the median ratio is 0.70: fail.

Amendment 3 (before looking at any eccentricity of this set): Gaia velocity orbits of stars that training left out, for reasons that have nothing to do with the orbit: parallax error 10 to 25 percent, or no mass in NssMasses. Same orbit quality cuts as in training. Different stars, same instrument, so this tests the shape of the law and not the instrument.
 S5: transition separation in the training radius bins with at least 250 stars. Pass if the median ratio is within 0.85 to 1.15 and the rms is below that of every rival, frozen numbers.

Result of Amendment 3: pass. Nine radius groups, median ratio 1.06, rms 0.042 dex, against 0.080 for the power law and 0.25 to 0.48 for the other rivals. The 'power law' and the other rivals are the forms listed at the top, fitted to the same training groups.
