# 71 Tau: orbit and weight of the companion

A is the bright star, B the companion. Weights are in Suns. "95%" is the range that holds 95% of the fits.

## Files
| file | what it is |
|---|---|
| `checks.py` | two quick tests from the tables here: Gaia's errors on bright stars, and the 1965 orbit (needs numpy; seconds) |
| `fit_orbit.py` | the orbit fit; writes `numbers.json` and `figure_draws.csv` (needs numpy, scipy, emcee; about 10 minutes). `python fit_orbit.py hipparcos` repeats it without Hipparcos, writes `numbers_hipparcos.json` and adds the fits without Hipparcos to `figure_draws.csv` |
| `occultation_1980.py` | the Moon's path in front of 71 Tau in 1980 (needs numpy, astropy; a minute) |
| `measure_hubble.py` | position and ultraviolet glow of B in the Hubble frames (needs astropy and files that are not attached, see its first lines) |
| `planted.py` | made-up orbits through the same fit, see Controls (needs numpy, scipy, emcee; about 2 minutes each) |
| `inner_pair.py` | how large a second, faster wobble Gaia's positions allow, and what is left of them after the orbit, for each of Gaia's two telescopes (needs numpy, scipy, emcee; about a minute) |
| `two_telescopes.py` | the fit with a separate image width for each telescope, see Limits (needs numpy, scipy, emcee; about 3 minutes per case) |
| `make_figure.py` | draws the figure (needs numpy, scipy, emcee, matplotlib, pillow) |
| `gaia_positions.csv` | 76 Gaia DR4 single-visit positions along the scan direction, in mas |
| `control_positions.csv` | the same for upsilon Tau, rho Tau and vB 108, which are about as bright |
| `velocities.csv` | 37 Gaia DR4 velocities and 17 TRES velocities (Torres, Stefanik & Latham 2026, table 3) |
| `second_fit.py` | a second, separately written fit, also with the occultation of 1980 (needs numpy, scipy, emcee, numba; 3 to 6 minutes per case); writes `numbers_second_fit.json` |
| `numbers.json` | results: middle value, 68% range, 95% range |
| `numbers_hipparcos.json` | the fits with Hubble, without the Hipparcos position, its motion, or both |
| `figure_draws.csv` | orbits and points drawn in the figure |

## Four fits
Four agents wrote separate fits to the same public data. The blind one did not know the answer and froze its prediction before it opened a Hubble frame. The last one (`second_fit.py`) was written on 26 December 2026 as a check of this entry; its author also averaged Gaia's raw readings again and got the same orbit. "With Hubble" means that the 1999 position is used as data. All four use the same positions and velocities, the same Hipparcos values and the same motion of the Hyades, so their agreement tests the code, not the data.

| quantity (95% range) | this folder, no Hubble | this folder, with Hubble | second agent, with Hubble | blind, no Hubble | blind, with Hubble | `second_fit.py`, no Hubble | `second_fit.py`, with Hubble |
|---|---|---|---|---|---|---|---|
| period, years | 16.5 (16.0-17.0) | 16.8 (16.5-17.0) | 16.8 (16.5-17.1) | 16.5 (15.8-17.0) | 16.7 (16.4-17.0) | 16.5 (16.0-17.0) | 16.8 (16.5-17.0) |
| eccentricity | 0.55 (0.43-0.65) | 0.61 (0.55-0.66) | 0.56 (0.48-0.62) | 0.55 (0.39-0.67) | 0.59 (0.52-0.66) | 0.54 (0.42-0.66) | 0.61 (0.55-0.66) |
| B, if A is a single star | 1.52 (1.32-1.78) | 1.61 (1.42-1.85) | 1.53 (1.37-1.71) | 1.42 (1.21-1.71) | 1.51 (1.32-1.72) | 1.51 (1.30-1.81) | 1.61 (1.42-1.85) |
| B, weight of A left free | 1.52 (0.96-2.34) | 1.54 (1.13-2.08) | 1.38 (0.99-1.86) | - | - | - | 1.51 (1.09-2.08) |
| B in February 1999, mas | 120 (93-152) | - | - | 113 (104-131) | - | 121 (110-135) | - |
| its direction, degrees | 198 (180-218) | - | - | 199 (178-225) | - | 199 (179-219) | - |

"A is a single star" means 1.8 to 2.4 (this folder and `second_fit.py`), 1.9 to 2.4 (second agent) or 1.95 +- 0.15 (blind). The entry quotes ranges that cover all of these, so some of them join two fits: the period range takes in fits with and without Hubble, and the range for February 1999 takes its distances from this folder and its directions from this folder and the blind fit. For "weight of A left free" it quotes the three fits with Hubble. The February 1999 figures of this folder are from the fit with the weight of A left free.

