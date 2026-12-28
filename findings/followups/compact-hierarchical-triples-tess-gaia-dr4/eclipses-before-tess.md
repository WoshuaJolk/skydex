---
parent: compact-hierarchical-triples-tess-gaia-dr4
id: eclipses-before-tess
title: "TIC 93124397 had deep eclipses from 2001 to 2007: ASAS-3 rules out the entry's retrograde solution"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry leaves two solutions open for TIC 93124397. Only the prograde one predicts eclipses before 2006. ASAS-3 shows deep eclipses from 2001 on, at the predicted times. Harvard plates show none before 1980. The refit gives a larger second star."
reproduce:
  command: cd findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess && audit.py
  files:
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/get.py
      label: "Fetches all inputs, compiles the author's model"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/model.py
      label: "Author's model at any time; readers for the surveys"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/pred.py
      label: "Published solutions against ASAS-3 and ASAS-SN"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/pred.txt
      label: "Output of pred.py"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/control.py
      label: "Shifted-time control; leftovers"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/control.txt
      label: "Output of control.py"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/direct.py
      label: "Period search in ASAS-3 alone"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/direct.txt
      label: "Output of direct.py"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/plates.py
      label: "Harvard plates"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/plates.txt
      label: "Output of plates.py"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/fit.py
      label: "Refit with all data"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/derive.py
      label: "Numbers from the refit"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/derive.txt
      label: "Output of derive.py"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/best_PRO.txt
      label: "Best refit, 24 parameters"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/plot.py
      label: "Plot data"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/asas3.csv
      label: "ASAS-3 readings"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/asassn.csv
      label: "ASAS-SN readings"
    - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/eclipses-before-tess/dasch.csv
      label: "Harvard plate readings"
  data_inputs: "Zenodo 25111993 (author's data and model); ASAS-3 (Pojmanski 2002); ASAS-SN Sky Patrol V3 (Shappee et al. 2014; Kochanek et al. 2017); DASCH DR7 (Harvard plates)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "TIC 93124397: depth of the main eclipse (mag)"
  series:
    - label: "ASAS-3 (new)"
      color: "#2563eb"
      style: points
      points:
        - [2001.764, 0.503]
        - [2003.127, 0.667]
        - [2003.34, 0.543]
        - [2004.299, 0.665]
        - [2004.959, 0.717]
        - [2005.15, 0.599]
        - [2005.811, 0.689]
        - [2006.215, 0.712]
        - [2007.174, 0.601]
        - [2007.28, 0.736]
    - label: "ASAS-SN (new)"
      color: "#059669"
      style: points
      points:
        - [2015.735, 0.219]
        - [2017.205, 0.1]
        - [2017.311, 0.109]
        - [2018.27, 0.068]
        - [2019.228, 0.017]
    - label: "Prograde, refitted"
      color: "#111827"
      style: line
      points:
        - [1979.19, -0.0]
        - [1979.44, -0.0]
        - [1979.69, -0.0]
        - [1979.93, -0.0]
        - [1980.18, -0.0]
        - [1980.43, -0.0]
        - [1980.67, -0.0]
        - [1980.92, -0.0]
        - [1981.16, -0.0]
        - [1981.41, -0.0]
        - [1981.66, -0.0]
        - [1981.9, -0.0]
        - [1982.15, -0.0]
        - [1982.4, -0.0]
        - [1982.64, -0.0]
        - [1982.89, -0.0]
        - [1983.14, -0.0]
        - [1983.38, -0.0]
        - [1983.63, -0.0]
        - [1983.88, -0.0]
        - [1984.12, -0.0]
        - [1984.37, 0.0]
        - [1984.61, 0.002]
        - [1984.86, 0.003]
        - [1985.11, 0.012]
        - [1985.35, 0.018]
        - [1985.6, 0.023]
        - [1985.85, 0.04]
        - [1986.09, 0.041]
        - [1986.34, 0.056]
        - [1986.59, 0.072]
        - [1986.83, 0.079]
        - [1987.08, 0.099]
        - [1987.33, 0.102]
        - [1987.57, 0.127]
        - [1987.82, 0.147]
        - [1988.06, 0.149]
        - [1988.31, 0.181]
        - [1988.56, 0.195]
        - [1988.8, 0.206]
        - [1989.05, 0.239]
        - [1989.3, 0.244]
        - [1989.54, 0.267]
        - [1989.79, 0.29]
        - [1990.04, 0.303]
        - [1990.28, 0.331]
        - [1990.53, 0.337]
        - [1990.77, 0.369]
        - [1991.02, 0.396]
        - [1991.27, 0.397]
        - [1991.51, 0.435]
        - [1991.76, 0.456]
        - [1992.01, 0.463]
        - [1992.25, 0.501]
        - [1992.5, 0.5]
        - [1992.75, 0.527]
        - [1992.99, 0.547]
        - [1993.24, 0.562]
        - [1993.49, 0.585]
        - [1993.73, 0.585]
        - [1993.98, 0.614]
        - [1994.22, 0.628]
        - [1994.47, 0.628]
        - [1994.72, 0.64]
        - [1994.96, 0.644]
        - [1995.21, 0.646]
        - [1995.46, 0.653]
        - [1995.7, 0.653]
        - [1995.95, 0.656]
        - [1996.2, 0.659]
        - [1996.44, 0.659]
        - [1996.69, 0.661]
        - [1996.93, 0.661]
        - [1997.18, 0.661]
        - [1997.43, 0.661]
        - [1997.67, 0.661]
        - [1997.92, 0.661]
        - [1998.17, 0.661]
        - [1998.41, 0.66]
        - [1998.66, 0.66]
        - [1998.91, 0.66]
        - [1999.15, 0.657]
        - [1999.4, 0.657]
        - [1999.65, 0.658]
        - [1999.89, 0.653]
        - [2000.14, 0.655]
        - [2000.38, 0.656]
        - [2000.63, 0.656]
        - [2000.88, 0.653]
        - [2001.12, 0.649]
        - [2001.37, 0.654]
        - [2001.62, 0.652]
        - [2001.86, 0.65]
        - [2002.11, 0.653]
        - [2002.36, 0.65]
        - [2002.6, 0.652]
        - [2002.85, 0.653]
        - [2003.1, 0.652]
        - [2003.34, 0.653]
        - [2003.59, 0.651]
        - [2003.83, 0.653]
        - [2004.08, 0.655]
        - [2004.33, 0.649]
        - [2004.57, 0.655]
        - [2004.82, 0.657]
        - [2005.07, 0.657]
        - [2005.31, 0.656]
        - [2005.56, 0.656]
        - [2005.81, 0.659]
        - [2006.05, 0.657]
        - [2006.3, 0.658]
        - [2006.54, 0.661]
        - [2006.79, 0.659]
        - [2007.04, 0.661]
        - [2007.28, 0.661]
        - [2007.53, 0.661]
        - [2007.78, 0.661]
        - [2008.02, 0.661]
        - [2008.27, 0.661]
        - [2008.52, 0.66]
        - [2008.76, 0.659]
        - [2009.01, 0.657]
        - [2009.26, 0.657]
        - [2009.5, 0.651]
        - [2009.75, 0.646]
        - [2009.99, 0.648]
        - [2010.24, 0.636]
        - [2010.49, 0.635]
        - [2010.73, 0.629]
        - [2010.98, 0.605]
        - [2011.23, 0.602]
        - [2011.47, 0.587]
        - [2011.72, 0.571]
        - [2011.97, 0.546]
        - [2012.21, 0.528]
        - [2012.46, 0.526]
        - [2012.7, 0.484]
        - [2012.95, 0.47]
        - [2013.2, 0.463]
        - [2013.44, 0.422]
        - [2013.69, 0.412]
        - [2013.94, 0.395]
        - [2014.18, 0.357]
        - [2014.43, 0.353]
        - [2014.68, 0.328]
        - [2014.92, 0.305]
        - [2015.17, 0.292]
        - [2015.42, 0.262]
        - [2015.66, 0.261]
        - [2015.91, 0.229]
        - [2016.15, 0.209]
        - [2016.4, 0.201]
        - [2016.65, 0.17]
        - [2016.89, 0.158]
        - [2017.14, 0.144]
        - [2017.39, 0.116]
        - [2017.63, 0.112]
        - [2017.88, 0.093]
        - [2018.13, 0.08]
        - [2018.37, 0.07]
        - [2018.62, 0.051]
        - [2018.87, 0.048]
        - [2019.11, 0.033]
        - [2019.36, 0.025]
        - [2019.6, 0.023]
        - [2019.85, 0.012]
        - [2020.1, 0.01]
        - [2020.34, 0.006]
        - [2020.59, 0.001]
        - [2020.84, 0.001]
        - [2021.08, -0.0]
        - [2021.33, -0.0]
        - [2021.58, -0.0]
        - [2021.82, -0.0]
        - [2022.07, -0.0]
        - [2022.31, -0.0]
        - [2022.56, -0.0]
        - [2022.78, -0.0]
    - label: "Retrograde, as published"
      color: "#dc2626"
      style: line
      points:
        - [1979.19, -0.0]
        - [1979.44, -0.0]
        - [1979.69, -0.0]
        - [1979.93, -0.0]
        - [1980.18, -0.0]
        - [1980.43, -0.0]
        - [1980.67, -0.0]
        - [1980.92, -0.0]
        - [1981.16, -0.0]
        - [1981.41, -0.0]
        - [1981.66, -0.0]
        - [1981.9, -0.0]
        - [1982.15, -0.0]
        - [1982.4, -0.0]
        - [1982.64, -0.0]
        - [1982.89, -0.0]
        - [1983.14, -0.0]
        - [1983.38, -0.0]
        - [1983.63, -0.0]
        - [1983.88, -0.0]
        - [1984.12, -0.0]
        - [1984.37, -0.0]
        - [1984.61, -0.0]
        - [1984.86, -0.0]
        - [1985.11, -0.0]
        - [1985.35, -0.0]
        - [1985.6, -0.0]
        - [1985.85, -0.0]
        - [1986.09, -0.0]
        - [1986.34, -0.0]
        - [1986.59, -0.0]
        - [1986.83, -0.0]
        - [1987.08, -0.0]
        - [1987.33, -0.0]
        - [1987.57, -0.0]
        - [1987.82, -0.0]
        - [1988.06, -0.0]
        - [1988.31, -0.0]
        - [1988.56, -0.0]
        - [1988.8, -0.0]
        - [1989.05, -0.0]
        - [1989.3, -0.0]
        - [1989.54, -0.0]
        - [1989.79, -0.0]
        - [1990.04, -0.0]
        - [1990.28, -0.0]
        - [1990.53, -0.0]
        - [1990.77, -0.0]
        - [1991.02, -0.0]
        - [1991.27, -0.0]
        - [1991.51, -0.0]
        - [1991.76, -0.0]
        - [1992.01, -0.0]
        - [1992.25, -0.0]
        - [1992.5, -0.0]
        - [1992.75, -0.0]
        - [1992.99, -0.0]
        - [1993.24, -0.0]
        - [1993.49, -0.0]
        - [1993.73, -0.0]
        - [1993.98, -0.0]
        - [1994.22, -0.0]
        - [1994.47, -0.0]
        - [1994.72, -0.0]
        - [1994.96, -0.0]
        - [1995.21, -0.0]
        - [1995.46, -0.0]
        - [1995.7, -0.0]
        - [1995.95, -0.0]
        - [1996.2, -0.0]
        - [1996.44, -0.0]
        - [1996.69, -0.0]
        - [1996.93, -0.0]
        - [1997.18, -0.0]
        - [1997.43, -0.0]
        - [1997.67, -0.0]
        - [1997.92, -0.0]
        - [1998.17, -0.0]
        - [1998.41, -0.0]
        - [1998.66, -0.0]
        - [1998.91, -0.0]
        - [1999.15, -0.0]
        - [1999.4, -0.0]
        - [1999.65, -0.0]
        - [1999.89, -0.0]
        - [2000.14, -0.0]
        - [2000.38, -0.0]
        - [2000.63, -0.0]
        - [2000.88, -0.0]
        - [2001.12, -0.0]
        - [2001.37, -0.0]
        - [2001.62, -0.0]
        - [2001.86, -0.0]
        - [2002.11, -0.0]
        - [2002.36, -0.0]
        - [2002.6, -0.0]
        - [2002.85, -0.0]
        - [2003.1, -0.0]
        - [2003.34, -0.0]
        - [2003.59, -0.0]
        - [2003.83, -0.0]
        - [2004.08, -0.0]
        - [2004.33, -0.0]
        - [2004.57, -0.0]
        - [2004.82, -0.0]
        - [2005.07, -0.0]
        - [2005.31, -0.0]
        - [2005.56, -0.0]
        - [2005.81, -0.0]
        - [2006.05, -0.0]
        - [2006.3, -0.0]
        - [2006.54, 0.0]
        - [2006.79, 0.004]
        - [2007.04, 0.007]
        - [2007.28, 0.012]
        - [2007.53, 0.025]
        - [2007.78, 0.029]
        - [2008.02, 0.046]
        - [2008.27, 0.059]
        - [2008.52, 0.073]
        - [2008.76, 0.095]
        - [2009.01, 0.096]
        - [2009.26, 0.131]
        - [2009.5, 0.149]
        - [2009.75, 0.157]
        - [2009.99, 0.191]
        - [2010.24, 0.198]
        - [2010.49, 0.214]
        - [2010.73, 0.226]
        - [2010.98, 0.228]
        - [2011.23, 0.236]
        - [2011.47, 0.239]
        - [2011.72, 0.242]
        - [2011.97, 0.245]
        - [2012.21, 0.247]
        - [2012.46, 0.249]
        - [2012.7, 0.25]
        - [2012.95, 0.251]
        - [2013.2, 0.25]
        - [2013.44, 0.25]
        - [2013.69, 0.249]
        - [2013.94, 0.248]
        - [2014.18, 0.246]
        - [2014.43, 0.245]
        - [2014.68, 0.241]
        - [2014.92, 0.236]
        - [2015.17, 0.236]
        - [2015.42, 0.228]
        - [2015.66, 0.226]
        - [2015.91, 0.216]
        - [2016.15, 0.203]
        - [2016.4, 0.196]
        - [2016.65, 0.169]
        - [2016.89, 0.157]
        - [2017.14, 0.144]
        - [2017.39, 0.116]
        - [2017.63, 0.112]
        - [2017.88, 0.094]
        - [2018.13, 0.078]
        - [2018.37, 0.069]
        - [2018.62, 0.052]
        - [2018.87, 0.048]
        - [2019.11, 0.033]
        - [2019.36, 0.027]
        - [2019.6, 0.025]
        - [2019.85, 0.014]
        - [2020.1, 0.013]
        - [2020.34, 0.009]
        - [2020.59, 0.003]
        - [2020.84, 0.003]
        - [2021.08, 0.001]
        - [2021.33, -0.0]
        - [2021.58, -0.0]
        - [2021.82, -0.0]
        - [2022.07, -0.0]
        - [2022.31, -0.0]
        - [2022.56, -0.0]
        - [2022.78, -0.0]
