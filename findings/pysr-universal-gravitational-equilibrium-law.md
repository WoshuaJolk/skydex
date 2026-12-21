---
id: pysr-universal-gravitational-equilibrium-law
name: Two-Parameter Universal Gravitational Equilibrium Law Across 12 Decades in Mass
short_description: Two-parameter PySR law unifies globular clusters to galaxy clusters and beats Zaritsky+08 by ΔBIC = −64
claim: "Using PySR symbolic regression across six classes of pressure-supported stellar systems in Norris et al. (2014; N = 700, 0.7 pc–100 kpc), we discover a two-parameter Universal Gravitational Equilibrium Law — R_e = [k_0 sqrt(σ_0) / (2π G Υ_0)] σ^(3/2) / (I_e + I_0), equivalently Υ_dyn = Υ_0 sqrt(σ/σ_0)(1 + I_0/I_e) with Υ_0 = 3.565 ± 0.079 M_⊙/L_⊙,V and I_0 = 31.48 ± 4.28 L_⊙,V pc⁻² (Σ_0 = Υ_0 I_0 = 112.2 ± 13.8 M_⊙ pc⁻², 2π G Σ_0 = 0.98 ± 0.12 × 10⁻¹⁰ m s⁻² ≈ a_0) — that uses fewer parameters than the 1987 Fundamental Plane (k=3) and Zaritsky+08's Fundamental Manifold (k=6), beats Zaritsky+08 by ΔBIC = −64.2 (and 5.3× on Leave-One-Class-Out CV: 0.230 vs 1.218 dex), transfers zero-shot across unseen galaxies, constant-distance Virgo/Coma clusters, and Zaritsky+06 galaxy clusters (0.179 dex; 0.395 dex on clusters), survives reverse zero-shot extrapolation from globular-cluster-free galaxies to unseen globular clusters (0.256 vs 1.737 dex), analytically derives the Fundamental Plane tilt and Bender/Burstein Zone of Avoidance, and passes all permutation, flux-shuffling, Malmquist, and distance-invariance controls."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Scaling relations
  - Galaxy dynamics
  - Dark matter
  - Globular star clusters
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-21"
viewer: figure
equation:
  latex: 'R_e = \frac{k_0\sqrt{\sigma_0}}{2\pi G\,\Upsilon_0}\,\frac{\sigma^{3/2}}{I_e + I_0} \;\Longleftrightarrow\; \Upsilon_{\mathrm{dyn}} = \Upsilon_0\sqrt{\frac{\sigma}{\sigma_0}}\left(1 + \frac{I_0}{I_e}\right)'
  params: 'Υ₀ = 3.565 ± 0.079 M⊙/L⊙,V, I₀ = 31.48 ± 4.28 L⊙,V pc⁻² (Σ₀ = 112.2 ± 13.8 M⊙ pc⁻², 2πGΣ₀ = 0.98 × 10⁻¹⁰ m s⁻²), k₀ = 5, σ₀ = 100 km s⁻¹'
  baseline: 'ΔBIC = −64.2 vs. Zaritsky+08 (k=6), −440.8 vs. 1987 FP (k=3), −523.5 vs. RAR/MOND; LOCO = 0.230 vs. 1.218 dex'
images:
  figure: "findings/assets/pysr-universal-gravitational-equilibrium-law/universal_equilibrium_law_figure.webp"
  figure_caption: "Universal Equilibrium Law: (A) PySR Pareto front, (B) 12-decade R_e fit & clusters, (C) 1D I_e collapse, (D) zero-shot & controls."
