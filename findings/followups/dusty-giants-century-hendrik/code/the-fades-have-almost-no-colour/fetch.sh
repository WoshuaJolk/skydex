# Gaia DR4 visits (bulk files) of the three giants, two comparison stars and 40 pulsating giants; ASAS-SN light curves
python3 ep.py 4497703053893461120 5876060893578968576 371336584580064256 4204095103883846784 4755949644880473600 $(tail -n +2 ctl.csv | cut -d, -f1 | head -40)
python3 asget.py 4497703053893461120 5876060893578968576 371336584580064256
