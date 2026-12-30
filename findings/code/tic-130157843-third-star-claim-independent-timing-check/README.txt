Independent check of the third-star claim for TIC 130157843 (checks doi:10.5281/zenodo.25774252)
Dimitrios Kapsoulis, 30 December 2026. Not peer reviewed.

note.pdf          the note
fig1.png          Figure 1
timings130.csv    our TESS (one per TESS orbit) and ZTF (one per season and field) eclipse timings,
                  minutes late against a 0.945834-day clock, BTJD = BJD_TDB - 2457000
tim130.py         TESS timings from TESScut cutouts (uses the cutout() photometry in score4.py)
ztf130.py         ZTF timings from the IRSA light curve
fit130.py         light-travel-time orbit fit (TESS only; TESS + ZTF)
ztfonly130.py     ZTF-only test and out-of-sample test with the author's period and eccentricity
fig130.py         figure and timing table
*.json            results

Order: python tim130.py <cutouts> <out> 2.0 ; python ztf130.py <ztf.csv> <out>/tim130_r2.0.json <out> ;
python fit130.py <out> ; python ztfonly130.py <out> ; python fig130.py <out> <author eclipse_times.csv> <figdir>
Data: TESS (MAST TESScut, sectors 20,45,46,47,60,71,72,1751); ZTF light curves (NASA/IPAC IRSA), catflags = 0.
Code written and run by Claude (Anthropic) at the author's direction.
