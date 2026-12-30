import sys,requests,io,zipfile
for n,i in(('one','4523288483311597056'),('two','4248854126236360448'),('three','6557083934663290752')):
    import os;os.makedirs('sp_'+n,exist_ok=True)
    r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_SPECTRUM_RVS',ID='Gaia DR4 '+i),timeout=100)
    print(n,r.status_code,len(r.content),r.content[:2])
    if r.content[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(r.content))
        for f in z.namelist():open(f'sp_{n}/'+f.split('/')[-1],'wb').write(z.read(f))
    else:open(f'sp_{n}/all.csv','wb').write(r.content)
