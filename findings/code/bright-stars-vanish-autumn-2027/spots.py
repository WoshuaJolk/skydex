"""Odds at named spots for the two 2027 events."""
import json, pandas as pd
from refine import cities
E={x['hip']:x for x in map(json.loads,open('events.jsonl')) if x['t']<2461700}
P=pd.DataFrame([('San Jose, downtown','US',37.335,-121.89),('Fresno, downtown','US',36.737,-119.787),('Las Vegas Strip','US',36.115,-115.173),('Las Vegas, downtown','US',36.17,-115.14),('Henderson','US',36.04,-114.98),('Flagstaff','US',35.198,-111.651),('Houston, downtown','US',29.76,-95.37),('Houston, Bush Airport','US',29.99,-95.34),('Baytown','US',29.735,-94.977),('Havana, old town','CU',23.137,-82.351),('Ciudad Bolivar','VE',8.122,-63.55),('Tucson','US',32.222,-110.975),('El Paso','US',31.762,-106.485),('Ciudad Juarez','MX',31.69,-106.424),('Midland','US',31.997,-102.078),('Waco','US',31.549,-97.147),('Tallahassee','US',30.438,-84.281),('Jacksonville','US',30.332,-81.656),('Bronte, Texas','US',31.888,-100.293)],columns='name countrycode latitude longitude'.split()); P['population']=0
for h,n in ((26311,'Alnilam, 24 September 2027'),(36188,'Gomeisa, 3 October 2027')):
    T=cities(E[h],E[h]['D'],P); print('\n'+n,'error %.1f km'%E[h]['sig']); print(T[T.off_km.abs()<90][['city','utc','off_km','odds','alt']].to_string(index=False))
