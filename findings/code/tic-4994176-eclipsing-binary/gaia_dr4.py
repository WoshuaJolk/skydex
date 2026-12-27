"""Check the Gaia DR4 cross-identifications and eclipsing-binary table."""

from concurrent.futures import ThreadPoolExecutor
import json
from urllib.request import urlopen
import duckdb

from fetch import DATA

BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
SOURCES = (795543945991624448, 798595709235520640)
PARTITION = "data/region=112/sector_001"


def local_table(group, name):
    path = DATA / f"{name}_112_001_001.parquet"
    if not path.exists():
        with urlopen(f"{BASE}{group}/{name}/{PARTITION}/{path.name}", timeout=45) as response:
            contents = response.read()
        if not contents.startswith(b"PAR1") or not contents.endswith(b"PAR1"):
            raise RuntimeError(f"{name} did not return a Parquet file")
        path.write_bytes(contents)
    return path.as_posix()


def main():
    with ThreadPoolExecutor(max_workers=2) as pool:
        one = pool.submit(local_table, "Cross_match", "Dr3Neighbourhood")
        two = pool.submit(local_table, "Variability", "VariEclipsingBinary")
        neighbourhood, binary = one.result(), two.result()
    query = duckdb.connect().execute
    print("Gaia DR4 EB rows in region 112:", query("SELECT COUNT(*) FROM read_parquet(?)",
                                                [binary]).fetchone()[0])
    matches = query("""
        SELECT source_id, dr3_source_id, probable_match
        FROM read_parquet(?) WHERE dr3_source_id IN (?,?)
        ORDER BY dr3_source_id, probable_match DESC
    """, [neighbourhood, *SOURCES]).fetchall()
    if {old for _, old, probable in matches if probable} != set(SOURCES):
        raise RuntimeError("Incomplete cross-identification for the two follow-up candidates")
    records = []
    for new, old, probable in matches:
        results = query("""
            SELECT source_id, frequency, global_ranking
            FROM read_parquet(?) WHERE source_id=?
        """, [binary, new]).fetchall()
        records.append(dict(gaia_dr3=old, gaia_dr4=new, probable_match=probable,
                            eclipsing_binary_rows=results))
        print(old, new, "probable match:", probable, "DR4 eclipsing-binary rows:", len(results))
    (DATA / "gaia-dr4-crosscheck.json").write_text(json.dumps(records, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
