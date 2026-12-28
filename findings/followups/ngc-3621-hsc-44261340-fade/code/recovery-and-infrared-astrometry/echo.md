# Can old starlight explain what is left in NGC 3621?

*Will DePue with OpenAI Codex · 27 December 2026 · HSC 44261340*

[Craig Vander Galien’s finding and the follow-ups](https://skydex.org/ngc-3621-hsc-44261340-fade) · [Our original measurements](report.md) · [Our test of an obscured survivor](hidden.md)

Suppose the original star stopped shining. Dust behind the star could still be reflecting light that left it many years earlier. We tried to make that explanation work for the faint red point Hubble saw in 2023 and the infrared glow Webb measured in 2024. With a particular arrangement of dust we could match both fairly well. A third observation makes this much harder.

## The extra measurement

We used 120 Spitzer images at 3.6 microns and 113 at 4.5 microns from 2014–19. We matched the response to a point source in the two bands, removed a plane in each frame and estimated how much light remained at 4.5 microns after subtracting 0.65 times the light at 3.6 microns. We call this difference Q. The coefficient approximates the local stellar color. Q can be negative. It measures the color of the whole unresolved patch of sky.

We get **+3.39 microjanskys** at the old Hubble position. Using a coarser grid to repeat the test at 280 nearby positions gives +3.41 at the target, with 0.51 local scatter. Three controls are at least as high. These positions overlap and we tried several filters. A neighbor 0.285 arcseconds north would contribute about 91% of its own signal to this measurement. The excess is much easier to establish than its owner.

## Two ways to light the dust

| Measurement in microjanskys | Data | Delayed light alone | Hot companion and another variable |
|---|---:|---:|---:|
| Hubble red core, December 2023 | 0.161 ± 0.023 | 0.140 | 0.154 |
| Compact Webb signal at 7.7 µm | 5.26 ± 0.72 | 5.55 | 5.37 |
| Compact Webb signal at 21 µm | 25.35 ± 5.47 | 25.54 | 21.12 |
| Spitzer Q for the scene | 3.39 | −0.14 | 3.46 |

The Hubble core statistic combines a point fit with a filter that suppresses a ring 0.053 arcseconds away. An ordinary point fit to the same data gives 0.131 ± 0.030. These estimators differ from the earlier recovery calculation. The Webb measurements allow a separate source 0.18 arcseconds east and 0.08 north. The quoted spreads describe local scatter. They omit uncertainty about the shape of the sources and the model used to split the light.

For the **echo**, we allowed a star as bright as 240,000 Suns to turn off in late 2004. The date falls in a gap in the observations. Dust about 4.25 parsecs behind the star sees light that left it around 1996. A clearer patch in front of that cloud lets us see its center. The example requires roughly 5,500 solar masses of gas and dust, different obscuration along adjacent paths and an assumed early temperature. It also undershoots the 2004 red light. Its Spitzer color has the wrong sign. We tested changes in dust composition and illumination. A hidden flash or a different early history could change the result.

For the **companion**, we tried a second star shining with the power of 108,000 Suns and heating nearby dust. We gave a separate, more distant neighbor the variability of a carbon-rich candidate in the Large Magellanic Cloud, SSTISAGEMA J051315.29−692727.7. We chose the comparison star and its phase after seeing the data. The dust may need replenishment and the necessary stars have yet to be identified. This is an example of how the measurements could fit together. It supplies no odds for which story is true.

## What would change our minds?

The echo example falls to about 17 microjanskys at 21 microns in mid-2027 and about 4 in mid-2030. The compact red point can outlast the first drop. [Owen Colegrove’s comparison with a known merger](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-more-fading-does-not-show-a-collapse) illustrates why fading alone would leave several interpretations open. A new image separating the sources at 3–5 microns, alongside repeat Hubble F814W and Webb 21 micron observations, would test whose light is red and whether the warm glow persists. The original 2.7-fold red recovery remains an upper limit for a particular expanding cloud. These tests do not measure that recovery directly.

## Checking the calculations

Run [echo.py](echo.py) with Python 3. It checks the arithmetic and selected rows in the reduced measurements and calculation outputs. It does not repeat detector processing or the radiative transfer calculation. The columns retain short names from the analysis.

- [Matched Spitzer colors](echo-nativecolor.csv) use the early reference, local alignment, two Gaussian widths 0.70 and 1.65 arcseconds, regularization 0.005 and coefficient 0.65. [Control statistics](echo-null.csv) use all dates and index 1.
- [Hubble measurements](echo-optic.csv), [artificial source tests](echo-implants.csv) and [Webb profile comparisons](echo-miri.csv) explore sensitivity to the response and background. The late Hubble filter is l814.
- [Echo trials](echo-joint.csv) use the row cold with fixed and native both False. The core statistic is echo_Ihalf. T7 and T21 are compact responses. [Time series](echo-series.csv) give the illustrative evolution. The name published refers to an earlier trial geometry.
- [Companion calculations](echo-mixed.csv) use method res, j = 10, T = 530 K. Icore, t7 and t21 refer to the target. Qtot includes the neighbor. [Visit residuals](echo-mixlight.csv) cover 19 Spitzer dates.
- [Alternative illumination and dust](echo-finalbound.csv), [outburst tests](echo-taper.csv) and [dust drift](echo-drift.csv) explore assumptions. These tests vary individual components. They are not joint solutions.

We used [Draine’s dust properties](https://www.astro.princeton.edu/~draine/dust/scat.html), [stellar evolution tracks](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/537/A146/iso), [stellar atmospheres](https://ssb.stsci.edu/trds/grid/ck04models/ckp00/), and comparisons from [Riebel et al.](https://arxiv.org/abs/1205.0280) and [SAGE-Var](https://arxiv.org/abs/1505.00845).
