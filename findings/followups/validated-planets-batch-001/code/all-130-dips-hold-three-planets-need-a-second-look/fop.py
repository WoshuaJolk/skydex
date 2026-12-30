from load import cat; import csv
C=cat(); print(len(C),'planets',len({r['gaia'] for r in C}),'stars; no gaia',[r['object_name'] for r in C if not r['gaia']],'no tic',[r['object_name'] for r in C if not r['tic']])
L=[('TOI',r['TIC ID'],r['TOI'],float(r['Period (days)'] or 0),r['TFOPWG Disposition'],r['TESS Disposition'],r['Comments'],r['Imaging Observations'],r['Spectroscopy Observations'],r['Time Series Observations'],r['Planet Name']) for r in csv.DictReader(open('toi.csv'))]
K=list(csv.DictReader(open('ctoi.csv'))); print([k for k in K[0]][-14:])
n=0
for c in C:
    p=float(c['period_days'])
    for t in L:
        if t[1]==c['tic']: print(c['object_name'],'P%.3f R%.2f'%(p,float(c['radius_earth'])),'|',t[2],'P%.3f'%t[3],'TFOP',t[4],'| TESS',t[5],'| im',t[7],'sp',t[8],'ts',t[9],'|',t[6][:230])
    for t in K:
        if t['TIC ID']==c['tic'] and (t['User Disposition'] not in('PC','') or t['TFOPWG Disposition'] not in('','PC')): print('   CTOI',c['object_name'],t['CTOI'],t['Period (days)'],t['User Disposition'],t['TFOPWG Disposition'],t.get('Notes','')[:200])
