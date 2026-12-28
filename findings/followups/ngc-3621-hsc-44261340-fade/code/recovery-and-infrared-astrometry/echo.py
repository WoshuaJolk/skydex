"""Check NGC 3621 from the released reductions. Requires only Python 3."""
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent

def read(table):
    with (folder / ('echo-' + table + '.csv')).open() as f:
        return list(csv.DictReader(f))

def one(table, **keys):
    matches = [r for r in read(table) if all(r[k] == str(v) for k,v in keys.items())]
    assert len(matches) == 1, (table, keys, len(matches))
    return matches[0]

def numbers(row, names, digits=2):
    return [round(float(row[k]), digits) for k in names.split()]

native = one('nativecolor', ref='early', align='local', x=0, y=0, mode='all',
             s1=0.7, s2=1.65, reg=0.005, alpha=0.65)
q = float(native['F2']) - float(native['alpha'])*float(native['F1'])
assert abs(q - float(native['F'])) < 0.00001 and round(q,2) == 3.39
assert numbers(native, 'n1 n2') == [120,113]
coarse = one('null', alpha=0.65, epoch='all', idx=1)
assert numbers(coarse, 'H mad nup resp') == [3.41,0.51,3,0.91]
print('Late Spitzer color', round(q,3), 'microJy. Coarse control test', *numbers(coarse, 'H mad nup'))
for profile, values in [('point',[0.131,0.030]),('half53',[0.161,0.023])]:
    h = one('optic', k='l814', r=4.2, sky=1, mask=0, profile=profile,
            width=1, visit='all', flat=1, points='fit')
    assert numbers(h, 'flux mad', 3) == values
echo = one('joint', name='cold', fixed=False, native=False)
assert numbers(echo, 'echo_Ihalf', 3) == [0.140]
assert numbers(echo, 'T7 T21 Q') == [5.55,25.54,-0.14]
other = one('mixed', method='res', j=10, T=530)
assert numbers(other, 'Icore', 3) == [0.154]
assert numbers(other, 't7 t21 Qtot') == [5.37,21.12,3.46]
assert len(read('mixlight')) == 19
pred = [float(one('series', name='cold', time=t)['F21']) for t in [2024.45,2027.45,2030.45]]
assert [round(x,2) for x in pred] == [25.54,17.00,4.35]
print('Illustrative Q values', echo['Q'], other['Qtot'], 'and echo evolution at 21 microns',pred)
