"""Check reduced data for the NGC 253 candidate update. No network or packages required."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def rows(file,**args):
 with (root/('neighborhood-'+file+'.csv')).open()as f:
  return [r for r in csv.DictReader(f)if all(r[k]==str(v)for k,v in args.items())]
def single(file,**args):
 r=rows(file,**args)
 assert len(r)==1,(file,len(r),args)
 return r[0]
fr=rows('frames')
assert len(fr)==len({a['file']for a in fr})==664
assert sum(int(a['ep'])>=2 for a in fr)==611
assert sum(int(v['used'])>0 for v in rows('weights'))==552
a=single('wfi',lab='all99',mode='iz',w=2.4,scheme='corr')
assert round(float(a['F']),2)==1.47 and round(float(a['sc']),2)==.58
print('Checked the July 1999 difference and WISE exposure counts.')
for b,values in [(1,[39,-12]),(2,[56,19])]:
 for fit,x in zip(['T','NW'],values):
  a=single('paired',label='exact',ep=0,b=b,fit=fit)
  assert round(float(a['F'])-float(a['med']))==x
for s,y in [(0,[-5.27,-6.89]),(66,[6.74,5.55])]:
 a=single('march',id=s)
 assert [round(float(a['march'+str(j)]),2)for j in (1,2)]==y
d=rows('positions')
assert len(d)==9 and all(float(a['e'])<0 and 0<=int(a['turn'])<=5 for a in d)
for v,n in [('spitzer',15),('inside',97)]:
 assert int(single('switch',name=v)['ref'])==n
print('Checked independent dates, sign changes, nine location searches and switching tests.')
for b,val in [(3,92),(4,1111)]:
 assert len(rows(f'w{b}'))==14
 a=single(f'long{b}',method='mix',ap=1,scheme='robust')
 assert round(float(a['diff']))==val
for name,pred in [('cloud',[10.28,26.05]),('merger',[4.85,6.52]),('remnant',[.54,1.81])]:
 a=single(name,source='p38/000.npz')if name=='cloud'else single(name,t=2027.842)
 assert [round(float(a[k]),2)for k in (['F360','F444']if name=='cloud'else['F360M','F444W'])]==pred
print('Checked the 28 longer-wavelength exposures and all six forecast values.')

def rounded(row, *names, digits=2):
    return [round(float(row[k]), digits) for k in names]

for band, expected in [(1,[17,27]),(2,[30,43])]:
    assert [round(float(single('paired', label='exact', ep=0, b=band, fit=kind)['sc']))
            for kind in ['T','NW']] == expected
assert rounded(single('positions', reduction='flat'), 'e','n','turn') == [-2.25,0.75,1]
assert all(-2.26 < float(r['e']) <= -1.5 and 0 < float(r['n']) <= .75 for r in d)
loc=single('location',code=66)
assert round((float(loc['e'])**2 + float(loc['n'])**2)**.5,1) == 2.3
for mask, results in [('pipe',[0.053,0.016]),('padded',[0.004,0.020])]:
    assert rounded(single('mask',mode='base',mask=mask,which='both'),'T','s',digits=3)==results
arc=rows('arc')[0]
assert arc['typ']=='joint' and rounded(arc,'stronger','n') == [279,307]
mk=single('radio',img='mk',r=1.8,reg=0.1,deg=1,width=1,cat='disk')
assert rounded(mk, 'amp','s','n', digits=0)==[15,67,394]
print('Checked WISE scatter and positions, Hubble cosmic ray masks, echo arc controls and MeerKAT.')
def projection(row):
    return .35336*float(row['J']) + .47289*float(row['H']) + float(row['K'])
center=single('mass',dx=0,dy=0)
controls=sorted(projection(r) for r in rows('mass') if r!=center and all(r[k] for k in 'JHK'))
obs=projection(center)
old=single('history',key='plateau',id='p35/002.npz')
assert len(controls)==879 and round(obs)==84 and round(obs-controls[44])==174
assert round(float(old['W']),2)==5.95 and round(float(old['S']),1)==265.5
assert obs-min(controls)<float(old['S'])
print('July 1999 2MASS weighted change',round(obs,1),'versus', old['S'],'if the high state persisted.')
