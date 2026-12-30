import csv
o=[['set','bjd','rv_ms','err_ms']]
for r in csv.DictReader(open('e_radial_velocities.csv')):
    if r['used_primary']=='true': o.append(['teklu',r['bjd'],r['rv_ms'],r['err_ms']])
for l in open('cls.tsv'):
    p=[x.strip() for x in l.split('\t')]
    if len(p)>6 and p[1]=='17230' and p[2] in('j','lick'): o.append(['cls_hires' if p[2]=='j' else 'cls_lick',p[4],p[5],p[6]])
csv.writer(open('speeds.csv','w'),lineterminator='\n').writerows(o)
