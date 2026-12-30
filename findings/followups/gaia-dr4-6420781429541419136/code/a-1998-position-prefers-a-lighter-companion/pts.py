"""Points of the plot (cost against companion mass, all speeds) from walk.txt"""
import re
L=[l for l in open('walk.txt') if 'best chi2' in l][:2]
for n,l in zip(('gaia','1998'),L):
    P=[(float(m),float(c)) for c,m in re.findall(r':\+([\d.]+)\(([\d.]+)\)',l)];open(f'pts_{n}.csv','w').write('mass,cost\n'+''.join('%.2f,%.1f\n'%v for v in P if v[1]<13))
