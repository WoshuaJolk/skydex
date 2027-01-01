---
parent: harvard-plates-four-bh-outbursts
id: plates-rechecked
title: "All four outbursts are on the plates; GU Mus rests on three plates, not eight"
kind: follow-up
author: James Guillochon (@guillochon)
date: 2027-01-01
summary: "New photometry of 406 Harvard plates confirms a star at all four black-hole positions in 1902, 1923, 1925 and 1940. For GU Mus only 3 of the 8 claimed plates show it. The rate holds: about one outburst per 42 years."
images:
  figure: findings/followups/harvard-plates-four-bh-outbursts/assets/plates-rechecked/plates.webp
  figure_caption: "Each black hole's position before, during and after its outburst. Red frames mark outburst plates. Each picture is 2 arcminutes wide, north up, east left."
evidence:
  - label: MAXI J0637-430, 1940
    value: "Confirmed: 3 nights at 8 to 12 sigma, B = 16.2, same as its 2019 peak"
  - label: QZ Vul, 1925
    value: "Confirmed: 6 nights in a row, B about 16.5, roughly 1 mag brighter than in 1988"
  - label: MM Vel, 1902
    value: "Confirmed as a real star image: 1 plate, 20 sigma, B = 14.2"
  - label: GU Mus, 1923
    value: "Confirmed on 19 and 27 April only (3 plates), B about 14.5 to 15"
  - label: Outburst rate
    value: "1 per 42 years per system (95%: 21 to 98), nine systems"
reproduce:
  command: python3 findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/check.py
  data_inputs: "DASCH DR7 cutouts and exposure lists, Gaia DR3"
  files:
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/chart.csv
      label: The numbers in the chart
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/check.py
      label: Recomputes the summary numbers from the tables
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/plates.csv
      label: Our measurement of each of the 406 plates
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/rate_exposure.csv
      label: Effective years watched for each system
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/phot.py
      label: Photometry and position measurement of one cutout
    - path: findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/rate2.py
      label: Exposure and rate model
