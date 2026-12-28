"""Line patterns of five bright, quiet dwarfs from their own Gaia visit spectra (each visit moved to rest with Gaia's velocity) -> pat.txt"""
import numpy as np,pandas as pd,glob,re
C=299792.458;gx=np.linspace(np.log(845.),np.log(871.),2081);o=[]
for n,s in(('HD69830','5726982995343100928'),('HD192310','6847167606385195648'),('HD189733','1827242816201846144'),('HD32147','3211461469444773376'),('HD219134','2009481748875806976')):
    a=pd.read_csv(f'rv_{s}.csv').set_index('transit_id');R=[]
    for f in glob.glob(f'sp/{s}/*.csv'):
        i=int(re.search(r'-(\d+)\.csv',f)[1]);d=pd.read_csv(f)
        if i not in a.index or not np.isfinite(a.radial_velocity[i]) or d.flux.notna().mean()<.9:continue
        k=d.flux.notna();x=np.log(d.wavelength[k])-np.log1p(a.radial_velocity[i]/C);R.append(np.interp(gx,x,d.flux[k]))
    R=np.array(R);m=np.median(R,0);print(n,len(R),'visits; velocity spread %.2f'%a.radial_velocity.std(),'scatter between visits %.3f'%np.median(1.48*np.median(abs(R-m),0)),'deepest line %.2f'%m.min());o.append(m/np.percentile(m[80:-80],85)-1)
np.savetxt('pat.txt',np.c_[gx,np.array(o).T],fmt='%.8f'+' %.4f'*5,header='ln(wavelength/nm) HD69830 HD192310 HD189733 HD32147 HD219134')
