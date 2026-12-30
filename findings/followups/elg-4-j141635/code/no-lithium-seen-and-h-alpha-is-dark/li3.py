"""li3.py: how the lithium limit is made, three ways. Same window (0.35 angstrom each side) at places without strong lines between 6690 and 6735 angstrom shows how much a window without lithium scatters."""
import numpy as np, li
for i,v in(('3107545',2.),('3107546',-10.),('3107103',-10.)):
    S=li.read(i); a,b=li.ew(S,v,6707.84,.35,3)
    q=np.array([li.ew(S,v,L,.35,3)[0] for L in np.arange(6690,6735,.7) if min(abs(L-6717.68),abs(L-6705.1),abs(L-6707.84))>1.1]); m=np.median(q); h=np.subtract(*np.percentile(q,[75,25]))/2; mad=1.4826*np.median(abs(q-m))
    print(i,'line %.1f, light error %.1f, %d empty places: median %.1f, half of the middle half %.1f, robust sigma (MAD) %.1f, plain sigma %.1f, highest %.0f'%(a,b,len(q),m,h,mad,q.std(ddof=1),q.max()))
    print('   line + 3 light errors %.0f | line - median + 3 MAD %.0f | line + 3 MAD %.0f | line - median + 3 plain %.0f | line + 3 plain %.0f | line+3 half %.0f | 95 of 100 empty places below %.0f, share above the line %.2f'%(a+3*b,a-m+3*mad,a+3*mad,a-m+3*q.std(ddof=1),a+3*q.std(ddof=1),a+3*h,np.percentile(q,95),(q>=a).mean()))
