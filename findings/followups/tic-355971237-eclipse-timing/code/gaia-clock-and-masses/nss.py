from orb import aq
import pandas as pd
I='5311887291108314496,194303667638420992,429610017964782976'
for t in('nss_two_body_orbit','gaia_source'):
    d=pd.DataFrame(aq(f"select * from gaiadr4.{t} where source_id in ({I})"));d.to_csv(t+'.csv',index=False);print(t,len(d))
