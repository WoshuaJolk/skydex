"""Materialize CSV sections from the supplied text tables and run the offline tests."""
from pathlib import Path
import shutil,sys,os,json,subprocess
root=Path(__file__).resolve().parent
target='s084'
def materialize(path):
    path.mkdir(exist_ok=True,parents=True)
    for f in root.rglob('*'):
        if f.is_file() and f.suffix in ['.py','.csv','.cpp','.md','.txt'] and f.name!='replay.py':
            p=path/f.relative_to(root);p.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(f,p)
    for name in sorted(root.glob('sections-*.json')):
        for rel,table in json.loads(name.read_bytes()).items():
            out=(path/rel).resolve()
            if not out.is_relative_to(path) or out.suffix!='.csv':raise ValueError(rel)
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_text(table,encoding='utf8')
if __name__=='__main__':
    os.environ['OPENBLAS_NUM_THREADS']='1'
    directory=Path('audit-'+target).resolve()
    if directory.is_relative_to(root):raise SystemExit('Run from a working directory outside the code folder')
    materialize(directory)
    print('Working copy',directory,flush=True)
    if 'prepare' not in sys.argv:
        tests=['verify','omega_verify']+(['wfi_forecast','wfi_verify'] if target=='s084' else ['catalog'])
        for name in tests:
            subprocess.run([sys.executable,'-B',name+'.py'],cwd=directory,check=True)
