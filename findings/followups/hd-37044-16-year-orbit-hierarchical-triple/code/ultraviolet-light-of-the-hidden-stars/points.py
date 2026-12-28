"""Points of the plot: ultraviolet minus Gaia G against colour, corrected to the target's metallicity, dust and pulsation frequency."""
import io,contextlib,csv as C_,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('final.py').read())
y=Q['N']-Q['G']-(X(Q)@p0-(p0[0]+p0[1]*c(Q)))
o=np.argsort(Q['c'])
w=C_.writer(open('points_giants.csv','w'));w.writerow(['bp_rp','nuv_minus_g']);w.writerows([[round(Q['c'][i],4),round(y[i],3)] for i in o])
w=C_.writer(open('points_line.csv','w'));w.writerow(['bp_rp','nuv_minus_g']);w.writerows([[x,round(p0[0]+p0[1]*(x-c0),3)] for x in(1.05,1.22)])
print(y.min(),y.max(),S['c'],S['N']-S['G'])
