# one table of all speeds with line width and calcium index: rows inst,bjd,rv,err,fwhm,S (m/s)
import csv,json,numpy as np
def build():
    d={}
    for p in json.load(open('d.json'))['parameters']:
        for k in p:
            if k.endswith('Values') and k!='minMaxValues': d[p['variableName'] if k not in('errorValues','minValues') else p['variableName']+'_err']=p[k]
    o=[]
    for i,e in enumerate(d['source_product_file_ext']):
        if e=='POSTDRS_A': o.append([('H03' if d['rjd'][i]<57177 else 'H15'),d['rjd'][i]+2400000,d['rv'][i],d['rv_err'][i],d['ccf_fwhm'][i],d['ccf_bispan'][i],d['spectro_smw'][i]])
    for r in csv.DictReader(open('ca.csv')):
        if r['inst']!='CORALIE': continue
        t=float(r['bjd']); o.append([('C98' if t<2454272 else 'C07' if t<2456975 else 'C14'),t,1e3*float(r['rv']),1e3*float(r['err']),1e3*float(r['fwhm']),1e3*float(r['bis']),1.04283*float(r['S'])+.03077])
    seen=set()
    for l in open('viz.tsv'):
        p=[x.strip() for x in l.rstrip('\n').split('\t')]
        if p[0]=='HIP39330' and p[1].startswith('COR') and p[2] not in seen: seen.add(p[2]); o.append([p[1],float(p[2]),float(p[3]),float(p[4]),1e3*float(p[5]),1e3*float(p[6]),np.nan])
    return sorted(o,key=lambda r:r[1])
if __name__=='__main__':
    o=build(); w=csv.writer(open('all.csv','w'),lineterminator='\n'); w.writerow('inst,bjd,rv_ms,err_ms,fwhm_ms,bis_ms,S'.split(',')); w.writerows([[r[0]]+[round(x,5) for x in r[1:]] for r in o])
    import collections; print(len(o),collections.Counter(r[0] for r in o))
