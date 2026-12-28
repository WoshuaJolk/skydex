# TESS images (about 135 MB), needed only for tess.py
mkdir -p tc; for s in 55 56; do curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=319.859783&dec=46.676304&y=21&x=21&units=px&sector=$s" -o tc/$s.zip; done
