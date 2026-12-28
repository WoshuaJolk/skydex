# Plan 6: the loose ends (27 December 2026)

Written after the entry and its second round were public. The entry's Discussion leaves four things open: gravity reads high at the Giant
Ring; our control, the Sloan Great Wall, stood out at 3 sigma and not at the 5 we had asked for; one of the discoverers' tests reads high at
one scale, 350 Mpc; DESI could not be used at the Big Ring. This plan says how each is tested and what counts as an answer. Before it was
frozen only these numbers were seen: numbers expected, clouds counted outside RA 180 to 250, Dec 28 to 64, readings at random places
elsewhere, random or simulated clouds, simulated galaxies, and everything in plans 1 to 5 and the public entry.

## New light
- **Fresh DESI clouds.** `finder.py` of round two, unchanged, now also on the 32,550 DESI DR1 spectra of quasars that Zhu & Menard had searched:
  856,458 spectra in all. Every cloud within 2 arcsec and 0.004 in redshift of an entry in Zhu & Menard 2013 or Anand et al. 2021 is taken out.
- **Clouds left out by the discoverers.** Both rings were drawn from Anand et al. 2021, cut to quasars with i <= 20.5 and S/N >= 4 and to lines of 4 and
  2 sigma. 46% of that list fails the cuts and was never used. All of it is used here (minus repeats of used clouds).
- The two samples share no cloud with each other nor with the discovery. If clouds are random draws from the matter, the drawn and the undrawn are
  independent, so chance in the discovery does not return and real matter does. The yield of every sightline is measured outside the box
  above, by spectrum quality, quasar redshift and SDSS quality.
- Purity, fixed now: 0.70 for the DESI clouds (iron lines), 0.80 for the ones left out (seen in DESI spectra of the same quasars). An excess is
  given in real clouds: (found - expected) / (sum of purity x expected).

## A. The Giant Ring
1. Clouds. Main volume: the ring that its authors predicted from the arc. Also the ring seen by eye, the best-fitting ring, and the predicted ring
   without the arc's volume. Claims 0.40, 0.51, 0.56, 0.40 (our reading of their numbers). Scatter: 400 or more random places in the northern sky.
   **Confirmed** if the excess is 3 scatters above zero, **ruled out** if excess + 3 scatters is below the claim, else **undecided**; an undecided result 2
   to 3 scatters below the claim is called "disfavoured". Power, from 420 random places: scatter 0.145 (main), 0.140 (by eye), 0.135 (best fit). A ring of the claimed strength would be
   confirmed in 40%, 71% and 84% of places, an absent one ruled out in 43%, 75% and 89%. The clouds alone may therefore well end undecided for the main ring; point 2 is the decisive one.
2. One matter density for all tracers. Matter excess A in the main ring; galaxies show 2.1 A (+-10%), clouds 1.05 A (+-15%; our measured ratio 0.49 to
   galaxies), lensing A. Gaussian likelihood of Planck (+0.54 +- 0.23), eBOSS galaxies (+0.10 +- 0.07) and the new clouds. Reported: A, its 95% limit, and how far
   each tracer lies from it. The ring as claimed (clouds +40%, so A = 0.38) is ruled out if A + 3 errors is below 0.38. The same without the eBOSS
   galaxies but with DESI's galaxies, and without the arc's volume. The gravity excess is called **chance** if (a) A is ruled out as above and (b) at least 5% of the
   turned skies of point 3 have one reading as high; **unexplained** if only (a) holds; **matter** if A is 3 errors above zero.
3. How often is one of eight readings that high? All eight volumes of `weigh.py` turned rigidly together over Planck's map, 400 times. Counted: skies in which the highest
   reading, in units of its own scatter, reaches the 2.8 of the Giant Ring without the arc.

## B. The control
1. **Known matter in place of the arc.** Half of DESI's red galaxies in the arc's slice choose the densest balls of 30 Mpc radius. They are dealt to ten patchworks,
   each expecting as many clouds of our round-two list as the arc's hull (66). The other half of the galaxies then measures the real excess (in a simulated map: +1.6, close to the arc's claimed +1.3) and the
   clouds are counted by the arc's code. **Passed** if the ten together stand 5 scatters above zero and at least seven of ten reach 3. Null control: patchworks chosen
   in simulated galaxy maps, which know nothing of the real sky, must average within 2 errors of zero (one map was seen before the freeze: 672 found, 662 expected).
2. **Real giants.** The BOSS Great Wall is the largest system in the older SDSS survey, but DESI has seen only a fifth of it. So: the five richest systems (CMASS
   galaxies at redshift 0.42 to 0.53, linked at 14 Mpc) of which DESI has seen 80%, 189 to 276 Mpc long, counted in DESI galaxies that the older survey lacks. **Passed** if
   at least four of five stand 5 scatters out in the tube. The hull, the arc's main volume, is reported beside it.

## C. The 350 Mpc reading
The statistic is made blind to patchy coverage (waves of the sightlines, weighted by their expected clouds, are subtracted before squaring). Shares are against random clouds on the same sightlines.
1. The round-two sample again. 2. A sample without any cloud in common with it: ours that neither SDSS nor DESI has published, all DESI quasars. 3. The same
   rectangle in the two neighbouring slices (a fault of the survey would repeat there). 4. The same rectangle at 200 other places: how often is
   the share at 350 Mpc as small as at home, and how often the smallest of the three scales? 5. DESI's red galaxies in the rectangle: power at 350 Mpc
   against 25 simulated universes, and are their waves in step with those of the clouds?
- **Chance** if at least 5% of the other places have a best-of-three share as small as home, and the disjoint sample reads above 5% share at 350 Mpc, and the galaxies are not in step beyond 99% of random clouds.
- **Real structure** if the disjoint sample is below 1% or the galaxies' power exceeds all 25 universes with the clouds in step (beyond 99%).
- Else **undecided**.

## D. The Big Ring
DESI DR1 has no dark-time quasar behind it that our list could use (0 sightlines through the volume), so DESI cannot test it yet; its DR2 is not public. The clouds left out by the discoverers can: 22.8 expected.
Claim 0.75, scatter 0.265 (420 places): confirmed in 44%, ruled out in 46% (disfavoured or ruled out in 77%). Same verdict rule as A1.

## What is reported in any case
All verdicts, with nulls and undecided ones, the power of each test, and every change made after the freeze. A helper who has not seen our reasoning gets the
results, code and data and is asked to break them.

Frozen: 2026-12-27 09:42 UTC
