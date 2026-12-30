import csv,numpy as np
from data import bary,HAL
def PSI(c,f='ps1_images.csv'):
    R=list(csv.DictReader(open(f)));o={}
    for b in 'griz':
        a=np.array([(float(r['mjd_mid_tai']),float(r['flux']),float(r['error'])) for r in R if r['filter']==b]).T
        if len(a) and len(a[0])>2:o['I'+b]=(bary(a[0],'tai',HAL,c),a[1],a[2])
    return o
