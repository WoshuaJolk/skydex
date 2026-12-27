"""Counts the entries from ESA's public files, one sky region at a time, and writes missing_<region>.csv.

An entry: a group of all_source_astrometry records that share one astrometric_duplicate_source_id, in which
  - the preferred record (source_id = astrometric_duplicate_source_id) has quality_flag 0 and in_gaia_source false, and
  - another record has quality_flag 8 (duplicate, not preferred, and nothing else wrong) and a calibrated G.
No member of any such group is in gaia_source.  The whole sky is 2,817 astrometry and 3,409 photometry files; read them slowly, one connection.

uv run --with duckdb,pandas python count_from_files.py [REGION ...]     (example: count_from_files.py 8211)
Region names start with one of 0-9, A, B (capitals)."""
import sys,re,urllib.request,duckdb
B='https://cdn.gea.esac.esa.int/Gaia/gdr4/All-source/'
def files(table):
    o={}
    for l in urllib.request.urlopen(urllib.request.Request(B+table+'/_MD5SUM.txt',headers={'User-Agent':'generic-astro-client/1.0'})).read().decode().splitlines():
        m=re.search(r'region=([0-9A-F]+)/\S+\.parquet',l)
        if m: o.setdefault(m[1],[]).append(B+table+'/'+l.split()[-1].lstrip('./'))
    return o
A,P=files('AllSourceAstrometry'),files('AllSourcePhotometry'); con=duckdb.connect(); con.sql("SET threads=1; SET memory_limit='1GB'"); total=0
for r in sys.argv[1:] or sorted(A):
    con.sql(f"""create or replace temp table a as select source_id s,astrometric_duplicate_source_id d,quality_flag q,in_gaia_source m,ra,dec from read_parquet({A[r]}) where duplicated_source""")
    con.sql("create or replace temp table w as select * from a where s=d and q=0 and not coalesce(m,false)")
    con.sql("create or replace temp table l as select a.s,a.d from a join w on a.d=w.s where a.s<>a.d and a.q=8")
    con.sql(f"create or replace temp table p as select source_id,phot_g_mean_mag g from read_parquet({P[r]}) where phot_g_mean_mag is not null and source_id in (select s from l)")
    con.execute("create or replace temp table x as select l.d position_record,arg_min(l.s,p.g) brightness_record,any_value(w.ra) ra_deg,any_value(w.dec) dec_deg,min(p.g) G from l join p on p.source_id=l.s join w on w.s=l.d group by 1 order by 1"); n,n17=con.execute("select count(*),count(*) filter (G<17) from x").fetchone(); total+=n17
    con.execute(f"copy x to 'missing_{r}.csv' (header)"); print(r,'entries',n,'brighter than G 17:',n17,flush=True)
print('brighter than G 17 in all:',total)
