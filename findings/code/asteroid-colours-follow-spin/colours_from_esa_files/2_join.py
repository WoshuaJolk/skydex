"""Join band fluxes with the per-transit geometry (Gaia position, RA, Dec, distances, phase angle, G) : transits/ = ESA's SsoObservation, orbit/ = distances and drift computed from Gaia's orbits.
-> data/j/j_<bin>.parquet, one row per transit with both spectra, C1 C2 C3 (magnitudes, larger = redder) and their photon errors, G < 19."""
import duckdb,os,glob
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/data/'; P=T+'orbit/'
os.makedirs(T+'j',exist_ok=True); c=duckdb.connect(); c.execute("set threads=1; set memory_limit='450MB'; set preserve_insertion_order=false; set temp_directory='"+T+"tmp'")
m=1.0857362
for b in range(20):
    o=T+f'j/j_{b:02d}.parquet'
    if os.path.exists(o) or len(glob.glob(T+f'bands/b_{b:02d}_*.parquet'))<3: continue
    c.execute(f"""copy (with t as (select source_id sid,transit_id tid,any_value(epoch) epoch,any_value(ra) ra,any_value("dec") "dec",any_value(x) x,any_value(y) y,any_value(z) z,any_value(g) g,any_value(gr) gr,any_value(ph) ph,any_value(spo) spo,any_value(bp) bpm,any_value(rp) rpm from read_parquet('{T}transits/t_{b:02d}_*.parquet') where g<19 group by 1,2),
      k as (select sid,tid,any_value(rh) rh,any_value(dist) dist from '{P}m_{b:02d}.parquet' group by 1,2), x as (select sid,tid,any_value(ac) ac,any_value(al) al from '{P}x_{b:02d}.parquet' group by 1,2)
      select t.*,k.rh,k.dist,x.ac,x.al,((s.transit_id>>15)&3)::tinyint fov,((s.transit_id>>12)&7)::tinyint "row",s.bp_obs_time tb,s.bp_ac_window_centre acw,s.bp_ac_ce bce,s.rp_ac_ce rce,s.bp_ac_rate brate,s.window_class wc,s.bp_gate bg,s.rp_gate rg,s.bp_nmask,s.rp_nmask,s.bp_ccd_proc_flags bpf,s.rp_ccd_proc_flags rpf,s.bp_ccd_info_flags bif,s.rp_ccd_info_flags rif,
       s.bp,s.rp,s.b0,s.b1,s.b2,s.b3,s.b4,s.r0,s.r1,s.r2,s.r3,s.r4,s.r5,s.bp_cen,s.rp_cen,s.bp_edge,s.rp_edge,s.bp_bg0,s.bp_bg1,s.rp_bg0,s.rp_bg1,s.bp_x0,s.rp_x0,
       ({m}*sqrt((e_bp/bp)**2+(e_rp/rp)**2))::float e1,({m}*sqrt((e_b1**2+e_b2**2)/(b1+b2)**2+(e_b3**2+e_b4**2)/(b3+b4)**2))::float e2,({m}*sqrt((e_r0**2+e_r1**2)/(r0+r1)**2+(e_r3**2+e_r4**2+e_r5**2)/(r3+r4+r5)**2))::float e3,
       (-2.5*log10(bp/rp))::float c1,(-2.5*log10((b1+b2)/(b3+b4)))::float c2,(-2.5*log10((r0+r1)/(r3+r4+r5)))::float c3
      from read_parquet('{T}bands/b_{b:02d}_*.parquet') s join t on t.sid=s.source_id and t.tid=s.transit_id left join k on k.sid=t.sid and k.tid=t.tid left join x on x.sid=t.sid and x.tid=t.tid
      where not isnan(bp+rp+b1+b2+b3+b4+r0+r1+r3+r4+r5) and bp>0 and rp>0 and b1+b2>0 and b3+b4>0 and r0+r1>0 and r3+r4+r5>0 order by t.sid,t.epoch) to '{o}' (format parquet,compression zstd)""")
    print(b,c.execute(f"select count(*),count(distinct sid),count(rh),count(ac),median(tb-epoch)*86400,min(tb-epoch)*86400,max(tb-epoch)*86400 from '{o}'").fetchone(),flush=True)
