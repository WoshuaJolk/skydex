import csv,json
o=[['set','bjd','rv_ms','err_ms']]
for r in csv.DictReader(open('e_radial_velocities.csv')): o.append(['entry',r['bjd'],r['rv_ms'],r['err_ms']])
d={}
for p in json.load(open('d_BD-123458.json'))['parameters']:
    for k in p:
        if k.endswith('Values') and k!='minMaxValues': d[p['variableName'] if k not in('errorValues','minValues') else p['variableName']+'_err']=p[k]
for i,e in enumerate(d['source_product_file_ext']):
    if e=='POSTDRS_A': n=d['rjd'][i]>57177; o.append(['dace',d['rjd'][i]+2400000,round(d['rv'][i]-82500-(8 if n else 0),3),round((d['rv_err'][i]**2+(64 if n else 0))**.5,3)])
csv.writer(open('speeds.csv','w'),lineterminator='\n').writerows(o)
