from orb import aq;import pandas as pd
for s in ["SELECT flags,rv_used,count(*) AS n FROM gaiadr4.nss_two_body_orbit WHERE solution_type='Orbital' AND significance>100 GROUP BY flags,rv_used ORDER BY n DESC","SELECT flags,rv_used,count(*) AS n,avg(gof) AS g,avg(tuwe) AS t FROM gaiadr4.nss_two_body_orbit WHERE flags=54606145481867264 GROUP BY flags,rv_used","SELECT table_name,column_name,description FROM tap_schema.columns WHERE table_name='gaiadr4.nss_two_body_orbit' AND column_name IN ('flags','rv_used')"]:
    try:print(pd.DataFrame(aq(s)).head(25).to_string())
    except Exception as e:print(repr(e)[:250])