viewer_data:
  plot:
    made_from: {"file": "findings/followups/harvard-plates-four-bh-outbursts/code/plates-rechecked/chart.csv", "x": "year", "y": ["signal_to_noise"], "by": "system"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Signal at the black hole's position (sigma)"
    series:
      - label: "GU Mus"
        style: points
        points:
          [[1923.3, 3.33], [1923.3, 5.57], [1923.32, 6.85], [1924.34, 1.45], [1925.4, 0.5], [1926.35, 1.85], [1926.36, 1.54], [1930.23, -0.54],
           [1930.54, 0.27], [1931.21, 0.86], [1931.39, 2.77], [1932.17, 0.68], [1932.28, 2.36], [1932.4, 1.05], [1934.05, 2.71], [1934.22, 1.08],
           [1935.23, 3.49], [1936.29, 2.77], [1937.43, 1.78], [1938.19, 2.31], [1938.39, 0.13], [1938.99, 2.62], [1939.38, 0.96], [1940.27, 0.91],
           [1940.33, 1.26], [1941.17, 0.48], [1941.32, 0.74], [1943.26, 0.99], [1946.4, 1.8], [1947.35, 1.2], [1949.14, 2.09], [1949.54, -0.81],
           [1951.04, 1.65], [1989.1, 1.07]]
      - label: "MAXI J0637-430"
        style: points
        points:
          [[1900.99, 0.29], [1902.97, 0.31], [1904.27, -0.22], [1924.07, 0.22], [1926.34, 1.1], [1926.35, 0.34], [1926.36, 0.29], [1928.94, 0.98],
           [1929.02, 1.22], [1930.06, 0.66], [1930.1, -0.04], [1930.75, 1.02], [1931.23, 0.77], [1931.93, 0.47], [1933.18, 1.62], [1933.26, 1.38],
           [1933.95, 0.46], [1933.96, 0.3], [1933.96, 0.79], [1933.97, 1.13], [1934.02, 0.82], [1934.02, 1.53], [1934.03, -0.83], [1934.04, 0.17],
           [1934.04, 1.57], [1936.14, 1.94], [1936.32, 0.72], [1937.17, 1.9], [1937.18, 0.15], [1937.79, 1.32], [1938.16, 1.78], [1939.22, 0.44],
           [1939.27, 0.17], [1939.77, 1.46], [1939.92, 0.51], [1939.95, 2.52], [1939.97, 1.83], [1940, 1.04], [1940.02, 0.69], [1940.03, 0.73],
           [1940.03, 0.53], [1940.03, 2.73], [1940.06, 1.68], [1940.1, 2.59], [1940.11, 10.63], [1940.12, 11.69], [1940.12, 8.87], [1940.73, 0.3],
           [1940.77, 0.29], [1940.85, 0.1], [1940.91, 0.39], [1941.06, 0.97], [1941.06, 1.32], [1941.06, -0.09], [1941.13, 0.69], [1941.13, 0.49],
           [1941.23, 0.41], [1941.23, 0.98], [1943.18, -0.58], [1944.04, 1.96], [1944.73, 0.87], [1946.01, 1.58], [1946.97, 1.38], [1947.73, 0.87],
           [1948, 0.54], [1948.12, 1.66], [1948.32, 1.28], [1948.74, -0.35], [1949, 0.61], [1951.01, 1.37], [1952.2, 0.76], [1953.18, 1.25]]
      - label: "MM Vel"
        style: points
        points:
          [[1898.28, 3.09], [1900.27, 1.96], [1900.39, 2.02], [1901.2, 0.43], [1901.3, 2.17], [1901.36, 2.29], [1901.91, 3.62], [1902.21, 0.74],
           [1902.28, 1.31], [1902.4, 20.08], [1903.04, 2.78], [1903.29, 0.99], [1904.27, 1.06], [1904.29, 1.15], [1904.39, 1.84], [1922.3, 4.22],
           [1922.3, 3.54], [1922.3, 1.51], [1922.32, 2.46], [1922.37, 3.38], [1923.55, 1.56], [1924.28, 0.95], [1924.32, 1.67], [1924.35, 2.62],
           [1928.43, 1.42], [1929.4, 1.45], [1930.39, 2.04], [1931.31, 3.97], [1931.35, 3.87], [1932.09, 3.39], [1932.17, 3.01], [1932.26, 0.65],
           [1932.92, 0.29], [1932.99, 1.07], [1933.22, 2.73], [1933.26, -0.01], [1933.3, 1.47], [1933.32, 2.07], [1934.1, 4.88], [1934.22, 2.45],
           [1934.29, 2.06], [1934.29, 1.6], [1934.29, 0.99], [1934.29, 2.88], [1935.1, 2.9], [1935.12, 3.5], [1935.27, 0.8], [1935.35, 0.89],
           [1935.41, 1.29], [1938.26, 0.85], [1938.43, 0.35], [1939.2, 2.08], [1939.23, 1.55], [1939.32, 2.02], [1939.35, 2.28], [1939.41, 0.92],
           [1940.18, 2.38], [1940.26, 0.25], [1940.33, 1.54], [1940.35, 3.11], [1940.42, 1.26], [1941.37, 0.63], [1941.4, 0.93], [1943.24, 3.04],
           [1944.29, 4.35], [1945.18, 0.8], [1945.21, 0.82], [1945.35, 1.07], [1946.17, 1.81], [1947.44, 1.47], [1951.04, 3.18], [1951.12, 1.21],
           [1963.29, 12.33], [1981.18, 0.64], [1988.27, 0.89], [1989.24, 2.25]]
      - label: "QZ Vul"
        style: points
        points:
          [[1925.47, 1.48], [1925.55, 1.93], [1925.57, -0.47], [1925.61, 1.4], [1925.62, 1.19], [1925.68, 4.52], [1925.69, 4.27], [1925.69, 9.43],
           [1925.69, 7.14], [1925.69, 5.79], [1925.7, 4.57], [1926.53, 0.33], [1926.53, 1.07], [1926.54, 0.86], [1926.58, 0.59], [1926.59, -0.74],
           [1926.59, 4.2], [1926.62, 0.12], [1926.66, 0.42], [1926.67, 1.44], [1926.68, 0.07], [1926.74, 1.19], [1926.74, 1.71], [1926.75, -0.4],
           [1926.76, 0.08], [1926.76, 0.77], [1926.76, -0.4], [1926.78, 2.61], [1926.81, 1.64], [1926.81, 0.6], [1927.66, 1.09], [1927.72, 2.89],
           [1927.74, -0.69], [1927.74, 0.91], [1927.74, 0.57], [1928.47, 1.1], [1928.64, 1.57], [1928.76, 0.45], [1931.46, 1.37], [1933.8, 1.62],
           [1934.47, 0.97], [1935.48, 1.8], [1935.71, 0.44], [1936.46, 1.04], [1936.56, -0.02], [1936.56, 1.78], [1936.61, 1.12], [1936.79, 1.23],
           [1937.36, 2.74], [1937.44, 0.11], [1937.51, 2.59], [1937.6, 0.2], [1937.68, -0.45], [1937.72, 0.52], [1938.34, -0.08], [1938.47, 0.06],
           [1938.64, 0.1], [1938.78, 2.37], [1939.38, 1.41], [1939.61, -0.74], [1940.5, -0.42], [1940.59, 1.34], [1940.81, 1.46], [1941.48, -0.34],
           [1942.31, 0.33], [1942.38, 1.24], [1942.53, 1.19], [1942.59, 0.6], [1943.45, 0.11], [1946.35, 0.83], [1946.58, 0.66], [1946.63, 0.96],
           [1947.45, 0.06], [1947.69, 0.48], [1948.52, 1.18], [1948.6, 2.01], [1948.67, 1.69], [1948.67, -0.08], [1949.26, 0.94], [1949.47, 0.78],
           [1950.46, 1.66], [1950.76, 0.49], [1964.52, 1.02]]
---

## Findings

We measured the plates again with our own code, and compared each event with plates of the same field from other years. All four outbursts are there. Claude (Anthropic) did the analysis and the drafting.

| System | Plates that show it | Brightness | Distance from the black hole | Other plates deep enough |
| --- | --- | --- | --- | --- |
| MAXI J0637-430 | 11, 12 and 14 Feb 1940 | B = 16.2 | 0.9" (published position good to 0.7") | 69, none above 2.8 sigma |
| QZ Vul | 8 to 13 Sep 1925, every night | B = 16.5 | 0.4" ± 0.7" | 77, one at 4.2 sigma, 5" away |
| MM Vel | 29 May 1902 | B = 14.2 | 2.2" (stars scatter by 1" in each direction) | 75, only faint neighbours |
| GU Mus | 19 Apr (two) and 27 Apr 1923 | B = 14.5 to 15.1 | 0.7" ± 1" | 31, none above 3.5 sigma |

