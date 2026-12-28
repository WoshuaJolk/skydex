"""Retrieve only the ordinary public archives listed in archive.csv. No credentials needed."""
import csv,hashlib,urllib.request,urllib.parse
from pathlib import Path
here=Path(__file__).resolve().parent
dest=here/'cache';dest.mkdir(exist_ok=True)
hosts={'astroarchive.noirlab.edu','gea.esac.esa.int','irsa.ipac.caltech.edu','alasky.cds.unistra.fr'}
for entry in csv.DictReader(open(here/'archive.csv')):
 name=entry['local_name'];url=entry['url'];parsed=urllib.parse.urlparse(url)
 if not (parsed.scheme=='https' and parsed.hostname in hosts and Path(name).name==name and name.endswith(('.fits','.csv'))):raise ValueError(name)
 target=dest/name
 if target.exists():continue
 print('Retrieving',name,flush=True)
 with urllib.request.urlopen(url,timeout=180) as f:raw=f.read(12_000_000)
 if name.endswith('.fits') and not raw.startswith((b'SIMPLE',b'\x1f\x8b')):raise ValueError(name)
 if name.endswith('.csv') and not raw.startswith(b'ra,dec,pmra'):raise ValueError(name)
 if hashlib.sha256(raw).hexdigest()!=entry['sha256']:print('Archive bytes differ from original receipt. Check metadata before reuse.',name)
 target.write_bytes(raw)