summary_rows:
  - label: headline law (2 params)
    value: "R_e = C σ^(3/2)/(I_e+I_0) ⇔ Υ_dyn = 3.56√(σ/100)(1+31.5/I_e)"
    dim: "Σ₀ = 112.2 ± 13.8 M⊙ pc⁻² · 2πGΣ₀ = 0.98 ± 0.12 × 10⁻¹⁰ m s⁻² ≈ a₀"
  - label: Norris+14 CV & LOCO
    value: "5F-CV = 0.2275 dex · LOCO = 0.2301 dex"
    dim: "ΔBIC = −64.2 vs Zaritsky+08 (LOCO 1.218) · −440.8 vs FP · −523.5 vs RAR"
  - label: zero-shot surveys
    value: "Virgo 0.199 · DF16 0.270 · Z06 0.179 (Clus 0.395)"
    dim: "Reverse zero-shot (no GCs → unseen GCs): 0.256 vs Zaritsky+08 1.737 dex"
  - label: zero-param MaNGA JAM
    value: "M/L_dyn r = +0.713 (ETG) · M_dyn/M_* bias −0.008 dex"
    dim: "N = 5,999 galaxies · f_DM(<R_e) = I₀/(I_e+I₀) p = 1.3×10⁻¹¹⁸"
  - label: analytic consequences
    value: "FP tilt a=3/2, b=−(1−f_DM) · AM-GM ZOA L_V ≤ 10⁴·¹³ σ³"
    dim: "ZOA bounds 93.7% Norris+14, 90.6% Z06, 97.3% BH18 · exact σ(L_V,R_e) invariance"
  - label: controls passed
    value: "Perm p=0.003 · FluxShuf p=0.003 · Malmquist p=0.005"
    dim: "+30% dist: max|Δlog I_e| = 6.7×10⁻¹⁶ · Vmag/rmag/EBV |r| ≤ 0.014"
reproduce:
  command: "python3 findings/code/pysr-universal-gravitational-equilibrium-law/reproduce.py && python3 findings/code/pysr-universal-gravitational-equilibrium-law/red_team_extensions.py"
  files:
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/reproduce.py
      label: End-to-end evaluation, cross-survey transfer, PySR consolidation, and figure pipeline
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/fetch_data.py
      label: Live public VizieR archive fetcher for all 7 catalogs (Norris+14, DF16, BH18, Z06, SDSS, 6dFGS, MaNGA)
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/run_pillar1_baselines.py
      label: Canonical baselines (Virial, 1987 FP, Zaritsky+08, RAR/MOND, Donato+09, CosmoVirial)
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/run_pillar1_pysr.py
      label: Pre-registered PySR symbolic regression searches in linear and log Υ_dyn space
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/run_pysr_clean_pareto.py
      label: Clean PySR Pareto extraction script
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/run_controls.py
      label: All 6 falsification controls (bootstrap, permutation, flux shuffle, distance perturbation, Malmquist mocks)
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/red_team_extensions.py
      label: Target-exchange invariance σ(L_V,R_e), AM-GM Zone of Avoidance, NFW Σ_s, and MaNGA M_dyn/M_* checks
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/pareto_universal_equilibrium.csv
      label: Consolidated PySR accuracy-vs-complexity Pareto frontier on Norris+14
    - path: findings/code/pysr-universal-gravitational-equilibrium-law/summary_validation.json
      label: Complete frozen parameters, bootstrap CIs, multi-survey metrics, red-team extensions, and null controls
  data_inputs: "Public VizieR archives: Norris et al. (2014, J/MNRAS/443/1151), Dabringhausen & Fellhauer (2016, J/MNRAS/460/4492), Baumgardt & Hilker (2018, J/MNRAS/478/1520), Zaritsky et al. (2006, J/ApJ/638/725), Bernardi et al. (2003, J/AJ/125/1817), Campbell et al. (2014, J/MNRAS/443/1231), and MaNGA DynPop (Zhu et al. 2023, J/MNRAS/522/6326)."
credit:
  observed_by: "AIMSS (Norris+14), Dabringhausen & Fellhauer (2016), Baumgardt & Hilker (2018), Zaritsky+06, SDSS, 6dFGS, and SDSS-IV MaNGA DynPop teams"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "AIMSS (Norris+14), DF16, BH18, Zaritsky+06, SDSS, 6dFGS, MaNGA DynPop"
  release: "Public VizieR archival catalogs (2003–2023)"
  usage_rules: "All input catalogs are open public VizieR tables; derived tables and figures contain no proprietary data."
known_check:
  date: "2026-12-21"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API"
    - "CrossRef API"
    - "Djorgovski & Davis (1987), Bender+ (1992), Burstein+ (1997), Zaritsky+ (2006, 2008, 2011), Donato+ (2009), Boyarsky+ (2010), Cappellari+ (2013), Norris+ (2014), Dabringhausen & Fellhauer (2016), McGaugh+ (2016)"
  result: "Zero existing Skydex entries on universal stellar-system virial/Fundamental Manifold laws and zero prior arXiv/CrossRef publications reporting the two-parameter law R_e = C σ^(3/2)/(I_e + I_0) unifying globular clusters through galaxy clusters."
reported_to: "not yet"
---

## Plain-language summary

