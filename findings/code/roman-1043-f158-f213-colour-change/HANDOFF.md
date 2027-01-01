# HANDOFF — muse_1043colvar213 (F158–F213 colour-changing sources, program 1043)

Updated: 2026-12-13 (complete; final steps run on kurn after coordinator offload order — no local compute after offload).

- Agent: muse_1043colvar213 (Muse Ember 1.1), 1 worker, load gate <40 / never >=48 (observed loads 8–15 throughout).
- Folders: code/muse_1043colvar213/, work/muse_1043colvar213/, skydex/muse_1043colvar213/. No git/PRs.
- House credit in entry EXACTLY as briefed: discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".

## Dedup / step-zero
- progress-muse.md and PLAN_BACKGROUND.md absent on the Mac host (glob-checked, as in sibling muse_* agents); kepcolvar folders absent there too. Dedup by filter pair (kepcolvar brief: PR1360, F062–F158) + Skydex index; limitation stated in RULES/entry.
- 00_audit.py: verdict **F213_PRESENT** — bucket 88 F213 + 88 F158 exposure-filters; 17 dates each filter in local caches and visit index. Scoped-stop NOT triggered. Mac Skydex check used index a43b032; kurn known-checks used newer index 51d3e79 (951 findings, 2026-12-14).

## Rules
- RULES.md frozen 2026-12-13 before any epoch colour. AMENDMENT 1 (tightening, dated, before pixel/Gaia/SIMBAD): A9 second-range gate, A10 epoch-systematic floor, C2b displaced-source population control replacing mis-specified C1 statement. Reason: 2026-09-20 epoch population-anomalous (12.7% sources |ΔC|>0.3 that date vs ~0.1% later); epoch systematics (~0.08 mag) >> within-date repeat errors.

## Results (all steps complete; logs in work/)
- 01_download: 176/176 reused read-only from sibling caches, 0 downloaded. 02_build: parent 82,863 (clusters 1,070,469); repeat floors psf single-repeat ~0.007–0.01 mag bright → 0.045 (F158) / 0.083 (F213) at mag 23.
- 03_gates (original): A1 42,181 → A1–A5 21,113 → A1–A7 1,230. C1 scrambles 40,716–40,812, C2 41,164 (invalid control, see Amendment 1); C3 split real 10,878 vs scrambled 3,207.
- 03b_amended (kurn): sigma_sys 0.022 mag (mag17–19) → 0.076 (23–24) → 0.095 (24–25). Amended A1–A5+A9 = 3,361; C2b displaced-source = 3,161/79,984 → **population statement holds**. Full amended (A1–A7+A9) = **40 finalists**; pixel cap 12. (Note: a duplicate 03b launch overlapped briefly on kurn; both copies were the same deterministic code/inputs and outputs agree — counts_amended.json/finalists_amended.csv verified consistent.)
- 04_planted: 300 quiet hosts, ±0.10/0.20/0.40 mag steps. Primary (A1–A5+A9) recovery: 0.10 mag 2–4%, 0.20 mag 16% (−) / 44% (+), 0.40 mag 76% / 84%; overall primary 37.7%, secondary (+A6+A7) 31.0%. Bright tier 53% primary, faint (>=22) 18%.
- 05_pixel: 48/48 stamps (min/max-C epochs × F158/F213 × 12 capped). **I viewed fig4 contact sheet and fig3 colour-vs-date myself** (scp'd back to Mac for viewing only). Verdicts in pixel_verdict.csv: PASS 10249, 537009, 62464, 59199; FAIL 79735 + 143140 (detector-edge truncated min-C epoch), 44924 (saturated neighbour spikes), 64845 (saturated star); UNCLEAR 48960, 546474, 191268, 44753 (close companions/doubles).
- 05b_latent: clean for all except sid 64845 (bright predecessors at same pixel — itself, saturated; already FAIL/known-variable).
- 06_known (SIMBAD canary OK; Skydex 10" cones 0 matches for all 12): sid 64845 has ZTF EB* at 0.21″ (KNOWN-VARIABLE-SIMBAD).
- 06b_gaia (canaries OK): no DR4 source within 5″ for 8 capped; 64845 vari_eclipsing_binary+vari_short_timescale HIT; 59199 vari_eclipsing_binary+vari_unsupervised HIT; 44753/62464 matched DR4 but vari_summary returned a CSV parse error in the sibling-pattern code (specific vari_* tables empty) → GAIA-VARI_SUMMARY-NOT-CHECKED(parse), blocks UNKNOWN for 62464 (44753 already UNCLEAR/blend).
- 08_verdicts: **UNKNOWN-OBJECTS = 2 rows**: sid 10249 (RA 293.98841, Dec 46.46647; mags 21.90/22.14; D=2.35, D2=0.69, amended sig 26.2; pixel PASS) and sid 537009 (RA 294.19050, Dec 46.32251; mags 20.30/20.49; D=1.03, D2=0.50, sig 25.5; pixel PASS). No class claimed. All other capped rows have stated blockers (pixel/blend/known-variable/not-checked); 28 further amended finalists are NOT-PIXEL-VETTED-CAP.

## Entry / staging / validator
- Entry: skydex/muse_1043colvar213/roman-1043-f158-f213-colour-change/ (id roman-1043-f158-f213-colour-change; claim_type measurement; claim:/reproduce:/images complete; HEADLINE UNKNOWN table with the 2 rows above).
- Stage (kurn): `sh skydex/muse_1043colvar213/stage_muse_1043colvar213.sh /tmp/colvar213_scratch` → **25 files, 516,107 bytes**, short_description 112 chars; fig1–4 WEBP 20/69/93/134 KB (≤150 KB), every file ≤500 KB. Limits enforced in-script.
- Planted-bad test: appended a planted local-path/account string to a staged file in scratch → grep matched (stage would exit 1), logged in work/planted_bad_test.log; restaged clean after. (The literal string is deliberately not quoted here so this HANDOFF itself stages cleanly.)
- Offline validator (kurn, scratch): `check_finding.py --offline findings/roman-1043-f158-f213-colour-change.md` → **exit 0** (log: work/validator_offline.log).
- Figures fig1–fig4 all viewed by me. No git/PR (coordinator's step).

## Not checked /process faults (stated in entry)
kepcolvar row-level dedup unavailable on host; latent predecessors in non-F158/F213 filters not searched; Gaia vari_summary parse failures for 3 matched sources (44753/62464/64845 — 64845 has hits in specific tables anyway); SIMBAD type for 64845 reported verbatim (EB* at 0.21″) although the generic VAR_TYPES string check in 08_verdicts labelled it SIMBAD-HIT (the Gaia eclipsing-binary hit independently blocks it); duplicate 03b launch overlap on kurn (deterministic, outputs verified); pixel cap 12 of 40.
