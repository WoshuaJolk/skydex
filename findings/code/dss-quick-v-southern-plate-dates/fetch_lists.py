"""Download the four public lists that the comparison uses (about 7 MB). Read for this entry on 2026-12-28."""
import os, urllib.parse, urllib.request
from plates import DATA

Q = "SELECT wfpdbid, raj2000, dej2000, epoch, object, exptime, observer FROM wfpdb.main WHERE instr_id='PAL122V' ORDER BY wfpdbid"
URLS = {
    "SurveyPlateListLatest.csv": "https://outerspace.stsci.edu/download/attachments/176435492/SurveyPlateListLatest.csv",
    "SurveyPlateList.txt": "https://gsss.stsci.edu/SkySurveys/SurveyPlateList.txt",
    "ukst_catalogue.lis": "https://www.roe.ac.uk/ifa/wfau/ukstu/ukst_catalogue.lis",
    "wfpdb_quick_v.csv": "https://dc.g-vo.org/tap/sync?" + urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=5000, QUERY=Q)),
}
os.makedirs(DATA, exist_ok=True)
for name, url in URLS.items():
    f = os.path.join(DATA, name)
    if not os.path.exists(f):
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "plate-date-check"}), timeout=180) as r:
            open(f, "wb").write(r.read())
    print(name, os.path.getsize(f), "bytes")
