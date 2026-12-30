"""Fetch public survey files in the current directory. Use a clean folder."""
from urllib.request import urlopen
from pathlib import Path
import time,zipfile,io
location='ra=243.870731&dec=-54.661153'
root='https://mast.stsci.edu/tesscut/api/v0.1/'
if __name__=='__main__':
    for sector in [12,39,66,93,102,103,65]:
        dest=Path(f's{sector}.zip')
        if dest.exists():continue
        for i in range(3):
            try:
                url=root+'astrocut?'+location+f'&sector={sector}&x=21&y=21'
                b=urlopen(url,timeout=360).read()
                with zipfile.ZipFile(io.BytesIO(b)) as z:
                    print(sector,len(b),z.namelist()[:2],flush=True)
                    assert z.testzip() is None
                dest.write_bytes(b)
                break
            except Exception as e:
                print(sector,str(e)[:150],flush=True)
                if i==2:raise
                time.sleep(3)

    files=[
        ('EPOCH_PHOTOMETRY.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931796001411431808&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('EPOCH_PARAMETERS_RVS_SINGLE.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID=5931796001411431808&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('g5931796001411431552.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931796001411431552&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('g5931795996986100096.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931795996986100096&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('g5931796001411444736.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931796001411444736&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('g5931796001411449216.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931796001411449216&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('g5931795245497169280.zip', 'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=5931795245497169280&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true'),
        ('asas.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931796001411431808/lc?format=csv'),
        ('as5931795142417910272.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795142417910272/lc?format=csv'),
        ('as5931795108058183424.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795108058183424/lc?format=csv'),
        ('as5931795073698435200.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795073698435200/lc?format=csv'),
        ('as5931790057175758464.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931790057175758464/lc?format=csv'),
        ('as5931795314216643968.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795314216643968/lc?format=csv'),
        ('as5931795996986100096.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795996986100096/lc?format=csv'),
        ('as5931796001411444736.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931796001411444736/lc?format=csv'),
        ('as5931796001411449216.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931796001411449216/lc?format=csv'),
        ('as5931795245497169280.csv', 'https://asassn-v3.ifa.hawaii.edu/v3/r/59a069d24cd114b7/stars/Gaia%20DR4%205931795245497169280/lc?format=csv'),
    ]
    for name,url in files:
        dest=Path(name)
        if dest.exists():continue
        data=urlopen(url,timeout=180).read()
        if name.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                assert z.testzip() is None
        else:
            assert b'image_num' in data and b'flux_err' in data
        dest.write_bytes(data)
        print(name,len(data),flush=True)
