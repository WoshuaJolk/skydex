"""Download the four bounding TESS PRF calibrations per field, from MAST."""
from pathlib import Path
import re
import numpy as np
from urllib.request import urlopen
root='https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/'
if __name__=='__main__':
    for s in [12,13,39,66,93,103,104]:
        if not Path(f's{s}.npz').exists():continue
        cam,ccd,x,y=np.load(f's{s}.npz')['det']
        url=root+f'cam{int(cam)}_ccd{int(ccd)}/'
        idx=Path(f'prf{int(cam)}_{int(ccd)}.html')
        if not idx.exists():idx.write_bytes(urlopen(url,timeout=60).read())
        files=sorted(set(re.findall(r'tess\d+-prf-\d-\d-row\d+-col\d+.fits',idx.read_text())))
        for X in [1,-1]:
            for Y in [1,-1]:
                group=[]
                for f in files:
                    i,j=map(int,re.findall(r'row(\d+)-col(\d+)',f)[0])
                    if (i-y)*Y>0 and (j-x)*X>0:group.append(((i-y)**2+(j-x)**2,f))
                fn=Path(min(group)[1])
                if not fn.exists():
                    data=urlopen(url+str(fn),timeout=90).read()
                    assert data.startswith(b'SIMPLE')
                    fn.write_bytes(data)
                    print(fn,flush=True)
