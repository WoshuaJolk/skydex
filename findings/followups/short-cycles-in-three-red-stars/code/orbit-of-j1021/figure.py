"""Figure: the sodium lines of J1021 against ordinary red dwarfs (left), and the moment of DESI's look in the brightness cycle (right). Needs numpy. Writes figure.svg, which was then saved as WebP. python figure.py"""
import numpy as np,csv,os
from pathlib import Path
HERE=Path(__file__).resolve().parent; PAGE=HERE.parents[3]/'code'/'short-cycles-in-three-red-stars'; os.chdir(HERE)
c=299792.458; I,M_,G,B,O='#1f2328','#5b6470','#d9dee4','#257de0','#f47230'
grid,T,S=np.loadtxt('sodium-lines.csv',delimiter=',',skiprows=1).T
W,H=1500,640; s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif"><rect width="{W}" height="{H}" fill="#ffffff"/>']
def t(x,y,q,size=22,fill=I,a='start',w=400): s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{q}</text>')
def line(P,col,w=3): s.append('<polyline fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round" points="%s"/>'%(col,w,' '.join(f'{a:.1f},{b:.1f}' for a,b in P)))
x0,y0,pw,ph=90,120,590,410; X=lambda v:x0+(v-8150)/80*pw; lo,hi=.45,1.2; Y=lambda v:y0+ph-(v-lo)/(hi-lo)*ph
t(x0,46,'The star races away from us',28,w=700); t(x0,80,"Sodium's two dark lines in DESI's spectra",21,M_)
for v in (.6,.8,1.0): s.append(f'<line x1="{x0}" x2="{x0+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{G}"/>'); t(x0-12,Y(v)+7,f'{v:.1f}',19,M_,'end')
for v in (8160,8180,8200,8220): t(X(v),y0+ph+30,str(v),19,M_,'middle')
t(x0+pw/2,y0+ph+62,'Wavelength (angstroms)',20,M_,'middle')
line([(X(a),Y(b)) for a,b in zip(grid,S)],O); line([(X(a),Y(b)) for a,b in zip(grid,T)],B)
t(X(8152),Y(1.13),'J1021+0753',21,I,w=700); s.append(f'<line x1="{X(8152)+130}" x2="{X(8152)+170}" y1="{Y(1.13)-7:.1f}" y2="{Y(1.13)-7:.1f}" stroke="{B}" stroke-width="4"/>'); t(X(8152)+200,Y(1.13),'12 ordinary red dwarfs',21,I,w=700); s.append(f'<line x1="{X(8152)+435}" x2="{X(8152)+475}" y1="{Y(1.13)-7:.1f}" y2="{Y(1.13)-7:.1f}" stroke="{O}" stroke-width="4"/>')
ya=Y(.50); a,b=X(8185.51),X(8185.51*(1+385/c)); s.append(f'<line x1="{a:.1f}" x2="{b-9:.1f}" y1="{ya:.1f}" y2="{ya:.1f}" stroke="{I}" stroke-width="2.5"/><path d="M{b:.1f} {ya:.1f} l-12 -6 v12 z" fill="{I}"/>'); t(b+12,ya+7,'385 km/s',21,I,w=700)
# right: brightness over one orbit = two cycles
def rd(f,cc): return np.array([[float(r[k]) for k in cc] for r in csv.DictReader(open(PAGE/f))])
Ga=rd('J1021_G.csv',('gaia_day','relative_flux','error')); Z=rd('J1021_ztfr.csv',('HJD_minus_2457000','relative_mag','mag_error')); P=dict(cycle_min=68.85460978986032,phase0=.4083333333333333,desi=.04004222604999086); f,p0=1440/P['cycle_min'],P['phase0']; T0=2458500.
gt=Ga[:,0]+2455197.5; tm=np.r_[gt-1.550519768e-8*(gt-2443144.5),Z[:,0]+2457000+69.2/86400]; y=np.r_[Ga[:,1],10**(-.4*Z[:,1])-1]; e=np.r_[Ga[:,2],Z[:,2]/1.0857]; pc=(f*(tm-T0)-p0)%1
x1=830; pw2=590; X2=lambda v:x1+(v+.5)/2*pw2; Y2=lambda v:y0+ph-(v+18)/36*ph
t(x1,46,'DESI looked near maximum brightness',28,w=700); t(x1,80,'Brightness against the mean, Gaia and ZTF red',21,M_)
for v in (-10,0,10): s.append(f'<line x1="{x1}" x2="{x1+pw2}" y1="{Y2(v):.1f}" y2="{Y2(v):.1f}" stroke="{G}"/>'); t(x1-12,Y2(v)+7,f'{v:+d}%' if v else '0%',19,M_,'end')
d=P['desi']; wd=446/60/P['cycle_min']; s.append(f'<rect x="{X2(d-wd/2):.1f}" y="{y0}" width="{wd/2*pw2:.1f}" height="{ph}" fill="{O}" opacity="0.28"/>'); t(X2(d+wd/2)+8,y0+20,"DESI's exposure",20,I,w=700)
n=16
for r in (-1,0,1,2):
    for k in range(n):
        j=(pc>=k/n)&(pc<(k+1)/n); m=(k+.5)/n+r
        if not -.5<=m<=1.5 or j.sum()<4: continue
        w=1/np.maximum(e[j],.02)**2; v=100*np.average(y[j],weights=w); er=100*np.std(y[j])/np.sqrt(j.sum()); s.append(f'<line x1="{X2(m):.1f}" x2="{X2(m):.1f}" y1="{Y2(v-er):.1f}" y2="{Y2(v+er):.1f}" stroke="{B}" stroke-width="3"/><circle cx="{X2(m):.1f}" cy="{Y2(v):.1f}" r="6" fill="{B}" stroke="#fff" stroke-width="2"/>')
for v in (-.5,0,.5,1,1.5): t(X2(v),y0+ph+30,str(round((v+.5)*P['cycle_min'])),19,M_,'middle')
t(x1+pw2/2,y0+ph+62,'Minutes: two cycles of 69, one orbit of 138',20,M_,'middle')
s.append('</svg>'); open('figure.svg','w').write('\n'.join(s))
