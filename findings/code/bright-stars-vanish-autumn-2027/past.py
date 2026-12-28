"""Test on two past events whose paths are known: Regulus (2014, New York) and Betelgeuse (2023, southern Spain and Florida)."""
import pandas as pd, stars
from refine import refine, cities
sd=stars.load().set_index('hip',drop=False); P=pd.DataFrame([('New York','US',40.71,-74.01,1),('Bermuda (Hamilton)','BM',32.29,-64.78,1),('Kingston, Ontario','CA',44.23,-76.48,1),('Boston','US',42.36,-71.06,1),('Cordoba','ES',37.88,-4.78,1),('Almeria','ES',36.84,-2.46,1),('Madrid','ES',40.42,-3.70,1),('Key Largo','US',25.09,-80.44,1),('Miami','US',25.76,-80.19,1)],columns='name countrycode latitude longitude population'.split())
for n,cmd,hip,t,D in (('Regulus, 20 March 2014','DES=20000163;',49669,2456736.755,72),('Betelgeuse, 12 December 2023','DES=20000319;',27989,2460290.552,61)):
    e=refine(cmd,sd.loc[hip],t); print(n,'error %.0f km'%e['sig']); print(cities(e,D,P)[['city','utc','off_km','odds']].to_string(index=False))
