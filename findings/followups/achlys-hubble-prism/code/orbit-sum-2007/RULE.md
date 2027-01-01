# Rule for the one read of the 2007 WFPC2 images of Achlys (written before any of them was opened)

Object: (208996) Achlys = 2003 AZ84, known and public. Question: is the moon of 2 December 2005 (Brown and Suer, IAUC 8812) in the 20 WFPC2/PC images of programme 11169 (five visits, 21 October to 10 November 2007; each 2 x 400 s F606W and 2 x 500 s F814W)?

## What has been seen before this rule
- 2005 ACS images: opened (first test, passed: 0.220", PA 321).
- 2007 Achlys images: headers only. From the public Skydex study (Li, Mohammad and Salunkhe, 26 December 2026) I used the integer pixel centres and peak brightness of Achlys, and I know their result: no moon found visit by visit, with low power at 0.22". I did not read their 2007 pixels or their 2007 scores.
- Quaoar cutouts of the same programme (their tables): opened, used as the real-frame control.

## Method (programs: run2007.py, search.py, psf.py, geom.py, sim.py)
1. Achlys' light: one pupil model per filter fitted to all ten images, with place, flux, background, focus and jitter free for each image. The residual common to the OTHER visits is then subtracted. Pixels no allowed moon can make (cosmic rays) are dropped.
2. Each visit gives a map of moon brightness and its error out to 0.58". The error is raised to the scatter measured in rings when that is larger.
3. Orbits: 2 million bound orbits through the 2005 place (0.22 +- 0.01", 321 +- 2 deg), all planes, e 0-0.6, mass 1.2-3.0e20 kg (density about 0.6-1.5; widened from 1.6-2.1e20 before opening, because moons round a lighter or heavier Achlys were lost 13-15 points more often), log-uniform size up to 100,000 km.
4. Brightness allowed: 0.75 +- 0.35 % of the primary (published 1.0 %, measured here about 0.5 %).

## Two doors
- **Door A (sum along orbits)**: A = ln of the mean likelihood over all orbits. Passes if A > TA and the best orbit has S/N 2 or more in at least 3 visits.
- **Door B (one visit)**: a peak with S/N > TB between 0.11" and 0.56", not on light that is fixed to the detector in Quaoar's frames, with an orbit through 2005 within 0.05" of it, on which every other visit is either seen (S/N 2.5 or more) or not in conflict (no more than 2.5 sigma below the same brightness).
- TA and TB come from thresholds.py, from controls only: each door gets half of a false chance of 1 in 1,000. TB is never below the highest moonless peak in any control. Values: thr.txt.

## Words
- **"Recovered"**: door A; or door B with a second visit at S/N 2.5 or more on the same orbit.
- **"Seen once, not confirmed"**: door B alone.
- **"Nothing found"**: neither. Then we say only: no moon found, with the power measured in the same images at 5.6 and 5.0 mag. We do not say the moon does not exist.
- If the same images, with the candidate emptied, give more than 6 false alarms in 3,000 random sky turns, the words "recovered" and "seen once" are withdrawn.
- If the fit of the primary fails its check (chi2 above 20 or more than 15 % of pixels dropped), the program stops: no result.
- One read. No change of thresholds, orbits or masks afterwards. Any later look is called exploratory.

## Controls
- Simulated data sets without a moon, each turned at random per visit; sets of five made of Quaoar's three real visits (Weywot subtracted from the frames, each visit used once, turned and mirrored) and two simulated visits. Limit: only three independent real visits, so odd ghosts are tested only in part. The thresholds are set on these same controls, so the count of false alarms in them is not an independent test; the 3,000 turns of the Achlys images are.
- Reversed visit order is reported but is not a test here: the visits are almost symmetric in time, and a reversed orbit is also an orbit.
- After the read: 3,000 random turns and 200 planted moons (100 at 5.0, 100 at 5.6 mag) in the same images.
- NICMOS, 17 December 2007: not in the rule (one roll only, nothing to model the primary from). It may be used afterwards to check a predicted place, and that is called exploratory.

## Numbers from the controls (before opening)
- Thresholds from thresholds.py: TA = 1.77, TB = 5.99.
- False alarms, both doors together: 3 in 4,320 simulated controls (24 independent data sets), 2 in 3,000 controls with the real Quaoar visits.
- "Recovered" at 5.6 mag: 50 +- 4 % of 192 planted moons. At 5.0 mag: 88 +- 3 % of 96.
- At 5.6 mag by middle separation over the five visits: under 0.15", 4 %; 0.15-0.25", 43 %; over 0.25", 73 %.

## Stop rule before opening
If "recovered" is under 30 % at 5.6 mag in the simulations, the images are not opened.
