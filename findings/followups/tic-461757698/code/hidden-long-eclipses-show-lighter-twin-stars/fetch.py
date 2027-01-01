"""Download the public inputs into ./data: TESScut 15x15 pixel cutouts (MAST) and Gaia DR4 rows (ESA)."""
import glob, io, json, os, time, urllib.parse, urllib.request, zipfile

RA, DEC, GAIA = 231.79488, -47.588349, 5998833190887565952
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def get(url, data=None, tries=6):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=120).read()
        except Exception as exc:  # archives time out now and then
            last = exc
            time.sleep(3 * (k + 1))
    raise last


def tap(query, out):
    """Gaia archive through the asynchronous queue."""
    if os.path.exists(out):
        return
    base = "https://gea.esac.esa.int/tap-server/tap/async"
    form = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=query)
    for _ in range(6):
        try:
            with urllib.request.urlopen(base, data=urllib.parse.urlencode(form).encode(), timeout=60) as r:
                job = r.geturl()
            break
        except Exception:
            time.sleep(4)
    while get(job + "/phase").decode().strip() not in ("COMPLETED", "ERROR", "ABORTED"):
        time.sleep(2)
    open(out, "wb").write(get(job + "/results/result"))


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    api = "https://mast.stsci.edu/tesscut/api/v0.1/"
    sectors = [int(r["sector"]) for r in json.loads(get(f"{api}sector?ra={RA}&dec={DEC}"))["results"]]
    for s in sectors:
        d = os.path.join(DATA, f"s{s}")
        if not glob.glob(d + "/*.fits"):
            z = get(f"{api}astrocut?ra={RA}&dec={DEC}&y=15&x=15&sector={s}")
            zipfile.ZipFile(io.BytesIO(z)).extractall(d)
        print("sector", s, [os.path.basename(f) for f in glob.glob(d + "/*.fits")])
    tap(f"SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE 1=CONTAINS("
        f"POINT(ra,dec),CIRCLE({RA},{DEC},{160/3600}))", os.path.join(DATA, "neighbours.csv"))
    tap("SELECT source_id,parallax,parallax_error,tentative_parallax_bias,ruwe,phot_g_mean_mag,bp_rp "
        f"FROM gaiadr4.gaia_source WHERE source_id={GAIA}", os.path.join(DATA, "target.csv"))
    tap("SELECT source_id,teff_gspphot,teff_gspphot_lower,teff_gspphot_upper,azero_gspphot,ebpminrp_gspphot,distance_gspphot "
        f"FROM gaiadr4.ap_xp WHERE source_id={GAIA}", os.path.join(DATA, "xp.csv"))
