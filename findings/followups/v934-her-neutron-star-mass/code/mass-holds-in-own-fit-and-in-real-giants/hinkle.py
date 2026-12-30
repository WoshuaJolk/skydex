"""The 172 ground speeds: Table 1 of Hinkle et al. 2019, from the arXiv source 1812.08811 (hinkle.tgz)"""
import tarfile,re
t=tarfile.open('hinkle.tgz');s=''.join(t.extractfile(m).read().decode('latin1') for m in t.getmembers() if m.name.endswith('.tex'));s=s[s.index('Radial Velocities of V934~Her'):].split(r'\startdata')[1].split(r'\enddata')[0];o=[]
for l in s.splitlines():
    l=l.strip()
    if l and l[0]!='%':p=[x.strip() for x in l.rstrip('\\').split('&')];o.append('%.4f,%.3f,%s'%(float(p[0])+2400000,float(p[1]),re.sub(r'\\tablenotemark\{.*?\}','',p[7]).strip()))
open('hinkle_rv.csv','w').write('jd,rv,src\n'+'\n'.join(o)+'\n');print(len(o))