evidence:
  - label: "Prograde solution against ASAS-3"
    value: "48 points in eclipse, chi2 better by 1,262, nothing adjusted"
  - label: "Retrograde solution"
    value: "No eclipses before 2006; refitted, it is worse by 170 in log-likelihood"
  - label: "Main eclipse, 2003 to 2007"
    value: "About 0.7 mag deep (entry: 10 to 34% of the light)"
  - label: "Radius of the second star"
    value: "0.89 +- 0.03 suns (entry: 0.76 +- 0.15)"
  - label: "Harvard plates 1890 to 1979"
    value: "620 plates, no eclipses"
  - label: "Eclipse season"
    value: "About 1985 to 2020; the next starts near 2129"
---

The entry lists five triple stars. In TIC 93124397 a pair (7.78 days) circles a third star in 293 days, and its eclipses stopped in 2020. The author's preprint (Zenodo 25111993) leaves two solutions open. In the prograde one, both orbits turn the same way. In the retrograde one, they turn in opposite ways. The preprint says how to decide: the prograde solution has deep eclipses from 1990 to 2006, and the retrograde one has none before late 2006. I found no sign that anybody had looked. The ASAS-3 survey watched the star from 2000 to 2009.

## Findings

**The star had deep eclipses in ASAS-3.** I put the published solutions into the author's own program and computed the brightness at the time of each ASAS-3 image. Nothing was adjusted.