## How much the weight leans on Hipparcos
Weight of B, fits with Hubble in this folder (95% ranges):

| Hipparcos data used | A of 1.8 to 2.4 | weight of A left free | fits in which one normal star is bright enough |
|---|---|---|---|
| position and motion (adopted) | 1.61 (1.42-1.85) | 1.54 (1.13-2.08) | 0%, or 0.6% with A free |
| position only | 1.45 (1.27-1.69) | 1.57 (1.08-2.04) | 0%, or 1.4% |
| motion only | 1.25 (1.01-1.53) | 1.11 (0.77-1.64) | 1.3%, or 29% |
| none | 1.22 (0.98-1.52) | 1.11 (0.76-1.68) | 1.9%, or 29% |

The other agents found the same. `second_fit.py` without Hipparcos: 1.22 (0.97-1.53), or 1.10 (0.75-1.71) with A free. Second agent without Hipparcos, with our older Hubble position: 1.27 (1.01-1.58), or 1.21 (0.81-1.79) with A free. Blind agent without Hipparcos and Hubble: 1.10 (0.86-1.43); with the Hipparcos motion only: 1.14 (0.91-1.45).

So one position, from 1991, does most of the work. It does not clash with the other data: in the best fit the four Hipparcos numbers add 0.5 to chi-square. Its exact error matters little: with 5 instead of 1.5 mas for the position, and twice the error for the motion, the weight stays at 1.56 (1.35-1.82). Without Hipparcos the period stays near 17 years (16.3-17.4) as long as Hubble is used. Without both, the blind fit gives 13 to 23 years and no useful direction for February 1999; with the Hipparcos motion alone it gives 92 to 151 mas at 172 to 224 degrees. The place in January 2027 is then also less certain: 121 to 266 mas at 41 to 78 degrees without Hipparcos (both fits together).

A second family of orbits near 38 years fits worse by 22 (this folder), 23 (blind) and 24 (the author of `second_fit.py`) in log-likelihood or evidence.

## The lunar occultation of 5 August 1980
Peterson et al. (1981, AJ 86, 1090) say in their abstract that 71 Tau "appears to have been resolved for the first time". We could not read the paper. The Fourth Interferometric Catalog of the U.S. Naval Observatory lists the measurement: a companion 3.59 +- 0.11 mag fainter at 700 nm and 3.61 +- 0.14 at 450 nm, 8.9 +- 0.3 mas away along direction 173.2 degrees. An occultation gives the separation along one direction only. `occultation_1980.py` computes the Moon's path: of ten observatories, only Ithaca (New York) and Westford (Massachusetts) saw the Moon hide the star while the star was up. As seen from Westford it came back at direction 174 degrees, so the listed direction is plausible. We do not know from where it was observed.

Along that direction the orbit puts B 24 to 88 mas from A (A of 1.8 to 2.4; 15 to 92 with A free). We gave the occultation to the fit as one more number, with 5 degrees allowed for the slope of the Moon's edge:

| `second_fit.py`, A of 1.8 to 2.4 | with Hipparcos | without Hipparcos |
|---|---|---|
| mismatch | 2.4 sigma (2.6 with the raw readings) | 1.5 sigma |
| weight of B if it is the same star | 1.45 (1.33-1.63) | 1.24 (0.98-1.58) |
| period, years | 16.5 (16.3-16.6) | 16.5 (16.4-16.7) |

So it may be the same star, but the fit does not favour it. The light does not settle it either: 3.6 mag is 3.5% of the total, and our 95% limits are 2.8 to 3.8%. The occultation can hardly have shown another normal star of about 1 Sun circling close to A. At 8.9 mas or more it would move the light centre by 2.4 to 3.0 mas (at least 1.6 for an eccentricity of 0.5) within months, and Gaia's positions allow at most 0.6 (0.9 for eccentricities of 0.3 and 0.5), see `inner_pair.py`. A few orbits with an eccentricity above 0.7 could still hide.

Two similar stars, which Simon & Ayres (2000) considered because A is too bright, would not move the light centre and are not excluded. For such a pair of 2.6 to 3.4 Suns, B weighs 1.95 (1.73-2.25), and two equal normal stars of that weight would then probably also be too bright. Without Hipparcos B weighs 1.45 (1.15-1.82) in that case (`second_fit.py heavy_A_no_hipparcos`), and two equal normal stars would fit. Radick et al. (1982) saw no companion in the occultation of 12 September 1979, according to Simon & Ayres.

