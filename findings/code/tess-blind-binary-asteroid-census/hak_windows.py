import os
"""Hakkaisan Jan-Feb 2027 dip windows under each surviving TESS alias.
For each alias P, the dip phase is fitted on the joined TESS light curves (s22, s59, s96) with esearch.pair_stat,
so each alias gets its own epoch.  Times are BTJD (barycentric TDB) shifted to UTC (-69 s); light-time difference
between TESS epoch and 2027 geocentric view is a few minutes and ignored (windows are +/-2.4 h).  Planning aid only."""
import sys, csv, numpy as np
from datetime import datetime, timedelta
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..')
import esearch as E, rep
Ts,Rs=[],[]
for s in (22,59,96):
    t,r,_,_=rep.prep(f'../lc/10400_s{s}.npz','10400'); Ts.append(t); Rs.append(r/E.robust_sd(r))
t=np.concatenate(Ts); r=np.concatenate(Rs)
def bt(d): return (d-datetime(1970,1,1)).total_seconds()/86400+2440587.5-2457000
lo,hi=bt(datetime(2027,1,1)),bt(datetime(2027,3,1)); rows=[]
for Ph,lab in ((29.6535,'preferred'),(29.6364,'alternative'),(29.6729,'alternative')):
    P=Ph/24; S,(f,wd)=E.pair_stat(t,r,P,1,1,widths=(0.05,0.08))
    print(Ph,'S=%.2f'%S,'dip phase %.4f'%f)
    for n in range(int(lo/P)-2,int(hi/P)+2):
        for k in (0,0.5):
            m=(n+f+k)*P
            if lo<=m<hi:
                d=datetime(1970,1,1)+timedelta(days=m+2457000-2440587.5-69.18/86400); hw=timedelta(hours=0.08*Ph)
                rows.append([f'{Ph:.4f}',lab,d.strftime('%Y-%m-%d %H:%M'),(d-hw).strftime('%Y-%m-%d %H:%M'),(d+hw).strftime('%Y-%m-%d %H:%M')])
rows.sort(key=lambda x:x[2])
w=csv.writer(open('hakkaisan_2027_dip_windows.csv','w',newline='')); w.writerow(['period_h','alias','mid_UTC','window_start_UTC','window_end_UTC']); w.writerows(rows)
print(len(rows),'windows')
