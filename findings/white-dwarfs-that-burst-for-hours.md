---
id: white-dwarfs-that-burst-for-hours
name: "White dwarfs that burst for hours to days: micronova candidate IGR J12123-5802, V1323 Herculis and two more"
batch_count: 4
short_description: "TESS and ATLAS independently detected a day-long burst of white dwarf IGR J12123-5802, a micronova candidate"
claim: "TESS caught the accreting white dwarf IGR J12123-5802 in five bursts of about a day, and ATLAS independently detected that of 25 April 2023 near its peak: a micronova candidate by energy and duration, though an outburst of the disc is not excluded. ATLAS and ZTF independently detected three strong outbursts of V1323 Herculis, and two dwarf novae show flares of hours in TESS and ATLAS."
claim_type: new discovery
kind: Accreting white dwarfs with short bursts
uat:
  - DQ Herculis stars
  - Cataclysmic variable stars
  - Dwarf novae
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/white-dwarfs-that-burst-for-hours/figure.webp"
  figure_caption: "Top: the burst of IGR J12123-5802 on 25 April 2023 in TESS (blue) and ATLAS (orange, no scaling applied). Middle: its four other bursts; on 2 April 2021 TESS began to watch during the rise. Bottom: the outbursts of V1323 Herculis in ATLAS and ZTF; the dashed line is the maximum in the VSX catalogue. ATLAS counts from its reference image, not from the usual level."
coords:
  ra_deg: 183.109205
  dec_deg: -58.005699
  epoch_mjd: null
identifiers:
  - "IGR J12123-5802"
  - "Swift J1212.3-5806"
  - "Gaia DR4 6071362166180368384"
  - "Gaia DR3 6071362166180368384"
  - "TIC 411357254"
  - "2MASS J12122623-5800204"
  - "V1323 Her"
  - "1RXS J180340.0+401214"
  - "Gaia DR3 4611319954072608384"
  - "TIC 75654576"
  - "2MASS J18033967+4012203"
  - "AllWISE J180339.66+401220.1"
  - "AT 2022bj"
  - "Gaia22abp"
  - "HS 2205+0201"
  - "Gaia DR4 2682826238837632384"
  - "Gaia DR3 2682826238837632384"
  - "TIC 418919025"
  - "2MASS J22080750+0216192"
  - "AllWISE J220807.51+021619.0"
  - "PU CMa"
  - "1RXS J064047.6-242313"
  - "Gaia DR4 2923643719394227328"
  - "Gaia DR3 2923643719394227328"
  - "TIC 172467837"
  - "2MASS J06404769-2423139"
  - "AllWISE J064047.66-242313.7"
summary_rows:
  - label: IGR J12123-5802, energy
    value: "0.6 to 1.5 × 10^38 erg"
    dim: "Per burst, in the TESS band alone, at 2.5 kpc, no correction for dust"
  - label: IGR J12123-5802, peaks
    value: "1.1 to 4.4 × 10^33 erg/s"
    dim: "TESS band, no correction for dust; in arXiv:2612.31075 micronovae start at 1.9, dwarf novae end at 0.8"
  - label: IGR J12123-5802, length
    value: "1.1 to 1.6 d"
    dim: "Time above a tenth of the peak, four bursts; for the fifth the start is missing"
  - label: IGR J12123-5802, rate
    value: "5 in 179 d"
    dim: "Seven TESS sectors, 2019 to 2026"
  - label: 25 April 2023
    value: "868 ± 19 µJy"
    dim: "ATLAS c, four images; TESS shows 990 µJy in the same hour"
  - label: V1323 Her, strongest outbursts
    value: "c = 14.6, o = 14.2"
    dim: "5 September 2023 and 24 October 2024; VSX maximum 15.9"
