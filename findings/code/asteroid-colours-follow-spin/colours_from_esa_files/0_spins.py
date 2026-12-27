"""One table of clocks: DAMIT (one model per asteroid, chosen before any test: best quality flag, then newest, then lowest id), DR4 spins, IAU rotation of moons. -> data/spins.parquet
grp A = DAMIT model with at least one reference that is not a Gaia-only paper; B = other DAMIT; D = DR4 spin only; M = moon or dwarf planet (IAU)."""
import duckdb,numpy as np,os,re,glob
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; Q=T+'data/damit'
c=duckdb.connect(); c.execute("set threads=1; set memory_limit='600MB'")
c.execute(f"create table s as select source_id sid,any_value(number_mp) num,any_value(denomination) nm,any_value(type) type,any_value(spin_period) p,any_value(spin_period_error) pe,any_value(pole_long) l,any_value(pole_lat) b,any_value(phi0) phi0,any_value(ref_epoch_phot) ref,any_value(ba_ratio) ba,any_value(ca_ratio) ca,any_value(phot_inversion_flags) flg,any_value(phot_inv_sol_residuals) res from '{T}data/ssos/*.parquet' group by 1")
print(c.execute("select min(p),median(p),max(p),median(pe),median(pe/p),min(l),max(l),min(b),max(b),min(ref),max(ref),count(p) from s").fetchall())
print(c.execute("select flg,count(*),count(p) from s group by 1 order by 2 desc limit 12").fetchall())
for t in ('asteroids','asteroid_models','references','asteroid_models_references'): c.execute(f"create table d_{t} as select * from read_csv('{Q}/{t}.csv',header=true,all_varchar=true)")
print(c.execute("select r.bibcode,r.author_short,r.year,left(r.title,110),count(*) n from d_asteroid_models_references x join d_references r on r.id=x.reference_id group by all order by n desc limit 30").fetchall())
c.execute("""create table gaia_only as select x.asteroid_model_id mid, bool_and(regexp_matches(lower(r.title),'gaia')) g, string_agg(r.author_short||' '||r.year,'; ') refs from d_asteroid_models_references x join d_references r on r.id=x.reference_id group by 1""")
c.execute("""create table dm as select *,row_number() over (partition by num order by qf desc,created desc,mid) k from (select a.number::bigint num,a.name,m.id::int mid,m.lambda::double lam,m.beta::double bet,m.period::double p,coalesce(try_cast(m.yorp as double),0) yorp,m.jd0::double jd0,m.phi0::double phi0,coalesce(try_cast(m.quality_flag as double),0) qf,m.created,g.g gaia,g.refs from d_asteroid_models m join d_asteroids a on a.id=m.asteroid_id left join gaia_only g on g.mid=m.id where a.number is not null and m.period is not null)""")
print(c.execute("select gaia,count(*),count(distinct num) from dm group by 1").fetchall())
c.execute(f"""create table o as select s.sid,s.num,s.nm,case when coalesce(d.gaia,false) then 'B' else 'A' end grp,d.lam,d.bet,d.p,d.jd0,d.phi0,d.qf,d.refs,s.p pdr4,s.pe pe,s.ba,s.ca,s.flg from s join dm d on d.num=s.num and d.k=1 where s.num>0 and s.type=3
 union all select s.sid,s.num,s.nm,'D',s.l,s.b,s.p,2455197.5+s.ref,s.phi0,null,'Gaia DR4',s.p,s.pe,s.ba,s.ca,s.flg from s where s.p is not null and s.type=3 and s.num not in (select num from dm)""")
print(c.execute("select grp,count(*),median(p),median(abs(p/pdr4-1)) filter(abs(p/pdr4-1)<0.01),avg((abs(p/pdr4-1)<0.001)::int) filter(pdr4 is not null),median(pe/p) from o group by 1").fetchall())
c.execute(f"copy o to '{T}data/spins.parquet' (format parquet)")
