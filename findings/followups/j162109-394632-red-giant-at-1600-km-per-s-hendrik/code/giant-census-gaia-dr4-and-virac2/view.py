"""Run with INPUT.csv OUTPUT.html to make a self-contained comparison table."""

import csv
import sys
from html import escape as e
from pathlib import Path

with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
    data = list(csv.DictReader(f))
data.sort(key=lambda r: "J162109" not in r["Object"].upper())
n = len(data)


def high(r):
    return r["Earlier_above_1000"].lower().strip() == "yes"


def fmt(s):
    if not s:
        return "—"
    try:
        x = float(s)
    except ValueError:
        return e(s)
    y = f"{x:,.2f}".rstrip("0").rstrip(".")
    return (("+" if s.startswith("+") else "") + y).replace("-", "−")


page = (
    """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>J162109 · High-velocity giant candidates and comparison stars</title><style>
*{box-sizing:border-box}body{margin:0;background:#f5f7f9;color:#193045;font:15px/1.45 system-ui,sans-serif}
main{max-width:1500px;margin:auto;padding:30px 3vw 45px}header{border-top:4px solid #10786c;padding:18px 0 12px}
label,header b,th{font-weight:700;color:#18655e;font-size:12px;letter-spacing:.07em;text-transform:uppercase}
h1{font:normal clamp(34px,4vw,52px)/1.1 Georgia,serif;letter-spacing:-.035em;margin:11px 0 8px}
p{margin:7px 0;max-width:1000px}details summary,a{color:#00695f;cursor:pointer}details summary{font-size:13px;font-weight:620}
nav{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0}button,input,select{max-width:100%;border:1px solid #c2d1d9;border-radius:5px;padding:9px 12px;font:inherit;font-size:14px;color:inherit;background:white}input{flex:1 0 190px}button{cursor:pointer;font-weight:620}button[aria-pressed=true]{background:#154e56;color:white;border-color:#154e56}output{margin-left:auto;font-size:14px}
table{width:100%;border-collapse:separate;border-spacing:0;table-layout:fixed;background:white;font-size:14px;box-shadow:0 1px 4px #18304212}
th{text-align:left;background:#dfecea;position:sticky;top:0;z-index:1}td,th{overflow-wrap:anywhere;vertical-align:top;padding:14px 13px;border-bottom:1px solid #dce5eb}
tr:first-child.ref{background:#e5f5ee}tr:hover{background:#f0f7fc}small{display:block;color:#536a7b;font-size:13px;margin-top:5px}td strong{font-size:15px}
.num{text-align:right;font-variant-numeric:tabular-nums}.num b{font-size:16px;color:#08645c}
th:first-child{width:21%}th:nth-child(2){width:21%}th.num{width:10.5%}th:nth-child(5){width:15%}
td details{margin-top:7px}dl{margin:7px 0 0}dt{font-size:12px;color:#607383;margin-top:4px}dd{margin:0;font-size:13px;font-variant-numeric:tabular-nums}
aside{padding:20px;background:white}footer{font-size:13px;color:#496278;margin-top:16px}[hidden]{display:none!important}
@media(max-width:920px){main{padding:18px 12px}thead{display:none}table,tbody{display:block}tr{display:grid;grid-template-columns:1fr 1fr;gap:9px 14px;padding:16px;border-bottom:2px solid #c9d9dd}td{grid-column:1 / -1;padding:0;border:0}td.num{grid-column:auto;text-align:left;order:0}td.num:before{content:attr(data-label);display:block;font-size:12px;color:#456475}td.num{background:#f3f7fa;padding:8px}td:nth-child(5){color:#165d5b;font-weight:600}nav button,nav select,nav input{font-size:13px}}
@media print{nav{display:none}tr{break-inside:avoid}th{position:static}body{background:white}}
</style></head><body><main><header><b>Stellar kinematics &nbsp; / &nbsp; 1 January 2027 &nbsp; / &nbsp; Skydex follow-up</b>
<h1>High-velocity giant candidates and comparison stars</h1>
<p><strong>J162109 and @N@ comparisons.</strong> Its spectrum measures motion along our line of sight. A transverse speed depends on the adopted distance. Compare values within the same type of measurement.</p>
<details><summary>Reading the table</summary>
<p>Speeds are in km/s. Positive radial velocities indicate recession from the Sun. Galactic totals combine three components. Local speeds refer to the Galactic nucleus. The 1,000 km/s cut identifies earlier claims for review. For the four Paine &amp; Darling stars, reported nuclear speeds are approximate. It does not determine whether a star can escape.</p>
<p>Expand the object details for original identifiers, data sources and additional measurements. An empty value means unavailable or inapplicable. A nearby source is only a positional comparison unless a counterpart is explicitly adopted. The omission ranges test the effect of dropping one observing year at a time. They measure sensitivity to sampling.</p>
<p>For Luna 2024 the adjusted fit allows for brightness and image blur at the paper’s distance. Those terms can also absorb real motion. The paper’s original Gaia DR3 ID is retained for reference. Nearby DR4 sources are listed separately from adopted counterparts. For Fu et al., the reported velocity is the published median. Its updated value is a point estimate from corrected parallax. The cool giant cut uses temperature ≤5,500 K and log g ≤3.</p><p>The comparison set includes proposed giants and other high-speed objects. It cannot establish how common such stars are. Gaia DR4 invalidates single-star radial velocities beyond ±1,000 km/s. See <a href="https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_rvs.html">ESA’s velocity flags</a>.</p></details></header>
<nav hidden><button id="all" aria-pressed="true">All @ALL@</button><button id="high" aria-pressed="false">Earlier &gt;1,000 · @HIGH@</button>
<input id="search" type="search" placeholder="Find an object, ID or measurement" aria-label="Search table"><select id="study" aria-label="Filter study"><option value="">All studies</option>""".replace(
        "@ALL@", str(n)
    )
    .replace("@N@", str(n - 1))
    .replace("@HIGH@", str(sum(map(high, data))))
)
page += "".join(
    "<option>" + e(study) + "</option>" for study in sorted({r["Study"] for r in data})
)
page += """</select><button id="reset">Reset</button><output aria-live="polite"></output></nav>
<table aria-label="Velocity comparisons"><thead><tr><th>Object / study</th><th>Measure / basis</th><th class="num">Reported<br>km/s</th><th class="num">Updated<br>km/s</th><th>Gaia DR4</th><th>Assessment</th></tr></thead><tbody>"""
mainkeys = {
    "Object",
    "Study",
    "Measure",
    "Reported_kms",
    "Updated_kms",
    "Basis",
    "DR4_status",
    "Assessment",
    "Earlier_above_1000",
}


