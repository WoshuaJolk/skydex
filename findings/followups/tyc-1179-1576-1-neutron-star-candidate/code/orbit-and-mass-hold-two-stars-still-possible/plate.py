"""LAMOST speeds of all stars on the plate against Gaia DR4 speeds: offset and true error by light level."""
import csv,sys,numpy as np
from tap import tap
def rd(f):
    o=[]
    for l in open(f):
        p=[x.strip() for x in l.split('\t')]
        if len(p)==10 and p[0].isdigit() and p[8]=='STAR' and p[9].isdigit() and p[6] and p[7]:o.append((int(p[0]),float(p[4] or 0),float(p[5] or 0),float(p[6])*299792.458,float(p[7])*299792.458,p[9]))
    return o
for f,targ in(('plate.tsv',30101182),('plate2.tsv',619611096)):
    R=rd(f);g=f.replace('.tsv','_g.csv')
    try:open(g)
    except OSError:tap("SELECT source_id,radial_velocity,radial_velocity_error,bp_rp,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE radial_velocity IS NOT NULL AND source_id IN ("+','.join(r[5] for r in R)+")",g,60)
    G={r['source_id']:r for r in csv.DictReader(open(g))}
    M=[(r[0],r[1],r[2],r[3]-float(G[r[5]]['radial_velocity']),float(G[r[5]]['radial_velocity_error']),r[4],float(G[r[5]]['bp_rp'] or 'nan')) for r in R if r[5] in G and r[5]!=[q for q in R if q[0]==targ][0][5]];A=np.array(M);t=[r for r in R if r[0]==targ][0]
    print(f,'stars',len(R),'with Gaia speed',len(A),'target S/N g %.1f i %.1f LAMOST %.1f +- %.1f'%(t[1],t[2],t[3],t[4]))
    ok=(A[:,4]<4)&(abs(A[:,3])<80);sp=(A[:,0]//1000==targ//1000)
    def rob(v):m=np.median(v);return m,1.48*np.median(abs(v-m)),1.25*1.48*np.median(abs(v-m))/len(v)**.5
    for lab,s in(('all',ok),('same spectrograph',ok&sp),('same spectrograph, colour 1.0-2.2',ok&sp&(A[:,6]>1)&(A[:,6]<2.2)),('all, S/N i within a factor 1.6',ok&(A[:,2]>t[2]/1.6)&(A[:,2]<t[2]*1.6)),('all, S/N g within a factor 1.8',ok&(A[:,1]>t[1]/1.8)&(A[:,1]<t[1]*1.8)),('all, S/N g below 10, colour 1-2.2',ok&(A[:,1]<10)&(A[:,6]>1)&(A[:,6]<2.2)),('all S/N i>40',ok&(A[:,2]>40))):
        if s.sum()>3:print('   %-38s n %4d LAMOST - Gaia %.1f, scatter %.1f, error of the offset %.1f'%((lab,s.sum())+rob(A[s,3])))
