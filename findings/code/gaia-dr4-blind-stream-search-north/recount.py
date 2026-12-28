"""Counts the main numbers of the entry again from the tables beside this file. Python 3 only. Ends with an error if one of them doesn't fit."""
import csv,os
from math import comb
D=os.path.dirname(os.path.abspath(__file__))+'/'
T=lambda n:list(csv.DictReader(open(D+n)))
def say(text,*pairs):
    print(text)
    for got,want in pairs: assert got==want,(text,got,want)
K=[r for r in T('known-streams.csv') if r['counts']=='yes']; f=[r for r in K if r['found']=='yes']; n=[r for r in K if r['part_of_the_sky']=='north']; nf=sum(r['found']=='yes' for r in n)
say(f"1. Known streams found: {len(f)} of {len(K)}, in the north {nf} of {len(n)}. Missed: {', '.join(r['name'] for r in K if r['found']=='no')}",(len(f),8),(len(K),10),(nf,6),(len(n),7))
p=sum(comb(10,k)*(2/3)**k*(1/3)**(10-k) for k in (8,9,10)); say(f'   a program that finds two thirds of such streams gets 8 or more of 10 in {100*p:.0f} of 100 cases',(round(p,1),.3))
S=T('shuffled-skies.csv'); a=sum(float(r['area_sq_deg']) for r in S); c=sum(int(v) for r in S for k,v in r.items() if k.startswith('within')); rate=1000*c/12/a
say(f'2. Shuffled skies: {c} tracks in 12 copies of {a:,.0f} square degrees = {rate:.2f} per 1,000 square degrees, {c/12:.1f} expected in the real sky, where 9 other tracks came up ({9/(c/12):.0f} times as many)',(c,22),(round(rate,2),.33),(round(c/12,1),1.8),(round(9/(c/12)),5))
F=T('first-color-check.csv'); keep=lambda r:float(r['strength_on_the_line'])>=5 and float(r['share_on_the_line'])>=.55; real=[r for r in F if r['kind']=='real stream']; wrong=[r for r in F if r['kind']!='real stream']; x=[float(r['share_on_the_line']) for r in real]
say(f'3. First color check: kept {sum(map(keep,real))} of {len(real)} known streams (their stars on the line: {100*min(x):.0f} to {100*max(x):.0f} in 100, asked were 55) and {sum(map(keep,wrong))} of {len(wrong)} made-up wrong ones',(sum(map(keep,real)),0),(len(real),6),(sum(map(keep,wrong)),0),(len(wrong),120))
Q=T('shape-test.csv')
for word,kinds,want in (('thin streams',('thin25','thin60'),(104,105,15)),('wide clouds',('cloud25','cloud40'),(0,57,18)),('round clumps',('clump12','clump20'),(9,103,2)),('strips 1.5 degrees wide (no mark)',('mid15',),(14,45,15))):
    q=[r['called'] for r in Q if r['kind'] in kinds]; j=[z for z in q if z!='cannot be judged']; say(f'4. Shape: of {len(j)} {word} {j.count("thin")} were called thin, {len(q)-len(j)} more could not be judged',((j.count('thin'),len(j),len(q)-len(j)),want))
C=T('second-color-check.csv')
for word,kind,want in (('known streams','known',(4,5)),('strips beside the stream LMS-1','strip beside',(40,40)),('chance strips from shuffled skies','chance',(0,16))):
    z=[float(r['sigma']) for r in C if r['kind'].startswith(kind)]; say(f'5. Second color check: {sum(v>=1.5 for v in z)} of {len(z)} {word} pass ({min(z):.1f} to {max(z):.1f}, asked was 1.5)',((sum(v>=1.5 for v in z),len(z)),want))
V=T('speed-test.csv'); h=[r for r in V if r['chance'] and float(r['chance'])<.05]; d=[abs(float(r['speed_km_s'])-float(r['published_km_s'])) for r in h]
say(f'6. Speeds: {sum(v<25 for v in d)} of {len(V)} known streams found within 25 km/s of the published speed (off by {min(d):.0f} to {max(d):.0f}), {sum(v>=25 for v in d)} at a wrong one',(sum(v<25 for v in d),5),(len(V),6),(sum(v>=25 for v in d),0))
print('7. The six tracks'); X=T('tracks.csv')
for r in X: print(f"   {r['track']}  middle {r['middle_ra']:>5} {float(r['middle_dec']):+5.1f}  strength {r['strength']:>4}  {r['extra_stars']:>2} extra stars  {r['shape']:16s} {r['answer']}: {r['what']}")
say('   open: '+', '.join(r['track'] for r in X if r['answer']=='open'),([r['track'] for r in X if r['answer']=='open'],['3','4']))