def extra(k, v):
    if k in ("Source", "Update_source") and v.startswith(("http://", "https://")):
        return (
            "<dt>"
            + k.replace("_", " ")
            + '</dt><dd><a href="'
            + e(v)
            + '" rel="noopener" target="_blank">Open source ↗</a></dd>'
        )
    label = k.replace("_kms", " (km/s)").replace("_", " ")
    return "<dt>" + e(label) + "</dt><dd>" + e(v) + "</dd>"


rows = []
for r in data:
    d = "".join(extra(k, v) for k, v in r.items() if v and k not in mainkeys)
    span = (
        f"<small>Omit a year<br>{fmt(r['Omit_min_kms'])}–{fmt(r['Omit_max_kms'])}</small>"
        if r["Omit_min_kms"]
        else ""
    )

    def sign(v, measure=r["Measure"]):
        return ("+" if v and measure == "Radial" and float(v) > 0 else "") + fmt(v)

    ref = "ref" if "J162109" in r["Object"].upper() else ""
    x = {k: e(v or "—") for k, v in r.items()}
    rows.append(f"""<tr class="{ref}" data-high="{int(high(r))}" data-study="{x["Study"]}"><td><strong>{x["Object"]}</strong><small>{x["Study"]}</small>
    <details><summary>IDs &amp; details</summary><dl>{d}</dl></details></td>
    <td>{x["Measure"]}<small>{x["Basis"]}</small></td>
    <td class="num" data-label="Reported km/s">{sign(r["Reported_kms"])}</td>
    <td class="num" data-label="Updated km/s"><b>{sign(r["Updated_kms"])}</b>{span}</td>
    <td>{x["DR4_status"]}</td><td>{x["Assessment"]}</td></tr>""")
page += (
    "".join(rows)
    + """</tbody></table><aside hidden>No matches. Clear a filter or reset the table.</aside>
<footer>Data from the linked studies, ESA Gaia and DPAC, SDSS, HST and ESO VVV/VVVX via VIRAC2. Selected values adapted from <a href="https://doi.org/10.1093/mnras/stae128">Luna et al. 2024</a> under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</footer>
</main><script>
const el=s=>document.querySelector(s),rows=[...document.querySelectorAll('tbody tr')],normalize=s=>s.toLowerCase().replaceAll('−','-').replaceAll(',',''),text=rows.map(r=>normalize(r.textContent)),study=el('#study'),q=el('#search');let cut=false;
function show(){let total=0;let term=normalize(q.value.trim());rows.forEach((r,i)=>{r.hidden=(cut&&r.dataset.high!=='1')||(study.value&&study.value!==r.dataset.study)||!text[i].includes(term);if(!r.hidden)total++});el('output').textContent=total+(total===1?' entry':' entries');el('aside').hidden=total>0;el('#all').setAttribute('aria-pressed',String(!cut));el('#high').setAttribute('aria-pressed',String(cut))}
function reset(flag){cut=flag;q.value='';study.value='';show()}
el('#reset').onclick=el('#all').onclick=()=>reset(false);el('#high').onclick=()=>reset(true);q.oninput=study.onchange=show;show();el('nav').hidden=false;
</script></body></html>"""
)
Path(sys.argv[2]).write_text(page, encoding="utf-8")
