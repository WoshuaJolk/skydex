import csv,glob,re
def cat():
    o=[]
    for f in sorted(glob.glob('c_*.csv')):
        for r in csv.DictReader(open(f)):
            r['batch']=f[2:-4]; m=re.search(r'Gaia DR4 (\d+)',r['identifiers']); r['gaia']=m[1] if m else ''; m=re.search(r'TIC (\d+)(?![\d.]*\.\d)',r['identifiers']); r['tic']=m[1] if m else ''; o.append(r)
    return o