## The Hubble position
The slit is wide, so a source beside its centre shows shifted wavelengths. Simon & Ayres (2000) already measured B against A's own spectrum: a shift of -1.5 +- 0.1 A, about 64 mas across the slit, and 4 pixels along it, which they give as 0.12 arcsec directly south. Our first reading instead compared B with laboratory wavelengths and gave 130 mas at 181 degrees. The second agent found that A itself is shifted by about -0.55 A, which moves B closer. The script here gives -1.23 A against A. Our three later readings put B 102 to 106 mas along the slit and 50 to 76 mas across it (the blind one gave 58 to 76, +- 20). The fit uses 104 +- 5 and 55 +- 15; the script here gives 102 and 52, that is 115 mas at 187 degrees. A fifth reading, with other code, gave 105 and 51: 117 mas at 187 degrees. With the first position the weight of B came out as 1.95, which we dropped. The figure shows the position used in the fit, 118 mas at 186 degrees.

Mathur's note had already made this comparison: his 16-year branch predicts 117 to 122 mas towards the south. The fits here repeat it with a full orbit and error ranges.

## Controls
- Scatter about a straight path: 71 Tau 2.44 mas; upsilon Tau 0.18, rho Tau 0.28, vB 108 0.16.
- Scatter about the orbit: 0.50 mas beyond Gaia's own errors (0.56 rms in all), about twice the worst of these three stars.
- Second wobble: 40 planted wobbles of 2.3 mas came back as 2.0 to 2.6 mas (`inner_pair.py`).
- Planted orbits: 20 made-up orbits (period 14 to 20 years, B 0.8 to 2.3, A 1.8 to 2.4) with the same visits and errors went through the fit with Hubble. The true weight of B lay inside the 95% range in 19 and inside the 68% range in 11. The middle value was off by 8% (scatter), without a clear lean. The period came back within 0.6 years. The true light was above our 95% limit in 2 of 20.
- 1965 orbit: chi-square 1,812 for 54 velocities as published, 394 with its phase free, 194 for a constant velocity, 48 for the orbit here. The extra scatter in these numbers was set from our own fit.
- Speckle search of 9 January 1996 (Patience et al. 1998), which saw nothing: this orbit puts B only 36 to 55 mas from A on that date. Simon & Ayres guessed that it was too close to be seen.

## Limits
- The light limit (95%: 2.8 to 3.8%, depending on the fit) assumes how the light of B pulls Gaia's image centre. In this folder's fits with Hubble, 68% of the draws have enough light for two equal normal stars. For one normal star it is 0% with A of 1.8 to 2.4 and 0.6% with A free; the second agent's fit with A free gives 4.4%, and a run of the last fit on its own readings 1.0%. Without Hipparcos see the table above.
- With B 90 to 120 mas away along the scan, Gaia's preceding telescope puts A 0.35 +- 0.08 mas farther from B than the best orbit (24 visits), the following one 0.51 +- 0.13 mas nearer (22 visits). The whole pull by the light of B is only about 0.6 mas, so we repeated the fit with a separate image width for each (`two_telescopes.py`, with Hubble). The width of the preceding telescope comes out near its lower bound of 30 mas, so the image model is still crude.

| `two_telescopes.py` | B with Hipparcos | B without Hipparcos |
|---|---|---|
| A of 1.8 to 2.4 | 1.64 (1.44-1.88), light below 2.9% | 1.24 (0.99-1.54), light below 3.0% |
| weight of A left free | 1.66 (1.20-2.23), light below 3.0% | 1.24 (0.82-1.83), light below 3.2% |
| fits in which one normal star is bright enough | 0%, or 0.4% with A free | 2.6%, or 16% |

- For the white-dwarf comparison we took 14,500 K and 0.8 Suns because the coolest classical white dwarfs of the Hyades are about like that. At 1,270 A: 0.22 +- 0.05 seen (1e-15 erg/s/cm2/A), 11 expected from a black body and also 11 from a model atmosphere (Koester 2010, log g 8.3), which includes the wide hydrogen line at 1,216 A. Farther from that line, at 1,475 A: -0.18 +- 0.53 seen, 16 expected from a black body and 45 from the model. A black body of 10,000 K and 1.2 Suns would give 0.1 and would not be seen.
- Gaia's velocities sit about 4.7 km/s above the TRES scale in the fit. A spins at about 246 km/s, which makes its velocities hard to measure.

## Left out
- A bend in the timing of the star's pulsations agrees in sign with the orbit, but the pulsations also wander by themselves.
- Why A is about 1 magnitude brighter than the cluster's normal stars. Its weight is too uncertain to say.
