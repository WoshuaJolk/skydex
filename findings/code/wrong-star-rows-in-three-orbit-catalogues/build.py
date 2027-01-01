# How the csv files beside check.py were made (needs the downloaded catalogue files; check.py does not).
# Run from the directory that holds orb6.csv, ax19/, ax20/, ax21/ and viz/. Argument: output directory.
import numpy as np, pandas as pd, re, sys, glob
from sim import q, lst
OUT = sys.argv[1]
def cat(f):
    d = {}
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        x = [y.strip() for y in l.rstrip('\n').split('\t')]
        if x[0].isdigit() and len(x) > 2 and x[1] and x[2]: d[int(x[0])] = (float(x[1]), float(x[2]))
    return d
CAT = {'HIP': cat('ax21/hip.tsv'), 'HD': cat('ax21/hd.tsv')}
def sep(p, r):
    a1, d1, a2, d2 = map(np.radians, (*p, *r))
    return float(np.degrees(2*np.arcsin(np.sqrt(np.sin((d2-d1)/2)**2 + np.cos(d1)*np.cos(d2)*np.sin((a2-a1)/2)**2)))*3600)
def hms(ra, de):
    h, m, s = map(float, ra.split()); p = [abs(float(v)) for v in de.split()]
    return 15*(h+m/60+s/3600), (-1 if de.startswith('-') else 1)*(p[0]+p[1]/60+p[2]/3600)