- **MAXI J0637-430** is the clearest. It is not detected on 7 February 1940 (2.6 sigma), on a plate that reaches B = 17.1, and it matches the 2019 peak of g = 16.23 ([Yanes-Rizo et al. 2026](https://arxiv.org/abs/2603.05665)). The quiet system is fainter than g = 25.8, so an ordinary dwarf nova in the same place would have been seen there.
- **QZ Vul** is missing on 15 August 1925 and again from July 1926. No Gaia star brighter than B = 20.5 lies within 24". Near the 1988 X-ray peak it had B = 17.5 ± 0.2 ([Chevalier & Ilovaisky 1990](https://ui.adsabs.harvard.edu/abs/1990A&A...238..163C)). So 1925 was about 1 mag brighter, with 0.3 mag of uncertainty in our scale. Against the usual link between X-ray and visible light, that is a lot. We can't explain it.
- **MM Vel** is stronger than the finding says. The image is stretched just like its neighbours (23.2" by 12.9", against 22.6" by 12.7"), so it is starlight and not a plate flaw. Its brightness fits the 1993 peak, estimated at V = 13.8 ± 0.3. Plates of 1900, 1901 and 1904 that reach B = 16 or deeper show nothing. On very deep plates three steady stars beside it blend to about B = 17.3, three magnitudes fainter.
- **GU Mus** is real but shorter than claimed. The five plates from 25 March to 18 April add up to 2 sigma, and 43 of 1,500 blank positions do as well. They allow a star of B = 14.5 to 15 but don't show one. The start of the outburst is therefore unknown. In 1991 it peaked at B = 13.7.

**Not asteroids.** Three events stay in place for days. For MM Vel, JPL finds no known asteroid brighter than V = 16 within 1 degree, and no comet within 2 degrees.

**Dates.** None of the event plates is in the Skydex lists of Harvard plates with a wrong [date](https://skydex.org/harvard-plate-dates-and-times), [time or site](https://skydex.org/harvard-star-clock-and-site-errors) or [colour](https://skydex.org/harvard-plate-colours). At each listed time the sky was dark and the field was up. We did not read the plate jackets.

**Light curves.** QZ Vul changed by 0.04 ± 0.12 mag per day over five days. That fits an X-ray nova, which fades by about 0.02 mag per day, but the plates are too few to show a full rise and fall. All are blue plates, so we have no colours.

**Rate.** We counted the time during which an outburst of known peak, fading by 0.02 mag per day, would show on a plate deep enough to see it. DASCH's own depth agrees with ours within 0.2 mag on average. For the finding's nine systems that gives 338 years and 8 events, or one per 42 years (95%: 21 to 98). Counting only events on two or more nights gives one per 39 years. Other peaks and fading speeds move it between 30 and 57. This agrees with the finding's one per 38.6.

**Caution.** QZ Vul and MAXI J0637-430 are outside that rate. Together they were watched deeply enough for only about 3 years, yet each gave an event. At one per 42 years that has a chance of about 0.2%. Having searched many faint systems makes it less odd, but the rate should be redone with all 34.

**Earlier work.** [Della Valle et al. (1997)](https://ui.adsabs.harvard.edu/abs/1997A&A...318..179D) already found an outburst of MM Vel on a UK Schmidt plate of 8 February 1982, at V = 16.5. The finding doesn't mention it. The abstract of the [2018 Grindlay poster](https://ui.adsabs.harvard.edu/abs/2018AAS...23142306G) reports new outbursts in the northern Galactic half of the sky without naming them. Of these four systems only MM Vel lies there. MAXI J0637-430 was discovered after the poster. We could not get the poster itself.

**What we decided after seeing the data.** For QZ Vul and MAXI J0637-430 we used nearly every deep plate. For GU Mus and MM Vel we used random samples plus the plates closest in time, and cut the GU Mus sample short at 62 plates. We did not recheck the finding's other five systems with outbursts.
