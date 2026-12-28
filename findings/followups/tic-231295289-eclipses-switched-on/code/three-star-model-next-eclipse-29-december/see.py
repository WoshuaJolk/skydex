"""Where the 29 December eclipse can be seen"""
import numpy as np
from datetime import datetime,timedelta
ra,dec=44.90719,-48.96491
def alt(ra,dec,lat,lon,jd):
    th=(280.46061837+360.98564736629*(jd-2451545)+lon-ra)%360;a=np.radians
    return np.degrees(np.arcsin(np.sin(a(lat))*np.sin(a(dec))+np.cos(a(lat))*np.cos(a(dec))*np.cos(a(th))))
def sun(jd):
    n=jd-2451545;L=280.46+.9856474*n;g=np.radians(357.528+.9856003*n);l=np.radians(L+1.915*np.sin(g)+.02*np.sin(2*g));e=np.radians(23.439);return np.degrees(np.arctan2(np.cos(e)*np.sin(l),np.cos(l))),np.degrees(np.arcsin(np.sin(e)*np.sin(l)))
if __name__=='__main__':
    S=[('Chile (Paranal)',-24.6,-70.4),('Hawaii',19.8,-155.5),('Easter Island',-27.1,-109.4),('New Zealand (Lake Tekapo)',-44.0,170.5),('East Australia (Siding Spring)',-31.3,149.1),('West Australia (Perth)',-32,116),('South Africa (Sutherland)',-32.4,20.8)]
    for t in(4386.716,4403.787,4420.912,4438.006):
        print(t,datetime(2014,12,8,12)+timedelta(days=t))
        for n,la,lo in S:
            print('   %-32s'%n,' | '.join('%+.1fh star %3.0f sun %3.0f'%(h,alt(ra,dec,la,lo,2457000+t+h/24),alt(*sun(2457000+t+h/24),la,lo,2457000+t+h/24)) for h in(-2.5,0,2.5)))
