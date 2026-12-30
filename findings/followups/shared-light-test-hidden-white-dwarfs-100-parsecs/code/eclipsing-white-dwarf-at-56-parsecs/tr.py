# transit side: the same length and period, at 150 phases; how special is the dip half an orbit after the eclipse?
from fit import *
F=json.load(open('fit.json')); P,T0,w=F['P'],F['T0'],F['w']; iw=round(w*1000)/1000
hs=np.r_[.5,np.arange(.04,.965,.006)]; R=[]
for h in hs:
    H=events(h); noise(H); l=model(H,T0-Tc0,P-P0,iw); R.append((h,1e6*l[1],1e6*l[2])); 
    if h==.5: out=l[3]
    TB.clear()
R=np.array(R); z=R[:,1]/R[:,2]; far=abs(R[:,0]-.5)>.04; print('transit side: %.0f+-%.0f ppm; %d other phases: z rms %.2f, max %.1f, min %.1f; share as large %.3f'%(R[0,1],R[0,2],far.sum(),z[far].std(),z[far].max(),z[far].min(),np.mean(z[far]>=z[0])))
for k in sorted({x[0] for x in out}): q=np.array([(a,b) for K,a,b in out if K==k]); W=q[:,1]**-2.; print('  sector',k,'%.0f+-%.0f ppm (%d)'%(1e6*(q[:,0]*W).sum()/W.sum(),1e6*W.sum()**-.5,len(q)))
np.savetxt('phases.csv',R[1:],delimiter=',',header='phase_after_eclipse,dip_ppm,error_ppm',comments='',fmt='%.4f')