def tab(f):
    L = [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8') if not l.startswith('#') and l.strip()]
    h = [x.strip() for x in L[0]]; return pd.DataFrame([[x.strip() for x in l] for l in L[3:]], columns=h)
def allnum(recs, name):
    out = []
    for row, key, pos, n, v in recs:
        c = CAT[n].get(v)
        out.append((row, key, n, v, round(pos[0], 5), round(pos[1], 5), '' if c is None else round(c[0], 5), '' if c is None else round(c[1], 5)))
    pd.DataFrame(out, columns=['row', 'key', 'field', 'number', 'ra', 'dec', 'cat_ra', 'cat_dec']).to_csv(f'{OUT}/{name}', index=False, lineterminator='\n')
r = pd.read_csv('orb6.csv', dtype={'hip': str, 'hd': str, 'wds': str, 'grade': str, 'ref': str})
r = r[r.wds.str.match(r'^\d{5}[+-]\d{4}$')].reset_index(drop=True)
m = tab('viz/sb9_main.tsv'); al = tab('viz/sb9_alias.tsv')
spos = {int(t.Seq): hms(t.RAJ2000, t.DEJ2000) for t in m.itertuples() if t.RAJ2000}
orb = [(i, x.wds, (x.ra, x.dec), n, int(v)) for i, x in enumerate(r.itertuples()) for n, v in (('HIP', x.hip), ('HD', x.hd)) if isinstance(v, str) and v.isdigit()]
sb = []
for t in al.itertuples():
    z = re.match(r'(HIP|HD)\s+(\d+)\s*[A-Z]?$', t.Name)
    if z and int(t.Seq) in spos: sb.append((int(t.Seq), int(t.Seq), spos[int(t.Seq)], z[1], int(z[2])))
allnum(orb, 'orb6_numbers.csv'); allnum(sb, 'sb9_numbers.csv')

# the flagged rows. (catalogue, key, disc, kind, field, value in the row, right value)
O = [('00160-4816','TOK808','HIP','1278','1276'), ('00321-1813','B1910','HIP','2757','2527'), ('01246+4310','A3001','HIP','6583','6586'),
 ('02136-5721','HDS296','HD','13096','13906'), ('02514-2139','DON43','HD','17884','17844'), ('02572-2458','BEU4Ca,Cb','HIP','13768','13769'),
 ('03379+0538','YSC27','HIP','16390','16930'), ('04008+0505','A1937AB','HIP','18374','18734'), ('04404+1631','CHR154','HIP','27162','21762'),
 ('04504+1712','CIA64','HIP','22490','22496'), ('04553-0352','RST4257AB','HIP','31375','HD 31375'), ('05229-4219','TOK93Aa,Ab','HIP','15148','25148'),
 ('05330-2415','DAW85','HIP','36745','26003'), ('05365+2556','CHR203','HIP','26322','26332'), ('05565-2631','B94','HD','40207','40247'),
 ('07481-5425','HDS1103','HIP','36068','38068'), ('08128-6359','RST310','HD','69632','69362'), ('08313-0601','BAG49Aa,Ab','HD','41802','HIP 41802'),
 ('11170-5537','FIN181','HIP','5513','55113'), ('11431-3601','I1546','HD','101934','101834'), ('11499+3754','COU1129AB','HIP','57698','57689'),
 ('13539-1440','RST3852','HIP','67580','67850'), ('14305+2505','LSC55','HD','127836','127386'), ('14494-6714','DON680','HD','130041','130042'),
 ('16385+1240','TOK727','HIP','81475','81476'), ('18031-0811','STF2262AB','HD','164761','164764'), ('19216+5223','BU1129','HD','182535','182353'),
 ('20157+4339','A2095AB','HIP','13611','99862'), ('20462+1554','WSI110Aa,Ab','HD','197193','197913'), ('20507-3116','B997','HD','193840','198340'),
 ('20591+0418','STF2737AB','HIP','103579','103569'), ('20591+0418','STF2737Aa,Ab','HIP','103579','103569'), ('22342-1841','HU389','HIP','11406','111406'),
 ('22347-0336','GAA24Aa,Ab','HD','213096','213896'), ('23474-7118','FIN375Aa,Ab','HD','221314','223134')]
S = [(559,'HD','79554','79096'), (2587,'HD','218256','218257'), (2639,'HD','318256','218356'), (2970,'HD','292719','282719'), (3025,'HIP','53927','53937'),
 (3035,'HD','4456','100600'), (3070,'HIP','67756','65756'), (3553,'HD','60552','64273'), (3651,'HD','109951','109551'), (3657,'HIP','84148','84140'),
 (3716,'HD','11507','11057'), (3910,'GCVS','IY Cam','IY Com'), (4041,'HD','103563','10353'), (4043,'HD','117215','17215'), (4044,'HD','117215','17215'),
 (4045,'HD','117215','17215'), (4047,'HD','43377','34377'), (4072,'HD','20011','200011')]
P = [2339, 4023, 4029, 4046, 4047, 4054, 4058, 4060, 4063, 4065, 4066, 4070, 4072]  # SB9 rows with the position off
# Not counted: 171, 326, 679, 1326. They are named 'BD +43 740a' and so on and give the position of that BD star.
# The slip of the position rows and the column fits_in_master (orb6.master, same pair, another orbit) were added afterwards by a second script.
def slip(field, bad, good):
    if good.startswith(('HD ', 'HIP ')): return 'number of the other catalogue in this column'
    if field == 'GCVS': return 'one letter of the name'
    if len(bad) == len(good):
        d = [i for i in range(len(bad)) if bad[i] != good[i]]
        if len(d) == 1: return 'one digit changed'
        if len(d) == 2 and bad[d[0]] == good[d[1]] and bad[d[1]] == good[d[0]]: return 'two digits swapped'
        if sorted(bad) == sorted(good): return 'digits in another order'
        return f'{len(d)} digits differ'
    a, b = sorted((bad, good), key=len)
    if len(b) == len(a)+1 and any(b[:i]+b[i+1:] == a for i in range(len(b))): return 'one digit dropped or added'
    return 'a different number'
ids = sorted({f'{f} {v}' for _,_,f,b,g in O for f, v in ((f, b),)} | {g if g.startswith('H') and ' ' in g else f'{f} {g}' for _,_,f,_,g in O}
             | {f'{f} {v}' for _,f,b,g in S for v in (b, g) if f != 'GCVS'} | {'V* IY Cam', 'V* IY Com', 'HIP 5438', 'HD 6980', 'HIP 5439'} | {f'SBC9 {s}' for s in P+[x[0] for x in S]})
x = q("SELECT i.id,b.main_id,b.ra,b.\"dec\" FROM ident i JOIN basic b ON b.oid=i.oidref WHERE i.id IN (" + lst(ids) + ")")
SIM = {' '.join(t.id.split()): (' '.join(t.main_id.split()), t.ra, t.dec) for t in x.itertuples()}
def where(name):
    """position of HD/HIP/GCVS name: the catalogue itself, else SIMBAD"""
    f, v = name.split(' ', 1)
    if f in CAT and int(v) in CAT[f]: p = CAT[f][int(v)]; src = 'HIP main catalogue' if f == 'HIP' else 'HD catalogue'
    else:
        k = 'V* '+v if f == 'GCVS' else name
        if k not in SIM: return None
        p = SIM[k][1:]; src = 'SIMBAD'
    k = 'V* '+v if f == 'GCVS' else name
    return dict(ra=round(p[0], 5), dec=round(p[1], 5), src=src, obj=SIM.get(k, ('',))[0])
# ORB6 versions held by the Internet Archive
def load(p):
    d = {}
    for l in open(p, encoding='latin-1'):
        if l[:6].isdigit() and l[6] == '.': d.setdefault((l[19:29].strip(), ''.join(l[30:44].split())), []).append({'HD': l[51:57].strip(), 'HIP': l[58:64].strip()})
    return d
V = [(f[8:12]+'-'+f[12:14], load(f)) for f in sorted(glob.glob('ax20/wb_*.txt'))] + [('2027-01', load('ax19/orb/orb6orbits.txt'))]
def history(k, field, bad):
    seq = []
    for v, d in V:
        z = d.get(k)
        seq.append(f'{v}=' + ('absent' if not z else 'same' if any(y[field] == bad for y in z) else 'right'))
    return ' '.join(seq)
rows = []
def add(catname, key, disc, kind, field, value, right, pos, grade, hist):
    w = where(f'{field} {value}') if value else None
    g = None
    if right:
        g = where(right if right.startswith(('HD ', 'HIP ')) else f'{field} {right}')
    rows.append(dict(catalogue=catname, key=key, discoverer=disc, kind=kind, field=field, value_in_row=value, right_value=right,
        slip=slip(field, value, right) if kind == 'number' else '', grade=grade, row_ra=round(pos[0], 5), row_dec=round(pos[1], 5),
        value_object=w['obj'] if w else '', value_ra=w['ra'] if w else '', value_dec=w['dec'] if w else '', value_source=w['src'] if w else '',
        right_object=g['obj'] if g else '', right_ra=g['ra'] if g else '', right_dec=g['dec'] if g else '', right_source=g['src'] if g else '', history=hist))
for wds, disc, field, bad, good in O:
    t = r[(r.wds == wds) & (r.disc.str.split().str.join('') == disc)].iloc[0]
    add('ORB6', wds, disc, 'number', field, bad, good, (t.ra, t.dec), t.grade, history((wds, disc), field, bad))
t = r[(r.wds == '01096-4616') & (r.disc.str.split().str.join('') == 'GAA5')].iloc[0]
add('ORB6', '01096-4616', 'GAA5', 'position', 'HIP', '5438', '', (t.ra, t.dec), t.grade, '')
for s, field, bad, good in S: add('SB9', s, '', 'number', field, bad, good, spos[s], '', '')
def idn(s, f):
    z = [y for y in al[al.Seq == str(s)].Name if y.startswith(f+' ')]
    return z[0].split(' ', 1)[1].strip() if z else ''
for s in P:
    for f in ('HIP', 'HD', 'GCVS'):
        v = idn(s, f)
        if s == 4047 and f == 'HD': v = '34377'   # the HD number in the row is itself wrong (43377)
        if v and where(f'{f} {v.split()[0] if f != "GCVS" else v}'): break
    if f == 'GCVS':
        v = idn(s, f); k = SIM[f'SBC9 {s}']
        rows.append(dict(catalogue='SB9', key=s, discoverer='', kind='position', field=f, value_in_row=v, right_value='', slip='', grade='',
            row_ra=round(spos[s][0], 5), row_dec=round(spos[s][1], 5), value_object=k[0], value_ra=round(k[1], 5), value_dec=round(k[2], 5), value_source='SIMBAD',
            right_object='', right_ra='', right_dec='', right_source='', history=''))
    else: add('SB9', s, '', 'position', f, v.split()[0], '', spos[s], '', '')
pd.DataFrame(rows).to_csv(f'{OUT}/rows.csv', index=False, lineterminator='\n')
print(len(rows))

# WDS position for every ORB6 row (VizieR B/wds mirror)
d = pd.read_csv(f'{OUT}/rows.csv', dtype=str).fillna('')
wl = [l.rstrip('\n').split('\t') for l in open('D:/catalogues/wds/wds.tsv', encoding='utf-8', errors='replace') if not l.startswith('#') and l.strip()]
wd = pd.DataFrame(wl[3:], columns=wl[0])
def wpos(k, pos):
    z = wd[wd.WDS.str.strip() == k]
    c = [hms(a.replace(':', ' '), b.replace(':', ' ')) for a, b in zip(z.RAJ2000, z.DEJ2000) if a.strip()]
    return min(c, key=lambda p: sep(pos, p)) if c else ('', '')
pp = [wpos(t.key, (float(t.row_ra), float(t.row_dec))) if t.catalogue == 'ORB6' else ('', '') for t in d.itertuples()]
d['wds_ra'] = [p[0] if p[0] == '' else round(p[0], 5) for p in pp]; d['wds_dec'] = [p[1] if p[1] == '' else round(p[1], 5) for p in pp]
d.to_csv(f'{OUT}/rows.csv', index=False, lineterminator='\n')

d['dist'] = [sep((float(a.row_ra), float(a.row_dec)), (float(a.value_ra), float(a.value_dec)))/3600 for a in d.itertuples()]
d.assign(x=d.row_dec, y=d.dist.round(4))[['x', 'y', 'catalogue']].to_csv(f'{OUT}/chart.csv', index=False, lineterminator='\n')

# Multiple Star Catalog (VizieR J/ApJS/235/6 copy of December 2023, then the live pages on 2027-01-01)
ms = tab('ax23/msc.tsv'); ms = ms[ms.RAJ2000 != ''].reset_index(drop=True)
out = []
for i, t in enumerate(ms.itertuples()):
    for n in ('HIP', 'HD'):
        v = getattr(t, n)
        if v.isdigit():
            c = CAT[n].get(int(v))
            out.append((i, f'{t.ID}{t.m_ID}', n, int(v), round(float(t.RAJ2000), 5), round(float(t.DEJ2000), 5), '' if c is None else round(c[0], 5), '' if c is None else round(c[1], 5)))
pd.DataFrame(out, columns=['row', 'key', 'field', 'number', 'ra', 'dec', 'cat_ra', 'cat_dec']).to_csv(f'{OUT}/msc_numbers.csv', index=False, lineterminator='\n')
Mr = [('02363+4012','A','HD','16907','16097'), ('05353-0523','C','HIP','26222','26221'), ('05403+1521','B','HD','37588','37603'),
      ('12575+1842','B','HIP','62239','63239'), ('12575+1842','B','HD','110451','112573'), ('13003+3047','A','HIP','62462','63462'),
      ('18352+6342','A','HD','171323','172323'), ('19145+3434','A','HD','18086','180286'), ('19464+3344','F','HIP','97922','97222')]
x = q("SELECT i.id,b.main_id,b.ra,b.\"dec\" FROM ident i JOIN basic b ON b.oid=i.oidref WHERE i.id IN (" + lst([f'{f} {v}' for _,_,f,a,b in Mr for v in (a, b)]) + ")")
SIM.update({' '.join(t.id.split()): (' '.join(t.main_id.split()), t.ra, t.dec) for t in x.itertuples()})
rows = []
for wds, comp, field, bad, good in Mr:
    t = ms[(ms.ID == wds) & (ms.m_ID == comp)].iloc[0]
    live = open(f"ax24/{wds.replace('+', '%2B')}.html", encoding='latin-1').read()
    assert f'value="{bad}"' in live
    add('MSC', wds, comp, 'number', field, bad, good, (float(t.RAJ2000), float(t.DEJ2000)), '', 'live=same')
d2 = pd.read_csv(f'{OUT}/rows.csv', dtype=str).fillna('')
pd.concat([d2, pd.DataFrame(rows).astype(str)]).fillna('').to_csv(f'{OUT}/rows.csv', index=False, lineterminator='\n')
pd.DataFrame([
 ('00516+1247B', 'HD', 9, 'not in the live catalogue on 2027-01-01'), ('05190+3345A', 'HIP', 24710, 'corrected in the live catalogue'),
 ('23072-5041B', 'HIP', 113905, 'the live page shows no component numbers'), ('07487+5339A', 'HD', 233453, 'SIMBAD places this HD number at the row; not a fault'),
 ('10197+1928B', 'HIP', 50324, 'neither the number nor the position could be settled')], columns=['key', 'field', 'number', 'why_not_counted']).to_csv(f'{OUT}/msc_not_counted.csv', index=False, lineterminator='\n')
d = pd.read_csv(f'{OUT}/rows.csv', dtype=str).fillna('')
d['dist'] = [sep((float(a.row_ra), float(a.row_dec)), (float(a.value_ra), float(a.value_dec)))/3600 for a in d.itertuples()]
d.assign(x=d.row_dec, y=d.dist.round(4))[['x', 'y', 'catalogue']].to_csv(f'{OUT}/chart.csv', index=False, lineterminator='\n')
