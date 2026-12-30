"""Rebuild the NGC 5044 catalog audit using only public records."""
from pathlib import Path
import csv, hashlib, io, json
import numpy as np
from astropy.coordinates import SkyCoord
from astropy import units as u
C=299792.458
REST=1420405751.79
def read(path):
    with open(path) as f: return list(csv.DictReader(f))
def save(path, rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def viz(path):
    lines=[r for r in open(path) if r.strip() and not r.startswith('#')]
    return list(csv.DictReader([lines[0]]+lines[3:],delimiter='\t'))
def coords(rows):
    return SkyCoord([float(r['ra']) for r in rows],[float(r['dec']) for r in rows],unit='deg')
def cv(r): return C*(REST/float(r['freq'])-1.0)
def wd(r): return C*REST*float(r['w20'])/float(r['freq'])**2
def rootname(r): return r['name'].split()[1]
def key(values):
    # Short digests for replay. Full equality tests below compare source cells directly.
    return hashlib.sha256(json.dumps(list(values),separators=(',',':')).encode()).hexdigest()[:24]
def xml_to_table(rows,key_name,col):
    acc=[]
    for x in rows:
        if key_name=='6dFGS' and (x['r_cz'].strip()!='126' or x['q_cz'].strip()!='4'):continue
        if key_name=='HIPASS' and x['Qual'].strip()!='1': continue
        if not x[col].strip(): continue
        acc.append(dict(name=x[key_name].strip(),ra=float(x['_RAJ2000']),dec=float(x['_DEJ2000']),v=float(x[col]),width=x['W50max'].strip() if key_name=='HIPASS' else '',error=x['e_cz'].strip() if key_name=='6dFGS' else '',rec=x['recno'] if key_name=='HIPASS' else x['SpecID'].strip()))
    return sorted(acc,key=lambda r:r['name'])
def build(raw,out):
    g=read(raw/'cat2')
    assert len(g)==3454 and len(g[0])==43
    t1,t2,t3=([r for r in g if r['team_release']=='NGC 5044 TR'+str(i)] for i in [1,2,3])
    assert list(map(len,[t1,t2,t3]))==[353,630,1326]
    q=read(raw/'cubekey')
    cubes={r['filename']:r for r in q}
    assert len(cubes)==len(q)==2309
    def cb(r):
        return [v for k,v in cubes['WALLABY_'+rootname(r)+'_NGC_5044_'+r['team_release'][-3:]+'_cube.fits'].items() if k!='filename']
    keys=sorted(k for k in g[0] if k not in ('id','team_release','kflag'))
    assert len(keys)==40
    def cells(r):return [r[k] for k in keys]
    b={r['name']:r for r in t3}
    assert len(b)==1326
    proof=[]
    for r in sorted(t2,key=rootname):
        z=b[r['name']]
        assert cells(r)==cells(z) and cb(r)==cb(z)
        proof.append(dict(HI=rootname(r),id2=r['id'],id3=z['id'],kflag2=int(float(r['kflag'])),kflag3=int(float(z['kflag'])),row2=key(cells(r)),row3=key(cells(z)),cube2=key(cb(r)),cube3=key(cb(z))))
    save(out/'exact.csv',proof)
    # Compressed projection for offline positional and velocity matching.
    idx=[]
    for r in sorted(t1+t3,key=lambda r:int(r['id'])):
        idx.append(dict(id=r['id'],HI=rootname(r),release=r['team_release'][-1],ra=r['ra'],dec=r['dec'],v='%.7f'%cv(r),w20='%.6f'%wd(r),sn='%.6f'%(float(r['f_sum'])/float(r['err_f_sum'])),q=r['qflag'],rel='%.8f'%float(r['rel']),peak=r['f_max'],trough=r['f_min']))
    save(out/'positions.csv',idx)
    a=coords(t1); v=np.array([cv(r) for r in t1])
    h=xml_to_table(viz(raw/'v6b'),'HIPASS','RV50max')
    o=xml_to_table(viz(raw/'v0b'),'6dFGS','cz')
    z=[dict(name=rootname(r),ra=float(r['ra']),dec=float(r['dec']),v=cv(r),error='',rec=r['id'],width='') for r in read(raw/'cat0')]
    checks=[];anchors=[]
    for survey,rows,rad,vel in [('TR3',[dict(name=rootname(r),ra=r['ra'],dec=r['dec'],v=cv(r)) for r in t3],30,50),('6dF',o,30,150),('Parkes',h,360,100),('ASKAP12',z,30,100)]:
        co=coords(rows); vv=np.array([r['v'] for r in rows])
        for rshift in (0,30,60):
            for angle in range(0,360,30 if rshift else 360):
                s=a if rshift==0 else a.directional_offset_by(angle*u.deg,rshift*u.arcmin)
                i,j,sep,_=co.search_around_sky(s,rad*u.arcsec)
                good=np.abs(v[i]-vv[j])<=vel
                selected=sorted(zip(i[good],j[good],sep.arcsec[good]))
                ids={m for m,n,k in selected}
                if survey=='TR3' and rshift==0:
                    assert len(ids)==len(selected)==285 and len(set(j[good]))==285
                    missing=set(range(len(a)))-ids
                checks.append(dict(survey=survey,shift_arcmin=rshift,position_angle=angle,n_unique=len(ids),unmatched_subset=len(ids&missing)))
                if survey!='TR3' and not rshift:
                    for m,n,k in selected:
                        p=rows[n]
                        anchors.append(dict(HI=rootname(t1[m]),TR3=int(m not in missing),survey=survey,other=p['name'],ref=p['rec'].strip(),v_other=p['v'],v_err=p['error'],w50=p['width'],sep_arcsec='%.3f'%k,delta_cz='%.3f'%(p['v']-v[m])))
    save(out/'controls.csv',checks)
    save(out/'external.csv',sorted(anchors,key=lambda r:(r['HI'],r['survey'],r['other'])))
    sample=[r for i,r in enumerate(t1) if i in missing and 1000<=v[i]<=12000]
    return sample
