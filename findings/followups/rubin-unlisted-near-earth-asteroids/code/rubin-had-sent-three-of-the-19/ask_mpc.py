"""Asks the Minor Planet Center's open service "Where are my observations" about six of Rubin's tracks.

python3 ask_mpc.py     plain Python, one request; writes mpc_tracks.csv into the folder where it is started
Keeps Rubin's own measurement number of every dot, the day it was sent, its status (I = in the file of isolated
tracklets) and the designation, if it has one. How to ask: https://docs.minorplanetcenter.net/mpc-ops-docs/apis/wamo/
"""
import csv, json, urllib.request
TRACKS = ['RL00TxV', 'RL00UPd', 'RL00Tse', 'RL00UKC', 'RL00TZ2', 'RL00TyX']
ask = urllib.request.Request('https://data.minorplanetcenter.net/api/wamo', data=json.dumps([t + ' X05' for t in TRACKS]).encode(),
                             headers={'Content-type': 'application/json', 'Accept': 'application/json'}, method='GET')
answer = json.load(urllib.request.urlopen(ask, timeout=120))
with open('mpc_tracks.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['track', 'rubin_measurement_id', 'sent_utc', 'status', 'designation'])
    for block in answer['found']:
        for track, dots in block.items():
            for d in dots: w.writerow([track.split()[0], d['obssubid'].split('-')[-1], d['submission_id'][:19], d['status'], d['iau_desig'] or ''])
