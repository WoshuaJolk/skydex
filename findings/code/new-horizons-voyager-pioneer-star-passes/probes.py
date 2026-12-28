# Where each spacecraft is heading once the Sun and planets no longer matter, from the JPL Horizons files hz_*.txt (state on 1 January 2030).
# REF holds the 2019 paper's values: right ascension, declination, speed in km/s. Run this file on its own to compare.
import os,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/'
GM=1.32712440018e11*(1+1/1047.3486+1/3497.898+1/22902.98+1/19412.24)
REF={'voyager1':(262.8760,12.3199,16.6048),'voyager2':(316.2717,-67.5491,14.8550),'pioneer10':(83.4169,26.2171,11.3149),'pioneer11':(291.8277,-9.2212,10.4439)}
def asym(n):
    l=open(D+f'hz_{n}.txt').read().split('$$SOE')[1].strip().splitlines()[0].split(','); r=np.array([float(x) for x in l[2:5]]); v=np.array([float(x) for x in l[5:8]]); R=np.linalg.norm(r)
    h=np.cross(r,v); e=np.cross(v,h)/GM-r/R; E=v@v/2-GM/R; vi=np.sqrt(2*E); ec=np.linalg.norm(e); p=e/ec; q=np.cross(h,e); q/=np.linalg.norm(q); c=-1/ec; s=np.sqrt(1-c*c); u=c*p+s*q
    return vi*u,r
P={n:asym(n) for n in('voyager1','voyager2','pioneer10','pioneer11','newhorizons')}
if __name__=='__main__':
    for n,(w,r) in P.items():
        v=np.linalg.norm(w); print(n,'RA %.4f Dec %.4f v %.4f'%(np.degrees(np.arctan2(w[1],w[0]))%360,np.degrees(np.arcsin(w[2]/v)),v),'2019 paper:',REF.get(n),'distance 2030 au',round(np.linalg.norm(r)/1.495978707e8,1))
