"""hubble_curve.py : final limit curve by the recipe in rule.txt (deeper of two ways to remove the star, then the shallower of the two colours), and what the maps show at the place of the missing light."""
import csv,numpy as np
def rd(c,w): return {float(r['separation_arcsec']):float(r['limit_90_percent_found'] or 0) for r in csv.DictReader(open('stack_%s_%s.csv'%(c,w)))}
L={c:{d:max(rd(c,'turn180')[d],rd(c,'turn90')[d]) for d in rd(c,'turn180')} for c in ('green','red')}; F={d:min(L['green'][d],L['red'][d]) for d in L['green']}
w=csv.writer(open('hubble_curve.csv','w',newline='')); w.writerow(['separation_arcsec','limit_green_mag','limit_red_mag','final_limit_mag']); [w.writerow([d,L['green'][d],L['red'][d],F[d]]) for d in F]; print(' '.join('%.2f:%.2f'%q for q in F.items()))
g=np.arange(-48,49)*.04; X,Y=np.meshgrid(g,g); RR=np.hypot(X,Y); r0=np.hypot(.52,.22)
for c in ('green','red'):
    for t in ('turn180','turn90'):
        A=np.load('map_%s_%s.npy'%(c,t)); v=A[np.abs(RR-r0)<.04]; s=1.4826*np.median(np.abs(v-np.median(v))); near=np.hypot(X-.52,Y-.22)<.3; m=near&(RR>.35); Z=(A-np.median(v))/s; j,i=np.unravel_index(np.where(m,Z,-99).argmax(),Z.shape); print('%-5s %-7s at 0.52 E 0.22 N: %.1f sigma, 5-sigma limit there %.1f mag fainter; strongest within 0.3 arcsec of it: %.1f sigma at %+.2f E %+.2f N (%.1f mag)'%(c,t,Z[int(round(.22/.04))+48,int(round(.52/.04))+48],1.30-2.5*np.log10(5*s),Z[j,i],X[j,i],Y[j,i],1.30-2.5*np.log10(max(A[j,i],1e-9))))
# the same as a table for the odds: rising, and nothing beyond 1.3 arcsec can be the cause (place test)
o=[(.2,0.)] # nothing is measured inside 0.2 arcsec: a star of any brightness may hide there
for d in sorted(F):
    if d<=1.3 and F[d]>0: o.append((d,max(F[d],o[-1][1]+.01)))
open('../hubble_limit.txt','w').write('\n'.join('%s,%.2f'%q for q in o+[(1.31,20.),(5.,20.)])+'\n'); print(open('../hubble_limit.txt').read().replace('\n',' '))
