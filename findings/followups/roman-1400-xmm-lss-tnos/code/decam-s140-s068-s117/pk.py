import sys; from search import *
i=sys.argv[1]; o=objs([i])[i]; F=pickle.load(open(f'fam_{i}.pkl','rb')); M=load(o,files(i)); T,buf,meta,s=pack(M); pickle.dump((T,buf,meta,s,[(m['band'],m['night'],m['fwhm']) for m in M]),open(f'pack_{i}.pkl','wb'))