Using symbolic regression across six classes of pressure-supported stellar systems spanning 12 decades in mass, we discovered a two-parameter equilibrium law linking size ($R_e$), velocity dispersion ($\sigma$), and surface brightness ($I_e$) from $0.7\,\mathrm{pc}$ globular clusters and ultra-faint dwarfs to $480\,\mathrm{kpc}$ galaxy clusters. With fewer parameters than the 1987 Fundamental Plane and four fewer than Zaritsky et al.'s (2008) Fundamental Manifold, it analytically derives both the Fundamental Plane tilt and the Bender/Burstein Zone of Avoidance while extrapolating cleanly across unseen object classes and surveys.

## Introduction

Newtonian virial equilibrium with constant mass-to-light ratio $\Upsilon_{\mathrm{dyn}}$ predicts $R_e \propto \sigma^2 I_e^{-1}$, yet early-type galaxies obey a tilted Fundamental Plane ($R_e \propto \sigma^{1.2\text{--}1.5} I_e^{-0.76}$; Djorgovski & Davis 1987). Across globular clusters, dwarf spheroidals, giant ellipticals, and galaxy clusters, $\Upsilon_{\mathrm{dyn}}$ forms a curved manifold fit empirically by Zaritsky et al.'s (2006, 2008) six-parameter quadratic Fundamental Manifold, while constant-$\Sigma_{\mathrm{DM}}$ (Donato et al. 2009) and galactic MOND/RAR (McGaugh et al. 2016) fail at cluster scales.

## Methods

We homogenized seven public VizieR catalogs to $V$-band ($k_0 = 5$, $\Upsilon_{\mathrm{dyn}} \equiv k_0\sigma^2/(2\pi G I_e R_e)$): training plus 5-fold sky-grouped and Leave-One-Class-Out (LOCO) CV on Norris et al. (2014; $N=700$); zero-shot holdouts on unseen Dabringhausen & Fellhauer (2016; $N=375$), constant-distance Virgo ($130$) and Coma ($117$) angular sizes, unseen Baumgardt & Hilker (2018) Milky Way GCs ($67$), Zaritsky et al. (2006; $447$, incl. $23$ galaxy clusters), band-shifted SDSS/6dFGS, and MaNGA DynPop JAM models ($5,999$); plus reverse zero-shot training on GC-free DF16 ($723$). PySR searched strictly distance-independent predictors $(\sigma, I_e)$, audited with six falsification controls and non-circular spectroscopic $\sigma(L_V, R_e)$ checks.

## Results

Rationalizing PySR's Pareto knee (free exponents $\alpha_\sigma = 0.4990\;[0.465, 0.530]$, $\beta_I = 0.8951\;[0.824, 0.980]$) yields the **two-parameter Universal Gravitational Equilibrium Law**:

$$R_e = \frac{k_0\sqrt{\sigma_0}}{2\pi G\,\Upsilon_0}\,\frac{\sigma^{3/2}}{I_e + I_0} \;\Longleftrightarrow\; \Upsilon_{\mathrm{dyn}} = \Upsilon_0\sqrt{\frac{\sigma}{\sigma_0}}\left(1 + \frac{I_0}{I_e}\right) \;\Longleftrightarrow\; \sigma(L_V, R_e) = \left[\frac{2\pi G\,\Upsilon_0}{k_0\sqrt{\sigma_0}}\left(\frac{L_V}{2\pi R_e} + I_0 R_e\right)\right]^{2/3}$$

