import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys
import numpy as np
sys.path.insert(0,"code/muse_1061brightflux")
from growthlib import measure_stamp
OUT="work/muse_1061brightflux/results"; os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(1061)
N=181; cx=cy=90.0
yy,xx=np.mgrid[0:N,0:N]
TOTAL=1.0e6; BKG=10.0
core=np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*2.5**2)); core=core/core.sum()*TOTAL
RADII=[2,4,7.3298,12,20,30,45,65,85]
clean=BKG+core+rng.normal(0,0.5,(N,N))
mc=measure_stamp(clean,None,cx,cy,RADII,70,85)
rec_clean=mc["circ"][30.0]/TOTAL
CLIP=4000.0
sat=BKG+np.minimum(core,CLIP)
excess=float((core-np.minimum(core,CLIP)).sum())
col=np.zeros((N,N)); length=80; per=excess/(3*length)
for y in range(int(cy)-1,int(cy)-1+length):
    for x in (int(cx)-1,int(cx),int(cx)+1):
        if 0<=y<N: col[y,x]+=per
sat=sat+col+rng.normal(0,0.5,(N,N))
ms=measure_stamp(sat,None,cx,cy,RADII,70,85)
rec_sat30=ms["circ"][30.0]/TOTAL
rec_satU=ms["unionY85"]/TOTAL
growth=ms["circ"][65.0]/ms["circ"][12.0]
ok_clean=abs(rec_clean-1.0)<=0.02
ok_sat=(rec_sat30<0.80) and (growth>1.15)
verdict=dict(planted_total_nJy=TOTAL,bkg_in=BKG,clip_nJy_per_px=CLIP,
  clean_R30_recovery=float(rec_clean),clean_pass_2pct=bool(ok_clean),
  sat_R30_recovery=float(rec_sat30),sat_unionY85_recovery=float(rec_satU),
  sat_F65_over_F12=float(growth),sat_gate_fires=bool(ok_sat),
  clean_circ={str(k):float(v) for k,v in sorted(mc["circ"].items())},
  sat_circ={str(k):float(v) for k,v in sorted(ms["circ"].items())},
  sat_rectY={str(k):float(v) for k,v in ms["rectY"].items()},
  PASS=bool(ok_clean and ok_sat))
json.dump(verdict,open(f"{OUT}/planted_test.json","w"),indent=1)
print(json.dumps(verdict,indent=1)[:2200],flush=True)
print("PLANTED_PASS" if verdict["PASS"] else "PLANTED_FAIL",flush=True)
raise SystemExit(0 if verdict["PASS"] else 2)
