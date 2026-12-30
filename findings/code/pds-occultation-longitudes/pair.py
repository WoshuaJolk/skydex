from compare import *


def match(k, m, cap=1.0):
    z = zipfile.ZipFile("history%d.zip" % m)
    a = parse(z, "occlist")
    b = parse(z, "occtimings")
    old = a[["SEQ_NUM", "OBS_DATE", "AST_NUMBER"]].merge(
        b, on="SEQ_NUM", validate="1:m"
    )
    old["o"] = np.arange(len(old))
    old["lold"] = pd.to_numeric(old.SITE_LONG, errors="coerce")
    old["bold"] = pd.to_numeric(old.SITE_LAT, errors="coerce")
    old["told"] = pd.to_datetime(
        old.OBS_DATE + " " + old.DISAPP_TIME, format="mixed", errors="coerce"
    )
    old["ast"] = pd.to_numeric(old.AST_NUMBER, errors="coerce")
    x = (
        k[
            [
                "key",
                "ast",
                "OBS_DATE",
                "lat",
                "lon",
                "t",
                "D_EVENTCODE",
                "R_EVENTCODE",
                "base",
                "west",
                "SEQ_NUM",
            ]
        ]
        .merge(
            old[["ast", "OBS_DATE", "lold", "bold", "told", "DISAPP_EVENT_CODE", "o"]],
            on=["ast", "OBS_DATE"],
        )
        .dropna(subset=["ast"])
    )
    y = x[
        (abs(x.t - x.told).dt.total_seconds() <= cap)
        & ((x.lat.abs() - x.bold.abs()).abs() * 3600 <= 1)
        & ((x.lon.abs() - x.lold.abs()).abs() * 3600 <= 1)
        & x.D_EVENTCODE.eq(x.DISAPP_EVENT_CODE)
    ]
    y = y[~y.o.duplicated(False) & ~y.key.duplicated(False)].copy()
    y["flip"] = y.lon * y.lold < 0
    y["fliplat"] = y.lat * y.bold < 0
    return y


def get():
    k = build()
    k["ast"] = pd.to_numeric(k.AST_DESIG, errors="coerce")
    k["key"] = k.SEQ_NUM + "-" + k.OBS_NUM
    return k