reproduce:
  command: "python3 findings/code/white-dwarfs-that-burst-for-hours/verify.py"
  files:
    - path: findings/code/white-dwarfs-that-burst-for-hours/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/white-dwarfs-that-burst-for-hours/verify.py
      label: "Measures the bursts and recomputes the quoted numbers (standard library)"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_igrj12123.csv
      label: "IGR J12123-5802: TESS light curve, seven sectors, 30-minute steps"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_igrj12123_onsets.csv
      label: "IGR J12123-5802: the starts of four bursts, 10-minute steps"
    - path: findings/code/white-dwarfs-that-burst-for-hours/atlas_igrj12123.csv
      label: "IGR J12123-5802: ATLAS difference images"
    - path: findings/code/white-dwarfs-that-burst-for-hours/neighbours_igrj12123.csv
      label: "IGR J12123-5802: the nearest Gaia stars"
    - path: findings/code/white-dwarfs-that-burst-for-hours/outbursts_v1323her.csv
      label: "V1323 Her: the three outbursts in ATLAS and ZTF"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_v1323her.csv
      label: "V1323 Her: TESS light curve, 20-minute steps"
    - path: findings/code/white-dwarfs-that-burst-for-hours/bursts_v1323her.csv
      label: "V1323 Her: times of 19 short bursts"
    - path: findings/code/white-dwarfs-that-burst-for-hours/ztf_v1323her_short_bursts.csv
      label: "V1323 Her: ZTF images inside short bursts"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_hs2205.csv
      label: "HS 2205+0201: TESS light curve, 20-minute steps"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_pucma.csv
      label: "PU CMa: TESS light curve, 20-minute steps"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_atlas_pairs.csv
      label: "HS 2205+0201 and PU CMa: TESS and ATLAS at the same minutes"
    - path: findings/code/white-dwarfs-that-burst-for-hours/tess_headers.csv
      label: "TESS files used, with the light shares in their headers"
    - path: findings/code/white-dwarfs-that-burst-for-hours/stars.csv
      label: "Positions and distances"
    - path: findings/code/white-dwarfs-that-burst-for-hours/published_bursts.csv
      label: "Published micronovae, magnetically gated bursts and dwarf novae"
    - path: findings/code/white-dwarfs-that-burst-for-hours/control_bursts.csv
      label: "The same energy measurement on six known bursters"
    - path: findings/code/white-dwarfs-that-burst-for-hours/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/white-dwarfs-that-burst-for-hours/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images and 2-minute light curves (MAST); ATLAS images; ZTF images and light curves (IRSA); Gaia DR3 and DR4"
credit:
  observed_by: "NASA TESS; ATLAS; ZTF; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Short bursts of V1323 Her: Bruch 2025 (ApJS 279, 48). Its maximum of 15.9, as in October 2020: VSX. Its outburst of January 2022: Gaia Science Alerts (Gaia22abp). Orbit of IGR J12123-5802: arXiv:2607.08727. The other bursts and outbursts: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; ZTF; Gaia"
  release: "TESS sectors 10, 11, 37, 38, 64, 100, 101 (IGR J12123-5802), 25, 26, 53, 54 (V1323 Her), 55, 82 (HS 2205+0201), 87, 107, 108, 109 (PU CMa); ATLAS and ZTF public images; Gaia DR3 and DR4"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST, ATLAS (Tonry et al. 2018, Smith et al. 2020), ZTF (Bellm et al. 2019, Masci et al. 2019) with IRSA, and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "Bruch 2025 (ApJS 279, 48)", "VSX (copy in VizieR)", "Gaia Science Alerts", "Skydex"]
  result: "IGR J12123-5802: no burst found in print; Bruch 2025, a TESS study of 121 magnetic systems and candidates, does not name it. arXiv:2607.08727 gives its orbit of 6.47 hours and counts bursts in 226 stars, whose full table we could not open, so ours may be among these. V1323 Her: 18 short bursts are in Bruch 2025, a maximum of 15.9 (as in October 2020) in VSX and the outburst of January 2022 in a Gaia alert (AT 2022bj); nothing found on September 2023 and October 2024. HS 2205+0201 and PU CMa are listed dwarf novae; no paper on their flares of hours found. None of the bursts is on Skydex. Not checked: SIMBAD, TNS. Full log: findings/code/white-dwarfs-that-burst-for-hours/searches.json."
reported_to: "not yet"
---

## Plain-language summary