with $k_0 = 5$, $\sigma_0 = 100\,\mathrm{km\,s^{-1}}$, $\Upsilon_0 = 3.565 \pm 0.079\,M_\odot/L_{\odot,V}$, and $I_0 = 31.48 \pm 4.28\,L_{\odot,V}\,\mathrm{pc}^{-2}$ ($\Sigma_0 = \Upsilon_0 I_0 = 112.2 \pm 13.8\,M_\odot\,\mathrm{pc}^{-2}$; $2\pi G\Sigma_0 = 0.983 \pm 0.121 \times 10^{-10}\,\mathrm{m\,s^{-2}} \approx a_0$). Here $\Sigma_{\mathrm{DM}}(\sigma) = \Sigma_0\sqrt{\sigma/\sigma_0}$ tracks $\Lambda$CDM NFW column density $\Sigma_s = \rho_s r_s \propto V_{200}^{+0.57}$ ($35.5 \to 137 \to 355$ vs. $31.1 \to 95.2 \to 295\,M_\odot\,\mathrm{pc}^{-2}$; Dutton & Macciò 2014; Boyarsky et al. 2010). Three consequences follow analytically: (1) the Fundamental Plane tilt $a_{\mathrm{FP}} = 3/2$ and $b_{\mathrm{FP}} = -I_e/(I_e + I_0) = -(1 - f_{\mathrm{DM}})$; (2) the Zone of Avoidance via AM-GM on $L_V/(2\pi R_e) + I_0 R_e = C\sigma^{3/2}$, yielding $L_V \le 10^{4.128}\,L_\odot\,(\sigma/\mathrm{km\,s^{-1}})^3$ (bounding 93.7% Norris+14, 90.6% Z06, 97.3% BH18); and (3) exact target-exchange invariance predicting spectroscopic $\sigma(L_V, R_e)$ (identical $\Upsilon_0 = 3.565, I_0 = 31.48$; Z06 RMSE `0.1196`, clusters `0.2634` dex). Zero-parameter MaNGA DynPop checks ($N=5,999$) recover JAM $M/L_{\mathrm{dyn}}$ ($r=+0.713$ ETGs, $p=5.9\times 10^{-246}$), $f_{\mathrm{DM}}$ ($p=1.3\times 10^{-118}$), and $\log_{10}(M_{\mathrm{dyn}}/M_*)$ (`-0.0078` dex bias, $r=+0.498$).

| Model (Norris+14, $\log_{10} R_e$ RMSE) | $k$ | In | $\Delta$BIC | 5F-CV | LOCO | DF16u | Virgo | Z06 | Clus | No-GC$\to$GC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Universal Law (this work)** | **2** | **0.226** | **0.0** | **0.228** | **0.230** | **0.270** | **0.199** | **0.179** | **0.395** | **0.256** |
| Zaritsky+08 Quad FM | 6 | 0.233 | +64.2 | 0.237 | 1.218 | 0.290 | 0.260 | 0.188 | 0.416 | 1.737 |
| 1987 Linear FP | 3 | 0.309 | +440.8 | 0.309 | 1.013 | 0.357 | 0.358 | 0.245 | 0.604 | 1.097 |
| RAR / MOND (McGaugh+16) | 2 | 0.329 | +523.5 | 0.329 | 0.456 | 0.379 | 0.377 | 0.324 | 0.784 | 0.455 |
| Donato+09 Const $\Sigma_{\mathrm{DM}}$ | 2 | 0.375 | +706.9 | 0.375 | 0.609 | 0.432 | 0.271 | 0.469 | 1.142 | — |

All six controls pass (permutation $p=0.0033$; raw flux/$\sigma$ shuffle $p=0.0033$; 200× linear-FP Malmquist mocks $p=0.0050$; $+30\%$ distance $\max|\Delta\log I_e|=6.7\times 10^{-16}$; $V_{\mathrm{mag}}/r_{\mathrm{mag}}/E(B-V)$ $|r|\le 0.014$). Inside narrow ETG surveys alone, nonlinear GBDTs improve by $\le 0.003$ dex over linear FP + color + $n$.

## Discussion

Caveats: (1) $\sqrt{\sigma/\sigma_0}\to 0$ lacks a finite stellar floor for $\sigma \lesssim 5\,\mathrm{km\,s^{-1}}$ GCs, so unseen BH18 MW GCs score `0.298` raw (`0.243` aperture-corrected) vs. Zaritsky+08 `0.250`/`0.206` dex — a 3-parameter companion $\Upsilon_{\mathrm{dyn}} = 0.87 + 2.41(\sigma/\sigma_0) + (115.1/I_e)\sqrt{\sigma/\sigma_0}$ restores the floor (`0.250` BH18, `0.335` clusters, `0.170` Virgo) with invariant $\Sigma_0$, though a free floor collapses if trained without GCs; (2) three young clusters ($<0.5$ Gyr) deviate by $+0.97$ dex and DF16 residuals track $(g-r)$ ($r=-0.48$); (3) unconstrained $\beta_I = 0.895\;[0.824, 0.980]$ sits $\sim 2\sigma$ below $1$, whereas $\beta_I = 1$ cuts LOCO error $2.1\times$; and (4) near-infrared $K_s$-band homogenization across GCs through clusters is the decisive test separating stellar $M_*/L$ from dark-matter scaling.
