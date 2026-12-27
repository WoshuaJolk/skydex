# Runs queries on the public Gaia archive, a few at a time. Each result is saved as a CSV file.
import concurrent.futures as cf
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://gea.esac.esa.int/tap-server/tap/async"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def submit(q):
    d = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=q)).encode()
    for k in range(12):
        try:
            return opener.open(BASE, d, timeout=60).headers["Location"]
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303):
                return e.headers["Location"]
        except Exception:
            pass
        time.sleep(3 + 2 * k)
    raise RuntimeError("the archive did not accept the query")


def run(name, q, limit=600):
    t = time.time()
    u = submit(q)
    p = "?"
    while time.time() - t < limit:
        try:
            p = urllib.request.urlopen(u + "/phase", timeout=30).read().decode().strip()
        except Exception:
            p = "?"
        if p in ("COMPLETED", "ERROR", "ABORTED"):
            break
        time.sleep(2)
    if p != "COMPLETED":
        return name, p, 0
    for k in range(5):
        try:
            b = urllib.request.urlopen(u + "/results/result", timeout=300).read()
            break
        except Exception:
            time.sleep(3)
    else:
        return name, "NO RESULT", 0
    open(str(name) + ".csv", "wb").write(b)
    return name, p, b.count(b"\n") - 1


def many(queries, workers=8):
    out = {}
    with cf.ThreadPoolExecutor(workers) as ex:
        for r in ex.map(lambda kv: run(*kv), queries.items()):
            out[r[0]] = r[1:]
            print(*r, flush=True)
    bad = [k for k, v in out.items() if v[0] != "COMPLETED"]
    if bad:
        raise SystemExit("some queries failed: " + str(bad))
    return out
