# cut-outs of the PTF images, needed only for phot.py
mkdir -p im; cut -d' ' -f1 ptf_images.txt | xargs -P 6 -I{} sh -c 'curl -s -m 50 "https://irsa.ipac.caltech.edu/ibe/data/ptf/images/level1/{}?center=351.810471,30.738785&size=480arcsec&gzip=false" -o im/$(basename {})'
