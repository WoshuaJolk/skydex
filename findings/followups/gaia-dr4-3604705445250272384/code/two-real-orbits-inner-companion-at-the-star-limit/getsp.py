"""Raw Gaia spectra of every visit."""
import sys,os,requests,io,zipfile
from concurrent.futures import ThreadPoolExecutor
N={'m1':'3187115498866675456','m2':'6663600360560306560','m3':'2879455480942629248','lp':'3604705445250272384','t1':'5871764831114179968','t2':'748099813094288896','c':'5136025521527939072','h1':'3557553645007308800','h2':'3200647944384063616','h3':'5110226962947876096','h4':'1523197786317099008'}
def get(n):
    os.makedirs('sp_'+n,exist_ok=True);r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_SPECTRUM_RVS',ID='Gaia DR4 '+N[n]),timeout=100)
    if r.content[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(r.content));[open(f'sp_{n}/'+f.split('/')[-1],'wb').write(z.read(f)) for f in z.namelist()];return n,len(z.namelist())
    return n,r.status_code,r.content[:200]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as t:
        for x in t.map(get,sys.argv[1:] or N):print(x)
