import json
for f,em,n in(('all_cf_n',.45,'p_entry'),('drop_cf_u',.45,'p_drop'),('own_cf_u',.95,'p_own')):
    Z=sorted(r for r in json.load(open('mass_%s.json'%f)) if r[1]==em); b=min(r[2] for r in Z); open(n+'.csv','w').write('mass,worse\n'+''.join('%g,%.2f\n'%(r[0],r[2]-b) for r in Z if r[2]-b<15))
