import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
Q=pd.read_csv("work/muse_cosmcompact/pixel_quant.csv")
G=pd.read_csv("work/muse_cosmcompact/pixel_ranked_subset.csv")
# Frozen quant rule (RULES): PASS-GROUP requires every member offset<=3px, snr>=5.
# Visual class was recorded after viewing pixel_montage.png (stated in HANDOFF);
# quant-fail groups are AMBIGUOUS (never claimed), not FAIL, unless snr<0/short.
rows=[]
for si,g in Q.groupby("sysidx"):
    ok=bool(((g.peak_offset_px<=3)&(g.aperture_snr_r5>=5)).all())
    verdict="PASS-GROUP" if ok else "AMBIGUOUS"
    gr=G[G.sysidx==si].iloc[0]
    rows.append(dict(sysidx=int(si),n=int(gr.n),Dmax=float(gr.Dmax),Dmin=float(gr.Dmin),RG=float(gr.RG),ra_cen=float(gr.ra_cen),dec_cen=float(gr.dec_cen),
                     mag_range=float(gr.mag_range),C1mean=float(gr.C1mean),C1range=float(gr.C1range),sigma_ratio=float(gr.sigma_ratio),mu_G=float(gr.mu_G),
                     isolated=bool(gr.isolated),max_offset_px=float(g.peak_offset_px.max()),min_snr=float(g.aperture_snr_r5.min()),
                     member_ra=gr.member_ra,member_dec=gr.member_dec,member_mag=gr.member_mag,member_C1=gr.member_C1,verdict=verdict))
S=pd.DataFrame(rows); S.to_csv("work/muse_cosmcompact/system_verdicts.csv",index=False)
Q2=Q.copy(); Q2["quant_pass_member"]=((Q2.peak_offset_px<=3)&(Q2.aperture_snr_r5>=5))
Q2.to_csv("work/muse_cosmcompact/pixel_verdicts.csv",index=False)
print(S[["sysidx","n","Dmax","max_offset_px","min_snr","verdict"]].to_string(index=False))