IGR J12123-5802 is a white dwarf, about 8,000 light-years away, that feeds on a companion star. Five times in 179 days of watching it flared up and was back to normal a day or two later. Such bursts may be small nuclear explosions on the white dwarf's surface, but that is not settled.

## Introduction

White dwarfs that pull gas from a companion burst in several ways: disc outbursts of days (dwarf novae), weak bursts when a magnetic field lets gas through in gulps, and short, energetic bursts called micronovae (Iłkiewicz et al. 2024, arXiv:2402.00553). Eight stars with micronovae are listed in arXiv:2612.31075; arXiv:2604.26468 adds candidates.

## Methods

We measured public TESS light curves and compared them with ATLAS and ZTF images of the same nights. As a control, the same method on six known bursters gave their published energies or up to four times less, so our energies are cautious.

## Results

| Star | RA, Dec (deg) | Known as | What was seen | Seen by | Size |
|---|---|---|---|---|---|
| IGR J12123-5802 | 183.10921, -58.00570 | suspected intermediate polar | bursts on 14 April 2019, 2 April 2021, 18 and 25 April 2023, 24 February 2026 | TESS (all); ATLAS (25 April 2023; tail of 18 April) | 0.6 to 1.5 × 10^38 erg |
| V1323 Her | 270.91524, +40.20558 | intermediate polar | outbursts in October 2020, September 2023, October 2024 | ATLAS and ZTF (each all three) | 15.9 (c, g), 14.6 (c), 14.2 (o) mag |
| HS 2205+0201 | 332.03127, +2.27191 | dwarf nova | 97 flares of hours in 51 days, each at least 75% above its floor | TESS, ATLAS | up to 4.5 times its floor |
| PU CMa | 100.19855, -24.38709 | dwarf nova | 85 flares of hours in 103 days, each at least 75% above its floor | TESS, ATLAS | up to 3.2 times its floor |

**IGR J12123-5802.** On 25 April 2023 ATLAS took four images two hours after the TESS peak: 868 ± 19 µJy of extra light, 0.2 arcseconds from the star, where TESS shows 990. The four bursts whose start is on record begin with a jump, climb for 9 to 11 hours, take 16 to 27 to fall to a tenth of their peak and stay above that level for 1.1 to 1.6 days. Energies, in the TESS band alone and without correction for dust, and durations lie among the micronovae listed in arXiv:2612.31075; the weakest burst has 43 times the energy of the strongest magnetically gated one there. Dwarf novae there reach the same energies, but peak lower and take 2.8 to 7.7 days; three of our five peaks lie below the faintest micronova if dust is ignored.

**V1323 Her.** The outburst of 2020 reached 15.9, already the catalogue maximum (VSX); those of 2023 and 2024 were at least 1.2 and 1.4 magnitudes brighter. The one of 2023 stayed above half its peak for less than 1.9 days. The star's short bursts are known: Bruch (2025, ApJS 279, 48) lists 18. We add energies, 0.3 to 1.9 × 10^37 erg, and two that ZTF saw at the same time (g = 16.7 and 16.6, usually 18.0). The outburst of January 2022 was found by Gaia Science Alerts (Gaia22abp).

**HS 2205+0201 and PU CMa.** Swarms of flares of hours, which ATLAS follows in the same minutes (rank correlations 0.78 to 0.97). They pass smoothly into ordinary flickering.

## Discussion

The cause of the bursts of IGR J12123-5802 is open. An ordinary dwarf nova outburst should last days in a binary this wide, but magnetic gating in a hot disc, proposed for V1223 Sgr and others (arXiv:2205.11227), remains possible, and a climb of ten hours is slow for a nuclear flash. No spin period is known, so the star's magnetism is unproven. The 6.47-hour orbit was published in arXiv:2607.08727, which also counts bursts in 226 stars, in a table we could not open; ours may be among these. What drove the outbursts of V1323 Her is undecided too.

A spectrum taken during a burst would help most: TV Col threw out gas at 3,870 km/s in one of its bursts (arXiv:2604.26468), a sign that matter was expelled, not swallowed. IGR J12123-5802 bursts about every 36 days.