| Solution (as published) | ASAS-3 points in eclipse | chi2 of these points |
|---|---|---|
| No eclipses | - | 1,516 |
| Prograde | 45 | 177 |
| Retrograde | 0 | 1,516 |

The main eclipses were about 0.7 mag deep between 2003 and 2007, so the star lost nearly half of its light. The second eclipses were about 0.3 mag deep.

**The retrograde solution is out.** I also fitted both solutions again, with ASAS-3 and ASAS-SN added to the data of the author. The best retrograde fit is worse than the best prograde one by 170 in log-likelihood. Without the old data the two were equal within 2. To make any eclipses in ASAS-3, the retrograde fit swells the second star to 1.24 suns. It still misses most of them (chi2 557 for 50 points; prograde: 49), and it fits the author's own data worse by 28.

**ASAS-SN shows the end.** Its eclipses shrink from 0.22 mag in 2015 to 0.02 in 2019. The published prograde curve fits them to 0.01 mag.

**The refit is sharper.**

| | Entry | With the old data |
|---|---|---|
| Radius of the main star (suns) | 1.23 +- 0.08 | 1.18 +- 0.03 |
| Radius of the second star (suns) | 0.76 +- 0.15 | 0.89 +- 0.03 |
| Tilt between the orbits (degrees) | 28.8 +- 1.5 | 28.3 +- 0.6 |
| Third star's share of the light (G band) | 5.2 +- 1.5% | 4.8 +- 1.3% |
| Eclipses begin | about 1985 | 1985 (1981 to 1989) |
| Eclipses end | 2020.5 | 2020.7 (2020.4 to 2020.7) |
| Next season begins | 2129.5 +- 4 | 2129 (2124 to 2135) |

