# Two measurements without names

You get 20 spectra and 8 brightness curves of red dwarf stars. Some things were changed on purpose, some curves are invented. Measure what is there; don't guess what somebody hopes for.

## 1. Speeds (folder spectra)
`spectra/01.csv` to `20.csv`: wavelength (in vacuum, angstrom, already corrected to the Sun), flux, error. For each: the speed toward (-) or away from us (+) in km/s, from single lines whose wavelengths in vacuum you know, for example sodium (8185.51 and 8197.05), potassium (7667.02 and 7701.09), hydrogen (6564.61, in emission or missing). All speeds between -1100 and +1100 are possible. Measure each group of lines on its own, then join them. Say where groups disagree.
Answer: `speeds.csv` with id,speed_kms,error_kms,sodium,potassium,hydrogen,remark (empty where a line can't be measured).

## 2. Clocks (folder curves)
`curves/A.csv` to `H.csv`: camera, time, brightness relative to the mean (0.02 = 2% brighter), error. Times: Gaia_G is a barycentric Julian date (TCB); ZTF_r, ZTF_g, ZTF_i are heliocentric Julian dates counted in UTC (middle of the exposure). `stars.csv`: place and the length of the cycle in minutes, good to about 0.001 minutes. Each star gets brighter and fainter with that cycle, in all cameras at the same time.
`questions.csv`: 32 times (UTC, at the telescope on Kitt Peak: longitude -111.5997, latitude 31.9640 degrees, height 2120 m). For each: how far was the star in its cycle at that time? 0 = maximum of brightness, 0.5 = minimum, counted from 0 to 1 (0.95 = shortly before the maximum). Fit the cycle's length yourself with all cameras together, put all times on one system, and give the error from everything, the uncertainty of the length too.
Answer: `clocks.csv` with question,phase,error,remark, and `cycles.csv` with curve,cycle_minutes,error_minutes.