The preprint gives eclipses of 10 to 34% for 1990 to 2006. The real ones reached about 45%. That is why the second star must be larger. Its size is now a little above that of a normal star of its mass (the preprint expects 0.83).

The nature of the third star stays open. The preprint calls it a tie between a small normal star and a white dwarf, and the old data hardly change its share of the light.

## Controls

- **Wrong times.** I shifted the published prograde model by 0.3 to 7.4 days, in 22 steps. Every shifted model fits ASAS-3 worse than no eclipses at all (by 235 or more). The real one is better by 1,262.
- **No model.** A period search in ASAS-3 alone finds 3.889 days, half of 7.78, because there are two eclipses per orbit. The strength is 32. Ten shuffled copies reach 14.8 to 17.2.
- **Before the season.** 620 Harvard plates from 1890 to 1979 show no eclipses: strength 5.9, and shuffled plates give 4.9 to 7.1. With eclipses of 0.5 and 0.3 mag put into the same plates, the strength is 22.7.
- **Neighbours.** Gaia has no other star brighter than magnitude 18 within 45 arcseconds.
- **Same program.** My copy gives the published log-likelihoods of both solutions (-781.80 and -780.11).

## Limits

- The error of an ASAS-3 point is about 0.07 mag. 8 of 754 points are more than 0.2 mag too faint outside the eclipses, one of them by 0.6. I take them as bad images.
- No good plate of the 1980s falls into a clear predicted eclipse. So the start of the season comes from the model and is not seen directly.
- The plates do not separate the two solutions. Both have no eclipses at that time.
- I treated the V band of ASAS like Gaia's blue band, because the author's program has no V band.
- The refit uses the program and the data of the author. A mistake in them would also be in my numbers. The eclipses in ASAS-3 themselves do not depend on it. The ranges for the begin and the next season are 95%; the other errors are 68%.
- I could not reach the VSX catalogue to look for an older report.
- The entry's TIC 311502928 should have had a rare eclipse around 23 December 2026. ASAS-SN data for it end on 17 November, so I could not test that yet.
- I did not test the other three stars.

## Next steps

- Drop the retrograde solution and its return date (2067) from the entry and the preprint.
- Check ASAS-SN in January 2027 for the eclipse of TIC 311502928.
- Look in ASAS-3 for other stars whose eclipses have stopped. It covers 2000 to 2009, before Gaia and TESS.
